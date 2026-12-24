import hashlib
import json
import logging
import math
import mimetypes
import os
import re
import secrets
import sqlite3
import threading
import time
from collections import defaultdict, deque
from datetime import date, datetime, timedelta, timezone
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from zoneinfo import ZoneInfo

import auth
import db
import foods
import garmin
import messages
import nutrition
import push
import transfer

VERSION = "1.4.5"
PUBLIC = (Path(__file__).parent.parent / "public").resolve()
COOKIE = "yaziou_session"
MEALS = ("breakfast", "lunch", "dinner", "snack")
CSP = ("default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
       "frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
mimetypes.add_type("application/manifest+json", ".webmanifest")
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("application/wasm", ".wasm")


class ApiError(Exception):
    def __init__(self, status, message, *args):
        super().__init__(message)
        self.status, self.message, self.values = status, message, args


class RateLimiter:
    def __init__(self, limit, window):
        self.limit, self.window = limit, window
        self.hits = defaultdict(deque)
        self.lock = threading.Lock()

    def check(self, key):
        with self.lock:
            now = time.monotonic()
            if len(self.hits) > 10000:
                self.hits.clear()
            queue = self.hits[key]
            while queue and queue[0] < now - self.window:
                queue.popleft()
            if len(queue) >= self.limit:
                raise ApiError(429, "Trop d'essais, patientez quelques minutes.")
            queue.append(now)


login_limit = RateLimiter(10, 300)
register_limit = RateLimiter(10, 3600)
online_limit = RateLimiter(30, 60)
test_push_limit = RateLimiter(6, 60)
garmin_limit = RateLimiter(20, 60)
garmin_attempts = {}
ai_limit = RateLimiter(20, 60)
ai_refused_limit = RateLimiter(30, 300)
ai_lock = threading.Lock()
widget_limit = RateLimiter(60, 60)
widget_refused_limit = RateLimiter(30, 300)
# Authentifiée par jeton et non par cookie : le contrôle CSRF ne s'applique pas.
TOKEN_ROUTES = ("/api/ai/meal", "/api/ai/dish")


# ---------- validation ----------

def number(body, key, low, high, label):
    value = body.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high:
        raise ApiError(400, "{} : valeur attendue entre {} et {}.", label, low, high)
    return value


def day(value, past_only=True):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ApiError(400, "Date invalide.")
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ApiError(400, "Date invalide.")
    # Un jour de marge : le client peut être en avance sur UTC.
    if past_only and not date(2000, 1, 1) <= parsed <= datetime.now(timezone.utc).date() + timedelta(days=1):
        raise ApiError(400, "Date hors limites.")
    return value


# ---------- domaine ----------

def get_profile(conn, user_id):
    return conn.execute("SELECT * FROM profiles WHERE user_id = ?", (user_id,)).fetchone()


def require_profile(conn, user_id):
    profile = get_profile(conn, user_id)
    if not profile:
        raise ApiError(409, "Profil à configurer.")
    return profile


def weight_on(conn, user_id, on, profile):
    row = conn.execute("SELECT kg FROM weights WHERE user_id = ? AND date <= ? ORDER BY date DESC LIMIT 1",
                       (user_id, on)).fetchone()
    return row["kg"] if row else profile["start_weight"]


def linked(conn, user_id):
    return conn.execute("SELECT * FROM garmin WHERE user_id = ?", (user_id,)).fetchone()


def computed_goal(conn, user_id, on, profile):
    tracked = linked(conn, user_id) is not None
    return nutrition.targets(profile, weight_on(conn, user_id, on, profile), tracked)["kcal"]


def burned_on(conn, user_id, on):
    row = conn.execute("SELECT kcal FROM activity WHERE user_id = ? AND date = ?", (user_id, on)).fetchone()
    return row["kcal"] if row else 0


def snapshot_goal(conn, user_id, on):
    profile = require_profile(conn, user_id)
    kcal = computed_goal(conn, user_id, on, profile)
    conn.execute("INSERT OR IGNORE INTO day_goals VALUES (?, ?, ?)", (user_id, on, kcal))


def goal_for(conn, user_id, on, profile):
    row = conn.execute("SELECT kcal FROM day_goals WHERE user_id = ? AND date = ?", (user_id, on)).fetchone()
    return row["kcal"] if row else computed_goal(conn, user_id, on, profile)


def streak(conn, user_id, today):
    """Jours consécutifs avec au moins un aliment ; la série d'hier reste vivante jusqu'à ce soir."""
    days = {r[0] for r in conn.execute("SELECT DISTINCT date FROM entries WHERE user_id = ?", (user_id,))}
    cursor = date.fromisoformat(today)
    filled_today = today in days
    if not filled_today:
        cursor -= timedelta(days=1)
    count = 0
    while cursor.isoformat() in days:
        count += 1
        cursor -= timedelta(days=1)
    return {"count": count, "today": filled_today}


def profile_payload(conn, user_id, today):
    profile = get_profile(conn, user_id)
    if not profile:
        return None
    weight = weight_on(conn, user_id, today, profile)
    data = dict(profile)
    del data["user_id"]
    data["age"] = date.today().year - profile["birth_year"]
    data["weight"] = weight
    data.update(nutrition.targets(profile, weight, linked(conn, user_id) is not None))
    return data


def entry_values(food, unit, quantity):
    if unit == "g" and not food["portion_only"]:
        grams = number({"q": quantity}, "q", 1, 5000, "Quantité (g)")
    elif unit == "unit" and food["unit_grams"]:
        grams = number({"q": quantity}, "q", 0.25, 100, "Quantité") * food["unit_grams"]
    else:
        raise ApiError(400, "Unité non disponible pour cet aliment.")
    return [round(food[key] * grams / 100, 2) for key in ("kcal", "protein", "carbs", "fat")]


# ---------- routes ----------

ROUTES = []


def route(method, pattern, public=False, max_body=65536):
    def register(function):
        ROUTES.append((method, re.compile(pattern + r"\Z"), function, public, max_body))
        return function
    return register


@route("GET", r"/api/health", public=True)
def health(req):
    req.conn.execute("SELECT 1")
    return {"ok": True, "version": VERSION}


@route("GET", r"/api/me", public=True)
def me(req):
    if not req.user:
        return {"version": VERSION, "user": None}
    today = day(req.query.get("today"))
    lang = req.conn.execute("SELECT lang FROM users WHERE id = ?", (req.user["id"],)).fetchone()["lang"]
    return {"version": VERSION, "user": req.user["username"], "lang": lang,
            "profile": profile_payload(req.conn, req.user["id"], today)}


def credentials(req):
    username = str(req.body.get("username") or "").strip()
    password = req.body.get("password")
    if not isinstance(password, str):
        password = ""
    return username, password


@route("POST", r"/api/register", public=True)
def register(req):
    register_limit.check(req.ip)
    username, password = credentials(req)
    if not re.fullmatch(r"[\w.@+-]{3,40}", username):
        raise ApiError(400, "Identifiant : 3 à 40 caractères (lettres, chiffres, . _ @ + -).")
    if not 8 <= len(password) <= 200:
        raise ApiError(400, "Mot de passe : 8 caractères minimum.")
    try:
        cursor = req.conn.execute("INSERT INTO users (username, password_hash, lang) VALUES (?, ?, ?)",
                                  (username, auth.hash_password(password), "en" if req.body.get("lang") == "en" else "fr"))
    except sqlite3.IntegrityError:
        raise ApiError(409, "Cet identifiant est déjà pris.")
    req.new_session = auth.create_session(req.conn, cursor.lastrowid)
    return {"ok": True}


@route("POST", r"/api/login", public=True)
def login(req):
    username, password = credentials(req)
    login_limit.check((req.ip, username.lower()))
    row = req.conn.execute("SELECT id, password_hash FROM users WHERE username = ?", (username,)).fetchone()
    valid = auth.verify_password(password[:200], row["password_hash"] if row else auth.DUMMY_HASH)
    if not row or not valid:
        raise ApiError(401, "Identifiant ou mot de passe incorrect.")
    req.new_session = auth.create_session(req.conn, row["id"])
    return {"ok": True}


@route("POST", r"/api/logout")
def logout(req):
    auth.drop_session(req.conn, req.token)
    req.new_session = ""
    return {"ok": True}


@route("PUT", r"/api/profile")
def save_profile(req):
    body, user_id = req.body, req.user["id"]
    today = day(body.get("today"))
    if body.get("sex") not in ("m", "f"):
        raise ApiError(400, "Sexe à préciser.")
    age = int(number(body, "age", 15, 100, "Âge"))
    height = number(body, "height_cm", 100, 250, "Taille (cm)")
    weight = round(number(body, "weight", 30, 300, "Poids (kg)"), 1)
    target = round(number(body, "target_weight", 30, 300, "Objectif (kg)"), 1)
    mode = body.get("mode", "loss")
    if mode not in ("loss", "gain"):
        raise ApiError(400, "Objectif à préciser.")
    deficit = int(number(body, "deficit", 0, 1000, "Surplus (kcal)" if mode == "gain" else "Déficit (kcal)"))
    if mode == "gain" and target < weight:
        raise ApiError(400, "En prise de masse, l'objectif de poids doit être au moins égal au poids actuel.")
    if mode == "loss" and target > weight:
        raise ApiError(400, "En perte de poids, l'objectif de poids ne doit pas dépasser le poids actuel.")
    target_date = day(body.get("target_date"), past_only=False)
    if target_date <= today:
        raise ApiError(400, "La date cible doit être dans le futur.")
    existing = get_profile(req.conn, user_id)
    start = existing["start_weight"] if existing else weight
    req.conn.execute("INSERT OR REPLACE INTO profiles (user_id, sex, birth_year, height_cm, start_weight, "
                     "target_weight, deficit, target_date, mode) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                     (user_id, body["sex"], date.today().year - age, height, start, target, deficit, target_date, mode))
    if not existing or weight != weight_on(req.conn, user_id, today, existing):
        req.conn.execute("INSERT OR REPLACE INTO weights VALUES (?, ?, ?)", (user_id, today, weight))
    # Le nouvel objectif vaut à partir d'aujourd'hui, les jours passés gardent le leur.
    req.conn.execute("DELETE FROM day_goals WHERE user_id = ? AND date >= ?", (user_id, today))
    return profile_payload(req.conn, user_id, today)


@route("PUT", r"/api/goal")
def save_goal(req):
    """Objectif fixé à la main ; kcal = null revient au calcul automatique."""
    user_id, today = req.user["id"], day(req.body.get("today"))
    require_profile(req.conn, user_id)
    kcal = req.body.get("kcal")
    if kcal is not None:
        kcal = round(number(req.body, "kcal", 800, 6000, "Objectif (kcal)"))
    req.conn.execute("UPDATE profiles SET kcal_manual = ? WHERE user_id = ?", (kcal, user_id))
    req.conn.execute("DELETE FROM day_goals WHERE user_id = ? AND date >= ?", (user_id, today))
    return profile_payload(req.conn, user_id, today)


@route("PUT", r"/api/lang")
def save_lang(req):
    lang = "en" if req.body.get("lang") == "en" else "fr"
    req.conn.execute("UPDATE users SET lang = ? WHERE id = ?", (lang, req.user["id"]))
    return {"lang": lang}


@route("GET", r"/api/export")
def export(req):
    return transfer.export_data(req.conn, req.user["id"])


@route("POST", r"/api/import", max_body=8 * 1024 * 1024)
def import_profile(req):
    try:
        return transfer.import_data(req.conn, req.user["id"], req.body)
    except transfer.Invalid:
        raise ApiError(400, "Ce fichier n'est pas un export Yaziou valide.")


@route("GET", r"/api/day")
def get_day(req):
    user_id = req.user["id"]
    on, today = day(req.query.get("date")), day(req.query.get("today"))
    profile = require_profile(req.conn, user_id)
    base, burned = goal_for(req.conn, user_id, on, profile), burned_on(req.conn, user_id, on)
    sports = [dict(r) for r in req.conn.execute(
        "SELECT id, sport, minutes, kcal FROM sports WHERE user_id = ? AND date = ? ORDER BY id", (user_id, on))]
    sport_kcal = sum(s["kcal"] for s in sports)
    kcal = base + burned + sport_kcal
    entries = [dict(r) for r in req.conn.execute(
        "SELECT e.id, e.food_id, e.meal, e.unit, e.quantity, e.kcal, e.protein, e.carbs, e.fat, "
        "f.name, f.name_en, f.brand, f.icon, f.unit_label, f.liquid FROM entries e JOIN foods f ON f.id = e.food_id "
        "WHERE e.user_id = ? AND e.date = ? ORDER BY e.id", (user_id, on))]
    exact = req.conn.execute("SELECT kg FROM weights WHERE user_id = ? AND date = ?", (user_id, on)).fetchone()
    return {"date": on, "entries": entries,
            "goal": {"kcal": kcal, "base": base, **nutrition.macros(kcal, profile["mode"], weight_on(req.conn, user_id, on, profile)), "meals": nutrition.meal_goals(base + burned, sport_kcal)},
            "sports": sports, "garmin": linked(req.conn, user_id) is not None,
            "burned": burned, "sync": needs_sync(req.conn, user_id, on, today),
            "weight": {"kg": weight_on(req.conn, user_id, on, profile), "measured": exact is not None,
                       "target": profile["target_weight"]},
            "streak": streak(req.conn, user_id, today)}


@route("GET", r"/api/calendar")
def calendar(req):
    month = req.query.get("month", "")
    if not re.fullmatch(r"\d{4}-\d{2}", month):
        raise ApiError(400, "Mois invalide.")
    rows = req.conn.execute(
        "SELECT e.date, SUM(e.kcal) AS kcal, g.kcal + COALESCE(a.kcal, 0) + "
        "(SELECT COALESCE(SUM(s.kcal), 0) FROM sports s WHERE s.user_id = e.user_id AND s.date = e.date) AS goal FROM entries e "
        "LEFT JOIN activity a ON a.user_id = e.user_id AND a.date = e.date "
        "LEFT JOIN day_goals g ON g.user_id = e.user_id AND g.date = e.date "
        "WHERE e.user_id = ? AND e.date LIKE ? GROUP BY e.date", (req.user["id"], month + "-%"))
    return {"days": {r["date"]: {"kcal": round(r["kcal"]), "goal": r["goal"]} for r in rows}}


@route("GET", r"/api/foods")
def list_foods(req):
    query = req.query.get("q", "")[:80].strip()
    scope = req.query.get("scope", "history")
    if query:
        return {"foods": foods.search_local(req.conn, req.user["id"], query)}
    if scope == "custom":
        return {"foods": foods.custom(req.conn, req.user["id"])}
    return {"foods": foods.history(req.conn, req.user["id"])}


@route("GET", r"/api/foods/online")
def online_foods(req):
    online_limit.check(req.user["id"])
    try:
        products = foods.fetch_online(req.query.get("q", "")[:80])
    except OSError as error:
        logging.warning("Open Food Facts indisponible : %s", error)
        raise ApiError(502, "Open Food Facts ne répond pas, réessayez.")
    return {"foods": foods.store(req.conn, products)}


@route("GET", r"/api/foods/barcode/(\d{6,14})")
def by_barcode(req, code):
    """Base locale d'abord, Open Food Facts ensuite. Un UPC-A (12 chiffres) peut y figurer sur 13."""
    codes = [code, "0" + code] if len(code) == 12 else [code]
    for candidate in codes:
        row = req.conn.execute("SELECT * FROM foods WHERE code = ? AND deleted = 0 AND (owner_id IS NULL OR owner_id = ?)",
                               (f"off:{candidate}", req.user["id"])).fetchone()
        if row:
            return {"foods": [foods.public(row)]}
    online_limit.check(req.user["id"])
    try:
        products = next((found for found in map(foods.fetch_online, codes) if found), [])
    except OSError as error:
        logging.warning("Open Food Facts indisponible : %s", error)
        raise ApiError(502, "Open Food Facts ne répond pas, réessayez.")
    return {"foods": foods.store(req.conn, products)}


@route("POST", r"/api/foods")
def create_food(req):
    body = req.body
    name = " ".join(str(body.get("name") or "").split())[:80]
    if not name:
        raise ApiError(400, "Nom de l'aliment requis.")
    icon = str(body.get("icon") or "🍽️")[:8]
    portion_only = body.get("basis") == "portion"
    kcal = number(body, "kcal", 0, 5000 if portion_only else 900, "Calories")
    macro = {key: number(body, key, 0, 500 if portion_only else 100, label) if body.get(key) is not None else 0
             for key, label in (("protein", "Protéines"), ("carbs", "Glucides"), ("fat", "Lipides"))}
    unit_grams = 100 if portion_only else None
    cursor = req.conn.execute(
        "INSERT INTO foods (source, owner_id, name, search_name, icon, kcal, protein, carbs, fat, unit_label, unit_grams, portion_only, liquid) "
        "VALUES ('custom', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (req.user["id"], name, foods.normalize(name), icon, kcal, macro["protein"], macro["carbs"], macro["fat"],
         "portion" if portion_only else None, unit_grams, int(portion_only), body.get("basis") == "100ml"))
    return foods.public(req.conn.execute("SELECT * FROM foods WHERE id = ?", (cursor.lastrowid,)).fetchone())


@route("DELETE", r"/api/foods/(\d+)")
def delete_food(req, food_id):
    cursor = req.conn.execute("UPDATE foods SET deleted = 1 WHERE id = ? AND owner_id = ?",
                              (int(food_id), req.user["id"]))
    if not cursor.rowcount:
        raise ApiError(404, "Aliment introuvable.")
    return {"ok": True}


# ---------- plats composés ----------

def dish_values(req, dish_id=None, body=None):
    """Valide le plat reçu et calcule sa fiche à partir de ses éléments."""
    body = req.body if body is None else body
    name = " ".join(str(body.get("name") or "").split())[:80]
    if not name:
        raise ApiError(400, "Nom de l'aliment requis.")
    items = body.get("items")
    if not isinstance(items, list) or not 1 <= len(items) <= 50 or not all(isinstance(i, dict) for i in items):
        raise ApiError(400, "Ajoutez au moins un élément au plat.")
    totals, grams, rows = [0, 0, 0, 0], 0, []
    for item in items:
        food_id = int(number(item, "food_id", 1, 2 ** 53, "Aliment"))
        # Un aliment supprimé depuis reste utilisable dans un plat qui le contient déjà.
        food = req.conn.execute(
            "SELECT * FROM foods WHERE id = ? AND (owner_id IS NULL OR owner_id = ?) AND (deleted = 0 OR id IN "
            "(SELECT food_id FROM dish_items WHERE dish_id = ?))", (food_id, req.user["id"], dish_id)).fetchone()
        if not food or food_id == dish_id:
            raise ApiError(404, "Aliment introuvable.")
        unit, quantity = item.get("unit"), item.get("quantity")
        totals = [t + v for t, v in zip(totals, entry_values(food, unit, quantity))]
        if food["portion_only"]:
            grams = None
        elif grams is not None:
            grams += quantity if unit == "g" else quantity * food["unit_grams"]
        rows.append((food_id, unit, quantity))
    # Poids connu : valeurs pour 100 g et une « portion » = le plat entier. Sinon, à la portion seulement.
    portion_only = grams is None
    weight = 100 if portion_only else round(grams, 1)
    per100 = [round(v * 100 / weight, 3) for v in totals]
    fields = (name, foods.normalize(name), str(body.get("icon") or "🍲")[:8], *per100, weight, int(portion_only))
    return fields, rows


def write_items(conn, dish_id, rows):
    conn.execute("DELETE FROM dish_items WHERE dish_id = ?", (dish_id,))
    conn.executemany("INSERT INTO dish_items VALUES (?, ?, ?, ?, ?)",
                     [(dish_id, food_id, position, unit, quantity) for position, (food_id, unit, quantity) in enumerate(rows)])


def insert_dish(conn, user_id, fields, rows):
    dish_id = conn.execute(
        "INSERT INTO foods (source, owner_id, name, search_name, icon, kcal, protein, carbs, fat, unit_grams, portion_only, "
        "unit_label, is_dish, liquid) VALUES ('custom', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'portion', 1, 0)",
        (user_id, *fields)).lastrowid
    write_items(conn, dish_id, rows)
    return dish_id


def own_dish(req, dish_id):
    # Un plat retiré de la liste Custom reste modifiable depuis les repas qui le contiennent.
    row = req.conn.execute("SELECT * FROM foods WHERE id = ? AND owner_id = ? AND is_dish = 1 AND (deleted = 0 OR id IN "
                           "(SELECT food_id FROM entries WHERE user_id = ?))",
                           (int(dish_id), req.user["id"], req.user["id"])).fetchone()
    if not row:
        raise ApiError(404, "Aliment introuvable.")
    return row


@route("GET", r"/api/dishes/(\d+)")
def get_dish(req, dish_id):
    dish = own_dish(req, dish_id)
    items = [{"unit": r["unit"], "quantity": r["quantity"], "food": foods.public(r)} for r in req.conn.execute(
        "SELECT f.*, i.unit, i.quantity FROM dish_items i JOIN foods f ON f.id = i.food_id "
        "WHERE i.dish_id = ? ORDER BY i.position", (dish["id"],))]
    return {**foods.public(dish), "items": items}


@route("POST", r"/api/dishes")
def create_dish(req):
    dish_id = insert_dish(req.conn, req.user["id"], *dish_values(req))
    return foods.public(req.conn.execute("SELECT * FROM foods WHERE id = ?", (dish_id,)).fetchone())


@route("PUT", r"/api/dishes/(\d+)")
def update_dish(req, dish_id):
    dish = own_dish(req, dish_id)
    fields, rows = dish_values(req, dish["id"])
    # Les saisies passées gardent leurs valeurs : elles sont figées dans entries.
    req.conn.execute("UPDATE foods SET name=?, search_name=?, icon=?, kcal=?, protein=?, carbs=?, fat=?, unit_grams=?, "
                     "portion_only=? WHERE id=?", (*fields, dish["id"]))
    write_items(req.conn, dish["id"], rows)
    if req.body.get("entry_id") is not None:  # modification depuis un repas : cette saisie suit le plat
        entry = own_entry(req, int(number(req.body, "entry_id", 1, 2 ** 53, "Saisie introuvable.")))
        if entry["food_id"] != dish["id"]:
            raise ApiError(404, "Saisie introuvable.")
        food = req.conn.execute("SELECT * FROM foods WHERE id = ?", (dish["id"],)).fetchone()
        unit, quantity = entry["unit"], entry["quantity"]
        if unit == "g" and food["portion_only"]:
            unit, quantity = "unit", 1
        req.conn.execute("UPDATE entries SET unit=?, quantity=?, kcal=?, protein=?, carbs=?, fat=? WHERE id=?",
                         (unit, quantity, *entry_values(food, unit, quantity), entry["id"]))
    return foods.public(req.conn.execute("SELECT * FROM foods WHERE id = ?", (dish["id"],)).fetchone())


@route("POST", r"/api/entries")
def add_entry(req):
    body, user_id = req.body, req.user["id"]
    on = day(body.get("date"))
    if body.get("meal") not in MEALS:
        raise ApiError(400, "Repas inconnu.")
    food_id = int(number(body, "food_id", 1, 2 ** 53, "Aliment"))
    food = req.conn.execute("SELECT * FROM foods WHERE id = ? AND deleted = 0 AND (owner_id IS NULL OR owner_id = ?)",
                            (food_id, user_id)).fetchone()
    if not food:
        raise ApiError(404, "Aliment introuvable.")
    values = entry_values(food, body.get("unit"), body.get("quantity"))
    snapshot_goal(req.conn, user_id, on)
    cursor = req.conn.execute(
        "INSERT INTO entries (user_id, food_id, date, meal, unit, quantity, kcal, protein, carbs, fat) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (user_id, food_id, on, body["meal"], body["unit"], body["quantity"], *values))
    return {"id": cursor.lastrowid}


def own_entry(req, entry_id):
    row = req.conn.execute("SELECT * FROM entries WHERE id = ? AND user_id = ?",
                           (int(entry_id), req.user["id"])).fetchone()
    if not row:
        raise ApiError(404, "Saisie introuvable.")
    return row


@route("PUT", r"/api/entries/(\d+)")
def update_entry(req, entry_id):
    entry = own_entry(req, entry_id)
    # Recalcul à partir des valeurs figées de la saisie, pas de la fiche actuelle de l'aliment.
    food = req.conn.execute("SELECT * FROM foods WHERE id = ?", (entry["food_id"],)).fetchone()
    unit, quantity = req.body.get("unit"), req.body.get("quantity")
    if unit == entry["unit"]:
        number(req.body, "quantity", 0.25, 5000, "Quantité")
        ratio = quantity / entry["quantity"]
        values = [round(entry[key] * ratio, 2) for key in ("kcal", "protein", "carbs", "fat")]
    else:
        values = entry_values(food, unit, quantity)
    req.conn.execute("UPDATE entries SET unit=?, quantity=?, kcal=?, protein=?, carbs=?, fat=? WHERE id=?",
                     (unit, quantity, *values, entry["id"]))
    return {"ok": True}


@route("DELETE", r"/api/entries/(\d+)")
def delete_entry(req, entry_id):
    req.conn.execute("DELETE FROM entries WHERE id = ?", (own_entry(req, entry_id)["id"],))
    return {"ok": True}


@route("GET", r"/api/foods/(\d+)")
def get_food(req, food_id):
    row = req.conn.execute("SELECT * FROM foods WHERE id = ? AND (owner_id IS NULL OR owner_id = ?)",
                           (int(food_id), req.user["id"])).fetchone()
    if not row:
        raise ApiError(404, "Aliment introuvable.")
    return foods.public(row)


@route("PUT", r"/api/weights")
def save_weight(req):
    require_profile(req.conn, req.user["id"])
    on, today = day(req.body.get("date")), day(req.body.get("today"))
    kg = round(number(req.body, "kg", 30, 300, "Poids (kg)"), 1)
    req.conn.execute("INSERT OR REPLACE INTO weights VALUES (?, ?, ?)", (req.user["id"], on, kg))
    # L'objectif est recalculé à partir d'aujourd'hui ; les jours passés déjà saisis gardent le leur.
    req.conn.execute("DELETE FROM day_goals WHERE user_id = ? AND date >= ? AND (date >= ? OR date NOT IN "
                     "(SELECT date FROM entries WHERE user_id = ?))", (req.user["id"], on, today, req.user["id"]))
    return {"ok": True}


@route("GET", r"/api/stats")
def stats(req):
    user_id = req.user["id"]
    today = day(req.query.get("today"))
    require_profile(req.conn, user_id)
    weights = [dict(r) for r in req.conn.execute(
        "SELECT date, kg FROM weights WHERE user_id = ? ORDER BY date", (user_id,))]
    logged = req.conn.execute("SELECT COUNT(DISTINCT date) FROM entries WHERE user_id = ?", (user_id,)).fetchone()[0]
    return {"profile": profile_payload(req.conn, user_id, today), "weights": weights, "logged_days": logged,
            "streak": streak(req.conn, user_id, today)}


# ---------- sport ----------

def sport_values(body):
    sport = str(body.get("sport") or "")
    if not re.fullmatch(r"[a-z_]{2,40}", sport):
        raise ApiError(400, "Sport inconnu.")
    return (sport, round(number(body, "minutes", 1, 1440, "Durée (minutes)")),
            round(number(body, "kcal", 0, 10000, "Calories")))


def own_sport(req, sport_id):
    row = req.conn.execute("SELECT * FROM sports WHERE id = ? AND user_id = ?", (int(sport_id), req.user["id"])).fetchone()
    if not row:
        raise ApiError(404, "Saisie introuvable.")
    return row


@route("POST", r"/api/sports")
def add_sport(req):
    user_id, on = req.user["id"], day(req.body.get("date"))
    values = sport_values(req.body)
    snapshot_goal(req.conn, user_id, on)
    cursor = req.conn.execute("INSERT INTO sports (user_id, date, sport, minutes, kcal) VALUES (?, ?, ?, ?, ?)",
                              (user_id, on, *values))
    return {"id": cursor.lastrowid}


@route("PUT", r"/api/sports/(\d+)")
def update_sport(req, sport_id):
    row = own_sport(req, sport_id)
    req.conn.execute("UPDATE sports SET sport=?, minutes=?, kcal=? WHERE id=?", (*sport_values(req.body), row["id"]))
    return {"ok": True}


@route("DELETE", r"/api/sports/(\d+)")
def delete_sport(req, sport_id):
    req.conn.execute("DELETE FROM sports WHERE id = ?", (own_sport(req, sport_id)["id"],))
    return {"ok": True}


# ---------- widget ----------

def widget_token_state(conn, user_id):
    row = conn.execute("SELECT token FROM widget_tokens WHERE user_id = ?", (user_id,)).fetchone()
    try:
        return {"token": garmin.decrypt(row["token"]) if row else None}
    except garmin.GarminError:
        return {"token": None}


@route("GET", r"/api/widget-token")
def get_widget_token(req):
    return widget_token_state(req.conn, req.user["id"])


@route("POST", r"/api/widget-token")
def create_widget_token(req):
    require_profile(req.conn, req.user["id"])
    token = "yzw_" + secrets.token_urlsafe(24)
    req.conn.execute("INSERT OR REPLACE INTO widget_tokens VALUES (?, ?, ?)",
                     (req.user["id"], token_hash(token), garmin.encrypt(token)))
    return {"token": token}


@route("DELETE", r"/api/widget-token")
def delete_widget_token(req):
    req.conn.execute("DELETE FROM widget_tokens WHERE user_id = ?", (req.user["id"],))
    return {"token": None}


@route("GET", r"/api/widget", public=True)
def widget(req):
    """Résumé d'un jour pour le widget iPhone ; lecture seule, authentifiée par jeton."""
    token = req.authorization.removeprefix("Bearer ").strip()
    row = req.conn.execute("SELECT user_id FROM widget_tokens WHERE token_hash = ?", (token_hash(token),)).fetchone()
    if not row:
        widget_refused_limit.check(req.ip)
        raise ApiError(401, "Connexion requise.")
    widget_limit.check(row["user_id"])
    on = day(req.query.get("date"))
    # L'activité Garmin se met à jour même sans ouvrir l'application.
    if needs_sync(req.conn, row["user_id"], on, on):
        try:
            run_sync(row["user_id"], on)
        except ApiError:
            pass
    req.user, req.query = {"id": row["user_id"]}, {"date": on, "today": on}
    data = get_day(req)
    eaten = {key: sum(e[key] for e in data["entries"]) for key in ("kcal", "protein", "carbs", "fat")}
    goal = data["goal"]
    return {"date": on, "eaten": round(eaten["kcal"]), "goal": goal["kcal"], "left": goal["kcal"] - round(eaten["kcal"]),
            "burned": data["burned"] + sum(s["kcal"] for s in data["sports"]),
            **{key: [round(eaten[key]), goal[key]] for key in ("carbs", "protein", "fat")}}


# ---------- IA ----------

def token_hash(token):
    return hashlib.sha256(token.encode()).hexdigest()


def valid_zone(name):
    try:
        ZoneInfo(name)
        return name
    except (ValueError, OSError, KeyError):
        return None


def ai_state(conn, user_id):
    row = conn.execute("SELECT token FROM ai_tokens WHERE user_id = ?", (user_id,)).fetchone()
    try:
        return {"token": garmin.decrypt(row["token"]) if row else None}
    except garmin.GarminError:  # secret de chiffrement perdu : un nouveau jeton est à créer
        return {"token": None}


@route("GET", r"/api/ai")
def get_ai(req):
    zone = valid_zone(req.query.get("timezone", ""))
    if zone:
        req.conn.execute("UPDATE ai_tokens SET timezone = ? WHERE user_id = ?", (zone, req.user["id"]))
    return ai_state(req.conn, req.user["id"])


@route("POST", r"/api/ai")
def create_ai_token(req):
    require_profile(req.conn, req.user["id"])
    token = "yz_" + secrets.token_urlsafe(24)
    req.conn.execute("INSERT OR REPLACE INTO ai_tokens (user_id, token_hash, token, timezone) VALUES (?, ?, ?, ?)",
                     (req.user["id"], token_hash(token), garmin.encrypt(token),
                      valid_zone(str(req.body.get("timezone"))) or "Europe/Paris"))
    return {"token": token}


@route("DELETE", r"/api/ai")
def delete_ai_token(req):
    req.conn.execute("DELETE FROM ai_tokens WHERE user_id = ?", (req.user["id"],))
    return {"token": None}


def meal_at(hour):
    return "breakfast" if 4 <= hour < 11 else "lunch" if 11 <= hour < 16 else "dinner"


@route("POST", r"/api/ai/meal", public=True)
def ai_meal(req):
    """Ajoute au journal d'aujourd'hui le plat décrit par une IA. Le plat reste modifiable dans l'application."""
    return ai_save(req, log=True)


@route("POST", r"/api/ai/dish", public=True)
def ai_dish(req):
    """Enregistre un plat dans la liste Custom, sans l'ajouter au journal."""
    return ai_save(req, log=False)


def ai_save(req, log):
    token = req.authorization.removeprefix("Bearer ").strip()
    account = req.conn.execute("SELECT a.*, u.lang FROM ai_tokens a JOIN users u ON u.id = a.user_id WHERE a.token_hash = ?",
                               (token_hash(token),)).fetchone()
    if not account:
        ai_refused_limit.check(req.ip)
        raise ApiError(401, "Jeton inconnu : copiez à nouveau le prompt depuis l'onglet IA.")
    user_id = account["user_id"]
    req.user = {"id": user_id}
    ai_limit.check(user_id)
    require_profile(req.conn, user_id)

    body = req.body
    items = body.get("items")
    if not isinstance(items, list) or not 1 <= len(items) <= 30 or not all(isinstance(i, dict) for i in items):
        raise ApiError(400, "Ajoutez au moins un élément au plat.")
    local = datetime.now(ZoneInfo(account["timezone"]))
    meal = (body.get("meal") or meal_at(local.hour)) if log else None
    if log and meal not in MEALS:
        raise ApiError(400, "Repas inconnu.")

    with ai_lock:  # une IA qui renvoie la même requête ne doit pas doubler le repas
        digest = token_hash(json.dumps([body, meal, log], sort_keys=True))
        previous = req.conn.execute("SELECT last_request, last_reply, last_at FROM ai_tokens WHERE user_id = ?",
                                    (user_id,)).fetchone()
        if previous["last_request"] == digest and time.time() - previous["last_at"] < 120:
            return json.loads(previous["last_reply"])
        ingredients = []
        for item in items:
            name = " ".join(str(item.get("name") or "").split())[:80]
            if not name:
                raise ApiError(400, "Nom de l'aliment requis.")
            grams = number(item, "grams", 1, 3000, "Quantité (g)")
            kcal = number(item, "kcal_100g", 0, 900, "Calories")
            macro = [number(item, key, 0, 100, label) if item.get(key) is not None else 0 for key, label in
                     (("protein_100g", "Protéines"), ("carbs_100g", "Glucides"), ("fat_100g", "Lipides"))]
            food_id = req.conn.execute(
                "INSERT INTO foods (source, owner_id, name, search_name, kcal, protein, carbs, fat) "
                "VALUES ('custom', ?, ?, ?, ?, ?, ?, ?)", (user_id, name, foods.normalize(name), kcal, *macro)).lastrowid
            ingredients.append({"food_id": food_id, "unit": "g", "quantity": grams})
        name = body.get("name") or ", ".join(str(i.get("name")) for i in items)
        fields, rows = dish_values(req, body={"name": name, "icon": body.get("icon"), "items": ingredients})
        _, search_name, _, kcal, protein, carbs, fat, weight, _ = fields
        same = req.conn.execute("SELECT id FROM foods WHERE owner_id = ? AND is_dish = 1 AND deleted = 0 AND search_name = ? "
                                "AND kcal = ? AND protein = ? AND carbs = ? AND fat = ? AND unit_grams = ?",
                                (user_id, search_name, kcal, protein, carbs, fat, weight)).fetchone()
        if same:  # recette déjà enregistrée à l'identique : pas de doublon dans Custom
            dish_id = same["id"]
            req.conn.executemany("DELETE FROM foods WHERE id = ?", [(i["food_id"],) for i in ingredients])
        else:
            dish_id = insert_dish(req.conn, user_id, fields, rows)
            # Les ingrédients ne servent qu'à ce plat : ils n'encombrent pas la recherche ni la liste Custom.
            req.conn.executemany("UPDATE foods SET deleted = 1 WHERE id = ?", [(i["food_id"],) for i in ingredients])
        dish = req.conn.execute("SELECT * FROM foods WHERE id = ?", (dish_id,)).fetchone()
        values = entry_values(dish, "unit", 1)
        lang = req.lang or account["lang"]
        reply = {"ok": True, "dish_id": dish_id, "kcal": round(values[0])}
        summary = f"{dish['name']}, {round(values[0])} kcal"
        if log:
            on = local.date().isoformat()
            snapshot_goal(req.conn, user_id, on)
            req.conn.execute("INSERT INTO entries (user_id, food_id, date, meal, unit, quantity, kcal, protein, carbs, fat) "
                             "VALUES (?, ?, ?, ?, 'unit', 1, ?, ?, ?, ?)", (user_id, dish_id, on, meal, *values))
            label = {"breakfast": "Petit déjeuner", "lunch": "Déjeuner", "dinner": "Dîner", "snack": "En-cas"}[meal]
            reply.update(meal=meal, date=on, message=f"{messages.translate(label, (), lang)} : {summary}")
        else:
            reply["message"] = f"{messages.translate('Enregistré dans Custom', (), lang)} : {summary}"
        req.conn.execute("UPDATE ai_tokens SET last_request = ?, last_reply = ?, last_at = ? WHERE user_id = ?",
                         (digest, json.dumps(reply), time.time(), user_id))
        req.conn.commit()  # visible par une seconde requête avant de rendre le verrou
    return reply


# ---------- Garmin ----------

GARMIN_ERRORS = {"key": (400, "Clé Garmin refusée ou expirée : générez-en une nouvelle."),
                 "unavailable": (502, "Garmin ne répond pas, réessayez plus tard."),
                 "format": (502, "Réponse de Garmin non reconnue : calories actives introuvables.")}


def needs_sync(conn, user_id, on, today):
    """Aujourd'hui et hier évoluent encore ; un jour plus ancien n'est lu qu'une fois terminé."""
    account = linked(conn, user_id)
    if not account or on < account["linked_on"] or on > today or account["error"] == "key":
        return False
    row = conn.execute("SELECT fetched_at FROM activity WHERE user_id = ? AND date = ?", (user_id, on)).fetchone()
    last = max(row["fetched_at"] if row else 0, garmin_attempts.get((user_id, on), 0))
    if date.fromisoformat(on) >= date.fromisoformat(today) - timedelta(days=1):
        return time.time() - last > 600
    day_over = datetime.fromisoformat(on).replace(tzinfo=timezone.utc) + timedelta(days=2)
    return last < day_over.timestamp()


def garmin_state(conn, user_id, today):
    account = linked(conn, user_id)
    row = conn.execute("SELECT kcal, fetched_at FROM activity WHERE user_id = ? AND date = ?", (user_id, today)).fetchone()
    return {"linked": account is not None,
            "error": GARMIN_ERRORS[account["error"]][1] if account and account["error"] else None,
            "today": row["kcal"] if row else None, "synced_at": row["fetched_at"] if row else None}


def run_sync(user_id, on):
    garmin_limit.check(user_id)
    garmin_attempts[(user_id, on)] = time.time()
    if len(garmin_attempts) > 10000:
        garmin_attempts.clear()
    try:
        return garmin.sync(user_id, on)
    except garmin.GarminError as error:
        status, message = GARMIN_ERRORS[error.kind]
        raise ApiError(status, message)


@route("GET", r"/api/garmin")
def get_garmin(req):
    return garmin_state(req.conn, req.user["id"], day(req.query.get("today")))


@route("PUT", r"/api/garmin")
def link_garmin(req):
    user_id, today = req.user["id"], day(req.body.get("today"))
    require_profile(req.conn, user_id)
    api_key = str(req.body.get("key") or "").strip()
    if not re.fullmatch(r"[\x21-\x7e]{8,2000}", api_key):
        raise ApiError(400, "Clé Garmin refusée ou expirée : générez-en une nouvelle.")
    garmin_limit.check(user_id)
    try:
        token = garmin.request_token(api_key)  # vérifie la clé avant de l'enregistrer
    except garmin.GarminError as error:
        status, message = GARMIN_ERRORS[error.kind]
        raise ApiError(status, message)
    old = linked(req.conn, user_id)
    req.conn.execute("INSERT OR REPLACE INTO garmin VALUES (?, ?, ?, ?, NULL)",
                     (user_id, garmin.encrypt(api_key), garmin.encrypt(token), old["linked_on"] if old else today))
    req.conn.execute("DELETE FROM day_goals WHERE user_id = ? AND date >= ?", (user_id, today))
    return garmin_state(req.conn, user_id, today)


@route("DELETE", r"/api/garmin")
def unlink_garmin(req):
    user_id, today = req.user["id"], day(req.body.get("today"))
    req.conn.execute("DELETE FROM garmin WHERE user_id = ?", (user_id,))
    req.conn.execute("DELETE FROM activity WHERE user_id = ? AND date >= ?", (user_id, today))
    req.conn.execute("DELETE FROM day_goals WHERE user_id = ? AND date >= ?", (user_id, today))
    return garmin_state(req.conn, user_id, today)


@route("POST", r"/api/garmin/sync")
def sync_garmin(req):
    user_id, today = req.user["id"], day(req.body.get("today"))
    on = day(req.body.get("date"))
    account = linked(req.conn, user_id)
    if not account or not account["linked_on"] <= on <= today:
        return {"changed": False}
    if req.body.get("force") is not True and not needs_sync(req.conn, user_id, on, today):
        return {"changed": False}
    kcal, changed = run_sync(user_id, on)
    return {"changed": changed, "kcal": kcal}


# ---------- notifications ----------

def push_state(conn, user_id, endpoint):
    row = conn.execute("SELECT noon, evening FROM push_subscriptions WHERE endpoint = ? AND user_id = ?",
                       (endpoint, user_id)).fetchone()
    return {"key": push.public_key(conn), "subscribed": row is not None,
            "noon": bool(row and row["noon"]), "evening": bool(row and row["evening"])}


@route("GET", r"/api/push")
def get_push(req):
    return push_state(req.conn, req.user["id"], req.query.get("endpoint", ""))


@route("PUT", r"/api/push")
def save_push(req):
    body = req.body
    try:
        sub = body["subscription"]
        endpoint, p256dh, secret = sub["endpoint"], sub["keys"]["p256dh"], sub["keys"]["auth"]
        valid = (all(isinstance(v, str) for v in (endpoint, p256dh, secret)) and len(endpoint) <= 1000
                 and re.fullmatch(r"[A-Za-z0-9_=-]{80,100}", p256dh) and re.fullmatch(r"[A-Za-z0-9_=-]{16,40}", secret)
                 and push.allowed_endpoint(endpoint))
        zone = str(body["timezone"])
        ZoneInfo(zone)
    except (KeyError, TypeError, ValueError, OSError):
        valid = False
    if not valid:
        raise ApiError(400, "Abonnement aux notifications invalide.")
    noon, evening = body.get("noon") is True, body.get("evening") is True
    # Activer un rappel après son heure ne doit pas le déclencher tout de suite.
    now = datetime.now(timezone.utc)
    sent = {kind: push.due(kind, zone, None, now) for kind in push.REMINDERS}
    old = req.conn.execute("SELECT * FROM push_subscriptions WHERE endpoint = ?", (endpoint,)).fetchone()
    for kind, on in (("noon", noon), ("evening", evening)):
        if old and old[kind]:
            sent[kind] = old[f"last_{kind}"]
    req.conn.execute("INSERT OR REPLACE INTO push_subscriptions VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                     (endpoint, req.user["id"], p256dh, secret, zone, noon, evening, sent["noon"], sent["evening"]))
    return push_state(req.conn, req.user["id"], endpoint)


@route("DELETE", r"/api/push")
def delete_push(req):
    req.conn.execute("DELETE FROM push_subscriptions WHERE endpoint = ? AND user_id = ?",
                     (str(req.body.get("endpoint")), req.user["id"]))
    return {"ok": True}


@route("POST", r"/api/push/test")
def test_push(req):
    test_push_limit.check(req.user["id"])
    row = req.conn.execute("SELECT p.*, u.lang FROM push_subscriptions p JOIN users u ON u.id = p.user_id "
                           "WHERE p.endpoint = ? AND p.user_id = ?",
                           (str(req.body.get("endpoint")), req.user["id"])).fetchone()
    if not row:
        raise ApiError(404, "Activez d'abord les notifications.")
    result = push.send(push.private_key(req.conn), row, row["lang"], "test")
    logging.info("notification test (compte %s) : %s", req.user["id"], result)
    if result != "sent":
        raise ApiError(502, "Le service de notification a refusé l'envoi.")
    return {"ok": True}


@route("POST", r"/api/push/ack", public=True)
def ack_push(req):
    row = req.conn.execute("SELECT user_id FROM push_subscriptions WHERE endpoint = ?",
                           (str(req.body.get("endpoint")),)).fetchone()
    if row:
        error = req.body.get("error")
        logging.info("notification reçue par l'appareil (compte %s) : %s", row["user_id"],
                     f"échec d'affichage {str(error)[:200]!r}" if error else "affichée")
    return {"ok": True}


# ---------- HTTP ----------

class Request:
    body = {}
    new_session = None


class Handler(BaseHTTPRequestHandler):
    server_version = "Yaziou"
    sys_version = ""
    timeout = 30

    def do_GET(self):
        self.handle_any("GET")

    def do_HEAD(self):
        self.handle_any("GET")

    def do_POST(self):
        self.handle_any("POST")

    def do_PUT(self):
        self.handle_any("PUT")

    def do_DELETE(self):
        self.handle_any("DELETE")

    def client_ip(self):
        # Derrière un proxy inverse (TRUST_PROXY=1) l'adresse réelle vient de l'en-tête.
        if os.environ.get("TRUST_PROXY") == "1":
            return self.headers.get("X-Real-IP") or self.client_address[0]
        return self.client_address[0]

    def handle_any(self, method):
        url = urlsplit(self.path)
        if not url.path.startswith("/api/"):
            return self.static(url.path) if method == "GET" else self.reply(405, {"error": "Méthode refusée."})
        try:
            self.reply(200, *self.dispatch(method, url))
        except ApiError as error:
            lang = self.headers.get("X-Lang")
            self.reply(error.status, {"error": messages.translate(error.message, error.values, lang)})
        except Exception:
            logging.exception("erreur sur %s %s", method, url.path)
            self.reply(500, {"error": messages.translate("Erreur interne.", (), self.headers.get("X-Lang"))})

    def dispatch(self, method, url):
        req = Request()
        req.ip = self.client_ip()
        req.authorization = self.headers.get("Authorization", "")
        req.lang = self.headers.get("X-Lang")
        req.query = {key: values[0] for key, values in parse_qs(url.query).items()}
        try:
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            req.token = cookie[COOKIE].value if COOKIE in cookie else None
        except CookieError:
            req.token = None
        if method != "GET" and url.path not in TOKEN_ROUTES:
            # En-tête impossible à poser depuis un autre site sans préflight : protection CSRF.
            if self.headers.get("X-Requested-With") != "yaziou":
                raise ApiError(403, "Requête refusée.")
        for verb, pattern, function, is_public, max_body in ROUTES:
            match = pattern.match(url.path)
            if verb != method or not match:
                continue
            with db.session() as conn:
                req.conn = conn
                req.user = auth.session_user(conn, req.token)
                if not is_public and not req.user:
                    raise ApiError(401, "Connexion requise.")
                if method != "GET":
                    req.body = self.read_json(max_body)
                result = function(req, *match.groups())
            return result, req.new_session
        raise ApiError(404, "Introuvable.")

    def read_json(self, max_body):
        try:
            length = int(self.headers.get("Content-Length") or 0)
            if not 0 <= length <= max_body:
                raise ApiError(413, "Requête trop volumineuse.")
            body = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            raise ApiError(400, "JSON invalide.")
        if not isinstance(body, dict):
            raise ApiError(400, "JSON invalide.")
        return body

    def static(self, path):
        target = (PUBLIC / (path.lstrip("/") or "index.html")).resolve()
        if not target.is_relative_to(PUBLIC) or not target.is_file():
            return self.reply(404, {"error": "Introuvable."})
        data = target.read_bytes()
        kind = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        if target.name == "index.html":
            data = data.replace(b"__VERSION__", VERSION.encode())
        # La librairie de lecture (près de 1 Mo) change rarement : le navigateur la garde une semaine.
        cache = {"Cache-Control": "max-age=604800"} if target.parent.name == "vendor" else None
        self.send(200, data, kind, cache)

    def reply(self, status, payload, session=None):
        headers = {}
        if session is not None:
            secure = "; Secure" if self.headers.get("X-Forwarded-Proto") == "https" else ""
            age = auth.SESSION_SECONDS if session else 0
            headers["Set-Cookie"] = f"{COOKIE}={session}; Path=/; Max-Age={age}; HttpOnly; SameSite=Lax{secure}"
        self.send(status, json.dumps(payload, ensure_ascii=False).encode(), "application/json; charset=utf-8", headers)

    def send(self, status, data, kind, headers=None):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        headers = dict(headers or {})
        self.send_header("Cache-Control", headers.pop("Cache-Control",
                                                      "no-store" if kind.startswith("application/json") else "no-cache"))
        self.send_header("Content-Security-Policy", CSP)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        for key, value in headers.items():
            self.send_header(key, value)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def log_message(self, fmt, *args):
        # Pas de journal d'accès : les recherches d'aliments sont privées.
        pass


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    db.migrate()
    with db.session() as conn:
        foods.seed(conn)
        push.init(conn)
    push.start_scheduler()
    threading.Thread(target=foods.backfill_liquids, daemon=True).start()
    port = int(os.environ.get("PORT", "4180"))
    logging.info("Yaziou %s sur le port %s", VERSION, port)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()

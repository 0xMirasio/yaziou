"""Export et import JSON des données d'un compte."""
import math
import re
from datetime import date, datetime, timezone

import foods

FORMAT = 1
MEALS = ("breakfast", "lunch", "dinner", "snack")
PROFILE_KEYS = ("sex", "birth_year", "height_cm", "start_weight", "target_weight", "deficit", "target_date", "kcal_manual", "mode")
FOOD_KEYS = ("source", "code", "name", "name_en", "brand", "icon", "kcal", "protein", "carbs", "fat",
             "unit_label", "unit_grams", "portion_only", "deleted", "liquid", "is_dish")
ENTRY_KEYS = ("date", "meal", "unit", "quantity", "kcal", "protein", "carbs", "fat")


def export_data(conn, user_id):
    def rows(sql, *params):
        return [dict(r) for r in conn.execute(sql, params)]

    user = rows("SELECT username, lang FROM users WHERE id = ?", user_id)[0]
    profile = rows(f"SELECT {', '.join(PROFILE_KEYS)} FROM profiles WHERE user_id = ?", user_id)
    food_rows = rows(f"SELECT id, {', '.join(FOOD_KEYS)} FROM foods WHERE owner_id = ? "
                     "OR id IN (SELECT food_id FROM entries WHERE user_id = ?) OR id IN (SELECT i.food_id FROM dish_items i "
                     "JOIN foods d ON d.id = i.dish_id WHERE d.owner_id = ?) ORDER BY id", user_id, user_id, user_id)
    return {
        "app": "yaziou", "format": FORMAT,
        "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        **user,
        "profile": profile[0] if profile else None,
        "weights": rows("SELECT date, kg FROM weights WHERE user_id = ? ORDER BY date", user_id),
        "day_goals": rows("SELECT date, kcal FROM day_goals WHERE user_id = ? ORDER BY date", user_id),
        "foods": food_rows,
        "dish_items": rows("SELECT i.dish_id, i.food_id, i.unit, i.quantity FROM dish_items i JOIN foods d ON d.id = i.dish_id "
                           "WHERE d.owner_id = ? ORDER BY i.dish_id, i.position", user_id),
        "sports": rows("SELECT date, sport, minutes, kcal FROM sports WHERE user_id = ? ORDER BY id", user_id),
        "activity": rows("SELECT date, kcal, fetched_at FROM activity WHERE user_id = ? ORDER BY date", user_id),
        "entries": rows(f"SELECT food_id, {', '.join(ENTRY_KEYS)} FROM entries WHERE user_id = ? ORDER BY id", user_id),
    }


class Invalid(ValueError):
    pass


def _check(condition):
    if not condition:
        raise Invalid


def _num(value, low, high, optional=False):
    if value is None and optional:
        return None
    _check(isinstance(value, (int, float)) and not isinstance(value, bool))
    _check(math.isfinite(value) and low <= value <= high)
    return value


def _text(value, limit, optional=False):
    if value is None and optional:
        return None
    _check(isinstance(value, str))
    return value[:limit]


def _day(value):
    _check(isinstance(value, str) and len(value) == 10)
    date.fromisoformat(value)
    return value


def _list(value, limit):
    _check(isinstance(value, list) and len(value) <= limit and all(isinstance(v, dict) for v in value))
    return value


def import_data(conn, user_id, data):
    """Remplace toutes les données du compte. Lève Invalid ; l'appelant annule alors la transaction."""
    try:
        return _import(conn, user_id, data)
    except (KeyError, TypeError, ValueError) as error:
        raise Invalid from error


def _import(conn, user_id, data):
    _check(isinstance(data, dict) and data.get("app") == "yaziou" and data.get("format") == FORMAT)
    for table in ("entries", "day_goals", "weights", "profiles", "activity", "sports"):
        conn.execute(f"DELETE FROM {table} WHERE user_id = ?", (user_id,))
    conn.execute("DELETE FROM dish_items WHERE dish_id IN (SELECT id FROM foods WHERE owner_id = ?)", (user_id,))
    conn.execute("DELETE FROM foods WHERE owner_id = ?", (user_id,))

    p = data["profile"]
    if p is not None:
        _check(p["sex"] in ("m", "f"))
        conn.execute(
            f"INSERT INTO profiles (user_id, {', '.join(PROFILE_KEYS)}) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (user_id, p["sex"], int(_num(p["birth_year"], 1900, date.today().year)), _num(p["height_cm"], 100, 250),
             _num(p["start_weight"], 30, 300), _num(p["target_weight"], 30, 300), int(_num(p["deficit"], 0, 1000)),
             _day(p["target_date"]), _num(p.get("kcal_manual"), 800, 6000, optional=True),
             "gain" if p.get("mode") == "gain" else "loss"))
    for w in _list(data["weights"], 40000):
        conn.execute("INSERT OR REPLACE INTO weights VALUES (?, ?, ?)", (user_id, _day(w["date"]), _num(w["kg"], 30, 300)))
    for g in _list(data["day_goals"], 40000):
        conn.execute("INSERT OR REPLACE INTO day_goals VALUES (?, ?, ?)",
                     (user_id, _day(g["date"]), int(_num(g["kcal"], 0, 20000))))

    for s in _list(data.get("sports", []), 40000):  # absent des exports antérieurs à la 1.4.4
        _check(isinstance(s["sport"], str) and re.fullmatch(r"[a-z_]{2,40}", s["sport"]))
        conn.execute("INSERT INTO sports (user_id, date, sport, minutes, kcal) VALUES (?, ?, ?, ?, ?)",
                     (user_id, _day(s["date"]), s["sport"], round(_num(s["minutes"], 1, 1440)), round(_num(s["kcal"], 0, 10000))))
    for a in _list(data.get("activity", []), 40000):  # absent des exports antérieurs à la 1.2.0
        conn.execute("INSERT OR REPLACE INTO activity VALUES (?, ?, ?, ?)",
                     (user_id, _day(a["date"]), int(_num(a["kcal"], 0, 10000)), int(_num(a["fetched_at"], 0, 2 ** 40))))

    ids = {}
    for f in _list(data["foods"], 20000):
        source = f["source"]
        _check(source in ("generic", "off", "custom"))
        code = _text(f.get("code"), 200, optional=True)
        if source != "custom" and code:
            row = conn.execute("SELECT id FROM foods WHERE code = ? AND owner_id IS NULL", (code,)).fetchone()
            if row:
                ids[f["id"]] = row["id"]
                continue
        # Aliment inconnu ici : copie privée, le cache partagé n'est jamais alimenté par un fichier.
        name, name_en = _text(f["name"], 120), _text(f.get("name_en"), 120, optional=True)
        cursor = conn.execute(
            "INSERT INTO foods (source, owner_id, name, name_en, brand, search_name, icon, kcal, protein, carbs, fat, "
            "unit_label, unit_grams, portion_only, deleted, liquid, is_dish) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            ("custom" if source == "custom" else "off", user_id, name, name_en, _text(f.get("brand") or "", 60),
             foods.normalize(f"{name} {name_en or ''}"), _text(f["icon"], 8), _num(f["kcal"], 0, 5000),
             _num(f["protein"], 0, 500), _num(f["carbs"], 0, 500), _num(f["fat"], 0, 500),
             _text(f.get("unit_label"), 30, optional=True), _num(f.get("unit_grams"), 0.1, 250000, optional=True),
             int(bool(f.get("portion_only"))), int(bool(f.get("deleted"))), int(bool(f.get("liquid"))), int(bool(f.get("is_dish")) and source == "custom")))
        ids[f["id"]] = cursor.lastrowid

    positions = {}
    for item in _list(data.get("dish_items", []), 100000):  # absent des exports antérieurs à la 1.4.0
        dish = ids[item["dish_id"]]
        _check(item["unit"] in ("g", "unit"))
        _check(conn.execute("SELECT 1 FROM foods WHERE id = ? AND owner_id = ? AND is_dish = 1", (dish, user_id)).fetchone())
        positions[dish] = positions.get(dish, -1) + 1
        conn.execute("INSERT INTO dish_items VALUES (?, ?, ?, ?, ?)",
                     (dish, ids[item["food_id"]], positions[dish], item["unit"], _num(item["quantity"], 0.25, 5000)))

    entries = _list(data["entries"], 100000)
    for e in entries:
        _check(e["meal"] in MEALS and e["unit"] in ("g", "unit"))
        conn.execute(
            f"INSERT INTO entries (user_id, food_id, {', '.join(ENTRY_KEYS)}) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (user_id, ids[e["food_id"]], _day(e["date"]), e["meal"], e["unit"], _num(e["quantity"], 0.25, 5000),
             *(_num(e[key], 0, 100000) for key in ("kcal", "protein", "carbs", "fat"))))
    return {"entries": len(entries), "weights": len(data["weights"])}

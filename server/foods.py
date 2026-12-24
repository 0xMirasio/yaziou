import html
import json
import logging
import math
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

import db
import generic_foods

SEARCH_URL = "https://search.openfoodfacts.org/search"
LEGACY_URL = "https://fr.openfoodfacts.org/cgi/search.pl"
PRODUCT_URL = "https://world.openfoodfacts.org/api/v2/product/"
USER_AGENT = "Yaziou/1.0"
FIELDS = ("code,product_name,product_name_fr,brands,nutriments,serving_quantity,categories_tags,"
          "quantity,serving_size,product_quantity_unit,serving_quantity_unit")

ICONS = [("chocolat", "🍫"), ("barre", "🍫"), ("biscuit", "🍪"), ("yaourt", "🥣"), ("yogurt", "🥣"),
         ("fromage", "🧀"), ("cheese", "🧀"), ("boisson", "🥤"), ("beverage", "🥤"), ("pizza", "🍕"),
         ("pain", "🍞"), ("bread", "🍞"), ("cereal", "🥣"), ("viande", "🥩"), ("meat", "🥩"),
         ("poisson", "🐟"), ("fish", "🐟"), ("fruit", "🍎"), ("legume", "🥦"), ("vegetable", "🥦"),
         ("glace", "🍦"), ("pasta", "🍝"), ("sauce", "🥫")]


def normalize(text):
    text = text.replace("œ", "oe").replace("Œ", "oe").replace("æ", "ae")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return " ".join(re.findall(r"[a-z0-9]+", text))


def seed(conn):
    """Charge la base livrée. Une ligne avec code-barres ne remplace pas une fiche déjà rafraîchie en ligne."""
    generic, products = [], []
    for row in generic_foods.rows():
        row["search"] = normalize(f"{row['name']} {row['name_en'] or ''}")
        if row["barcode"]:
            products.append({**row, "code": f"off:{row['barcode']}"})
        else:
            generic.append({**row, "code": f"gen:{normalize(row['name'])}"})
    insert = ("INSERT INTO foods (source, code, name, name_en, brand, search_name, icon, kcal, protein, carbs, fat, "
              "unit_label, unit_grams, liquid) VALUES ('{}', :code, :name, :name_en, :brand, :search, :icon, :kcal, "
              ":protein, :carbs, :fat, :unit_label, :unit_grams, :liquid) ON CONFLICT(code) DO ")
    conn.executemany(insert.format("generic") + "UPDATE SET name=excluded.name, name_en=excluded.name_en, "
                     "search_name=excluded.search_name, icon=excluded.icon, kcal=excluded.kcal, protein=excluded.protein, "
                     "carbs=excluded.carbs, fat=excluded.fat, unit_label=excluded.unit_label, "
                     "unit_grams=excluded.unit_grams, liquid=excluded.liquid", generic)
    conn.executemany(insert.format("off") + "UPDATE SET liquid=excluded.liquid WHERE foods.liquid IS NULL", products)


def public(row):
    keys = ("id", "source", "name", "name_en", "brand", "icon", "kcal", "protein", "carbs", "fat",
            "unit_label", "unit_grams", "portion_only")
    return {**{key: row[key] for key in keys}, "liquid": bool(row["liquid"]), "is_dish": bool(row["is_dish"])}


# Dernière quantité saisie par l'utilisateur, proposée par défaut.
_WITH_HISTORY = """
SELECT f.*, h.uses, h.last_id, e.unit AS last_unit, e.quantity AS last_quantity
FROM foods f
LEFT JOIN (SELECT food_id, COUNT(*) AS uses, MAX(id) AS last_id FROM entries WHERE user_id = :user GROUP BY food_id) h
       ON h.food_id = f.id
LEFT JOIN entries e ON e.id = h.last_id
WHERE f.deleted = 0 AND (f.owner_id IS NULL OR f.owner_id = :user)
"""


def with_history(row):
    item = public(row)
    if row["last_unit"]:
        item["last"] = {"unit": row["last_unit"], "quantity": row["last_quantity"]}
    return item


def history(conn, user_id, limit=40):
    rows = conn.execute(_WITH_HISTORY + " AND h.uses IS NOT NULL ORDER BY h.last_id DESC LIMIT :limit",
                        {"user": user_id, "limit": limit})
    return [with_history(r) for r in rows]


def custom(conn, user_id):
    rows = conn.execute(_WITH_HISTORY + " AND f.source = 'custom' ORDER BY f.search_name", {"user": user_id})
    return [with_history(r) for r in rows]


def search_local(conn, user_id, query, limit=50):
    words = normalize(query).split()[:6]
    if not words:
        return []
    sql = _WITH_HISTORY
    params = {"user": user_id, "limit": limit, "prefix": " ".join(words) + "%", "word": f"% {words[0]}%", "exact": " ".join(words) + " %"}
    for i, word in enumerate(words):
        sql += f" AND (f.search_name || ' ' || lower(f.brand)) LIKE :w{i}"
        params[f"w{i}"] = f"%{word}%"
    # Déjà utilisé, puis nom qui commence par la saisie, puis mot entier (« riz » avant « chorizo »).
    sql += (" ORDER BY COALESCE(h.uses, 0) DESC, ((f.search_name || ' ') LIKE :exact) DESC, (f.search_name LIKE :prefix) DESC,"
            " ((' ' || f.search_name || ' ' || lower(f.brand)) LIKE :word) DESC, (f.source != 'off') DESC,"
            " length(f.name) LIMIT :limit")
    return [with_history(r) for r in conn.execute(sql, params)]


def _number(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def is_liquid(product):
    for key in ("product_quantity_unit", "serving_quantity_unit"):
        unit = str(product.get(key) or "").lower()
        if unit in ("ml", "g"):
            return unit == "ml"
    sizes = f"{product.get('quantity') or ''} {product.get('serving_size') or ''}".lower()
    if re.search(r"\d\s*(ml|cl|l)\b", sizes):
        return True
    if re.search(r"\d\s*(g|kg)\b", sizes):
        return False
    return "en:beverages" in (product.get("categories_tags") or [])


def parse_product(product):
    """Convertit un produit Open Food Facts, ou None s'il est inexploitable."""
    if not isinstance(product, dict):
        return None
    nutriments = product.get("nutriments") or {}
    name = html.unescape(str(product.get("product_name_fr") or product.get("product_name") or "")).strip()[:120]
    code = str(product.get("code") or "").strip()[:32]
    kcal = _number(nutriments.get("energy-kcal_100g"))
    if kcal is None:
        kj = _number(nutriments.get("energy_100g") or nutriments.get("energy-kj_100g"))
        kcal = kj / 4.184 if kj is not None else None
    if not name or not code or kcal is None or not 0 <= kcal <= 950:
        return None
    brands = product.get("brands") or ""
    if isinstance(brands, list):
        brands = ", ".join(brands)
    brand = html.unescape(str(brands)).split(",")[0].replace("xx:", "").strip()[:60]
    grams = _number(product.get("serving_quantity"))
    if grams is not None and (not 1 <= grams <= 1000 or grams == 100):
        grams = None
    haystack = normalize(name + " " + " ".join(product.get("categories_tags") or []))
    icon = next((emoji for key, emoji in ICONS if key in haystack), "🛒")
    macro = lambda key: min(max(_number(nutriments.get(key)) or 0, 0), 100)
    return {"code": f"off:{code}", "name": name, "brand": brand, "icon": icon, "kcal": round(kcal, 1),
            "protein": macro("proteins_100g"), "carbs": macro("carbohydrates_100g"), "fat": macro("fat_100g"),
            "unit_label": "part" if grams else None, "unit_grams": grams,
            "liquid": is_liquid(product)}


def _get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=8) as response:
        return json.load(response)


def fetch_online(query):
    """Interroge Open Food Facts. Lève OSError si aucun service ne répond."""
    query = query.strip()
    if re.fullmatch(r"\d{8,14}", query):
        try:
            data = _get_json(f"{PRODUCT_URL}{query}.json?fields={FIELDS}")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return []
            raise
        product = parse_product(data.get("product"))
        return [product] if product else []
    words = " ".join(normalize(query).split()[:8])
    if not words:
        return []
    try:
        params = {"q": f'{words} countries:"en:france"', "page_size": 30, "langs": "fr", "fields": FIELDS}
        raw = _get_json(f"{SEARCH_URL}?{urllib.parse.urlencode(params)}")["hits"]
    except (OSError, ValueError, KeyError) as error:
        logging.warning("recherche Open Food Facts : %s, repli sur l'ancienne API", error)
        params = {"search_terms": words, "search_simple": 1, "action": "process", "json": 1,
                  "page_size": 30, "fields": FIELDS}
        try:
            raw = _get_json(f"{LEGACY_URL}?{urllib.parse.urlencode(params)}")["products"]
        except (ValueError, KeyError) as bad:
            raise OSError("réponse Open Food Facts invalide") from bad
    return [p for p in map(parse_product, raw) if p]


def backfill_liquids():
    """Détermine les boissons parmi les produits mis en cache avant que l'information soit enregistrée."""
    with db.session() as conn:
        codes = [r["code"] for r in conn.execute("SELECT code FROM foods WHERE source = 'off' AND liquid IS NULL "
                                                 "AND code LIKE 'off:%'")]
    for code in codes:
        try:
            data = _get_json(f"{PRODUCT_URL}{urllib.parse.quote(code[4:])}.json?fields={FIELDS}")
            with db.session() as conn:
                conn.execute("UPDATE foods SET liquid = ? WHERE code = ?", (is_liquid(data.get("product") or {}), code))
        except (OSError, ValueError) as error:
            logging.warning("boisson ? %s : %s", code, error)
            if getattr(error, "code", None) == 429:
                return  # limite atteinte : la suite au prochain démarrage
        time.sleep(4)  # limite de débit du service public


def store(conn, products):
    """Met en cache les produits (utile à l'autocomplétion) et renvoie leurs fiches."""
    result = []
    for p in products:
        conn.execute(
            "INSERT INTO foods (source, code, name, brand, search_name, icon, kcal, protein, carbs, fat, unit_label, unit_grams, liquid) "
            "VALUES ('off', :code, :name, :brand, :search, :icon, :kcal, :protein, :carbs, :fat, :unit_label, :unit_grams, :liquid) "
            "ON CONFLICT(code) DO UPDATE SET name=excluded.name, brand=excluded.brand, search_name=excluded.search_name, "
            "kcal=excluded.kcal, protein=excluded.protein, carbs=excluded.carbs, fat=excluded.fat, "
            "unit_label=excluded.unit_label, unit_grams=excluded.unit_grams, liquid=excluded.liquid",
            {**p, "search": normalize(p["name"])})
        result.append(public(conn.execute("SELECT * FROM foods WHERE code = ?", (p["code"],)).fetchone()))
    return result

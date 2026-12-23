"""Garmin Connect, accès « Personal API » : chaque utilisateur fournit sa propre clé.

Protocole repris du client officiel github.com/garmin/connect-personal-api-python :
la clé s'échange contre un jeton (JWT en texte brut) valable 24 h.
"""
import base64
import json
import logging
import math
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

import db

BASE_URL = os.environ.get("GARMIN_BASE_URL", "https://personal.connectapi.garmin.com")
TOKEN_PATH = "/personalapitoken-service/personal-api/personal-api-key/token"
SUMMARY_PATH = "/usersummary-service/v2/dailysummaries"


class GarminError(Exception):
    """`kind` : "key" (clé refusée ou expirée), "unavailable" ou "format"."""

    def __init__(self, kind):
        super().__init__(kind)
        self.kind = kind


def _cipher():
    path = Path(db.DB_PATH).parent / "secret.key"
    if not path.exists():
        with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as handle:
            handle.write(Fernet.generate_key())
    return Fernet(path.read_bytes())


def encrypt(text):
    return _cipher().encrypt(text.encode())


def decrypt(blob):
    try:
        return _cipher().decrypt(blob).decode()
    except InvalidToken as error:  # secret perdu (base restaurée) : la clé est à ressaisir
        raise GarminError("key") from error


def _call(path, authorization, method="GET"):
    request = urllib.request.Request(BASE_URL + path, method=method, data=b"" if method == "POST" else None,
                                     headers={"Authorization": authorization, "Accept": "*/*", "User-Agent": "Yaziou/1.2"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.read(2_000_000).decode()
    except urllib.error.HTTPError as error:
        logging.warning("Garmin %s : HTTP %s", path.split("?")[0], error.code)
        raise GarminError("key" if error.code in (401, 403) else "unavailable") from error
    except (OSError, UnicodeDecodeError) as error:
        logging.warning("Garmin %s : %s", path.split("?")[0], error)
        raise GarminError("unavailable") from error


def request_token(api_key):
    token = _call(TOKEN_PATH, f"ApiKey {api_key}", "POST").strip()
    if not re.fullmatch(r"[\w-]+\.[\w-]+\.[\w-]+", token):
        raise GarminError("format")
    return token


def expires_at(token):
    try:
        payload = token.split(".")[1]
        return float(json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))["exp"])
    except (IndexError, KeyError, TypeError, ValueError):
        return 0


def _walk(node, path=()):
    if isinstance(node, dict):
        yield path, node
        for key, value in node.items():
            yield from _walk(value, path + (str(key),))
    elif isinstance(node, list):
        for value in node:
            yield from _walk(value, path)


def active_calories(data, day):
    """Calories actives du jour. Garmin ne documente pas les noms de champs : on cherche, sans deviner
    à partir d'un total. Renvoie None si aucun champ « actif » n'est présent."""
    scopes = [node for _, node in _walk(data) if node.get("calendarDate") == day]
    if not scopes:
        if any("calendarDate" in node for _, node in _walk(data)):
            return 0  # Garmin n'a rien pour ce jour
        scopes = [data]
    found = []
    for scope in scopes:
        for path, node in _walk(scope):
            for key, value in node.items():
                name = ".".join(path + (str(key),)).lower()
                if (isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)
                        and re.search(r"active[^.]*(kilo)?calories|calories[^.]*\.active[^.]*$", name)
                        and not re.search(r"goal|bmr|total|consumed|remaining|time|second|duration", name)):
                    found.append((len(path), value))
    if found:
        return round(min(max(min(found, key=lambda item: item[0])[1], 0), 10000))
    if data in ([], {}):
        return 0
    return None


def fetch(token, day):
    query = urllib.parse.urlencode({"startDate": day, "endDate": day})
    try:
        data = json.loads(_call(f"{SUMMARY_PATH}?{query}", f"Bearer {token}"))
    except ValueError as error:
        raise GarminError("format") from error
    kcal = active_calories(data, day)
    if kcal is None:
        # Noms des champs seulement, jamais les valeurs : ce sont des données de santé.
        names = sorted({".".join(path + (str(key),)) for path, node in _walk(data) for key in node})
        logging.warning("Garmin : calories actives introuvables, champs reçus : %s", ", ".join(names)[:3000])
        raise GarminError("format")
    return kcal


def sync(user_id, day):
    """Lit les calories actives chez Garmin et les enregistre. Renvoie (kcal, a_changé)."""
    with db.session() as conn:
        row = conn.execute("SELECT * FROM garmin WHERE user_id = ?", (user_id,)).fetchone()
    if not row:
        raise GarminError("key")
    try:
        token = decrypt(row["token"]) if row["token"] else ""
        if expires_at(token) < time.time() + 300:
            token = request_token(decrypt(row["api_key"]))
            with db.session() as conn:
                conn.execute("UPDATE garmin SET token = ? WHERE user_id = ?", (encrypt(token), user_id))
        kcal = fetch(token, day)
    except GarminError as error:
        with db.session() as conn:
            conn.execute("UPDATE garmin SET error = ?, token = CASE WHEN ? = 'key' THEN NULL ELSE token END "
                         "WHERE user_id = ?", (error.kind, error.kind, user_id))
        raise
    with db.session() as conn:
        old = conn.execute("SELECT kcal FROM activity WHERE user_id = ? AND date = ?", (user_id, day)).fetchone()
        # Le compte a pu être déconnecté pendant l'appel.
        if conn.execute("SELECT 1 FROM garmin WHERE user_id = ?", (user_id,)).fetchone():
            conn.execute("INSERT OR REPLACE INTO activity VALUES (?, ?, ?, ?)", (user_id, day, kcal, int(time.time())))
            conn.execute("UPDATE garmin SET error = NULL WHERE user_id = ?", (user_id,))
    return kcal, (old["kcal"] if old else 0) != kcal

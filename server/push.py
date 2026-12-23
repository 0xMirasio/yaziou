"""Notifications Web Push et rappels quotidiens des repas."""
import base64
import json
import logging
import os
import threading
import time
from datetime import datetime, timedelta, timezone
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec
from pywebpush import WebPushException, webpush

import db

SUBJECT = os.environ.get("VAPID_SUBJECT", "https://yaziou.duckdns.org")
# Le serveur n'envoie de requêtes qu'aux services push des navigateurs.
PUSH_HOSTS = (".push.apple.com", "fcm.googleapis.com", ".push.services.mozilla.com", ".notify.windows.com")
REMINDERS = {"noon": 13, "evening": 20}
# Passé ce délai (serveur arrêté, par exemple) le rappel n'a plus de sens.
LATE = timedelta(minutes=30)

TEXTS = {
    "fr": {"noon": "Pensez à ajouter votre déjeuner 🍝", "evening": "Pensez à ajouter votre dîner 🥗",
           "test": "Notification de test : tout fonctionne ✅"},
    "en": {"noon": "Remember to log your lunch 🍝", "evening": "Remember to log your dinner 🥗",
           "test": "Test notification: everything works ✅"},
}


def b64(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def allowed_endpoint(endpoint):
    url = urlsplit(endpoint)
    host = url.hostname or ""
    return (url.scheme == "https" and url.port in (None, 443) and not url.username
            and any(host.endswith(h) if h.startswith(".") else host == h for h in PUSH_HOSTS))


def init(conn):
    """Crée une fois pour toutes la paire de clés VAPID (en base, donc sauvegardée avec elle)."""
    number = ec.generate_private_key(ec.SECP256R1()).private_numbers().private_value
    conn.execute("INSERT OR IGNORE INTO settings VALUES ('vapid_private', ?)", (b64(number.to_bytes(32, "big")),))


def private_key(conn):
    return conn.execute("SELECT value FROM settings WHERE key = 'vapid_private'").fetchone()["value"]


def public_key(conn):
    raw = private_key(conn) + "=="
    key = ec.derive_private_key(int.from_bytes(base64.urlsafe_b64decode(raw), "big"), ec.SECP256R1())
    return b64(key.public_key().public_bytes(serialization.Encoding.X962,
                                             serialization.PublicFormat.UncompressedPoint))


def send(key, subscription, lang, kind):
    """Renvoie "sent", "gone" (abonnement mort, à supprimer) ou "failed"."""
    text = TEXTS.get(lang, TEXTS["fr"])[kind]
    try:
        webpush(
            subscription_info={"endpoint": subscription["endpoint"],
                               "keys": {"p256dh": subscription["p256dh"], "auth": subscription["auth"]}},
            # Sans tag, chaque test s'affiche au lieu de remplacer le précédent.
            data=json.dumps({"title": "Yaziou", "body": text, "tag": None if kind == "test" else kind}),
            # Sans urgence haute, l'envoi peut être différé (économie d'énergie).
            headers={"Urgency": "high"},
            vapid_private_key=key, vapid_claims={"sub": SUBJECT}, ttl=3600, timeout=10)
        return "sent"
    except WebPushException as error:
        status = getattr(error.response, "status_code", None)
        logging.warning("push refusé (%s) : %s", status, getattr(error.response, "text", error)[:200])
        return "gone" if status in (404, 410) else "failed"
    except Exception:
        logging.exception("envoi push impossible")
        return "failed"


def due(kind, zone, last_sent, now_utc):
    """Date locale si le rappel est à envoyer maintenant, sinon None."""
    local = now_utc.astimezone(ZoneInfo(zone))
    scheduled = local.replace(hour=REMINDERS[kind], minute=0, second=0, microsecond=0)
    today = local.date().isoformat()
    return today if last_sent != today and scheduled <= local < scheduled + LATE else None


def run_reminders(now_utc):
    with db.session() as conn:
        key = private_key(conn)
        rows = conn.execute("SELECT p.*, u.lang FROM push_subscriptions p JOIN users u ON u.id = p.user_id "
                            "WHERE p.noon = 1 OR p.evening = 1").fetchall()
    for row in rows:
        for kind in REMINDERS:
            today = row[kind] and due(kind, row["timezone"], row[f"last_{kind}"], now_utc)
            if not today:
                continue
            # Marqué avant l'envoi : mieux vaut un rappel manqué qu'un rappel répété.
            with db.session() as conn:
                conn.execute(f"UPDATE push_subscriptions SET last_{kind} = ? WHERE endpoint = ?", (today, row["endpoint"]))
            if send(key, row, row["lang"], kind) == "gone":
                with db.session() as conn:
                    conn.execute("DELETE FROM push_subscriptions WHERE endpoint = ?", (row["endpoint"],))


def start_scheduler():
    def loop():
        while True:
            try:
                run_reminders(datetime.now(timezone.utc))
            except Exception:
                logging.exception("rappels")
            time.sleep(30)

    threading.Thread(target=loop, daemon=True, name="reminders").start()

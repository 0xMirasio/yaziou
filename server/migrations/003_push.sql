CREATE TABLE settings (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

-- Un abonnement par appareil ; last_* évite d'envoyer deux fois le rappel du jour.
CREATE TABLE push_subscriptions (
    endpoint     TEXT PRIMARY KEY,
    user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    p256dh       TEXT NOT NULL,
    auth         TEXT NOT NULL,
    timezone     TEXT NOT NULL,
    noon         INTEGER NOT NULL DEFAULT 0,
    evening      INTEGER NOT NULL DEFAULT 0,
    last_noon    TEXT,
    last_evening TEXT
);

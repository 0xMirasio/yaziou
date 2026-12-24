-- Jeton permettant à une IA d'ajouter un plat au journal (et rien d'autre).
-- Haché pour l'authentification, chiffré pour pouvoir recopier le prompt.
CREATE TABLE ai_tokens (
    user_id      INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    token_hash   TEXT NOT NULL UNIQUE,
    token        BLOB NOT NULL,
    timezone     TEXT NOT NULL,
    last_request TEXT,
    last_reply   TEXT,
    last_at      REAL NOT NULL DEFAULT 0
);

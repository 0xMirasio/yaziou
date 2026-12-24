-- Jeton en lecture seule du widget : résumé du jour, rien d'autre.
CREATE TABLE widget_tokens (
    user_id    INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    token_hash TEXT NOT NULL UNIQUE,
    token      BLOB NOT NULL
);

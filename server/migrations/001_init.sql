CREATE TABLE users (
    id            INTEGER PRIMARY KEY,
    username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE sessions (
    token_hash TEXT PRIMARY KEY,
    user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    expires_at INTEGER NOT NULL
);

CREATE TABLE profiles (
    user_id       INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    sex           TEXT NOT NULL CHECK (sex IN ('m', 'f')),
    birth_year    INTEGER NOT NULL,
    height_cm     REAL NOT NULL,
    start_weight  REAL NOT NULL,
    target_weight REAL NOT NULL,
    deficit       INTEGER NOT NULL DEFAULT 300,
    target_date   TEXT NOT NULL
);

CREATE TABLE weights (
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    date    TEXT NOT NULL,
    kg      REAL NOT NULL,
    PRIMARY KEY (user_id, date)
);

-- Valeurs nutritionnelles pour 100 g. Un aliment "portion_only" n'a pas de poids connu :
-- ses valeurs valent pour une portion (unit_grams = 100).
CREATE TABLE foods (
    id           INTEGER PRIMARY KEY,
    source       TEXT NOT NULL CHECK (source IN ('generic', 'off', 'custom')),
    owner_id     INTEGER REFERENCES users(id) ON DELETE CASCADE,
    code         TEXT UNIQUE,
    name         TEXT NOT NULL,
    brand        TEXT NOT NULL DEFAULT '',
    search_name  TEXT NOT NULL,
    icon         TEXT NOT NULL DEFAULT '🍽️',
    kcal         REAL NOT NULL,
    protein      REAL NOT NULL DEFAULT 0,
    carbs        REAL NOT NULL DEFAULT 0,
    fat          REAL NOT NULL DEFAULT 0,
    unit_label   TEXT,
    unit_grams   REAL,
    portion_only INTEGER NOT NULL DEFAULT 0,
    deleted      INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX foods_search ON foods (search_name);

-- Les valeurs sont figées à la saisie : modifier un aliment ne réécrit pas l'historique.
CREATE TABLE entries (
    id       INTEGER PRIMARY KEY,
    user_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    food_id  INTEGER NOT NULL REFERENCES foods(id),
    date     TEXT NOT NULL,
    meal     TEXT NOT NULL CHECK (meal IN ('breakfast', 'lunch', 'dinner', 'snack')),
    unit     TEXT NOT NULL CHECK (unit IN ('g', 'unit')),
    quantity REAL NOT NULL,
    kcal     REAL NOT NULL,
    protein  REAL NOT NULL,
    carbs    REAL NOT NULL,
    fat      REAL NOT NULL
);
CREATE INDEX entries_user_date ON entries (user_id, date);

-- Objectif en vigueur un jour donné.
CREATE TABLE day_goals (
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    date    TEXT NOT NULL,
    kcal    INTEGER NOT NULL,
    PRIMARY KEY (user_id, date)
);

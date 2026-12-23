-- La clé API est chiffrée avec un secret conservé hors de la base (et donc hors des sauvegardes).
CREATE TABLE garmin (
    user_id   INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    api_key   BLOB NOT NULL,
    token     BLOB,
    linked_on TEXT NOT NULL,
    error     TEXT
);

-- Calories actives d'une journée ; conservées même si le compte Garmin est déconnecté ensuite.
CREATE TABLE activity (
    user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    date       TEXT NOT NULL,
    kcal       INTEGER NOT NULL,
    fetched_at INTEGER NOT NULL,
    PRIMARY KEY (user_id, date)
);

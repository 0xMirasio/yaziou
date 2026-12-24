-- Activités sportives saisies à la main. `sport` est la clé du catalogue côté client.
CREATE TABLE sports (
    id      INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    date    TEXT NOT NULL,
    sport   TEXT NOT NULL,
    minutes INTEGER NOT NULL,
    kcal    INTEGER NOT NULL
);
CREATE INDEX sports_user_date ON sports (user_id, date);

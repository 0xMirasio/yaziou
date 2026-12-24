-- 'loss' : deficit est retiré de la dépense ; 'gain' (prise de masse) : il s'y ajoute.
ALTER TABLE profiles ADD COLUMN mode TEXT NOT NULL DEFAULT 'loss' CHECK (mode IN ('loss', 'gain'));
ALTER TABLE foods ADD COLUMN is_dish INTEGER NOT NULL DEFAULT 0;

-- Composition d'un plat. Ses valeurs nutritionnelles sont calculées à l'enregistrement.
CREATE TABLE dish_items (
    dish_id  INTEGER NOT NULL REFERENCES foods(id) ON DELETE CASCADE,
    food_id  INTEGER NOT NULL REFERENCES foods(id),
    position INTEGER NOT NULL,
    unit     TEXT NOT NULL CHECK (unit IN ('g', 'unit')),
    quantity REAL NOT NULL,
    PRIMARY KEY (dish_id, position)
);

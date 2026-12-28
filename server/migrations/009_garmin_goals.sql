-- Jusqu'à la 1.4.4, relier Garmin abaissait l'objectif de base. Les objectifs figés depuis la liaison sont recalculés.
DELETE FROM day_goals WHERE date >= (SELECT linked_on FROM garmin WHERE garmin.user_id = day_goals.user_id);

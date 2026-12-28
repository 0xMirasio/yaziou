"""Objectifs : Mifflin-St Jeor, moins le déficit (perte) ou plus le surplus (prise de masse) choisi.

On suppose une activité légère. Le sport saisi et les calories actives Garmin s'ajoutent jour par jour à cette
base, qui reste la même : toute activité ajoutée augmente donc l'objectif du jour."""
from datetime import date

ACTIVITY = 1.375
MIN_KCAL = {"m": 1500, "f": 1200}


def targets(profile, weight_kg):
    age = date.today().year - profile["birth_year"]
    bmr = 10 * weight_kg + 6.25 * profile["height_cm"] - 5 * age + (5 if profile["sex"] == "m" else -161)
    tdee = bmr * ACTIVITY
    # Perte de poids : on retire le déficit ; prise de masse : on ajoute le surplus.
    raw = tdee + profile["deficit"] if profile["mode"] == "gain" else tdee - profile["deficit"]
    floor = MIN_KCAL[profile["sex"]]
    auto, manual = round(max(raw, floor)), profile["kcal_manual"]
    return {"bmr": round(bmr), "tdee": round(tdee), "kcal": manual or auto, "auto_kcal": auto,
            "min_kcal": floor, "floored": raw < floor}


def macros(kcal, mode="loss", weight_kg=70):
    """Perte : 50 % glucides, 20 % protéines, 30 % lipides.
    Prise de masse : 1,8 g de protéines par kg (plage usuelle 1,6 à 2,2), 25 % de lipides, le reste en glucides."""
    if mode != "gain":
        return {"carbs": round(kcal * 0.50 / 4), "protein": round(kcal * 0.20 / 4), "fat": round(kcal * 0.30 / 9)}
    protein = min(1.8 * weight_kg, kcal * 0.35 / 4)
    fat = kcal * 0.25 / 9
    return {"carbs": round((kcal - 4 * protein - 9 * fat) / 4), "protein": round(protein), "fat": round(fat)}


def meal_goals(kcal, sport=0):
    """Le sport saisi s'ajoute par moitié au déjeuner et au dîner."""
    half, lunch_bonus = round(kcal / 2), sport // 2
    return {"breakfast": 0, "lunch": half + lunch_bonus, "dinner": half + sport - lunch_bonus, "snack": 0}

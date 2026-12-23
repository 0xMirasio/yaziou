"""Objectifs : Mifflin-St Jeor, activité légère, moins le déficit choisi."""
from datetime import date

ACTIVITY = 1.375
MIN_KCAL = {"m": 1500, "f": 1200}


def targets(profile, weight_kg):
    age = date.today().year - profile["birth_year"]
    bmr = 10 * weight_kg + 6.25 * profile["height_cm"] - 5 * age + (5 if profile["sex"] == "m" else -161)
    tdee = bmr * ACTIVITY
    raw = tdee - profile["deficit"]
    floor = MIN_KCAL[profile["sex"]]
    auto, manual = round(max(raw, floor)), profile["kcal_manual"]
    return {"bmr": round(bmr), "tdee": round(tdee), "kcal": manual or auto, "auto_kcal": auto,
            "min_kcal": floor, "floored": raw < floor}


def macros(kcal):
    return {"carbs": round(kcal * 0.50 / 4), "protein": round(kcal * 0.20 / 4), "fat": round(kcal * 0.30 / 9)}


def meal_goals(kcal):
    half = round(kcal / 2)
    return {"breakfast": 0, "lunch": half, "dinner": half, "snack": 0}

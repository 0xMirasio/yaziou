"""Messages d'erreur : le texte français sert de clé."""

EN = {
    "Trop d'essais, patientez quelques minutes.": "Too many attempts, please wait a few minutes.",
    "{} : valeur attendue entre {} et {}.": "{}: expected a value between {} and {}.",
    "Date invalide.": "Invalid date.",
    "Date hors limites.": "Date out of range.",
    "Profil à configurer.": "Profile not set up yet.",
    "Unité non disponible pour cet aliment.": "Unit not available for this food.",
    "Identifiant : 3 à 40 caractères (lettres, chiffres, . _ @ + -).": "Username: 3 to 40 characters (letters, digits, . _ @ + -).",
    "Mot de passe : 8 caractères minimum.": "Password: at least 8 characters.",
    "Cet identifiant est déjà pris.": "This username is already taken.",
    "Identifiant ou mot de passe incorrect.": "Wrong username or password.",
    "Sexe à préciser.": "Please choose a sex.",
    "La date cible doit être dans le futur.": "The target date must be in the future.",
    "Mois invalide.": "Invalid month.",
    "Open Food Facts ne répond pas, réessayez.": "Open Food Facts is not responding, try again.",
    "Nom de l'aliment requis.": "Food name required.",
    "Aliment introuvable.": "Food not found.",
    "Repas inconnu.": "Unknown meal.",
    "Saisie introuvable.": "Entry not found.",
    "Requête refusée.": "Request refused.",
    "Introuvable.": "Not found.",
    "Connexion requise.": "Please sign in.",
    "Requête trop volumineuse.": "Request too large.",
    "JSON invalide.": "Invalid JSON.",
    "Erreur interne.": "Internal error.",
    "Ce fichier n'est pas un export Yaziou valide.": "This file is not a valid Yaziou export.",
    "Âge": "Age", "Taille (cm)": "Height (cm)", "Poids (kg)": "Weight (kg)", "Objectif (kg)": "Goal (kg)",
    "Déficit (kcal)": "Deficit (kcal)", "Calories": "Calories", "Protéines": "Protein", "Glucides": "Carbs",
    "Lipides": "Fat", "Quantité (g)": "Quantity (g)", "Quantité": "Quantity", "Aliment": "Food",
    "Objectif (kcal)": "Goal (kcal)",
    "Clé Garmin refusée ou expirée : générez-en une nouvelle.": "Garmin key rejected or expired: create a new one.",
    "Garmin ne répond pas, réessayez plus tard.": "Garmin is not responding, try again later.",
    "Réponse de Garmin non reconnue : calories actives introuvables.": "Unrecognised Garmin response: active calories not found.",
    "Abonnement aux notifications invalide.": "Invalid notification subscription.",
    "Activez d'abord les notifications.": "Enable notifications first.",
    "Le service de notification a refusé l'envoi.": "The notification service rejected the message.",
}


def translate(template, args, lang):
    if lang == "en":
        template = EN.get(template, template)
        args = [EN.get(a, a) if isinstance(a, str) else a for a in args]
    return template.format(*args) if args else template

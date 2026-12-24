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
    "Jeton inconnu : copiez à nouveau le prompt depuis l'onglet IA.": "Unknown token: copy the prompt again from the AI tab.",
    "Sport inconnu.": "Unknown sport.", "Durée (minutes)": "Duration (minutes)",
    "Enregistré dans Custom": "Saved to Custom", "Petit déjeuner": "Breakfast", "Déjeuner": "Lunch", "Dîner": "Dinner", "En-cas": "Snack",
    "Objectif à préciser.": "Please choose a goal.", "Surplus (kcal)": "Surplus (kcal)",
    "En prise de masse, l'objectif de poids doit être au moins égal au poids actuel.": "When bulking, the goal weight must be at least your current weight.",
    "En perte de poids, l'objectif de poids ne doit pas dépasser le poids actuel.": "When losing weight, the goal weight must not exceed your current weight.",
    "Ajoutez au moins un élément au plat.": "Add at least one item to the dish.",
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

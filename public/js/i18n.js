// Le texte français sert de clé ; EN donne sa traduction.
const EN = {
  'Pas de connexion au serveur.': 'Cannot reach the server.', 'Erreur': 'Error', 'Aujourd’hui': 'Today', 'Hier': 'Yesterday',
  'Valeur': 'Value', 'Diminuer': 'Decrease', 'Augmenter': 'Increase', 'Retour': 'Back',
  'Petit déjeuner': 'Breakfast', 'Déjeuner': 'Lunch', 'Dîner': 'Dinner', 'En-cas': 'Snacks', 'Jeûnez': 'Fast',
  'Créez votre compte pour commencer.': 'Create your account to get started.', 'Content de vous revoir.': 'Good to see you again.',
  'Identifiant ou e-mail': 'Username or email', 'Mot de passe (8 caractères min.)': 'Password (8 characters min.)', 'Mot de passe': 'Password',
  'Créer mon compte': 'Create my account', 'Se connecter': 'Sign in', 'J’ai déjà un compte': 'I already have an account', 'Créer un compte': 'Create an account',
  'Vous êtes…': 'You are…', 'Pour estimer votre métabolisme.': 'To estimate your metabolism.', 'Femme': 'Female', 'Homme': 'Male',
  'Votre âge': 'Your age', 'ans': 'years', 'Âge': 'Age', 'Votre taille': 'Your height', 'Taille': 'Height',
  'Votre poids actuel': 'Your current weight', 'Poids': 'Weight', 'Votre objectif de poids': 'Your goal weight', 'Objectif': 'Goal',
  'Déficit souhaité': 'Desired deficit', 'Calories retirées chaque jour. 300 kcal est un rythme doux.': 'Calories removed each day. 300 kcal is a gentle pace.',
  'Déficit': 'Deficit', 'Objectif pour quand ?': 'By when?', 'Date cible': 'Target date',
  'Pour atteindre {weight} kg le {date}, il faut un déficit moyen d’environ {needed} kcal par jour (vous avez choisi {chosen}).': 'To reach {weight} kg by {date}, you need an average deficit of about {needed} kcal per day (you chose {chosen}).',
  'Continuer': 'Continue', 'Calculer mon objectif': 'Calculate my goal', 'Votre objectif': 'Your goal', 'kcal par jour': 'kcal per day',
  'Métabolisme de base {bmr} · dépense estimée {tdee} (activité légère) · {word} {deficit}': 'Basal metabolism {bmr} · estimated expenditure {tdee} (light activity) · {word} {deficit}',
  'Objectif relevé au minimum conseillé de {kcal} kcal.': 'Goal raised to the recommended minimum of {kcal} kcal.',
  'C’est parti': 'Let’s go', 'Choisissez une option.': 'Choose an option.',
  'Journée passée': 'Past day', 'Maintenant': 'Now', 'Série (jours)': 'Streak (days)', 'Calendrier': 'Calendar', 'Résumé': 'Summary', 'Détails': 'Details',
  'Mangées': 'Eaten', 'En trop': 'Over', 'Restantes': 'Remaining', 'Brûlées': 'Burned', 'Glucides': 'Carbs', 'Protéines': 'Protein', 'Lipides': 'Fat', 'Calories': 'Calories',
  'Alimentation': 'Nutrition', 'Ajouter': 'Add', 'Mesuré ce jour': 'Measured that day', 'Dernière mesure': 'Last measure', 'objectif': 'goal',
  'Ajouter une mesure de poids': 'Add a weight measure', 'Ajouter des aliments': 'Add food', 'Rien pour le moment.': 'Nothing yet.',
  'Mois précédent': 'Previous month', 'Mois suivant': 'Next month', 'dans l’objectif': 'on target', 'au-dessus': 'over', 'Revenir à aujourd’hui': 'Back to today',
  'Mesure du poids': 'Weight measure', 'Date de la mesure': 'Measure date', 'Enregistrer': 'Save', 'Poids enregistré': 'Weight saved',
  'portion': 'serving', 'Grammes': 'Grams', 'Millilitres': 'Millilitres', 'Quantité en millilitres': 'Quantity in millilitres', 'Pour 100 ml': 'Per 100 ml', 'Supprimer': 'Delete', 'Quantité en grammes': 'Quantity in grams', 'Quantité': 'Quantity',
  'Modifié': 'Updated', 'Ajouté': 'Added', 'Supprimé': 'Deleted', 'Nouvel aliment': 'New food', 'Nom (ex : gratin maison)': 'Name (e.g. homemade gratin)',
  'Par portion': 'Per serving', 'Pour 100 g': 'Per 100 g', 'Calories (kcal)': 'Calories (kcal)', 'Créer': 'Create',
  'Aliment, marque ou code-barres': 'Food, brand or barcode', 'Rechercher un aliment': 'Search food', 'Créer un aliment': 'Create a food',
  'Historique': 'History', 'Mes aliments': 'My foods', 'Créez vos aliments avec le crayon ci-dessus.': 'Create your foods with the pencil above.',
  'Vos aliments déjà saisis apparaîtront ici.': 'Foods you have logged will show up here.', 'Aucun aliment connu.': 'No known food.',
  'Recherche dans Open Food Facts…': 'Searching Open Food Facts…', 'Aucun résultat. Créez l’aliment avec le crayon.': 'No result. Create the food with the pencil.',
  'Données Open Food Facts (ODbL)': 'Open Food Facts data (ODbL)', 'Supprimer « {name} » ?': 'Delete “{name}”?',
  'Aucune mesure sur cette période.': 'No measure in this period.', 'Profil': 'Profile', 'Objectif visé le': 'Target date:',
  'Poids actuel': 'Current weight', 'Depuis le début': 'Since the start', 'IMC': 'BMI', 'Évolution de l’IMC': 'BMI progress', 'Maigreur': 'Underweight', 'Normal': 'Normal', 'Surpoids': 'Overweight', 'Obèse': 'Obese', 'Maxi obèse': 'Severely obese', 'Jours saisis': 'Days logged', 'Évolution': 'Progress',
  'Période précédente': 'Previous period', 'Période suivante': 'Next period', 'Modifier mes informations': 'Edit my information', 'Se déconnecter': 'Sign out',
  'Touchez un point pour voir la valeur.': 'Tap a point to see its value.',
  'Objectif fixé à la main': 'Goal set manually', 'Objectif calculé automatiquement': 'Goal calculated automatically', 'Modifier': 'Edit',
  'Objectif calorique par jour': 'Daily calorie goal', 'Calcul automatique : {kcal} kcal': 'Automatic calculation: {kcal} kcal',
  'Sous le minimum conseillé de {kcal} kcal.': 'Below the recommended minimum of {kcal} kcal.', 'Revenir au calcul automatique': 'Back to automatic calculation',
  'Objectif enregistré': 'Goal saved', 'Paramètres': 'Settings', 'Langue': 'Language', 'Mes données': 'My data',
  'Profil, historique du poids et journal alimentaire dans un fichier JSON.': 'Profile, weight history and food diary in a JSON file.',
  'Exporter le profil (JSON)': 'Export profile (JSON)', 'Importer un profil (JSON)': 'Import profile (JSON)',
  'Importer ce fichier remplacera toutes vos données actuelles. Continuer ?': 'Importing this file will replace all your current data. Continue?',
  'Fichier JSON illisible.': 'Unreadable JSON file.', 'Import terminé : {entries} aliments, {weights} pesées.': 'Import done: {entries} food entries, {weights} weigh-ins.',
  'Notifications': 'Notifications', 'Recevez un rappel pour ajouter vos repas.': 'Get a reminder to log your meals.',
  'Sur iPhone (iOS 16.4 ou plus), ajoutez d’abord Yaziou à l’écran d’accueil puis ouvrez-le depuis son icône.': 'On iPhone (iOS 16.4 or later), first add Yaziou to your Home Screen, then open it from its icon.',
  'Activer les notifications': 'Enable notifications', 'Rappel du midi (13h)': 'Lunch reminder (1 pm)', 'Rappel du soir (20h)': 'Evening reminder (8 pm)',
  'Mode debug': 'Debug mode', 'Notifications activées': 'Notifications enabled', 'Notification envoyée': 'Notification sent',
  'Notifications refusées : autorisez-les dans les réglages du téléphone.': 'Notifications blocked: allow them in your phone settings.',
  'Données nutritionnelles : table Ciqual 2025 (Anses) et Open Food Facts (ODbL).': 'Nutrition data: Ciqual 2025 table (Anses) and Open Food Facts (ODbL).',
  'Connectez votre compte pour ajouter vos calories d’activité à l’objectif du jour.': 'Connect your account to add your activity calories to the daily goal.',
  'Créer une clé sur Garmin Connect': 'Create a key on Garmin Connect', 'Clé API personnelle': 'Personal API key', 'Connecter': 'Connect',
  'Garmin connecté': 'Garmin connected', 'Calories actives aujourd’hui : {kcal}': 'Active calories today: {kcal}', 'Pas encore synchronisé.': 'Not synced yet.',
  'Dernière synchro à {time}': 'Last sync at {time}', 'Synchroniser maintenant': 'Sync now', 'Déconnecter Garmin': 'Disconnect Garmin', 'Synchronisé : {kcal} kcal actives': 'Synced: {kcal} active kcal',
  'Objectif {base} kcal + {burned} kcal d’activité (Garmin)': 'Goal {base} kcal + {burned} activity kcal (Garmin)', '+ activité Garmin': '+ Garmin activity',
  'Métabolisme de base {bmr} · dépense hors activité {tdee} · {word} {deficit} (l’activité Garmin s’ajoute chaque jour)': 'Basal metabolism {bmr} · expenditure without activity {tdee} · {word} {deficit} (Garmin activity is added each day)',
  'Clé Garmin refusée ou expirée : générez-en une nouvelle.': 'Garmin key rejected or expired: create a new one.',
  'Garmin ne répond pas, réessayez plus tard.': 'Garmin is not responding, try again later.',
  'Réponse de Garmin non reconnue : calories actives introuvables.': 'Unrecognised Garmin response: active calories not found.',
  'Impossible de charger le lecteur.': 'Could not load the scanner.', 'Scanner un code-barres': 'Scan a barcode',
  'Démarrage de l’appareil photo…': 'Starting the camera…', 'Choisir une photo': 'Choose a photo',
  'Aucun code-barres lisible sur cette photo.': 'No readable barcode in this photo.', 'Placez le code-barres dans le cadre.': 'Place the barcode in the frame.',
  'Accès à l’appareil photo refusé : autorisez-le dans les réglages, ou choisissez une photo.': 'Camera access denied: allow it in settings, or choose a photo.',
  'Appareil photo indisponible : choisissez une photo.': 'Camera unavailable: choose a photo.',
  'Code {code} inconnu. Créez l’aliment avec le crayon.': 'Unknown code {code}. Create the food with the pencil.',
  'L’appareil photo n’envoie pas d’image ({info}). Choisissez une photo.': 'The camera sends no image ({info}). Choose a photo.',
  'Votre but ?': 'Your goal?', 'Perdre du poids': 'Lose weight', 'Prise de masse': 'Bulking', 'Perte de poids': 'Weight loss',
  'Surplus souhaité': 'Desired surplus', 'Surplus': 'Surplus', 'surplus': 'surplus', 'déficit': 'deficit',
  'Calories ajoutées chaque jour. 250 à 500 kcal limitent la prise de gras.': 'Calories added each day. 250 to 500 kcal limits fat gain.',
  'Pour atteindre {weight} kg le {date}, il faut un surplus moyen d’environ {needed} kcal par jour (vous avez choisi {chosen}).': 'To reach {weight} kg by {date}, you need an average surplus of about {needed} kcal per day (you chose {chosen}).',
  'Recherche': 'Search', 'Code-barres': 'Barcode', 'Custom': 'Custom', 'Nouveau plat': 'New dish', 'Modifier le plat': 'Edit dish',
  'Nom du plat': 'Dish name', 'Ajouter un élément': 'Add an item', 'Ajoutez les éléments qui composent le plat.': 'Add the items that make up the dish.',
  'Total du plat': 'Dish total', 'Enregistrer le plat': 'Save dish', 'Plat enregistré': 'Dish saved', 'plat': 'dish', 'Modifier {name}': 'Edit {name}',
  'Vos plats et aliments créés apparaîtront ici.': 'Your dishes and custom foods will show up here.', 'Choisir un élément': 'Choose an item',
  'Ajouter {name}': 'Add {name}',
  // unités des aliments
  'unité': 'unit', 'part': 'serving', 'mandarine': 'tangerine', 'clémentine': 'clementine', 'orange': 'orange', 'pomme': 'apple', 'poire': 'pear',
  'banane': 'banana', 'kiwi': 'kiwi', 'pêche': 'peach', 'abricot': 'apricot', 'mangue': 'mango', 'avocat': 'avocado', 'citron': 'lemon',
  'amande': 'almond', 'noix': 'walnut', 'tomate': 'tomato', 'carotte': 'carrot', 'poivron': 'pepper', 'oignon': 'onion', 'pomme de terre': 'potato',
  'tranche': 'slice', 'croissant': 'croissant', 'pain au chocolat': 'pastry', 'crêpe': 'crepe', 'verre': 'glass', 'pot': 'pot', 'boule': 'ball/scoop',
  'noisette': 'knob', 'cuillère': 'spoon', 'cuillère à soupe': 'tablespoon', 'œuf': 'egg', 'filet': 'fillet', 'cuisse': 'leg', 'escalope': 'escalope',
  'steak': 'steak', 'côte': 'chop', 'saucisse': 'sausage', 'pavé': 'piece', 'boîte': 'can', 'crevette': 'shrimp', 'burger': 'burger',
  'sandwich': 'sandwich', 'kebab': 'kebab', 'pièce': 'piece', 'bol': 'bowl', 'carré': 'square', 'morceau': 'cube', 'cookie': 'cookie',
  'biscuit': 'biscuit', 'canette': 'can', 'tasse': 'cup', 'dose': 'scoop',
};

export let lang, locale;

export function setLang(value) {
  lang = value === 'en' ? 'en' : 'fr';
  locale = lang === 'en' ? 'en-GB' : 'fr-FR';
  localStorage.setItem('yaziou.lang', lang);
  document.documentElement.lang = lang;
}

export function t(text, vars) {
  const out = lang === 'en' ? EN[text] ?? text : text;
  return vars ? out.replace(/\{(\w+)\}/g, (_, key) => vars[key]) : out;
}

setLang(localStorage.getItem('yaziou.lang') || (navigator.language.startsWith('fr') ? 'fr' : 'en'));

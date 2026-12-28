# Yaziou — historique des versions

## 1.0.0

Première version : clone mobile de suivi alimentaire et de poids, installable sur l'écran d'accueil.

- Inscription / connexion (mot de passe haché avec scrypt, session de 30 jours), migrations SQLite.
- Assistant de configuration : sexe, âge, taille, poids, objectif, déficit (300 kcal), date cible (+1 an).
- Home : résumé calories et macros, repas avec anneaux (rouges au-delà de 100 %), série de jours,
  calendrier pour consulter et compléter les jours passés, saisie du poids.
- Ajout d'aliments : historique, autocomplétion, Open Food Facts (produits français, code-barres),
  aliments bruts, aliments personnalisés, quantité en grammes, parts ou pièces avec curseur.
- Profil : statistiques et courbe de poids par jour, mois ou année.

## 1.0.1

- Profil : l'objectif kcal/jour peut être fixé à la main (refaire la configuration revient au calcul automatique).
- Nouvel onglet Paramètres : export et import du profil en JSON (poids, jours, aliments).
- Choix de la langue : français ou anglais.

## 1.0.2

- Profil : catégorie d'IMC en couleur (maigreur, normal, surpoids, obèse, maxi obèse).
- Profil : courbe d'évolution de l'IMC sous celle du poids, sur les mêmes périodes (D/M/Y).

## 1.0.3

- Paramètres : notifications (iOS 16.4+ avec l'app sur l'écran d'accueil), rappels à 13h et à 20h activables séparément.
- Paramètres : mode debug affichant un bouton « Notif Test » qui envoie une notification immédiate.

## 1.0.4

- Notifications : envoi en priorité haute, chaque test s'affiche séparément.
- Notifications : l'appareil confirme au serveur la réception (diagnostic).

## 1.1.0

- Boissons : quantité en millilitres avec calories mises à jour en direct (la part reste proposée, avec son volume).
- Aliments personnalisés : valeurs possibles pour 100 ml.

## 1.1.1

- Base d'aliments intégrée étendue à plus de 8000 entrées, dont plus de 1600 liquides : table Ciqual 2025
  (Anses) et produits vendus en France issus d'Open Food Facts, avec emojis.
- Recherche : les noms qui commencent par la saisie passent en premier.

## 1.2.0

- Paramètres : connexion à Garmin Connect avec sa clé API personnelle (chiffrée sur le serveur).
- Les calories actives Garmin s'ajoutent à l'objectif du jour et s'affichent dans « Brûlées » ; la base de
  calcul passe alors en sédentaire pour ne pas compter l'activité deux fois.

## 1.2.1

- Garmin : lecture des calories actives corrigée (erreur « calories actives introuvables »).
- Vérification des boissons en arrière-plan plus lente, pour respecter la limite d'Open Food Facts.

## 1.3.0

- Ajout d'aliments : scan de code-barres avec l'appareil photo (iOS et Android), ou à partir d'une photo.

## 1.3.1

- Scanner : correction de l'écran noir sur iPhone, et message de diagnostic si la caméra n'envoie pas d'image.

## 1.4.0

- Ajout d'aliments : vues Recherche, Code-barres et Custom ; calories et bouton + en vert, ajout direct.
- Plats composés de plusieurs aliments ou d'autres plats.
- Prise de masse : surplus calorique, protéines selon le poids, objectif de poids à la hausse.

## 1.4.1

- Repas : bouton − rouge pour supprimer un aliment directement depuis la liste.

## 1.4.2

- Onglet IA : jeton par compte et prompt à copier ; une IA analyse la photo d'un plat et l'ajoute au repas selon l'heure (ou via un lien à valider).
- Repas : les éléments d'un plat composé se modifient directement.

## 1.4.3

- IA : envoi uniquement par requête HTTP POST (suppression du lien d'ajout manuel).
- IA : une IA peut enregistrer un plat custom sans l'ajouter au journal (/api/ai/dish).

## 1.4.4

- Accueil : section Sport. Ajout d'une activité (liste de sports, durée, calories estimées et modifiables), ajoutée à l'objectif du jour, moitié au déjeuner et moitié au dîner.

## 1.4.5

- Connexion : bouton œil pour afficher le mot de passe ; confirmation du mot de passe à l'inscription.
- Garmin : correction du calcul, l'activité synchronisée augmente bien l'objectif du jour (la base n'est plus abaissée).
- Sport : les calories Garmin sont affichées dans la liste.


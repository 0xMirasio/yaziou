## Yaziou app

yaziou est un free clone de yazio, l'app ios pour gérer son poids. 
à la différence que tu as pour contrainte de le faire sur mobile uniquement, via un site web. tu peux utiliser n'importe quel language, tant que l'UI et les fonctionnalité reste la meme. 
dans ~/dl/yaziou_template.png tu as un template de l'UI à faire. 
Plusieurs fonctionnalité doivent etre gardé et d'autre non

## auth

- lors de la 1ere connection, demander à l'user de s'enrengistrer / gère l'auth avec crypto moderne + hash en db sqlite. Fait des shémas de migrations etc... pas de php (python, node, ... mais pas de php)
- le cookie de session dure 1 mois, sauf si deconnection (supression du cookie)

## setup

avant d'arriver sur la vue dashboard, la vue principale, l'user doit setup ses détails pour gérer l'alimentation. cela comprend

- poid actuel
- taille
- sexe
- age
- deficit soité (par défault : 300kcal)
- objectif de poids
- date souhaité pour objectif (par défaut : current day + 1an)
fait ceci avec des animations/UI moderne clean

## dashboard

une fois le setup user fait, affiche la vue dashboard. 
Elle doit etre la meme que yaziou_template.png 
=> tu changeras dans le footer : journal->Home(en fr)
Recettes=>X (supprime)
Profil => on fera ça plus tard, pour le moment fait juste un profil ui moderne avec les stats users enrengistrés + un graph Ui moderne qui montre l'évolution du poids par point (quand les mesures sont ajoutés avec la timeline en Y (D/M/Y) avec day (31jour, M:12mois et year l'évolution en fonctiond des années))
Pro => X (supprime)

dans le header
Garde Aujourd'hui + supprime l'icone diamant mais garde le systeme de streak (si l'user replit au moins 1 repas, la streak est conservé, sinon elle est cassé et est reset à 0)
l'icone calendrier permet de passer sur un ancier jour du passé (avec historique des choix, calorie enrengistré, ...) => aujourd'ui doit passer sur la date séléctionné

Dans l'onglet Alimentation ,  enleve le plus (inutile)
Garde petit dejeuner
Dejeuner
Diner
En cas

Pour le plus, doit lancer une nouvelle vue (mais pas une nouvelle page)
=> l'user peut alors ajouter des aliments => la db doit sauvegarder les anciens aliments séléctionné (pour faciliter la séléction + l'autocomplétion). Dans + on a donc : historique des aliments + autocomplétion pour faciliter les aliments. Doit pouvoir se co a une api publqiue de liste d'aliments (lidl, carrefour, ...) => doit avoir le plus possible de liste de produit français . 
Ensuite l'user peut choisir l'aliment/produit, mettre les quantité (g si brut, part si produit en part (ex : barré protéiné), ou fruit (1 mandarine)) => faire un slider dynamique pour monter/descendre les kcal associé (par défault une quantité est séléctionné basé sur le produit mais l'user peut choisir)
faire également la possibilité dans la vue ajout un icon custom pour créer soir meme ses aliments customs. faire un historique custom (autre vue) ou l'utilisateur peut choisir parmi ses aliments custom (nom/kcal)
le cercle autour de dejeuner/diner se remplit en fonction de l'objectif kcal (faire le calcul de l'objectif en fonction du deficit, poids actuel, taille, age) => ptit dejeuner et encas ont par défault 0kcal. 
si > 100% objectif, la barre devient rouge

l'icone IA sur le template enleve le pour le moment (on fera ça plus tard)
tout en bas en scrollant on tombe sur une nouveau div : poids => permet de prendre une mesure du poids actuel (bouton +) => permet de selectionner le poids actuel pour le jour X (et c'est sauvegardé dans le graph du profil)

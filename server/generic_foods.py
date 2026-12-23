"""Aliments bruts courants (valeurs moyennes pour 100 g, ordres de grandeur de la table Ciqual).

Colonnes : icône | nom | nom anglais | kcal | protéines | glucides | lipides | libellé d'unité | grammes par unité
"""

LIQUIDS = {"Lait demi-écrémé", "Lait entier", "Boisson à l'avoine", "Soupe de légumes", "Soda au cola", "Jus d'orange",
           "Café noir", "Thé sans sucre", "Bière blonde", "Vin rouge"}

_TABLE = """
🍊|Mandarine|Tangerine|47|0.8|9.2|0.3|mandarine|70
🍊|Clémentine|Clementine|47|0.8|9.4|0.2|clémentine|70
🍊|Orange|Orange|46|0.9|8.9|0.2|orange|150
🍎|Pomme|Apple|53|0.3|11.6|0.2|pomme|150
🍐|Poire|Pear|55|0.4|11.7|0.3|poire|160
🍌|Banane|Banana|90|1.1|19.7|0.3|banane|120
🥝|Kiwi|Kiwi|60|1.1|10.6|0.6|kiwi|75
🍓|Fraises|Strawberries|32|0.7|5.9|0.3||
🫐|Myrtilles|Blueberries|57|0.7|11.5|0.3||
🍇|Raisin|Grapes|69|0.6|16|0.3||
🍑|Pêche|Peach|41|0.9|8.4|0.3|pêche|130
🍑|Abricot|Apricot|45|0.9|9|0.2|abricot|45
🍒|Cerises|Cherries|63|1.1|13|0.3||
🍈|Melon|Melon|34|0.8|7.4|0.2||
🍉|Pastèque|Watermelon|30|0.6|7|0.2||
🍍|Ananas|Pineapple|52|0.5|11.4|0.2||
🥭|Mangue|Mango|64|0.6|14|0.3|mangue|300
🥑|Avocat|Avocado|205|1.6|0.8|20.6|avocat|150
🍋|Citron|Lemon|34|0.8|3.1|0.6|citron|100
🌰|Amandes|Almonds|620|21|9|53|amande|1.2
🌰|Noix|Walnuts|690|15|6.9|65|noix|5
🥜|Cacahuètes|Peanuts|620|26|11|50||
🍅|Tomate|Tomato|20|0.9|2.5|0.3|tomate|120
🥕|Carotte crue|Raw carrot|40|0.8|6.5|0.3|carotte|80
🥒|Concombre|Cucumber|12|0.6|1.8|0.1||
🥬|Salade verte|Lettuce|15|1.3|1.4|0.2||
🥦|Brocoli cuit|Cooked broccoli|29|2.6|2|0.5||
🫛|Haricots verts cuits|Cooked green beans|29|2|3|0.2||
🥒|Courgette cuite|Cooked zucchini|18|1.2|2|0.3||
🫑|Poivron|Bell pepper|27|0.9|4.5|0.3|poivron|160
🍆|Aubergine cuite|Cooked eggplant|28|1|3.5|0.3||
🍄|Champignons|Mushrooms|22|2.5|1|0.4||
🧅|Oignon|Onion|40|1.1|7.5|0.2|oignon|100
🌽|Maïs doux|Sweet corn|100|3|17|1.5||
🥔|Pomme de terre cuite|Boiled potato|80|2|16.7|0.1|pomme de terre|120
🍠|Patate douce cuite|Cooked sweet potato|86|1.6|18|0.1||
🍟|Frites|French fries|290|3.5|37|14||
🥔|Purée de pommes de terre|Mashed potatoes|100|2|14|4||
🍚|Riz blanc cuit|Cooked white rice|130|2.7|28|0.3||
🍚|Riz blanc cru|Raw white rice|355|7|78|0.7||
🍚|Riz complet cuit|Cooked brown rice|157|3.2|32|1.3||
🍝|Pâtes cuites|Cooked pasta|136|4.9|27|0.6||
🍝|Pâtes crues|Dry pasta|355|12|71|1.5||
🥣|Semoule cuite|Cooked semolina|145|5|29|0.6||
🥣|Quinoa cuit|Cooked quinoa|140|4.4|24|2||
🫘|Lentilles cuites|Cooked lentils|110|9|16|0.4||
🫘|Pois chiches cuits|Cooked chickpeas|140|8.3|18|2.6||
🫘|Haricots rouges cuits|Cooked kidney beans|115|8.7|15|0.5||
🥣|Flocons d'avoine|Oats|370|13|59|7||
🥖|Baguette|Baguette|275|9|56|1.3|tranche|30
🍞|Pain complet|Wholemeal bread|245|9.5|44|2.5|tranche|40
🍞|Pain de mie|Sandwich bread|270|8|49|4|tranche|28
🥐|Croissant|Croissant|420|8|45|23|croissant|60
🥐|Pain au chocolat|Chocolate croissant|425|8|47|22|pain au chocolat|70
🥞|Crêpe nature|Plain crepe|230|7|28|10|crêpe|50
🥣|Muesli|Muesli|370|10|60|8||
🥛|Lait demi-écrémé|Semi-skimmed milk|46|3.3|4.8|1.6|verre|200
🥛|Lait entier|Whole milk|64|3.2|4.7|3.6|verre|200
🥛|Boisson à l'avoine|Oat drink|45|0.8|6.8|1.4|verre|200
🥣|Yaourt nature|Plain yogurt|55|4|5|1.8|pot|125
🥣|Fromage blanc 3 %|Fromage frais 3%|75|7.5|4|3||
🥣|Skyr nature|Plain skyr|62|10.5|4|0.2|pot|140
🧀|Emmental|Emmental cheese|370|28|0|29||
🧀|Comté|Comté cheese|415|27|0|34||
🧀|Camembert|Camembert|280|20|0.5|22||
🧀|Mozzarella|Mozzarella|250|18|1.5|19|boule|125
🧀|Chèvre bûche|Goat cheese log|300|19|1|24||
🧈|Beurre|Butter|745|0.7|0.7|82|noisette|10
🥛|Crème fraîche 30 %|Heavy cream 30%|290|2.3|3|30|cuillère|20
🫒|Huile d'olive|Olive oil|900|0|0|100|cuillère à soupe|10
🥫|Mayonnaise|Mayonnaise|700|1.3|2.5|76|cuillère à soupe|15
🥫|Ketchup|Ketchup|100|1.2|23|0.2|cuillère à soupe|15
🥫|Vinaigrette|Vinaigrette|450|0.5|4|48|cuillère à soupe|12
🥚|Œuf|Egg|145|12.7|0.3|10.3|œuf|55
🍳|Œuf au plat|Fried egg|195|13|0.6|15.5|œuf|50
🍳|Omelette|Omelette|190|12|0.8|15||
🍗|Blanc de poulet cuit|Cooked chicken breast|150|29|0|3.5|filet|120
🍗|Cuisse de poulet rôtie|Roast chicken leg|210|25|0|12|cuisse|150
🍗|Escalope de dinde cuite|Cooked turkey escalope|135|29|0|2|escalope|120
🥩|Steak haché 5 % cuit|Cooked ground beef 5%|155|26|0|5.5|steak|100
🥩|Steak haché 15 % cuit|Cooked ground beef 15%|250|24|0|17|steak|100
🥩|Steak de bœuf|Beef steak|175|28|0|7|steak|130
🥩|Côte de porc cuite|Cooked pork chop|230|27|0|13|côte|120
🍖|Jambon blanc|Cooked ham|115|20|0.8|3.5|tranche|40
🥓|Lardons cuits|Cooked bacon bits|320|20|0.5|27||
🌭|Saucisse de Toulouse|Toulouse sausage|300|16|1|26|saucisse|100
🥓|Saucisson sec|Dry cured sausage|420|26|1.5|35|tranche|8
🐟|Saumon cuit|Cooked salmon|205|22|0|13|pavé|130
🐟|Saumon fumé|Smoked salmon|185|22|0.5|11|tranche|35
🐟|Cabillaud cuit|Cooked cod|90|20|0|0.8|pavé|130
🐟|Thon au naturel|Tuna in water|110|25|0|1|boîte|110
🦐|Crevettes cuites|Cooked shrimp|95|21|0.5|1|crevette|10
🐟|Sardines à l'huile|Sardines in oil|215|24|0|13|boîte|95
🧊|Tofu nature|Plain tofu|125|13|2|7||
🍕|Pizza margherita|Margherita pizza|240|10|30|9|part|110
🍔|Hamburger|Hamburger|260|13|28|11|burger|200
🥪|Sandwich jambon beurre|Ham and butter sandwich|270|11|33|11|sandwich|200
🌯|Kebab|Kebab|240|13|22|11|kebab|350
🍣|Sushi|Sushi|145|6|27|1.5|pièce|30
🥧|Quiche lorraine|Quiche Lorraine|280|10|18|19|part|150
🍲|Lasagnes|Lasagna|165|9|13|8.5||
🍲|Soupe de légumes|Vegetable soup|35|1|5|1.2|bol|300
🍫|Chocolat noir 70 %|Dark chocolate 70%|590|8|35|45|carré|10
🍫|Chocolat au lait|Milk chocolate|545|7|56|32|carré|10
🍫|Pâte à tartiner|Chocolate spread|540|6|57|31|cuillère|15
🍯|Miel|Honey|320|0.4|80|0|cuillère|12
🍓|Confiture|Jam|250|0.4|60|0.1|cuillère|15
🍬|Sucre|Sugar|400|0|100|0|morceau|5
🍪|Cookie|Cookie|490|5.5|62|24|cookie|30
🍪|Biscuit petit beurre|Butter biscuit|440|7|74|12|biscuit|8
🍰|Gâteau au chocolat|Chocolate cake|420|6|45|24|part|80
🍦|Glace vanille|Vanilla ice cream|200|3.5|23|10|boule|60
🥤|Soda au cola|Cola soda|42|0|10.5|0|canette|330
🧃|Jus d'orange|Orange juice|45|0.7|10|0.2|verre|200
☕|Café noir|Black coffee|2|0.1|0|0|tasse|100
🍵|Thé sans sucre|Unsweetened tea|1|0|0|0|tasse|200
🍺|Bière blonde|Lager beer|43|0.5|3.5|0|verre|250
🍷|Vin rouge|Red wine|83|0.1|2.5|0|verre|125
🥛|Whey protéine en poudre|Whey protein powder|385|78|7|6|dose|30
"""


def rows():
    for line in _TABLE.strip().splitlines():
        icon, name, name_en, kcal, protein, carbs, fat, unit, grams = line.split("|")
        yield (icon, name, name_en, float(kcal), float(protein), float(carbs), float(fat),
               unit or None, float(grams) if grams else None)

"""Aliments bruts courants (valeurs moyennes pour 100 g, ordres de grandeur de la table Ciqual).

Colonnes : icône | nom | kcal | protéines | glucides | lipides | libellé d'unité | grammes par unité
"""

_TABLE = """
🍊|Mandarine|47|0.8|9.2|0.3|mandarine|70
🍊|Clémentine|47|0.8|9.4|0.2|clémentine|70
🍊|Orange|46|0.9|8.9|0.2|orange|150
🍎|Pomme|53|0.3|11.6|0.2|pomme|150
🍐|Poire|55|0.4|11.7|0.3|poire|160
🍌|Banane|90|1.1|19.7|0.3|banane|120
🥝|Kiwi|60|1.1|10.6|0.6|kiwi|75
🍓|Fraises|32|0.7|5.9|0.3||
🫐|Myrtilles|57|0.7|11.5|0.3||
🍇|Raisin|69|0.6|16|0.3||
🍑|Pêche|41|0.9|8.4|0.3|pêche|130
🍑|Abricot|45|0.9|9|0.2|abricot|45
🍒|Cerises|63|1.1|13|0.3||
🍈|Melon|34|0.8|7.4|0.2||
🍉|Pastèque|30|0.6|7|0.2||
🍍|Ananas|52|0.5|11.4|0.2||
🥭|Mangue|64|0.6|14|0.3|mangue|300
🥑|Avocat|205|1.6|0.8|20.6|avocat|150
🍋|Citron|34|0.8|3.1|0.6|citron|100
🌰|Amandes|620|21|9|53|amande|1.2
🌰|Noix|690|15|6.9|65|noix|5
🥜|Cacahuètes|620|26|11|50||
🍅|Tomate|20|0.9|2.5|0.3|tomate|120
🥕|Carotte crue|40|0.8|6.5|0.3|carotte|80
🥒|Concombre|12|0.6|1.8|0.1||
🥬|Salade verte|15|1.3|1.4|0.2||
🥦|Brocoli cuit|29|2.6|2|0.5||
🫛|Haricots verts cuits|29|2|3|0.2||
🥒|Courgette cuite|18|1.2|2|0.3||
🫑|Poivron|27|0.9|4.5|0.3|poivron|160
🍆|Aubergine cuite|28|1|3.5|0.3||
🍄|Champignons|22|2.5|1|0.4||
🧅|Oignon|40|1.1|7.5|0.2|oignon|100
🌽|Maïs doux|100|3|17|1.5||
🥔|Pomme de terre cuite|80|2|16.7|0.1|pomme de terre|120
🍠|Patate douce cuite|86|1.6|18|0.1||
🍟|Frites|290|3.5|37|14||
🥔|Purée de pommes de terre|100|2|14|4||
🍚|Riz blanc cuit|130|2.7|28|0.3||
🍚|Riz blanc cru|355|7|78|0.7||
🍚|Riz complet cuit|157|3.2|32|1.3||
🍝|Pâtes cuites|136|4.9|27|0.6||
🍝|Pâtes crues|355|12|71|1.5||
🥣|Semoule cuite|145|5|29|0.6||
🥣|Quinoa cuit|140|4.4|24|2||
🫘|Lentilles cuites|110|9|16|0.4||
🫘|Pois chiches cuits|140|8.3|18|2.6||
🫘|Haricots rouges cuits|115|8.7|15|0.5||
🥣|Flocons d'avoine|370|13|59|7||
🥖|Baguette|275|9|56|1.3|tranche|30
🍞|Pain complet|245|9.5|44|2.5|tranche|40
🍞|Pain de mie|270|8|49|4|tranche|28
🥐|Croissant|420|8|45|23|croissant|60
🥐|Pain au chocolat|425|8|47|22|pain au chocolat|70
🥞|Crêpe nature|230|7|28|10|crêpe|50
🥣|Muesli|370|10|60|8||
🥛|Lait demi-écrémé|46|3.3|4.8|1.6|verre|200
🥛|Lait entier|64|3.2|4.7|3.6|verre|200
🥛|Boisson à l'avoine|45|0.8|6.8|1.4|verre|200
🥣|Yaourt nature|55|4|5|1.8|pot|125
🥣|Fromage blanc 3 %|75|7.5|4|3||
🥣|Skyr nature|62|10.5|4|0.2|pot|140
🧀|Emmental|370|28|0|29||
🧀|Comté|415|27|0|34||
🧀|Camembert|280|20|0.5|22||
🧀|Mozzarella|250|18|1.5|19|boule|125
🧀|Chèvre bûche|300|19|1|24||
🧈|Beurre|745|0.7|0.7|82|noisette|10
🥛|Crème fraîche 30 %|290|2.3|3|30|cuillère|20
🫒|Huile d'olive|900|0|0|100|cuillère à soupe|10
🥫|Mayonnaise|700|1.3|2.5|76|cuillère à soupe|15
🥫|Ketchup|100|1.2|23|0.2|cuillère à soupe|15
🥫|Vinaigrette|450|0.5|4|48|cuillère à soupe|12
🥚|Œuf|145|12.7|0.3|10.3|œuf|55
🍳|Œuf au plat|195|13|0.6|15.5|œuf|50
🍳|Omelette|190|12|0.8|15||
🍗|Blanc de poulet cuit|150|29|0|3.5|filet|120
🍗|Cuisse de poulet rôtie|210|25|0|12|cuisse|150
🍗|Escalope de dinde cuite|135|29|0|2|escalope|120
🥩|Steak haché 5 % cuit|155|26|0|5.5|steak|100
🥩|Steak haché 15 % cuit|250|24|0|17|steak|100
🥩|Steak de bœuf|175|28|0|7|steak|130
🥩|Côte de porc cuite|230|27|0|13|côte|120
🍖|Jambon blanc|115|20|0.8|3.5|tranche|40
🥓|Lardons cuits|320|20|0.5|27||
🌭|Saucisse de Toulouse|300|16|1|26|saucisse|100
🥓|Saucisson sec|420|26|1.5|35|tranche|8
🐟|Saumon cuit|205|22|0|13|pavé|130
🐟|Saumon fumé|185|22|0.5|11|tranche|35
🐟|Cabillaud cuit|90|20|0|0.8|pavé|130
🐟|Thon au naturel|110|25|0|1|boîte|110
🦐|Crevettes cuites|95|21|0.5|1|crevette|10
🐟|Sardines à l'huile|215|24|0|13|boîte|95
🧊|Tofu nature|125|13|2|7||
🍕|Pizza margherita|240|10|30|9|part|110
🍔|Hamburger|260|13|28|11|burger|200
🥪|Sandwich jambon beurre|270|11|33|11|sandwich|200
🌯|Kebab|240|13|22|11|kebab|350
🍣|Sushi|145|6|27|1.5|pièce|30
🥧|Quiche lorraine|280|10|18|19|part|150
🍲|Lasagnes|165|9|13|8.5||
🍲|Soupe de légumes|35|1|5|1.2|bol|300
🍫|Chocolat noir 70 %|590|8|35|45|carré|10
🍫|Chocolat au lait|545|7|56|32|carré|10
🍫|Pâte à tartiner|540|6|57|31|cuillère|15
🍯|Miel|320|0.4|80|0|cuillère|12
🍓|Confiture|250|0.4|60|0.1|cuillère|15
🍬|Sucre|400|0|100|0|morceau|5
🍪|Cookie|490|5.5|62|24|cookie|30
🍪|Biscuit petit beurre|440|7|74|12|biscuit|8
🍰|Gâteau au chocolat|420|6|45|24|part|80
🍦|Glace vanille|200|3.5|23|10|boule|60
🥤|Soda au cola|42|0|10.5|0|canette|330
🧃|Jus d'orange|45|0.7|10|0.2|verre|200
☕|Café noir|2|0.1|0|0|tasse|100
🍵|Thé sans sucre|1|0|0|0|tasse|200
🍺|Bière blonde|43|0.5|3.5|0|verre|250
🍷|Vin rouge|83|0.1|2.5|0|verre|125
🥛|Whey protéine en poudre|385|78|7|6|dose|30
"""


def rows():
    for line in _TABLE.strip().splitlines():
        icon, name, kcal, protein, carbs, fat, unit, grams = line.split("|")
        yield (icon, name, float(kcal), float(protein), float(carbs), float(fat),
               unit or None, float(grams) if grams else None)

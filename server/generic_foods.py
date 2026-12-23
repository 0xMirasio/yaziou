"""Base d'aliments livrée avec l'application (valeurs pour 100 g, ou 100 ml pour les boissons).

Sources :
- table de composition nutritionnelle Ciqual 2025, Anses (Licence Ouverte) ;
- Open Food Facts, produits vendus en France (base sous licence ODbL), lignes avec code-barres ;
- quelques aliments courants avec leur poids à l'unité (ordres de grandeur).

Colonnes : icône | nom | nom anglais | kcal | protéines | glucides | lipides | libellé d'unité |
grammes par unité | 1 si liquide | marque | code-barres
"""

_TABLE = """
🍊|Mandarine|Tangerine|47|0.8|9.2|0.3|mandarine|70|||
🍊|Clémentine|Clementine|47|0.8|9.4|0.2|clémentine|70|||
🍊|Orange|Orange|46|0.9|8.9|0.2|orange|150|||
🍎|Pomme|Apple|53|0.3|11.6|0.2|pomme|150|||
🍐|Poire|Pear|55|0.4|11.7|0.3|poire|160|||
🍌|Banane|Banana|90|1.1|19.7|0.3|banane|120|||
🥝|Kiwi|Kiwi|60|1.1|10.6|0.6|kiwi|75|||
🍓|Fraises|Strawberries|32|0.7|5.9|0.3|||||
🫐|Myrtilles|Blueberries|57|0.7|11.5|0.3|||||
🍇|Raisin|Grapes|69|0.6|16|0.3|||||
🍑|Pêche|Peach|41|0.9|8.4|0.3|pêche|130|||
🍑|Abricot|Apricot|45|0.9|9|0.2|abricot|45|||
🍒|Cerises|Cherries|63|1.1|13|0.3|||||
🍈|Melon|Melon|34|0.8|7.4|0.2|||||
🍉|Pastèque|Watermelon|30|0.6|7|0.2|||||
🍍|Ananas|Pineapple|52|0.5|11.4|0.2|||||
🥭|Mangue|Mango|64|0.6|14|0.3|mangue|300|||
🥑|Avocat|Avocado|205|1.6|0.8|20.6|avocat|150|||
🍋|Citron|Lemon|34|0.8|3.1|0.6|citron|100|||
🌰|Amandes|Almonds|620|21|9|53|amande|1.2|||
🌰|Noix|Walnuts|690|15|6.9|65|noix|5|||
🥜|Cacahuètes|Peanuts|620|26|11|50|||||
🍅|Tomate|Tomato|20|0.9|2.5|0.3|tomate|120|||
🥕|Carotte crue|Raw carrot|40|0.8|6.5|0.3|carotte|80|||
🥒|Concombre|Cucumber|12|0.6|1.8|0.1|||||
🥬|Salade verte|Lettuce|15|1.3|1.4|0.2|||||
🥦|Brocoli cuit|Cooked broccoli|29|2.6|2|0.5|||||
🫛|Haricots verts cuits|Cooked green beans|29|2|3|0.2|||||
🥒|Courgette cuite|Cooked zucchini|18|1.2|2|0.3|||||
🫑|Poivron|Bell pepper|27|0.9|4.5|0.3|poivron|160|||
🍆|Aubergine cuite|Cooked eggplant|28|1|3.5|0.3|||||
🍄|Champignons|Mushrooms|22|2.5|1|0.4|||||
🧅|Oignon|Onion|40|1.1|7.5|0.2|oignon|100|||
🌽|Maïs doux|Sweet corn|100|3|17|1.5|||||
🥔|Pomme de terre cuite|Boiled potato|80|2|16.7|0.1|pomme de terre|120|||
🍠|Patate douce cuite|Cooked sweet potato|86|1.6|18|0.1|||||
🍟|Frites|French fries|290|3.5|37|14|||||
🥔|Purée de pommes de terre|Mashed potatoes|100|2|14|4|||||
🍚|Riz blanc cuit|Cooked white rice|130|2.7|28|0.3|||||
🍚|Riz blanc cru|Raw white rice|355|7|78|0.7|||||
🍚|Riz complet cuit|Cooked brown rice|157|3.2|32|1.3|||||
🍝|Pâtes cuites|Cooked pasta|136|4.9|27|0.6|||||
🍝|Pâtes crues|Dry pasta|355|12|71|1.5|||||
🥣|Semoule cuite|Cooked semolina|145|5|29|0.6|||||
🥣|Quinoa cuit|Cooked quinoa|140|4.4|24|2|||||
🫘|Lentilles cuites|Cooked lentils|110|9|16|0.4|||||
🫘|Pois chiches cuits|Cooked chickpeas|140|8.3|18|2.6|||||
🫘|Haricots rouges cuits|Cooked kidney beans|115|8.7|15|0.5|||||
🥣|Flocons d'avoine|Oats|370|13|59|7|||||
🥖|Baguette|Baguette|275|9|56|1.3|tranche|30|||
🍞|Pain complet|Wholemeal bread|245|9.5|44|2.5|tranche|40|||
🍞|Pain de mie|Sandwich bread|270|8|49|4|tranche|28|||
🥐|Croissant|Croissant|420|8|45|23|croissant|60|||
🥐|Pain au chocolat|Chocolate croissant|425|8|47|22|pain au chocolat|70|||
🥞|Crêpe nature|Plain crepe|230|7|28|10|crêpe|50|||
🥣|Muesli|Muesli|370|10|60|8|||||
🥛|Lait demi-écrémé|Semi-skimmed milk|46|3.3|4.8|1.6|verre|200|1||
🥛|Lait entier|Whole milk|64|3.2|4.7|3.6|verre|200|1||
🥛|Boisson à l'avoine|Oat drink|45|0.8|6.8|1.4|verre|200|1||
🥣|Yaourt nature|Plain yogurt|55|4|5|1.8|pot|125|||
🥣|Fromage blanc 3 %|Fromage frais 3%|75|7.5|4|3|||||
🥣|Skyr nature|Plain skyr|62|10.5|4|0.2|pot|140|||
🧀|Emmental|Emmental cheese|370|28|0|29|||||
🧀|Comté|Comté cheese|415|27|0|34|||||
🧀|Camembert|Camembert|280|20|0.5|22|||||
🧀|Mozzarella|Mozzarella|250|18|1.5|19|boule|125|||
🧀|Chèvre bûche|Goat cheese log|300|19|1|24|||||
🧈|Beurre|Butter|745|0.7|0.7|82|noisette|10|||
🥛|Crème fraîche 30 %|Heavy cream 30%|290|2.3|3|30|cuillère|20|||
🫒|Huile d'olive|Olive oil|900|0|0|100|cuillère à soupe|10|||
🥫|Mayonnaise|Mayonnaise|700|1.3|2.5|76|cuillère à soupe|15|||
🥫|Ketchup|Ketchup|100|1.2|23|0.2|cuillère à soupe|15|||
🥫|Vinaigrette|Vinaigrette|450|0.5|4|48|cuillère à soupe|12|||
🥚|Œuf|Egg|145|12.7|0.3|10.3|œuf|55|||
🍳|Œuf au plat|Fried egg|195|13|0.6|15.5|œuf|50|||
🍳|Omelette|Omelette|190|12|0.8|15|||||
🍗|Blanc de poulet cuit|Cooked chicken breast|150|29|0|3.5|filet|120|||
🍗|Cuisse de poulet rôtie|Roast chicken leg|210|25|0|12|cuisse|150|||
🍗|Escalope de dinde cuite|Cooked turkey escalope|135|29|0|2|escalope|120|||
🥩|Steak haché 5 % cuit|Cooked ground beef 5%|155|26|0|5.5|steak|100|||
🥩|Steak haché 15 % cuit|Cooked ground beef 15%|250|24|0|17|steak|100|||
🥩|Steak de bœuf|Beef steak|175|28|0|7|steak|130|||
🥩|Côte de porc cuite|Cooked pork chop|230|27|0|13|côte|120|||
🍖|Jambon blanc|Cooked ham|115|20|0.8|3.5|tranche|40|||
🥓|Lardons cuits|Cooked bacon bits|320|20|0.5|27|||||
🌭|Saucisse de Toulouse|Toulouse sausage|300|16|1|26|saucisse|100|||
🥓|Saucisson sec|Dry cured sausage|420|26|1.5|35|tranche|8|||
🐟|Saumon cuit|Cooked salmon|205|22|0|13|pavé|130|||
🐟|Saumon fumé|Smoked salmon|185|22|0.5|11|tranche|35|||
🐟|Cabillaud cuit|Cooked cod|90|20|0|0.8|pavé|130|||
🐟|Thon au naturel|Tuna in water|110|25|0|1|boîte|110|||
🦐|Crevettes cuites|Cooked shrimp|95|21|0.5|1|crevette|10|||
🐟|Sardines à l'huile|Sardines in oil|215|24|0|13|boîte|95|||
🧊|Tofu nature|Plain tofu|125|13|2|7|||||
🍕|Pizza margherita|Margherita pizza|240|10|30|9|part|110|||
🍔|Hamburger|Hamburger|260|13|28|11|burger|200|||
🥪|Sandwich jambon beurre|Ham and butter sandwich|270|11|33|11|sandwich|200|||
🌯|Kebab|Kebab|240|13|22|11|kebab|350|||
🍣|Sushi|Sushi|145|6|27|1.5|pièce|30|||
🥧|Quiche lorraine|Quiche Lorraine|280|10|18|19|part|150|||
🍲|Lasagnes|Lasagna|165|9|13|8.5|||||
🍲|Soupe de légumes|Vegetable soup|35|1|5|1.2|bol|300|1||
🍫|Chocolat noir 70 %|Dark chocolate 70%|590|8|35|45|carré|10|||
🍫|Chocolat au lait|Milk chocolate|545|7|56|32|carré|10|||
🍫|Pâte à tartiner|Chocolate spread|540|6|57|31|cuillère|15|||
🍯|Miel|Honey|320|0.4|80|0|cuillère|12|||
🍓|Confiture|Jam|250|0.4|60|0.1|cuillère|15|||
🍬|Sucre|Sugar|400|0|100|0|morceau|5|||
🍪|Cookie|Cookie|490|5.5|62|24|cookie|30|||
🍪|Biscuit petit beurre|Butter biscuit|440|7|74|12|biscuit|8|||
🍰|Gâteau au chocolat|Chocolate cake|420|6|45|24|part|80|||
🍦|Glace vanille|Vanilla ice cream|200|3.5|23|10|boule|60|||
🥤|Soda au cola|Cola soda|42|0|10.5|0|canette|330|1||
🧃|Jus d'orange|Orange juice|45|0.7|10|0.2|verre|200|1||
☕|Café noir|Black coffee|2|0.1|0|0|tasse|100|1||
🍵|Thé sans sucre|Unsweetened tea|1|0|0|0|tasse|200|1||
🍺|Bière blonde|Lager beer|43|0.5|3.5|0|verre|250|1||
🍷|Vin rouge|Red wine|83|0.1|2.5|0|verre|125|1||
🥛|Whey protéine en poudre|Whey protein powder|385|78|7|6|dose|30|||
🍽️|Dessert (aliment moyen)|Dessert (average)|255|4.4|32.9|11.3|||||
🥗|Salade de museau de porc, avec sauce, préemballée|Salad of pig's snout, with sauce, prepacked|172|8.5|0.9|14.8|||||
🥗|Salade de cervelas, avec sauce, préemballée|Salad of saveloy, with sauce, prepacked|259|7.6|1.9|24.2|||||
🥗|Salade de céleri rémoulade, préemballée|Celeriac salad, with remoulade sauce, prepacked|114|0.9|3.1|10.2|||||
🥗|Salade de thon et légumes, appertisée|Tuna salad, with vegetables, canned|117|9.2|8.1|4.7|||||
🥗|Salade composée avec viande ou poisson, appertisée|Mixed salad, with meat/fish, canned|110|8.1|6.4|5.3|||||
🍄|Champignons à la grecque, préemballés|Greek-style marinated mushrooms, prepacked|76.3|2.1|3.5|5.5|||||
🥗|Salade de pommes de terre, faite maison|Potato salad, homemade|127|2.7|9.9|8.2|||||
🥗|Taboulé ou salade de semoule aux légumes, préemballé|Tabbouleh or couscous salad, with vegetables, prepacked|179|4.9|23.7|6.7|||||
🥗|Salade de pomme de terre à la piémontaise, préemballée|Potato salad, piémontaise-style, prepacked|130|4.5|8.9|8.3|||||
🥗|Salade de museau de boeuf, avec sauce, préemballée|Salad of ox muzzle, with sauce, prepacked|118|11.7|0.8|7.6|||||
🥗|Salade de riz, appertisée|Rice salad, canned|127|5.1|16.1|4.3|||||
🥗|Salade de pâtes au fromage et légumes, avec sauce|Pasta salad, vegetarian, with sauce|119|4.4|13.7|4.8|||||
🥗|Salade de pâtes aux légumes et poisson ou viande, avec sauce, préemballée|Pasta salad, with vegetable and meat/fish, with sauce, prepacked|160|6.2|14.2|8.2|||||
🥗|Macédoine de légumes en salade, avec sauce, préemballée|Mixed diced vegetables salad, with sauce, prepacked|129|2.5|3.5|10.7|||||
🥗|Salade César au poulet (salade verte, fromage, croûtons, sauce), préemballée|Caesar's salad (salad, chicken, croûtons, sauce), prepacked|151|8.1|4.9|10|||||
🥗|Salade végétarienne à base de boulgour et/ou quinoa et légumes, préemballée|Salad, veggie, bulgur and/or quinoa-based, with vegetables, prepacked|168|3.8|17.4|8.3|||||
🥗|Salade de céleri et carotte rémoulade, préemballée|Grated celeriac and carrot salad, with remoulade sauce, prepacked|79.6|1|5.4|5.3|||||
🥗|Salade de pomme de terre au thon, préemballée|Potato salad, with tuna, prepacked|124|5.6|8.1|7.7|||||
🥗|Salade de pomme de terre à la saucisse, préemballée|Potato salad, with sausage, prepacked|156|3.1|8.8|11.6|||||
🥗|Salade composée à base de crudités, charcuterie et fromage, avec sauce, préemballée|Mixed salad with raw vegetables, cold meat and cheese, with sauce, prepacked|153|7.5|5|10.9|||||
🥗|Salade composée à base de crudités et produits de la mer, avec sauce, préemballée|Mixed salad with raw vegetables and fish products, with sauce, prepacked|120|4.8|7.6|7.5|||||
🥗|Salade composée à base de crudités, oeuf et produits de la mer, avec sauce, préemballée|Mixed salad with raw vegetables, egg and fish products, with sauce, prepacked|108|4.8|3.8|7.6|||||
🥗|Salade composée à base de crudités, poulet et fromage, avec sauce, préemballée|Mixed salad with raw vegetables, chicken and cheese, with sauce, prepacked|150|7.1|5.3|10.8|||||
🥗|Salade composée à base de crudités et poulet, avec sauce, préemballée|Mixed salad with raw vegetables and chicken, with sauce, prepacked|88|4.1|4.3|5.3|||||
🥗|Salade de carottes râpées, avec sauce, préemballée|Grated carrot salad, with sauce, prepacked|74.2|0.8|5.7|4.8|||||
🥗|Salade de betterave, avec sauce, préemballée|Beetroot salad, with sauce, prepacked|59.4|1.4|5.1|3|||||
🥗|Salade de chou et carotte ou coleslaw, avec sauce, préemballée|Coleslaw salad, with sauce, prepacked|105|0.9|5.8|8.1|||||
🥗|Salade de concombre à la crème/fromage blanc, préemballée|Cucumber salad, with fresh cream/cheese sauce, prepacked|77.9|1.1|0.6|7.5|||||
🥗|Salade de lentilles et saucisse fumée, préemballée|Lentil salad with smoked sausage, prepacked|177|7|8.9|11.8|||||
🥗|Salade grecque, avec sauce, préemballée|Greek salad, with sauce, prepacked|81.5|2|1.4|7.1|||||
🥗|Salade de riz au thon et légumes, avec sauce, préemballée|Rice salad, with tuna and vegetables, with sauce, prepacked|145|5.1|16.8|6|||||
🥗|Taboulé ou salade de semoule au poulet, préemballé|Tabbouleh or couscous salad, with chicken, prepacked|176|5.9|20.1|7.5|||||
🥗|Salade de pâtes au surimi, avec sauce, préemballée|Pasta salad, with surimi, with sauce, prepacked|208|4.2|14.1|14.5|||||
🥗|Salade Alaska au surimi, ananas, carottes, avec sauce, préemballée|Mixed salad, Alaska-style, with surimi, pineapple, carrot, with sauce, prepacked|170|3.8|7.1|13.4|||||
🥗|Salade de pâtes au poulet, fromage et crudités, avec sauce, préemballée|Pasta salad, with chicken, cheese and raw vegetables, with sauce, prepacked|175|8.2|12.4|9.5|||||
🥗|Salade de pâtes aux poulet, oeuf, fromage et crudités, avec sauce, préemballée|Pasta salad, with chicken, egg, cheese and raw vegetables, with sauce, prepacked|167|8.2|12.4|8.7|||||
🥗|Salade de pâtes au jambon cru, fromage et crudités, avec sauce, préemballée|Pasta salad, with ham, cheese and raw vegetables, with sauce, prepacked|191|7.3|15.1|10.6|||||
🥗|Salade de chou rouge, avec sauce, préemballée|Red cabbage salad, with sauce, prepacked|103|1.2|4.7|8.2|||||
🥗|Salade de pâtes au poulet et crudités, avec sauce, préemballée|Pasta salad, with chicken and raw vegetables, with sauce, prepacked|131|5.9|13.5|5.5|||||
🍲|Soupe aux lentilles, préemballée à réchauffer|Soup, lentil, prepacked, to be reheated|63.3|3.2|7.6|1.9|||1||
🍲|Soupe à la volaille et aux légumes, préemballée à réchauffer|Soup, chicken and vegetables, prepacked, to be reheated|30.8|3.1|2.6|0.8|||1||
🍲|Soupe aux légumes variés, préemballée à réchauffer|Soup, mixed vegetables, prepacked, to be reheated|36.8|0.8|4.5|1.4|||1||
🍲|Soupe de poissons et/ou crustacés, préemballée à réchauffer|Soup, fish and/or crustacean, prepacked, to be reheated|50|4.1|2.7|2.4|||1||
🍲|Soupe aux légumes variés, déshydratée reconstituée|Soup, mixed vegetables, dehydrated and reconstituted|35.5|0.8|5.7|0.9|||1||
🍲|Soupe aux poireaux et pommes de terre, préemballée à réchauffer|Soup, leek and potato, prepacked, to be reheated|37.1|0.9|5.1|1.2|||1||
🍲|Soupe à la volaille et aux vermicelles, préemballée à réchauffer|Soup, chicken and vermicelli, prepacked, to be reheated|23.2|1.2|3.3|0.6|||1||
🍲|Bouillon de viande et légumes type pot-au-feu, prêt à consommer|Broth or stock, meat and vegetables, dehydrated and reconstituted|5.8|0.5|0.2|0.3|||1||
🍲|Soupe à l'oignon, préemballée à réchauffer|Soup, onion, prepacked, to be reheated|60.8|1.6|4.3|3.8|||1||
🍲|Soupe aux champignons, préemballée à réchauffer|Soup, mushroom, prepacked, to be reheated|40.3|0.9|4.1|2.1|||1||
🍲|Soupe à la carotte, préemballée à réchauffer|Soup, carrots, prepacked, to be reheated|35.8|0.7|4|1.6|||1||
🍲|Soupe à la tomate, préemballée à réchauffer|Soup, tomato, prepacked, to be reheated|36.2|0.8|5.9|0.9|||1||
🍲|Soupe chorba frik, à base de viande et de frik|Soup, chorba frik, with meat and frik|62.9|3.8|5.4|2.5|||1||
🍲|Soupe minestrone, préemballée à réchauffer|Soup, minestrone, prepacked, to be reheated|46.5|1.5|5|1.9|||1||
🍲|Soupe au pistou, déshydratée reconstituée|Soup, pistou, dehydrated and reconstituted|27|1|4.8|0.3|||1||
🍲|Soupe de poissons et/ou crustacés, déshydratée reconstituée|Soup, fish and/or crustacean, dehydrated and reconstituted|40.9|0.9|5.7|1.5|||1||
🍲|Soupe asiatique, avec pâtes, déshydratée reconstituée|Soup, Asian-style with noodles, dehydrated and reconstituted|38.4|1.1|5.7|1.1|||1||
🍲|Soupe marocaine, déshydratée reconstituée|Soup, Moroccan, dehydrated and reconstituted|39.9|2.1|6.4|0.5|||1||
🍲|Soupe aux poireaux et pommes de terre, déshydratée reconstituée|Soup, leek and potato, dehydrated and reconstituted|36.2|0.8|4.9|1.4|||1||
🍲|Soupe à la volaille et aux légumes, déshydratée reconstituée|Soup, chicken and vegetables, dehydrated and reconstituted|27.3|1|4.6|0.4|||1||
🍲|Bouillon de boeuf, déshydraté reconstitué|Broth or stock, beef, dehydrated and reconstituted|6.1|0.8|0.4|0.1|||1||
🍲|Soupe aux asperges, déshydratée reconstituée|Soup, asparagus, dehydrated and reconstituted|37.4|0.8|5.4|1.3|||1||
🍲|Soupe à la tomate et aux vermicelles, préemballée à réchauffer|Soup, tomato and vermicelli, prepacked, to be reheated|38|1.2|6.1|0.8|||1||
🍲|Soupe aux céréales et aux légumes, déshydratée reconstituée|Soup, cereals and vegetables, dehydrated and reconstituted|47.8|1.4|6.8|1.4|||1||
🍲|Soupe à la tomate, déshydratée reconstituée|Soup, tomato, dehydrated and reconstituted|39.6|1|6.5|1|||1||
🍲|Soupe aux champignons, déshydratée reconstituée|Soup, mushroom, dehydrated and reconstituted|37.7|0.7|4.9|1.7|||1||
🍲|Soupe à l'oignon, déshydratée reconstituée|Soup, onion, dehydrated and reconstituted|19.4|0.5|3.4|0.4|||1||
🍲|Soupe au potiron, préemballée à réchauffer|Soup, pumpkin, prepacked, to be reheated|36.2|0.7|4.5|1.5|||1||
🍲|Bouillon de volaille, déshydraté reconstitué|Broth or stock, poultry, dehydrated and reconstituted|7.2|1.2|0.3|0.1|||1||
🍲|Bouillon de légumes, déshydraté reconstitué|Broth or stock, vegetables, dehydrated and reconstituted|4.8|0.3|0.5|0.2|||1||
🍲|Soupe à la tomate et aux vermicelles, déshydratée reconstituée|Soup, tomato and vermicelli, dehydrated and reconstituted|27.7|0.8|5.4|0.3|||1||
🍲|Soupe à la volaille et aux vermicelles, déshydratée reconstituée|Soup, chicken and vermicelli, dehydrated and reconstituted|21.2|0.8|3.9|0.2|||1||
🍲|Soupe au pistou, préemballée à réchauffer|Soup, pistou, prepacked, to be reheated|52.6|1.9|3.9|2.8|||1||
🍲|Soupe au potiron, déshydratée reconstituée|Soup, pumpkin, dehydrated and reconstituted|36.1|0.7|5|1.3|||1||
🍲|Soupe asiatique, avec pâtes, préemballée à réchauffer|Soup, Asian-style with noodles, prepacked, to be reheated|33.5|1.3|4.1|1.2|||1||
🍲|Soupe minestrone, déshydratée reconstituée|Soup, minestrone, dehydrated and reconstituted|32.4|1.1|5.6|0.4|||1||
🍲|Soupe au cresson, déshydratée reconstituée|Soup, watercress, dehydrated and reconstituted|25.1|0.4|4|0.8|||1||
🍲|Soupe au cresson, préemballée à réchauffer|Soup, watercress, prepacked, to be reheated|34|1|5.4|0.8|||1||
🍲|Soupe aux légumes avec fromage, préemballée à réchauffer|Soup, vegetables with cheese, prepacked, to be reheated|46.3|1.3|4.8|2.3|||1||
🍲|Soupe aux légumes verts, préemballée à réchauffer|Soup, green vegetables, prepacked, to be reheated|35|1.1|4|1.4|||1||
🍲|Soupe aux légumes verts, déshydratée reconstituée|Soup, green vegetables, dehydrated and reconstituted|32|0.6|4.8|1.1|||1||
🍲|Soupe aux pois cassés, préemballée à réchauffer|Soup, split peas, prepacked, to be reheated|48.8|2.5|5.7|1.5|||1||
🍲|Soupe froide type gaspacho ou gazpacho, préemballée|Soup, gazpacho type, cold, prepacked|40.2|0.8|3.2|2.3|||1||
🍲|Soupe aux asperges, préemballée à réchauffer|Soup, asparagus, prepacked, to be reheated|57.6|1.5|3.8|3.8|||1||
🍲|Soupe (aliment moyen)|Soup (average)|39.5|1.4|4.8|1.4|||1||
🍲|Soupe miso, déshydratée reconstituée|Soup, miso, dehydrated, reconstituted|16.5|1.2|2.4|0.3|||1||
🍲|Soupe aux légumes et aux vermicelles, déshydratée reconstituée|Soup, vegetables and vermicelli, dehydrated and reconstituted|35.6|0.8|6.2|0.8|||1||
🍲|Soupe aux légumes et aux vermicelles, préemballée à réchauffer|Soup, vegetables and vermicelli, prepacked, to be reheated|37|1.1|5.4|1|||1||
🍲|Soupe au boeuf et aux vermicelles, déshydratée reconstituée|Soup, beef and vermicelli, dehydrated and reconstituted|22.6|0.9|4.3|0.1|||1||
🍲|Soupe asiatique, avec poulet et pâtes, préemballée à réchauffer|Soup, Asian-style with chicken and noodles, prepacked, to be reheated|67.6|4|6.3|2.8|||1||
🍗|Nuggets ou croquette panée de poulet (contenant du soja), préemballé|Chicken nuggets (with soybean), breaded croquette, prepacked|220|13.4|16.7|10.3|||||
🥩|Tripes à la mode de Caen (estomac et pied de boeuf, carottes…), préemballées|Caen-style tripe, prepacked|120|20.4|0.5|3.7|||||
🥩|Tripes à la tomate ou à la provençale, préemballées|Provencal-type tripe (with tomato), prepacked|100|17.5|0.6|3.1|||||
🍲|Blanquette de veau, préemballée|Veal stew in white sauce, prepacked|113|15.4|3.1|4|||||
🥩|Boeuf bourguignon, préemballé|Burgundy-style beef stew, prepacked|84.3|10.3|4.2|2.6|||||
🍗|Canard en sauce (poivre vert, chasseur, etc.), préemballé|Duck with sauce (green pepper sauce, hunter-style sauce, etc.) , prepacked|145|9.6|10.2|7.3|||||
🥩|Lapin à la moutarde, préemballé|Rabbit with mustard sauce, prepacked|108|14.9|0.5|5|||||
🍗|Cordon bleu de volaille, préemballé|Veal escalope cordon bleu (escalope topped with a ham slice and cheese, breaded, prepacked|226|14|14.6|12.2|||||
🍽️|Coq au vin|Cockerel in red wine sauce|133|13|4|7|||||
🥩|Paupiette de veau|Veal paupiette|181|14.6|4.7|11.3|||||
🍗|Paupiette de volaille|Poultry paupiette|163|17.4|8.8|6.2|||||
🥩|Boulettes au boeuf, cuites|Meat balls, beef, cooked|217|18.5|5.7|13.3|||||
🥫|Viande en sauce (aliment moyen)|Meat in sauce (average)|109|11.7|4.2|4.7|||||
🥩|Escalope panée, viennoise ou milanaise, veau, cuite|Milanese-style veal escalope or breaded veal escalope|271|22.9|12.6|14.1|||||
🍗|Poulet au curry et au lait de coco, préemballé|Chicken with curry and coconut milk sauce, prepacked|125|10.6|4.1|6.9|||||
🥩|Boulettes au porc et au boeuf (à la suédoise), préemballées, crues|Meat balls, pork and beef (Swedish-style), prepacked, raw|254|17.4|4.8|18.2|||||
🥩|Boulettes au boeuf et à l'agneau (type kefta), préemballées, crues|Meat balls, beef and lamb (kefta type), prepacked, raw|220|14.9|9.7|13.3|||||
🍪|Palette à la diable, préemballée|Devilled pork shoulder in mustard sauce, prepacked|102|13|1|4.5|||||
🥩|Langue de boeuf sauce madère, préemballée|Beef tongue with Madeira wine sauce, prepacked|180|9.5|4.5|13.5|||||
🥩|Porc au caramel, préemballé|Pork with caramel sauce, prepacked|136|10|11.4|5.4|||||
🥩|Boulettes au boeuf, à la sauce tomate, préemballées|Meat balls, beef, with tomato sauce, prepacked|117|9|5.5|6.5|||||
🥩|Paupiette de veau, préemballée, rôtie/cuite au four|Veal paupiette, prepacked, roasted/baked|276|22|0.5|20.5|||||
🥩|Boulettes au boeuf et à l'agneau (type kefta), préemballées, cuites|Meat balls, beef and lamb (kefta type), prepacked cooked|235|15.7|7.5|15.7|||||
🥩|Boulettes au porc et au boeuf (à la suédoise), préemballées, cuites|Meat balls, pork and beef (Swedish-style), prepacked, cooked|258|14.4|7.7|18.6|||||
🐟|Brochette mixte de viande|Mixed meat on skewer|208|19.7|1|13.8|||||
🍗|Nuggets ou croquette panée de volaille, préemballé|Poultry nuggets, breaded croquette, prepacked|247|13.1|18|13.2|||||
🥩|Carpaccio de boeuf, avec marinade (huile, herbes, fromage), fait maison|Beef carpaccio, with marinade (oil, herbs, cheese), home-made|271|15.2|0.6|23|||||
🐟|Brochette d'agneau|Lamb on skewer|137|13.2|2.5|7.9|||||
🐟|Yakitori (brochettes japonaises grillées en sauce)|Yakitori (grilled meat on skewers, Japanese-style, with sauce)|172|26|9.3|3.3|||||
🐟|Brochette de porc, crue|Pork on skewer, raw|131|15.6|2.1|6.5|||||
🐟|Brochette de boeuf, cuite|Beef on skewer, cooked|136|21.9|0.3|5.2|||||
🐟|Brochette de volaille, cuite|Poultry on skewer, cooked|134|23.1|1.4|4|||||
🍗|Nuggets ou croquette panée de poulet, préemballé|Chicken nuggets, breaded croquette, prepacked|250|15.6|19.4|11.6|||||
🍗|Poulet, manchons marinés, préemballés, rôtis/cuits au four|Chicken, marinated wings, prepacked, roasted/baked|213|22.4|2.1|12.6|||||
🥩|Escalope panée, viennoise ou milanaise, poulet, cuite|Milanese-style chicken escalope or breaded chicken escalope|339|7.2|21.7|24|||||
🥩|Escalope panée, viennoise ou milanaise, dinde, cuite|Milanese-style turkey escalope or breaded turkey escalope|211|14.1|13.5|10.9|||||
🍲|Hachis parmentier à la viande, préemballé|Shepherd's pie or cottage pie with meat, prepacked|138|6|9.4|8.2|||||
🍛|Couscous au mouton|Couscous with mutton|149|8.3|12.2|7.2|||||
🍛|Couscous à la viande ou au poulet, allégé en matière grasse, préemballé,|Couscous with meat or chicken, reduced fat, prepacked|90.7|5.9|11.5|1.9|||||
🥘|Poêlée de pommes de terre préfrites, lardons ou poulet, et autres, sans légumes verts, préemballée|Pre-fried potatoes, pan-fried, with bacon bits or chicken, without green vegetables, prepacked|171|3.2|17|9.6|||||
🍛|Couscous royal (avec plusieurs viandes), préemballé|Couscous royal (with different meats), prepacked|132|7.7|14|4.5|||||
🍛|Couscous au poulet|Couscous with chicken|130|7.5|15.6|3.9|||||
🍛|Couscous à la viande, préemballé|Couscous with meat, prepacked|128|7.6|12.5|4.7|||||
🥘|Parmentier de canard, préemballé, à cuire|Shepherd's pie with duck, prepacked, to cook|146|6.8|8.5|9.1|||||
🥘|Parmentier de canard, préemballé, cuit|Shepherd's pie with duck, prepacked, cooked|168|7|10.5|10.2|||||
🍲|Cassoulet, appertisé|White bean stew, canned|129|8.1|9.4|5.8|||||
🍲|Choucroute garnie, préemballée|Sauerkraut, with garnish (cooked meats), prepacked|109|5.1|2.8|8.1|||||
🌭|Petit salé ou saucisse aux lentilles, préemballé|Salt-cured pork belly with lentils, prepacked|118|8.2|8.9|4.9|||||
🍲|Pot-au-feu, préemballé|Boiled meat with vegetables, prepacked|77.5|10.9|3.2|2|||||
🥩|Boeuf aux carottes, préemballé|Beef stew with carrots, prepacked|95|13.2|2.9|3.1|||||
🍲|Potée auvergnate (chou et porc)|Pork sausage stew with cabbage, carrots and potatoes|115|7.3|4.8|6.9|||||
🍲|Cassoulet au porc, appertisé|White bean stew, with pork, canned|132|8.3|8.6|6.3|||||
🍲|Cassoulet au canard ou oie, appertisé|White bean stew, with duck or goose, canned|161|10.5|10.1|7.9|||||
🍅|Tomate farcie, préemballée|Stuffed tomatoes, prepacked|127|6|3|9.7|||||
🥬|Chou farci, préemballé|Stuffed cabbage, prepacked|94.9|5.3|2|6.6|||||
🍛|Chili con carne, préemballé|Chili con carne, prepacked|118|7.1|13|3.4|||||
🥘|Moussaka, préemballée|Moussaka, prepacked|147|5.8|5.2|10.8|||||
🍲|Navarin d'agneau aux légumes|Stewed lamb garnished with potatoes and other vegetables|135|9.7|3.9|8.6|||||
🍛|Tajine de mouton, préemballé|Mutton tagine, prepacked|131|12.8|4.5|6.8|||||
🍲|Osso buco de veau à la milanaise (jarret de porc , légumes, vin blanc)|Osso buco from veal (with vegetables and white wine), homemade|102|12.5|3.5|4.1|||||
🍽️|Meloukhia, plat à base de boeuf et corète, fait maison|Molokhia,beef-based mdish with jute mallow (or nalta jute), home-made|189|10.6|1.2|14.7|||||
🍗|Poulet basquaise, préemballé|Chicken, Basque-style, prepacked|107|9.3|2.5|6.4|||||
🍛|Tajine de poulet, préemballé|Chicken tagine, prepacked|127|7.5|14.4|3.7|||||
🥩|Chop suey (porc ou poulet, légumes), préemballé|Chop suey (pork or chicken, vegetables), prepacked|78.2|5|7.8|3|||||
🍅|Légumes farcis (sauf tomate)|Stuffed vegetables (excluding tomato)|91.9|4.7|3.6|6.2|||||
🦪|Moules marinières (oignons et vin blanc), préemballées|Mussels, in a oignon and white wine broth, prepacked|91.9|10.3|7.4|2.2|||||
🦪|Moules farcies (matière grasse, persillade…), préemballées, crues|Mussels, filled (fat, parsley and garlic…), prepacked, raw|283|9.6|4.2|24.8|||||
🐟|Poisson blanc en sauce, préemballé (aliment moyen)|White fish with sauce, prepacked (average)|147|13.2|4.7|8.1|||||
🥘|Gratin ou cassolette de poisson et / ou fruits de mer, préemballé, cru|Fish or seafood au gratin, intended to be cooked, prepacked, raw|105|6.1|8.4|5.1|||||
🥘|Gratin ou cassolette de poisson et / ou fruits de mer, préemballé, cuit|Fish and shrimp au gratin, prepacked, cooked|117|6.7|5.3|7.5|||||
🐟|Saumon sauce à l'oseille, préemballé|Salmon with sorrel, prepacked|157|9.5|8.2|9.5|||||
🐟|Poisson blanc à la bordelaise (chapelure, huile…), préemballé|White fish with bordelaise sauce, prepacked|176|14.8|5.3|10.4|||||
🐟|Poisson blanc à la provençale ou niçoise (sauce tomate), préemballé|White fish with Provencal-style sauce (tomato sauce), prepacked|73.4|9.3|3.1|2.3|||||
🐟|Poisson blanc à la florentine (sauce aux épinards), préemballé|White fish with Florentine-style sauce (spinach sauce), prepacked|96|12|2|4|||||
🐟|Poisson blanc à la marinière (sauce aux oignons, vin blanc, moules), préemballé|White fish with shallots, mussels and white wine sauce, prepacked|80|11.5|2.2|2.8|||||
🐟|Poisson blanc à la sauce moutarde, préemballé|White fish with mustard sauce, prepacked|90.8|9.2|5.4|3.6|||||
🐟|Poisson blanc à la parisienne (sauce aux champignons), préemballé|White fish with Parisian-style sauce (mushrooms sauce), prepacked|81.5|9|3|3.5|||||
🐟|Poisson blanc à l'estragon, préemballé|White fish with tarragon sauce, prepacked|77.2|8.8|4.2|2.8|||||
🐟|Poisson blanc sauce oseille, préemballé|White fish with sorrel sauce, prepacked|111|11.8|3|5.5|||||
🐟|Saumon farci, préemballé|Stuffed salmon, prepacked|227|18.8|0.4|16.2|||||
🐟|Brochette de poisson|Fish on skewer|127|18|0.9|5.7|||||
🐟|Brochette de crevettes|Shrimps on skewer|140|16.4|1.6|7.4|||||
🐟|Poisson cuit (aliment moyen)|Fish, cooked (average)|142|22.5|0.3|5.6|||||
🐟|Poisson blanc, cuit (aliment moyen)|White fish, cooked (average)|114|22|0.3|2.7|||||
🥘|Paëlla, préemballée|Paëlla, prepacked|148|7.9|17.1|4.9|||||
🍛|Couscous au poisson|Couscous with fish|105|7.5|14.2|1.6|||||
🥘|Gratin de poisson et purée ou brandade aux pommes de terre ou parmentier de poisson, préemballé|Fish brandade or fish shepherd's pie, prepacked|117|6.4|8.6|6.2|||||
🥘|Paëlla (poulet fruit de mer, chorizo, colin), fait maison|Paëlla, home-made|135|6.4|22|2.2|||||
🍣|Sushi ou maki aux produits de la mer|Sushi or maki, with seafood products|171|6.7|26.9|3.7|||||
🥓|Terrine ou mousse de légumes, premballée|Vegetable terrine or mousse, prepacked|140|6.7|5.5|9.6|||||
🍮|Flan de légumes aux oeufs|Vegetable flan with eggs|210|5.4|4.1|18.6|||||
🫘|Haricots blancs à la sauce tomate, appertisés|Haricot beans with tomato sauce, canned|80.5|4.8|11.7|0.5|||||
🥘|Piperade basquaise, préemballée|Piperade, Basque-style (fondue of sweet peppers and tomatoes with onions and garlic), prepacked|67.8|1.1|5.4|3.8|||||
🥘|Poêlée de légumes assaisonnés sans champignon, surgelée, crue|Vegetables, pan-fried without mushrooms, seasonned, frozen, raw|50.4|2.6|5|1.5|||||
🥘|Poêlée de légumes assaisonnés à l'asiatiques ou wok de légumes, surgelée, crue|Vegetables, pan-fried or stir-fried, seasonned, Asian-style, frozen, raw|73.5|1.8|4|5|||||
🥘|Poêlée de légumes assaisonnés grillée, méridionale ou méditerranéenne, surgelée, crue|Vegetables, pan-fried or stir-fried, seasonned, Mediterranean-style, frozen, raw|48|1.6|4.3|1.8|||||
🥘|Poêlée de légumes assaisonnés aux champignons ('champêtre'), surgelée|Vegetables with mushrooms, pan-fried or stir-fried, seasonned, country-style, frozen|31.5|1.5|4|0.5|||||
🥘|Ratatouille cuisinée, préemballée|Ratatouille, seasoneded, prepacked|57.1|1.2|5|3.1|||||
🥬|Épinard à la crème, préemballé|Spinach with cream sauce, prepacked|57.3|2.5|4.1|2.9|||||
🥘|Gratin d'aubergine, préemballé|Eggplant au gratin, prepacked|105|1.5|5.5|8|||||
🥘|Gratin dauphinois, préemballé|Dauphiné-style creamed potatoes au gratin, prepacked|113|3.4|14.5|4.2|||||
🥬|Endive au jambon, préemballée|Chicory with ham in sauce, prepacked|109|7.4|4.7|6.3|||||
🥘|Gratin de chou-fleur, préemballé|Cauliflower au gratin, prepacked|86.3|3|3.3|6.5|||||
🥘|Gratin de légumes, préemballé|Vegetables au gratin, prepacked|106|3.4|6.9|6.7|||||
🍆|Riste d'aubergines (aubergines, tomates, oignons), préemballée|Riste (Eggplant, tomatoes, onions), prepacked|145|1.1|10.6|10.4|||||
🍪|Palet ou galette de légumes, préfrit, surgelé|Vegetable rosti, pre-fried, frozen|101|2.3|8.7|5.7|||||
🍪|Palet ou galette de légumes, préfrit, surgelé, cuit|Vegetable rosti, pre-fried, frozen, cooked|105|3.3|8.4|5.7|||||
🍲|Choucroute cuisinée aux lardons, sans garniture, égouttée, cuite|Sauerkraut, seasoned and cooked with bacon bits, without garnish, drained, cooked|75.5|1.4|0.1|6.6|||||
🥘|Gratin de légumes, fait maison|Vegetables au gratin, home-made|107|3.1|3.6|8.5|||||
🍅|Tomate à la provençale, fait maison|Provencal-style tomato (breaded tomatoes stuffed with garlic and parsley), home-made|75.7|1.6|6.5|4.3|||||
🍩|Beignet de légumes|Vegetable fritters|140|4|12.1|8|||||
🥙|Falafel ou boulette de pois-chiche et/ou fève, vente à emporter|Falafel, from take-away|252|8.2|18.7|14.4|||||
🥘|Gratin de légumes en sauce blanche type béchamel, préemballé, cuit|Vegetables au gratin in bechamel sauce, prepacked, cooked|105|3.6|6.7|6.5|||||
🥙|Falafel ou boulette de pois-chiche et/ou fève, préemballé|Falafel, prepacked|211|7.4|17.7|10.8|||||
🍚|Blé dur précuit, cuisiné, en sachet micro-ondable|Durum wheat, pre-cooked, seasoned, cooked, in a microwaveable bag|188|4.9|29.6|4.8|||||
🍝|Nouilles asiatiques cuisinées (boeuf, poulet, légumes…) non instantanées|Asian noodles, seasoned (beef, chicken, vegetables), cooked|140|4.8|18.8|4.3|||||
🍝|Ravioli au boeuf, sauce tomate, appertisé|Ravioli filled with meat, in tomato sauce, canned|95.3|4.2|12.5|2.8|||||
🍝|Lasagnes ou canellonis à la viande (bolognaise), préemballés|Lasagna or cannelloni with meat (bolognese sauce), prepacked|134|6.3|13.5|5.7|||||
🍝|Pâtes à la bolognaise (spaghetti, tagliatelles…), préemballées|Bolognese-style pasta (spaghetti, tagliatelle…), prepacked|116|5.3|13.6|4.1|||||
🍚|Riz cantonais, préemballé|Cantonese rice, prepacked|164|5.5|23.6|4.9|||||
🍝|Ravioli chinois à la vapeur à la crevette, cuit|Dumplings, steamed, with shrimps, cooked|172|5.5|23.2|5.5|||||
🥘|Gratin de pâtes au jambon, préemballé|Pasta with ham au gratin, prepacked|179|7.1|16.4|9.2|||||
🍝|Lasagnes ou cannellonis aux légumes, préemballées, cuits|Lasagna or cannelloni with vegetables, prepacked|120|4.4|10.1|5.9|||||
🍝|Pâtes à la carbonara (spaghetti, tagliatelles…), préemballées|Carbonara-style pasta (spaghetti, tagliatelle…), prepacked|161|5.9|14.2|8.7|||||
🍝|Lasagnes ou cannellonis au poisson, préemballées|Lasagna or cannelloni with fish, prepacked|148|7.3|13|7.1|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis, ravioles du Dauphiné), au fromage, préemballées, cuites|Fresh pasta, stuffed with cheese (e.g. ravioli), prepacked, cooked|226|10|26.8|8.3|||||
🍛|Couscous de légumes, préemballé|Couscous with vegetables, prepacked|108|4.3|16.4|2.2|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis), au fromage et aux légumes, préemballées, cuites|Fresh pasta, stuffed with cheese and vegetables (e.g. ravioli), cooked, prepacked|219|7.9|27.8|7.5|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis), au boeuf (ex : bolognaise), préemballées, crues|Fresh pasta, stuffed with meat (e.g. bolognese-style ravioli), prepacked, raw|265|11.4|40.3|5.8|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis), au boeuf (ex : bolognaise), préemballées, cuites|Fresh pasta, stuffed with meat (e.g. bolognese-style ravioli), prepacked, cooked|174|6.9|25.1|4.7|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis, ravioles du Dauphiné), au fromage, préemballées, crues|Fresh pasta, stuffed with cheese (e.g. ravioli, prepacked, raw|268|11.3|37.3|7.7|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis), au fromage et aux légumes, préemballées, crues|Fresh pasta, stuffed with cheese and vegetables (e.g. ravioli), prepacked, raw|262|10|41.4|5.7|||||
🍝|Nouilles aux crevettes, préemballées, sautées/poêlées|Noodles with shrimps, prepacked, sautéed/pan-fried, without added fat|104|4.9|12.6|3.4|||||
🥘|Risotto, aux légumes, préemballé|Risotto, with vegetables, prepacked|120|2.7|18.4|3.8|||||
🥘|Risotto, aux fruits de mer, préemballé|Risotto, with seafood, prepacked|130|5.5|12.5|6.1|||||
🥘|Risotto, aux fromages, préemballé|Risotto, with cheeses, prepacked|195|5.7|30.9|5.2|||||
🍝|Ravioli aux légumes, à la sauce tomate, appertisés|Ravioli filled with vegetables, in tomato sauce, canned|91.1|2.9|13.5|2.5|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis), aux légumes, préemballées, cuites|Fresh pasta, stuffed with vegetables (e.g. ravioli), prepacked, cooked|156|5.2|20.9|4.9|||||
🍝|Pâtes en sauce aux fromages (spaghetti, tagliatelles…), préemballées|Pasta with cheese sauce (spaghetti, tagliatelle…), prepacked|163|7.2|15.9|7.4|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis), aux légumes, préemballées, crues|Fresh pasta, stuffed with vegetables (e.g. ravioli), prepacked, raw|255|9.4|41.4|5.1|||||
🍝|Pâtes fraîches farcies (ex : raviolis, tortellinis), cuites (aliment moyen)|Pasta (e.g. ravioli), filled, cooked (average)|198|8|25.6|6.5|||||
🍚|Feuille de vigne farcie au riz ou dolmas, égouttée, préemballée|Vine leaf stuffed wih rice or dolmas, drained, prepacked|150|2.5|18.6|6.5|||||
🍝|Lasagnes ou cannellonis aux légumes et au fromage de chèvre, préemballés, cuits|Lasagna or cannelloni with vegetables and goat cheese, prepacked, cooked|179|7|14|10.2|||||
🍝|Nouilles asiatiques instantanées, aromatisées, cuites|Noodles, asian style, instant, flavoured, cooked|164|3.8|21.1|6.9|||||
🍝|Lasagnes ou cannellonis au fromage et aux épinards, préemballés|Lasagna or cannelloni with goat cheese and spinach, prepacked|133|6.1|11.4|6.6|||||
🥘|Aligot (purée de pomme de terre à la tomme fraîche), préemballé|Mashed potatoes with fresh tome cheese, prepacked|195|8.1|9.5|13.3|||||
🧀|Fromage de chèvre pané à dorer, préemballé|Cheese, breaded, to grill, prepacked, from goat's milk|284.4|12.9|15|19.2|||||
🧀|Soufflé au fromage|Cheese soufflé|185|10.9|4.8|13.4|||||
🥘|Tartiflette (pommes de terre, reblochon, lardons…), préemballée|Tartiflette (cheese fondue with potatoes, reblochon cheese, bacon bits…), prepacked|161|6|13.5|8.9|||||
🍽️|Gougère|Small cheese chou-pastry puff|399|16.2|22.7|26.6|||||
🧀|Préparation à base de fromage(s) pour fondue savoyarde, préemballée|Savoy-style fondue cheese preparation (cheese, white wine …), prepacked|237|14.9|3.4|17.1|||||
🧀|Fromage pané au jambon, préemballé|Cheese with ham, breaded, prepacked|262|17.4|15.3|14.6|||||
🍪|Galette ou pavé au soja|Plant-based burger or steak from soybean|252|15.5|8.5|14.7|||||
🫘|Bouchées ou émincé végétal au soja et blé (convient aux véganes ou végétaliens), préemballé|Soy and wheat burger or bite (vegan), prepacked|157|19.5|6.8|3.7|||||
🫘|Bouchées ou émincé au soja et blé (ne convient pas aux véganes ou végétaliens), préemballé|Soy and wheat burger or bite (not vegan), prepacked|185|17.6|8.2|7|||||
🍗|Nuggets ou croquette panée de blé (sans soja), préemballé|Wheat-based nuggets, breaded croquette (wo soybean), prepacked|284|12.6|22.4|14.9|||||
🍗|Nuggets ou croquette panée de soja et blé (ne convient pas aux véganes ou végétaliens), préemballé|Soybean and wheat-based nuggets, breaded croquette (not vegan), prepacked|253|14.1|18.5|12.6|||||
🍗|Nuggets ou croquette panée de soja et blé (convient aux véganes ou végétaliens), préemballé|Soybean and wheat-based nuggets, breaded croquette (vegan), prepacked|251|15.5|19.7|10.9|||||
🫘|Pané soja et blé (ne convient pas aux véganes ou végétaliens)|Schnitzel, soybean and wheat-based (not vegan), prepacked|260|14.4|16.8|13.9|||||
🫘|Bâtonnet pané soja et blé (convient aux véganes ou végétaliens), préemballée|Schnitzel or stick, soybean and wheat-based (vegan), prepacked|245|16.9|18.8|10|||||
🫘|Pané soja, blé et fromage, type cordon bleu, préemballé|Schnitzel, soybean, wheat and cheese-based, cordon bleu-style, prepacked|247|15.2|15.1|13.1|||||
🍝|Ravioli au tofu, à la sauce tomate, préemballés|Ravioli filled with tofu, in tomato sauce, prepacked|91.7|3.1|12.5|2.7|||||
🍪|Galette de céréales au fromage (sans soja), préemballée|Cereal burger with cheese (without soybean), prepacked|241|7|27.8|10.3|||||
🍪|Galette de céréales aux légumes (sans soja), préemballée|Cereal burger with végétables (without soybean), prepacked|211|5.3|28|7.6|||||
🫘|Boulette végétale au soja et/ou blé, préemballée|Plant-based ball with wheat and/or soybean, prepacked|211|17.6|8|10.6|||||
🍪|Galette ou pavé aux lentilles, soja et légumes, préemballé|Plant-based burger or steak from lentil, soybean and vegetables, prepacked|170|9.7|16.7|5.6|||||
🍪|Galette ou pavé au blé (seitan) et légumes, préemballé|Plant-based burger or steak from wheat (seitan) and vegetables, prepacked|208|12.5|20.8|7.1|||||
🍪|Galette ou pavé au blé et soja (convient aux véganes ou végétaliens), préemballé|Plant-based burger or steak from wheat and soybean (vegan), prepacked|215|16|8.2|11|||||
🍪|Galette ou pavé au blé et soja (ne convient pas aux véganes ou végétaliens), préemballé|Plant-based burger or steak from wheat and soybean (not vegan), prepacked|201|10.2|13.3|10.2|||||
🍪|Galette ou pavé au soja et fromage, préemballé|Plant-based burger or steak from soybean and cheese, prepacked|204|16.8|6.1|12|||||
🍪|Galette ou pavé au soja et légumes, préemballé|Plant-based burger or steak from soybean and vegetables, prepacked|175|13.1|8.4|8.1|||||
🍪|Galette ou pavé au soja, fromage et légumes, préemballé|Plant-based burger or steak from soybean, cheese and vegetables, prepacked|180|15.1|7.7|9.1|||||
🫘|Haché végétal à base de soja, préemballé|Soy-based minced meat imitate, prepacked|143|11.5|7|5.8|||||
🍕|Pizza au fromage ou pizza margherita, préemballée|Pizza, cheese and tomato (Margherita), prepacked|224|8.6|29.6|7.4|||||
🍕|Quiche lorraine, préemballée|Quiche Lorraine (eggs and lardoons quiche), prepacked|269|8.4|21.5|16.4|||||
🥞|Crêpe ou galette béchamel et jambon, préemballée|Crepe or buckwheat pancake, filled with ham, prepacked|199|7.5|24.3|8|||||
🥞|Crêpe ou galette béchamel, jambon et fromage, préemballée|Crepe or buckwheat pancake, filled with cheese, ham and béchamel sauce, prepacked|179|9.8|16.3|7.9|||||
🥞|Crêpe ou galette béchamel et champignon, préemballée, surgelée|Crepe or buckwheat pancake, filled with mushrooms and béchamel sauce, prepacked, frozen|144|4.5|20|5|||||
🥧|Tarte aux légumes, préemballée|Tart, vegetables, prepacked|216|5|21.8|11.7|||||
🍕|Pizza jambon fromage, préemballée|Pizza, ham and cheese, prepacked|228|10.7|26.2|8.5|||||
🥧|Tarte au fromage, préemballée|Tart, cheese, prepacked|271|9.4|20|16.7|||||
🥧|Tarte à la provençale, préemballée|Tart, Provence-style, prepacked|224|5.3|21.8|12.5|||||
🍕|Pizza à la viande, type bolognaise, préemballée|Pizza, Bolognese-style with meat, prepacked|214|9.7|27|7|||||
🌮|Burritos au boeuf|Burritos with beef|170|8|14.3|8.5|||||
🌮|Fajita au poulet, préparé maison avec un kit|Fajitas, home-prepared from kit|158|12.7|16|4.5|||||
🍕|Pizza au chorizo ou salami, préemballée|Pizza, chorizo or salami, prepacked|236|9.9|24.7|10.4|||||
🍕|Pizza aux fruits de mer, préemballée|Pizza, seafood, prepacked|215|9.7|25.2|8|||||
🍕|Pizza au saumon, préemballée|Pizza, salmon, prepacked|232|9.3|26|9.7|||||
🍕|Pizza au chèvre et lardons, préemballée|Pizza, goat cheese and lardoons, prepacked|253|10.3|26.5|11.5|||||
🍕|Pizza aux légumes ou pizza 4 saisons, préemballée|Pizza, vegetables or (4 seasons), prepacked|206|7.6|25.1|7.8|||||
🍕|Pizza champignons fromage, préemballée|Pizza, cheese and mushrooms, prepacked|213|8|24.2|8.9|||||
🍕|Pizza aux fromages, préemballée|Pizza, cheeses, prepacked|269|11.2|30.5|10.7|||||
🍕|Pizza (aliment moyen)|Pizza (average)|234|10|27.4|8.9|||||
🍕|Pissaladière, préemballée|Pizza, onion anchovy and black olives, prepacked|265|4.8|26.3|15.1|||||
🥧|Tarte à l'oignon, préemballée|Tart, onion, prepacked|280|7|23.5|17.2|||||
🍕|Pizza jambon fromage champignons ou pizza royale, reine ou regina, préemballée|Pizza, ham cheese and mushrooms (Regina), prepacked|208|9.5|25.9|6.9|||||
🥞|Crêpe ou galette béchamel et fromage, préemballée|Crepe or buckwheat pancake, filled with cheese and béchamel sauce, prepacked|150|6.5|17|6|||||
🥧|Flammenkueche ou tarte flambée aux lardons, préemballée|Flamed tart (thin-crusted onion tart with cream and lardoons), prepacked|300|8.8|31.8|14.8|||||
🥞|Crêpe ou galette béchamel, jambon et fromage et champignon, préemballée|Crepe or buckwheat pancake, filled with cheese, ham, mushrooms and béchamel sauce, prepacked|144|6.6|14.7|6.3|||||
🥧|Tarte ou tourte aux poireaux, préemballée|Tart, leek, prepacked|229|5.3|20.9|13.3|||||
🥧|Tarte au saumon, préemballée|Tart, salmon, prepacked|251|8.4|24.2|13.2|||||
🥩|Tourte au riesling (porc, riesling, champignons), préemballée|Pie (pork, riesling wine, mushrooms), prepacked|251|10.2|23.7|12.6|||||
🥧|Tarte à la tomate, préemballée|Tart, tomato, prepacked|225|6|23.4|11.6|||||
🥞|Crêpe ou galette complète (oeuf, jambon, fromage), préemballée|Crepe or buckwheat pancake, filled with egg, ham and cheese, prepacked|219|15.3|15.2|9.8|||||
🥧|Tarte aux noix de Saint-Jacques, préemballée|Tart, scallops tart, prepacked|222|7.2|21.7|11.5|||||
🍗|Pastilla au poulet, préemballée|Pastilla filled with chicken (pie), prepacked|218|12.3|14.1|12.2|||||
🍕|Pizza aux lardons, oignons et fromage, préemballée|Pizza, lardoons onions and cheese, prepacked|236|8.2|28.3|9.6|||||
🥞|Crêpe ou galette aux noix de Saint-Jacques, préemballée|Crepe or buckwheat pancake, filled with scallops, prepacked|144|6.1|15.5|6.2|||||
🥧|Tarte ou quiche salée (aliment moyen)|Tart, savoury (average)|268|8|24.3|15.1|||||
🥞|Crêpe ou galette béchamel et champignon, préemballée, cuite|Crepe or buckwheat pancake, filled with mushrooms and béchamel sauce, prepacked, cooked|172|5.5|18.5|7.7|||||
🥧|Tarte au maroilles ou flamiche au maroilles, préemballée|Tart (flamiche), Maroilles cheese, prepacked|318|14|23|18.3|||||
🥞|Crêpe ou galette au poisson et / ou fruits de mer, préemballée|Crepe or buckwheat crepe, filled with fish and/or seafood, prepacked|190|7|15|11|||||
🥞|Crêpe ou galette chèvre, lardon, préemballée|Crepe or buckwheat pancake, filled with lardoons and goat cheese, prepacked|196|8.1|16.3|10.6|||||
🍕|Pizza au chèvre, préemballée|Pizza, goat cheese, prepacked|241|9.9|27.1|9.9|||||
🥖|Ficelle picarde, préemballée|Ham and mushroom pancake in cheese sauce, prepacked|151|8.6|11.9|7.5|||||
🥧|Tarte épinard chèvre, préemballée|Tart, goat cheese and spinach, prepacked|233|6.7|21.3|13.1|||||
🍕|Tielle sétoise, préemballée|Pie, squid and spicy tomato sauce, prepacked|285|8.5|29.4|14.4|||||
🍕|Pizza au thon, préemballée|Pizza, tuna, prepacked|235|10.2|23.7|10.6|||||
🍕|Pizza kebab, préemballée|Pizza, kebab, prepacked|211|9.4|26.6|7|||||
🍕|Pizza au poulet, préemballée|Pizza, chicken, prepacked|211|9.9|28.2|6.1|||||
🍕|Pizza type raclette ou tartiflette, préemballée|Pizza, raclette or tartiflette cheese, prepacked|246|9.7|27.3|10.4|||||
🍕|Pizza au speck ou jambon cru, préemballée|Pizza, cured ham, prepacked|234|10.9|27.4|8.5|||||
🥪|Focaccia, garnie|Focaccia, filled|233|8|29.5|8.8|||||
🍕|Fougasse, garnie|Fougasse, filled|320|9.5|42.1|11.8|||||
🌭|Hot-dog, préemballé|Hot-dog, prepacked|278|10.9|26.3|13.8|||||
🍔|Hamburger, de restauration rapide|Hamburger, from fast food|251|13.3|29.5|8.4|||||
🍔|Cheeseburger, de restauration rapide|Cheeseburger, from fast food|290|13.7|22.3|15.8|||||
🍔|Double cheeseburger, de restauration rapide|Cheeseburger, double, from fast food|290|15.5|19.4|16.7|||||
🍔|Burger au poisson, de restauration rapide|Fish burger, from fast food|263|12.2|26.7|11.5|||||
🥪|Sandwich grec ou kebab, pita, crudités|Sandwich, pita bread, kebab and raw vegetables|232|15.2|17|10.9|||||
🥪|Sandwich grec ou kebab, baguette, crudités|Sandwich, baguette, kebab and raw vegetables|272|15|29.9|9.8|||||
🥪|Sandwich baguette, thon crudités mayonnaise, fait maison|Sandwich, baguette, tuna, raw vegetables and mayonnaise, homemade|275|10.3|32.1|11.3|||||
🥪|Sandwich panini, jambon cru mozzarella, tomates|Sandwich, panini bread, cured ham, mozzarella cheese and tomato, toasted|237|14.2|25.7|8.3|||||
🥪|Sandwich baguette, jambon, oeuf, crudités, beurre|Sandwich, baguette, ham, hard-boiled egg, raw vegetables and butter|225|10.1|31.7|6|||||
🥪|Sandwich baguette, poulet crudités mayonnaise, fait maison|Sandwich, baguette, chicken, raw vegetables and mayonnaise, homemade|263|10.4|34.9|8.5|||||
🥪|Sandwich baguette, jambon emmental, préemballé|Sandwich, baguette, ham and emmental cheese, prepacked|284|12.7|27.9|12.9|||||
🥪|Sandwich baguette, saumon fumé beurre|Sandwich, baguette, smoked salmon and butter|268|11.5|41.7|5.6|||||
🥪|Sandwich baguette, thon maïs crudités, préemballé|Sandwich, baguette, tuna, sweet corn and raw vegetables, prepacked|193|8.9|23.9|6|||||
🥪|Sandwich panini, trois fromages|Sandwich, panini bread, three-cheese, toasted|294|17|25|14|||||
🍔|Burger au poulet, de restauration rapide|Chicken burger, from fast food|249|12.7|23.8|11|||||
🥪|Pan bagnat|Large round sandwich with lettuce, tuna, anchovy and black olives|205|8|27.8|6.5|||||
🥪|Sandwich baguette, jambon beurre, fait maison|Sandwich, baguette, ham and butter, homemade|285|11.6|35.1|10.5|||||
🥪|Sandwich baguette, camembert beurre, fait maison|Sandwich, baguette, camembert cheese and butter, homemade|341|11.9|34.8|16.7|||||
🥪|Sandwich baguette, pâté cornichons|Sandwich, baguette, pâté and pickles|304|10.1|33.5|13.9|||||
🥪|Sandwich baguette, saucisson beurre, fait maison|Sandwich, baguette, dry sausage and butter, homemade|374|13.7|35.2|19.4|||||
🥪|Sandwich baguette, jambon emmental beurre|Sandwich, baguette, ham, emmental cheese and butter|298|13.4|30.2|13.2|||||
🥪|Sandwich (aliment moyen)|Sandwich (average)|280|12.4|30.3|11.7|||||
🍞|Toasts ou canapés salés, garnitures diverses, préemballés|Canapés (savoury toasts with various toppings), prepacked|251|9.1|22.4|13.3|||||
🥪|Sandwich baguette, crudités diverses mayonnaise|Sandwich, baguette, raw vegetables and mayonnaise|224|6.5|30.6|7.9|||||
🥪|Sandwich baguette, dinde crudités mayonnaise|Sandwich, baguette, turkey, raw vegetables and mayonnaise|257|12.4|31.2|8.8|||||
🥪|Sandwich baguette, oeuf crudités mayonnaise|Sandwich, baguette, egg, raw vegetables and mayonnaise|249|8.5|31.6|9.5|||||
🥪|Sandwich baguette, porc crudités mayonnaise|Sandwich, baguette, pork, raw vegetables and mayonnaise|272|12|31.2|10.6|||||
🥪|Sandwich baguette, merguez ketchup moutarde|Sandwich, baguette, merguez sausage, ketchup and mustard|289|13.1|32.7|11.4|||||
🥪|Sandwich baguette, salami beurre|Sandwich, baguette, salami and butter|381|12.5|33.9|21.4|||||
🥪|Croque-madame, fait maison|Toasted ham and cheese sandwich, topped with a fried egg, homemade|261|13.7|16.1|15.5|||||
🥪|Sandwich baguette (aliment moyen)|Sandwich baguette (average)|293|11.7|33.2|12.1|||||
🥪|Croque-monsieur, préemballé|Toasted ham and cheese sandwich, prepacked|253|10.6|26.1|11.4|||||
🥪|Sandwich pain de mie complet, thon crudités, préemballé|Sandwich, club, wholemeal bread, tuna and raw vegetables, prepacked|207|9.5|24.3|7.3|||||
🥪|Sandwich pain de mie complet, jambon fromage, préemballé|Sandwich, club, wholemeal bread, ham and cheese, prepacked|240|11.2|23.8|10.5|||||
🥪|Sandwich pain de mie complet, poulet crudités, préemballé|Sandwich, club, wholemeal bread, chicken and raw vegetables, prepacked|199|8.8|23|7.4|||||
🥪|Sandwich pain de mie complet, jambon, préemballé|Sandwich, club, wholemeal bread, ham, prepacked|246|10.1|26.3|10.5|||||
🥪|Sandwich baguette, thon crudités mayonnaise, vente à emporter|Sandwich, baguette, tuna, raw vegetables and mayonnaise, from fast food|232|9.3|28.8|8.5|||||
🥪|Sandwich baguette, jambon beurre, vente à emporter|Sandwich, baguette, ham and butter, takeaway|254|10.4|38.8|6|||||
🥪|Sandwich baguette, jambon emmental, vente à emporter|Sandwich, baguette, ham and emmental cheese, takeaway|263|12|34.5|8.2|||||
🥪|Sandwich baguette, poulet crudités mayonnaise, vente à emporter|Sandwich, baguette, chicken, raw vegetables and mayonnaise, takeaway|223|10.3|29.7|6.7|||||
🥪|Sandwich baguette, saucisson beurre, vente à emporter|Sandwich, baguette, dry sausage and butter, takeaway|293|10.4|36.9|11.3|||||
🥪|Sandwich baguette, camembert beurre, vente à emporter|Sandwich, baguette, camembert cheese and butter, takeaway|303|11.4|32.9|13.7|||||
🥪|Sandwich pain de mie complet, saucisson ou rosette, préemballé|Sandwich, club, wholemeal bread, dry sausage, prepacked|336|11.9|26.3|19.5|||||
🍔|Burger au poulet, préemballé|Chicken burger, prepacked|230|12.4|25.2|8.4|||||
🍔|Cheeseburger, préemballé|Cheeseburger, prepacked|265|13.6|22.7|13|||||
🥪|Sandwich pain de mie complet, bacon crudités, préemballé|Sandwich, club, wholemeal bread, bacon and raw vegetables, prepacked|257|9.3|25.8|12.4|||||
🥪|Wrap végétarien fromage crudités|Sandwich, wrap, vegetarian|246|9.3|19.5|13.8|||||
🥪|Wrap poulet crudités|Sandwich, wrap, chicken and raw vegetables|222|9.6|23.6|9.2|||||
🥪|Wrap jambon crudités|Sandwich, wrap, ham and raw vegetables|234|8.6|25.2|10.4|||||
🥪|Sandwich pain de mie complet, thon oeuf crudités, préemballé|Sandwich, club, wholemeal bread, tuna, egg and raw vegetables, prepacked|196|9.8|23.1|6.7|||||
🥪|Sandwich pain de mie complet, saumon fumé, préemballé|Sandwich, club, wholemeal bread, smoked salmon, prepacked|206|8.6|24.1|7.7|||||
🥪|Sandwich pain de mie complet, jambon oeuf crudités, préemballé|Sandwich, club, wholemeal bread, ham, egg and raw vegetables, prepacked|213|9|25.6|7.7|||||
🥪|Sandwich pain de mie complet, jambon fromage crudités, préemballé|Sandwich, club, wholemeal bread, ham, cheese and raw vegetables, prepacked|227|9.8|22.9|9.9|||||
🥪|Sandwich pain de mie complet, jambon crudités, préemballé|Sandwich, club, wholemeal bread, ham and raw vegetables, prepacked|197|8.5|22.4|7.6|||||
🥪|Sandwich pain viennois, jambon oeuf crudités, préemballé|Sandwich, Viennese bread, ham, egg and raw vegetables, prepacked|236|9.2|26.6|9.8|||||
🥪|Sandwich pain viennois, thon oeuf crudités, préemballé|Sandwich, Viennese bread, tuna, egg and raw vegetables, prepacked|229|9.7|26.6|8.7|||||
🥪|Sandwich pain viennois, poulet oeuf crudités, préemballé|Sandwich, Viennese bread, chicken, egg and raw vegetables, prepacked|218|9.9|27|7.3|||||
🥪|Sandwich pain viennois, poulet crudités, préemballé|Sandwich, Viennese bread, chicken and raw vegetables, prepacked|234|10.1|26.4|9.3|||||
🥪|Sandwich pain polaire, poulet crudités, préemballé|Sandwich, polar bread, chicken and raw vegetables, prepacked|218|9.8|28.1|7|||||
🥪|Sandwich pain polaire, saumon, préemballé|Sandwich, polar bread, salmon, prepacked|238|10.7|27.2|9.1|||||
🥪|Sandwich pain polaire, jambon fromage, préemballé|Sandwich, polar bread, ham and cheese, prepacked|266|10.5|27.2|12.3|||||
🥪|Sandwich pain de mie complet, poulet, préemballé|Sandwich, club, wholemeal bread, chicken, prepacked|229|11.2|25.3|8.5|||||
🥪|Sandwich baguette, poulet crudités, préemballé|Sandwich, baguette, chicken, raw vegetables, prepacked|216|9|28.2|7|||||
🍰|Cake salé (garniture : fromage, légumes, viande, poisson, volaille, etc.), préemballé|Savoury cake (with cheese, vegetables, meat, fish, poultry, etc.), prepacked|321|11.6|25.6|18.4|||||
🥟|Samossa ou samoussa ou brick garni, préemballé, cuit|Samosas or samoosas or filled filo pastry, prepacked, cooked|230|9.3|16.5|13.7|||||
🐟|Feuilleté ou friand au poisson et/ou fruits de mer, préemballé, à cuire|Fish or seafood in puff pastry, prepacked, to cook|260|6.5|27.9|13|||||
🥟|Spécialité chinoise type bouchée à la vapeur, préemballée, cuite|Chinese specialty or dumplings, prepacked|149|5.9|28|1.4|||||
🥓|Feuilleté ou friand jambon fromage, préemballé|Ham and cheese puffed pastry, prepacked|278|8.5|22.7|16.7|||||
🧀|Feuilleté ou friand au fromage, préemballé, à cuire|Cheese puff pastry, prepacked, to cook|283|6.1|26.2|16.9|||||
🐌|Feuilleté ou friand aux escargots, préemballé|Snails in puff pastry, prepacked|321|6.7|23.1|22.1|||||
🧀|Feuilleté ou friand au fromage, préemballé, cuit|Cheese puff pastry, prepacked, cooked|302|8.2|28.1|17.1|||||
🥟|Feuilleté ou friand à la viande, préemballé|Meat puff pastry, prepacked|354|9.6|27.3|22.6|||||
🥟|Bouchée à la reine, à la viande/volaille/quenelle|Vol-au-vent with meat/poultry/quenelle|296|6.1|24.5|18.9|||||
🥐|Croissant au jambon fromage, fait maison|Croissant filled with ham and cheese, homemade|264|7.9|24.8|14.6|||||
🥟|Rouleau de printemps|Spring roll|103|4.6|16.6|1.8|||||
🥟|Samoussa ou samossa ou brick garni, fait maison, cuit|Samosas or samoosas or filled filo pastry, home-made, cooked|187|12.2|8.5|11.5|||||
🥟|Bouchée à la reine, au poisson et fruits de mer, faite maison|Vol-au-vent with fish and seafood, homemade|208|6.7|13.7|13.8|||||
🥓|Feuilleté ou friand jambon fromage, fait maison|Ham and cheese puffed pastry, homemade|338|8.8|29.4|20.3|||||
🍩|Beignet de viande, volaille ou poisson, fait maison, cuit|Meat, poultry or fish fritters, home-made, cooked|238|18.7|10|13.5|||||
🥚|Brick à l'oeuf, fait maison, cuit|Fritter, filled with eggs (filo pastry), home-made, cooked|255|10.4|12.3|18.1|||||
🥟|Samossa ou samoussa ou brick au boeuf, fait maison, cuit|Brick pastry with beef, home-made, cooked|342|10.4|33.5|17|||||
🍎|Brick à la pomme de terre, fait maison, cuit|Fritter, filled with potatoes (filo pastry), home-made, cooked|215|3.2|19.6|13.4|||||
🥟|Feuilleté ou friand salé (aliment moyen)|Puff pastry, savoury (average)|311|8.4|27.5|18.2|||||
🥟|Bouchée à la reine, garnie (aliment moyen)|Vol-au-vent, filled (average)|252|6.4|19.1|16.3|||||
🥟|Nem ou pâté impérial, au poulet, préemballé, cuit|Egg roll or nem, with chicken, prepacked, cooked|197|8.1|20.9|8.1|||||
🥟|Nem ou pâté impérial, au porc, préemballé, cuit|Egg roll or nem, with pork, prepacked, cooked|237|6.9|22.6|12.7|||||
🥟|Nem ou pâté impérial, aux crevettes et/ou au crabe, préemballé, cuit|Egg roll or nem, with shrimp and/or crab, prepacked, cooked|213|7.4|23.7|9.2|||||
🥟|Nem ou pâté impérial, préemballé, cuit (aliment moyen)|Egg roll or nem, prepacked, cooked (average)|216|7.5|22.4|10|||||
🥐|Croissant au jambon fromage, préemballé|Croissant filled with ham and cheese, prepacked|258|8.9|22|14.5|||||
🥑|Avocat, chair sans peau, sans noyau, cru|Avocado, flesh without skin, pitted, raw|203|1.6|0|20.6|||||
🥬|Chayote ou christophine ou chouchou, crue|Chayote, raw|19.1|0.8|2.8|0.1|||||
🌻|Graine germée de luzerne, crue|Alfalfa seeds, sprouted|29.2|3.4|0.8|0.7|||||
🥬|Bette ou blette, côte (sans feuille), crue|Swiss chard, stalk without leaves, raw|12.8|1|1.6|0.5|||||
🍄|Champignon, tout type, cru|Mushroom, all types, raw|24.3|2.4|2.2|0.3|||||
🥗|Salade ou chicorée frisée, crue|Curly endive, raw|26|1.7|2.1|0.3|||||
🥬|Chou rouge, cru|Red cabbage, raw|26.4|1.1|4.3|0.5|||||
🥬|Chou-fleur, cru|Cauliflower, raw|24.9|1.8|2.1|0.7|||||
🥒|Concombre, chair et peau, cru|Cucumber, flesh and skin, raw|16.8|0.7|2.9|0.1|||||
🥒|Courgette, chair et peau, crue|Courgette or zucchini, flesh and skin, raw|16.7|1.2|1.8|0.3|||||
🥬|Cresson de fontaine, cru|Watercress, raw|15.5|2.3|1.1|0.1|||||
🥬|Céleri branche, cru|Celery stalk, raw|15.4|0.6|2.4|0.5|||||
🥬|Endive, crue|Chicory, raw|16.6|1.2|2.8|0.5|||||
🥬|Fenouil, cru|Fennel, raw|18.2|1|2.6|0.5|||||
🥬|Laitue, crue|Lettuce, raw|14.7|1.4|1.2|0.2|||||
🧅|Oignon, cru|Onion, raw|39|1.1|6.2|0.6|||||
🥬|Pissenlit, cru|Dandelion, raw|48.5|2.7|6.1|0.7|||||
🍐|Poireau, cru|Leek, raw|30.4|1.5|4.5|0.3|||||
🫑|Poivron, vert, jaune ou rouge, cru|Sweet pepper, green, yellow or red, raw|22.6|0.8|3.5|0.3|||||
🎃|Potiron, cru|Pumpkin, raw|20.1|1.1|3.5|0.1|||||
🥕|Radis rouge, cru|Radish, raw|11|0.9|1.5|0.5|||||
🥬|Artichaut, cru|Artichoke, globe, raw|45.4|3.3|4.8|0.1|||||
🍆|Aubergine, crue|Eggplant, raw|22.9|1|2.7|0.2|||||
🥬|Cardon, cru|Cardoon, raw|13.7|0.7|1.7|0.1|||||
🥬|Céleri-rave, cru|Celeriac, raw|26.3|1.4|4|0.5|||||
🍄|Champignon de Paris ou champignon de couche, cru|Button mushroom or cultivated mushroom, raw|21|2.1|1.8|0.4|||||
🥦|Brocoli, cru|Broccoli, raw|31.9|2.9|2.1|0.4|||||
🥬|Chou de Bruxelles, cru|Brussels sprout, raw|43.9|3.4|4.6|0.3|||||
🥬|Épinard, cru|Spinach, raw|33.3|2.7|3.1|0.4|||||
🫛|Haricot vert, cru|French bean, raw|31.9|1.8|4.1|0.2|||||
🥕|Navet, pelé, cru|Turnip, peeled, raw|25.6|0.9|4.4|0.1|||||
🥬|Chou-rave, cru|Kohlrabi, raw|25.1|1.7|2.4|0.1|||||
🥬|Chou vert, cru|Green cabbage, raw|24.4|1.4|2.7|0.1|||||
🫛|Haricot vert, surgelé, cru|French bean, frozen, raw|33.1|1.8|4.8|0.2|||||
🫛|Petits pois, crus|Garden peas, raw|81.2|5.4|11.4|0.4|||||
🥬|Chou-fleur, surgelé, cru|Cauliflower, frozen, raw|25.1|2|2.5|0.3|||||
🥬|Epinard, haché ou purée ou en branches, surgelé, cru|Spinach, frozen, raw|28|3.3|1|0.5|||||
🫛|Petits pois, surgelés, crus|Garden peas, frozen, raw|77.9|5.9|9.5|0.4|||||
🫑|Poivron vert, cru|Sweet pepper, green, raw|22.5|0.8|3.4|0.5|||||
🫑|Poivron rouge, cru|Sweet pepper, red, raw|33.6|1.1|6|0.5|||||
🥕|Radis noir, cru|Radish, black, raw|28.2|0.9|5.5|0.3|||||
🥬|Scarole, crue|Escaroles, raw|20.5|1.4|2|0.2|||||
🥬|Betterave rouge, crue|Beetroot, raw|40.2|1.6|6.3|0.2|||||
🧅|Échalote, crue|Shallot, raw|61.7|1.8|12.2|0.5|||||
🥬|Mâche, crue|Lamb's lettuce, raw|15|2|0.5|0.5|||||
🥬|Légumes, mélange surgelé, crus|Mixed vegetables, frozen, raw|65.1|2.3|5.7|2.6|||||
🍄|Champignon, chanterelle ou girolle, crue|Chanterelle or girolle mushroom, raw|24.7|1.5|1.8|0.5|||||
🍄|Champignon, morille, crue|Morel, raw|23.5|3.1|0.1|0.6|||||
🌽|Maïs doux, en épis, surgelé, cru|Corn, on the cob, frozen, raw|97.4|3.4|17|1.2|||||
🥬|Oseille, crue|Sorrel, raw|23.4|1.9|1.6|0.7|||||
🍄|Champignon, pleurote, crue|Oyster mushroom, raw|26.8|3.3|1.5|0.4|||||
🥬|Chou blanc, cru|White cabbage, raw|35.2|1.4|4.6|0.6|||||
🍅|Tomate verte, crue|Tomato, green, raw|24.8|1.2|4|0.2|||||
🥬|Batavia, crue|Lettuce, var. batavia, raw|14.9|1.2|1.8|0.5|||||
🎃|Courge musquée, chair sans peau, crue|Pumpkin (cucurbita moschata), flesh without skin, raw|23.5|0.6|4.6|0.1|||||
🎃|Potimarron, chair sans peau, cru|Red kuri squash, flesh without skin, raw|22.1|0.9|3.1|0.3|||||
🎃|Courge hokkaïdo, chair sans peau, crue|Sweet green hokkaido squash, flesh without skin, raw|56.1|1.4|10|0.6|||||
🎃|Courge melonnette, chair sans peau, crue|Squash, melonnette jaspée from Vendée, flesh without skin, raw|30.8|0.8|6|0.1|||||
🎃|Courge butternut (doubeurre), chair sans peau, crue|Squash, butternut, flesh without skin, raw|30.5|1|5.4|0.1|||||
🎃|Courge, crue|Squash, all types, raw|14.4|0.9|1.6|0.1|||||
🎃|Courge spaghetti, chair sans peau, crue|Squash, spaghetti, flesh without skin, raw|32.3|0.6|5.4|0.6|||||
🫑|Piment, cru|Chili pepper, raw|37.4|1.9|5.8|0.4|||||
🍄|Champignon, cèpe, cru|Cep or boletus mushroom, raw|28.8|3.2|2|0.5|||||
🥬|Chicorée rouge, crue|Red endive, raw|18.9|1.4|1.6|0.1|||||
🥬|Chicorée verte, crue|Green endive, raw|16.1|1.9|0.5|0.5|||||
🎃|Citrouille, chair sans peau, crue|Pumpkin, flesh without skin, raw|29.7|1|5.8|0.1|||||
🥬|Chou chinois pé-tsaï, cru|Chinese cabbage (nappa cabbage), raw|16.4|1.2|2.1|0.2|||||
🫑|Poivron jaune, cru|Sweet pepper, yellow, raw|29.4|0.9|4.7|0.3|||||
🥬|Laitue romaine, crue|Cos or romaine lettuce, raw|17.2|1.2|1.4|0.3|||||
🍅|Tomate cerise, crue|Tomato, cherry, raw|31.8|1.3|5.6|0.5|||||
🫘|Pois mange-tout ou pois gourmand, cru|Snow pea, raw|43|2.8|6.2|0.2|||||
🥕|Panais, cru|Parsnip, raw|67.9|1.2|12.6|0.3|||||
🌻|Graine germée de haricot mungo ou pousse de 'soja', crue|Mung bean, sprouted, raw|28.3|2.6|3.4|0.5|||||
🍅|Tomate côtelée ou coeur de boeuf, crue|Tomato, beef heart, raw|17.4|0.5|3.4|0.5|||||
🫘|Haricot beurre, cru|Butter bean or yellow bean, raw|37.6|1.8|5.6|0.1|||||
🥕|Salsifis noir, ou scorsonère d'Espagne, cru|Salsify, black, raw|83|3.1|15.3|0.3|||||
🥬|Bambou, pousse, crue|Bamboo shoots, raw|29.1|2.6|2.6|0.3|||||
🥬|Cresson alénois, cru|Garden cress, raw|23.8|2.6|1.2|0.7|||||
🥬|Laitue iceberg, crue|Iceberg lettuce, raw|17.3|0.9|2.5|0.1|||||
🥕|Rutabaga, cru|Rutabaga or Swede, raw|33.2|1.1|5.7|0.2|||||
🫘|Haricot beurre, surgelé, cru|Butter bean or yellow bean, frozen, raw|33.1|1.8|4.6|0.2|||||
🥦|Brocoli, surgelé, cru|Broccoli, frozen, raw|26.4|2.8|1.5|0.4|||||
🥬|Chou de Bruxelles, surgelé, cru|Brussels sprout, frozen, raw|45.2|3.8|4.7|0.4|||||
🥕|Carotte, surgelée, crue|Carrot, frozen, raw|33.6|0.8|5|0.5|||||
🥒|Concombre, chair sans peau, cru|Cucumber, flesh without skin, raw|11.1|0.6|2.2|0.5|||||
🫛|Petits pois et carottes, surgelés, crus|Garden peas and carrots, frozen, raw|53|3.4|7.1|0.5|||||
🥬|Roquette, crue|Roman rocket, raw|27.9|2.6|2.1|0.7|||||
🥬|Chou frisé, cru|Curly kale, raw|49.5|4.3|4.2|0.9|||||
🍄|Champignon de Paris ou champignon de couche, surgelé, cru|Button mushroom or cultivated mushroom, frozen, raw|16.1|1.9|0.9|0.2|||||
🥒|Courgette, chair et peau, surgelée, crue|Courgette or zucchini, flesh and skin, frozen, raw|16.5|1.1|2|0.1|||||
🥕|Crosne, surgelé, cru|Chinese or Japanese artichokes, frozen, raw|51.8|7.4|5.5|0|||||
🥬|Artichaut, fond, surgelé, cru|Artichoke globe, base, frozen, raw|54.5|1.9|7|0.4|||||
🌽|Maïs doux, surgelé, cru|Corn, frozen, raw|105|3.3|19.8|0.8|||||
🥕|Navet, surgelé, cru|Turnip, frozen, raw|20.4|1|2.8|0.2|||||
🧅|Oignon, surgelé, cru|Onion, frozen, raw|30.3|0.9|5.2|0.1|||||
🍐|Poireau, surgelé, cru|Leek, frozen, raw|26.6|1.5|3.4|0.3|||||
🥕|Salsifis, surgelé, cru|Salsify, frozen, raw|41.1|2.3|4.7|0.2|||||
🧅|Oignon rouge, cru|Red onion, raw|35|1.3|5.6|0.4|||||
🧅|Oignon jaune, cru|Yellow onion, raw|35.9|1.2|6.4|0.5|||||
🍲|Légumes pour potages, surgelés, crus|Mixed vegetables for soups, frozen, raw|33.9|1.3|5.8|0|||||
🐟|Julienne ou brunoise de légumes, surgelée, crue|Thinly-shredded or diced vegetables, frozen, raw|27.9|1.2|4.1|0.2|||||
🥘|Légumes pour ratatouille, surgelés|Mixed vegetables for ratatouille, frozen|21|1|3.2|0.1|||||
🥬|Printanière ou jardinière de légumes, surgelée, crue (petits pois, pommes de terre, haricots verts, carottes, oignon)|Spring vegetables, frozen, raw (green peas, potatoes, green beans, carrots, onions)|51.3|2.4|8.5|0.1|||||
🫘|Haricot plat, cru|Flat bean, raw|32.4|1.9|4.5|0.1|||||
🥬|Épinard, jeunes pousses pour salades, cru|Spinach, young leaves for salad, raw|17|2.1|0|0.4|||||
🥗|Mesclun ou salade, mélange de jeunes pousses|Mesclun or salads, mix of baby leaves|22|2|2.5|0|||||
🍅|Tomate ronde, crue|Tomato, round, raw|17.5|0.5|3.4|0.5|||||
🥬|Asperge, verte, crue|Asparagus, green, raw|24.7|2.5|2|0.3|||||
🥬|Chou romanesco ou brocoli à pomme, cru|Romanesco cauliflower or romanesco broccoli, raw|29.7|3|2.2|0.3|||||
🥬|Asperge, blanche ou violette, pelée, crue|Asparagus, white or purple, peeled, raw|21|2.2|1.6|0.1|||||
🥬|Salicorne (Salicornia sp.), crue|Glasswort (Salicornia sp.), fresh, raw|13.1|1|1|0.2|||||
🥗|Salade sucrine, crue|Lettuce, sucrine, raw|16.6|1.1|2.6|0.3|||||
🥗|Salade feuille de chêne, crue|Lettuce, oak-leaf, raw|10.7|1.1|1|0.5|||||
🥬|Chou chinois pak choï ou pak choy (feuilles vertes ressemblant à des blettes), cru|Chinese cabbage, pak choï ou pak choy, raw|14.6|1.5|1.2|0.2|||||
🍅|Tomate allongée, crue|Tomato, long, raw|18.8|0|3.3|0|||||
🥬|Chou kale, cru|Kale, raw|34.6|2.9|0.3|1.5|||||
🥬|Moringa, gousse, cru|Drumstick or moringa pods, raw|31.5|2.1|5.3|0.2|||||
🥬|Moringa, feuille, cru|Drumstick or moringaleaves, raw|75.3|9.4|6.3|1.4|||||
🍅|Tomate sans précision, crue (aliment moyen)|Tomato, raw (average)|19.2|0.6|3.7|0.5|||||
🍛|Légumes pour couscous, surgelés, crus|Mixed vegetables for couscous, frozen, raw|44.3|1.9|6.5|0.6|||||
🌻|Graine germée de lentille, fraîche, crue|Lentils seeds, sprouted, fresh, raw|123|9|19|0.6|||||
🍅|Tomate grappe, crue|Tomato, bunch, raw|19.8|0.5|3.7|0.5|||||
🥗|Salade verte, crue, sans assaisonnement|Green salad, raw, without seasoning|13.5|1|1.5|0.1|||||
🥬|Crudité, sans assaisonnement (aliment moyen)|Raw vegetables, without dressing (average)|27.7|0.9|3.1|1.1|||||
🍌|Banane plantain, crue|Plantain banana, raw|132|1.3|29.6|0.4|||||
🥬|Gombo, fruit, cru|Okra, raw|31|1.9|3.8|0.2|||||
🥬|Chayote ou christophine ou chouchou, bouillie/cuite à l'eau|Chayote, boiled/cooked in water|21.6|0.6|2.3|0.5|||||
🫑|Poivron, vert, jaune ou rouge, cuit (aliment moyen)|Sweet pepper, green , yellow or red, cooked (average)|33|1.1|5.4|0.3|||||
🥬|Artichaut, cuit|Artichoke, globe, cooked|33.2|2.5|1|0.3|||||
🥬|Betterave rouge, cuite|Beetroot, cooked|41.5|1.4|7.1|0.4|||||
🥬|Bette ou blette, côte (sans feuille), cuite|Swiss chard, stalk without leaves, cooked|11.2|0.7|1.2|0.5|||||
🥕|Carotte, appertisée, égouttée|Carrot, canned, drained|21.8|0.7|3.3|0.2|||||
🍄|Champignon, tout type, appertisé, égoutté|Mushroom, all types, canned, drained|24.9|1.9|2.6|0.3|||||
🥬|Chou vert, cuit|Green cabbage, cooked|24.1|1|3|0.5|||||
🥬|Chou-fleur, bouilli/cuit à l'eau|Cauliflower, boiled|20.9|1.6|1.6|0.5|||||
🥬|Coeur de palmier, appertisé, égoutté|Palm heart, canned, drained|41.5|2.5|5.5|0.6|||||
🥒|Courgette, chair et peau, cuite|Courgette or zucchini, flesh and skin, cooked|15.5|0.9|1.4|0.4|||||
🥬|Céleri-rave, cuit|Celeriac, cooked|36.5|1.3|4.6|0.9|||||
🥬|Épinard, cuit|Spinach, cooked|19.6|3.2|0.2|0.1|||||
🌻|Graine germée de haricot mungo ou pousse de 'soja', appertisée, égouttée|Mung bean, sprouted, canned, drained|22.4|1.5|2.6|0.1|||||
🫛|Haricot vert, cuit|French bean, cooked|29.4|2|3|0.2|||||
🥕|Navet, cuit|Turnip, cooked|25|0.9|3.8|0.2|||||
🧅|Oignon, cuit|Onion, cooked|34.6|1.3|6.2|0.2|||||
🫛|Petits pois, appertisés, égouttés|Garden peas, canned, drained|92.5|4.9|13.7|0.8|||||
🫛|Petits pois, cuits|Garden peas, cooked|61.4|5.8|4.7|0.9|||||
🥕|Salsifis, cuit|Salsify, cooked|67.7|2.7|12.3|0.2|||||
🍅|Tomate, pelée, appertisée, égouttée|Tomato, peeled, canned, drained|16.4|0.9|1.6|0.3|||||
🌽|Maïs doux, en épis, cuit|Corn, on the cob, cooked|106|3.4|18.6|1.5|||||
🥗|Macédoine de légumes, appertisée, égouttée|Mixed diced vegetables, canned, drained|40.4|2.3|5.6|0.3|||||
🥬|Épinard, appertisé, égoutté|Spinach, canned, drained|24.5|2.8|0.9|0.5|||||
🫛|Haricot vert, appertisé, égoutté|French bean, canned, drained|23.2|1.3|2.1|0.3|||||
🫘|Haricot beurre, appertisé, égoutté|Butter bean or yellow bean, canned, drained|23.2|1.2|3.2|0.2|||||
🌽|Maïs doux, appertisé, égoutté|Corn, sweet, canned, drained|105|2.7|18.3|1.7|||||
🥬|Artichaut, appertisé, égoutté|Artichoke, canned, drained|39.8|1.5|6.5|0.2|||||
🍅|Tomate, concentré, appertisé|Tomato paste, concentrated, canned|99.2|4.4|17.1|0.5|||||
🫛|Haricot vert, surgelé, cuit|French bean, frozen, cooked|33.7|1.5|5.1|0.2|||||
🥬|Artichaut, cuit à la vapeur sous pression|Artichoke, globe, steamed|46.4|2.6|3.2|0.3|||||
🥬|Asperge, appertisée, égouttée|Asparagus, canned, drained|20.3|1.6|1.2|0.7|||||
🥬|Chou de Bruxelles, appertisé, égoutté|Brussels sprout, canned, drained|37.8|2.5|4.1|0.5|||||
🥬|Céleri branche, appertisé, égoutté|Celery stalk, canned, drained|13.1|0.6|1.4|0.1|||||
🍄|Champignon de Paris ou champignon de couche, appertisé, égoutté|Button mushroom or cultivated mushroom, canned, drained|18.3|2|0.6|0.4|||||
🥕|Salsifis, appertisé, égoutté|Salsify, canned, drained|29.2|1.3|4.3|0.2|||||
🫑|Poivron vert, cuit|Sweet pepper, green, cooked|17.3|0.9|2.4|0.2|||||
🫑|Poivron rouge, cuit|Sweet pepper, red, cooked|37.9|1.2|6.4|0.3|||||
🫛|Petits pois et carottes, appertisés, égouttés|Garden peas and carrots, canned, drained|53.8|2.5|8.6|0.4|||||
🥬|Chou-rave, bouilli/cuit à l'eau|Kohlrabi, boiled/cooked in water|28|1.8|4.4|0.1|||||
🥬|Chou rouge, bouilli/cuit à l'eau|Red cabbage, boiled/cooked in water|25.3|1.5|3.3|0.1|||||
🎃|Potiron, cuit|Pumpkin, cooked|26.1|0.8|4.5|0.1|||||
🍄|Champignon de Paris ou champignon de couche, bouilli/cuit à l'eau|Button mushroom or cultivated mushroom, boiled/cooked in water|28.7|2.2|3|0.5|||||
🥬|Fenouil, bouilli/cuit à l'eau|Fennel, boiled/cooked in water|11.7|1.1|0.8|0.1|||||
🫛|Petits pois, surgelés, cuits|Garden peas, frozen, cooked|65.8|5.2|8|0.3|||||
🍄|Champignon de Paris ou champignon de couche, sauté/poêlé, sans matière grasse|Button mushroom or cultivated mushroom, sautéed/pan-fried, without added fat|38.4|4.4|4.5|0.6|||||
🥘|Fondue de poireau, préemballée|Leeks fondue or slow-simmered leeks, prepacked|58.4|1.1|0|5.2|||||
🍅|Tomate, pelée, appertisée, au jus, non égouttée|Tomato, peeled, canned, in juice, solids and liquids|21.8|0.8|3.1|0.2|||||
🎃|Courge butternut (doubeurre), chair sans peau, bouillie/cuite à l'eau|Squash, butternut, flesh without skin, boiled|28.2|0.7|4.6|0.2|||||
🎃|Courge spaghetti, chair sans peau, cuite|Squash, spaghetti, flesh without skin, cooked|28|0.7|5.1|0.3|||||
🥬|Artichaut, coeur, appertisé, égoutté|Artichoke, globe, heart, canned, drained|24.2|1.8|2.3|0.5|||||
🥬|Artichaut, fond, appertisé, égoutté|Artichoke, globe, base, canned, drained|23.4|1.2|3|0.5|||||
🥬|Tétragone cornue, cuite|New Zealand spinach, cooked|13.5|1.3|1|0.2|||||
🥕|Rutabaga, cuit|Rutabaga or Swede, cooked|26|0.9|4.3|0.2|||||
🍅|Tomate, chair, appertisée|Tomato flesh without skin, canned|22.6|1.2|3.6|0.5|||||
🍅|Tomate, purée, appertisée|Tomato puree, canned|47.6|1.5|8.4|0.2|||||
🥬|Bambou, pousses, appertisées, égouttées|Bamboo shoots, canned, drained|19.3|1.6|1.9|0.3|||||
🍄|Champignon, lentin comestible ou shiitaké, cuit|Shiitake mushroom, cooked|60.9|1.6|12.3|0.2|||||
🫘|Pois mange-tout ou pois gourmand, bouilli/cuit à l'eau|Snow pea, boiled/cooked in water|30.9|2.2|3.4|0.3|||||
🥬|Chou frisé, cuit|Curly kale, cooked|29.7|1.9|3.6|0.4|||||
🥬|Chou chinois pé-tsaï, sauté/poêlé|Chinese cabbage (nappa cabbage), sautéed/pan-fried, without added fat|18.9|1.1|2.8|0.5|||||
🥬|Cardon, cuit|Cardoon, cooked|22|0.8|3.6|0.1|||||
🍅|Tomate, chair et peau, bouillie/cuite à l'eau|Tomato, flesh and skin, boiled/cooked in water|17.4|0.9|2.8|0.1|||||
🫘|Pois mange-tout ou pois gourmands, cuits|Snow pea, cooked|47.3|3.5|5.9|0.4|||||
🧅|Échalote, cuite|Shallot, cooked|69.3|2.1|13.5|0.5|||||
🫛|Haricots verts, purée|French bean, puree|56.3|1.7|4.2|2.9|||||
🥬|Légumes (3-4 sortes en mélange), purée|Vegetables (3-4 types), mashed|61.2|1.9|4.2|3.4|||||
🥦|Brocoli, purée|Broccoli, puree|29|2.5|2.8|0.4|||||
🍅|Tomate, coulis, appertisé (purée de tomates mi-réduite à 11%)|Tomato coulis, canned (tomato puree semi-reduced 11%)|45.5|2|7.6|0.2|||||
🥕|Carotte, purée|Carrots, puree|30.1|0.9|5.1|0.3|||||
🥒|Courgette, purée|Courgette or zucchini, puree|57.3|2.8|6.5|1.9|||||
🍅|Tomate, double concentré, appertisé|Tomato paste, double concentrate, canned|99.5|3.8|19.3|0.5|||||
🥗|Macédoine de légumes, précuite, à finir de cuire, surgelée|Mixed diced vegetables, pre-cooked, to be recooked, frozen|62.4|4|7.5|0.5|||||
🫑|Poivron rouge, appertisé, égoutté|Sweet pepper, red, canned, drained|26.3|1|4.5|0.2|||||
🥬|Asperge blanche, bouillie/cuite à l'eau|Asparagus, white, boiled/cooked in water|17.3|1.4|1.6|0.3|||||
🥬|Céleri-rave, purée|Celeriac, puree|26.2|1.4|2.8|0.2|||||
🫛|Petits pois, purée|Garden peas, puree|86|4.8|8|2.8|||||
🍅|Tomate, chair et peau, rôtie/cuite au four|Tomato, flesh and skin, roasted/baked|24|1|3.5|0.4|||||
🥬|Chou romanesco ou brocoli à pomme, cuit|Romanesco cauliflower or romanesco broccoli, cooked|34.5|3|2|0.8|||||
🎃|Potimarron, chair sans peau, cuit à l'étouffée|Red kuri squash, flesh without skin, braised|44.2|1.3|7|0.5|||||
🎃|Courge butternut (doubeurre), chair sans peau, cuite|Pumpkin (cucurbita moschata), flesh without skin, cooked|28.9|1.1|5.2|0.5|||||
🥕|Carotte, purée cuisinée à la crème, préemballée|Carrots, , seasoned puree with cream, prepacked|43.7|1.4|4.6|1.6|||||
🥬|Asperge verte, bouillie/cuite à l'eau|Asparagus, green, boiled/cooked in water|25.3|2.7|1.7|0.3|||||
🍆|Aubergine, chair et peau, rôtie/cuite au four|Eggplant, flesh and skin, roasted/baked|31.1|1.3|3.8|0.3|||||
🥬|Bette ou blette, côte et feuille, bouillie/cuite à l'eau|Swiss chard, leaf and stalk, boiled/cooked in water|15.6|0.9|1.4|0.3|||||
🥦|Brocoli, bouilli/cuit à l'eau, croquant|Broccoli, boiled/cooked in water, crunchy|22.2|2.5|1.2|0.4|||||
🥦|Brocoli, bouilli/cuit à l'eau, fondant|Broccoli, boiled/cooked in water, tender|21.8|2.2|1|0.5|||||
🥦|Brocoli, cuit à la vapeur|Broccoli, steamed|38|4.1|2.5|0.7|||||
🥕|Carotte, bouillie/cuite à l'eau, croquante|Carrot, boiled/cooked in water, crunchy|33.1|0.8|6.3|0.3|||||
🥕|Carotte, bouillie/cuite à l'eau, fondante|Carrot, boiled/cooked in water, tender|29.6|0.2|5.7|0.3|||||
🥕|Carotte, cuite à la vapeur|Carrot, steamed|40.3|0.6|7.3|0.3|||||
🥬|Chou blanc, bouilli/cuit à l'eau|White cabbage, boiled/cooked in water|20.8|1|3.2|0.3|||||
🥬|Chou de Bruxelles, bouilli/cuit à l'eau|Brussels sprout, boiled/cooked in water|44.4|3.2|5.4|0.3|||||
🥬|Chou rouge, cuit à l'étouffée|Red cabbage, braised|33.9|1.2|5.7|0.3|||||
🥬|Chou vert, bouilli/cuit à l'eau|Green cabbage, boiled/cooked in water|19|1.6|1.8|0.3|||||
🥬|Chou-fleur, cuit à la vapeur|Cauliflower, steamed|30.5|2.6|3.4|0.3|||||
🥒|Courgette, chair et peau, rôtie/cuite au four|Courgette or zucchini, flesh and skin, roasted/baked|20.3|1.5|3.1|0.3|||||
🥬|Céleri branche, cuit à l'étouffée|Celery stalk, braised|14.7|0.8|2.5|0.3|||||
🥬|Céleri rave, bouilli/cuit à l'eau|Celeriac, boiled/cooked in water|26.2|0.9|4.3|0.3|||||
🥬|Endive, rôtie/cuite au four|Chicory, roasted/baked|22|1.1|4.4|0.3|||||
🥬|Fenouil, cuit à l'étouffée|Fennel, braised|11.8|0.2|1.9|0.3|||||
🫘|Haricot beurre, bouilli/cuit à l'eau|Butter bean or yellow bean, boiled/cooked in water|35|2.2|4.5|0.3|||||
🫛|Haricot vert, bouilli/cuit à l'eau|French bean, boiled/cooked in water|27|1.8|3.4|0.3|||||
🥕|Navet, bouilli/cuit à l'eau|Turnip, boiled/cooked in water|18.4|0.8|3.2|0.3|||||
🧅|Oignon blanc ou jaune, sauté/poêlé sans matière grasse|Onion, white or yellow, sautéed/pan-fried, without added fat|39.2|1.6|6.7|0.3|||||
🧅|Oignon nouveau ou oignon frais ou cébette, sauté/poêlé sans matière grasse|Spring onion, sautéed/pan-fried, without added fat|28|1.1|3.6|0.3|||||
🧅|Oignon rouge, sauté/poêlé|Onion, red, sautéed/pan-fried, without added fat|41.5|1.7|7.5|0.3|||||
🥕|Panais, cuit à l'étouffée|Parsnip, braised|91.2|1.9|16.6|0.5|||||
🫛|Petits pois, bouillis/cuits à l'eau|Garden peas, boiled/cooked in water|80.7|6.4|9.9|0.6|||||
🍐|Poireau, bouilli/cuit à l'eau|Leek, boiled/cooked in water|24.7|2.6|2.2|0.3|||||
🫑|Poivron jaune, sauté/poêlé|Sweet pepper, yellow, sautéed/pan-fried, without added fat|34.5|1|5.3|0.6|||||
🫑|Poivron rouge, sauté/poêlé|Sweet pepper, red, sautéed/pan-fried, without added fat|33|0.9|6.5|0.3|||||
🫑|Poivron vert, sauté/poêlé|Sweet pepper, green, sautéed/pan-fried, without added fat|27.3|1.2|3.5|0.3|||||
🎃|Potimarron, chair sans peau, bouilli/cuit à l'eau|Red kuri squash, flesh without skin, boiled/cooked in water|38.6|1.1|6.9|0.3|||||
🎃|Potiron, rôti/cuit au four|Pumpkin, roasted/baked|28.2|0.2|5.7|0.3|||||
🥕|Salsifis, bouilli/cuit à l'eau|Salsify, boiled/cooked in water|56.9|2.6|9.3|0.3|||||
🧅|Échalote, sautée/poêlée sans matière grasse|Shallot, sautéed/pan-fried, without added fat|67.3|2|12.3|0.4|||||
🥬|Épinard, bouilli/cuit à l'eau|Spinach, boiled/cooked in water|26.8|3.4|0|0.7|||||
🥬|Chou chinois pak choï ou pak choy (feuilles vertes ressemblant à des blettes), cuit|Chinese cabbage, pak choï ou pak choy, cooked|12.8|1.6|0.8|0.2|||||
🥬|Asperge, bouillie/cuite à l'eau (aliment moyen)|Asparagus, boiled/cooked in water (average)|20.7|2|1.7|0.3|||||
🥦|Brocoli, bouilli/cuit à l'eau (aliment moyen)|Broccoli, boiled/cooked in water (average)|21.8|2.2|1|0.5|||||
🥦|Brocoli, cuit (aliment moyen)|Broccoli, cooked (average)|30|3.2|1.8|0.6|||||
🥕|Carotte, bouillie/cuite à l'eau (aliment moyen)|Carrot, boiled/cooked in water (average)|29.6|0.2|5.7|0.3|||||
🥕|Carotte, cuite (aliment moyen)|Carrot, cooked (average)|33|0.4|6.2|0.2|||||
🥬|Céleri branche, cuit (aliment moyen)|Celery stalk, cooked (average)|13.1|0.6|1.4|0.1|||||
🥬|Chou rouge, cuit (aliment moyen)|Red cabbage, cooked (average)|31.8|1.3|5.1|0.1|||||
🥬|Fenouil, cuit (aliment moyen)|Fennel, cooked (average)|11.8|0.4|1.8|0.3|||||
🎃|Potimarron, chair sans peau, cuit (aliment moyen)|Red kuri squash, flesh without skin, cooked (average)|38.6|1.1|6.9|0.3|||||
🍅|Tomate, chair et peau, cuite (aliment moyen)|Tomato, flesh and skin, cooked (average)|19.8|1|3.1|0.2|||||
🍛|Légumes pour couscous, cuits|Mixed vegetables for couscous, cooked|29.6|1.6|3.9|0.4|||||
🥬|Légume cuit (aliment moyen)|Vegetable, cooked (average)|28.7|1.7|3.7|0.3|||||
🥕|Crosne, cuit|Chinese or Japanese artichokes, cooked|49|2.1|9.1|0.5|||||
🥬|Gombo, fruit, cuit|Okra, cooked|22.4|1.9|2|0.2|||||
🥕|Carotte, déshydratée|Carrot, dehydrated|317|8.1|56|1.5|||||
🧅|Oignon, séché|Onion, dried|355|8.9|74.1|0.5|||||
🍅|Tomate, séchée|Tomato, dried|257.1|14.1|43.5|3|||||
🍄|Champignon, lentin comestible ou shiitaké, séché|Shiitake mushroom, dried|316|9.6|63.9|1|||||
🍅|Tomate, séchée, à l'huile|Tomato, dried, in oil|171|5.1|8|13.2|||||
🥬|Chayote ou christophine ou chouchou à peau blanche, chair sans peau, sans noyau, cuite à la vapeur, prélevée à la Martinique|Chayote, white skin, flesh without skin, pitted, steamed, sampled in the island of La Martinique|28.9|1.2|5.9|0|||||
🥬|Chayote ou christophine ou chouchou à peau verte, chair sans peau, sans noyau, cuite à la vapeur, prélevée à la Martinique|Chayote, green skin, flesh without skin, pitted, steamed, sampled in the island of La Martinique|23.5|1.2|4.6|0|||||
🥬|Cresson, feuille, cru, prélevé à la Martinique|Watercress, leaf, raw, sampled in the island of La Martinique|9.9|2.2|0|0.1|||||
🌾|Farine de pulpe de patate douce, prélevée à la Martinique|Sweet potato flour, sampled in the island of La Martinique|223|0|50.1|0|||||
🍞|Fruit à pain, chair sans peau, cuit à la vapeur, prélevé à la Martinique|Breadfruit, flesh without skin, steamed, sampled in the island of La Martinique|90.1|1.3|21|0.1|||||
🥬|Giraumon (variété locale), chair sans peau, cuit à la vapeur, prélevé à la Martinique|Pumpkin (local variety), flesh without skin, steamed, sampled in the island of La Martinique|23.3|1.1|4.5|0.1|||||
🥬|Giraumon (variété phoenix), chair sans peau, cuit à la vapeur, prélevé à la Martinique|Pumpkin (phoenix variety), flesh without skin, steamed, sampled in the island of La Martinique|27.1|1|5.6|0.1|||||
🥬|Gombo, entier, cuit à la vapeur, prélevé à la Martinique|Okra, whole, canned, steamed, sampled in the island of La Martinique|28.7|1.8|4.7|0.3|||||
🥬|Gombo, sans pédoncule, blanchi, surgelé, prélevé à la Martinique|Okra, flesh without peduncle, blanched, frozen, sampled in the island of La Martinique|23|0.2|5.3|0.1|||||
🍠|Igname cousse-couche, pulpe, cuit à la vapeur, prélevé à la Martinique|Yam cousse-couche, pulp, steamed, sampled in the island of La Martinique|88.9|1.6|17.9|0.3|||||
🍠|Igname jaune, pulpe, cuit à la vapeur, prélevé à la Martinique|Yam yellow, pulp, steamed, sampled in the island of La Martinique|127|2|27.6|0.4|||||
🍠|Igname saint martin, pulpe, cuit à la vapeur, prélevé à la Martinique|Yam St Martin, pulp, steamed, sampled in the island of La Martinique|93.3|2.2|18.4|0.3|||||
🥔|Patate douce, pulpe, cuite à la vapeur, prélevée à la Martinique|Sweet potatoes, pulp, steamed, sampled in the island of La Martinique|126|1.5|25.2|0.1|||||
🫘|Pois d'Angole, entier, cuit à la vapeur, prélevé à la Martinique|Pigeon pea, whole, steamed, sampled in the island of La Martinique|116.3|16.3|11.1|0.7|||||
🍞|Fruit à pain, cru|Breadfruit, raw|95.2|1.1|22.2|0.2|||||
🥬|Brèdes chou de Chine ou bok choy ou pak choï, tiges et feuilles, cuites à la vapeur, prélevées à La Réunion (Brassica rapa subsp. Chinensis)|Chinese cabbageor bok choï bredes, rods and leafs, steamed, from the island La Réunion (Brassica rapa subsp. Chinensis)|16.4|1.7|1.7|0.3|||||
🥬|Chayote ou christophine ou chouchou, chair sans peau, sans noyau, cuite à la vapeur, prélevée à La Réunion (Sechium edule)|Chayote, without skin, pitted, steamed, sampled in the island La Réunion (Sechium edule)|20.9|0.6|3.5|0.3|||||
🥔|Tapioca ou perles du Japon, cru|Tapioca, raw|354|0.2|87.8|0|||||
🍎|Pomme de terre, sans peau, rôtie/cuite au four|Potato, peeled, roasted/baked|91.9|2|20.1|0.1|||||
🍎|Pomme de terre, bouillie/cuite à l'eau|Potato, boiled/cooked in water|81|1.8|16.8|0.3|||||
🍟|Chips de pommes de terre nature ou aromatisées|Potato, crisps, plain or flavoured, standard|532|6|51|32.7|||||
🍎|Pomme de terre nouvelle ou primeur, bouillie/cuite à l'eau|Potato, new, boiled/cooked in water|71.6|1.4|15|0.3|||||
🍎|Pomme de terre, sans peau, crue|Potato, peeled, raw|80|2|16.2|0.1|||||
🍎|Pomme de terre, appertisée, égouttée|Potato, canned, drained|57.2|1.6|10.7|0.4|||||
🍎|Pomme de terre noisette, surgelée, à cuire|Noisette potato, frozen, raw|179|2.4|25.3|7|||||
🍎|Pomme de terre vapeur, sous vide|Potato, steamed, vacuum-packed|76|1.8|15.8|0.2|||||
🍎|Pomme de terre poêlée, avec matière grasse|Potato, sautéed/pan-fried with fat|137|2.5|17.3|5.7|||||
🥣|Flocons de pomme de terre, au lait ou à la crème, déshydratés|Potato flakes, dehydrated, with milk or cream|376|10.1|71|4|||||
🥣|Purée de pomme de terre, à base de flocons, reconstituée avec lait entier et matière grasse|Mashed potatoes, made from flakes, reconstituted with whole milk, with added fat|107|1.9|12.6|5.2|||||
🥣|Purée de pomme de terre, avec lait et beurre, sans sel ajouté|Mashed potatoes, prepared with milk and butter, no added salt|94.8|1.9|15.7|2.4|||||
🥣|Purée de pomme de terre, à base de flocons, reconstituée avec lait demi-écrémé et eau, non salée|Mashed potatoes, made from flakes, reconstituted with semi-skimmed milk and water, no added salt|68.5|2.6|12.4|0.5|||||
🍎|Pomme de terre dauphine, surgelée, à cuire|Dauphine potato, frozen, raw|242|4.2|19.7|15.7|||||
🍎|Pomme de terre dauphine, surgelée, cuite|Dauphine potato, frozen, cooked|302|4.5|30.2|17.7|||||
🥣|Flocons de pomme de terre, nature, déshydratés|Potato flakes, dehydrated, plain|346|8|73.5|0.4|||||
🍎|Pomme de terre nouvelle ou primeur, crue|Potato, new, raw|76.4|1.9|15.8|0.3|||||
🍟|Potatoes ou wedges ou quartiers de pommes de terre épicés, surgelées, cuites|Potato wedge, spiced, frozen, cooked|175|3.2|25.3|5.8|||||
🍎|Pomme de terre, rôtie/cuite au four|Potato, roasted/baked|91.4|2.5|19|0.1|||||
🍎|Pomme de terre sautée/poêlée/rissolée, préfrite, surgelée, cuite|Potato, sautéed/pan-fried, pre-fried, frozen, cooked|156|2.8|23|4.8|||||
🍎|Pomme de terre de conservation, sans peau, bouillie/cuite à l'eau|Potato, ware, peeled, boiled/cooked in water|72.6|1.8|15.4|0.5|||||
🍎|Pomme de terre nouvelle ou primeur, bouillie/cuite à l'eau, sans peau|Potato, early, peeled, boiled/cooked in water|71.1|1.8|14.9|0.1|||||
🍟|Frites de pommes de terre, surgelées, rôties/cuites au four|French fries or chips, frozen, roasted/baked|213|3.8|32.6|6.6|||||
🍟|Frites de pommes de terre, surgelées, cuites en friteuse|French fries or chips, frozen, deep-fried|258|3.3|32.7|11.9|||||
🍎|Pomme de terre duchesse, surgelée, cuite|Duchesse potato, frozen, cooked|218|3.4|29.6|8.5|||||
🍎|Pomme de terre noisette, surgelée, cuite|Noisette potato, frozen, cooked|191|2.8|28.4|6.6|||||
🍎|Pomme de terre sautée/poêlée/rissolée à la graisse de canard|Potato, sautéed/pan-fried with goose fat|200|2.4|20.8|11.4|||||
🍟|Chips de pommes de terre nature ou aromatisées, à l'ancienne|Potato crisps, plain or flavoured, old style|551|5.6|46.7|36.9|||||
🍟|Chips de pommes de terre nature ou aromatisées, allégées en matière grasse (et assimilés )|Potato crisps and similar, plain or flavoured, reduced fat|481|6.6|61.4|22.1|||||
🍪|Rostis ou galette de pomme de terre|Rostis|182|2.4|22.5|8.3|||||
🥣|Purée de pomme de terre, avec lait et beurre, salée|Mashed potatoes, prepared with milk and butter, salted|117|2|11.3|6.7|||||
🍎|Pomme de terre duchesse, surgelée, à cuire|Duchesse potato, frozen, raw|157|2.4|21.4|6.3|||||
🍎|Pomme de terre sautée/poêlée/rissolée, préfrite, surgelée, à cuire|Potato, sautéed/pan-fried, pre-fried, frozen, raw|137|2.4|20.4|4.5|||||
🍟|Frites de pommes de terre, surgelées, préfrites, pour cuisson au four|French fries or chips, frozen, pre-fried, raw, to cook in the oven|142|2.4|21|4.7|||||
🍟|Frites de pommes de terre, surgelées, préfrites, pour cuisson micro-onde|French fries or chips, frozen, pre-fried, aw, to be microwave|223|3.3|27.2|10.2|||||
🍟|Frites de pommes de terre, surgelées, préfrites, pour cuisson en friteuse|French fries or chips, frozen, pre-fried, raw, to deep-fry|244|3.1|29.1|12.1|||||
🥣|Purée de pomme de terre (aliment moyen)|Mashed potatoes (average)|96.8|2.1|13|3.7|||||
🍎|Pomme de terre, cuite (aliment moyen)|Potato, cooked (average food)|94.9|2|17.2|1.6|||||
🥪|Croquette de pomme de terre, surgelée, à cuire|Potato, croquette, frozen, raw|164|2.5|22.4|6.6|||||
🍟|Chips de pommes de terre nature ou aromatisées, sans sel ajouté|Potato, crisps, plain or flavoured, no added salt|503|6.2|47.6|30.8|||||
🥘|Poêlée de pommes de terre à la sarladaise (graisse de canard, ail et persil), surgelée, à cuire|Potato, sarladaise-style (goose fat, garlic and parsley), frozen, raw|203|2.3|20.9|11.6|||||
🍟|Potatoes ou wedges ou quartiers de pommes de terre épicés, surgelées, à cuire|Potato wedge, spiced, frozen, raw|141|2.5|20.3|5|||||
🍎|Pomme de terre grenaille, préfrite, surgelée, à cuire|Potato, grenaille, pre-fried, frozen, raw|133|2.4|17.9|5.3|||||
🥔|Patate douce, crue|Sweet potato, raw|81.2|1.6|17.1|0.1|||||
🥔|Patate douce, purée, cuisinée à la crème|Sweet potato, puree, cooked with cream|79.8|1.1|12.1|2|||||
🍠|Topinambour, cuit|Jerusalem artichoke, cooked|69.3|1.8|14.4|0|||||
🍠|Topinambour, cru|Jerusalem artichoke, raw|74.7|2|15.8|0|||||
🍌|Banane plantain, cuite|Plantain banana, cooked|125|0.8|28.9|0.2|||||
🥔|Taro, tubercule, cru|Taro, tuber, raw|105|1.5|22.4|0.2|||||
🥔|Taro, tubercule, cuit|Taro, tuber, cooked|131|0.5|29.5|0.1|||||
🍠|Igname, pelée, crue|Yam, peeled, raw|111|1.5|23.7|0.2|||||
🍠|Igname, épluchée, bouillie/cuite à l'eau|Yam, peeled, boiled/cooked in water|109|1.5|23.6|0.1|||||
🍠|Igname, crue|Yam, raw|111|1.2|23.9|0.2|||||
🍠|Manioc, racine crue|Cassava or manioc, root, raw|157|1.4|36.3|0.3|||||
🍠|Manioc, racine cuite|Cassava or manioc, root, cooked|135|0.7|32.8|0|||||
🫘|Haricot coco, bouilli/cuit à l'eau|Coco bean, boiled/cooked in water|130|9.6|13.7|0.5|||||
🫘|Lentille, bouillie/cuite à l'eau (aliment moyen)|Lentil, boiled/cooked in water (average)|125|10.1|16.2|0.6|||||
🫘|Fève, bouillie/cuite à l'eau|Broad bean, boiled/cooked in water|83.3|8.1|9.3|0.8|||||
🫘|Haricot blanc, bouilli/cuit à l'eau|Haricot bean, boiled/cooked in water|112|6.8|12|1.1|||||
🫘|Haricot rouge, bouilli/cuit à l'eau|Red kidney bean, boiled/cooked in water|116|9.6|12.3|0.6|||||
🫘|Pois cassé, bouilli/cuit à l'eau|Split pea, boiled/cooked in water|129|8.6|16.3|1.5|||||
🫘|Pois chiche, bouilli/cuit à l'eau|Chick pea, boiled/cooked in water|148|8.3|17.7|3|||||
🫘|Haricot flageolet, appertisé, égoutté|Flageolet bean, canned, drained|92.9|6.1|12.2|0.8|||||
🫘|Lentille, cuisinée, appertisée, égouttée|Lentil, seasoned, canned, drained|90.4|6.8|12.3|0.6|||||
🫘|Haricot blanc, appertisé, égoutté|Haricot bean, canned, drained|85.5|5.9|10.9|0.5|||||
🫘|Haricot flageolet, bouilli/cuit à l'eau|Flageolet bean, boiled/cooked in water|112|6.8|12|1.1|||||
🫘|Haricot rouge, appertisé, égoutté|Red kidney bean, canned, drained|108|8.3|13|1|||||
🫘|Haricot mungo, frais, bouilli/cuit à l'eau|Mung bean, fresh, boiled/cooked in water|95.7|7.5|11.9|0.6|||||
🫘|Pois chiche, appertisé, égoutté|Chick pea, canned, drained|122|6.7|15|2.7|||||
🫘|Haricot flageolet, vert, bouilli/cuit à l'eau|Flageolet bean, green, boiled/cooked in water|115|8.5|13|0.9|||||
🫘|Fève, pelée, fraîche, surgelée, bouillie/cuite à l'eau|Broad bean, peeled, fresh, frozen, boiled/cooked in water|71.9|6.4|9|0.5|||||
🫘|Fève, fraîche, surgelée, bouillie/cuite à l'eau|Broad bean, fresh, frozen, boiled/cooked in water|63.6|5.6|7.4|0.5|||||
🫘|Lentille verte, bouillie/cuite à l'eau|Lentil, green, boiled/cooked in water|125|10.1|16.2|0.6|||||
🫘|Lentille blonde, bouillie/cuite à l'eau|Lentil, blond, boiled/cooked in water|122|9.7|16.3|0.7|||||
🫘|Lentille corail, bouillie/cuite à l'eau|Lentil, pink or red, boiled/cooked in water|123|10.6|15|0.5|||||
🫘|Légume sec, cuit (aliment moyen)|Legume, cooked (average)|113|8.2|13.8|0.8|||||
🫘|Fève à écosser, fraîche, crue|Broad bean, to shell, fresh, raw|61.5|6.8|4.2|0.7|||||
🫘|Pois d'Angole vert, frais, cru|Pigeon-pea, immature, fresh, raw|129|7.2|18.8|1.6|||||
🫘|Haricot de Lima ou pois savon ou pois du Cap ou pois souche, cru|Lima bean, raw|105|6.8|15.3|0.9|||||
🫘|Haricot flageolet, frais, surgelé, cru|flageolet bean, fresh, frozen, raw|153|9.3|25.6|0.5|||||
🫘|Fève, pelée, fraîche, surgelée, crue|Broad bean, peeled, fresh, frozen, raw|99.3|9.6|12.2|0.3|||||
🫘|Lentille, sèche (aliment moyen)|Lentil, dried (average)|327|25.1|44.5|1.8|||||
🫘|Haricot blanc, sec|Haricot bean, dried|307|23.4|43.9|0.8|||||
🫘|Pois cassé, sec|Split pea, dried|347|23.8|47.5|1.2|||||
🫘|Pois chiche, sec|Chick pea, dried|350|20.5|47.5|6|||||
🫘|Fève, sèche|Broad bean, dried|301|26.1|33.3|1.5|||||
🫘|Haricot rouge, sec|Red kidney bean, dried|314|22.5|46.1|1.1|||||
🫘|Haricot mungo, sec|Beans, mung, mature, seeds, dried|343|25.2|47.6|1.6|||||
🫘|Lupin, graine, sec|Lupin, seed, dried|356|36.2|21.5|9.7|||||
🫘|Lentille corail, sèche|Lentil, pink or red, dried|328|27.7|44.9|0.8|||||
🫘|Haricot flageolet, vert, sec|Flageolet bean, green, dried|315|19.1|42.1|2.6|||||
🫘|Lentille verte, sèche|Lentil, green, dried|327|25.1|44.5|1.8|||||
🫘|Lentille blonde, sèche|Lentil, blond, dried|339|26.1|48.3|1.9|||||
🍑|Abricot, dénoyauté, cru|Apricot, pitted, raw|44.1|0.8|9|0.5|||||
🍍|Ananas, chair sans peau, cru|Pineapple, flesh without skin, raw|51.6|0.2|11.7|0.5|||||
🍌|Banane, chair sans peau, crue|Banana, flesh without skin, raw|87.6|1.1|19.7|0.5|||||
🫐|Cassis, cru|Black currant, raw|70.2|1.4|9.7|0.4|||||
🍒|Ceriser, chair et peau, sans noyau, crue|Cherry, flesh and skin, pitted, raw|53.7|0.8|13|0.3|||||
🍋|Citron, chair sans peau, sans pépins, cru|Lemon, flesh without skin, without seeds, raw|24.3|0.2|1.6|0.5|||||
🍐|Coing, cru|Quince, raw|59|0.4|12.5|0.1|||||
🍎|Figue, crue|Fig, raw|67.6|1.2|13.5|0.5|||||
🍓|Fraise, crue|Strawberry, raw|35.1|0.6|6|0.5|||||
🍓|Framboise, crue|Raspberry, raw|47.9|1.2|5.8|0.8|||||
🥭|Fruit de la passion ou maracudja, chair sans peau, avec pépins, cru|Passion fruit, flesh without skin, with seeds, raw|102|2.1|10.9|3|||||
🥭|Grenade, chair sans peau, avec pépins, crue|Pomegranate, flesh without skin, with seeds, raw|81|1.4|14.3|1.2|||||
🫐|Groseille, crue|Red currant, raw|67.2|1.6|7.1|0.7|||||
🫐|Groseille à maquereau, crue|Gooseberry, raw|39.4|0.9|4.5|0.6|||||
🥝|Kiwi, chair sans peau, avec pépins, cru|Kiwi fruit, flesh without skin, with seeds, raw|60.9|0.9|11|0.6|||||
🥭|Litchi, chair sans peau, sans noyau, cru|Lithchi, flesh without skin, pitted, flesh without skin, raw|77.5|1.1|16.1|0.5|||||
🍊|Clémentine ou mandarine, chair sans peau, sans pépins, crue|Clementine or Mandarin orange, flesh without skin, without seeds, raw|45.5|0.8|9.2|0.5|||||
🥭|Mangue, chair sans peau, sans noyau, crue|Mango, flesh without skin, pitted, raw|71.1|0.6|14.3|0.5|||||
🍈|Melon cantaloup (par ex.: Charentais), chair sans peau, sans pépins, cru|Melon, cantaloupe (ex Charentais melon), flesh without skin, without seeds, raw|59.8|1.1|14.8|0.5|||||
🍑|Prune mirabelle, sans noyau, crue|Mirabelle plum, pitted, raw|74.6|0.6|18|0.5|||||
🫐|Myrtille, crue|Blueberry, raw|57.7|0.9|10.6|0.3|||||
🫐|Mûre (de ronce), crue|Blackberry, raw|46|1.1|6.5|0.7|||||
🍊|Orange, chair sans peau, sans pépins, crue|Orange, flesh without skin, without seeds, raw|42|0.8|8|0.5|||||
🥭|Papaye, chair sans peau, crue|Papaya, flesh without skin, raw|39.6|0.8|8.5|0.3|||||
🍉|Pastèque, chair sans peau, sans pépins, crue|Watermelon, flesh without skin, without seeds, raw|35.4|0.7|8.3|0.5|||||
🍐|Poire, chair et peau, crue|Pear, flesh and skin, raw|56.6|0.4|12.3|0.3|||||
🍎|Pomme, chair et peau, crue|Apple, flesh and skin, raw|54|0.2|11.6|0.2|||||
🍊|Pomelo (dit Pamplemousse), chair sans peau, sans pépins, cru|Grapefruit, flesh without skin, without seeds, raw|33.5|0.8|5.9|0.5|||||
🍑|Prune Reine-Claude, sans noyau, crue|Greengage plum, pitted, raw|69|0.9|16.4|0.5|||||
🍑|Pêche, chair et peau, sans noyau, crue|Peach, flesh and skin, pitted, raw|37.9|0.9|7.5|0.2|||||
🍇|Raisin blanc, à gros grain (type Italia ou Dattier), cru|Grape, white, raw|71.6|0.8|16.6|0.5|||||
🍇|Raisin noir, cru|Grape, red, raw|69.5|0.6|15.6|0.2|||||
🥬|Rhubarbe, tige, crue|Rhubarb, stalk, raw|18.1|0.7|1.1|0.2|||||
🥭|Carambole, chair et peau, crue|Carambola, flesh and skin, raw|28.4|1|3.8|0.3|||||
🍒|Cerise acérola, chair et peau, sans noyau, crue|Acerola, flesh and skin, pitted, raw|30.7|0.4|6.6|0.3|||||
🍎|Anone ou chérimole, chair sans peau, crue|Cherimoya, flesh without skin, raw|80|1.6|15.4|0.7|||||
🍎|Feijoa, chair sans peau, crue|Feijoa, flesh without skin, raw|39.4|0.7|8.2|0.4|||||
🥭|Figue de Barbarie, chair et peau, avec pépins, crue|Prickly pear, flesh and skin, with seeds, raw|51.5|0.1|9.8|0.1|||||
🥭|Kaki, chair et peau, cru|Persimmon, flesh and skin, raw|66|0.9|14.3|0.3|||||
🍋|Citron vert ou lime, chair sans peau, sans pépins, cru|Lime, flesh without skin, without seeds, raw|39.3|1.1|3.1|0.3|||||
🫐|Mûre noire (du mûrier), crue|Black mulberry, raw|41.7|1.4|8.1|0.4|||||
🍎|Ramboutan ou rambutan, chair sans peau, sans noyau, crue|Rambutan, flesh without skin, pitted, raw|84.5|0.7|20|0.2|||||
🍎|Tamarin, fruit mûr, chair sans peau, avec pépins, cru|Tamarind, mature fruit, flesh without skin, with seeds, raw|246.2|2.8|57.4|0.6|||||
🥭|Goyave, chair sans peau, crue|Guava, flesh without skin, raw|68.3|2.5|9|0.9|||||
🍎|Pomme Canada, chair sans peau, crue|Apple, Canada, flesh without skin, raw|51.1|0.4|11.6|0.1|||||
🍎|Pomme Golden, chair sans peau, crue|Apple, var. Golden, flesh without skin, raw|50.4|0.2|11.7|0.5|||||
🍑|Prune, sans noyau, crue|Plum, flesh and skin, pitted, raw|51.6|0.7|9.9|0.3|||||
🍇|Raisin Chasselas, cru|Grape, Chasselas, raw|77.8|0.8|16.9|0.5|||||
🍒|Griotte, crue|Morello cherry, raw|49.1|1|10.6|0.3|||||
🫐|Canneberge ou cranberry, crue|Cranberry, raw|35.5|0.9|7.6|0.2|||||
🍎|Pomme Granny Smith, chair sans peau, crue|Apple, var. Granny Smith, flesh without skin, raw|51|0.2|11.4|0.5|||||
🍎|Pomme Granny Smith, chair et peau, crue|Apple, var. Granny Smith, flesh and skin,, raw|48.6|0.2|10.7|0.5|||||
🍋|Citron, zeste, cru|Lemon zest, raw|30.3|1.5|5.4|0.3|||||
🫐|Sureau, baie, crue|Elderberry, berries, raw|52.7|0.7|11.4|0.5|||||
🫐|Myrtille, surgelée, crue|Blueberry, frozen, raw|43|0.4|8.9|0.6|||||
🥗|Salade de fruits, crue|Fruit salad, raw|79.3|0.6|18|0.2|||||
🍓|Framboise, surgelée, crue|Raspberry, frozen, raw|36.5|1|7|0.5|||||
🍑|Nectarine ou brugnon, jaune, chair et peau, sans noyau, crue|Nectarine, yellow, flesh and skin, pitted, raw|49.5|0.7|11.3|0.5|||||
🍑|Nectarine ou brugnon, blanche, chair et peau, sans noyau, crue|Nectarine, white, flesh and skin, pitted, raw|49.5|0.8|11.4|0.5|||||
🫐|Mûre (de ronce), surgelée, crue|Blackberry, frozen, raw|51.4|1.2|10.7|0.4|||||
🍊|Pomelo (dit Pamplemousse) jaune, chair sans peau, sans pépins, cru|Grapefruit, yellow, flesh without skin, without seeds, raw|32.9|0.7|7.3|0.1|||||
🍊|Pomelo (dit Pamplemousse) rose, chair sans peau, sans pépins, cru|Grapefruit, red or pink, flesh without skin, without seeds, raw|29.1|0.8|6.2|0.1|||||
🍐|Poire Conférence, chair sans peau, crue|Pear, var. Conférence, flesh without skin, raw|49.1|0.2|11.4|0.5|||||
🍐|Poire Williams, chair sans peau, crue|Pear, var. Williams, flesh without skin, raw|50.2|0.2|11.5|0.5|||||
🍎|Pomme Chantecler, chair sans peau, crue|Apple, var. Chanteclerc, flesh without skin, raw|47.2|0.2|11.2|0.5|||||
🍎|Pomme Gala, chair sans peau, crue|Apple, var. Gala, flesh without skin, raw|51.6|0.2|11.9|0.5|||||
🍎|Pomme Pink lady, chair sans peau, crue|Apple, var. Pink lady, flesh without skin, raw|57.3|0.2|12.8|0.5|||||
🍑|Pêche blanche, chair et peau, sans noyau, crue|Peach, white-flesh variety, flesh and skin, pitted, raw|44.3|0.7|9.5|0.5|||||
🍑|Pêche blanche, chair sans peau, sans noyau, crue|Peach, white-flesh variety, flesh without skin, pitted, raw|44.3|0.6|9.6|0.5|||||
🍑|Pêche jaune, chair sans peau, sans noyau, crue|Peach, yellow-flesh variety, flesh without skin, pitted, raw|44.5|0.7|9.8|0.5|||||
🍇|Raisin cru (aliment moyen)|Grape, raw (average)|71|0.7|16.3|0.2|||||
🍎|Pomme, chair sans peau, crue (aliment moyen)|Apple, flesh without skin, raw (average)|51.3|0.3|11.9|0.2|||||
🍐|Poire, chair, crue (aliment moyen)|Pear, flesh without skin, raw (average)|49.7|0.2|11.4|0.5|||||
🍑|Pêche, chair sans peau, sans noyau, crue (aliment moyen)|Peach, flesh without skin, pitted, raw (average)|44.4|0.7|9.7|0.5|||||
🍑|Nectarine ou brugnon, chair et peau, sans noyau, crue (aliment moyen)|Nectarine, flesh and skin, pitted, raw (average)|49.5|0.7|11.3|0.5|||||
🥭|Fruit du jacquier ou jacque, chair sans peau, cru|Jackfruit, flesh without skin, raw|95|1.7|20.6|0.6|||||
🍎|Datte du désert, chair et peau, sans noyau, crue|Desert date, flesh and skin, pitted, raw|132.1|1.5|31.3|0.1|||||
🍎|Dourian ou durian, chair sans peau, sans noyau, cru|Durian, flesh without skin, pitted, raw|147.1|1.5|23.3|5.3|||||
🥭|Kaki de brousse, fruit, cru|Persimmon, from bush, fruit, raw|72.4|0.6|17.1|0.2|||||
🍊|Kumquat, chair et peau, sans pépin, cru|Kumquat, flesh and skin, without seeds, raw|53.7|1.9|9.6|0.9|||||
🍎|Longan, chair sans peau, sans noyau, cru|Longan, flesh without skin, pitted, raw|62.1|1.3|14|0.1|||||
🍎|Nèfle du Japon, chair et peau, sans noyau, crue|Loquat, flesh and skin, pitted, raw|48.1|0.4|9.9|0.2|||||
🍑|Prune violette, sans noyau, crue|Black plum, pitted, raw|46.4|0.8|9.6|0.1|||||
🍊|Pamplemousse chinois, chair sans peau, sans pépins, cru|Pummelo, flesh without skin, without seeds, raw|38.4|0.8|7.1|0|||||
🍎|Pomme Golden, chair et peau, crue|Apple, var. Golden, flesh and skin,, raw|54.1|0.2|12.8|0.5|||||
🍇|Raisin noir Muscat, cru|Grape, red, Muscat, raw|86.6|0.7|20|0.5|||||
🍈|Melon miel ou melon honeydew, chair sans peau, sans pépins, cru|Melon, honeydew, flesh without skin, without seeds, raw|22.2|0.5|4.3|0.1|||||
🍎|Fruits rouges, crus (framboises, fraises, groseilles, cassis)|Red berries (raspberries, strawberries, red currants, black currants), raw|36.5|1|7|0.5|||||
🍎|Fruit cru (aliment moyen)|Fruit, raw (average)|56.6|0.7|12.1|0.3|||||
🥣|Compote de pomme, préemballée|Apple compote, prepacked|107|0.2|25.8|0.2|||||
🥣|Compote, tout type de fruits, allégée en sucres, préemballée, rayon frais|Fruit compote, miscellaneous fruits, reduced sugar, prepacked, refrigerated|63.8|0.2|14.7|0.1|||||
🥣|Compote de pomme, allégée en sucres, rayon ambiant|Apple compote, reduced sugar, prepacked, room temperature|64.3|0.2|15.1|0.1|||||
🍎|Dessert de fruits, tout type de fruits (en taux de sucres : compotes allégées en sucres < desserts de fruits < compotes), préemballé, rayon ambiant|Fruits dessert, all types (sugar content is less than fruits compote but more than fruits compote reduced sugar), prepacked, room temperature|89.3|0.3|20.6|0.2|||||
🥔|Purée de fruits, tout type de fruits, type 'compote sans sucres ajoutés', rayon ambiant|Stewed fruits, no added sugars, pulp or mixed fruits), prepacked, room temperature|56.4|0.2|13.3|0.3|||||
🍎|Spécialité de fruits, tout type de fruits, sucrée (mélange chairs et/ou purées de fruits, mais toujours avec autre ingrédient), préemballée, rayon ambiant|Stewed fruits, sweetened (pulp or mixed fruits, with sugar(s), but always with other ingredient), prepacked, room temperature|72.7|0.3|16.5|0.4|||||
🍎|Spécialité de fruits, tout type de fruits, sans sucres ajoutés (mélange chairs et/ou purées de fruits, mais toujours avec autre ingrédient), préemballée, rayon ambiant|Stewed fruits, no added sugars (pulp or mixed fruits, but always with other ingredient), prepacked, room temperature|58.3|0.3|12.7|0.4|||||
🍎|Pomme, chair sans peau, rôtie/cuite au four|Apple, flesh without skin, roasted/baked|52.7|0.2|12.9|0.5|||||
🍎|Pomme, chair sans peau, bouillie/cuite à l'eau|Apples, raw, without skin, cooked, boiled/cooked in water|54|0.3|11.2|0.4|||||
🥣|Compote ou assimilé, tout type de fruits, sans précision sur la teneur en sucres (allégée en sucres ou non, sans sucres ajoutés…) ni sur le rayon (aliment moyen)|Fruit compote and similar, any fruit, sugar content unknown (average)|80.2|0.3|19.1|0.2|||||
🥣|Purée de pommes, type 'compote sans sucres ajoutés', rayon ambiant|Stewed fruits, apple, no added sugars, (pulp or mixed fruits), room temperature|56.4|1.1|11.6|0.3|||||
🥣|Compote, tout type de fruits autres que pomme seule, allégée en sucres, préemballée, rayon ambiant|Fruit compote, miscellaneous fruits other than apple only, reduced sugar, prepacked, room temperature|65.7|0.2|15.4|0.2|||||
🥬|Rhubarbe, tige, cuite|Rhubarb, stalk, cooked|18.8|0.9|1.4|0.5|||||
🥣|Compote de pêche, préemballée|Peach compote, prepacked|106|0.6|24.9|0.1|||||
🥣|Compote d'abricot, préemballée|Apricot compote, prepacked|103|0.7|24.1|0.1|||||
🥣|Compote de rhubarbe, préemballée|Rhubarb compote, prepacked|111|0.6|25.8|0.1|||||
🍎|Dessert de fruits, tout type de fruits (en taux de sucres : compotes allégées en sucres < desserts de fruits < compotes), préemballé, rayon frais|Fruits dessert, all types (sugar content is less than fruits compote but more than fruits compote reduced sugar), prepacked, refrigerated|77.3|0.3|17.7|0.2|||||
🍎|Spécialité de fruits divers, sucrée (mélange chairs et/ou purées de fruits, mais toujours avec autre ingrédient), préemballée, rayon frais|Stewed fruits, sweetened (pulp or mixed fruits, with sugar(s), but always with other ingredient), prepacked, refrigerated|79.2|0.4|18.2|0.2|||||
🍎|Spécialité de fruits, tout type de fruits, sans sucres ajoutés (mélange chairs et/ou purées de fruits, mais toujours avec autre ingrédient), préemballée, rayon frais|Stewed fruits, no added sugars (pulp or mixed fruits, but always with other ingredient), prepacked, refrigerated|55.6|0.4|12.2|0.3|||||
🥔|Purée de fruits, tout type de fruits, type 'compote sans sucres ajoutés', préemballée, rayon frais|Stewed fruits, no added sugars (pulp or mixed fruits,), prepacked, refrigerated|58.7|0.4|12.7|0.3|||||
🥣|Compote, autres fruits, préemballée|Other fruit compote, prepacked|101|0.2|23.9|0.1|||||
🥣|Compote de pomme, sans précision sur la teneur en sucres ni sur le rayon (aliment moyen)|Apple compote, sugar content and temperature unknown, prepacked (average)|93.5|0.2|22.4|0.2|||||
🍎|Dessert de fruits, tout type de fruits (en taux de sucres : compotes allégées en sucres < desserts de fruits < compotes), préemballé, sans précision sur le rayon (aliment moyen)|Fruits dessert, all types (sugar content is less than fruits compote but more than fruits compote reduced sugar), prepacked (average)|84.4|0.3|19.4|0.2|||||
🥔|Purée de fruits, tout type de fruits, type 'compote sans sucres ajoutés', sans précision sur le rayon (aliment moyen)|Stewed fruits, no added sugars (pulp or mixed fruits,), prepacked (average)|56.4|0.2|13.3|0.1|||||
🍎|Spécialité de fruits, tout type de fruits, (mélange chairs et/ou purées de fruits, mais toujours avec autre ingrédient), sans précision sur la teneur en sucres ni sur le rayon (aliment moyen)|Stewed fruits, sugar content unknown (pulp or mixed fruits, w or without sugar, but always with other ingredient), prepacked (average)|72.7|0.3|16.5|0.4|||||
🍑|Abricot au sirop (sans précision sur léger ou classique), appertisé, égoutté (aliment moyen)|Apricot, canned in syrup (sugar content unknown), drained (average)|67.9|0.6|15.5|0.5|||||
🥗|Macédoine ou cocktail ou salade de fruits, au sirop (sans précision sur léger ou classique), appertisé, égouttée (aliment moyen)|Fruit cocktail or salad, canned in syrup (sugar content unknown), drained (average)|64.9|0.2|15.2|0.5|||||
🥗|Macédoine ou cocktail ou salade de fruits, au sirop, appertisé, égoutté|Fruit cocktail or salad, canned in syrup, drained|71.3|0.2|16.8|0.5|||||
🥗|Macédoine ou cocktail ou salade de fruits, au sirop, appertisé, non égoutté|Fruit cocktail or salad, canned in syrup, solids and liquids|74.8|0.2|17.8|0.5|||||
🥗|Macédoine ou cocktail ou salade de fruits, au sirop léger, appertisé, égoutté|Fruit cocktail or salad, canned in light syrup, drained|59.1|0.2|13.7|0.5|||||
🥗|Macédoine ou cocktail ou salade de fruits, au sirop léger, appertisé, non égoutté|Fruit cocktail or salad, canned in light syrup, solids and liquids|59.7|0.2|14|0.1|||||
🍑|Abricot au sirop léger, appertisé, égoutté|Apricot, canned in light syrup, drained|61.1|0.9|13.5|0.5|||||
🍑|Abricot au sirop léger, appertisé, non égoutté|Apricot, canned in light syrup, solids and liquids|62.5|0.8|14|0|||||
🍑|Abricot au sirop, appertisé, égoutté|Apricot, in syrup, canned, drained|69.6|0.5|16|0.5|||||
🍑|Abricot au sirop, appertisé, non égoutté|Apricot, in syrup, canned, solids and liquids|69.7|0.3|16.3|0.5|||||
🍍|Ananas au jus d'ananas, appertisé, égoutté|Pineapple, in pineapple juice, canned, drained|56|0.2|12.9|0.5|||||
🍍|Ananas au jus d'ananas, appertisé, non égoutté|Pineapple, in pineapple juice, canned, solids and liquids|55|0.2|12.9|0.5|||||
🍍|Ananas au sirop léger, appertisé, égoutté|Pineapple, in light syrup, canned, drained|65.8|0.2|15.3|0.5|||||
🍍|Ananas au sirop léger, appertisé, non égoutté|Pineapple, in light syrup, canned, solids and liquids|66.5|0.2|15.6|0.1|||||
🥭|Litchi, chair sans peau, sans noyau, au sirop léger, appertisé, égoutté|Litchi, flesh without skin, pitted, in light syrup, canned, drained|62.8|0.6|14.3|0.2|||||
🍑|Pêche, sans noyau, au sirop léger, appertisée, égouttée|Peach, pitted, canned in light syrup, drained|59|0.5|13.5|0.5|||||
🍑|Pêche, sans noyau, au sirop léger, appertisée, non égouttée|Peach, pitted, canned in light syrup, solids and liquids|60|0.3|14|0|||||
🍐|Poire au sirop léger, appertisée, égouttée|Pear, canned in light syrup, drained|63.9|0.2|13.9|0.4|||||
🍐|Poire au sirop léger, appertisée, non égouttée|Pear, canned in light syrup, solids and liquids|62.6|0.3|14.5|0.1|||||
🍑|Abricot, dénoyauté, sec|Apricot, pitted, dried|239|2.9|59.1|0.5|||||
🍎|Datte, chair et peau, sans noyau, sèche|Date, flesh and skin, pitted, dried|287|1.8|64.7|0.2|||||
🍎|Figue, sèche|Fig, dried|261|2.9|55|1.2|||||
🍑|Pruneau, sans noyau, sec|Prune, pitted|229|1.6|55.4|0.4|||||
🍇|Raisin sec|Raisin|322|3|73.2|0.9|||||
🍎|Mélange apéritif de fruits exotiques, sec|Tropical fruit mix, sweetened, for snack, dried|389|2.2|69.5|10.5|||||
🍌|Banane, chair sans peau, sèche|Banana, flesh without skin, dried|365|3.9|78.4|1.8|||||
🍎|Pomme, sèche|Apple, dried|247|0.9|55|0.3|||||
🍑|Pêche, chair et peau, sans noyau, sèche|Peach, flesh and skin, pitted, dried|329|5|65.4|1|||||
🫐|Canneberge ou cranberry, séchée, sucrée|Cranberry, dried, with sugar(s)|332|0.2|76.4|1|||||
🫐|Baie de goji, séchée|Goji berry, dried|300|12.1|49|2.9|||||
🍑|Abricot, dénoyauté, sec, moelleux (réhydraté à 35-45%)|Apricot, pitted, dried, rehydrated to 35-45% water|200|2.3|51.1|0.4|||||
🍎|Fruit séché (aliment moyen)|Fruit, dried (average)|267|2.1|61.3|0.6|||||
🍑|Abricot pays, chair et peau, sans noyau, au sirop, appertisé, non égoutté, prélevé à la Martinique|Mammee, flesh and skin, pitted, canned in syrup, solids and liquids, sampled in the island of La Martinique|55.2|0.3|13.3|0.1|||||
🍑|Abricot pays, chair et peau, sans noyau, cru, prélevé à la Martinique|Mammee, flesh and skin, pitted, raw, sampled in the island of La Martinique|45.6|0.5|10.8|0.1|||||
🍟|Chips d'abricot pays, prélevé à la Martinique|Mammee, crisps, sampled in the island of La Martinique|446.9|1|68.7|18.7|||||
🧃|Jus de mandarine commune, pur jus filtré pasteurisé, prélevée à la Martinique|Common mandarin juice, pure juice, filtered, pasteurized, sampled in the island of La Martinique|37.6|0|9.4|0|||1||
🧃|Jus de mandarine commune, pur jus filtré, prélevée à la Martinique|Common mandarin juice, pure juice, filtered, sampled in the island of La Martinique|42.1|0.6|8.6|0.6|||1||
🧃|Jus de mandarine macaque, pur jus filtré, prélevée à la Martinique|Macaque mandarin, pure juice, filtered, sampled in the island of La Martinique|45.5|0.6|10.8|0|||1||
🧃|Jus de prune de cythère verte 'géante' (variété locale), fruit mûr, pur jus filtré, prélevée à la Martinique|Prune de cythère or pomme cythere or golden apple (local variety), giant, mature, pure juice, filtered, sampled in the island of La Martinique|33.4|0.3|7.1|0.2|||1||
🧃|Jus de prune de cythère verte 'géante' (variété locale), fruit vert, pur jus filtré, prélevée à la Martinique|Prune de cythère or pomme cythere or golden apple (local variety), giant, green or immature, pure juice, filtered, from La Martinique|32|0.4|6.5|0.3|||1||
🧃|Jus de prune de cythère verte 'naine' (variété hybride), fruit mûr, pur jus filtré, prélevée à la Martinique|Prune de cythère or pomme cythere or golden apple (hybrid variety), dwarf, mature, pure juice, filtered, from La Martinique|46.4|0.7|10|0.2|||1||
🧃|Jus de prune de cythère verte 'naine' (variété hybride), fruit vert, pur jus filtré, prélevée à la Martinique|Prune de cythère or pomme cythere or golden apple (hybrid variety), dwarf, green or immature, pure juice, filtered, from La Martinique|31.9|0.7|6.3|0.3|||1||
🍎|Mango bassignac, chair sans peau, sans noyau, cru, prélevé à la Martinique|Mango bassignac, flesh without skin, raw, sampled in the island of La Martinique|75.3|0.3|18.5|0|||||
🥭|Mangue moussache, chair sans peau, sans noyau, crue, prélevé à la Martinique|Mango moussache, flesh without skin, pitted, raw, sampled in the island of La Martinique|88.7|1.3|20.9|0|||||
🥭|Mangue julie, chair sans peau, sans noyau, crue, prélevée à la Martinique|Mangue julie, flesh without skin, pitted, raw, sampled in the island of La Martinique|76|0.7|18.3|0|||||
🥭|Mangue verte, chair sans peau, sans noyau, crue, prélevée à la Martinique|Green mango, flesh without skin, pitted, raw, sampled in the island of La Martinique|54|1.3|12.2|0|||||
🥭|Mangue José, chair sans peau, sans noyau, crue, prélevée à La Réunion (Mangifera indica L.)|Mango José, flesh without skin, pitted, raw, sampled in the island La Réunion (Mangifera indica L.)|88.8|0.8|19.3|0.5|||||
🍍|Ananas Victoria ou Queen Victoria, chair sans peau, crue, prélevé à La Réunion|Queen Vicoria ananas, flesh, raw, sampled in the island La Réunion|69.8|0.9|15.1|0.3|||||
🥭|Papaye Colombo (fruit mûr), chair sans peau, sans pépins, crue, prélevée à La Réunion (Carica papaya L.)|Colombo Papaya (fruit), mature,flesh without skin, without seeds, raw, sampled in the island La Réunion (Carica papaya L.)|38|0.6|7.9|0.3|||||
🌰|Amande, avec peau, sans sel ajouté|Almond, with peel, no added salt|615|18.8|9.5|51.3|||||
🥜|Cacahuète, sans sel ajouté|Peanut, no added salt|623|22.8|14.8|49.1|||||
🥜|Cacahuète, grillée, salée|Peanut, grilled, salted|635|22.9|14.2|50.8|||||
🌰|Noisette, sans sel ajouté|Hazelnut, no added salt|632|14.4|7.2|56.9|||||
🌰|Noix, cerneau, séchée|Walnut, kernel, dried|709|13.3|6.9|67.3|||||
🥥|Noix de coco, chair, fraîche|Coconut, pulp, fresh|369|3.5|4.7|34.7|||||
🥥|Noix de coco, chair, sèche|Coconut, pulp, dried|692|6.8|7.8|66.8|||||
🌰|Noix du Brésil ou noix d'Amazonie, sans sel ajouté|Brazil nut, no added salt|701|14.3|4.2|67.1|||||
🌰|Pistache, grillée, salée|Pistachio nut, grilled, salted|617|18.9|15.9|49.5|||||
🌻|Sésame, graine|Sesame seed|606|17.7|12.8|49.7|||||
🌻|Tournesol, graine|Sunflower, seed|653|21.3|10.1|55.5|||||
🥥|Noix de coco, amande immature, fraîche|Coconut, immature kernel, fresh|360|3.3|6.2|33.5|||||
🥔|Purée de marrons, appertisée|Chestnut puree, canned|102|2.3|22.8|0|||||
🌻|Mélange apéritif de graines salées et fruits séchés|Mix of salted nuts and dried fruit|583|16.9|23.7|44.1|||||
🌻|Mélange apéritif de graines salées et raisins secs|Mix of salted nuts and raisins|561|16.6|27.1|39.6|||||
🌰|Noix de cajou, grillée, salée|Cashew nut, grilled, salted|632|15.2|26.7|49.5|||||
🌰|Châtaigne, bouillie/cuite à l'eau|Chestnut, boiled/cooked in water|123|2|23|1.4|||||
🌰|Châtaigne, grillée|Chestnut, grilled|211|3.3|41.1|1.7|||||
🌰|Châtaigne, crue|Chestnut, raw|189|2|36.8|1.8|||||
🌰|Pignon de pin|Pine nut|712|13.7|2.9|68.4|||||
🌰|Noix de pécan, sans sel ajouté|Pecan nut, no added salt|727|9.2|4.2|72|||||
🌰|Noix de macadamia, sans sel ajouté|Macadamia nut, no added salt|757|7.9|5.2|75.8|||||
🌰|Luzerne, graine|Alfalfa, seeds|426|29.7|39.3|12.6|||||
🌰|Noisette grillée, sans sel ajouté|Hazelnut, grilled, no added salt|684|14.4|8.8|62.4|||||
🌻|Lin, graine|Flaxseed, seed|528|19|6.5|40.3|||||
🌻|Sésame, graine décortiquée|Sesame seed, husked|620|20.4|10.3|51|||||
🥜|Cacahuète, grillée à sec, salée|Peanut, dry-grilled, salted|615|21.6|17.9|47.7|||||
🌻|Sésame, grillé, graine décortiquée|Sesame seed, grilled, husked|582|17|9.1|48|||||
🌰|Châtaigne ou marron, appertisé|Chestnut, canned|145|2|28.8|1.4|||||
🌰|Amande, émondée, sans sel ajouté|Almond, peeled, no added salt|631|21.4|8.8|52.5|||||
🌰|Amande, grillée, salée|Almond, grilled, salted|647|20|12.2|53.9|||||
🌰|Noix de macadamia, grillée, salée|Macadamia nut, grilled, salted|724|7|9.9|70.2|||||
🌰|Pistache, grillée, sans sel ajouté|Pistachio nut, grilled, no added salt|631|18.4|14.9|51.6|||||
🌻|Tournesol, graine, grillé, salé|Sunflower seed, grilled, salted|626|21.2|12.7|51|||||
🌰|Noix de pécan, salées|Pecan nut, salted|731|10.2|5|73|||||
🌻|Chia, graine, séchée|Chia, seed, dried|454|16.5|7.7|30.7|||||
🌻|Mélange apéritif de graines et fruits séchés, sans sel ajouté|Mix of nuts and dried fruit, no added salt|493|8.3|51|26.3|||||
🌻|Mélange apéritif de graines et raisins secs, sans sel ajouté|Mix of nuts and raisins, no added salt|541|12.5|31.8|37.2|||||
🌰|Noisette grillée, salée|Hazelnut, grilled, salted|664|13.4|7.7|61.2|||||
🌻|Lin, brun, graine|Flaxseed, brown, seed|533|18|3.6|42.2|||||
🥜|Cacahuète, grillée, sans sel ajouté|Peanut, grilled, no added salt|644|23.5|14.4|51.9|||||
🌰|Noix de cajou, grillée, sans sel ajouté|Cashew nut, grilled, no added salt|618|17.4|21.3|48.1|||||
🌰|Noix de cajou, grillée à sec, sans sel ajouté|Cashew nut, dry-grilled, no added salt|630|17.4|23.5|49|||||
🥜|Cacahuète, grillée, aromatisée|Peanut, grilled, flavoured|598|22.8|14.6|46.6|||||
🌻|Mélange apéritif de graines grillées, salées|Mix of nuts, grilled, salted|637|18.6|9.7|54.7|||||
🌰|Amande, grillée, salée, goût fumé|Almond, grilled, salted, smoked|629|18.6|9|54|||||
🌰|Chanvre ou chènevis, graine décortiquée|Hemp, seed, hulled|617|30.8|5.4|48.8|||||
🎃|Courge, graine, séchée|Pumpkin and squash, seed, dried|618|29.5|5.4|49.1|||||
🦪|Fruits à coques et cacahuète, salé (aliment moyen)|Seeds and peanuts, dried, salted (average)|630|20.4|17.6|50.1|||||
🦪|Fruits à coques et cacahuète, sans sel ajouté (aliment moyen)|Seeds and peanuts, dried, unsalted (average)|632|15.5|10.5|55|||||
🧈|Beurre de cacahuète ou pâte d'arachide|Peanut butter or peanut paste|643|22.2|17.3|51.4|||||
🥔|Tahin ou purée de sésame|Tahini (sesame paste)|631|17.7|13.8|53.4|||||
🫘|Soja, graine entière|Soybean, seed, whole|441|36.5|20.9|19.9|||||
🍚|Blé dur (grains entiers), précuit, cuit, sans sel ajouté|Durum wheat pre-cooked, whole grain, cooked, no added salt|153|5.4|28.2|1.1|||||
🍚|Riz complet, cuit, sans sel ajouté|Rice, wholegrain, cooked, no added salt|187|3.9|37.6|1.8|||||
🍚|Riz blanc, cuit, sans sel ajouté|Rice, white, cooked, no added salt|155|3.1|33.2|0.7|||||
🍚|Riz blanc étuvé, cuit, sans sel ajouté|Rice, white, parboiled, cooked, no added salt|146|3|31.7|0.6|||||
🍚|Riz rouge, cuit, sans sel ajouté|Rice, red, cooked, no added salt|141|3.5|28.2|0.7|||||
🍚|Riz sauvage, cuit, sans sel ajouté|Rice, wild, cooked, no added salt|102|3.8|19.7|0.3|||||
🍚|Riz semi-complet, cuit, sans sel ajouté|Rice, semi-wholegrain, cooked, no added salt|165|3.6|34.4|1|||||
🍚|Riz thaï, cuit, sans sel ajouté|Rice, Thai, cooked, no added salt|143|2.4|31.4|0.8|||||
🍚|Riz basmati, cuit, sans sel ajouté|Rice, basmati, cooked, no added salt|148|3|32.9|0.4|||||
🥣|Flocons d'avoine bouillis/cuits à l'eau|Oat flakes, boiled/cooked in water|69.1|2.5|10.3|1.5|||||
🍚|Orge perlée, bouilli/cuite à l'eau, sans sel ajouté|Pearled barley, boiled/cooked in water, no added salt|119|2.3|24.4|0.4|||||
🍚|Mil, cuit, sans sel ajouté|Millet, cooked, no added salt|116|3.5|22.4|1|||||
🍚|Quinoa, bouilli/cuit à l'eau, sans sel ajouté|Quinoa, boiled/cooked in water, no added salt|149|4.7|27.9|1.1|||||
🍚|Polenta ou semoule de maïs, cuite, sans sel ajouté|Polenta or maize/corn semolina, cooked, no added salt|76.1|1.4|16.9|0.3|||||
🍚|Semoule ou graine de couscous, cuite, sans sel ajouté|Couscous grain, cooked, no added salt|164|5.8|31|0.9|||||
🍚|Semoule ou graine de couscous complète, cuite, sans sel ajouté|Couscous grain, wholewheat, cooked, no added salt|142|4.3|26.8|1|||||
🍚|Semoule ou graine de couscous semi-complète, cuite, sans sel ajouté|Couscous grain, semi-wholewheat, cooked, no added salt|170|5.6|32.4|1|||||
🍚|Boulgour de blé, cuit, sans sel ajouté|Wheat bulgur, cooked, no added salt|131|4.3|24.1|1|||||
🍝|Pâtes sèches, standard, cuites, sans sel ajouté|Pasta, dry, regular, cooked, no added salt|167|6.1|31.4|1.1|||||
🍝|Pâtes fraîches, aux oeufs, cuites, sans sel ajouté|Pasta, fresh, with egg, cooked, no added salt|168|5.8|32|1.3|||||
🍝|Pâtes sèches, aux oeufs, cuites, sans sel ajouté|Pasta, dry, with egg, cooked, no added salt|134|4.6|23|2|||||
🍝|Pâtes sèches, sans gluten, cuites, sans sel ajouté|Pasta, dry, gluten-free, cooked, no added salt|163|3.1|34.4|1.1|||||
🍝|Pâtes sèches, au blé complet, cuites, sans sel ajouté|Pasta, dry, wholewheat, cooked, no added salt|179|7.3|31.3|1.4|||||
🍝|Pâtes sèches, sans gluten (à base de riz et maïs), cuites, sans sel ajouté|Pasta, dry, gluten-free (from rice and corn), cooked, no added salt|170|3.1|36.6|0.8|||||
🍝|Pâtes sèches, sans gluten (à base de lentilles corail), cuites, sans sel ajouté|Pasta, dry, gluten-free (from red lentils), cooked, no added salt|168|11.7|25.1|0.8|||||
🍝|Pâtes sèches, semi-complètes, cuites, sans sel ajouté|Pasta, dry, semi-wholewheat, cooked, no added salt|173|5.7|31.8|1.2|||||
🍝|Vermicelle de riz, cuite, sans sel ajouté|Rice vermicelli, dry, cooked, no added salt|86.6|1.4|20.1|0.5|||||
🍝|Vermicelle de soja, cuite, sans sel ajouté|Soy vermicelli, dry, cooked, no added salt|60|0.3|14.4|0.1|||||
🍝|Gnocchi à la pomme de terre, cuit|Gnocchi, from potato, cooked|178|5|34.1|2|||||
🍚|Frik (blé dur immature concassé), cuit, sans sel ajouté|Frik (crushed immature durum wheat), cooked, no added salt|76|2|14|0.5|||||
🍚|Épeautre, cru|Spelt, raw|344|14.6|59.5|2.4|||||
🍚|Blé de Khorasan, cru|Khorasan wheat, raw|342|14.5|59.5|2.1|||||
🍚|Blé dur complet, cru|Durum wheat, wholewheat, raw|342|13.7|59.3|2.5|||||
🍚|Blé dur complet, précuit, à cuire|Wheat, wholewheat, pre-cooked, raw|359|13.7|67.7|1.8|||||
🍚|Riz blanc étuvé, cru|Rice, white, parboiled, raw|361|7.3|79.4|1|||||
🍚|Riz complet, cru|Rice, wholegrain, raw|350|7|71.4|2.8|||||
🍚|Riz sauvage, cru|Rice, wild, raw|344|11.1|69.2|0.9|||||
🍚|Riz rouge, cru|Rice, red, raw|352|8|70.6|3|||||
🍚|Riz thaï ou basmati, cru|Rice, basmati, raw|351|7.1|78.4|0.6|||||
🍚|Riz, mélange de variétés (blanc, complet, rouge, sauvage, etc.), cru|Rice, mix of species (white, wholegrain, wild, red, etc.), raw|355|7.1|78.1|1|||||
🍚|Avoine, crue|Oat, raw|378|16.9|55.7|6.9|||||
🍚|Orge complète, crue|Barley, wholegrain, raw|334|12.5|56.2|2.3|||||
🍚|Orge perlée, crue|Pearled barley, raw|346|9.9|68.6|1.2|||||
🍚|Mil complet, cru|Millet, wholegrain, raw|360|11|64.3|4.2|||||
🍚|Quinoa, cru|Quinoa, raw|358|13.2|58.1|6.1|||||
🍚|Amarante, crue|Amaranth, raw|369|13.5|58.6|7|||||
🍚|Sorgho complet, cru|Sorghum, wholegrain, raw|349|10.6|65.4|3.5|||||
🍚|Sarrasin complet, cru|Buckwheat, wholegrain, raw|362|13.3|67.5|3.4|||||
🍚|Seigle complet, cru|Rye, wholegrain, raw|332|10.3|60.8|1.6|||||
🍚|Semoule de blé dur, crue|Durum wheat semolina, raw|350|11.8|69.8|1.3|||||
🥣|Mélange de céréales et légumes secs, cru|Mix of cereals and pulses, raw|354|13.7|59|4|||||
🍚|Polenta ou semoule de maïs, précuite, à cuire|Polenta or maize/corn semolina, pre-cooked, raw|350|7.9|74|1.8|||||
🌻|Graine de couscous (semoule de blé dur précuite), à cuire|Couscous (pre-cooked durum wheat semolina), raw|366|12.3|72.7|1.3|||||
🍚|Boulgour de blé, cru|Wheat, bulgur, raw|347|11.7|65.8|1.4|||||
🍝|Pâtes sèches, standard, crues|Pasta, dry, regular, raw|364|12|72.7|1.6|||||
🍝|Pâtes fraîches, aux oeufs, crues|Pasta, fresh, with egg, raw|283|10.1|53.8|1.9|||||
🍝|Pâtes sèches, aux oeufs, crues|Pasta, dry, with egg, raw|381|14|68|4.7|||||
🍝|Pâtes ou nouilles asiatiques sèches, au blé et aux oeufs, nature, crues|Asian noodles, dry, with wheat and egg, plain, raw|371|11.9|71|3|||||
🍝|Pâtes sèches, au blé complet, crues|Pasta, dry, wholewheat, raw|353|11.8|67.6|2.2|||||
🍝|Pâtes sèches, sans gluten, crues|Pasta, dry, gluten-free, raw|358|6.1|79|1.5|||||
🍝|Vermicelles de riz sèches, crues|Rice vermicelli, dry, raw|365|7.4|80.5|1|||||
🍝|Vermicelles de soja sèches, crues|Soy vermicelli, dry, raw|343|0.3|84.7|0.1|||||
🍝|Gnocchi à la pomme de terre, à cuire|Gnocchi, from potato, raw|176|4.7|35|1.4|||||
🍝|Gnocchi à la semoule, à cuire|Gnocchi, from semolina, raw|200|6.2|37|2.6|||||
🍚|Frik (blé dur immature concassé), cru|Frik (crushed immature durum wheat), raw|323|9.6|55.8|2.2|||||
🍚|Gari, semoule de manioc fermentée et séchée|Gari, cassava flour, dried, fermented|340|1.1|81.6|0.7|||||
🍞|Pain (aliment moyen)|Bread (average)|276|8.2|55|1.4|||||
🍞|Pain blanc (par ex. : baguette, boule…)|Bread, French bread, baguette|287|8.3|58.3|1.4|||||
🥐|Pain au levain|Bread, French bread, with yeast|261|7.4|53.1|1.3|||||
🍞|Pain de tradition française (par ex. : baguette, boule…)|Bread, tradtion French bread|279|8.2|56.7|1|||||
🍞|Pain blanc précuit, à finir de cuire, préemballé|Bread, French bread, pre-cooked, to be recooked, prepacked|265|7.1|53.9|1.2|||||
🍞|Pain bis (à la farine T80 ou T110)|Brown French bread, with flour type 80 or 110|265|8.6|54|0.3|||||
🍞|Pain sans gluten précuit, à finir de cuire, préemballé|Bread, French bread, gluten free, pre-cooked, to be recooked, prepacked|234|2.9|39.8|5.3|||||
🥐|Pain aux céréales et/ou aux graines, préemballé|Country-style bread, French bread, multigrain and/or seeds, prepacked|282|8.3|39.7|7.6|||||
🍞|Pain de campagne, préemballé|Bread, French bread, prepacked|257|6.7|48.7|2.8|||||
🍞|Pain de campagne|French bread, country-style|253|7.5|50|1.3|||||
🍞|Pain complet au seigle, préemballé|Rye bread, whole grain, prepacked|213|5.7|39.5|0.9|||||
🥐|Pain aux graines sans gluten, préemballé|Bread, with seeds, gluten free, prepacked|266|4.7|38.8|8.6|||||
🍞|Pain de mie complet, sans croûte, préemballé|Sandwich loaf, wholemeal, crust less, prepacked|245|7.1|42.8|3.2|||||
🍞|Pain complet ou intégral (à la farine T150)|Bread, French bread, wholemeal or integral bread (made with flour type 150)|234|8.7|41.2|1.7|||||
🍞|Pain de mie complet, préemballé|Sandwich loaf, wholemeal, prepacked|257|7.3|41.8|4.1|||||
🍞|Pain de mie aux céréales et/ou graines, préemballé|Sandwich loaf, multigrain and/or with seeds, prepacked|290|8.8|43.5|6.6|||||
🍞|Pain azyme, préemballé|Bread, unleavened, prepacked|372|10.7|74.9|1.7|||||
🥐|Pain au son|Bread, bran grain|244|8.3|44.4|1.9|||||
🍞|Pain de mie blanc sans gluten, préemballé|Sandwich loaf, gluten free, prepacked|242|3.4|41.2|5.1|||||
🍞|Pain de mie blanc, sans sucres ajoutés, préemballé|Sandwich loaf, no added sugars, prepacked|290|7|48.1|5.9|||||
🍞|Pain de seigle et froment|Rye and wheat bread|260|8.3|51.5|1|||||
🍞|Pain sans gluten, préemballé|Bread, French bread, gluten free, prepacked|249|4.6|37.1|6.6|||||
🍞|Pain blanc, sans sel ajouté|Bread, French bread, no added salt|282|8.7|57|1.2|||||
🍞|Pain panini|Bread, panini|254|7.5|50.6|1.1|||||
🍞|Pain pita|Bread, pita|249|7.5|48.8|1.5|||||
🍞|Pain de mie blanc, préemballé|Sandwich loaf, prepacked|279|7.1|50.4|4.4|||||
🍞|Pain de mie blanc, sans croûte, préemballé|Sandwich loaf, crustless, prepacked|266|6.9|50.2|3.2|||||
🍞|Pain de mie brioché, préemballé|Brioche sandwich bread, prepacked|312|7.8|51.4|7.3|||||
🥐|Pain aux céréales et/ou graines|Bread, multigrain and/or with seeds|269|9.6|46.9|3.2|||||
🧁|Muffin anglais complet, petit pain spécial, préemballé|English muffin, whole wheat flour, prepacked|205|10.9|31|1.7|||||
🧁|Muffin anglais, petit pain spécial, préemballé|English muffin, prepacked|228|9.1|42.5|1.1|||||
🍞|Pain bagel|Bread, bagel|301|9.8|53|4.6|||||
🍞|Pain pour burger ou hot dog (bun), préemballé|Rolls for burger/hotdog (buns), prepacked|283|8.2|47.2|4.9|||||
🍞|Pain blanc, fait maison (avec farine pour machine à pain)|Bread, French bread, home-made, with flour for home-made bread preparation|256|7.8|52.1|0.9|||||
🍞|Pain de campagne, fait maison (avec farine pour machine à pain)|Bread, French bread, home-made (with flour for bread making machine)|240|8|46.7|0.9|||||
🍞|Pain pour burger ou hot dog (bun) complet, préemballé|Rolls for burger/hotdog (buns), wholemeal, prepacked|296|8.6|48.2|6.2|||||
🥨|Bretzel, pain frais|Bretzel, fresh bread|330|9.2|54.6|7.1|||||
🍞|Tortilla souple (à garnir), à base de maïs|Maize/corn tortilla wrap, to be filled|316|6.1|58|5.6|||||
🍞|Tortilla souple (à garnir), à base de blé|Wheat tortilla wrap, to be filled|320|8|53|7.5|||||
🥞|Blinis|Blinis|270|5.9|34.6|11.5|||||
🍞|Pain blanc, passé au grille-pain|Bread, French bread, toasted|317|9.5|64|1.3|||||
🍞|Biscotte classique|Rusk|394|10|73.2|5.4|||||
🍞|Biscotte briochée|Brioche rusk|440|8.6|72.1|11.3|||||
🍞|Biscotte au germe de blé|Rusk, wheat germ|386|10.1|69.9|5.4|||||
🍞|Biscotte, sans sel ajouté|Rusk, no added salt|402|10.6|74.7|5.1|||||
🍞|Biscotte aux céréales|Rusk, multigrain|404|11.5|68.1|7.3|||||
🍞|Biscotte au blé complet|Rusk, wholemeal|389|11.3|66|5.9|||||
🥨|Cracker de table aux graines|Wheat cracker, with seeds|445|14.3|49.9|17.7|||||
🥨|Cracker de table au fromage et aux graines|Wheat cracker, with cheese and seeds|455|17.9|47.3|18.5|||||
🥨|Cracker de table au blé complet|Wheat cracker, wholemeal|436|12.6|55.6|15.4|||||
🥨|Cracker de table au froment|Wheat crackers|442|10.4|68.6|12.3|||||
🍪|Galette de riz complet soufflé|Puffed rice textured bread, whole grain|381|8.4|77.9|3|||||
🍪|Galette de céréales soufflées|Puffed cereals textured bread|388|10.1|77.9|2.9|||||
🍪|Galette de maïs soufflé|Puffed corn/maize textured bread|387|7|83.5|1.9|||||
🍪|Galette de céréale(s) soufflée(s), aux graines|Puffed cereals textured bread, with seeds|382|8.5|77.7|3.9|||||
🥪|Tartine croustillante au seigle, source ou riche en fibres|Crispbread, with bran, source or rich in fibre|342|9.3|57.4|3|||||
🍞|Toast ou pain grillé brioché aux raisins secs, tranches, préemballé|Brioche rusk with raisins, sliced, prepacked|405|10.7|74.3|5.9|||||
🍞|Pain grillé au froment, tranches, préemballé|Rusk, slice, wheat, prepacked|399|9.8|71.8|6.2|||||
🍞|Pain grillé au blé complet, tranches, préemballé|Rusk, slice, wholewheat, prepacked|390|10.3|69.4|5.6|||||
🍞|Pain grillé brioché, tranches, préemballé|Brioche rusk, sliced, prepacked|427|10.2|67.6|11.3|||||
🍞|Petit pain grillé suédois au froment|Swedish toast, wheat|411|8.7|71.6|8.4|||||
🍞|Petit pain grillé suédois aux céréales et graines|Swedish toast, with grains and seeds|404|10.4|68.6|8.1|||||
🥪|Tartine craquante extrudée, classique|Crispbread, extruded and grilled, plain|385|9|75.8|3.6|||||
🥪|Tartine craquante extrudées, source ou riche en fibres|Crispbread, extruded and grilled, source or rich in fibre|376|9.9|71.3|3.5|||||
🍞|Petit pain grillé suédois au blé complet, sans sucres ajoutés|Swedish toast, wholemeal, no added sugars|391|10.8|65|7.2|||||
🍞|Petit pain grillé suédois au blé complet|Swedish toast, whole wheat|402|9.7|65.8|8.6|||||
🍞|Petit pain grillé suédois aux fruits|Swedish toast, with fruits|386|8.8|73.8|4.9|||||
🍞|Petit pain grillé suédois brioché|Swedish toast with eggs|421|9.4|69.4|10.6|||||
🍞|Pain grillé aux céréales, tranches, préemballé|Rusk , slice, multigrain, prepacked|417|12.8|70|7.3|||||
🍞|Croûton, à tartiner, préemballé|Croutons, for spreads, prepacked|374|12.3|70|2.9|||||
🍞|Croûton nature, préemballé|Croutons, plain, prepacked|459|9.2|62.4|17.9|||||
🍞|Chapelure|Breadcrumbs|365|9.4|74.3|1.6|||||
🥨|Gressin, nature (sans sésame)|Grissini or bread stick, plain (without sesame)|428|11.4|68.8|10.5|||||
🍞|Croûton, à l'ail, aux fines herbes ou aux oignons, préemballé|Crouton with garlic, herbs or onions, prepacked|484|8.9|59|22.9|||||
🍞|Croûton, au fromage, préemballé|Crouton with cheese, prepacked|535|8.2|52.3|32|||||
🍿|Pop-corn ou maïs éclaté, à l'huile, salé|Pop-corn or popped maize, with oil, salted|477|8.3|50.2|24.6|||||
🍿|Pop-corn ou maïs éclaté, sans huile, non salé|Pop-corn or air-popped maize, without oil, unsalted|419|11|59.7|12.3|||||
🍿|Pop-corn ou maïs éclaté, au caramel|Pop-corn or popped maize, with caramel|421|6.5|73.2|9.8|||||
🍟|Chips, beignet ou pétale à la crevette|Prawn crackers|508|3.1|63.7|26.6|||||
🍟|Chips de maïs ou tortilla chips, aromatisé|Maiz/corn chips or tortilla chips, flavoured|499|6.5|59.1|25.4|||||
🍪|Biscuit ou cracker apéritif, soufflé, goût pomme de terre|Puffed salty snacks, potato flavour|475|4.6|60.6|23|||||
🍪|Biscuit ou cracker apéritif, mini bretzel ou sticks|Salty snacks, crackers, mini pretzels or sticks|376|11.2|73.7|3.1|||||
🍪|Biscuit apéritif, mini-chou fourré, préemballé|Salty snack, filled, prepacked|651|9.8|28.2|54.7|||||
🍪|Biscuit ou cracker apéritif (aliment moyen)|Salty snacks, crackers (average)|480|10.2|61.2|20.9|||||
🍪|Biscuit ou cracker apéritif, à base de blé, au fromage|Salty snacks, crackers, made from wheat, with cheese|519|14.8|47|29.4|||||
🍪|Biscuit ou cracker apéritif, à base de blé, nature ou aromatisé|Salty snacks, crackers, made from wheat, plain or flavoured|499|10.4|59.1|23.8|||||
🍪|Biscuit ou cracker apéritif, à base de blé, nature, allégé en matière grasse|Salty snacks, crackers, made from wheat, plain, reduced fat|410|6.5|73.1|9.3|||||
🍪|Biscuit ou cracker apéritif, soufflé, goût cacahuète|Puffed salty snacks, peanut flavour|487|13.3|54.8|22.9|||||
🍪|Biscuit ou cracker apéritif, tuile, à base de pomme de terre|Salty snacks, crackers, made from potato|521|4.6|59.1|28.8|||||
🥜|Cacahuète enrobée d'un biscuit salé ou aromatisé, pour apéritif|Peanuts coated with savoury biscuit (with salt or flavoured)|518|15.8|45.4|29.7|||||
🍪|Biscuit ou cracker apéritif, feuilleté (flûtes, torsades, palmiers…), sans fromage|Salty snacks, crackers, puff pastry, without cheese|476|10.9|59.7|20.7|||||
🍪|Biscuit apéritif, crêpe dentelle fourrée, préemballée|Salted crispy crepe, filled, prepacked|555|9.3|48.8|35.6|||||
🍪|Biscuit ou cracker apéritif, feuilleté (flûtes, torsades, palmiers…), au fromage|Salty snacks, crackers, puff pastry, with cheese|524|13.1|50.2|29.6|||||
🍪|Biscuit ou cracker apéritif, à base de blé, assortiment|Salty snacks, crackers, made from wheat, various types|501|8.9|58.2|25.3|||||
🍪|Biscuit ou cracker apéritif, gaufrette fourrée|Salty snacks, crackers, mini waffle, filled|585|10.4|39.6|42.4|||||
🥨|Gressin, au sésame|Grissini or bread stick, with sesame|443|12.8|59.3|15.7|||||
🥨|Gressin, au sésame, allégé en matière grasse|Grissini or bread stick, with sesame, reduced fat|427|14|56.8|13.9|||||
🍪|Biscuit ou cracker apéritif, à base de riz et cacahuètes enrobées, mélange japonais|Salty snacks, crackers made from rice and coated peanuts, japanese style|409|10.8|72|8.3|||||
🍟|Chips de maïs ou tortilla chips, nature|Maize/corn chips or tortilla chips, plain|488|6.1|62.6|22.5|||||
🍪|Biscuit ou cracker apéritif, soufflé, goût bacon|Puffed salty snacks, bacon flavour|513|6.5|62.2|25.9|||||
🍪|Biscuit ou cracker apéritif, soufflé, nature|Puffed salty snacks, plain|464|7.2|64|19.2|||||
🍪|Biscuit ou cracker apéritif, soufflé, goût fromage|Puffed salty snacks, cheese flavour|510|7.3|57.6|27.3|||||
🍪|Biscuit ou cracker apéritif, soufflé, sans précision (aliment moyen)|Puffed salty snacks (average)|535|10.5|48.8|32.6|||||
🌾|Fécule de pomme de terre|Potato starch|348|0|86.3|0.2|||||
🌾|Farine de blé tendre ou froment T110|Wheat flour, type 110|343|9.6|68.6|1.5|||||
🌾|Farine de blé tendre ou froment T150|Wheat flour, type 150|342|11.4|64.9|1.5|||||
🌾|Farine de blé tendre ou froment T65|Wheat flour, type 65|346|10|71.5|1|||||
🌾|Farine de blé tendre ou froment T55 (pour pains)|Wheat flour, type 55 (for bread)|350|9|73.7|1|||||
🌾|Farine de blé tendre ou froment avec levure incorporée|Wheat flour, self-raising|350|9.1|74|1|||||
🌾|Farine de blé tendre ou froment T45 (pour pâtisserie)|Wheat flour, type 45 (for pastry)|355|8.4|76.5|0.8|||||
🌾|Farine de blé tendre ou froment T80|Wheat flour, type 80|355|9.9|73.2|1.2|||||
🌾|Farine d'épeautre (grand épeautre)|Spelt flour|352|11.4|64|3|||||
🌾|Amidon de maïs ou fécule de maïs|Maize/corn starch|365|0.3|90.4|0.1|||||
🌾|Farine de riz|Rice flour|357|7.6|73.9|2.5|||||
🌾|Farine de seigle T170|Rye flour, type 170|315|15.9|44.8|2.2|||||
🌾|Farine de seigle T85|Rye flour, type 85|345|9.8|68.7|1.3|||||
🌾|Farine de seigle T130|Rye flour, type 130|344|7.2|70.9|1.1|||||
🌾|Farine de sarrasin|Buckwheat flour|348|11.5|68.4|2.2|||||
🌾|Farine de maïs|Maize/corn flour|362|5.6|80.9|1.4|||||
🌾|Farine d'orge|Barley flour|337|10.5|64.4|1.6|||||
🌾|Farine de millet|Millet flour|350|10.2|63.2|4.1|||||
🌾|Farine de châtaigne|Chestnut flour|362|5.7|70.4|3.4|||||
🌾|Farine de pois chiche|Chick pea flour|359|22.4|47|6.7|||||
🌾|Farine de soja complète|Soya flour, wholegrain|457|34.5|25.7|20.7|||||
🌾|Amidon de riz|Rice starch|343|0.6|85|0|||||
🥧|Pâte brisée, préemballée, cuite (aliment moyen)|Short crust pastry, prepacked, cooked (average)|473|7.5|46.4|26.4|||||
🍕|Pâte à pizza fine, préemballée, crue|Thin-crust pizza dough, prepacked, raw|285|7.6|47.4|6.6|||||
🥧|Pâte brisée, matière grasse végétale, préemballée, crue|Short crust pastry, with vegetal fat, prepacked, raw|392|5.2|42.7|21.7|||||
🥧|Pâte brisée, matière grasse végétale, préemballée, cuite|Short crust pastry, with vegetal fat, prepacked, cooked|473|7.5|46.4|26.4|||||
🥧|Pâte brisée, pur beurre, préemballée, crue|Short crust pastry, pure butter, prepacked, raw|390|5.9|45|20|||||
🥧|Pâte brisée, pur beurre, surgelée, préemballée, crue|Short crust pastry, pure butter, frozen, prepacked, raw|387|5.7|43.3|20.7|||||
🥧|Pâte brisée, pur beurre, préemballée, cuite|Short crust pastryt, pure butter, prepacked, cooked|497|7.6|61.1|23.9|||||
🥧|Pâte feuilletée, matière grasse végétale, crue|Puff pastry, with vegetal fat, prepacked, raw|385|5.8|41|21.4|||||
🥧|Pâte feuilletée, pur beurre, préemballée, crue|Puff pastry, pure butter, prepacked, raw|370|5.5|40|20|||||
🥧|Pâte feuilletée, pur beurre, surgelée, préemballée, crue|Puff pastry, pure butter, frozen, prepacked, raw|398|5|35.3|25.8|||||
🥧|Pâte feuilletée, pur beurre, préemballée, cuite|Puff pastry, pure butter, prepacked, cooked|560|5.7|42|40.5|||||
🥧|Feuille de brick ou khatfa, préemballée, cuite à sec sans matière grasse|Khatfa (phyllo or filo pastry sheets), prepacked, dry cooked, without fat|277|6.2|57.1|1.8|||||
🍪|Pâte sablée, préemballée, crue|Shortbread dough, prepacked, raw|419|5.3|50|21.8|||||
🍪|Pâte sablée, préemballée, cuite|Shortbread dough, prepacked, cooked|504|5.7|64.3|24.6|||||
🍪|Pâte sablée, pur beurre, préemballée, crue|Shortbread dough, pure butter, prepacked, raw|383|6|53.6|15.8|||||
🥧|Pâte phyllo ou pâte filo, crue|Phyllo or filo dough, raw|289|7.1|50.7|6|||||
🍪|Pâte sablée, pur beurre, surgelée, préemballée, crue|Shortbread dough, pure butter, frozen, prepacked, raw|423|4.9|60.9|17.5|||||
🍪|Pâte sablée, pur beurre, préemballée, cuite|Shortbread dough, pure butter, prepacked, cooked|469|6.2|63|20.9|||||
🍕|Pâte à pizza, préemballée, crue|Pizza dough, prepacked, raw|240|7|44.2|3.5|||||
🥧|Feuille de brick ou khatfa, préemballée|Khatfa (phyllo or filo pastry sheets), prepacked|283|7|59|1.5|||||
🍕|Pâte à pizza, préemballée, cuite|Pizza dough, prepacked, cooked|321|7.8|54.6|7.1|||||
🥩|Viande blanche, cuite (aliment moyen)|Meat, white, cooked (average)|177|28|0.1|7.1|||||
🥩|Viande rouge, cuite (aliment moyen)|Red meat, cooked (average)|170|26.3|0|7.2|||||
🥩|Viande cuite (aliment moyen)|Meat, cooked (average)|174|27.2|0.1|7.2|||||
🍗|Volaille, viande cuite (aliment moyen)|Poultry, meat, cooked (average)|152|27.8|0|4.4|||||
🍗|Volaille, cuite (aliment moyen)|Poultry, cooked (average)|167|27.3|0|6.4|||||
🥩|Boeuf, entrecôte, partie maigre grillée/poêlée|Beef, rib steak, lean, grilled/pan-fried|198|25.5|0|10.7|||||
🥩|Boeuf braisé|Beef, braised|240|32.1|0|12.4|||||
🥩|Boeuf, gîte à la noix cuit|Beef, round, cooked|102|21|0.2|1.9|||||
🥩|Boeuf, faux-filet rôti/cuit au four|Beef, sirloin steak, roasted/baked|194|28.8|0|8.7|||||
🥩|Boeuf, faux-filet grillé/poêlé|Beef, sirloin steak, grilled/pan-fried|182|27.1|0|8.2|||||
🥩|Boeuf, plat de côtes braisé ou bouilli/cuit à l'eau|Beef, short ribs, braised or boiled|269|37.3|0|13.3|||||
🥩|Boeuf, hampe grillée/poêlée|Beef, thin flank, grilled/pan-fried|174|21.6|0|9.8|||||
🥩|Boeuf, joue, braisée ou bouillie/cuite à l'eau|Beef, cheek, braised or boiled|236|39.2|0|8.8|||||
🥩|Boeuf, jarret bouilli/cuit à l'eau|Beef, knuckle, boiled/cooked in water|161|31|0|4.1|||||
🥩|Boeuf, tende de tranche grillée/poêlée|Beef, topside, grilled/pan-fried|141|28.7|0|2.9|||||
🥩|Boeuf, tende de tranche rôtie/cuite au four|Beef, topside, roasted/baked|146|29.8|0|3|||||
🥩|Boeuf, steak ou bifteck grillé/poêlé|Beef, steak or beef steak, grilled/pan-fried|128|27.6|0|1.9|||||
🥩|Boeuf, onglet grillé/poêlé|Beef, hanger steak, grilled/pan-fried|171|23|0|8.8|||||
🥩|Boeuf, rumsteck grillé/poêlé|Beef, rump steak, grilled/pan-fried|138|29|0|2.1|||||
🥩|Boeuf, boule de macreuse grillée/poêlée|Beef, bolar-blade, grilled/pan-fried|144|26.7|0|4.1|||||
🥩|Boeuf, rosbif rôti/cuit au four|Beef, roast beef, roasted/baked|126|24.1|0.3|3.2|||||
🥩|Boeuf, bavette d'aloyau grillée/poêlée|Beef, flank steak, grilled/pan-fried|162|25|0|6.9|||||
🥩|Boeuf, boule de macreuse rôtie/cuite au four|Beef, bolar-blade, roasted/baked|147|27.3|0|4.2|||||
🥩|Boeuf, à bourguignon ou pot-au-feu, cuit|Beef, stewing meat, cooked|172|34|0|4|||||
🥩|Boeuf, collier braisé|Beef, neck, braised|184|33|0|5.8|||||
🥩|Boeuf, steak haché 5% MG cuit|Beef, minced steak, 5% fat, cooked|155|25.5|0|5.8|||||
🥩|Boeuf, steak haché 10% MG cuit|Beef, minced steak, 10% fat, cooked|210|26.1|0|11.8|||||
🥩|Boeuf, steak haché 15% MG cuit|Beef, minced steak, 15% fat, cooked|239|23.6|0|16.1|||||
🥩|Boeuf, steak haché 20% MG cuit|Beef, minced steak, 20% fat, cooked|265|23|0|19.2|||||
🥩|Boeuf, steak haché, cuit (aliment moyen)|Beef, ground, cooked (average)|229|23.8|0|14.9|||||
🥩|Boeuf, paleron, braisé ou bouilli/cuit à l'eau|Beef, chuck, braised or boiled|251|36.8|0.2|11.4|||||
🥩|Boeuf, queue bouillie/cuite à l'eau|Beef, oxtail, boiled/cooked in water|196|28|0|9.3|||||
🥩|Veau, côte grillée/poêlée|Veal, chop, grilled/pan-fried|156|25.1|0|6.2|||||
🥩|Veau, carré grillé/poêlé|Veal, loin, grilled/pan-fried|171|28|0|6.6|||||
🥩|Veau, escalope cuite|Veal, escalope, cooked|147|31|0|2.5|||||
🥩|Veau, noix grillée/poêlée|Veal, tenderloin, grilled/pan-fried|147|29.1|0|3.4|||||
🥩|Veau, noix rôtie/cuite au four|Veal, tenderloin, roasted/baked|147|29.1|0|3.4|||||
🥩|Veau, filet rôti/cuit au four|Veal fillet, roasted/baked|212|24.8|0.5|12.3|||||
🥩|Veau, rôti cuit|Veal, roast, cooked|143|28.1|0|3.4|||||
🥩|Veau, épaule grillée/poêlée|Veal, shoulder, grilled/pan-fried|166|27.6|0|6.2|||||
🥩|Veau, épaule braisée ou bouillie|Veal, shoulder, braised or boiled|219|36.4|0|8.1|||||
🥩|Veau, viande, cuite (aliment moyen)|Veal, meat, cooked (average)|164|29.1|0|5.2|||||
🥩|Veau, jarret braisé ou bouilli|Veal, knuckle or shank, braised or boiled|207|37.4|0|6.4|||||
🥩|Veau, tête, bouillie/cuite à l'eau|Calf, head, boiled/cooked in water|187|21|0|11.4|||||
🥩|Veau, collier braisé ou bouilli|Veal, neck, braised or boiled|233|34.9|0|10.4|||||
🥩|Porc, épaule cuite|Pork, shoulder, cooked|253|30|0|14.8|||||
🥩|Porc, côte grillée/poêlée|Pork, chop, grilled/pan-fried|211|29.6|0|10.3|||||
🥩|Porc, rouelle de jambon cuite|Pork, round steak, cooked|266|36.9|0|13.1|||||
🥩|Porc, carré cuit|Pork, rack, cooked|206|34.1|0.6|7.5|||||
🥩|Porc, filet maigre, en rôti, cuit|Pork, tenderloin roast, cooked|198|28.3|0|9.4|||||
🥩|Porc, filet mignon cuit|Pork, filet mignon, cooked|168|26.1|0|7.1|||||
🥩|Porc, viande, cuite (aliment moyen)|Pork, meat, cooked (average)|207|29.4|0.2|9.9|||||
🥩|Porc, rôti cuit|Pork, roast, cooked|163|30.5|0.7|4.3|||||
🥩|Porc, travers braisé|Pork, spare-ribs, braised|332|23.1|0|26.6|||||
🥩|Porc, échine rôtie/cuite au four|Pork, loin, roasted/baked|295|26.2|0|21.2|||||
🥩|Porc, escalope de jambon cuite|Pork, ham escalope, cooked|200|36|0|6.2|||||
🍗|Poulet, cuisse, viande et peau rôtie/cuite au four|Chicken, leg, meat and skin, roasted/baked|205|25.9|0|11.3|||||
🍗|Poulet, viande et peau rôties/cuites au four|Chicken, meat and skin, roasted/baked|204|28.9|0|9.9|||||
🍗|Poulet, cuisse, viande rôtie/cuite au four|Chicken leg, meat, roasted/baked|171|24.8|0|8|||||
🍗|Poulet, filet sans peau grillé/poêlé|Chicken, breast, without skin, grilled/pan-fried|141|30.1|0|2|||||
🍗|Poulet, cuisse, viande bouillie/cuite à l'eau|Chicken leg, meat, boiled/cooked in water|188|24.8|0.7|9.5|||||
🍗|Poulet, cuisse, viande et peau bouillie/cuite à l'eau|Chicken, leg, meat and skin, boiled/cooked in water|187|26.1|0.6|9.1|||||
🍗|Poulet, poitrine, viande et peau rôties/cuites au four|Chicken, breast, meat and skin, roasted/baked|189|29.8|0|7.8|||||
🍗|Poulet, aile, viande et peau rôties/cuites au four|Chicken, wing, meat and skin, roasted/baked|247|23.8|0|16.9|||||
🍗|Poulet, filet sans peau grillé/poêlé, bio|Chicken, breast, without skin, grilled/pan-fried, organic|144|31.1|0|1.8|||||
🍗|Dinde, viande rôtie/cuite au four|Turkey, meat, roasted/baked|151|29.1|0|3.8|||||
🍗|Dinde, escalope grillée/poêlée|Turkey, escalope, grilled/pan-fried|124|28.5|0|1.1|||||
🍗|Dinde, escalope rôtie/cuite au four|Turkey, escalope, roasted/baked|139|30.1|0|2.1|||||
🥩|Agneau, côtelette grillée/poêlée|Lamb cutlet, grilled/pan-fried|240|25.7|0|15.2|||||
🥩|Agneau, gigot rôti/cuit au four|Lamb, leg, roasted/baked|169|26.8|0|6.8|||||
🥩|Agneau, épaule rôtie/cuite au four|Lamb, shoulder, roasted/baked|252|30.5|0|14.5|||||
🥩|Agneau, épaule maigre rôtie/cuite au four|Lamb, shoulder, lean, roasted/baked|197|24.9|0|10.8|||||
🥩|Agneau, collier braisé ou bouilli|Lamb, neck, braised or boiled|365|33.6|0|25.6|||||
🥩|Agneau, côte filet grillée/poêlée|Lamb, chop fillet, grilled/pan-fried|157|26.3|0|5.8|||||
🥩|Agneau, côte première grillée/poêlée|Lamb, rib chop, grilled/pan-fried|185|26.1|0|9|||||
🥩|Agneau, selle, partie maigre rôtie/cuite au four|Lamb, saddle, lean, roasted/baked|153|26.1|0|5.5|||||
🥩|Agneau, gigot grillé/poêlé|Lamb, leg, grilled/pan-fried|174|27.6|0|7.1|||||
🥩|Agneau, gigot braisé|Lamb, leg, braised|222|35.2|0|9|||||
🥩|Agneau, selle, partie maigre grillée/poêlée|Lamb, saddle, lean, grilled/pan-fried|153|26.1|0|5.5|||||
🥩|Agneau, côte ou côtelette, cuite (aliment moyen)|Lamb, chop, cooked (average)|157|26.3|0|5.8|||||
🥩|Agneau, viande, cuite (aliment moyen)|Lamb, meat, cooked (average)|193|28.5|0|8.8|||||
🥩|Agneau, côte ou côtelette, grillée/poêlée (aliment moyen)|Lamb, chop, grilled/pan-fried (average)|157|26.3|0|5.8|||||
🧀|Chevreuil, viande rôtie/cuite au four|Venison, roebuck, roasted/baked|174|32.6|0|4.8|||||
🥩|Sanglier, viande rôtie/cuite au four|Wild boar, roasted/baked|153|28.3|0|4.4|||||
🥩|Cerf, viande rôtie/cuite au four|Venison, hart, roasted/baked|150|30.2|0|3.2|||||
🥩|Gibier à poil, cuit (aliment moyen)|Game, cooked (average)|160|30.2|0|4.4|||||
🥩|Faisan, viande rôtie/cuite au four|Pheasant, meat, roasted/baked|239|32.4|0|12.1|||||
🥩|Gibier à plumes, viande, cuit (aliment moyen)|Feathered game, meat, cooked (average)|203|24.9|0|11.5|||||
🥩|Cheval, viande rôtie/cuite au four|Horse, meat, roasted/baked|138|28|0|2.9|||||
🥩|Cheval, tende de tranche grillée/poêlée|Horse, topside, grilled/pan-fried|135|27.9|0|2.6|||||
🥩|Cheval, faux-filet grillé/poêlé|Horse, sirloin steak, grilled/pan-fried|163|26.6|0|6.3|||||
🥩|Cheval, entrecôte grillée/poêlée|Horse, rib steak, grilled/pan-fried|169|28.2|0|6.2|||||
🥩|Cheval, faux-filet rôti/cuit au four|Horse, sirloin steak, roasted/baked|173|28.3|0|6.7|||||
🥩|Cheval, tende de tranche rôtie/cuite au four|Horse, topside, roasted/baked|144|29.7|0|2.8|||||
🧀|Chevreau, viande cuite|Kid meat, cooked|136|27.1|0|3|||||
🥩|Lapin, viande braisée|Rabbit, meat, braised|197|30.4|0|8.4|||||
🥩|Lapin, viande cuite|Rabbit, meat, cooked|167|20.5|0.5|9.2|||||
🥩|Lapin de garenne, viande cuite|Rabbit, wild, meat, cooked|164|33|0|3.5|||||
🍗|Chapon, viande et peau rôties/cuites au four|Capon, meat and skin, roasted/baked|221|29|0|11.7|||||
🍗|Caille, viande et peau cuites|Quail, meat and skin, cooked|206|26.8|0|10.9|||||
🍗|Canard, viande et peau rôties/cuites au four|Duck, meat and skin, roasted/baked|331|19|0|28.4|||||
🍗|Canard, viande rôtie/cuite au four|Duck, meat, roasted/baked|194|23.3|0|11.2|||||
🍗|Canard, magret grillé/poêlé|Duck, magret, grilled/pan-fried|188|26.7|0|9.1|||||
🍗|Oie, viande rôtie/cuite au four|Goose, meat, roasted/baked|230|29|0|12.7|||||
🍗|Oie, viande et peau rôties/cuites au four|Goose, meat and skin, roasted/baked|298|25.2|0|21.9|||||
🍗|Pigeon, viande rôtie/cuite au four|Pigeon, meat, roasted/baked|213|23.9|0|13|||||
🍗|Autruche, viande cuite|Ostrich, meat, cooked|168|26.2|0|7.1|||||
🥩|Cervelle, agneau, cuite|Brain, lamb, cooked|142|12.6|0.2|10.2|||||
🥩|Cervelle, porc, braisée|Brain, pork, braised|174|12.4|0.1|13.8|||||
🥩|Cervelle, veau, cuite|Brain, calf, cooked|135|11.5|0.6|9.6|||||
🥩|Coeur, boeuf, cuit|Heart, beef, cooked|133|23|0|4.5|||||
🥩|Coeur, poulet, cuit|Heart, chicken, cooked|177|26.4|0.1|7.9|||||
🥩|Coeur, dinde, cuit|Heart, turkey, cooked|167|24.9|0|7.5|||||
🥩|Coeur, agneau, cuit|Heart, lamb, cooked|179|25|1.9|7.9|||||
🥩|Foie, agneau, cuit|Liver, lamb, cooked|162|23|4.4|5.8|||||
🥩|Foie, génisse, cuit|Liver, heifer, cooked|165|26.3|2.2|5.7|||||
🥩|Foie, veau, cuit|Liver, calf, cooked|140|19|9.2|3|||||
🥩|Foie, volaille, cuit|Liver, poultry, cooked|164|25.8|0|6.4|||||
🥩|Foie, porc, cuit|Liver, pork, cooked|159|26|3.8|4.4|||||
🥩|Foie, poulet, cuit|Liver, chicken, cooked|160|24.5|0.9|6.5|||||
🥩|Foie, dinde, cuit|Liver, turkey, cooked|182|27|0|8.2|||||
🥩|Langue, veau, cuite|Tongue, calf, cooked|237|21|0|17|||||
🥩|Langue, boeuf, cuite|Tongue, beef, cooked|236|23.7|0.2|15.6|||||
🥩|Ris, agneau, cuit|Sweetbread, lamb, cooked|228|22.8|0.2|15.1|||||
🥩|Ris, veau, braisé ou grillé/poêlé|Sweetbread, calf, braised or grilled/pan-fried|174|21|9.5|5.8|||||
🥩|Rognon, cuit (aliment moyen)|Kidney, cooked (average)|165|26.3|0|6.7|||||
🥩|Rognon, boeuf, cuit|Kidney, beef, cooked|171|27|0|7|||||
🥩|Rognon, porc, cuit|Kidney, pork, cooked|144|25.4|0|4.7|||||
🥩|Rognon, agneau, braisé|Kidney, lamb, braised|131|23.7|1|3.6|||||
🥩|Rognon, veau, braisé ou grillé/poêlé|Kidney, veal, braised or grilled/pan-fried|167|26|0|7|||||
🥩|Abat, cuit (aliment moyen)|Offal, cooked (average)|159|27.4|2.2|4.6|||||
🥩|Gésier, canard, confit, appertisé|Preserved gizzards, duck, canned|148|32.4|0|2.1|||||
🥩|Boeuf, côte crue|Beef, rib, raw|251|18.7|0|19.6|||||
🥩|Boeuf, épaule crue|Beef, shoulder, raw|130|21.4|0|5|||||
🥩|Boeuf, basse-côte crue|Beef, chuck steak, raw|201|19|1.4|13.2|||||
🥩|Boeuf, gîte à la noix cru|Beef, round, raw|187|20.7|0|11.5|||||
🥩|Boeuf, entrecôte crue|Beef, rib steak, raw|231|19.4|0|17.1|||||
🥩|Boeuf, rond de gîte cru|Beef, eye of round, raw|111|22.9|0.4|2|||||
🥩|Boeuf, faux-filet cru|Beef, sirloin steak, raw|152|22.3|0.6|6.7|||||
🥩|Boeuf, filet cru|Beef, tenderloin, raw|132|21.6|0.2|5|||||
🥩|Boeuf, plat de côtes cru|Beef, short ribs, raw|287|18.4|0|23.7|||||
🥩|Boeuf, hampe crue|Beef, thin flank, raw|154|19|0|8.6|||||
🥩|Boeuf, joue crue|Beef, cheek, raw|136|22.3|0.4|5|||||
🥩|Boeuf, tende de tranche crue|Beef, topside, raw|116|23.1|0.6|2.3|||||
🥩|Boeuf, steak ou bifteck cru|Beef, steak or beef steak, raw|229|18.7|0.1|17.2|||||
🥩|Boeuf, boule de macreuse crue|Beef, bolar-blade, raw|118|21.8|0|3.4|||||
🥩|Boeuf, onglet cru|Beef, hanger steak, raw|138|19.9|0.6|6.2|||||
🥩|Boeuf, rumsteck cru|Beef, rump steak, raw|118|23.5|0.4|2.5|||||
🥩|Boeuf, bavette d'aloyau crue|Beef, flank steak, raw|133|20.4|0|5.7|||||
🥩|Boeuf, à bourguignon ou pot-au-feu, cru|Beef, stewing meat, raw|164|24|0|7.5|||||
🥩|Boeuf, collier cru|Beef, neck, raw|198|20.1|0.8|12.7|||||
🥩|Boeuf, steak haché 5% MG cru|Beef, minced steak, 5% fat, raw|130|21.9|0.3|4.6|||||
🥩|Boeuf, steak haché 10% MG cru|Beef, minced steak, 10% fat, raw|170|20|0|10|||||
🥩|Boeuf, steak haché 15% MG cru|Beef, minced steak, 15% fat, raw|215|20.2|0.5|14.8|||||
🥩|Boeuf, steak haché 20% MG cru|Beef, minced steak, 20% fat, raw|249|17.2|0|20|||||
🥩|Boeuf, paleron cru|Beef, chuck, raw|144|21.2|0|6.5|||||
🥩|Boeuf, queue crue|Beef, oxtail, raw|203|21.5|0.2|12.9|||||
🥩|Veau, côte crue|Veal, chop, raw|189|18.3|0|12.9|||||
🥩|Veau, carré cru|Veal, loin, raw|128|19.3|0.4|5.4|||||
🥩|Veau, escalope crue|Veal, escalope, raw|114|20.5|0.6|3.3|||||
🥩|Veau, noix,crue|Veal, tenderloin, raw|111|21.8|0|2.6|||||
🥩|Veau, filet cru|Veal fillet, raw|95|20.6|0|1.4|||||
🥩|Veau, steak haché 20% MG cru|Veal, minced steak, 20% fat, raw|243|16.7|0.4|19.5|||||
🥩|Veau, steak haché 15% MG cru|Veal, minced steak, 15% fat, raw|208|18.2|0|15|||||
🥩|Veau, poitrine crue|Veal, breast, raw|203|17.5|0|14.8|||||
🥩|Veau, rôti cru|Veal, roast, raw|145|27.3|0|4|||||
🥩|Veau, épaule crue|Veal, shoulder, raw|124|20.7|0|4.6|||||
🥩|Veau, pied cru|Veal, foot, raw|184|19.1|0|12|||||
🥩|Veau, jarret cru|Veal, knuckle or shank, raw|118|21.3|0|3.7|||||
🥩|Veau, collier cru|Veal, neck, raw|133|19.8|0|5.9|||||
🥩|Porc, épaule crue|Pork, shoulder, raw|178|18.9|0.4|11.2|||||
🥩|Porc, poitrine crue|Pork, belly, raw|253|17|0|20.5|||||
🥩|Porc, palette crue|Pork shoulder, raw|208|24.8|0|12.1|||||
🥩|Porc, côte crue|Pork, chop, raw|164|19.8|0.4|9.3|||||
🥩|Porc, rouelle de jambon crue|Pork, round steak, raw|149|20.2|0|7.6|||||
🥩|Porc, carré cru|Pork, rack, raw|146|22.7|0.4|5.9|||||
🥩|Porc, filet mignon cru|Pork, filet mignon, raw|123|21.2|0.4|4.1|||||
🥩|Porc, rôti cru|Pork, roast, raw|153|22.3|0.5|6.9|||||
🥩|Porc, échine crue|Pork, loin, raw|238|17.1|0.1|18.8|||||
🥩|Porc, travers cru|Pork, spare-ribs, raw|237|18|0.6|18|||||
🥩|Porc, escalope de jambon crue|Pork, ham escalope, raw|129|21.5|0|4.8|||||
🥩|Porc, bardière découennée crue|Pork, back fat, rind less, raw|744|4.5|0.1|80.6|||||
🥩|Porc, gorge découennée crue|Pork, jowl, rind less, raw|475|11.6|0.1|47.5|||||
🥩|Porc, hachage sans jarret, sans bateau, découenné, dégraissé, désossé, cru|Pork, shoulder lower half, without rind, fat and bone, raw|187|18.9|0.2|12.3|||||
🥩|Porc, jambon sans jarret, sans bateau, découenné, dégraissé, désossé, cru|Pork, way leg, without rind, fat and bone, raw|141|20.9|0.3|6.3|||||
🥩|Porc, jambonneau arrière, découenné, dégraisssé, désossé, cru|Pork, knuckle oh ham, without rind, fat and bone, raw|148|20.2|0.3|7.3|||||
🥩|Porc, maigre 90/10 cru|Pork, 90/10 trimming, raw|212|18.8|0.2|15.1|||||
🥩|Porc, maigre 80/20 cru|Pork, 80/20 trimming, raw|293|17.3|0.3|24.7|||||
🥩|Porc, palette, découennée, dégraissée, désossée, crue|Pork, shoulder upper half, without rind, fat and bone, raw|174|19.9|0.2|10.4|||||
🥩|Porc, poitrine cutter, sans mouille, crue|Pork, belly, flank removed, raw|323|15.9|0.2|28.7|||||
🥩|Porc, rôti filet avec chaînette, cru|Pork, eye of shortloin, raw|146|22.3|0.4|6.2|||||
🍗|Poule, viande et peau crues|Hen, meat and skin, raw|255|17.6|0.4|20.3|||||
🍗|Poule, viande crue|Hen, meat, raw|142|21.3|0|6.3|||||
🍗|Poulet, cuisse, viande et peau crue|Chicken, leg, meat and skin, raw|192|17.3|0|13.5|||||
🍗|Poulet, viande crue|Chicken, meat, raw|109|20.9|0|2.9|||||
🍗|Poulet blanc, viande et peau crues|Chicken, white race, meat and skin, raw|122|20.8|0|4.3|||||
🍗|Poulet fermier, viande et peau crues|Chicken, free-range, meat and skin, raw|120|22|0|3.5|||||
🍗|Poule, cuisse crue|Hen, leg, raw|131|19.6|0|5.9|||||
🍗|Poulet, viande et peau crues|Chicken, meat and skin, raw|173|21.5|0.3|9.5|||||
🍗|Poulet, filet sans peau cru|Chicken, breast, without skin, raw|110|23.4|0|1.5|||||
🍗|Poulet, haut de cuisse, viande crue|Chicken high leg, meat, raw|116|19.7|0|4.1|||||
🍗|Poulet éviscéré sans abats, cru|Chicken, eviscerated without offal, raw|210|18.6|0|15.1|||||
🍗|Poulet, pilon cru|Chicken, drumstick, raw|155|18.1|0|9.2|||||
🍗|Poulet, aile, viande et peau crues|Chicken, wing, meat and skin, raw|181|20.4|0|11|||||
🍗|Poulet, cuisse, viande crue|Chicken, leg, meat, raw|114|19.3|0|4|||||
🍗|Poulet, poitrine, viande et peau crues|Chicken, breast, meat and skin, raw|167|20.9|0|9.2|||||
🍗|Poulet, cuisse, viande et peau crues bio|Chicken, leg, meat and skin, raw, organic|193|18.1|0|13.3|||||
🍗|Poulet, cuisse, viande et peau crues label rouge|Chicken, leg, meat and skin, raw, label rouge|173|19.1|0|10.6|||||
🍗|Poulet, filet sans peau cru, bio|Chicken, breast, without skin, raw, organic|118|24.6|0|1.8|||||
🍗|Poulet, filet sans peau cru, label rouge|Chicken, breast, without skin, raw, label rouge|113|25.2|0|1|||||
🍗|Dinde, viande et peau crues|Turkey, meat and skin, raw|137|21.6|0|5.6|||||
🍗|Dinde, viande crue|Turkey, meat, raw|108|22.6|0|1.9|||||
🍗|Dinde, escalope crue|Turkey, escalope, raw|108|23.7|0|1.5|||||
🍗|Dinde, cuisse, viande et peau crues|Turkey, leg, meat and skin, raw|149|19.7|0|7.8|||||
🍗|Dinde, cuisse, viande crue|Turkey, leg, meat, raw|108|21.3|0|2.5|||||
🍗|Dinde, aile crue|Turkey, wing, raw|192|20.2|0|12.3|||||
🥩|Mouton, viande crue|Mutton, meat, raw|137|20.6|0|6.1|||||
🥩|Mouton, épaule crue|Mutton, shoulder, raw|228|17.3|0.1|17.6|||||
🥩|Mouton, pied cru|Sheep, foot, raw|204|18.1|0|14.6|||||
🥩|Mouton, tête crue|Sheep, head, raw|204|18.1|0|14.6|||||
🥩|Mouton, gigot cru|Mutton, leg, raw|225|18|0|17|||||
🥩|Agneau, côtelette crue|Lamb, cutlet, raw|333|15.4|0|30.1|||||
🥩|Agneau, gigot cru|Lamb, leg, raw|128|20|0.5|5.1|||||
🥩|Agneau, épaule crue|Lamb, shoulder, raw|170|18.3|0.5|10.6|||||
🥩|Agneau, épaule maigre crue|Lamb, shoulder, lean, raw|139|19.6|0|6.8|||||
🥩|Agneau, collier cru|Lamb, neck, raw|195|18|0|13.7|||||
🥩|Agneau, selle crue|Lamb, saddle, raw|236|17.5|0|18.4|||||
🥩|Agneau, côte filet crue|Lamb, chop fillet, raw|232|17.6|0|18|||||
🥩|Agneau, côte première crue|Lamb, rib chop, raw|276|16.9|0|23.1|||||
🥩|Agneau, côte ou côtelette, crue (aliment moyen)|Lamb, chop, raw (average)|262|16.6|0.3|21.5|||||
🥩|Agneau, côte découverte crue|Lamb, spare rib, raw|205|16.3|1.4|15|||||
🥩|Sanglier, viande crue|Wild boar, raw|150|21.5|0|7.1|||||
🥩|Lièvre, viande crue|Hare, meat, raw|111|21.6|0|2.7|||||
🧀|Chevreuil, viande crue|Venison, roebuck, raw|110|23|0|2|||||
🥩|Cerf, viande crue|Venison, hart, raw|114|23|0|2.4|||||
🥩|Faisan, viande crue|Pheasant, meat, raw|126|23.2|0|3.7|||||
🥩|Faisan, viande et peau crues|Pheasant, meat and skin, raw|164|23.2|0|8|||||
🥩|Cheval, viande crue|Horse, meat, raw|132|20.2|0.5|5.5|||||
🥩|Cheval, steak ou bifteck cru|Horse, steak, raw|129|21.4|0.4|4.6|||||
🥩|Cheval, tende de tranche crue|Horse, topside, raw|106|22.7|0|1.7|||||
🥩|Cheval, faux-filet cru|Horse, sirloin steak, raw|121|22.2|0|3.6|||||
🥩|Cheval, entrecôte crue|Horse, rib steak, raw|118|22.1|0|3.3|||||
🧀|Chevreau, viande crue|Kid meat, raw|103|20.6|0|2.3|||||
🥩|Lapin, viande crue|Rabbit, meat, raw|188|20.4|0.6|11.6|||||
🥩|Lapin de garenne, viande crue|Rabbit, wild, meat, raw|108|21.8|0|2.3|||||
🍗|Chapon, viande et peau crues|Capon, meat and skin, raw|195|19.9|0|12.8|||||
🍗|Caille, viande et peau crues|Quail, meat and skin, raw|140|19.6|0|6.8|||||
🍗|Caille, viande crue|Quail, meat, raw|128|21.8|0|4.5|||||
🍗|Canard, viande crue|Duck, meat, raw|127|18.3|0|6|||||
🍗|Canard, cuisse avec peau, sans os, crue|Duck, leg, meat and skin, raw|104|18.7|0.3|3.1|||||
🍗|Canard, viande et peau crues|Duck, meat and skin, raw|273|17.4|0|22.6|||||
🍗|Canard, magret cru|Duck, breast fillet, raw|337|17.9|0.1|29.4|||||
🍗|Oie, viande crue|Goose, meat, raw|155|22.8|0|7.1|||||
🍗|Oie, viande et peau crues|Goose, meat and skin, raw|366|15.9|0|33.6|||||
🍗|Pigeon, viande crue|Pigeon, meat, raw|213|18|0|15.7|||||
🍗|Pintade, viande crue|Guinea fowl, meat, raw|128|22|0|4.5|||||
🍗|Pintade, poitrine crue|Guinea fowl, breast, raw|107|25.1|0|0.7|||||
🍗|Pintade, cuisse crue|Guinea fowl, leg, raw|118|22.8|0.2|2.9|||||
🍗|Autruche, viande crue|Ostrich, meat, raw|159|20.2|0|8.7|||||
🥩|Cervelle, agneau, crue|Brain, lamb, raw|121|10.4|0.5|8.6|||||
🥩|Cervelle, porc, crue|Brain, pork, raw|128|10.3|1|9.2|||||
🥩|Cervelle, veau, crue|Brain, calf, raw|116|10.3|0.3|8.2|||||
🥩|Coeur, boeuf, cru|Heart, beef, raw|103|18.5|0.6|3|||||
🥩|Coeur, poulet, cru|Heart, chicken, raw|149|15.6|0.7|9.3|||||
🥩|Coeur, dinde, cru|Heart, turkey, raw|135|16.7|0.4|7.4|||||
🥩|Coeur, agneau, cru|Heart, lamb, raw|118|16.5|0.2|5.7|||||
🥩|Coeur, porc, cru|Heart, pork, raw|114|17.3|1.3|4.4|||||
🥩|Coeur, veau, cru|Heart, calf, raw|105|17.2|0.1|4|||||
🥩|Foie, agneau, cru|Liver, lamb, raw|137|21.8|0.2|5.5|||||
🥩|Foie, génisse, cru|Liver, heifer, raw|136|21|3.3|4.3|||||
🥩|Foie, veau, cru|Liver, calf, raw|120|15.5|5.6|3.4|||||
🥩|Foie, volaille, cru|Liver, poultry, raw|134|21.5|1.2|4.8|||||
🥩|Foie, lapin, cru|Liver, rabbit, raw|134|19|5.4|4|||||
🥩|Foie, poulet, cru|Liver, chicken, raw|114|16.9|0.7|4.8|||||
🥩|Foie, dinde, cru|Liver, turkey, raw|123|18.3|0|5.5|||||
🥩|Foie, porc, cru|Liver, pork, raw|124|20.6|1.1|4.2|||||
🥩|Foie, oie, cru|Liver, goose, raw|129|16.4|6.3|4.3|||||
🥩|Foie, canard, cru|Liver, duck, raw|131|18.7|3.5|4.6|||||
🥩|Langue, boeuf, crue|Tongue, beef, raw|195|16.8|0.8|13.8|||||
🥩|Langue, veau, crue|Tongue, calf, raw|181|16.9|0.8|12.2|||||
🥩|Langue, porc, crue|Tongue, pork, raw|222|16.3|0.5|17.2|||||
🥩|Langue, agneau, crue|Tongue, lamb, raw|167|15.4|1.8|10.9|||||
🥩|Ris, agneau, cru|Sweetbread, lamb, raw|148|14.8|0.2|9.8|||||
🥩|Ris, veau, cru|Sweetbread, calf, raw|96.5|17.2|0|3.1|||||
🥩|Rognon, boeuf, cru|Kidney, beef, raw|95.7|17.1|0.8|2.6|||||
🥩|Rognon, porc, cru|Kidney, pork, raw|99.5|16.5|1.1|3.2|||||
🥩|Rognon, agneau, cru|Kidney, lamb, raw|93.9|14.7|1.1|3.4|||||
🥩|Rognon, veau, cru|Kidney, calf, raw|94.5|15.8|0.8|3.1|||||
🥩|Tripes, boeuf, crues|Tripe, beef, raw|81.5|12.1|0|3.7|||||
🥩|Sang, boeuf, cru|Blood, beef, raw|82.1|19.5|0.8|0.1|||||
🥩|Gésier, poulet, cru|Gizzard, chicken, raw|99.1|16.8|0|3.5|||||
🥓|Charcuterie (aliment moyen)|Cured meat and sausages (average)|241|18.6|1.9|17.5|||||
🥓|Jambon persillé en gelée|Pork ham with parsley and jelly|151|19|0.5|7.9|||||
🥓|Jambon de porc à cuire ou jambon à rôtir/cuire au four|Pork ham, to cook / roast / bake|163|18.8|1.8|9|||||
🥓|Filet de bacon|Bacon, back|118|23.1|0.7|2.6|||||
🥓|Jambon cuit, fumé|Cooked ham, smoked|135|20|0.8|5.8|||||
🥓|Jambon cuit, supérieur|Cooked ham, superior quality|113|21|0.8|2.8|||||
🥓|Jambon cuit, supérieur, avec couenne|Cooked ham, superior quality, with rind|118|20.4|0.9|3.6|||||
🥓|Jambon cuit, supérieur, découenné|Cooked ham, superior quality, rind less|117|20.5|0.8|3.5|||||
🥓|Jambon à l'os braisé|Braised ham on the bone|198|21.6|0.3|12.3|||||
🥓|Jambon cuit, supérieur, découenné dégraissé|Cooked ham, superior quality, rind less defatted|115|20.3|0.1|3.7|||||
🥓|Jambon cuit, supérieur, dégraissé découenne, à teneur réduite en sel|Cooked ham, superior quality, rind less defatted, low salt|121|20.8|0.7|3.8|||||
🥓|Jambon cuit, choix|Cooked ham, choice|125|19.5|1.7|4.5|||||
🥩|Épaule de porc, cuite, choix, découennée dégraissée|Cooked pork shoulder, choice, rind less defatted|124|18|2.8|4.5|||||
🥓|Jambon cuit, choix, avec couenne|Cooked ham, choice, with rind|137|19.4|0.6|6.3|||||
🥓|Jambon cuit, choix, découenné dégraissé|Cooked ham, choice, rind less defatted|115|19.6|1.9|3.2|||||
🥓|Rond de jambon cuit|Round of ham, cooked|182|20.3|1.4|10.6|||||
🥓|Dés, allumettes, râpé ou haché de jambon|Ham, cube, grated or minced|120|17.9|2.1|4.5|||||
🥩|Épaule de porc, cuite, standard, découennée dégraissée|Cooked pork shoulder, standard, rind less defatted|123|13.7|2.9|6|||||
🥓|Jambon cuit, de Paris, découenné dégraissé|Cooked ham, Parisian-style, rind less defatted|115|20|1.1|3.4|||||
🥓|Dés, allumettes, râpé ou haché de jambon de volaille|Ham, from poultry, cube, grated or minced|132|18|1.6|5.9|||||
🥓|Jambonneau, cuit|Knuckle of ham, cooked|157|20|5.4|6|||||
🥓|Jambon de poulet ou blanc de poulet en tranche|Cooked ham, from chicken, in slices|105|20.7|1.4|1.8|||||
🥓|Jambon de dinde ou blanc de dinde en tranche|Cooked ham, from turkey, in slices|99.3|20.9|0|1.7|||||
🥓|Jambon de volaille ou blanc de volaille, à teneur réduite en sel, en tranche|Cooked ham, from poultry, low salt, in slices|108|21.3|1.6|1.6|||||
🥓|Jambon cru|Cured ham|239|25.9|4.3|13.2|||||
🥓|Jambon cru fumé|Cured ham, smoked|246|24.2|1|16.1|||||
🥓|Jambon cru fumé, allégé en matière grasse|Cured ham, smoked, reduced fat|142|27.7|0.1|3.4|||||
🥓|Jambon de Bayonne|Cured ham, from Bayonne, smoked|243|28|4.5|12.6|||||
🥓|Jambon sec|Dry-cured ham|230|28.7|0.5|12.6|||||
🥓|Jambon sec de Parme|Dry-cured ham, from Parma|248|27.2|0.3|15.4|||||
🥓|Jambon sec Serrano|Dry-cured ham, Serrano|235|30.4|0.8|12.3|||||
🥓|Coppa|Coppa|284|25|1|20|||||
🥓|Pancetta ou poitrine roulée sèche|Pancetta|349|20.2|2.5|28.8|||||
🌭|Saucisson sec pur porc|Dry sausage, pure pork|417|28.7|1.8|32.3|||||
🌭|Saucisson sec pur porc, qualité supérieure|Dry sausage, pure pork, superior quality|368|27.7|2.1|27.6|||||
🌭|Rosette ou fuseau|Rosette dry sausage|392|24.2|4.9|30.7|||||
🌭|Saucisson sec de Lyon pur porc|Dry sausage, from Lyon, pure pork|255|12.8|0.8|22|||||
🌭|Saucisse sèche|Dry sausage, thin size|460|27.3|4|37.1|||||
🌭|Saucisson sec aux noix et/ou noisettes|Dry sausage with walnuts and/or hazelnuts|477|27.7|1.8|39.7|||||
🌭|Saucisson sec allégé en matière grasse|Dry sausage, reduced fat|286|34.6|1.6|15.7|||||
🌭|Chipolata cuite|Chipolata sausage, cooked|283|18.8|0.8|22.4|||||
🌭|Saucisse de Toulouse cuite|Toulouse sausage, cooked|279|18.8|1.3|22.1|||||
🌭|Chair à saucisse crue|Sausage meat, raw|323|14.7|0.6|29.1|||||
🌭|Chair à saucisse, pur porc, crue|Sausage meat, pure pork, raw|258|16.9|0|21.2|||||
🥩|Farce porc et boeuf crue|Sausage meat, pork and beef, raw|309|11.8|4.4|26.5|||||
🌭|Saucisse fumée à cuire|Smoked sausage, raw|336|15.6|0|30.4|||||
🌭|Saucisse de Morteau|Morteaux sausage|398|16|1.2|36.6|||||
🌭|Saucisse de Montbéliard, à cuire|Montbeliard sausage to cook|322|17.3|1.7|27.3|||||
🌭|Saucisse de Morteau bouillie/cuite à l'eau|Morteaux sausage, boiled/cooked in water|323|15.2|0|29.1|||||
🌭|Saucisse de Toulouse crue|Toulouse sausage, raw|321|13.3|0.6|29.5|||||
🌭|Chipolata crue|Chipolata sausage, raw|253|15.8|1|20.6|||||
🌭|Saucisse alsacienne fumée ou gendarme|Smoked Alsatian sausage or Landjäger|300|19|0|24.9|||||
🌭|Saucisse de volaille façon charcutière|Poultry sausage, delicatessen-style|239|15.6|1.1|19.1|||||
🌭|Saucisse de volaille type knack|Poultry sausage, knack-style|236|14|1.8|18.9|||||
🌭|Saucisse de Francfort|Frankfurter sausage|279|13.7|3.4|23.4|||||
🌭|Merguez crue|Merguez sausage, raw|301|13.8|1.1|26.8|||||
🌭|Merguez crue (aliment moyen)|Merguez sausage, raw (average)|381|12.8|0|36.3|||||
🌭|Merguez, pur boeuf, crue|Merguez sausage, pure beef, raw|436|11|0|43.5|||||
🌭|Merguez, boeuf et porc, crue|Merguez sausage, pork and beef, raw|415|11.5|0|41|||||
🌭|Merguez, boeuf, mouton et porc, crue|Merguez sausage, beef, mutton and pork, raw|358|14.6|0|33.3|||||
🌭|Merguez, boeuf et mouton, cuite|Merguez sausage, beef and mutton, cooked|283|19.8|1.8|21.8|||||
🌭|Merguez, boeuf et mouton, crue|Merguez sausage, beef and mutton, raw|315|14|2.8|27.6|||||
🌭|Saucisse de foie|Liver sausage|374|11.7|0.9|35.9|||||
🌭|Diot cru|Diot (sausage from Savoy), raw|342|18|0|30|||||
🌭|Saucisse de Strasbourg ou knack, à cuire|Strasbourg sausage, to cook|291|12.4|1.4|25.9|||||
🌭|Saucisse de Strasbourg ou knack, à teneur réduite en sel, à cuire|Strasbourg sausage, low salt, to cook|284|12|1.5|25.3|||||
🌭|Saucisse cocktail|Cocktail sausage|290|12.7|1.5|25.9|||||
🌭|Saucisse viennoise crue|Viennese sausage, pork and veal, raw|233|10.3|0|21.3|||||
🌭|Saucisse de jambon pur porc|Ham sausage, pure pork|236|15.7|4|17.5|||||
🌭|Saucisse de bière|Beer sausage|319|13|0|29.7|||||
🌭|Saucisse de langue à la pistache|Tongue sausage with pistachios|294|15.3|0|25.8|||||
🌭|Saucisse (aliment moyen)|Sausage (average)|286|17.4|1.2|23.4|||||
🍗|Confit de foie de porc|Preserved pork liver|320|15.4|1.3|28.1|||||
🍗|Confit de foie de volaille|Preserved poultry liver|361|13.7|6.2|31|||||
🧂|Pâté au poivre vert|Pâté with green pepper|358|10.1|1.4|34.6|||||
🥓|Pâté au jambon|Ham pâté|302|14.7|1|26.5|||||
🥓|Pâté ou terrine de campagne|Country-style pâté or terrine|323|15.5|1.5|28.2|||||
🥓|Pâté ou terrine de campagne, à teneur réduite en sel|Country-style pâté or terrine, low salt|324|13.8|4.2|27.9|||||
🥓|Pâté breton|Breton pâté|363|11|2.9|34|||||
🥓|Terrine de canard|Duck terrine|322|13.2|5.6|27.1|||||
🥓|Pâté de lapin|Rabbit pâté|286|14.7|1.7|24.5|||||
🥓|Terrine de lapin|Rabbit terrine|266|19|6.4|18|||||
🥓|Pâté de gibier|Game pâté|293|14.2|3.3|24.7|||||
🥓|Pâté ou terrine aux champignons (forestier)|Pâté with mushrooms|328|12.6|5.9|28.1|||||
🥓|Pâté de foie de porc, supérieur|Pork liver pâté, superior quality|358|13|6.5|31|||||
🥓|Pâté de foie de porc|Pork liver pâté|355|10.8|2.9|33.3|||||
🥓|Mousse de foie de porc supérieure ou crème de foie|Pork liver mousse, superior quality|324|11.1|10.9|26.1|||||
🥓|Mousse de foie de porc|Pork liver mousse|286|12|3.4|24.9|||||
🥓|Mousse de canard|Duck mousse|394|10.1|7.1|36.1|||||
🥓|Pâté de foie de volaille|Poultry liver pâté|316|13.7|1.2|28.3|||||
🥓|Pâté de foie d'oie|Goose liver pâté|459|11.4|4.7|43.8|||||
🥓|Pâté (aliment moyen)|Paté (average)|325|14.6|1.9|28.7|||||
🥓|Pâté en croûte|Pâté in crust|303|10|21.7|19.3|||||
🥓|Rillettes traditionnelles de porc|Rillettes of pork|391|13|3.7|36|||||
🥓|Rillettes pur porc|Rillettes, pure pork|413|16.7|0.1|38.3|||||
🥓|Rillettes supérieures de porc|Rillettes of pork, superior quality|402|15.5|0.2|37.7|||||
🥓|Rillettes de Tours (porc)|Rillettes from Tours|522|18|0.1|50|||||
🥓|Rillettes du Mans (porc)|Rillettes from Mans|420|15.6|4.8|37.6|||||
🥓|Rillettes pur oie|Rillettes, pure goose|417|14.7|0.1|39.8|||||
🥓|Rillettes de canard|Rillettes of duck|377|15.3|1|34.6|||||
🥓|Rillettes d'oie|Rillettes of goose|364|14.9|1|33.4|||||
🥓|Rillettes de poulet|Rillettes of poultry|340|16.4|0.5|30.3|||||
🍝|Quenelle de veau en sauce, appertisée|Veal quenelle, with sauce, canned|169|3.5|14.8|10.3|||||
🍝|Quenelle de volaille, à cuire|Poultry quenelle, raw|189|9.4|14.7|10.1|||||
🍝|Quenelle de volaille en sauce, appertisée|Poultry quenelle, with sauce, canned|138|3.5|10.3|8.9|||||
🍝|Quenelle de poisson en sauce, appertisée|Fish quenelle, with sauce, canned|135|3.8|10.5|8.5|||||
🍝|Quenelle de poisson, à cuire|Fish quenelle, raw|245|8.1|23.6|12.7|||||
🍝|Quenelle nature, à cuire|Quenelle, plain, raw|226|6.9|14.7|15.1|||||
🍗|Confit de canard, viande (cuisse), sans peau, appertisé, réchauffé|Duck confit (conserved in rendered fat), meat (leg) without skin, canned, reheated|195|32|0|7.4|||||
🍗|Confit de canard, appertisé|Duck confit (conserved in rendered fat), canned|273|25.7|0.1|18.8|||||
🍗|Canard, magret fumé|Duck breast fillet, smoked|362|18|0.5|32|||||
🥓|Foie gras, canard, entier, cuit|Foie gras, duck, whole, cooked|526|8.4|0|54.6|||||
🥓|Foie gras, canard, bloc, sans morceaux|Foie gras block, duck, without pieces|478|5.8|1.1|50|||||
🥓|Foie gras, canard, bloc, 30% de morceaux|Foie gras block, duck, 30% pieces|488|6.9|2.2|50.1|||||
🥓|Foie gras, canard, bloc, 50% de morceaux|Foie gras block, duck, 50% pieces|488|6.4|4.3|49.5|||||
🥓|Foie gras, canard, cru|Foie gras, duck, raw|600|5.9|1.4|63.4|||||
🥓|Foie gras, canard, bloc (aliment moyen)|Foie gras, duck, block (average)|488|6.9|2.2|50.1|||||
🥓|Galantine|Galantine|109|22|1.3|1.7|||||
🥩|Roulade de porc pistachée|Rolled escalope of pork with pistachio|287|15.3|3|23.5|||||
🥓|Jambon en croûte|Ham, in a pastry crust|236|14.4|17.8|11.8|||||
🧀|Fromage de tête|Head-cheese pâté or brawn|184|13.8|3.1|12.9|||||
🥩|Museau de boeuf|Ox muzzle|151|26.2|0|5.2|||||
🌭|Andouille|Chitterling sausage|211|18.4|0.3|15.1|||||
🌭|Andouille de Guéméné|Chitterling sausage from Guéméné|234|18|0|18|||||
🌭|Andouille, réchauffée à la poêle|Chitterling sausage, reheated in a frying pan|270|22.5|0|20|||||
🌭|Andouille de Vire|Chitterling sausage from Vire|238|19|0|18|||||
🌭|Andouillette, à cuire|Chitterling sausage, to cook|225|18.8|0.5|16.3|||||
🌭|Andouillette, grillée/poêlée|Chitterling sausage, grilled/pan-fried|301|24.5|0.5|22.3|||||
🌭|Andouillette de Troyes, à cuire|Chitterling sausage from Troyes, to cook|256|19.7|1|19|||||
🌭|Boudin noir, à cuire|Black pudding, to cook|297|12.2|0.3|27.1|||||
🌭|Boudin noir, grillé/poêlé|Black pudding, grilled/pan-fried|246|11.9|3.8|20.3|||||
🌭|Boudin, grillé/poêlé (aliment moyen)|Black or white pudding (blood sausage), grilled/pan-fried (average)|238|11.3|4.6|19.4|||||
🌭|Boudin antillais, à cuire|Caribbean blood sausage, to cook|231|11.5|9.2|16.5|||||
🌭|Boudin blanc, grillé/poêlé|White pudding, grilled/pan-fried|220|9.9|6.6|17.1|||||
🌭|Boudin blanc, à cuire|White pudding, to cook|244|10|3.6|21|||||
🌭|Boudin blanc truffé, à cuire|White pudding, truffled, to cook|247|10.6|9|18.4|||||
🥓|Lardon nature, cru|Lardoons, plain, raw|269|16.6|1|22.1|||||
🥓|Poitrine de porc en salaison, fumée, crue|Pork belly, cured, smoked, raw|303|15.6|0.8|26.1|||||
🥓|Bresaola|Bresaola|172|32.8|0.5|4.3|||||
🥓|Lardon nature, cuit|Lardoons, plain, cooked|324|23.8|2|24.5|||||
🥓|Corned-beef, appertisé|Corned-beef, canned|191|23.2|0.1|10.9|||||
🥓|Poitrine de porc en salaison, nature, crue|Pork belly, cured, plain, raw|288|15.7|0.8|24.7|||||
🥩|Oreille de porc demi-sel|Pig's ear, brined|228|22.5|0.6|15.1|||||
🥩|Pied de porc demi-sel|Pig's trotter, brined|137|11.6|0|10|||||
🥓|Poitrine de porc demi-sel|Pork belly, brined|270|16.8|1.3|22|||||
🥓|Lardon fumé, cru|Lardoons, smoked, raw|272|16.7|0.3|22.6|||||
🥓|Lardon, cru, à teneur réduite en sel|Lardoons, plain, low salt, raw|246|17.9|0.8|19|||||
🥓|Lardon fumé, cuit|Lardoons, smoked, cooked|277|14.7|4.8|22.1|||||
🥓|Viande des Grisons|Viande des Grisons or dried beef meat|207|38.9|0.6|5.5|||||
🍗|Haché de volaille|Poultry, minced meat|137|17.7|3.5|5.7|||||
🥩|Rôti de volaille en salaison, cuit|Poultry roast, brined, cooked|109|22|1.3|1.7|||||
🧂|Pavé au poivre (charcuterie)|Dry sausage, with pepper|374|23.5|1.5|30.3|||||
🌭|Chorizo|Spicy pork sausage with red pepper|425|23.5|1.2|36.1|||||
🌭|Chorizo supérieur, doux ou fort, type saucisse sèche|Spicy pork sausage with red pepper, dry|474|20.9|1.9|41.9|||||
🌭|Chorizo supérieur, doux ou fort, type charcuterie en tranches|Spicy pork sausage with red pepper, in slices|320|22.6|1.5|23.9|||||
🌭|Salami|Salami|457|17.7|2.6|41.8|||||
🌭|Salami pur porc|Salami, pure pork|446|17|0.8|41.5|||||
🌭|Salami type danois|Salami, Danish-style|455|14.5|2.4|43|||||
🌭|Saucisson à l'ail|Garlic sausage|276|15|0.6|23.6|||||
🌭|Saucisson pur porc cuit|Sausage, pure pork, cooked|322|13.8|1.3|29|||||
🌭|Saucisson brioché, cuit|Sausage in a brioche crust, cooked|303|14.7|20.9|17.4|||||
🌭|Cervelas|Saveloy or cervelat|278|11.9|1.6|24.8|||||
🌭|Cervelas obernois|Saveloy or cervelat, from Obernai Alsace|305|13|1|27.5|||||
🌭|Cervelas à l'ail, pur porc|Saveloy or cervelat with garlic, pure pork|297|12.5|0.2|27.4|||||
🥓|Mortadelle|Mortadella|310|15.2|0.7|27.4|||||
🥓|Mortadelle, pur porc|Mortadella, pure pork|310|14.8|4.5|25.8|||||
🥓|Mortadelle, porc et boeuf|Mortadella, pork and beef|304|16.4|2.5|25.4|||||
🥓|Mortadelle pistachée pur porc|Mortadella with pistachios, pure pork|317|14.4|0.4|28.2|||||
🌭|Saucisson de cheval type cervelas|Horse sausage, cervelas type|244|14.2|1.4|20|||||
🥓|Fines tranches végétales, préemballées|Plant-based ham, prepacked|242|29.7|4.1|11.1|||||
🥓|Spécialité végétale type pâté, préemballée|Plant-based pâté, prepacked|197|3.6|9.4|15.4|||||
🌭|Saucisse végétale au tofu (convient aux véganes ou végétaliens), préemballée|Plant-based sausage with tofu (vegan), prepacked|228|13.4|5.7|16.3|||||
🍝|Quenelle au tofu (ne convient pas aux véganes ou végétaliens), préemballée|Plant-based sausage with tofu (not vegan), prepacked|133|11|5|7.2|||||
🌭|Saucisse végétale au blé ou seitan, préemballé|Plant-based sausage with wheat or seitan, prepacked|250|27.1|7.5|10.5|||||
🥩|Haché à base de boeuf et soja, préemballé|Burger from beef and soybean, prepacked|214|15|2.5|14.6|||||
🌭|Saucisse de volaille type knack (contenant du soja), préemballée|Poultry sausage (with soybean), prepacked|208|12.1|2.7|15.8|||||
🐟|Mahi-mahi, chair, cuit|Mahimahi, flesh, cooked|109|23.7|1.5|0.9|||||
🐟|Saumon, cuit, sans précision (aliment moyen)|Salmon, cooked (average)|205|23.2|0.6|12.2|||||
🐟|Cabillaud, cuit, sans précision (aliment moyen)|Cod, cooked (average)|100|23.3|0|0.8|||||
🐟|Carrelet ou plie ou plie commune, cuit à la vapeur|European plaice, steamed|93|19|0|1.9|||||
🐟|Églefin, cuit à la vapeur|Haddock, steamed|89|20.9|0|0.6|||||
🐟|Hareng, frit|Atlantic herring, fried|201|23|0|12.1|||||
🐟|Hareng, grillé/poêlé|Atlantic herring, grilled/pan-fried without added fat|193|21.6|1|11.4|||||
🐟|Lieu noir, cuit|Saithe, cooked|99.7|23.1|1|0.8|||||
🐟|Limande-sole, cuite à la vapeur|Lemon sole, steamed|97.7|17.4|1.9|2.3|||||
🐟|Maquereau, rôti/cuit au four|Mackerel, roasted/baked|228|21.5|0|15.8|||||
🐟|Maquereau, frit|Mackerel, fried|186|23.6|0|10.2|||||
🐟|Merlan, frit|Whiting, fried|127|23.1|0.6|3.6|||||
🐟|Merlan, cuit à la vapeur|Whiting, steamed|98.3|23|0|0.7|||||
🐟|Cabillaud, rôti/cuit au four|Cod, roasted/baked|94.6|22.3|0|0.6|||||
🐟|Morue, salée, bouillie/cuite à l'eau|Cod, salted, boiled/cooked in water|113|26|0|1|||||
🐟|Cabillaud, cuit à la vapeur|Cod, steamed|106|24.5|0|0.9|||||
🐟|Mulet, rôti/cuit au four|Mullet, roasted/baked|143|24.8|0|4.9|||||
🐟|Raie, rôtie/cuite au four|Ray, roasted/baked|96.3|23|0|0.5|||||
🐟|Roussette ou petite roussette ou saumonette, cuite|Nursehound or lesser spotted dogfish, cooked|104|25.4|0|0.3|||||
🐟|Saumon, cuit à la vapeur|Salmon, steamed|199|23|0.9|11.5|||||
🐟|Thon, rôti/cuit au four|Tuna, roasted/baked|136|29.9|0|1.8|||||
🐟|Sole, cuite à la vapeur|Common sole, steamed|94.6|20.3|0|1.5|||||
🐟|Sole, rôtie/cuite au four|Common sole, roasted/baked|78.2|15.7|0|1.7|||||
🐟|Sole, bouillie/cuite à l'eau|Common sole, boiled/cooked in water|69|15|0|1|||||
🐟|Sole, frite|Common sole, fried|72.2|15.8|0|1|||||
🐟|Raie, cuite au court-bouillon|Ray, cooked in an aromatic stock|97.8|23.2|0|0.6|||||
🐟|Lotte ou baudroie, grillée/poêlée|Anglerfish, grilled/pan-fried without added fat|98.2|23|0|0.7|||||
🐟|Espadon, rôti/cuit au four|Swordfish, roasted/baked|266|28.7|0|16.9|||||
🐟|Turbot, rôti/cuit au four|Turbot, roasted/baked|121|21.3|0.8|3.6|||||
🐟|Merlu, cuit à l'étouffée|European hake, braised|112|21.2|0|3|||||
🐟|Églefin, grillé/poêlé|Haddock, grilled/pan-fried without added fat|84.9|20|0|0.6|||||
🐟|Sardine, grillée/poêlée|European pilchard or sardine, grilled/pan-fried without added fat|194|25.1|0|10.4|||||
🐟|Vivaneau, cuit|Snapper, cooked|121|26.3|0|1.7|||||
🐟|Rascasse ou rascasse de profondeur, cuite à la vapeur|Spiny scorpionfish, steamed|126|24.6|0|3.1|||||
🐟|Lieu jaune ou colin, cuit|Pollock, cooked|97.8|24.4|0|0.5|||||
🐟|Saumon, élevage, cuit au micro-onde|Salmon, microwaved, farmed|200|24.2|0|11.4|||||
🐟|Saumon, élevage, bouilli/cuit à l'eau|Salmon, boiled/cooked in water, farmed|193|25|0|10.3|||||
🐟|Dorade grise ou daurade grise ou griset, rôtie/cuite au four|Black seabream, roasted/baked|127|22.9|1.4|3.3|||||
🐟|Saumon, grillé/poêlé|Salmon, grilled/pan-fried without added fat|223|25.5|0|13.5|||||
🐟|Saumon, élevage, rôti/cuit au four|Salmon, farmed, roasted/baked|214|22.1|1|13.5|||||
🐟|Julienne ou lingue, cuite|Ling, cooked|98|24.5|0|0|||||
🐟|Flétan du Groënland ou flétan noir ou flétan commun, cuit à la vapeur|Greenland halibut, steamed|179|17.3|1.3|11.6|||||
🐟|Sole, grillée/poêlée|Common sole, grilled/pan-fried without added fat|94.4|23.6|0|0.5|||||
🐟|Truite saumonée, sautée/poêlée|Salmon trout, sautéed/pan-fried without added fat|146|22|0|6.4|||||
🐟|Anguille, cuite (aliment moyen)|Eel, cooked (average)|213|22.1|0|13.8|||||
🐟|Anguille, rôtie/cuite au four|Eel, roasted/baked|229|23.6|0|15|||||
🐟|Anguille, bouillie/cuite à l'eau|Eel, boiled/cooked in water|197|20.5|0|12.7|||||
🐟|Brochet, rôti/cuit au four|Northern pike, roasted/baked|100|23.1|0|0.9|||||
🐟|Carpe, rôtie/cuite au four|Carp, roasted/baked|151|21.6|0|7.2|||||
🐟|Perche ou perche européenne, rôtie/cuite au four|European perch, roasted/baked|119|22.1|0|3.4|||||
🐟|Truite, rôtie/cuite au four|Trout, roasted/baked|183|26.6|0|8.5|||||
🐟|Truite ou truite fario, cuite à la vapeur|Trout, steamed|99.4|19|0|2.6|||||
🐟|Truite arc en ciel, élevage, rôtie/cuite au four|Rainbow trout, farmed, roasted/baked|143|21.5|0|6.3|||||
🐟|Truite arc en ciel, élevage, cuite à la vapeur|Rainbow trout, farmed, steamed|117|20|0|4.1|||||
🐟|Pangas, poisson-chat, machoiron, cuit|Pangasius, filets, cooked|79|17.5|0|1|||||
🐟|Bar commun ou loup, rôti/cuit au four|European bass, roasted/baked|151|22.2|1|6.5|||||
🐟|Dorade royale ou daurade ou vraie daurade, rôtie/cuite au four|Gilthead seabream, roasted/baked|148|23.6|0|5.9|||||
🐟|Mahi-mahi, chair, cru|Mahimahi, flesh, raw|84.9|18.5|1.1|0.7|||||
🐟|Bar rayé ou bar d'Amérique, cru|American bass, raw|113|20.3|0|3.6|||||
🐟|Lieu ou colin d'Alaska, cru|Alaska pollock, raw|72.6|16.3|0.5|0.6|||||
🐟|Flétan de l'Atlantique ou flétan, cru|Atlantic halibut, raw|96.5|21.2|0|1.3|||||
🐟|Hareng, cru|Atlantic herring, raw|176|17.7|0|11.7|||||
🐟|Lotte ou baudroie, crue|Anglerfish, raw|67|15.1|0|0.7|||||
🐟|Saumon, élevage, cru|Salmon, raw, farmed|193|20.5|0|12.4|||||
🐟|Turbot, sauvage, cru|Turbot, wild, raw|91.5|17.2|0|2.5|||||
🐟|Cabillaud, cru|Cod, raw|77.4|18.1|0|0.6|||||
🐟|Merlu, cru|European hake, raw|82.6|17.6|0|1.4|||||
🐟|Lieu noir, surgelé, cru|Saithe, frozen, raw|82.4|19.8|0|0.4|||||
🐟|Merlu, filet, surgelé, cru|Hake, fillet, frozen, raw|88.8|15.1|1.7|2.4|||||
🐟|Maquereau, cru|Mackerel, raw|198|18.1|0.9|13.5|||||
🐟|Raie, crue|Ray, raw|91.9|21.4|0.5|0.5|||||
🐟|Thon, cru|Tuna, raw|155|24|2.7|5.4|||||
🐟|Carrelet ou plie ou plie commune, cru|European plaice, raw|88.6|20|0|0.9|||||
🐟|Limande, crue|Common dab, raw|80.8|18.3|0|0.8|||||
🐟|Sole, crue|Common sole, raw|77.3|18|0|0.6|||||
🐟|Rascasse ou rascasse de profondeur, crue|Spiny scorpionfish, raw|87.6|18.9|0|1.3|||||
🐟|Thon albacore, cru|Yellowfin tuna, raw|112|25|1|0.9|||||
🐟|Sardine, crue|European pilchard or sardine, raw|160|19.5|0|9.2|||||
🐟|Thon listao ou bonite à ventre rayé, cru|Skipjack tuna, raw|97.1|22|0|1|||||
🐟|Thon rouge, cru|Atlantic bluefin tuna, raw|157|23.3|0.6|6.8|||||
🐟|Bar commun ou loup, cru|European bass, raw|86.1|19.1|0.9|0.7|||||
🐟|Roussette ou petite roussette ou saumonette, crue|Nursehound or lesser spotted dogfish, raw|97.8|23.3|0|0.5|||||
🐟|Loup de l'Atlantique, cru|Atlantic bass, raw|89.9|16.6|0|2.6|||||
🐟|Thon germon ou thon blanc, cru|Albacore, raw|121|27.2|0|1.4|||||
🐟|Anchois, cru|Anchovy, raw|129|18.6|0|6.1|||||
🐟|Dorade royale ou daurade ou vraie daurade, sauvage, crue|Gilthead seabream, wild, raw|95.6|18.1|0.6|2.3|||||
🐟|Espadon, cru|Swordfish, raw|134|18.9|1|6|||||
🐟|Éperlan, cru|Pond smelt, raw|85.4|17.5|0|1.7|||||
🐟|Cardine franche, crue|Megrim, raw|93.4|19.9|0|1.5|||||
🐟|Rouget-barbet de roche, cru|Surmullet or red mullet, raw|158|18.4|0|9.4|||||
🐟|Dorade royale ou daurade ou vraie daurade, élevage, crue|Gilthead seabream, raw, farmed|129|20.9|0|5.1|||||
🐟|Mulet, cru|Mullet, raw|118|20.1|1.4|3.6|||||
🐟|Truite de mer, crue|Sea trout, raw|114|19.6|0.8|3.6|||||
🐟|Merlan, cru|Whiting, raw|79.2|18.8|0|0.5|||||
🐟|Dorade grise ou daurade grise, ou griset, crue|Black seabream, raw|129|20.5|0|5.3|||||
🐟|Bogue, crue|Bogue, raw|92.1|17.9|0.5|2|||||
🐟|Bonite ou bonite à dos rayé, crue|Bonito, raw|161|22.3|0|8|||||
🐟|Maquereau espagnol ou maquereau blanc ou billard, cru|Atlantic chub mackerel, raw|135|22.1|0|5.2|||||
🐟|Denté ou denté commun, cru|Common dentex, raw|102|17|0.7|3.5|||||
🧀|Saint-Pierre, cru|John dory, raw|86.7|19.9|0|0.8|||||
🐟|Grondin, cru|Red gurnard, raw|108|19|3.4|2|||||
🐟|Corb, cru|Brown meagre, raw|87.2|20|0|0.8|||||
🐟|Capelan, cru|Capelin, raw|90|18.7|0|1.7|||||
🐟|Dorade rose ou daurade rose ou pageot rose, crue|Blackspot seabream, raw|102|21|0|2|||||
🐟|Rouget-barbet de roche, vapeur|Surmullet or red mullet, steamed|143|24.1|0|5.2|||||
🐟|Saupe, crue|Salema, raw|96.5|18|0.5|2.5|||||
🐟|Chinchard, cru|Horse mackerel, raw|116|19|0|4.4|||||
🐟|Églefin, cru|Haddock, raw|76.2|17.3|1|0.3|||||
🐟|Cabillaud ou morue du Pacifique, cru|Pacific cod, raw|64.8|15.3|0|0.4|||||
🐟|Congre ou congre commun, cru|Conger, raw|127|18.3|3.1|4.6|||||
🐟|Grenadier (de roche), cru|Roundnose grenadier, raw|68.9|15.4|0|0.8|||||
🐟|Lieu jaune ou colin, cru|Pollack, raw|75.5|17.7|0|0.5|||||
🐟|Julienne ou lingue, crue|Ling, raw|80.8|19.2|0|0.4|||||
🐟|Tacaud, cru|Pouting, raw|81.3|19.7|0|0.3|||||
🐟|Lieu noir, cru|Saithe, raw|82.5|18.8|0|0.8|||||
🐟|Limande-sole, crue|Lemon sole, raw|80.6|17|0|1.4|||||
🥩|Foie de morue, cru|Cod liver, raw|623|5|1|66.6|||||
🐟|Vivaneau, cru|Snapper, raw|94.1|20.5|0|1.3|||||
🐟|Sabre, cru|Largehead hairtail, raw|125|18|0|5.9|||||
🐟|Flétan du Groënland ou flétan noir ou flétan commun, cru|Greenland halibut, raw|168|13.5|0|12.7|||||
🐟|Carangue, cru|Crevalle jack, raw|104|19.9|0|2.7|||||
🐟|Coulirou, cru|Bigeye scad, raw|70.9|17.5|0|0.1|||||
🐟|Saumon, sauvage, cru|Salmon, wild, raw|166|21|0|9.2|||||
🐟|Requin, cru|Shark, raw|115|20.8|1.3|2.9|||||
🐟|Orphie commune, crue|Garfish, raw|145|20|3.1|5.9|||||
🐟|Lompe, crue|Lump fish, raw|168|10|0|14.2|||||
🐟|Brème, cru|Freshwater bream, raw|108|16.9|1|4|||||
🥩|Omble chevalier, cru|Arctic char, raw|103|19.8|0|2.7|||||
🐟|Loup tacheté, cru|Spotted wolffish, raw|108|16.3|0|4.8|||||
🐟|Sprat, cru|European sprat, raw|189|19.8|0.6|11.9|||||
🐟|Turbot, cru|Turbot, raw|85.5|17.9|0|1.6|||||
🐟|Corégone lavaret ou lavaret, cru|European whitefish, raw|115|20.5|0|3.7|||||
🐟|Mérou, cru|Grouper, raw|85.2|18.6|0.7|0.9|||||
🧀|Lingue bleue, crue|Blue ling, raw|79.6|18.9|0|0.4|||||
🐟|Sole tropicale ou sole-langue, crue|Tonguesole, raw|70.3|15.7|0.5|0.6|||||
🐟|Turbot, élevage, cru|Turbot, farmed, raw|109|18.3|0|3.9|||||
🐟|Bar commun ou loup (Méditerranée), sauvage, cru|Mediterranean bass, raw, wild|97.9|20.1|0|1.9|||||
🐟|Bar commun ou loup (Méditerranée), élevage, cru|Mediterranean bass, raw, farmed|124|21.4|0|4.2|||||
🐟|Baudroie rousse ou Lotte, crue|Anglerfish (Lophius budegassa), raw|70.2|16.7|0|0.4|||||
🐟|Sébaste du nord ou grand sébaste, ou dorade sébaste, ou daurade sébaste, crue|Golden redfish, raw|89.5|18.8|0|1.6|||||
🐟|Hoki, tout lieu de pêche, cru|Grenadier, from any fishing spot, raw|92.3|17.8|0|2.4|||||
🐟|Hoki de Nouvelle-Zélande, cru|Blue grenadier, raw|75.5|15.6|0|1.5|||||
🐟|Grondin perlon, cru|Tub gurnard, raw|97.4|20.3|0|1.8|||||
🐟|Saumon argenté du Pacifique (coho), cru|Coho salmon, raw|147|21.4|0|6.8|||||
🐟|Merlu blanc du Cap, surgelé, cru|Shallow-water Cape hake, frozen, raw|78|16.1|0|1.5|||||
🐟|Chinchard maigre, cru|Horse mackerel, lean (spring, summer), raw|96.7|18.7|0|2.4|||||
🐟|Chinchard gras, cru|Horse mackerel, oily (autumn, winter), raw|147|19.6|0|7.7|||||
🐟|Hareng maigre, cru|Atlantic herring, lean, raw|111|18.3|0|4.2|||||
🐟|Hareng gras, cru|Atlantic herring, oily, raw|175|18.7|0.8|10.8|||||
🫛|Joëls (petits poissons entiers) pour friture, crus|Big-scale sand smelt (whole small fish), to fry, raw|88.9|17.5|0|2.1|||||
🐟|Empereur, filet, sans peau, cru|Blue shark, fillet, without skin, raw|73.5|15|0|1.5|||||
🐟|Rouget-barbet, filet avec peau, surgelé, cru (Thaïlande,Vietnam, Sénégal…)|Surmullet or red mullet, fillet with skin, frozen, raw (from Thailand or Senegal)|96.7|16.3|0|3.5|||||
🐟|Carpe, élevage, crue|Carp, raw, farmed|114|17.7|0|4.8|||||
🐟|Truite ou truite fario, élevage, crue|Trout, raw, farmed|133|19.3|0|6.2|||||
🐟|Truite arc en ciel, élevage, crue|Rainbow trout, raw, farmed|132|19|0|6.2|||||
🐟|Perche ou perche européenne, crue|European perch, raw|84.6|17.9|0.6|1.2|||||
🐟|Brochet, cru|Northern pike, raw|87.7|18.8|1|0.9|||||
🐟|Esturgeon d’Europe occidentale, cru|Sturgeon, raw|127|17.7|0.9|5.8|||||
🐟|Anguille, crue|Eel, raw|240|16.1|2.1|18.6|||||
🐟|Pangas, poisson-chat, machoiron, cru|Brown bullhead, raw|65.2|13.5|0|1.3|||||
🐟|Tilapia, cru|Tilapia, raw|91.6|18.1|0|2.1|||||
🐟|Truite saumonée, crue|Salmon trout, raw|143|19.2|0|7.4|||||
🐟|Lotte de rivière, crue|Burbot, raw|77|17.8|0|0.7|||||
🐟|Sandre, cru|Pike-perch, raw|87.2|18.3|1.1|1.1|||||
🐟|Perche du Nil, crue|Nile perch, raw|82.4|19.1|0|0.7|||||
🦪|Bigorneau, cuit|Winkle, cooked|109|16.3|3|3.5|||||
🧀|Coquille Saint-Jacques, noix et corail, cuite|Scallop, with coral, cooked|110|20.2|3.2|1.8|||||
🦐|Crevette grise, cuite|Grey shrimp, boiled|89.4|19.4|0.5|1.1|||||
🦐|Crevette, cuite|Shrimp or prawn, boiled|91.3|20.5|0.2|0.8|||||
🦞|Homard, bouilli/cuit à l'eau|Lobster, boiled/cooked in water|90.9|19.6|0.1|1.3|||||
🦪|Moule, bouillie/cuite à l'eau|Mussel, boiled/cooked in water|108|17.2|5.1|2.1|||||
🦪|Bulot ou buccin, cuit|Whelk, cooked|97.7|20.7|2.7|0.5|||||
🦞|Langouste, bouillie/cuite à l'eau|Spiny lobster, boiled/cooked in water|106|21.8|1.3|1.5|||||
🦀|Crabe ou tourteau, bouilli/cuit à l'eau|Crab, boiled/cooked in water|124|19.5|1.8|4.3|||||
🦪|Clam, praire ou palourde, bouilli/cuit à l'eau|Clam, boiled/cooked in water|99.2|16.2|5.3|1.5|||||
🦪|Écrevisse, cuite|Crayfish, cooked|73.5|16.3|0.6|0.7|||||
🦐|Crevette bouquet, sauvage, cuite|Prawn, 'bouquet', wild, boiled|103|22.8|0|1.3|||||
🦪|Coque, cuite|Cockle, cooked|86.9|13.6|5.6|1.1|||||
🦑|Calmar ou calamar ou encornet, bouilli/cuit à l'eau|Squid, boiled/cooked in water|149|32.5|1.6|1.4|||||
🦪|Fruits de mer (aliment moyen)|Crustacean or mollusc (average)|103|19.5|2.5|1.7|||||
🦞|Langoustine, bouillie/cuite à l'eau|Norway lobster, boiled/cooked in water|92.6|20.9|0|1|||||
🦀|Araignée de mer, bouillie/cuite à l'eau|Spinous spider crab, boiled/cooked in water|108|18.3|0.2|3.8|||||
🦐|Crevette blanche ou crevette tropicale (rose), élevage, cuite|White shrimp or tropical shrimp (rose), boiled|97.5|22.1|0.1|0.9|||||
🦐|Crevette tropicale (tigrée), élevage, cuite|Tropical tiger prawn, boiled|101|22.6|0.8|0.8|||||
🦐|Crevette tropicale (rose), cuite (Penaeus brasiliensis)|Pinkspotted shrimp, boiled|117|26.6|0|1.2|||||
🐙|Poulpe, cuit|Octopus, common, cooked|156|29.8|4.4|2.1|||||
🦪|Fruits de mer, mélange ou cocktail, surgelés, cuits|Seafood, cooked, frozen|79.5|13.5|2.8|1.6|||||
🦑|Calmar ou calamar ou encornet, frit ou poêlé avec matière grasse|Squid, fried or pan-fried, with fat|173|17.9|8.4|7.5|||||
🦐|Crevettes, décortiquées, cuites, réfrigérées, préemballées|Shrimp or prawn, peeled, boiled, refrigerated, prepacked|92.5|18.3|2.6|1|||||
🦪|Ecrevisses, décortiquées, cuites, réfrigérées, préemballées|Crayfish, peeled, cooked, refrigerated, prepacked|82.7|18.6|0.1|0.9|||||
🦐|Crevettes grises, décortiquées, cuites, réfrigérées, préemballées|Grey shrimp, peeled, boiled, refrigerated, prepacked|91.7|20.7|0.1|1|||||
🐌|Escargot, cuit|Snail, without added fat, cooked|84.7|16.6|1.4|1.4|||||
🦐|Crevette sauvage, cuite|Shrimp or prawn, wild, boiled|97.3|22|0|1|||||
🦐|Crevette, élevage, cuite (aliment moyen)|Shrimp or prawn, farmed, boiled (average)|100|22.5|0.6|0.8|||||
🐸|Grenouille, cuisse, grillée/poêlée|Frog, leg, grilled/pan-fried without added fat|95.7|21.9|0|0.9|||||
🦑|Calmar ou calamar ou encornet, cru|Squid, raw|77|14.4|2.2|1.2|||||
🧀|Coquille Saint-Jacques, noix et corail, crue|Scallop, with coral, raw|83|17|0.8|1.3|||||
🐌|Escargot, cru|Snail, raw|77.9|16.1|1.3|0.9|||||
🦞|Homard, cru|Lobster, raw|85.5|17.9|0.9|1.1|||||
🦪|Huître, sans précision, crue|Oyster, raw|67.2|8.6|3.9|1.9|||||
🦪|Moule commune, crue|Mussel, common, raw|71.8|11.2|2.7|1.8|||||
🦞|Langouste, crue|Spiny lobster, raw|86.9|17.7|1.1|1.3|||||
🦑|Seiche, crue|Cuttlefish, raw|76.3|16.2|0.5|1.1|||||
🦪|Clam, praire ou palourde, cru|Clam, raw|80.5|11.5|2.7|2.6|||||
🐙|Poulpe, cru|Octopus, common, raw|60.1|12.9|1|0.5|||||
🦪|Bulot ou buccin, cru|Whelk, raw|131|23.8|7.6|0.6|||||
🦐|Crevette, crue|Shrimp or prawn, raw|99|19.7|3.2|0.8|||||
🦞|Langoustine, crue|Norway lobster, raw|89.8|19.1|1.5|0.8|||||
🦪|Moule de Méditerranée, crue|Mediterranean mussel, raw|68.7|10.7|2.8|1.7|||||
🦪|Écrevisse, crue|Crayfish, raw|68.3|14.8|0.8|0.6|||||
🦪|Huître creuse, crue|Pacific oyster, raw|67.2|8.6|3.9|1.9|||||
🦪|Huître plate, crue|European oyster, raw|53.5|10.2|1.2|0.9|||||
🦐|Crevette, surgelée, crue|Shrimp or prawn, frozen, raw|105|23.4|0.7|0.9|||||
🦀|Crabe, cru|Crab, raw|104|19.5|0|2.9|||||
🦪|Ormeau, cru|Abalone or ormer or sea ear, raw|99.6|14.4|8.7|0.8|||||
🧀|Coquille Saint-Jacques, noix, crue|Scallop, without coral, raw|83.6|17.9|1.1|0.8|||||
🦪|Pecten d'Amérique ou peigne du Canada, noix, crue|American or Canadian sea scallop, without coral, raw|81.3|17.3|1.8|0.5|||||
🦪|Pétoncle ou peigne du Pérou, noix, crue|Peru sea scallop, without coral, raw|88.7|17.5|3.1|0.7|||||
🐸|Grenouille, cuisse, crue|Frog, leg, raw|70|16.2|0.7|0.3|||||
🥓|Rillettes de crabe, préemballées|Rillettes, crab, prepacked|210|9.2|4.6|16.6|||||
🥓|Rillettes de poisson, préemballées|Rillette, fish, prepacked|242|13.9|0|20.7|||||
🥓|Rillettes de saumon, préemballées|Rillettes, salmon, prepacked|242|12.9|2.8|19.6|||||
🥓|Rillettes de thon, préemballées|Rillettes, tuna, prepacked|235|13.6|1.9|18.8|||||
🥓|Rillettes de maquereau, préemballées|Rillettes, mackerel, prepacked|246|11|1|22|||||
🐟|Tarama, au saumon fumé, préemballé|Taramasalata, with smoked salmon, prepacked|501|7.7|4.7|50|||||
🥓|Terrine de poisson, préemballée|Fish terrine, prepacked|205|9|4.2|16.7|||||
🥓|Terrine de fruits de mer (par ex. de Saint-Jacques), avec ou sans poisson, préemballée|Seafood terrine, with or without fish, prepacked|190|9.1|7.9|13.3|||||
🐟|Tarama, aux oeufs de cabillaud, préemballé|Taramasalata, with cod eggs, prepacked|518|6.1|4|53|||||
🦑|Calmar ou calamar ou encornet, à la romaine (beignet), préemballé|Squid fritter, Roman-style, prepacked|229|8.7|26.7|9.5|||||
🦀|Crabe, miettes et ou pattes décortiquées, appertisé, égoutté|Flaked crab and/or decorticated crab leg, canned, drained|97.8|18.1|4.2|1|||||
🦞|Langoustine, panée, frite|Norway lobster or scampi, breaded, fried|282|10.9|29|13.6|||||
🍩|Beignet de crevette|Shrimp fritters|260|6.5|35.5|10|||||
🦪|Moules, au naturel, appertisées, égouttées|Mussel, canned in brine, drained|97.6|16.1|2.6|2.1|||||
🐌|Escargot en sauce au beurre persillé, préemballé, cuit|Snail in parsley butter, prepacked, cooked|275|12.9|1.8|23.7|||||
🦪|Moules à la sauce catalane ou escabèche (tomate), appertisée, égouttée|Mussels, in Catalan-style sauce or marinade (tomatoes), canned, drained|75.4|9.6|4.9|1.6|||||
🐟|Accra de poisson, préemballé|Caribbean-style fish fritters, fish acras, prepacked|275|12.4|15.1|17.6|||||
🐟|Carpaccio de saumon avec marinade, fait maison|Salmon carpaccio, with marinade, home-made|238|16.9|0.2|18.8|||||
🐟|Saumon fumé, aux cinq baies|Salmon, smoked, with spices|199|22.6|1.4|11.4|||||
🐟|Saumon fumé, à l'aneth et au citron|Salmon, smoked, marinated with dill and lemon|201|21.2|0.4|12.8|||||
🐟|Maquereau, filet grillé, appertisé, en sauce, égoutté|Mackerel, grilled filet, canned in sauce, drained|259|18.8|1|19.7|||||
🐟|Hareng fumé, doux|Atlantic herring, smoked|163|18.1|0.4|9.9|||||
🐟|Anchois, filets, roulés aux câpres, salés, à l'huile, semi-conserve, égouttés|Anchovy, fillets, rolled with capers, salted, in oil, semi-preserved, drained|195|22.9|1.6|10.6|||||
🐟|Anchois, filets, marinés à l'huile, semi-conserve, égouttés|Anchovy, fillets, marinated in oil, semi-preserved, drained|167|20.6|0.5|9.1|||||
🐟|Carrelet ou plie ou plie commune, pané, frit|European plaice, breaded, fried|271|14.3|15.2|16.8|||||
🥚|Oeufs de lompe ou oeufs de lump, semi-conserve|Lump roe, semi-preserved|77.8|10.4|1|3.5|||||
🐟|Caviar, semi-conserve|Caviar, semi-preserved|254|25|0|17.1|||||
🐟|Hareng mariné ou rollmops, préemballé|Atlantic herring, marinated, or rollmops, prepacked|189|13.7|1.9|13.8|||||
🐟|Hareng fumé, au naturel|Atlantic herring, smoked, canned in brine|167|16.5|0.5|11|||||
🐟|Limande-sole, panée, frite|Lemon sole, breaded, fried|206|16.7|11.9|10.2|||||
🐟|Pilchard, sauce tomate, appertisé, égoutté|Pilchard, in tomato sauce, canned, drained|157|13|1.5|11|||||
🍗|Nuggets ou croquette panée de poisson, préemballé|Fish nuggets, breaded croquette, prepacked|255|13.2|18.4|13.7|||||
🐟|Poisson pané, surgelé, cru|Fish, breaded, frozen, raw|163|11|15.6|6.1|||||
🐟|Poisson pané, frit|Fish, breaded, fried, prepacked|194|11.9|13.5|10|||||
🐟|Sardine, à l'huile, appertisée, égouttée|European pilchard or sardine, in oil, canned, drained|217|23.3|0.3|13.7|||||
🐟|Sardine, sauce tomate, appertisée, égouttée|European pilchard or sardine, in tomato sauce, canned, drained|194|20.2|1.8|11.6|||||
🐟|Thon, au naturel, appertisé, égoutté|Tuna, canned in brine, drained|143|26.8|0|3.9|||||
🐟|Sardine, à l'huile d'olive, appertisée, égouttée|European pilchard or sardine, in olive oil, canned, drained|224|23.3|0.1|14.5|||||
🦀|Surimi, bâtonnets, tranche ou râpé saveur crabe|Surimi, on sticks, in slices or grated, crab flavour|117|7.5|11.8|4.3|||||
🥚|Oeufs de cabillaud, fumés, semi-conserve|Cod roe, smoked, semi-preserved|154|29|0.1|4.2|||||
🐟|Thon germon ou thon blanc, cuit à la vapeur sous pression|Albacore, steamed under pressure|165|30|0|5.1|||||
🐟|Maquereau, filet sauce tomate, appertisé, égoutté|Mackerel, fillet, in tomato sauce, canned, drained|240|17.7|5.5|16.3|||||
🐟|Maquereau, fumé|Mackerel, smoked|289|19.8|0.9|22.9|||||
🐟|Haddock (fumé) ou églefin fumé|Haddock, smoked|97|22.6|0|0.7|||||
🐟|Maquereau, filet sauce moutarde, appertisé, égoutté|Mackerel, fillet, in mustard sauce, canned, drained|218|20.8|1.5|14.2|||||
🐟|Maquereau, filet au vin blanc, appertisé, égoutté|Mackerel, fillet in white wine, canned, drained|202|17.8|1|14.1|||||
🐟|Morue, salée, sèche|Cod, salted, dried|210|47.6|1.1|1.7|||||
🐟|Saumon, appertisé, égoutté|Salmon, canned, drained|144|21|4.9|4.5|||||
🐟|Maquereau, filet (grillé ou non), au naturel, appertisé, égoutté|Mackerel, fillet (grilled or not grilled), canned in brine, drained|221|18.8|0|16.2|||||
🐟|Merlan, pané|Whiting, breaded|190|12.6|13|9.6|||||
🥩|Foie de morue, appertisé, égoutté|Cod liver, canned, drained|433|7.2|1|44.4|||||
🥚|Oeufs de truite, semi-conserve|Trout roe, canned|209|26.3|4|9.5|||||
🐟|Lieu ou colin d'Alaska, fumé|Alaska pollock, smoked|81.3|18.3|0|0.9|||||
🐟|Anchois, filets, salés, à l'huile, semi-conserve, égouttés|Anchovy, fillets, salted, in oil, semi-preserved, drained|199|24.9|0|11|||||
🐟|Thon germon ou thon blanc, à l'huile d'olive, appertisé, égoutté|Albacore, in olive oil, canned, drained|192|31.3|1|7|||||
🐟|Thon à l'huile de tournesol, entier, appertisé, égoutté|Tuna, whole slice, in sunflower oil, canned, drained|206|23.3|0.8|12.2|||||
🐟|Thon albacore, au naturel, appertisé, égoutté|Yellowfin tuna, canned in brine, drained|127|24.8|3.7|1.5|||||
🐟|Maquereau, mariné|Mackerel, marinated|185|16.3|0|13.3|||||
🐟|Sardine, filets sans arêtes à l'huile d'olive, appertisés, égouttés|European pilchard or sardine, fillets without fishbone, in olive oil, canned, drained|202|23.2|1.2|11.6|||||
🐟|Hareng fumé, à l'huile|Atlantic herring, smoked, in oil|168|15.1|2|11|||||
🦀|Surimi, fourré au fromage frais|Surimi, filled with fresh cheese|148|6.6|9.2|9.3|||||
🐟|Thon à la tomate, miettes, appertisées, égouttées|Tuna, flaked, in tomato sauce, canned, drained|140|13|4.3|7.7|||||
🐟|Thon, à la catalane ou à l'escabèche (sauce tomate), appertisé|Tuna, in Catalan-style or tomato sauce, canned|149|12|6|8.6|||||
🐟|Thon à l'huile de tournesol, miettes, appertisées, égouttées|Tuna, flaked, in sunflower oil, canned, drained|227|23.4|0|14.8|||||
🥚|Oeufs de saumon du Pacifique, semi-conserve|Salmon roe, semi-preserved|240|30.8|5.2|10.5|||||
🐟|Anchois, filets, marinés à l'orientale (huile, piments…), semi-conserve, égouttés|Anchovy, fillets, marinated in oriental style (oil,chili pepper…), semi-preserved, drained|165|19.6|0.5|9.2|||||
🐟|Anchois, filets, salés, à l'huile de tournesol, semi-conserve, égouttés|Anchovy, fillets, salted, in sunflower oil, semi-preserved, drained|211|24.5|0.5|12.3|||||
🐟|Anchois, filets, salés, à l'huile d'olive, semi-conserve, égouttés|Anchovy, fillets, salted, in olive oil, semi-preserved, drained|197|25|1.4|9.9|||||
🐟|Saumon, sauvage, fumé|Salmon, wild, smoked|121|23.6|0|2.9|||||
🐟|Saumon, élevage, fumé|Salmon, smoked, farmed|188|22.1|0.1|11|||||
🐟|Sardine, à l'huile de tournesol, appertisée, égouttée|European pilchard or sardine, in sunflower oil, canned, drained|219|23.5|0.3|13.8|||||
🐟|Sardine, à l'huile d'arachide, appertisée, égouttée|European pilchard or sardine, in peanut oil, canned, drained|223|21.2|1.1|14.9|||||
🐟|Anchois, filets, marinés, semi-conserve, égouttés (aliment moyen)|Anchovy, marinated, semi-preserved, drained (average)|186|20.3|0.5|11.3|||||
🐟|Truite, élevage, fumée|Trout, smoked, farmed|171|22.3|3.2|7.7|||||
🥚|Oeuf, blanc (blanc d'oeuf), cuit|Egg white, cooked|47.3|10.3|1.1|0.2|||||
🥚|Oeuf, jaune (jaune d'oeuf), cuit|Egg yolk, cooked|340|16|1.3|30.1|||||
🥚|Oeuf dur|Egg, hard-boiled|134|13.5|0.5|8.6|||||
🥚|Oeuf poché|Egg, poached|139|12.5|0.9|9.5|||||
🥚|Oeuf à la coque|Egg, soft-boiled|142|12.2|1.1|9.8|||||
🥚|Oeuf brouillé, avec matière grasse|Egg, scrambled, with added fat|167|11.9|0.4|13|||||
🥚|Oeuf au plat, sans matière grasse|Egg, fried, without added fat|157|14.6|1.4|10.4|||||
🥚|Oeuf cru|Egg, raw|140|12.8|0.1|9.8|||||
🥚|Oeuf, blanc (blanc d'oeuf), cru|Egg white, raw|48.1|10.9|0.7|0.2|||||
🥚|Oeuf, jaune (jaune d'oeuf), cru|Egg yolk, raw|307|15.5|1.1|26.7|||||
🥚|Oeuf de caille, cru|Quail egg, raw|154|13.1|0.4|11.1|||||
🥚|Oeuf de cane, cru|Duck egg, raw|181|12.8|1.4|13.8|||||
🥚|Oeuf d'oie, cru|Goose egg, raw|180|13.9|1.4|13.3|||||
🥚|Oeuf de dinde, cru|Turkey egg, raw|166|13.7|1.1|11.9|||||
🥚|Oeuf, jaune (jaune d'oeuf), en poudre|Egg yolk, powder|667|33.7|2.1|58.1|||||
🥚|Oeuf, blanc (blanc d'oeuf), en poudre|Egg white, powder|356|81.1|7.8|0|||||
🥚|Oeuf, en poudre|Egg, powder|587|48.4|1.5|43|||||
🥚|Omelette nature, faite maison|Omelette, plain, homemade|196|13.8|0.9|15.3|||||
🥚|Omelette au fromage, faite maison|Omelette with cheese, homemade|255|17.7|2.6|19.3|||||
🥚|Omelette aux lardons, faite maison|Omelette with lardoons, homemade|267|12.5|1.5|23.5|||||
🥚|Omelette aux champignons, faite maison|Omelette with mushrooms, homemade|125|8.1|2.3|9.2|||||
🥚|Omelette à la ciboulette, faite maison|Omelette with herbs, homemade|147|9.5|2|11.2|||||
🧅|Tortilla espagnole aux oignons (omelette aux pommes de terre et oignons), préemballée|Spanish-style tortilla with onions (omelette with potatoes and onions), prepacked|165|5.6|11.7|9.9|||||
🥚|Omelette, garnitures diverses : légumes, fromages, viandes... (aliment moyen)|Omelette with vegetables, cheese or meat (average)|179|9.6|4.8|13.2|||||
🥛|Lait de grand mélange, en vrac|Milk, bulk|64.4|3.3|4.7|3.7|||1||
🥛|Lait entier (aliment moyen)|Milk, whole (average)|63.9|3.4|4.8|3.5|||1||
🥛|Lait entier, UHT|Milk, whole, UHT|64.6|3.5|4.8|3.5|||1||
🥛|Lait entier, pasteurisé|Milk, whole, pasteurised|61.8|3.3|4.8|3.3|||1||
🥛|Lait demi-écrémé (aliment moyen)|Milk, semi-skimmed (average)|47.5|3.5|5|1.6|||1||
🥛|Lait demi-écrémé, UHT, enrichi en vitamine D|Milk, semi-skimmed, UHT, fortified with vitamin D|46.6|3.4|4.8|1.5|||1||
🥛|Lait à 1,2% MG, UHT, enrichi en vitamines|Milk, 1,2% fat, UHT, fortified with vitamins|44.1|3.4|4.8|1.2|||1||
🥛|Lait, sans précision sur la teneur en matière grasse, UHT (aliment moyen)|Milk, fat content unknown, UHT (average)|47.7|3.5|5|1.6|||1||
🥛|Lait demi-écrémé, UHT|Milk, semi-skimmed, UHT|47.7|3.5|5|1.6|||1||
🥛|Lait demi-écrémé, pasteurisé|Milk, semi-skimmed, pasteurised|46.4|3.2|4.9|1.5|||1||
🥛|Lait écrémé, UHT|Milk, skimmed, UHT|34.4|3.6|5|0|||1||
🥛|Lait écrémé, pasteurisé|Milk, skimmed, pasteurised|32.7|3.4|4.7|0.1|||1||
🥛|Lait demi-écrémé (ou à teneur en matière grasse légèrement inférieure), UHT, à teneur réduite en lactose|Milk, semi-skimmed, UHT, reduced lactose|44.4|3.5|4.7|1.3|||1||
🥛|Lait de chèvre, entier, UHT|Goat milk, whole, UHT|64.6|3|4.2|4|||1||
🥛|Lait de chèvre, demi-écrémé, UHT|Goat milk, half skimmed, UHT|45.8|3.8|4.1|1.6|||1||
🥛|Lait de chèvre, entier, cru|Goat milk, whole, raw|57.4|3.2|4|3.2|||1||
🥛|Lait de jument, entier|Mare's milk, whole|50|2.4|6.2|1.7|||1||
🥛|Lait de brebis, entier|Sheep milk, whole|103|5.7|4.5|7|||1||
🥛|Lait en poudre, entier|Milk powder, whole|508|26.6|42|26.2|||||
🥛|Lait concentré sans sucres ajoutés, entier|Condensed milk, no added sugars, whole|119|6.4|9.9|5.9|||1||
🥛|Lait concentré sucré, entier|Condensed milk, with sugar(s), whole|327|7.7|56.5|7.9|||1||
🥛|Lait en poudre, demi-écrémé|Milk powder, semi-skimmed|459|31.5|43.4|17.5|||||
🥛|Lait en poudre, écrémé|Milk powder, skimmed|361|35.3|54|0.7|||||
🥣|Lait fermenté à boire, aromatisé, avec édulcorants, allégé en sucres, 0% MG, au L Casei|Fermented milk drink, flavoured, with sweetener(s), reduced sugar, 0% fat, with L Casei|27.5|2.9|3.6|0.1|||||
🥣|Lait fermenté ou yaourt à boire, aromatisé, sucré|Fermented milk drink, flavoured, with sugar(s)|65.9|3.2|10.7|0.9|||||
🥣|Lait fermenté à boire, aromatisé, sucré, au L Casei|Fermented milk drink, flavoured, with sugar(s), with L Casei|69.7|3.1|10.8|1.6|||||
🥣|Lait fermenté ou yaourt à boire, aromatisé, sucré, enrichi en vitamine D|Fermented milk drink, flavoured, with sugar(s), fortified with vitamin D|73.3|3|12.3|1.4|||||
🥣|Lait fermenté ou yaourt à boire, aux fruits, sucré|Fermented milk drink, with fruits, with sugar(s)|84.6|2.9|11.9|2.5|||||
🥣|Lait fermenté ou yaourt à boire, aux fruits, sucré, enrichi en vitamine D|Fermented milk drink, with fruits, with sugar(s), fortified with vitamin D|74|2.9|12.4|1.4|||||
🥣|Lait fermenté à boire, nature, sucré, au L Casei|Fermented milk drink, plain, with sugar(s), with L Casei|69.6|3.1|10.8|1.6|||||
🥣|Lait fermenté type yaourt au bifidus, aromatisé, sucré|Fermented milk, yogurt type with bifidus, flavoured, with sugar(s)|86.5|3.9|10.8|2.8|||||
🥣|Lait fermenté type yaourt au bifidus, aux fruits, 0% MG, avec édulcorants|Fermented milk, yogurt type with bifidus, with fruits, 0% fat, with sweetener(s)|48.1|4.7|6.7|0.1|||||
🥣|Lait fermenté type yaourt au bifidus, aux fruits, sucré|Fermented milk, yogurt type with bifidus, with fruits, with sugar(s)|87.7|3.8|10.8|2.8|||||
🥣|Lait fermenté type yaourt aux esters de stérol, aux fruits, 0% MG, avec édulcorants|Fermented milk, yogurt type with sterol esters, with fruits, 0% fat, with sweetener(s)|47|3.9|6.6|0.5|||||
🥣|Lait fermenté type yaourt au bifidus, nature, 0% MG|Fermented milk, yogurt type with bifidus, plain, 0% fat|42.9|4.4|5.8|0.3|||||
🥣|Lait fermenté type yaourt au bifidus, nature|Fermented milk, yogurt type with bifidus, plain|92.3|6.3|10.8|2.4|||||
🥣|Yaourt à la grecque nature, au lait de brebis|Yogurt, Greek-style, ewe's milk|124|4.8|4.3|9.8|||||
🥣|Lait fermenté à boire, aromatisé, sucré, enrichi en vitamine D, au L Casei|Fermented milk drink, flavoured, with sugar(s), fortified with vitamin D, with L Casei|73.3|2.8|12.1|1.5|||||
🥣|Yaourt à la grecque sur lit de fruits, sucré|Yogurt, Greek-style, on a fruit layer, with sugar(s)|126|2.3|14.4|6.5|||||
🧀|Yaourt au lait de brebis, aromatisé, sucré|Yogurt, ewe's milk, flavoured, with sugar(s)|93.1|5|9.2|3.7|||||
🧀|Yaourt au lait de brebis, nature, 3% MG environ|Yogurt, ewe's milk, plain, around 3% fat|66.5|5.6|3.5|3|||||
🧀|Yaourt au lait de brebis, sur lit de fruits, sucré|Yogurt, ewe's milk, on a fruit layer, with sugar(s)|112|4.3|15.2|3.7|||||
🧀|Yaourt au lait de chèvre, nature|Yogurt, goat's milk, plain|74.4|4.3|2.5|4.9|||||
🥣|Yaourt ou lait fermenté, sur lit de fruits, sucré|Yogurt or fermented milk, on a fruit layer, with sugar(s)|97.6|4.1|14|2.8|||||
🥣|Yaourt ou lait fermenté, aromatisé, 0% MG, avec édulcorants|Yogurt or fermented milk, flavoured, 0% fat, with sweetener(s)|54.4|5.1|7.7|0.1|||||
🥣|Yaourt ou lait fermenté, aromatisé, 0% MG, avec édulcorants, enrichi en vitamine D|Yogurt or fermented milk, flavoured, 0% fat, with sweetener(s), fortified with vitamin D|52.3|4.6|7.8|0.4|||||
🥣|Yaourt ou lait fermenté, aromatisé, sucré|Yogurt or fermented milk, flavoured, with sugar(s)|86.1|3.1|12.7|2.2|||||
🥣|Yaourt ou lait fermenté, aromatisé, à la crème, sucré|Yogurt or fermented milk, flavoured, with cream, with sugar(s)|123|3|13|6.6|||||
🥣|Yaourt ou lait fermenté, aromatisé, sucré, enrichi en vitamine D|Yogurt or fermented milk, flavoured, with sugar(s), fortified with vitamin D|71.4|3.2|11.7|1.1|||||
🥣|Yaourt ou lait fermenté, aux céréales|Yogurt or fermented milk, with cereals|111|3.6|16|3.4|||||
🥣|Yaourt ou lait fermenté, aux copeaux de chocolat, à la crème, sucré|Yogurt or fermented milk, with chocolate flakes, with cream, with sugar(s)|126|3.6|14.9|5.5|||||
🥣|Yaourt ou lait fermenté, aux fruits, 0% MG, avec édulcorants|Yogurt or fermented milk, with fruits, 0% fat, with sweetener(s)|45.1|4.4|5.7|0.1|||||
🥣|Yaourt ou lait fermenté, aux fruits, 0% MG, avec édulcorants, enrichi en vitamine D|Yogurt or fermented milk, with fruits, 0% fat, with sweetener(s), fortified with vitamin D|45.5|4.3|6|0.1|||||
🥣|Yaourt ou lait fermenté, aux fruits, sucré|Yogurt or fermented milk, with fruits, with sugar(s)|88.9|3.2|12.6|2.4|||||
🥣|Yaourt ou lait fermenté, aux fruits, à la crème, sucré|Yogurt or fermented milk, with fruits, with cream, with sugar(s)|113|2.7|13.4|5.1|||||
🥣|Yaourt ou lait fermenté, aux fruits, sucré, enrichi en vitamine D|Yogurt or fermented milk, with fruits, with sugar(s), fortified with vitamin D|89.5|3.3|12.3|2.6|||||
🥣|Yaourt ou lait fermenté, nature|Yogurt or fermented milk, plain|50.1|3.8|4.3|1.7|||||
🥣|Yaourt ou lait fermenté, nature, 0% MG|Yogurt or fermented milk, plain, 0% fat|39.1|4.2|4.9|0.1|||||
🥣|Yaourt ou lait fermenté, nature, 0% MG, enrichi en vitamine D|Yogurt or fermented milk, plain, 0% fat, fortified with vitamin D|38.5|4.6|4.9|0.2|||||
🥣|Yaourt ou lait fermenté, nature, à la crème|Yogurt or fermented milk, plain, with cream|107|3.2|3.8|8.5|||||
🥣|Yaourt ou lait fermenté, nature, sucré|Yogurt or fermented milk, plain, with sugar(s)|81.7|2.9|10.7|2.8|||||
🥣|Yaourt ou lait fermenté, nature, sans précision sur teneur en matière grasse et sucre (aliment moyen)|Yoghurt or fermented milk, plain (average)|62.3|3.9|5.8|2.3|||||
🥣|Yaourt ou lait fermenté, nature ou aux fruits (aliment moyen)|Yoghurtor fermented milk, plain or with fruits (average)|72.9|3.7|8|2.6|||||
🥣|Yaourt ou lait fermenté, aux fruits (aliment moyen)|Yoghurt or fermented milk, with fruits (average)|91.2|3.3|11.7|3.1|||||
🥣|Spécialité laitière riche en protéines, sur lit de fruits, sucrée|Yoghurt, rich in protein, on a fruit layer, with sugar(s)|97.6|7.5|11.5|2.3|||||
🥣|Yaourt ou lait fermenté, aromatisé ou aux fruits, 0% MG (aliment moyen)|Yogurt or fermented milk, with fruits or flavoured, 0% fat (average)|47.2|4.5|6.1|0.1|||||
🥣|Yaourt ou lait fermenté, aromatisé ou aux fruits, non allégé en matière grasse (aliment moyen)|Yogurt or fermented milk, with fruits or flavoured, no reduced fat (average)|91.6|3.1|12.5|2.9|||||
🥣|Yaourt ou lait fermenté, aromatisé ou aux fruits, avec édulcorants (aliment moyen)|Yogurt or fermented milk, with fruits or flavoured, with sweetener(s) (average)|47.2|4.5|6.1|0.1|||||
🥣|Yaourt ou lait fermenté, aromatisé ou aux fruits, sucré (aliment moyen)|Yogurt or fermented milk, with fruits or flavoured, with sugar(s) (average)|91.9|3.2|12.6|2.9|||||
🥣|Yaourt ou lait fermenté, aromatisé ou aux fruits, non allégé en matière grasse, sucré (aliment moyen)|Yogurt or fermented milk, with fruits or flavoured, no reduced fat, with sugar(s) (average)|91.8|3.2|12.6|2.9|||||
🥣|Yaourt ou lait fermenté, aromatisé ou aux fruits (aliment moyen)|Yogurt or fermented milk, with fruits or flavoured (average)|87.5|3.3|11.9|2.6|||||
🥣|Yaourt ou lait fermenté, nature, enrichi en vitamine D|Yogurt or fermented milk, plain, fortified with vitamin D|63.4|4.3|4.4|2.9|||||
🥣|Spécialité laitière riche en protéines, nature|Yoghurt, rich in protein, plain|74.5|9.3|3.5|2.7|||||
🥣|Yaourt ou lait fermenté, nature, sucré, enrichi en vitamine D|Yogurt or fermented milk, plain, with sugar(s), fortified with vitamin D|85.4|3.1|10.9|3|||||
🧀|Yaourt au lait de chèvre, aux fruits, sucré|Yogurt, goat's milk, with fruits, with sugar(s)|99.9|3.8|11.6|4.3|||||
🧀|Yaourt au lait de chèvre, sur lit de fruits, sucré|Yogurt, goat's milk, on a fruit layer, with sugar(s)|107|3.9|13.2|4.4|||||
🥣|Yaourt ou lait fermenté, sur lit de fruits, à la crème, sucré|Yogurt or fermented milk, on a fruit layer, with cream, with sugar(s)|126|2.6|14.2|6.5|||||
🥣|Lait fermenté à boire ou lait ribot, nature, maigre|Fermented milk drink, plain, skimmed milk|36.2|3.3|3.9|0.5|||||
🥣|Lait fermenté à boire ou lait ribot, nature, au lait entier|Fermented milk drink, plain, whole milk|52.7|3.4|2|3.2|||||
🥣|Yaourt à la grecque nature|Yogurt, Greek-style, plain|103|3|3.7|8.2|||||
🥣|Yaourt à la grecque aromatisé, sucré|Yogurt, Greek-style, flavoured, with sugar(s)|134|2.4|14.2|7.5|||||
🥣|Kéfir de lait|Milk kefir|61.1|3.2|4.5|3.4|||||
🧀|Yaourt au lait de brebis, nature, 6% MG environ|Yogurt, ewe's milk, plain, around 6% fat|98.9|5.4|4|6.8|||||
🧀|Fromage blanc, nature ou aux fruits (aliment moyen)|Quark, plain or with fruits (average)|80|7|6.3|2.8|||||
🧀|Fromage frais type petit suisse, aromatisé chocolat, sucré|Fresh cream cheese, petit-suisse type, chocolate flavoured, with sugar(s)|165|4.2|22.5|6.5|||||
🥫|Faisselle au coulis de fruits|Drained soft fresh cheese, with fruit sauce|93|3.6|8.5|5|||||
🥣|Faisselle, 0% MG|Drained soft fresh cheese, 0% fat|36.8|4.5|4.7|0.1|||||
🥣|Faisselle, 6% MG environ|Drained soft fresh cheese, around 6% fat|83.6|4.5|3.4|5.5|||||
🧀|Fromage blanc et crème fouettée, sur lit de fruits, sucré|Quark and whipped cream, on a fruit layer, with sugar(s)|145|4.6|16|7|||||
🧀|Fromage blanc, nature, 0% MG|Quark, plain, 0% fat|48.4|7.3|4.2|0.1|||||
🧀|Fromage blanc, nature, 0% MG, enrichi en vitamine D|Quark, plain, 0% fat, fortified with vitamin D|49.6|7.6|4.8|0.1|||||
🧀|Fromage blanc, nature, 2-3% MG|Quark, plain, 2-3% fat|75.7|7.3|3.9|3.2|||||
🧀|Fromage blanc, nature, 2-3% MG, enrichi en vitamine D|Quark, plain, 2-3% fat, fortified with vitamin D|75.5|6.3|4.9|3.1|||||
🧀|Fromage blanc et crème fouettée, nature|Quark and whipped cream, plain|133|6.7|3.8|9.9|||||
🧀|Fromage blanc ou spécialité laitière, aux copeaux de chocolat, 7-8% MG, sucré|Quark or dairy specialty, with chocolate flakes, 7-8% fat, with sugar(s)|152|6.1|16.3|6.9|||||
🧀|Fromage blanc ou spécialité laitière, aux fruits, 0% MG, sucré|Quark or dairy specialty, with fruits, 0% fat, with sugar(s)|80.3|7.4|12.8|0.4|||||
🧀|Fromage blanc ou spécialité laitière, aux fruits, 2-3% MG, sucré|Quark or dairy specialty, with fruits, 2-3% fat, with sugar(s)|98.3|6.2|12|2.9|||||
🧀|Fromage blanc ou spécialité laitière, aux fruits, 6-7% MG, sucré|Quark or dairy specialty, with fruits, 7-8% fat, with sugar(s)|139|5.6|14.4|6.5|||||
🧀|Fromage blanc ou spécialité laitière, sur lit de fruits, 7-8% MG, sucré|Quark or dairy specialty, on a fruit layer, 7-8% fat, with sugar(s)|129|4.1|12.8|6.9|||||
🧀|Fromage frais type petit suisse, nature, 0% MG|Fresh cream cheese, petit-suisse type, plain, 0% fat|56.5|9.9|4.2|0.1|||||
🧀|Fromage frais type petit suisse, nature, 4% MG environ|Fresh cream cheese, petit-suisse type, plain, around 4% fat|88|9.7|3.1|3.9|||||
🥓|Mousse de fromage blanc sur lit de fruits, 0% MG, avec édulcorants, enrichie en calcium et vitamine D|Fresh cream cheese mousse, on a fruit layer, 0% fat, with sweetener(s), fortified with calcium and vitamin D|56.2|6.5|6|0.5|||||
🧀|Fromage frais type petit suisse, nature, 10% MG environ|Fresh cream cheese, petit-suisse type, plain, around 10% fat|137|9.2|2.6|9.9|||||
🧀|Fromage blanc ou spécialité laitière, aux fruits, 0% MG, avec édulcorants, sucré, enrichi en vitamine D|Quark or dairy specialty, with fruits, 0% fat, with sweetener(s), with sugar(s), fortified with vitamin D|53.7|6.5|6.5|0.1|||||
🧀|Fromage blanc ou spécialité laitière, aromatisé, 0% MG, avec édulcorants, sucré, enrichi en vitamine D|Quark or dairy specialty, flavoured, 0% fat, with sweetener(s), with sugar(s), fortified with vitamin D|53.7|6.6|6.7|0.1|||||
🧀|Fromage blanc ou spécialité laitière, aromatisé, 0% MG, avec édulcorants, sucré|Quark or dairy specialty, flavoured, 0% fat, with sweetener(s), with sugar(s)|47.3|5.7|6|0.1|||||
🧀|Fromage blanc ou spécialité laitière, sur lit de fruits, 0% MG, avec édulcorants, sucré, enrichi en vitamine D|Quark or dairy specialty, on a fruit layer, 0% fat, with sweetener(s), with sugar(s), fortified with vitamin D|52.8|6.4|6|0.4|||||
🧀|Fromage blanc ou spécialité laitière, sur lit de fruits, 0% MG, avec édulcorants, sans sucres ajoutés, enrichi en vitamine D|Quark or dairy specialty, on a fruit layer, 0% fat, with sweetener(s), no added sugars, fortified with vitamin D|53|6.9|5.6|0.2|||||
🧀|Fromage blanc ou spécialité laitière, aromatisé, 0% MG, avec édulcorants, sans sucres ajoutés|Quark or dairy specialty, flavoured, 0% fat, with sweetener(s), no added sugars|45.6|7.7|3.9|0|||||
🧀|Fromage blanc, nature, 7-8% MG|Quark, plain, 7-8% fat|116|5.5|5.9|7.6|||||
🧀|Fromage blanc, nature, au lait de brebis, 5% MG environ|Quark from ewe's milk, plain, around 5% fat|92.5|6.3|4.3|5.6|||||
🧀|Fromage blanc, nature, au lait de chèvre, 7% MG environ|Quark from goat's milk, plain, around 7% fat|98.3|6.5|3|6.7|||||
🧀|Fromage blanc ou spécialité laitière, aromatisé, 0% MG, sucré|Quark or dairy specialty, flavoured, 0% fat, with sugar(s)|76.9|7|12.3|0.1|||||
🧀|Fromage blanc ou spécialité laitière, aromatisé, 2-3% MG, sucré|Quark or dairy specialty, flavoured, 2-3% fat, with sugar(s)|98.7|6.2|12.8|2.6|||||
🧀|Fromage blanc, nature, 2-3% MG, sucré|Quark, plain, 2-3% fat, with sugar(s)|101|7.7|10.9|3.1|||||
🧀|Fromage blanc ou spécialité laitière, aromatisé, 7-8% MG, sucré|Quark or dairy specialty, flavoured, 7-8% fat, with sugar(s)|131|5.3|12.8|6.6|||||
🧀|Fromage frais type petit suisse, aux fruits, 2-3% MG, sucré|Fresh cream cheese, petit-suisse type, with fruits, 2-3% fat, with sugar(s)|101|6.4|12.9|2.6|||||
🧀|Fromage frais type petit suisse, aux fruits, 2-3% MG, sucré, enrichi en vitamine D|Fresh cream cheese, petit-suisse type, with fruits, 2-3% fat, with sugar(s), fortified with vitamin D|57.6|3.4|4.7|2.4|||||
🧀|Fromage frais type petit suisse, aromatisé, 2-3% MG, sucré|Fresh cream cheese, petit-suisse type, flavoured, 2-3% fat, with sugar(s)|92.7|6|12.3|2.2|||||
🧀|Fromage frais type petit suisse, aromatisé, 2-3% MG, sucré, enrichi en vitamine D|Fresh cream cheese, petit-suisse type, flavoured, 2-3% fat, with sugar(s), fortified with vitamin D|90.2|4.9|12.2|2.5|||||
🧀|Fromage blanc ou spécialité laitière, sur lit de fruits, 0% MG, sucré|Quark or dairy specialty, on a fruit layer, 0% fat, with sugar(s)|78.6|8.1|11.5|0.1|||||
🍮|Crème dessert, allégée en matière grasse, rayon frais|Custard dessert, reduced fat, refrigerated|78.2|3.7|12.6|1.1|||||
🍮|Flan aux oeufs, rayon frais|Flan with eggs, refrigerated|113|4.2|17.7|2.7|||||
🥣|Lait emprésuré aromatisé, rayon frais|Renneted milk, flavoured, refrigerated|111|4.7|16|3|||||
🥣|Lait gélifié aromatisé, nappé caramel, rayon frais|Milk jelly, flavoured, covered with caramel sauce, refrigerated|91.4|2.5|16.8|1.1|||||
🥣|Lait gélifié aromatisé, rayon frais|Milk jelly, flavoured, refrigerated|124|3.4|19.5|3.5|||||
🍮|Liégeois ou viennois (chocolat, café, caramel ou vanille), rayon frais|Custard (chocolate, coffee, caramel or vanilla) topped with whipped cream, refrigerated|139|3.1|16.1|6.5|||||
🥚|Oeufs au lait, rayon frais|Egg custard, refrigerated|124|5|14.7|5.1|||||
🍮|Panna cotta, avec préparations de fruits ou caramel, rayon frais|Panna cotta, with fruit preparation or caramel, refrigerated|192|2.7|15.9|12.1|||||
🍮|Spécialité laitière ou dessert lacté, aromatisé, à faible teneur en matière grasse, sucré, avec édulcorants, rayon frais|Dairy specialty or milk-based desert, flavoured, reduced fat, with sugar(s) and sweetener(s), refrigerated|75.5|3.8|11.9|1.1|||||
🍰|Gâteau de semoule aux raisins et caramel, rayon frais|Semolina pudding with raisins and caramel sauce, refrigerated|146|3.8|24.5|3.6|||||
🍰|Gâteau de riz au caramel, rayon frais|Rice pudding with caramel sauce, refrigerated|144|3.3|25.4|3.2|||||
🥣|Milkshake, de restauration rapide|Milkshake, from fast food|126|3.4|17.4|4.7|||||
🍮|Crème dessert au chocolat, rayon frais|Custard dessert, chocolate, refrigerated|121|3.5|17.9|3.5|||||
🍮|Mousse au chocolat (base laitière), rayon frais|Chocolate mousse (milk-based), refrigerated|155|5.1|20.3|5.5|||||
🍮|Crème caramel, rayon frais|Caramel custard, refrigerated|155|4.8|21|5.7|||||
🍮|Crème aux oeufs (petit pot de crème chocolat, vanille, etc.), rayon frais|Custard with eggs (small jar of chocolate or vanilla cream), refrigerated|162|4.3|17.5|8.1|||||
🍮|Riz au lait vanille, cannelle ou nature, rayon frais|Rice pudding, vanilla, cinnamon or plain, refrigerated|121|3|18.9|3.4|||||
🍮|Crème brûlée, rayon frais|Caramelized custard cream (crème brûlée), refrigerated|269|4.4|17.5|20.1|||||
🍮|Crème dessert à la vanille, appertisée|Custard dessert, vanilla, canned|133|3.9|21.1|3.6|||||
🍮|Ile flottante, rayon frais|Floating island (meringue poached in milk and served in a light custard cream), refrigerated|131|4.7|21.4|3|||||
🍮|Semoule au lait, rayon frais|Semolina pudding, refrigerated|132|3.4|18.9|4.7|||||
🍮|Crème dessert à la vanille, rayon frais|Custard dessert, vanilla, refrigerated|103|3|16.2|2.9|||||
🍮|Crème dessert, rayon frais (aliment moyen)|Custard dessert, refrigerated (average)|138|3.5|17.4|5.8|||||
🍮|Mousse liégeoise (chocolat, café, caramel ou vanille), rayon frais|Mousse (chocolate, coffee, caramel or vanilla) topped with whipped cream, refrigerated|177|3.8|19.2|9.3|||||
🍮|Crème dessert au café, rayon frais|Custard dessert, coffee, refrigerated|118|2.9|17.3|4.1|||||
🍮|Crème dessert au caramel, rayon frais|Custard dessert, caramel, refrigerated|108|2.9|18.1|2.7|||||
🍮|Mousse aux fruits, au fromage frais, 0% MG, sucrée, avec édulcorants, enrichie en calcium, rayon frais|Fruit mousse, with cottage cheese, 0% fat, with sugar(s) and sweetener(s), fortified with calcium, refrigerated|51.7|6.2|5.5|0.3|||||
🍮|Mousse aux fruits, au fromage frais, sucrée, rayon frais|Fruit mousse, with cottage cheese, with sugar(s), refrigerated|144|5|14.4|7.4|||||
🍮|Riz au lait, au caramel, rayon frais|Rice pudding with caramel, refrigerated|146|3|24.5|4|||||
🍮|Riz au lait, rhum raisins, rayon frais|Rice pudding with rhum and raisins, refrigerated|133|3|22.3|3.4|||||
🍮|Mousse au chocolat ou café, sur ganache, rayon frais|Chocolate or coffee mousse, on ganache cream, refrigerated|360|4.6|17.5|29.7|||||
🍮|Crème dessert au chocolat et billes de céréales chocolatées, rayon frais|Custard dessert, chocolate, with chocolate-coated cereals, refrigerated|140|3.9|22.5|3.8|||||
🍮|Crème dessert, appertisée (aliment moyen)|Custard dessert, canned (average)|136|3.5|21.5|3.5|||||
🍮|Crème dessert au chocolat, appertisée|Custard dessert, chocolate, canned|138|3.2|21.8|3.4|||||
🍮|Crème dessert, rayon frais ou appertisée (aliment moyen)|Custard dessert, refrigerated or canned (average)|138|3.5|17.6|5.8|||||
🍰|Tiramisu au café, rayon frais|Tiramisu with coffee, refrigerated|242|4.2|30.2|9.8|||||
🍰|Tiramisu aux fruits, rayon frais|Tiramisu with fruits, refrigerated|220|3.6|32.1|8.3|||||
🍓|Mousse à la crème de marrons, rayon frais|Chestnut mousse, refrigerated|207|2.2|34.4|6.5|||||
🥫|Profiteroles (crème pâtissière et sauce chocolat), rayon frais|Profiteroles (chou pastry) with custard and chocolate sauce, refrigerated|251|5.1|31.1|11.4|||||
🍮|Mousse au chocolat traditionnelle, rayon frais|Chocolate mousse, traditional, refrigerated|319|7.4|23.8|21.1|||||
🥧|Clafoutis aux fruits, rayon frais|Fruits batter-pudding, refrigerated|198|5.2|29.4|6.4|||||
🍮|Liégeois aux fruits, rayon frais|Fruit liegeois, refrigerated|145|1.1|17.7|7.3|||||
🍰|Fondant au chocolat noir et crème anglaise, rayon frais|Dark chocolate fondant with light custard cream, refrigerated|211|4.5|19|13|||||
🍰|Gâteau au chocolat, coeur fondant, rayon frais|Chocolate cake, with creamy chocolate heart, refrigerated|373|6.6|41.2|19.5|||||
🍞|Pain perdu|French toast|226|6|30.8|8.4|||||
🍗|Lait de poule, sans alcool|Eggnog, without alcohol|87.8|4.5|8.1|4.2|||||
🥣|Crème pâtissière instantanée, reconstituée|Pastry cream or custard, instant, reconstituted|120|3.8|18|3.6|||||
🫘|Dessert au soja, aux fruits, sucré, enrichi en calcium, fermenté, rayon frais|Soy dessert, with fruits, with sugar(s), fortified with calcium, fermented, refrigerated|86.2|2.7|12.9|2.3|||||
🫘|Dessert au soja, nature, sans sucres ajoutés, non enrichi, fermenté, rayon frais|Soy dessert, plain, no added sugars, not fortified, fermented, refrigerated|44.7|3.8|2|1.9|||||
🫘|Dessert au soja, nature, sans sucres ajoutés, enrichi en calcium, fermenté, rayon frais|Soy dessert, plain, no added sugars, fortified with calcium, fermented, refrigerated|42|3.6|1.1|2.1|||||
🫘|Dessert au soja, aux fruits, sucré, non enrichi, fermenté, rayon frais|Soy dessert, with fruits, with sugar(s), not fortified, fermented, refrigerated|78|3.3|11|1.7|||||
🫘|Dessert au soja, aux amandes, sucré, enrichi en vitamines et minéraux, fermenté, rayon frais|Soy dessert, with almonds, with sugar(s), fortified with vitamins and minerals, refrigerated|56|3.6|2.9|2.8|||||
🫘|Dessert au soja, aromatisé, sucré, enrichi en calcium, rayon frais|Soy dessert, flavoured, with sugar(s), fortified with calcium, refrigerated|95|3.2|15.3|1.9|||||
🫘|Dessert au soja, aromatisé, sucré, non enrichi, rayon frais|Soy dessert, flavoured, with sugar(s), not fortified, refrigerated|93.1|2.7|16|1.7|||||
🫘|Dessert végétal sans soja (amande, avoine, chanvre, coco, riz), aromatisé, sucré, non enrichi, rayon frais|Plant-based dessert (almond, oat, hemp, coconut, rice), flavoured, with sugar(s), not fortified, refrigerated|148|1.7|15.8|8|||||
🫘|Dessert végétal sans soja (coco, riz), aux fruits, sucré, enrichi en calcium, fermenté, rayon frais|Plant-based dessert (coconut, rice), with fruits, with sugar(s), fortified with calcium, fermented, refrigerated|75.1|0.2|16|1|||||
🫘|Dessert au soja, aromatisé, sucré, enrichi en calcium et vitamine D, rayon frais|Soy dessert, flavoured, with sugar(s), fortified with calcium and vitamin D, refrigerated|95.6|3|15.3|2|||||
🫘|Dessert au soja, aux fruits, sucré, enrichi en calcium et vitamine D, fermenté, rayon frais|Soy dessert, with fruits, with sugar(s), fortified with calcium and vitamin D, fermented, refrigerated|85.1|2.8|13.8|1.7|||||
🫘|Dessert végétal sans soja (amande, avoine, chanvre, coco, riz), nature, sans sucres ajoutés, non enrichi, rayon frais|Plant-based dessert (almond, oat, hemp, coconut, rice), plain, no added sugars, not fortified, refrigerated|150|1.2|6.7|13|||||
🫘|Dessert végétal sans soja, rayon frais (aliment moyen)|Plant-based dessert without soy, refrigerated (average)|148|1.7|15.8|8|||||
🫘|Dessert au soja, rayon frais (aliment moyen)|Soy dessert, refrigerated (average)|67.2|3.4|8.2|1.8|||||
🍮|Mousse au chocolat végétale, rayon frais|Chocolate mousse, plant-based, refrigerated|262|6.7|24.3|14|||||
🧀|Mélange de fromages râpés (ex : spécial gratins, spécial pâtes, spécial pizzas…)|Cheese mix, grated, from cow's milk|386|32|0.1|28.9|||||
🧀|Fromage (aliment moyen)|Cheese (average)|324|21.1|0.7|26.3|||||
🧀|Camembert, sans précision sur le type de lait (pasteurisé ou cru)|Camembert cheese, from cow's milk|280|19.5|0|22.5|||||
🧀|Fromage à pâte molle et croûte fleurie, non allégé en matière grasse (type camembert)|Soft-ripened cheese with bloomy rind (Camembert-type cheese), from cow's milk|271|19.7|0|21.5|||||
🧀|Fromage à pâte molle et croûte fleurie, allégé en matière grasse (type camembert)|Soft-ripened cheese with bloomy rind, reduced fat (Camembert-type cheese), from cow's milk|178|22.6|1.1|9.3|||||
🧀|Camembert au lait cru ou thermisé|Camembert cheese, from cow's milk, from raw milk or thermised milk|267|20.7|0|20.3|||||
🧀|Camembert au lait pasteurisé|Camembert cheese, from cow's milk, from pasteurized milk|275|19.2|1.3|21.5|||||
🧀|Fromage à pâte molle et croûte fleurie, double crème environ 30% MG|Soft-ripened cheese, double cream, around 30% fat, with bloomy rind, from cow's milk|346|16.6|0.6|30.9|||||
🧀|Coulommiers|Coulommiers cheese, from cow's milk|280|18.8|0|23|||||
🧀|Fromage à pâte molle type carré ou brique, à croûte fleurie, non allégé en matière grasse|Soft-ripened cheese with bloomy rind, square or brick , from cow's milk|330|17.8|0|28.8|||||
🧀|Brie, sans précision|Brie cheese, from cow's milk|345|17.6|0.7|30.4|||||
🧀|Brie de Meaux|Brie de Meaux cheese, from cow's milk|276|21.4|1.2|20.7|||||
🧀|Brie de Melun|Brie de Melun cheese, from cow's milk|288|22|0|22.2|||||
🧀|Carré de l'Est|Carré de l'Est cheese, from cow's milk|318|18.4|0.8|27|||||
🧀|Chaource|Chaource cheese, from cow's milk|278|17.3|0.6|22.9|||||
🧀|Maroilles, laitier|Maroilles 'laitier' (milk collected in many farms) cheese, from cow's milk|338|22.3|0|27.8|||||
🧀|Maroilles, fermier|Maroilles 'fermier' (milk collected in an unique farm) cheese, from cow's milk|349|21.2|0|29.5|||||
🧀|Neufchâtel|Neufchâtel cheese, from cow's milk|300|18.1|0|25.5|||||
🧀|Fromage à pâte molle, triple crème, environ 38% MG|Soft-ripened cheese, triple cream, around 3840% fat, from cow's milk|380|10.5|1.1|37.2|||||
🧀|Fromage à pâte molle et croûte lavée (aliment moyen)|Soft-ripened cheese, washed rind (average)|313|20|0.4|25.9|||||
🧀|Fromage à pâte molle et croûte lavée, allégé en matière grasse|Soft-ripened washed-rind cheese, reduced fat, from cow's milk|200|21.6|1|12.4|||||
🧀|Maroilles, sans précision|Maroilles cheese, from cow's milk|325|21.9|0|26.4|||||
🧀|Livarot|Livarot cheese, from cow's milk|301|24.6|0|22.6|||||
🧀|Époisses|Époisses cheese, from cow's milk|286|17.6|0|24|||||
🧀|Munster|Munster cheese, from cow's milk|324|20.4|0.7|26.8|||||
🧀|Langres|Langres cheese, from cow's milk|286|16.7|1.1|23.8|||||
🧀|Fromage à pâte molle et croûte lavée, non allégé en matière grasse|Soft-ripened washed-rind cheese, from cow's milk|311|20.3|0|25.7|||||
🧀|Pont l'Évêque|Pont l'Evêque cheese, from cow's milk|326|22.7|0|26.2|||||
🧀|Reblochon|Reblochon cheese, from cow's milk|322|20.3|0|26.9|||||
🧀|Saint-Marcellin|Saint-Marcellin cheese, from cow's milk|280|15.1|0|24.3|||||
🧀|Fromage à pâte molle et croûte mixte (lavée et fleurie) colorée|Soft-ripened washed, bloomy and coloured rind cheese, from cow's milk|336|18.2|1|29|||||
🧀|Mont d'or ou vacherin du Haut-Doubs (produit en France) ou vacherin-Mont d'Or (produit en Suisse)|Vacherin cheese or Mont d'or cheese, from cow's milk|293|17.9|0.5|24.6|||||
🧀|Saint-Félicien|Saint-Felicien cheese, from cow's milk|281|13.4|0|25.2|||||
🧀|Fromage pour tartiflette (pâte molle et croûte mixte)|Cheese for tartiflette, soft with mixed rind, from cow's milk|320|20.2|0.7|26.4|||||
🧀|Boulette d'Avesne|Boulette d'Avesnes cheese from cow's milk|355|20.9|0|30|||||
🧀|Fromage de brebis corse à pâte molle|Corsica soft ripened cheese, from ewe's milk|426|20.4|0|38.4|||||
🧀|Fromage de chèvre lactique affiné, type palet, crottin ou bûchette|Cheese, lactic, matured, from goat's milk|308|20.7|1.2|24.7|||||
🧀|Sainte-Maure de Touraine (fromage de chèvre)|Cheese, from goat's milk, from raw milk|286|18.5|1.1|23.3|||||
🧀|Fromage de chèvre demi-sec|Cheese, semi-dry, from goat's milk|353|21.6|0|29.8|||||
🧀|Fromage de chèvre bûche|Cheese, buche, from goat's milk|285|18.8|0|23.3|||||
🧀|Fromage de chèvre bûche, allégé en matière grasse|Cheese, buche, from goat's milk, reduced fat|183|22.6|1|10|||||
🧀|Fromage de chèvre à pâte molle non pressée non cuite et croûte naturelle|Soft-ripened cheese, from goat's milk|286|19.5|0.7|23|||||
🧀|Fromage de chèvre sec|Cheese, dry, from goat's milk|440|30.5|0|35.6|||||
🧀|Fromage de chèvre à pâte molle et croûte fleurie (type camembert, cabécou)|Soft-ripened cheese with bloomy rind, from goat's milk, Camembert-type cheese|288|19|0|23.8|||||
🧀|Fromage de brebis à pâte molle et croûte fleurie|Soft ripened cheese with bloomy rind, from ewe's milk|297|18|0|25.2|||||
🧀|Chabichou (fromage de chèvre)|Chabichou cheese, from goat's milk|305|19.4|1.5|24.8|||||
🧀|Pélardon (fromage de chèvre)|Pélardon cheese, from goat's milk|343|23.8|0|27.8|||||
🧀|Crottin de chèvre, au lait cru|Crottin cheese, from goat's milk, from raw milk|384|23.2|0|32.6|||||
🧀|Crottin de chèvre, sans précision sur le type de lait - pasteurisé ou cru -|Crottin cheese, from goat's milk|344|22.4|1|28|||||
🧀|Crottin de Chavignol (fromage de chèvre)|Crottin de Chavignol cheese, from goat's milk|318|20.7|1.3|25.8|||||
🧀|Picodon (fromage de chèvre)|Picodon cheese, from goat's milk|313|19.9|1|25.6|||||
🧀|Pouligny Saint-Pierre (fromage de chèvre)|Pouligny Saint-Pierre cheese, from goat's milk|286|17.6|1.4|23.5|||||
🧀|Sainte-Maure (fromage de chèvre)|Sainte Maure cheese, from goat's milk|298|20|0.9|24|||||
🧀|Selles-sur-Cher (fromage de chèvre)|Selles-sur-Cher cheese, from goat's milk|289|18.8|1.2|23.5|||||
🧀|Chevrot (fromage de chèvre)|Chevrot cheese, from goat's milk|263|17.2|1.4|21.1|||||
🧀|Rocamadour (fromage de chèvre)|Rocamadour cheese, from goat's milk|274|18.1|0.9|22.2|||||
🧀|Valençay (fromage de chèvre)|Valençay cheese, from goat's milk|295|18.9|0.6|24.3|||||
🧀|Roquefort (fromage de brebis)|Roquefort cheese, from ewe's milk|384|19.5|0|33.9|||||
🧀|Fourme de Montbrison|Fourme de Montbrison cheese, from cow's milk,|365|22.5|0|30.8|||||
🧀|Fromage bleu au lait de vache, non allégé en matière grasse|Blue cheese, from cow's milk|361|16.8|0.7|32.5|||||
🧀|Fromage bleu d'Auvergne|Auvergne blue cheese, from cow's milk|342|20.6|0|29|||||
🧀|Fourme d'Ambert|Fourme d'Ambert cheese, from cow's milk|339|20.6|0|28.4|||||
🧀|Fromage bleu des Causses|Causses blue cheese, from cow's milk|350|20.4|0|30|||||
🧀|Gorgonzola|Gorgonzola cheese, from cow's milk|318|19.5|0|26.9|||||
🧀|Bleu de Gex ou fromage bleu du Haut-Jura ou bleu de Septmoncel|Gex blue cheese, or Jura blue cheese or Septmoncel blue cheese, from cow's milk|364|22.5|0|30.7|||||
🧀|Fromage bleu au lait de vache, allegé en matière grasse|Bresse blue cheese, reduced fat, from cow's milk|223|21.4|1|15|||||
🧀|Emmental de Savoie ou emmenthal de Savoie|Emmental cheese, from cow's milk, from Savoy|396|29.7|0|30.8|||||
🧀|Fromage à pâte pressée cuite (aliment moyen)|Hard cheese (average)|396|27.8|0.3|31.6|||||
🧀|Beaufort|Beaufort cheese, from cow's milk|404|26.7|0.7|33|||||
🧀|Cantal jeune|Cantal cheese, not matured, from cow's milk,|363|24.7|0|29.1|||||
🧀|Abondance|Abondance cheese, from cow's milk|393|27.1|0|31.6|||||
🧀|Gruyère IGP France|Gruyere cheese, France, Protected Geographical Indication, from cow's milk|415|28.2|0.7|33.2|||||
🧀|Gruyère, sans précision (origine France ou Suisse)|Gruyere cheese, from cow's milk|408|26.3|0.8|33.5|||||
🧀|Emmental ou emmenthal|Emmental cheese, from cow's milk|373|27.9|0|28.8|||||
🧀|Fromage à pâte pressée cuite type emmental ou emmenthal, allégé en matière grasse|Hard cheese, emmental-type cheese, reduced fat, from cow's milk|258|29.2|1.2|15.2|||||
🧀|Emmental ou emmenthal, râpé|Emmental cheese, grated, from cow's milk|368|27.6|0.6|28.2|||||
🧀|Ossau-Iraty (fromage de brebis)|Ossau-Iraty cheese, from ewe's milk|423|24.2|1|36|||||
🧀|Parmesan|Parmesan cheese, from cow's milk|411|31.1|1.1|31|||||
🧀|Fontina|Fontina cheese, from cow's milk|384|25.6|0.8|31.1|||||
🧀|Pecorino (fromage de brebis)|Pecorino cheese, from ewe's milk|383|25.5|1|31|||||
🧀|Grana Padano|Grana Padano cheese, from cow's milk|399|33.9|1.2|28.5|||||
🧀|Fromage à pâte pressée non cuite type maasdam, allégé en matière grasse|Firm cheese, Maasdam-type, reduced fat, from cow's milk|238|28.2|0.8|13.8|||||
🧀|Provolone|Provolone cheese, from cow's milk|340|25.6|0|26.6|||||
🧀|Fromage à pâte pressée non cuite, enrobé de cire, non allégé en matière grasse|Firm cheese in wax casing, from cow's milk|303|21.5|0|23.8|||||
🧀|Fromage à pâte pressée non cuite, enrobé de cire, allégé en matière grasse|Firm cheese in wax casing, reduced fat, from cow's milk|208|25.5|0|12|||||
🧀|Cantal entre-deux|Cantal cheese, half matured, from cow's milk|383|26.6|0|30.5|||||
🧀|Cantal|Cantal cheese, from cow's milk|378|25.3|0|31|||||
🧀|Salers|Salers cheese, from cow's milk|388|25.9|0|31.4|||||
🧀|Cheddar|Cheddar cheese, from cow's milk|399|24.7|1.2|32.6|||||
🧀|Edam|Edam cheese, from cow's milk|320|25.7|0|24.4|||||
🧀|Mimolette jeune (moins de 6 mois d'affinage)|Mimolette cheese, young, from cow's milk (cured less than 6 months)|331|28.9|0|24.2|||||
🧀|Gouda|Gouda cheese, from cow's milk|369|24.7|0|30.2|||||
🧀|Mimolette demi-vieille (6 mois d'affinage minimum)|Mimolette cheese, half-old, from cow's milk (cured 6 months minimum)|371|30.6|0.8|27.5|||||
🧀|Mimolette vieille (12 mois d'affinage minimum)|Mimolette cheese, old, from cow's milk (cured 12 months minimum)|397|34|0|28.8|||||
🧀|Mimolette, sans précision|Mimolette cheese, from cow's milk|319|25.8|0|24.2|||||
🧀|Fromage à pâte pressée non cuite type maasdam, non allégé en matière grasse|Firm cheese, Maasdam-type, from cow's milk|359|25.5|0|28.4|||||
🧀|Mimolette extra-vieille (18 mois d'affinage minimum)|Mimolette cheese, extra old, from cow's milk (cured 18 months minimum)|402|33.7|1|29.5|||||
🧀|Morbier|Morbier cheese, from cow's milk|355|22.8|0|29.2|||||
🧀|Fromage de brebis à pâte pressée non cuite des Pyrénées, type tomme ou tome|Pyrénées firm cheese, from ewe's milk|393|22.3|0.7|33.6|||||
🧀|Saint-Nectaire, laitier|Saint-Nectaire cheese, from cow's milk, milk collected in many farms|333|21.7|0.9|27.2|||||
🥘|Raclette (fromage)|Raclette cheese, from cow's milk|342|23.4|0|27.5|||||
🧀|Saint-Nectaire, fermier|Saint-Nectaire cheese, from cow's milk, milk collected in an unique farm|360|22.3|1.2|29.8|||||
🧀|Saint-Nectaire, sans précision|Saint-Nectaire cheese, from cow's milk|342|23.5|0.5|27.5|||||
🧀|Saint-Paulin (fromage à pâte pressée non cuite demi-ferme)|Saint-Paulin, firm cheese, from cow's milk (semi-hard cheese)|327|22.3|0|26.4|||||
🧀|Tomme ou tome de vache|Tomme cheese, from cow's milk|364|21.6|3.4|29.4|||||
🧀|Tomme ou tome, allégée en matière grasse|Tomme cheese, reduced fat, around 13% fat|240|31|0|13.2|||||
🧀|Asiago|Asiago cheese, from cow's milk|356|32.1|0|25.6|||||
🧀|Tome des Bauges|Tomme cheese (PDO) from the French Bauges mountains, from cow's milk|381|26.6|0|30.8|||||
🧀|Tête de moine|Tete de Moine cheese (PDO), from cow's milk|415|26|0.5|34.5|||||
🥘|Raclette (fromage) fumée|Raclette cheese, from cow's milk, smoked|345|24.1|0.5|27.7|||||
🥘|Raclette (fromage), au poivre|Raclette cheese, from cow's milk, with pepper|350|24.5|0.5|28|||||
🧀|Gouda au cumin|Gouda cheese, with cumin seed, from cow's milk|378|24.1|0.6|31|||||
🧀|Tomme ou tome de Savoie|Tomme cheese, from cow's milk, from Savoy|361|23.5|1|29.2|||||
🧀|Tomme ou tome des Pyrénées|Tomme cheese, from cow's milk, from Pyrénées|340|22.1|0.7|27.9|||||
🥘|Raclette de Savoie (fromage)|Raclette cheese, from cow's milk, from Savoy|357|24.1|0|29.1|||||
🧀|Fromage à pâte pressée demi-cuite|Hard cheese, from cow's milk|359|25.6|0|28.8|||||
🧀|Fromage de chèvre à pâte pressée non cuite, type tomme ou tome ou gouda de chèvre|Firm cheese, from goat's milk|344|22.1|0.9|28.2|||||
🧀|Fromage fondu en tranchettes|Processed cheese, in slices, from cow's milk|246|14.1|5.3|18.5|||||
🧀|Spécialité fromagère fondue aromatisée en cubes pour l’apéritif (cubes de fromage fondu au lait de vache)|Processed cheese, from cow's milk, flavoured, in cubes, for aperitif|251|12.4|5.6|19.9|||||
🧀|Fromage fondu en portion (triangle), non enrichi|Processed cheese, from cow's milk, triangle, not fortified|238|11.2|8.5|17.6|||||
🧀|Fromage fondu en portion (triangle), enrichi en vitamines|Processed cheese, from cow's milk, triangle, fortified with vitamins|259|8|8.5|21.4|||||
🧀|Fromage fondu, allégé en matière grasse|Processed cheese, reduced fat, from cow's milk|134|11.5|4.6|7.4|||||
🧀|Fromage blanc fondu en portion (carré), non enrichi en vitamines|Processed cheese, from cow's milk, square, not fortified with vitamins|305|8.8|3|28.6|||||
🧀|Fromage blanc fondu en portion (carré ou bâtonnet), enrichi en vitamines|Processed cheese, from cow's milk, square or on stick, fortified with vitamins|305|8.4|3.4|28.7|||||
🧀|Crème de camembert|Camembert cream (processed cheese), from cow's milk|267.8|11.2|4|23|||||
🧀|Cancoillotte (spécialité fromagère fondue)|Cancoillotte (processed cheese), from cow's milk|151|13.8|0.5|10.5|||||
🧀|Spécialité fromagère fondante au fromage blanc et aux noix|Processed cheese with fresh cream cheese and walnuts, from cow's milk|311|11.2|2.5|28.5|||||
🧀|Snack pour enfants à base de fromage fondu et de gressins|Processed cheese snack , from cow's milk, with breadsticks, for children|298|9.8|24|17.9|||||
🧀|Spécialité fromagère non affinée en coque, enrichie en vitamines|Uncured soft cheese, spreadable, in a shell, fortified with vitamins, from cow's milk|242|5.5|3.5|22.9|||||
🧀|Brocciu ou brucciu corse, fromage à base de lactosérum de brebis et/ou de chèvre non affiné|Brocciu cheese from goat or ewe's whey|173.8|10.2|4|13|||||
🧀|Fromage type feta, au lait de vache 100%|Feta-type cheese, 100% from cow's milk|273|15.4|1.2|22.6|||||
🧀|Fromage type feta, au lait de brebis 100%|Feta or Feta-type cheese, 100% from ewe's milk|264.7|16.3|0.8|21.8|||||
🧀|Fromage type feta, au lait de vache 100%, à l'huile et aux aromates|Feta-type cheese, 100% from cow's milk, in oil and spices|283|17.6|0.2|23.4|||||
🧀|Bouchée apéritive de fromage au lait de vache non affiné, fourrée ou enrobée|Finger-food cheese from cow's milk, filled or coated|274|11.3|2.9|24|||||
🧀|Feta, au lait de brebis 70% minimum et lait de chèvre 30% maximum|Feta cheese, 70% min. from ewe's milk, 30% min. from goat's milk|284|15.1|0.5|24.3|||||
🧀|Fromage type feta, au lait de vache 100%, à l'huile et aux aromates, égoutté|Feta-type cheese, 100% from cow's milk, in oil and spices, drained|550.4|9.8|0.5|56.6|||||
🧀|Fromage frais ou spécialité fromagère non affinée, nature, à tartiner, en barquette, non allégée en matière grasse|Uncured soft cheese, spreadable, plain, in tray, from cow's milk|225|6.2|3.3|20.7|||||
🧀|Fromage frais ou spécialité fromagère non affinée, nature, à tartiner, en barquette, allégée en matière grasse|Uncured soft cheese, spreadable, plain, in tray, reduced fat, from cow's milk|133|10.8|5.1|7.5|||||
🧀|Fromage frais ou spécialité fromagère non affinée, ail et fines herbes, à tartiner, non allégée en matière grasse|Uncured soft cheese, spreadable, flavoured with garlic and herbs), from cow's milk|320|8|2.7|30.8|||||
🧀|Brousse (fromage de brebis frais au lactosérum)|Brousse (uncured cheese from ewes' milk)|142|9.4|4.8|9.4|||||
🧀|Burrata|Burrata, from cow's milk|259|10.8|0.9|23.4|||||
🧀|Fromage frais ou spécialité fromagère non affinée, olives, figues et noix, etc (autre que ail et fines herbes), à tartiner, non allégée en matière grasse|Uncured soft cheese, spreadable, flavoured, olives or fig and nuts (other than garlic and herbs), from cow's milk|302.8|6.8|4.1|28.8|||||
🧀|Fromage à effilocher ou à dérouler|Processed cheese, to unroll or to shred, from cow's milk|307|23.8|2.7|22.4|||||
🧀|Fromage frais ou spécialité fromagère non affinée, ail et fines herbes, à tartiner, allégée en matière grasse|Uncured soft cheese, spreadable, reduced fat, from cow's milk, flavoured (ex : garlic and herbs)|147.2|3.1|4.5|13|||||
🧀|Fromage de chèvre frais, type palet, crottin ou bûchette|Cheese, fresh, from goat's milk,|194|12|2.5|15.2|||||
🧀|Fromage de chèvre à tartiner, nature|Cheese, from goat's milk, spreadable, plain|161|10.8|2.4|12.2|||||
🧀|Fromage de lactosérum de brebis|Cheese, from ewe's whey|190|10.1|4.3|14.8|||||
🧀|Mascarpone|Mascarpone cheese, from cow's milk|369|6|3.1|37|||||
🧀|Ricotta|Ricotta cheese, from cow's milk|145.2|8.1|4.1|10.7|||||
🧀|Mozzarella au lait de vache|Mozzarella cheese, from cow's milk|227|16.5|0.7|17.7|||||
🧀|Mozzarella au lait de bufflonne ou buflesse ('di bufala')|Mozzarella cheese, from buffala's milk|260|14.5|0.2|22.3|||||
🧀|Spécialité végétale type fromage à tartiner, au soja, préemballée|Plant-based spread-cheese type, with soybean, prepacked|174|11.7|1.1|13.1|||||
🧀|Spécialité végétale type fromage, à la noix de cajou, préemballée|Plant-based cheese, with cashew, prepacked|441|14.5|15.2|35.3|||||
🧀|Spécialité végétale type fromage en tranche ou râpé, sans soja, préemballée|Plant-based cheese, without soybean, prepacked|271|0.2|21.2|20.1|||||
🥛|Crème ou spécialité à base de crème légère, sans précision sur la teneur en matière grasse (aliment moyen)|Cream and similar, fat content unknown (average)|248|2.5|2.9|25|||||
🥛|Crème ou spécialité à base de crème légère, sans précision sur la teneur en matière grasse, fluide (aliment moyen)|Cream and similar, fat content unknown, fluid (average)|244|2.5|4|24.2|||||
🥛|Crème ou spécialité à base de crème légère, sans précision sur la teneur en matière grasse, épaisse ou semi-épaisse (aliment moyen)|Cream and similar, fat content unknownthick or semi-thick (average)|165|2.7|4.5|14.7|||||
🥛|Crème 30% MG, épaisse, rayon frais|Cream 30% fat, thick, refrigerated|285|2.3|1.4|29.9|||||
🥛|Crème d'Isigny, >= 35% MG|Cream, from Isigny, >= 35% fat|382|2.5|3|40|||||
🥛|Crème 30% MG, semi-épaisse, UHT|Cream 30% fat, semi-thick, UHT|294|2.5|1.9|30.7|||||
🥛|Crème 30% MG, fluide, UHT|Cream 30% fat, liquid, UHT|293|2.2|3.7|30|||||
🥛|Crème chantilly, sous pression, UHT|Whipped cream, aerosol, UHT|305|2.1|10.6|28.2|||||
🥛|Crème 12 à 25% MG, légère, semi-épaisse, UHT|Cream, 12-25% fat, light, semi-thick, UHT|189|2.8|4.3|17.6|||||
🥛|Crème 12 à 25% MG, légère, épaisse, rayon frais|Cream, 12-25% fat, light, thick, refrigerated|162|2.6|4.5|14.4|||||
🥛|Spécialité à base de crème légère 4-5% MG, fluide ou épaisse|Cream based preparation, light, 5% fat, fluid or thick|75|3.1|4.5|5|||||
🥛|Spécialité à base de crème légère 4% MG environ, fluide ou épaisse|Cream based preparation, light, about 4% fat, fluid or thick|73.2|3.2|5.3|4.3|||||
🥛|Spécialité culinaire à base de crème et d'aromates 19% MG, à cuisiner|Cream based preparation with aromatic herbs 19% fat, to cook|195|3.1|3|19|||||
🥛|Spécialité culinaire à base de crème légère et d'aromates 12% MG, à cuisiner|Cream based preparation with aromatic herbs 12% fat, to cook|128|3.1|2|12|||||
🥛|Crème 12 à 20% MG, légère, fluide, rayon frais|Cream, 12-20% fat, light, fluid, refrigerated|173|3|4.3|16|||||
💧|Eau minérale, embouteillée, faiblement minéralisée (aliment moyen)|Mineral sparkling water, bottled, lightly mineralized (average)|0|0|0|0|||1||
💧|Eau minérale (aliment moyen)|Water, mineral (average)|0|0|0|0|||1||
💧|Eau minérale, embouteilée, plate (aliment moyen)|Mineral still water, bottled (average)|0|0|0|0|||1||
💧|Eau minérale, embouteilée, gazeuse (aliment moyen)|Mineral sparkling water, bottled (average)|0|0|0|0|||1||
💧|Eau du robinet|Water, municipal|0|0|0|0|||1||
💧|Eau de source gazeuse ou plate|Spring water, bottled|0|0|0|0|||1||
💧|Eau minérale Abatilles, embouteillée, plate, faiblement minéralisée (Arcachon, 33)|Mineral still water (Abatilles), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Aix-les-Bains, embouteillée, plate, faiblement minéralisée (Aix-les-Bains, 73)|Mineral still water (Aix-les-Bains), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Aizac, embouteillée, gazeuse, faiblement minéralisée (Aizac, 07)|Mineral sparkling water (Aziac), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Amanda, embouteillée, plate, riche en sels minéraux (St-Amand, 59)|Mineral still water (Amanda), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Arcens, embouteillée, gazeuse, moyennement minéralisée (Arcens, 07)|Mineral sparkling water (Arcens), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Ardesy, embouteillée, gazeuse, riche en sels minéraux (Ardes, 63)|Mineral sparkling water (Ardesy), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Celtic, embouteillée, gazeuse ou plate, très faiblement minéralisée (Niederbronn, 67)|Mineral water (Celtic), bottled, very lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Chambon, embouteillée, plate, faiblement minéralisée (Chambon, 45)|Mineral still water (Chambon), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Chantemerle, embouteillée, plate, faiblement minéralisée (Le Pestrin, 07)|Mineral still water (Chantemerle), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Chateauneuf, embouteillée, gazeuse, riche en sels minéraux (Chateauneuf, 63)|Mineral sparkling water (Chateauneuf), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Chateldon, embouteillée, gazeuse, riche en sels minéraux (Chateldon, 63)|Mineral sparkling water (Chateldon), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Clos de l'Abbaye, embouteillée, plate, moyennement minéralisée (St-Amand, 59)|Mineral still water (Clos de l'Abbaye), bottled, averagely mineralized|0.1|0|0|0|||1||
💧|Eau minérale Contrex, embouteillée, plate, riche en sels minéraux (Contrexéville, 88)|Mineral still water (Contrex), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Dax, embouteillée, plate, moyennement minéralisée (Dax, 40)|Mineral still water (Dax), bottled, averagely mineralized|0.3|0|0.1|0|||1||
💧|Eau minérale Didier, embouteillée, gazeuse, riche en sels minéraux (Martinique)|Mineral sparkling water (Didier), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Didier, embouteillée, plate, riche en sels minéraux (Martinique)|Mineral still water (Didier), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Evian, embouteillée, plate, faiblement minéralisée (Evian, 74)|Mineral still water (Evian), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Hépar, embouteillée, plate, riche en sels minéraux (Vittel, 88)|Mineral still water (Hépar), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Hydroxydase, embouteillée, gazeuse, riche en sels minéraux (Le Breuil sur Couze, 63)|Mineral sparkling water (Hydroxydase), bottled, strongly mineralized|1|0|0|0|||1||
💧|Eau minérale Vernière, embouteillée, gazeuse, moyennement minéralisée (Les Aires, 34)|Mineral sparkling water (Vernière), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Luchon, embouteillée, plate, faiblement minéralisée (Luchon, 31)|Mineral still water (Luchon), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Mont-Roucous, embouteillée, plate, très faiblement minéralisée (Lacaune, 81)|Mineral water (Mont-Roucous, bottled, very lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Orée du bois, embouteillée, plate, moyennement minéralisée (St-Amand, 59)|Mineral water (Orée du bois), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Orezza, embouteillée, gazeuse, moyennement minéralisée (Rapaggio, 20B)|Mineral sparkling water (Orezza), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Parot, embouteillée, gazeuse, moyennement minéralisée (St-Romain-le-Puy, 42)|Mineral sparkling water (Parot), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Plancoet, embouteillée, gazeuse ou plate, faiblement minéralisée (Plancoet, 22)|Mineral water (Plancoet), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Propiac, embouteillée, plate, riche en sels minéraux (Propiac, 26)|Mineral still water (Propiac), bottled, strongly mineralized|0.9|0|0|0|||1||
💧|Eau minérale Puits St-Georges, embouteillée, gazeuse, moyennement minéralisée (St-Romain-le-Puy, 42)|Mineral sparkling water (Puits St Georges), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Quézac, embouteillée, gazeuse, moyennement minéralisée (Quézac, 48)|Mineral sparkling water (Quézac), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Reine des basaltes, embouteillée, gazeuse, moyennement minéralisée (Asperjoc, 07)|Mineral sparkling water (Reine des basaltes), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Rozana, embouteillée, gazeuse, riche en sels minéraux (Beauregard, 63)|Mineral sparkling water (Rozana), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Sail-les-Bains, embouteillée, plate, faiblement minéralisée (Sail-les-Bains, 42)|Mineral still water (Sail-les-Bains), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Salvetat, embouteillée, gazeuse, moyennement minéralisée (La Salvetat, 34)|Mineral sparkling water (Salvetat), bottled, averagely mineralized|0.1|0|0|0|||1||
💧|Eau minérale St-Amand, embouteillée, gazeuse ou plate, moyennement minéralisée (St-Amand, 59)|Mineral water (St-Amand), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale St-Antonin, embouteillée, plate, riche en sels minéraux (St-Antonin-Noble-Val, 82)|Mineral still water (St-Antonin), bottled, strongly mineralized|0.1|0|0|0|||1||
💧|Eau minérale St-Diéry, embouteillée, gazeuse, riche en sels minéraux (St-Diéry, 63)|Mineral sparkling water (St-Diéry), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Ste-Marguerite, embouteillée, gazeuse, moyennement minéralisée (St-Maurice, 63)|Mineral sparkling water (Ste-Marguerite), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale St-Yorre, embouteillée, gazeuse, riche en sels minéraux (Saint-Yorre, 03)|Mineral sparkling water (St-Yorre), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Thonon, embouteillée, plate, faiblement minéralisée (Thonon, 74)|Mineral still water (Thonon), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Vals-Vivaraise, embouteillée, gazeuse, moyennement minéralisée (Vals, 07)|Mineral sparkling water (Vals-Vivaraise), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Ventadour, embouteillée, gazeuse, faiblement minéralisée (Le Pestrin, 07)|Mineral sparkling water (Ventadour), bottled, lightly mineralized|0.1|0|0|0|||1||
💧|Eau minérale Vernet, embouteillée, gazeuse, faiblement minéralisée (Prades, 07)|Mineral sparkling water (Vernet), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Vichy Célestins, embouteillée, gazeuse, riche en sels minéraux (Saint-Yorre, 03)|Mineral sparkling water (Vichy Célestins), bottled, strongly mineralized|0.1|0|0|0|||1||
💧|Eau minérale Vittel, embouteillée, plate, moyennement minéralisée (Vittel, 88)|Mineral still water (Vittel), bottled, averagely mineralized|0.1|0|0|0|||1||
💧|Eau minérale Volvic, embouteillée, plate, faiblement minéralisée (Volvic, 63)|Mineral still water (Volvic), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Volvic active, embouteillée, gazeuse, faiblement minéralisée (Volvic, 63)|Mineral sparkling water (Volvic active), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Wattwiller, embouteillée, gazeuse ou plate, faiblement minéraliséee (Wattwiller, 68)|Mineral water (Wattwiller), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Perrier, embouteillée, gazeuse, faiblement minéralisée (Vergèse, 30)|Mineral sparkling water (Perrier), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Badoit, embouteillée, gazeuse, moyennement minéralisée (St-Galmier, 42)|Mineral sparkling water (Badoit), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Avra, embouteillée, plate, faiblement minéralisée (Grèce)|Mineral still water (Avra), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Beckerich, embouteillée, plate, faiblement minéralisée (Luxembourg)|Mineral still water (Beckerich), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Chaudfontaine, embouteillée, plate, faiblement minéralisée (Belgique)|Mineral still water (Chaudfontaine), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Christinen Brunnen, embouteillée, plate, moyennement minéralisée (Allemagne)|Mineral still water (Christinen Brunnen), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Courmayeur, embouteillée, plate, riche en sels minéraux (Italie)|Mineral still water (Courmayer), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Levissima, embouteillée, plate, faiblement minéralisée (Italie)|Mineral still water (Levissima), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Luso, embouteillée, plate, très faiblement minéralisée (Portugal)|Mineral still water (Luso), bottled, very lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Néro, embouteillée, plate, faiblement minéralisée (Grèce)|Mineral still water (Néro), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Penacova, embouteillée, plate, très faiblement minéralisée (Portugal)|Mineral still water (Penacova), bottled, very lightly mineralized|0|0|0|0|||1||
💧|Eau minérale San Bernardo, embouteillée, gazeuse ou plate, très faiblement minéralisée (Italie)|Mineral water (San Bernardo), bottled, very lightly mineralized|0|0|0|0|||1||
💧|Eau minérale San Pellegrino, embouteillée, gazeuse, moyennement minéralisée (Italie)|Mineral sparkling water (San Pellegrino), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Spa-Reine, embouteillée, gazeuse ou plate, moyennement minéralisée (Belgique)|Mineral water (Spa-Reine), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale Valvert, embouteillée, plate, faiblement minéralisée (Belgique)|Mineral still water (Valvert), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Appollinaris, embouteillée, plate, riche en sels minéraux (Allemagne)|Mineral still water (Appollinaris), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale Biovive, embouteillée, plate, faiblement minéralisée (Dax, 40)|Mineral still water (Biovive), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale La Cairolle, embouteillée, plate, riche en sels minéraux (Les Aires, 34)|Mineral still water (La Cairolle), bottled, strongly mineralized|0.4|0|0.1|0|||1||
💧|Eau minérale Cilaos, embouteillée, gazeuse, riche en sels minéraux (Cilaos, 974)|Mineral sparkling water (Cilaos), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale La Française, embouteillée, plate, riche en sels minéraux (Propiac, 26)|Mineral still water (La Française), bottled, strongly mineralized|0.5|0|0|0|||1||
💧|Eau minérale Montcalm, embouteillée, plate, très faiblement minéralisée (Auzat, 09)|Mineral still water (Montcalm), bottled, very lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Montclar, embouteillée, plate, faiblement minéralisée (Montclar, 04)|Mineral still water (Montclar), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Nessel, embouteillée, gazeuse, moyennement minéralisée (Soultzmatt, 68)|Mineral sparkling water (Nessel), bottled, averagely mineralized|0.3|0|0.1|0|||1||
💧|Eau minérale Ogeu, embouteillée, gazeuse, faiblement minéralisée (Ogeu-les-Bains, 64)|Mineral sparkling water (Ogeu), bottled, lightly mineralized|0.1|0|0|0|||1||
💧|Eau minérale Ogeu, embouteillée, plate, faiblement minéralisée (Ogeu-les-Bains, 64)|Mineral still water (Ogeu), bottled, lightly mineralized|0.1|0|0|0|||1||
💧|Eau minérale Prince Noir, embouteillée, plate, riche en sels minéraux (St-Antonin-Noble-Val, 82)|Mineral still water (Prince Noir), bottled, strongly mineralized|0|0|0|0|||1||
💧|Eau minérale St-Alban, embouteillée, gazeuse, moyennement minéralisée (St-Alban, 42)|Mineral sparkling water (St-Alban), bottled, averagely mineralized|0|0|0|0|||1||
💧|Eau minérale St-Géron, embouteillée, gazeuse, moyennement minéralisée (St-Géron, 43)|Mineral sparkling water (St-Géron), bottled, averagely mineralized|0.3|0|0.1|0|||1||
💧|Eau minérale St-Michel-de-Mourcairol, embouteillée, gazeuse, moyennement minéralisée (Les Aires, 34)|Mineral sparkling water (St-Michel-de-Mourcairol), bottled, averagely mineralized|0.3|0|0.1|0|||1||
💧|Eau minérale Treignac, embouteillée, plate, très faiblement minéralisée (Treignac, 19)|Mineral still water (Treignac), bottled, very lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Vals, embouteillée, gazeuse, moyennement minéralisée (Vals-les-Bains, 07)|Mineral sparkling water (Vals), bottled, averagely mineralized|0.1|0|0|0|||1||
💧|Eau minérale Vauban, embouteillée, plate, moyennement minéralisée (St-Amand-les-Eaux, 59)|Mineral still water (Vauban), bottled, averagely mineralized|0.3|0|0.1|0|||1||
💧|Eau minérale Mont-Blanc, embouteillée, plate, faiblement minéralisée (Italie)|Mineral still water (Montblanc), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Eden (La Goa), embouteillée, plate, faiblement minéralisée (Suisse)|Mineral still water (Eden La Goa), bottled, lightly mineralized|0|0|0|0|||1||
💧|Eau minérale Velleminfroy, embouteillée, gazeuse ou plate, riche en sels minéraux (Chatenois, 70)|Mineral water (Velleminfroy), bottled, strongly mineralized|0|0|0|0|||1||
🧃|Jus d'ananas, à base de concentré|Pineapple juice, from concentrate|52.3|0.4|11.9|0.1|||1||
🧃|Jus multifruit, pur jus, multivitaminé|Multifruit juice, pure juice, multivitamin|48.4|0.5|11.3|0.1|||1||
🧃|Jus de fruits (aliment moyen)|Fruit juice (average)|46.8|0.5|10.2|0.1|||1||
🧃|Jus de carotte, pur jus|Carrot juice, pure juice|29.4|0.4|6.5|0.1|||1||
🧃|Jus de citron, fait maison|Lemon juice, homemade|28.6|0.3|2.5|0.2|||1||
🧃|Jus multifruit, base orange, multivitaminé|Multifruit juice, orange base, multivitamin|45.5|0.2|11.3|0.8|||1||
🧃|Jus d'orange, à base de concentré|Orange juice, from concentrate|45.6|0.6|9.6|0.1|||1||
🧃|Jus d'orange, frais|Orange juice, fresh|44.8|0.7|9.2|0.2|||1||
🧃|Jus de pomme, à base de concentré|Apple juice, from concentrate|48.5|0.2|11.3|0.1|||1||
🧃|Jus de pamplemousse (pomélo), à base de concentré|Grapefruit juice, from concentrate|40.9|0.5|8.4|0.1|||1||
🧃|Jus de raisin, pur jus|Grape juice, pure juice|69.2|0.2|16.3|0.1|||1||
🧃|Jus de grenade, pur jus|Pomegranate juice, pure juice|54|0.1|12.7|0.3|||1||
🧃|Jus de pruneau|Prune juice|77.4|0.4|18.7|0|||1||
🧃|Jus de raisin, à base de concentré|Grape juice, from concentrate|67.1|0.3|16|0.1|||1||
🧃|Jus de mangue, frais|Mango juice, fresh|38.8|0.2|9.5|0|||1||
🧃|Jus de fruit de la passion ou maracudja, frais|Passion fruit juice, fresh|61.7|0.7|14.3|0.2|||1||
🧃|Jus de pamplemousse (pomélo), frais|Grapefruit juice, fresh|43.7|0.5|9.1|0.1|||1||
🧃|Jus de tomate, pur jus, salé à 3 g/L|Tomato juice, pure juice, 3 g salt/L|23.2|0.9|4.1|0.2|||1||
🧃|Jus de pamplemousse (pomelo), pur jus|Grapefruit juice, pure juice|42.5|0.5|8.9|0.1|||1||
🧃|Jus de citron, pur jus|Lemon juice, pure juice|29.4|0.4|6.1|0.3|||1||
🧃|Jus de citron vert, frais|Lime juice, fresh|9.9|0.4|1.7|0.1|||1||
🧃|Jus de citron vert, pur jus|Lime juice, pure juice|25.7|0.2|1.7|0.2|||1||
🧃|Jus de tomate, pur jus, salé à 6 g/L|Tomato juice, pure juice, 6 g salt/L|20.1|0.9|3.3|0.1|||1||
🧃|Jus multifruit, à base de jus et purée de fruits|Multifruit juice, juice and fruit puree|49.1|0.5|11.5|0.1|||1||
🧃|Jus de clémentine ou mandarine, pur jus|Mandarin or clementine juice, pure juice|46.7|0.7|10.4|0.1|||1||
🧃|Jus multifruit, pur jus, standard|Multifruit juice, pure juice, standard|46.5|0.2|11.2|0.3|||1||
🧃|Jus multifruit, base raisin, standard|Multifruit juice, grape base, standard|54.6|0.5|13|0|||1||
🧃|Jus multifruit, base orange, standard|Multifruit juice, orange base, standard|46.8|0.7|10.4|0.2|||1||
🧃|Jus de grenade, frais|Pomegranate juice, fresh|47.2|0.2|11.6|0|||1||
🧃|Jus de cerise des Antilles ou d'acérola, frais|Acerola juice, fresh|22.9|0.4|4.5|0.3|||1||
🧃|Jus multifruit, base pomme, standard|Multifruit juice, apple base, standard|49.9|0.3|12.2|0.1|||1||
🧃|Jus multifruit, base pomme, multivitaminé|Multifruit juice, apple base, multivitamin|41.9|0.3|10.1|0.1|||1||
🧃|Jus de fruit(s) et de légume(s), pur jus|Fruit and vegetable juice, pure juice|42.8|0.8|9.5|0|||1||
🧃|Jus de tomate, pur jus (aliment moyen)|Tomato juice, pure juice (average)|21.7|0.9|3.7|0.1|||1||
🧃|Jus multifruit, à base de concentré, standard|Multifruit juice, from concentrate, standard|49.6|0.5|11.2|0.1|||1||
🧃|Jus d'orange, pur jus|Orange juice, pure juice|45.4|0.6|9.6|0.1|||1||
🧃|Jus multifruit, à base de concentré, multivitaminé|Multifruit juice, from concentrate, multivitamin|45.5|0.3|10.8|0.1|||1||
🧃|Jus de fruits, pur jus (aliment moyen)|Fruit juice, pure juice (average)|46.6|0.5|10.2|0.1|||1||
🧃|Jus d'ananas, pur jus|Pineapple juice, pure juice|52.9|0.4|12.1|0.1|||1||
🧃|Jus de pomme, pur jus|Apple juice, pure juice|48.9|0.2|11.4|0.1|||1||
🧃|Jus de légumes, pur jus (aliment moyen)|Vegetable juice, pure juice (average)|24.3|0.7|4.7|0.1|||1||
🧃|Jus de fruits, à base de concentré (aliment moyen)|Fruit juice, from concentrate (average)|47.6|0.6|10.4|0.1|||1||
🧃|Jus d'orange sanguine, pur jus|Blood orange juice, pure juice|45.6|0.6|10.2|0.1|||1||
🧃|Jus de canneberge ou cranberry|Cranberry juice|49.8|0|12.1|0.1|||1||
🍹|Smoothie, sans précision sur la teneur en fruits et les ingrédients autres que fruits|Smoothie, no precision on fruit content and other ingredients|60.2|0.6|12.9|0.3|||1||
🍹|Nectar multifruit, base pomme, standard|Multifruit nectar, apple base, standard|41.1|0.3|10|0.1|||1||
🍹|Nectar multifruit, base pomme, multivitaminé|Multifruit nectar, apple base, multivitamin|36.4|0.1|9.1|0.1|||1||
🍹|Nectar de fraise|Strawberry nectar|47.5|0.3|11.3|0.1|||1||
🍹|Nectar d'abricot|Apricot nectar|58.6|0.2|13.7|0|||1||
🍹|Nectar de papaye|Papaya nectar|58.9|0.2|13.9|0.1|||1||
🍹|Nectar de poire|Pear nectar|62.5|0.2|14.8|0|||1||
🍹|Nectar multifruit, multivitaminé|Multifruit nectar, multivitamin|47.2|0.2|11.3|0.1|||1||
🍹|Nectar multifruit, standard|Multifruit nectar, standard|49.7|0.3|11.5|0.1|||1||
🍹|Nectar multifruit, base orange, multivitaminé|Multifruit nectar, orange base, multivitamin|42.6|0.4|10.3|0.1|||1||
🍹|Nectar multifruit, base orange, standard|Multifruit nectar, orange base, standard|50.2|0.2|11.9|0.1|||1||
🍹|Nectar, avec édulcorants, allégé en sucres|Fruit nectar, with sweetener(s), reduced sugar|23.2|0.2|5.5|0|||1||
🍹|Nectar de pomme|Apple nectar|44.9|0.1|10.9|0.1|||1||
🍹|Nectar de fruit de la passion ou maracuja|Passion fruit nectar|68|0.3|15.2|0.1|||1||
🍹|Nectar de banane|Banana nectar|53.8|0.2|12.8|0|||1||
🍹|Nectar de goyave|Guava nectar|48|0.1|10.9|0.2|||1||
🍹|Nectar de mangue|Mango nectar|52.1|0.2|11.3|0.1|||1||
🍹|Nectar de pêche|Peach nectar|50.3|0.2|12.1|0.1|||1||
🍹|Nectar d'ananas|Pineapple nectar|52.4|0.1|13|0|||1||
🍹|Nectar d'orange|Orange nectar|41.6|0.3|9.2|0.1|||1||
🥤|Boisson gazeuse aromatisée, sans fruit, sans sucres ajoutés, avec édulcorants|Carbonated beverage or soft drink, without fruit , no added sugars and with sweetener(s)|0.2|0|0.1|0|||1||
🍹|Cocktail ou boisson apéritive sans alcool à base de jus de fruits sans sirop|Cocktail, alcohol-free (juices based cocktail without syrup)|42.8|0|10.7|0|||1||
🍋|Limonade, sucrée|Lemonade, with sugar(s)|33|0|8.2|0|||1||
🥤|Boisson à l'eau minérale ou de source, aromatisée, sucrée|Bottled water, flavoured, with sugar(s)|16.2|0|4|0|||1||
🥤|Tonic ou bitter, sans sucres ajoutés, avec édulcorants|Tonic drink, no added sugars, with sweetener(s)|0.2|0|0.1|0|||1||
🥤|Tonic ou bitter, sucré, avec édulcorants|Tonic drink, with sugar(s) and sweetener(s)|22.2|0|5.5|0|||1||
🥤|Boisson au thé, aromatisée, sucrée, avec édulcorants|Still soft drink with tea extract, with sugar(s) and sweetener(s)|17.1|0|4.2|0|||1||
🍋|Limonade, sucrée, avec édulcorants|Lemonade, with sugar(s) and with sweetener(s)|8|0|2|0|||1||
🥤|Cola, sucré|Cola, with sugar(s)|40.1|0|10|0|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits >= 10% et < 50%), sucrée|Carbonated beverage or fruit soft drink , fruit content >= 10% and < 50%, with sugar(s)|46.4|0|11.3|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits < 10%), sans sucres ajoutés, avec édulcorants|Still soft drink, fruit content <10%, no added sugars and with sweetener(s)|4.1|0.1|1|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits < 10%), sucrée|Still soft drink, fruit content <10%, with sugar(s)|25.6|0.1|6.4|0.1|||1||
🥤|Boisson plate aux fruits (teneur en fruits >= 10% et < 50%), sucrée, avec édulcorants|Still soft drink, fruit content >= 10% and < 50%, with sugar(s) and with sweetener(s)|23.3|0.1|5.8|0.1|||1||
🍵|Kombucha, préemballé|Kombucha, prepacked|6.6|0.2|1.4|0.3|||1||
🥤|Boisson gazeuse aromatisée, sans fruit, sucrée|Carbonated beverage or soft drink, without fruit, with sugar(s)|34.5|0|8.3|0|||1||
🥤|Boisson à l'eau minérale ou de source, aromatisée, sans sucres ajoutés, sans édulcorants|Bottled water, flavoured, no added sugars and no sweetener(s)|0.1|0|0|0|||1||
🥤|Boisson rafraîchissante sans alcool (aliment moyen)|Non-alcoholic beverage (average)|27.9|0.1|6.9|0|||1||
🥤|Boisson à l'eau minérale ou de source, aromatisée, sans sucres ajoutés, avec édulcorants|Bottled water, flavoured, no added sugars and with sweetener(s)|0|0|0|0|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits < 10%), sucrée, avec édulcorants|Carbonated beverage or fruit soft drink, fruit content < 10% , with sugar(s) and with sweetener(s)|27.2|0|6.8|0|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits >= 10% et < 50%), sucrée, avec édulcorants|Carbonated beverage or fruit soft drink, fruit content >= 10% and < 50%, with sugar(s) and with sweetener(s)|28.1|0|6.9|0|||1||
🍋|Limonade, sans sucres ajoutés, avec édulcorants|Lemonade, no added sugars, with sweetener(s)|0.5|0|0.1|0|||1||
🥤|Cola, sucré, avec édulcorants|Cola, with sugar(s) and with sweetener(s)|24.3|0|6.1|0|||1||
🍋|Diabolo (limonade et sirop), sucré|Lemonade with syrupwith sugar(s)|33.9|0.1|8.4|0|||1||
🥤|Boisson gazeuse aux fruits (teneur en jus non spécifiée), sucrée (aliment moyen)|Carbonated beverage or fruit soft drink (fruit juice content unknown), with sugar(s) (average)|44.6|0|10.9|0|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits < 10%), sucrée|Carbonated beverage or fruit soft drink, fruit content < 10% , with sugar(s)|33.6|0|8.4|0|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits < 10%), à teneur réduite en sucres|Carbonated beverage or fruit soft drink, fruit content <10%, reduced sugar|28.7|0|7.2|0.1|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits >= 10% et < 50%), sans sucres ajoutés, avec édulcorants|Carbonated beverage or fruit soft drink, fruit content >= 10% and < 50%, no added sugars and with sweetener(s)|3.7|0|0.9|0|||1||
🥤|Boisson préparée à partir de boisson concentrée à diluer type menthe, fraise, etc, sans sucres ajoutés, avec édulcorants, type 'sirop 0%', diluée dans l'eau|Preparation for beverage diluted in water (eg. mint, strawberry etc.), no added sugars, with sweetener(s), type syrup 0%|6|0.2|1.5|0|||1||
🥤|Boisson préparée à partir de sirop à diluer type menthe, fraise, etc, sucré, dilué dans l'eau|Syrup (eg. Mint, strawberry etc.), with sugar(s), diluted in water|31.2|0.1|7.7|0|||1||
🥤|Cola, sans sucres ajoutés, avec édulcorants|Cola, without added sugars and with sweetener(s)|1|0|0.2|0|||1||
🥤|Boisson au thé, aromatisée, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Still soft drink with tea extract, sugar and sweetener contents unknown (average)|21.1|0|5.3|0|||1||
🥤|Cola, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Cola, sugar(s) and sweetener(s) content unknown (average)|27.5|0|6.9|0|||1||
🥤|Boisson au thé, aromatisée, à teneur réduite en sucres|Still soft drink with tea extract, flavoured, reduced sugar|14.9|0|3.8|0|||1||
🥤|Boisson au thé, aromatisée, sans sucres ajoutés, avec édulcorants|Still soft drink with tea extract, flavoured, no added sugars and with sweetener(s)|0.5|0|0.2|0|||1||
🥤|Cola, sucré, sans caféine|Cola, with sugar(s) and without caffeine|40.9|0.1|10.2|0.1|||1||
🥤|Cola, sans sucres ajoutés, avec édulcorants, sans caféine|Cola, without added sugars, with sweetener(s) and no caffeine|0.1|0.1|0.1|0.1|||1||
🥤|Boisson au thé, aromatisée, sucrée|Still soft drink with tea extract, flavoured, with sugar(s)|23.2|0|5.8|0|||1||
🥤|Boisson gazeuse aromatisée, sans fruit, sucrée, avec édulcorants|Carbonated beverage or soft drink, without fruit, with sugar(s) and with sweetener(s)|22.4|0|5.6|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits < 10%), sucrée, rayon frais, enrichie en vitamine(s)|Still soft drink, fruit content <10%, with sugar(s), refrigerated fortified with vitamin(s)|33.7|0|8.4|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits >= 10% et < 50%), sucrée, enrichie en vitamine(s)|Still soft drink, fruit content >= 10% and < 50%, with sugar(s), fortified with vitamin(s)|38|0|9.5|0|||1||
🧃|Boisson aux fruits avec de la purée de fruits type smoothie (teneur en fruits >=50%), enrichie en vitamine(s)|Still soft drink, with fruit puree, smoothie type, fruit content >= 50%, fortified with vitamin(s)|51.3|0.5|11.5|0.5|||1||
🥤|Boisson plate aux fruits (teneur en fruits >= 50%), rayon ambiant, enrichie en vitamine(s)|Still soft drink, fruit content >= 50%, room temperature, fortified with vitamin(s)|45.1|0.2|10.9|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits >= 50%), rayon ambiant|Still soft drink, fruit content >= 50%, room temperature|41.7|0.2|10|0.1|||1||
🍋|Citronnade, boisson plate au citron (teneur en fruits >= 10% et < 50%), sucrée|Still soft drink, lemonade, fruit content >= 10% and < 50%, with sugar(s)|23.2|0|5.8|0|||1||
🧃|Boisson aux fruits avec de la purée de fruits type smoothie (teneur en fruits >= 50%), sans sucres ajoutés, rayon frais|Still soft drink, with fruit puree, smoothie type, fruit content >= 50%, no added sugars, refrigerated|67.5|0.8|12.1|1.4|||1||
🥤|Boisson plate aux fruits (teneur en fruits >= 10% et < 50%), à teneur réduite en sucres|Still soft drink, fruit content >= 10% and < 50%, reduced sugar|18.8|0.2|4.7|0.2|||1||
🥤|Boisson plate aux fruits (teneur en fruits >= 10% et < 50%), sans sucres ajoutés|Still soft drink, fruit content >= 10% and < 50%, no added sugars|13|0.1|3.2|0|||1||
🥤|Boisson à l'aloe vera, sucrée|Aloe vera beverage, with sugar(s)|32.9|0.1|8.1|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits non spécifiée), sucrée|Still soft drink, fruit content unknown, with sugar(s)|45.8|0.1|11.2|0.1|||1||
🥤|Boisson plate au(x) fruits et au(x) légume(s)|Fruit and vegetable beverage|42.9|0.3|10|0.1|||1||
🥛|Kéfir d'eau et de fruits, préemballé|Water kefir or Tibicos, prepacked|3.6|0.1|0.9|0.5|||1||
🥤|Boisson énergisante, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Energy drink, sugar and artifical sweetener contents unknown (average)|35.2|0.1|8.8|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits non spécifiée), sans précision sur la teneur en sucres et édulcorants ni sur l'enrichissement (aliment moyen)|Still soft drink, fruit content unknown, sugar and sweetener contents unknown (average)|39.3|0.2|9.4|0.1|||1||
🥤|Boisson à l'eau minérale ou de source, aromatisée, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Bottled water, flavoured, sugar and sweetener contents unknown (average)|1.9|0|0.5|0|||1||
🍋|Limonade, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Lemonade, sugar and sweetener contents unknown (average)|28.4|0|7.1|0|||1||
🥤|Boisson préparée à partir de sirop ou de boisson concentrée à diluer type menthe, fraise, etc, diluée dans l'eau, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Syrup (eg. Mint, strawberry etc.), sugar content unknown, diluted in water (average)|29.2|0.1|7.2|0|||1||
🥤|Boisson gazeuse aromatisée, sans fruit, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Carbonated beverage or soft drink, without fruit, sugar and sweetener contents unknown (average)|27.6|0|6.9|0|||1||
🥤|Boisson plate aux fruits (teneur en fruits >= 10% et < 50%), sucrée|Still soft drink, fruit content >= 10% and < 50%, with sugar(s)|41.1|0.1|9.9|0.1|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits < 10%), sans sucres ajoutés, avec édulcorants|Carbonated beverage or fruit soft drink, fruit content < 10% , no added sugars and with sweetener(s)|2.1|0.1|0.5|0|||1||
🥤|Boisson gazeuse à la pomme (teneur en fruits >= 50%), sans sucres ajoutés|Carbonated beverage, apple content >= 50% and <99%, no added sugars|30|0|7.5|0|||1||
🥤|Tonic ou bitter, sucré|Tonic drink, with sugar(s)|33.1|0|8.3|0|||1||
🥤|Boisson gazeuse aux fruits (teneur en fruits < 10%), sans sucres ajoutés, sans édulcorants|Carbonated beverage or fruit soft drink, fruit content < 10% , no added sugars and no sweetener(s)|16.7|0|4.2|0|||1||
🥤|Boisson à la sève de bouleau|Birch sap beverage|2.8|0.1|0.7|0.1|||1||
🥤|Boisson pour le sport, sucrée|Sports drink, with sugar(s)|21.7|0|5.4|0|||1||
🥤|Boisson pour le sport, sucrée, avec édulcorants|Sports drink with added sugars, with sugar(s)|19.3|0|4.8|0|||1||
🥤|Boisson énergisante, sucrée|Energy drink, with sugar(s)|40.9|0.1|10.2|0|||1||
🥤|Boisson énergisante, sans sucres ajoutés, avec édulcorants, enrichie en vitamines|Energy drink, no added sugar(s) and with sweetener(s), fortified with vitamins|8.6|0.1|2.1|0|||1||
🥤|Boisson énergisante, sucrée, avec édulcorants|Energy drink, with sugar(s) and with sweetener(s)|27.6|0|6.9|0|||1||
🥤|Tonic ou bitter, sans précision sur la teneur en sucres et édulcorants (aliment moyen)|Tonic drink, sugar(s) and sweetener(s) content unknown (average)|28.8|0|7.2|0|||1||
🥤|Boisson au(x) fruit(s) et au lait|Still beverage with fruit juice and milk|47.7|0.7|10.7|0|||1||
🥤|Boisson lactée aromatisée à la vanille, sucrée, au lait partiellement écrémé, enrichie en vitamine D|Vanilla flavoured milk, with sugar(s), partially skimmed, fortified with vitamin D|57.4|2|11|0.6|||1||
🥤|Boisson lactée aromatisée au café, sucrée, au lait partiellement écrémé, enrichie en vitamine(s) et/ou minéraux|Coffee flavoured milk beverage, with sugar(s), partially skimmed fortified with vitamin(s) and/or mineral(s)|50.6|3|8.9|0.4|||1||
🥤|Boisson lactée aromatisée au café, sucrée, au lait partiellement écrémé, non enrichie|Coffee flavoured milk beverage, with sugar(s), partially skimmed, not fortified|70.3|3.1|8.8|2.3|||1||
🥤|Boisson lactée aromatisée au chocolat, sucrée, au lait partiellement écrémé, non enrichie|Chocolate flavoured milk beverage, with sugar(s), partially skimmed, not fortified|72.8|3.5|11|1.6|||1||
🥤|Boisson lactée aromatisée au chocolat, sucrée, au lait partiellement écrémé, enrichie en vitamine(s) et/ou minéraux|Chocolate flavoured milk beverage, with sugar(s), partially skimmed, fortified with vitamin(s) and/or mineral(s)|66.5|3|10.8|1.1|||1||
🥤|Boisson lactée aromatisée (sans précision sur l'arôme), sucrée, au lait partiellement écrémé, enrichie et/ou restaurée en vitamine(s) et/ou minéraux (aliment moyen)|Flavoured milk beverage, with sugar(s), partially skimmed, fortified with vitamins and/ormineral(s) (average)|61|2.6|10.7|0.8|||1||
🥤|Boisson lactée aromatisée à la fraise, sucrée, au lait partiellement écrémé, enrichie en vitamine D|Strawberry flavoured milk, with sugar(s), partially skimmed, fortified with vitamin D|58.8|2.5|10.7|0.7|||1||
💧|Eau de coco|Coconut water|11.8|0.2|3.3|0.3|||1||
🥤|Boisson à l'amande, nature, sans sucres ajoutés, non enrichie, préemballée|Almond drink, plain, no added sugars, not fortified, prepacked|35.8|1.1|0.7|3.2|||1||
🥤|Boisson à l'amande, sucrée, enrichie en calcium, préemballée|Almond drink, with sugar(s), fortified with calcium, prepacked|43.9|0.7|4|2.8|||1||
🥤|Boisson à l'amande, préemballée (aliment moyen)|Almond drink, prepacked (average)|35.8|1.1|0.7|3.2|||1||
🥤|Boisson végétale, préemballée (aliment moyen)|Plant-based drink, prepacked (average)|43.6|2.7|2.4|2.3|||1||
🥛|Boisson au soja, préemballée (aliment moyen)|Soy drink, prepacked (average)|46.1|3.2|2.9|2|||1||
🥛|Boisson à l'avoine, nature, sans sucres ajoutés, non enrichie, préemballée|Oat drink, plain, no added sugar, not fortified, prepacked|41|0.2|7.8|1.1|||1||
🥛|Boisson au soja, nature, non enrichie, préemballée|Soy drink, plain, not fortified, prepacked|42.4|3.2|1.9|2.1|||1||
🥛|Boisson au soja, nature, enrichie en calcium, préemballée|Soy drink, plain, fortified with calcium, prepacked|44.2|3.4|2.2|2|||1||
🥛|Boisson au soja, aromatisée, sucrée, non enrichie, préemballée|Soy drink, flavoured, with sugar(s), not fortified, prepacked|61.9|3.1|7.5|1.8|||1||
🥛|Boisson au soja, aromatisée, sucrée, enrichie en calcium, préemballée|Soy drink, flavoured, with sugar(s), fortified in calcium, prepacked|43.2|3|2.9|1.8|||1||
🥤|Boisson au riz, nature, préemballée|Rice drink, plain, prepacked|52.2|0.2|10.8|1|||1||
🥤|Boisson à la châtaigne, nature, préemballée|Chestnut drink, plain, prepacked|67.9|0.2|13.5|1.4|||1||
🥤|Boisson à la noix de coco, nature, préemballée|Coconut drink, plain, prepacked|29.9|0.2|2.8|2.1|||1||
🥛|Boisson au soja et jus de fruits concentrés, préemballée|Soy drink with concentrated fruit juice, prepacked|56.2|2.3|9.5|1|||1||
☕|Café, non instantané, sans sucres ajoutés, prêt à boire|Coffee, non instant no added sugars, ready-to-drink|5.8|0.2|1.4|0|||1||
🍵|Thé infusé, sans sucres ajoutés|Tea, brewed, no added sugars|0.4|0.1|0|0|||1||
🍵|Tisane infusée ou infusion, sans sucres ajoutés|Infusion, brewed, no added sugars|0.8|0|0.2|0|||1||
☕|Café décaféiné, non instantané, sans sucres ajoutés, prêt à boire|Decaffeinated non instant coffee, no added sugars, ready-to-drink|4.4|0.1|0.6|0.2|||1||
☕|Café expresso, non instantané, sans sucres ajoutés, prêt à boire|Espresso coffee non instant coffee, no added sugars, ready-to-drink|6.5|0.2|1.2|0.2|||1||
☕|Café décaféiné, instantané, sans sucres ajoutés, prêt à boire|Decaffeinated instant coffee, no added sugars, ready-to-drink|2.1|0.1|0.4|0|||1||
☕|Café, instantané, sans sucres ajoutés, prêt à boire|Instant coffee, no added sugars, ready-to-drink|1.6|0.1|0.3|0|||1||
🍫|Chocolat chaud, boisson instantanée, sucrée, prête à boire (reconstituée avec du lait demi-écrémé)|Instant cocoa or chocolate beverage, with sugar(s), ready-to-drink (reconstituted with standard semi-skimmed milk)|65.9|3.8|9.5|1.4|||1||
🍫|Chocolat chaud, boisson instantanée, sucrée, enrichie en vitamines, prête à boire (reconstituée avec du lait demi-écrémé)|Instant cocoa or chocolate beverage, with sugar(s), fortified with vitamins, ready-to-drink (reconstituted with semi-skimmed milk)|71.4|4.1|9.9|1.7|||1||
☕|Café au lait, café crème ou cappuccino, instantané ou non, sans sucres ajoutés, prêt à boire|Coffee with milk or white coffee or cappuccino, instant or non instant coffee, no added sugars, ready-to-drink|21.5|1.4|2.3|0.8|||1||
☕|Chicorée et café, instantané, sans sucres ajoutés, prête à boire (reconstituée avec du lait demi-écrémé)|Mix of chicory and coffee, instant, no added sugars, ready-to-drink (reconstituted with standard semi-skimmed milk)|53.7|3.7|5.9|1.6|||1||
🍵|Thé noir, infusé, sans sucres ajoutés|Black tea, brewed, no added sugars|1.3|0|0.3|0|||1||
🍵|Thé vert, infusé, sans sucres ajoutés|Green tea, brewed, no added sugars|5.1|0|1.1|0|||1||
🥤|Chicorée, instantanée, sans sucres ajoutés, prête à boire (reconstituée avec du lait demi-écrémé)|Instant chicory, no added sugars, ready-to-drink (reconstituted with standard semi-skimmed milk)|93.5|0|7.1|7.1|||1||
☕|Chicorée et café, instantané, sans sucres ajoutés, prête à boire (reconstituée avec de l'eau)|Mix of chicory and coffee, instant, no added sugars, ready-to-drink (reconstituted with water)|27.8|0.6|6.1|0.3|||1||
🥤|Café, moulu|Coffee, ground|341|13.9|20.3|13.9|||||
🥤|Café, poudre soluble|Coffee, powder, instant|291|18.5|41.9|1.1|||||
🥤|Sirop à diluer, sucré|Syrup, to be diluted, with sugar(s)|252|0.2|62.5|0.5|||1||
🥤|Boisson concentrée à diluer, sans sucres ajoutés, avec édulcorants, type 'sirop 0%'|Concentrate beverage (to be diluted), no added sugars and with sweeteners, 'syrup 0%' type|19.5|0.2|3.8|0.5|||1||
🥤|Café, décaféiné, poudre soluble|Decaffeinated coffee, powder, instant|352|11.6|76|0.2|||||
🍵|Thé, feuille|Tea leaf|232|19.4|6.3|2|||1||
🍫|Cacao, sans sucres ajoutés, poudre soluble|Cocoa powder, no added sugars, powder, instant|387|22.4|11.6|20.6|||||
🍫|Poudre cacaotée ou au chocolat pour boisson, sucrée|Cocoa or chocolate powder, for beverages, with sugar(s)|379|6.7|75.6|3.3|||||
🥤|Poudre maltée, cacaotée ou au chocolat pour boisson, sucrée, enrichie en vitamines et minéraux|Malted cocoa or chocolate powder for beverage, with sugar(s), fortified with vitamins and minerals|402.5|9.9|79.4|5|||||
🥤|Chicorée et café, poudre soluble|Mix of chicory and coffee, powder, instant|332|9.3|66.9|0.3|||||
🥤|Chicorée, poudre soluble|Chicory, powder, instant|323|3.3|57.2|2.5|||||
🥤|Café au lait ou cappuccino, poudre soluble|Coffee with milk or cappuccino, powder, instant|416|12.2|70.1|8.8|||||
🍫|Café au lait ou cappuccino au chocolat, poudre soluble|Coffee with milk or cappuccino with chocolate, powder, instant|384|11.2|63|9|||||
🍫|Poudre cacaotée ou au chocolat pour boisson, sucrée, enrichie en vitamines et minéraux|Cocoa or chocolate powder, for beverages, with sugar(s), fortified with vitamins and minerals|376|4.7|79.3|3|||||
🍫|Poudre cacaotée ou au chocolat pour boisson, sucrée, enrichie en vitamines|Cocoa or chocolate powder, for beverages, with sugar(s), fortified with vitamins|386|4.3|85|2|||||
🥤|Spécialité à diluer au citron pour boissons ou usages culinaires, sans sucres ajoutés|Lemon speciality to be diluted, for beverages or culinary use, no added sugars|18.4|0.2|1|0|||1||
🍷|Vin doux|Wine, sweet|148|0.2|10|0|||1||
🍷|Pétillant de fruits|Sparkling fruit wine|65.7|0|7|0|||1||
🍷|Vin blanc mousseux|Wine, white, sparkling|72.3|0.1|1.8|0|||1||
🥂|Champagne|Champagne|76.1|0.3|1.4|0|||1||
🍷|Vin blanc mousseux aromatisé|Wine, white, sparkling, flavoured|83.5|0.2|5.1|0|||1||
🍷|Vin (aliment moyen)|Wine (average)|76.7|0.2|1|0.3|||1||
🍷|Vin blanc sec|Wine, white, dry|55.3|0.2|0.2|0|||||
🍷|Vin rosé|Wine, rose|69.2|0.1|1.4|0|||1||
🍺|Bière brune|Beer, dark|40.5|0.4|4.1|0|||1||
🍺|Bière 'coeur de marché' (4-5° alcool)|Beer, regular (4-5° alcohol)|39|0.4|3.1|0|||1||
🍺|Bière forte (>8° alcool)|Beer, strong (>8° alcohol)|62.5|0.5|4.6|0|||1||
🍾|Cidre (aliment moyen)|Cider (average)|36.5|0.1|3.7|0.2|||1||
🍾|Cidre brut|Cider, dry|35.9|0|2.6|0|||1||
🍾|Cidre doux|Cider, sweet|38.9|0.2|6.4|0.6|||1||
🍺|Bière faiblement alcoolisée (3° alcool)|Beer, low alcohol-content (3° alcohol)|35.3|0.3|4.6|0.1|||1||
🍺|Bière blanche|Beer, white|60.9|0.5|7.5|0.5|||1||
🍺|Bière 'spéciale' (5-6° alcool)|Beer, special (5-6° alcohol)|56|0.5|4.5|0.1|||1||
🍺|Bière 'de spécialités' ou d'abbaye, régionales ou d'une brasserie (degré d'alcool variable)|Beer, from an abbey or brewery (variable alcohol content)|47.1|0.5|3.2|0|||1||
🍾|Cidre traditionnel|Cider, traditionnal|32.5|0|1.9|0|||1||
🍷|Cidre bouché demi-sec|Cider, half-dry|44.3|0.2|4.4|0.6|||||
🍾|Cidre aromatisé aux fruits|Cider, fruit-flavoured|38.4|0.2|7.1|0.6|||1||
🍺|Bière sans alcool, sucrée, aromatisée ou au jus de fruits|Beer, alcohol-free, sweetened, flavoured or with fruit juice|30.6|0.2|7.4|0|||1||
🍺|Bière sans alcool (<1,2° alcool) et sans sucres ajoutés, aromatisée ou non|Beer, alcohol-free (<1,2° alcohol), without added sugars, flavoured or unflavoured|29.4|0.2|6.1|0.1|||1||
🥃|Pastis|Pastis (anise-flavoured spirit)|274|0|2.9|0|||1||
🥃|Eau de vie de fruits|Fruit brandy or eau-de-vie|233|0|0.6|0|||1||
🍸|Gin|Gin|265|0|0|0|||1||
🥃|Liqueur|Liqueur|225|0.1|25.4|0.2|||1||
🥃|Rhum|Rum|234|0|0|0|||1||
🥃|Whisky|Whisky|252|0|0.1|0|||1||
🍸|Apéritif à base de vin ou vermouth|Wine-based aperitif|137|0.1|11.3|0|||1||
🍸|Vodka|Vodka|250|0|0|0|||1||
🥃|Pastis, prêt à boire (1+ 5)|Anise spirit, diluted (1+5)|2|0|0.5|0|||1||
🍸|Apéritif anisé sans alcool, à diluer|Pastis, alcohol-free, to be diluted|6|0|1|0|||1||
🍷|Alcool pur|Pure alcohol|660|0|0|0|||1||
🍷|Marsala|Marsala wine|211|0.1|27.9|0|||1||
🥚|Marsala aux oeufs|Marsala with eggs|153|0|12.4|0|||1||
🍸|Crème de cassis|Blackcurrant liqueur|245|0|41|0|||1||
🥃|Eau de vie de vin type armagnac ou cognac|Brandy, Armagnac or Cognac type|222|0|0.8|0|||1||
🥃|Eau de vie type calvados|Apple brandy, Calvados type|0|0|0|0|||1||
🍚|Saké ou alcool de riz|Sake or rice wine|113|0|0|0|||1||
🍹|Cocktail à base de rhum|Cocktail, rum-based|121|0|7.7|2.2|||1||
🍹|Cocktail à base de whisky|Cocktail, whisky-based|166|0|15.8|0|||1||
🍷|Sangria, faite maison|Sangria|88.7|0|11|0.1|||1||
🍸|Kir (vin blanc, crème de cassis)|Kir (white wine with blackcurrant liqueur)|74.7|0.2|3.3|0|||1||
🍸|Kir royal (champagne, crème de cassis)|Kir royal (champagne with blackcurrant liqueur)|87.3|0.2|5.7|0|||1||
🍹|Cocktail type punch, 16% alcool, préemballé|Cocktail, punch type, 16% alcohol, prepacked|159|0.6|17.8|0.6|||1||
🍹|Cocktail ou boisson apéritive sans alcool à base de jus de fruits et de sirop|Cocktail, alcohol-free (juices and syrup-based cocktail)|46|0.4|10.9|0|||1||
🍺|Panaché (limonade et bière)|Shandy (beer + lemonade)|39|0|6.3|0|||1||
🍺|Panaché préemballé (<1° alc.), aromatisé ou non|Shandy, prepacked (<1° alcohol), flavoured or plain|32|0|7.1|0|||1||
🍯|Édulcorant à l'aspartame, en pastilles|Aspartame sweetener, in tablets|44|11|0|0|||||
🍯|Édulcorant à l'aspartame, en poudre|Aspartame, in powder|18.6|1|3.7|0|||||
🍝|Vermicelles multicolores|Rainbow sprinkles|389|1.2|95.6|0.1|||||
🍯|Sucre blanc|Sugar, white|399|0|99.7|0|||||
🍯|Sucre roux|Sugar, brown|393|0.1|98.1|0|||||
🍯|Sirop d'érable|Maple syrup|269|0|67.2|0.1|||||
🍯|Sucre vanillé|Sugar, vanilla flavoured|397|0.1|98.6|0.3|||||
🍬|Caramel liquide ou nappage caramel|Liquid caramel|324|0|81|0|||||
🍯|Édulcorant à la saccharine|Saccharin sweetener|5|1.2|0|0|||||
🍯|Mélasse de canne|Cane molasses|300|0|74.7|0.1|||||
🍯|Edulcorant à base de sucre et aspartame (petits morceaux)|Sweetener with sugar and aspartam (little lumps)|398|0.8|98.7|0|||||
🍯|Fructose|Fructose|399|0|99.8|0|||||
🍯|Édulcorant à base d'extrait de stévia|Stevia sweetener|1.2|0.2|0.3|0.5|||||
🍯|Sirop d'agave|Agave syrup|317.5|0.2|78|0.5|||||
🍫|Barre chocolatée biscuitée|Chocolate bar with biscuit|492|5.6|61.4|24.1|||||
🍫|Barre chocolatée non biscuitée enrobée|Chocolate bar, chocolate-coated, without biscuit|496|3.7|66.4|24.1|||||
🥥|Barre à la noix de coco, enrobée de chocolat|Coconut bar, chocolate-coated|475|3.9|60.2|23.8|||||
🍫|Chocolat au lait, tablette|Milk chocolate, bar|550|7.5|58.9|30.8|||||
🍫|Chocolat noir 50 % de cacao environ, tablette|Dark chocolate, 50% cocoa, bar|521|6|53|29.6|||||
🍫|Chocolat au lait aux céréales croustillantes, tablette|Milk chocolate, with puffed/popped cereals, bar|515|7.2|60.6|26.6|||||
🍫|Chocolat blanc, tablette|White chocolate, bar|563|6.2|57.1|34.2|||||
🍬|Barre ou confiserie chocolatée au lait|Chocolate confectionery or bar, with milk|551|8.8|50.9|34.2|||||
🍫|Chocolat au lait aux fruits secs (noisettes, amandes, raisins, praline), tablette|Milk chocolate, with dried fruits (nuts, almonds, raisins, praliné), bar|559|8.4|48.7|35.9|||||
🍫|Chocolat au lait sans sucres ajoutés, avec édulcorants, tablette|Milk chocolate, no added sugars, with sweeteners, bar|487|5.8|54.2|34.6|||||
🍫|Chocolat blanc aux fruits secs (noisettes, amandes, raisins, praliné) , tablette|White chocolate, with dried fruits (nuts, almonds, raisins, praliné), bar|579|7.6|48|39.1|||||
🍫|Chocolat noir sans sucres ajoutés, avec édulcorants, en tablette|Dark chocolate, no added sugars, with sweetener(s), bar|525|8.5|34.1|42.3|||||
🍫|Pâte à tartiner chocolat et noisette|Chocolate spread with hazelnuts|549|5|57.9|32.4|||||
🍬|Confiserie au chocolat dragéifiée|Chocolate confectionery, coated|505|5.5|64.9|24.3|||||
🥜|Cacahuète enrobée de chocolat dragéifiée|Chocolate-coated peanut|499|9.5|55.9|25|||||
🍫|Bouchée chocolat fourrage fruits à coques et/ou praliné|Chocolate confectionery, filled with nuts and/or praliné|558|9.1|51.5|34.7|||||
🍫|Rocher chocolat fourré praliné|Chocolate and nut confectionery, filled with praliné|558|6.5|51.4|35.3|||||
🍫|Chocolat noir aux fruits (orange, framboise, poire), tablette|Dark chocolate, with fruits (orange, raspberries, pear), bar|539|6.8|45.3|34.4|||||
🍫|Chocolat noir aux fruits secs (noisettes, amandes, raisins, praline), tablette|Dark chocolate, with dried fruits (nuts, almonds, raisin, praliné), bar|567|8.7|40.7|39|||||
🍫|Barre chocolatée aux fruits secs|Chocolate bar with dried fruits|494|7.2|57.6|26|||||
🍫|Chocolat noir fourrage confiseur à la menthe|Dark chocolate, filled with mint confectionery|445|2.9|70.2|16|||||
🍰|Gâteau moelleux fourré au chocolat et au lait, enrobé de chocolat, préemballé, rayon frais|Soft cake filled with chocolate and milk, with chocolate coating, prepacked, refrigerated|449|6|42.4|28|||||
🍫|Chocolat noir 70 % de cacao environ, de dégustation, tablette|Dark chocolate, 70% cocoa, bar|591|10.4|26.9|46.3|||||
🍫|Chocolat noir fourré praliné, tablette|Dark chocolate, filled with praliné, bar|559|6.4|52.4|34.8|||||
🍫|Chocolat au lait fourré au praliné, tablette|Milk chocolate, filled with praliné, bar|559|7.3|52.9|34.9|||||
🍫|Chocolat noir 40% de cacao et plus, à pâtisser, tablette|Dark chocolate, more than 40% cocoa, for cooking, bar|546|6.4|51.4|33.1|||||
🍬|Bouchée/bonbon au chocolat fourrage gaufrettes ou biscuit|Chocolate confectionery, filled with wafer/biscuit|521|6.5|55.1|29.4|||||
🍫|Barre chocolat au lait avec nougat|Chocolate bar, milk chocolate, with nougat|532|5.8|60.5|29|||||
🍫|Chocolat, tablette (aliment moyen)|Chocolate, bar (average)|552|7.6|50.4|34.2|||||
🥜|Cacahuète caramélisée ou chouchou|Candied peanut|544|12.9|51.4|29.7|||||
🌰|Pâte d'amande, préemballée|Marzipan or almond paste, prepacked|432|5.8|70.3|13.5|||||
🍬|Chewing-gum, sucré|Chewing gum, with sugar(s)|360|0.2|86.4|0.7|||||
🍬|Pâte de fruits|Fruit jelly or fruit paste|336|1.7|76.6|1.8|||||
🍊|Ecorce d'orange confite|Candied orange peel|307|0.6|75.6|0.1|||||
🌰|Marron glacé|Candied chestnut|320|0.9|77.5|0.5|||||
🍗|Fruit confit|Candied fruit|297|0.2|72.4|0.1|||||
🍬|Bonbon dragéifié|Coated candies|378|0.5|89.9|1.9|||||
🍬|Dragée amande|Sugared almond|465|5.2|75.7|14.7|||||
🍬|Guimauve ou marshmallow|Marshmallow|336|3.3|80.7|0.1|||||
🍬|Praline|Candied almond or praline|483|8.7|67.7|19.7|||||
🍬|Chewing-gum, sans sucres|Chewing gum, sugar-free|206|0.2|76|0.2|||||
🍬|Bonbon dur et sucette|Hard candy and lollipop|384|0.2|95.3|0.2|||||
🍬|Bonbon gélifié|Jelly candy|339|4.9|76.9|0.5|||||
🍬|Bonbon tendre, au caramel|Chewy candy, caramel|415|2.2|79.1|10|||||
🍬|Calisson d'Aix en Provence|Calisson from Aix en Provence (marzipan and candied melon sweet)|440|8|59.8|18|||||
🍬|Guimauve ou marshmallow, enrobé de chocolat|Marshmallow, chocolate-coated|383|4.4|67.5|10.5|||||
🍬|Bonbon dur, au caramel|Hard candy, caramel|416|1.3|86.6|7.1|||||
🍬|Bonbon tendre|Chewy candy|392|0.9|84.3|5.1|||||
🍬|Bonbon gélifié à la réglisse, type rouleau ou batonnet|Jelly candy, liquorice, roll or stick|347|3.6|75.6|1.6|||||
🍬|Chewing-gum, sans précision sur la teneur en sucres (aliment moyen)|Chewing gum, sugar level unknown (average)|263|0.2|79.9|0.4|||||
🍬|Bonbon tendre, au caramel enrobé de chocolat|Chewy candy, caramel, chocolate-coated|446|3.3|69.6|16.8|||||
🍬|Bonbon dur type collier, sifflet, sucette, pastille, au dextrose|Hard candy (necklace, whistle, lollipop, drop), with dextrose|376|0|91.1|1.4|||||
🍬|Pastille rafraîchissante, sans sucres|Breath mint, sugar-free|241|0.1|96.3|0.7|||||
🍬|Pastille rafraîchissante, sucrée|Breath mint, with sugar(s)|390|0.1|96.7|0.4|||||
🍬|Nougat tendre|Nougat, soft|437|7|69.3|13.9|||||
🍬|Bonbon dur et sucette, sans sucres|Hard candy and lollipop, sugar-free|235|0.1|96|0.4|||||
🍑|Crème de pruneaux, préemballée|Prune sauce, prepacked|240|1.4|55|0.5|||||
🍓|Crème de marron ou confiture de châtaigne, préemballée|Chestnut cream, prepacked|278|0.9|65.9|0.7|||||
🍓|Gelée, autres fruits ou mélange de fruits (extra ou classique)|Jelly, all fruits|252|0.1|61.9|0.1|||||
🍓|Confiture, autres fruits ou mélange de fruits, allégée en sucres (extra ou classique)|Other jam, reduced sugar|162|0.8|38|0.2|||||
🍓|Marmelade ou confiture d'autres agrumes ou mélange d'agrumes (extra ou classique)|Marmalade or jam, other citrus fruits or mixed citrus fruits|241.1|0.3|59.5|0.2|||||
🍓|Marmelade ou confiture d'orange, allégée en sucres|Marmalade or jam, orange, reduced sugar|164|0.2|40.6|0.1|||||
🍓|Confiture de mûre (extra ou classique)|Jam, blackberry|245|0.4|58.3|0.6|||||
🫐|Gelée de mûre (extra ou classique)|Jelly, blackberry|245|0.5|60|0.3|||||
🍓|Confiture de rhubarbe (extra ou classique)|Jam, rhubarb|239|0.3|58.6|0.1|||||
🍓|Confiture de pêche (extra ou classique)|Jam, peach|242|0.3|59.5|0.1|||||
🍓|Confiture de figue (extra ou classique)|Jam, fig|243|0.6|59.1|0.2|||||
🍓|Confiture de fraise, allégée en sucres|Jam, strawberry, reduced sugar|166|0.3|40.3|0.1|||||
🍓|Confiture d'abricot, allégée en sucres|Jam, apricot, reduced sugar|167|0.4|40.5|0.1|||||
🍓|Confiture de framboise, allégée en sucres|Jam, raspberry, reduced sugar|167|0.7|39.2|0.1|||||
🍓|Gelée de framboise (extra ou classique)|Jelly, raspberry|249|0.6|61|0.1|||||
🍓|Confiture ou marmelade, tout type de fruits, sans précision sur la teneur en sucres (aliment moyen)|Jam or marmalade, miscellaneaous fruits, sugar content unknown, (average)|235|0.4|57.1|0.3|||||
🍓|Confiture ou marmelade ou gelée, tout type de fruits, non allégée en sucres (aliment moyen)|Jam or marmalade, miscellaneaous fruits (not reduced sugar) (average)|244|0.3|59.3|0.3|||||
🍓|Confiture de fraise (extra ou classique)|Jam, strawberry|248|0.2|60.5|0.5|||||
🍓|Confiture d'abricot (extra ou classique)|Jam, apricot|246|0.2|59.7|0.3|||||
🍓|Confiture de cerise (extra ou classique)|Jam, cherry|238|0.5|58.1|0.2|||||
🍓|Marmelade d'orange ou confiture d'orange (extra ou classique)|Marmalade or jam, orange|245|0.2|59.3|0.4|||||
🍓|Confiture de lait|Dulce de leche or confiture de lait|340|6.8|61.7|7.3|||||
🍓|Confiture de prune, par ex. mirabelle, quetsche, reine-claude (extra ou classique)|Jam, plum|240|0.3|58.9|0.1|||||
🍓|Confiture de framboise (extra ou classique)|Jam, raspberry|232|0.6|55.2|0.2|||||
🍓|Confiture de myrtille (extra ou classique)|Jam, blueberry|245|0.2|58.9|0.4|||||
🍓|Préparation de fruits divers (en taux de sucres : confitures allégées en sucres < préparations de fruits < confitures)|Fruit preparation, sweetened, less sugar than classic, but not as reduced as in reduced sugar jams|195|0.5|47.3|0.2|||||
🍓|Confiture, autres fruits ou mélange de fruits (extra ou classique)|Other jam|244|0.4|59.8|0.1|||||
🫐|Gelée de groseille (extra ou classique)|Jelly, currant (red)|244|0.2|59.7|0|||||
🍓|Préparation aux fruits divers (35% de fruits min, sucres et autre(s) ingrédient(s))|Fruit preparation, sweetened, 35% fruits minimum, with sugars and other ingredient(s)|204|0.8|47.4|0.8|||||
🍞|Pain brioché ou viennois, artisanal|Brioche or Vienna bread, from bakery|338|8.9|48.6|11.2|||||
🥐|Viennoiserie (aliment moyen)|Viennese pastry (average)|385|7.6|49|17|||||
🥐|Croissant, sans précision (aliment moyen)|Croissant (average)|417|6.6|46.2|22.1|||||
🥐|Croissant ordinaire, artisanal|Croissant, ordinary, from bakery|412|6.3|47.6|21.1|||||
🥐|Croissant ordinaire, préemballé|Croissant, ordinary, prepacked|398|7|46.7|19.1|||||
🥐|Croissant pur beurre, sans précision (aliment moyen)|Croissant, pure butter (average)|420|6.6|45.7|22.6|||||
🥐|Croissant pur beurre, artisanal|Croissant, pure butter, from bakery|420|6.6|45.7|22.6|||||
🥐|Croissant pur beurre, préemballé|Croissant, pure butter, prepacked|388|6.3|45.7|18.9|||||
🥐|Croissant aux amandes, artisanal|Croissant with almonds, from bakery|449|7.6|36.5|29.1|||||
🥐|Pain au lait, artisanal|Milk roll, from bakery|376|8.6|49|15.4|||||
🥐|Pain au lait, préemballé|Milk roll, prepacked|357|8.7|50.5|12.3|||||
🥐|Pain au lait aux pépites de chocolat, préemballé|Milk roll filled with chocolate chips, prepacked|375|8.2|49.6|14.7|||||
🍞|Panettone (brioche italienne aux raisins secs et écorces d'orange confite), préemballée|Brioche, (italian pastry filled with raisins and orange candied peel), prepacked|352|6.9|50.6|12.7|||||
🥐|Pain aux raisins (viennoiserie), artisanal|Raisin puff pastry (Viennese pastries), from bakery|345|5.8|53.4|11.5|||||
🥐|Pain au chocolat, artisanal|Chocolate croissant, from bakery|423|7.5|45.4|22.5|||||
🥐|Pain au chocolat, préemballé|Chocolate croissant, prepacked|421|6.3|48.6|21.4|||||
🍞|Brioche (ou briochettes) aux pépites de chocolat ou fourrée au chocolat, préemballée|Brioche, with chocolate chips or filled with chocolate, prepacked|352|8.2|51.1|12.1|||||
🍞|Brioche fourrée aux fruits, préemballée|Brioche, filled with fruits, prepacked|326|5.8|52.4|9|||||
🍞|Brioche fourrée crème pâtissière (type 'chinois'), préemballée|Brioche, filled with custard cream (Chinese brioche type), prepacked|267|5.8|45.7|6|||||
🍞|Brioche nature, préemballée|Brioche, plain, prepacked|356|8|52.7|12.1|||||
🍞|Brioche nature, artisanale|Brioche, plain, from bakery|420|11.3|50.7|19.1|||||
🍞|Couronne des rois (brioche) aux fruits confits, préemballée|Christmas brioche with candied fruits, prepacked|353|7.2|52.8|12.3|||||
🍞|Brioche pur beurre (ex : gâche vendéenne) nature, préemballée|Brioche, pure butter, plain, prepacked|361|8.2|51.1|13.3|||||
🍞|Brioche, sans précision (aliment moyen)|Brioche (average)|363|8.4|52.1|13|||||
🥐|Chouquette|Chou pastry, sugar coated|408|9.1|40.6|22.9|||||
🥐|Chausson aux pommes|Apple turnover|360|4.2|42.2|18.7|||||
🍪|Galette de riz soufflé, nappée de chocolat|Puffed rice textured bread, with chocolate covering|494|7.3|60.7|23.2|||||
🍪|Galette de maïs soufflé, nappée de chocolat|Puffed corn/maize textured bread, with chocolate covering|481|7.3|63.2|20.8|||||
🥪|Tartine craquante, extrudée et grillée, fourrée au chocolat|Crispbread, extruded and grilled, chocolate filling|445|7.9|65.4|15.6|||||
🥪|Tartine craquante, extrudée et grillée, fourrée aux fruits|Crispbread, extruded and grilled, fruit filling|372|4.2|74.9|5.1|||||
🍪|Macaron sec|Macaroon, biscuit, dry|436|6.9|77.7|10.2|||||
🍪|Biscuit sec, sans précision|Biscuit (cookie)|433|7.8|67.8|13.8|||||
🍪|Biscuit sec nature|Biscuit (cookie), plain|438|7.1|74.9|11.5|||||
🍪|Biscuit sec à teneur garantie en vitamines|Biscuit (cookie), vitamin content guaranteed|457|9.6|72.3|14.2|||||
🍪|Biscuit sec à teneur garantie en vitamines et minéraux|Biscuit (cookie), vitamin and mineral content guaranteed|472|10.8|61.1|19.8|||||
🍪|Biscuit sec aux fruits, hyposodé ou à teneur réduite en sel|Biscuit (cookie) with fruits, low salt|448|8.9|64|16|||||
🍪|Biscuit sec au soja, enrichi en vitamines et minéraux|Soja biscuit, fortified with vitamins and minerals|444|10.9|60.3|16.1|||||
🍪|Biscuit sec fourré aux fruits, allégé en matière grasse|Biscuit (cookie) filled with fruits, reduced fat|391|4.7|75.3|7.2|||||
🍪|Spéculoos|Speculoos biscuit|476|5.6|71.2|18.1|||||
🍪|Biscuit sec, avec matière grasse végétale|Biscuit (cookie), with vegetal fat|436|7.2|74|11.7|||||
🍪|Biscuit sec, assortiment|Biscuit (cookie), assortment|515|6.4|61.4|26.4|||||
🍪|Biscuit sec au chocolat, sans sucres ajoutés, avec édulcorants, enrichi en vitamines|Biscuit (cookie), with chocolate, no added sugars and with sweetener(s), fortified with vitamins|448|6.8|64.6|21.8|||||
🍪|Biscuit sec, sans sucres ajoutés, avec édulcorant|Biscuit (cookie), no added sugars and with sweetener(s)|429|6.2|72.1|15.7|||||
🍪|Biscuit sec avec tablette de chocolat et fourrage au lait|Biscuit (cookie), with a chocolate bar covering, milk filling|512|6.8|62.3|25.6|||||
🍪|Biscuit sec petit beurre|Butter biscuit (cookie)|450|7.8|73.4|13.3|||||
🍪|Biscuit sec avec tablette de chocolat|Biscuit (cookie), with a chocolate bar covering|485|5.6|68.8|20|||||
🍪|Biscuit sec petit beurre au chocolat (tablette ou pépites)|Butter biscuit (cookie), with chocolate (chocolate chips or covering)|496|6.9|63.8|22.8|||||
🍪|Biscuit sec sans gluten, petit beurre|Butter biscuit (cookie), gluten free|460|3.8|79.3|14|||||
🍪|Biscuit sec sans gluten, au chocolat|Biscuit, with chocolate, gluten free|504|5|64|24.7|||||
🍪|Biscuit sec aux céréales complètes|Biscuit (cookie) from whole grain cereals|462|7.8|63|18.4|||||
🍪|Biscuit sec petit beurre au blé complet|Butter biscuit (cookie), whole wheat|439|9.2|66.6|13.4|||||
🍪|Biscuit sec au sésame, non enrichi|Biscuit (cookie), with sesame, not fortified|496|9.2|60|23.3|||||
🍪|Biscuit sec au sésame, enrichi en vitamines et minéraux|Biscuit (cookie), with sesame, fortifed with vitamins and minerals|485|11.5|60|21|||||
🍪|Biscuit sec sans chocolat, allégé en matière grasse|Biscuit (cookie), without chocolate, reduced fat|388|6|71|6|||||
🍪|Biscuit sec pour petit déjeuner, sans chocolat, non enrichi|Breakfast biscuit (cookie), without chocolate, not fortified|452|7.8|65.8|16.3|||||
🍪|Biscuit sec pour petit déjeuner, allégé en sucres|Breakfast biscuit (cookie), reduced sugar|444|7.8|66.2|15|||||
🍪|Biscuit sec au chocolat, non enrichi|Biscuit (cookie), with chocolate, not fortified|507|7.8|59.5|25.6|||||
🍪|Biscuit sec fourré à la pâte ou purée de fruits (ex : figue)|Biscuit (cookie) filled with fruit paste or fruit puree|421|4.9|71.6|12.3|||||
🍪|Biscuit sec, sablé, nappé de chocolat|Biscuit (cookie), with chocolate covering|495|6.6|63.5|22.9|||||
🍪|Biscuit sec pour petit déjeuner, au chocolat, non enrichi|Breakfast biscuit (cookie), with chocolate, not fortified|447|8.1|62.9|16.4|||||
🍪|Biscuit sec pour petit déjeuner, tous parfums, enrichi en vitamines et minéraux|Breakfast biscuit (cookie), fortified with vitamins and minerals|454|7.1|67.3|16.1|||||
🍪|Biscuit sec au chocolat, enrichi en vitamines et minéraux|Biscuit (cookie) with cereals, fortified with vitamins and minerals|461|9|61.9|18.3|||||
🍪|Biscuit sec, sablé, galette ou palet, autre que pur beurre|Biscuit (cookie), shortbread, commercial, whith vegetal fat|495|5.7|64.5|23.1|||||
🍪|Biscuit sec, sablé, galette ou palet, au beurre|Biscuit shortbread, with butter|481|6.8|66.8|20|||||
🍪|Biscuit sec, sablé, galette ou palet, au beurre, au chocolat|Biscuit shortbread, with butter and chocolate|499|6.3|63.5|23.7|||||
🍪|Biscuit (génoise), nappé de chocolat, type barquette|Biscuit sponge cake, with chocolate covering, pre-packed|489|7.4|59.5|23.9|||||
🍪|Biscuit sec (tartelette), nappé au chocolat, préemballé|Biscuit (small tart), with chocolate covering, prepacked|504|6.6|59.7|25.6|||||
🍪|Biscuit sec, sablé, galette ou palet, aux fruits|Biscuit shortbread, with fruits|482|5.8|66.3|21|||||
🍪|Florentin (biscuit sec au chocolat et aux amandes)|Florentine biscuit (chocolate biscuit or cookie with almonds)|514|9.3|50.7|28.7|||||
🍪|Biscuit sec, sablé, fourré aux fruits type lunette de Romans|Biscuit shortbread, with fruit filling, 'lunette' type|449|6.1|69.2|16|||||
🍪|Biscuit meringué fourré (chocolat, noisette, noix de coco…), nappé ou sur base de chocolat|biscuit with meringue, filled (chocolate, hazelut, coconut…) with chocolate covering or chocolate base|540|7.7|54.5|31.5|||||
🍪|Biscuit sec à la noix de coco|Biscuit (cookie) with coconut|493|6.3|65.4|22.1|||||
🍪|Sablé pâtissier, artisanal|Shortbread pastry biscuit, from bakery|484|8.4|59.4|22.9|||||
🍪|Biscuit au chocolat fourré ('sandwiché') parfum vanille, rond, noir et blanc|Chocolate biscuit (cookie), with vanilla filling, round, black and white|480|5.1|69.2|19.6|||||
🥪|Goûter sec fourré ('sandwiché') parfum lait ou vanille|Biscuit (cookie), snack with dairy or vanilla filling|478|5|70|19|||||
🥪|Goûter sec fourré ('sandwiché') parfum chocolat, au blé complet|Biscuit (cookie), snack with chocolate filling, whole wheat whole wheat|465|5.9|69.3|17.2|||||
🥪|Goûter sec fourré ('sandwiché') parfum chocolat|Biscuit (cookie), snack with chocolate filling|471|6.3|67.5|18.5|||||
🥪|Goûter sec fourré ('sandwiché') parfum fruits|Biscuit (cookie), snack with fruits filling|407|5.1|73.6|9.4|||||
🧇|Gaufrette (éventail, cigarette…), sans fourrage|Wafer biscuit without filling|437|6.5|80|9.7|||||
🧇|Gaufrette fourrée et/ou enrobée de chocolat|Wafer biscuit, filled or coated with chocolate|534|6.6|56.6|30.5|||||
🧇|Gaufrette fourrée, aux fruits à coque (noisette, amande, praliné, etc.), avec ou sans chocolat|Wafer biscuit, with nuts (hazelnut, almond, praliné, etc.) filling, with chocolate or not, prepacked|562|9|49|36.1|||||
🧇|Gaufrette, fourrée vanille|Wafer biscuit, with vanilla filling|538|5.8|60.1|30.1|||||
🧇|Gaufrette fourrée, aux fruits|Wafer biscuit, with fruit filling|355|4.1|81|0.8|||||
🥞|Crêpe dentelle nature|Wafer cookie or crepe dentelle, plain|467|6.4|73.1|16.2|||||
🥞|Crêpe dentelle, nappée de chocolat|Wafer cookie, crepe dentelle, with chocolate covering|498|5.8|67.4|22.1|||||
🍪|Biscuit sec aux oeufs à la cuillère (cuiller) ou boudoir|Biscuit (cookie), sponge fingers or lady fingers|366|7.8|74.5|3.4|||||
🍪|Biscuit sec, type langue de chat ou cigarette russe|Biscuit (cookie), cat tongue type|475|5.3|72.7|17.8|||||
🍪|Meringue|Meringue|396|4.8|93.2|0.5|||||
🍪|Biscuit sec croquant aux amandes (ex. canistrelli)|Biscuit (cookie), hard, with almonds (e.g. canistrelli)|454|9|68.2|15.4|||||
🍪|Biscuit sec fin ou tuile, aux amandes|Biscuit (cookie), thin, with almonds|471|7.8|68|18.1|||||
🍪|Biscuit sec fin ou tuile, saveur citron ou orange|Biscuit (cookie), thin, lemon or orange lavour|419|6.4|69.7|9.7|||||
🍪|Biscuit sec ou galette à l'avoine, nappée de chocolat|Biscuit, oat, with chocolate covering|509|5.7|61.3|26|||||
🍪|Biscuit sec ou galette à l'avoine|Biscuit, oat, plain|491|5.6|63.9|22.9|||||
🍪|Cookie aux cranberries et au chocolat blanc, préemballé|Biscuit, cookie, cranberries and white chocolate, prepacked|488|4.8|65.9|22.4|||||
🍪|Biscuit sec, type batonnet, stick, vrille ou torsade, nappé de chocolat|Biscuit, stick, with chocolate covering|510|6.9|63.1|25.1|||||
🍪|Biscuit sec feuilleté, type palmier ou autres, nappé de chocolat|Biscuit puff pastry, with chocolate covering|532|5.9|59.7|29.4|||||
🍪|Biscuit sec feuilleté, type palmier ou autres, préemballé|Biscuit puff pastry, prepacked|528|6.1|56.8|30|||||
🍪|Biscuit sec feuilleté, type palmier ou autres, artisanal|Biscuit (puff pastry), palmier, from bakery|499|5.9|47.8|30.4|||||
🍪|Cookie au chocolat et aux fruits à coque (noisettes, amandes, noix de pécan…), préemballé|Biscuit (cookie), with chocolate and nuts, prepacked|507|6.8|57|27.1|||||
🍪|Biscuit (génoise), nappé aux fruits, type barquette|Biscuit sponge cake with fruits covering, pre-packed|341|4.4|74.4|2.1|||||
🍪|Biscuit sec (tartelette), nappé aux fruits, préemballé|Biscuit (small tart), with fruit covering, prepacked|424|4.6|71.3|13|||||
🍪|Biscuit moelleux fourré à l'orange et enrobé de sucre glace|Soft cake, filled with orange paste and sugar icing coating|359|4.1|80|2.1|||||
🍪|Cookie au chocolat, préemballé|Biscuit (cookie), with chocolate, prepacked|493|6.4|61|23.8|||||
🍦|Cône ou cornet classique, pour glace|Cone, wafer for ice cream|401|7.5|80.4|5|||||
🍪|Biscuit (génoise), fourré aux fruits (ex : orange, cerise…), nappé de chocolat|Biscuit sponge cake, filled with fruits and with chocolate covering|395|3.9|66.6|11.7|||||
🍪|Cookie aux pépites de chocolat et à la noix de coco, préemballé|Biscuit (cookie), with chocolate chips and coconut, prepacked|519|5.9|54.5|29.8|||||
🍚|Grains de blé soufflés au miel ou caramel, enrichis en vitamines et minéraux|Puffed wheat, with honey or caramel, fortified with vitamins and minerals|390|7.3|82.8|2|||||
🥣|Céréales pour petit déjeuner chocolatées, non fourrées, enrichies en vitamines et minéraux|Breakfast cereals with chocolate, extruded, not filled, fortified with vitamins and minerals|393|8.2|74.7|5.1|||||
🥣|Céréales pour petit déjeuner (aliment moyen)|Breakfast cereals (average)|402|8|73.2|7.2|||||
🥣|Muesli (aliment moyen)|Muesli (average)|433|8.9|63.4|14.3|||||
🥣|Pétales de maïs nature, enrichis en vitamines et minéraux|Corn flakes, plain, fortified with vitamins and minerals|368|6.9|80|1|||||
🍚|Riz soufflé nature, enrichi en vitamines et minéraux|Puffed rice, plain, fortified with vitamins and minerals|388|6.7|86.3|1.2|||||
🥣|Céréales pour petit déjeuner riches en fibres, au chocolat, enrichies en vitamines et minéraux|Breakfast cereals, rich in fibre, with chocolate, fortified with vitamins and minerals|389|9.2|71.9|4.7|||||
🍚|Riz soufflé chocolaté, non enrichi en vitamines et minéraux|Puffed rice, with chocolate, not fortified|387|6|83.3|2.3|||||
🥣|Céréales pour petit déjeuner chocolatées, non fourrées, non enrichies en vitamines et minéraux|Breakfast cereals with chocolate, not filled, not fortified|387|8.6|77.7|3.2|||||
🥣|Pétales de maïs nature, non enrichis en vitamines et minéraux|Corn flakes, plain, not fortified|372|6.9|82.4|0.7|||||
🥣|Céréales pour petit déjeuner fourrées au chocolat ou chocolat-noisettes, enrichies en vitamines et minéraux|Breakfast cereals, chocolate or chocolate-hazelnut filling, fortified with vitamins and minerals|440|7.1|67|15|||||
🥣|Céréales pour petit déjeuner fourrées au chocolat ou chocolat-noisettes, non enrichies en vitamines et minéraux|Breakfast cereals, chocolate or chocolate-hazelnut filling, not fortified|457|7|67.2|17.2|||||
🥣|Céréales pour petit déjeuner fourrées au lait ou à la vanille, enrichies en vitamines et minéraux|Breakfast cereals, vanilla or milk filling, fortified with vitamins and minerals|429|10.4|63.9|13.4|||||
🥣|Pétales de céréales au chocolat, avec ou sans fruits à coque, enrichis en vitamines et minéraux|Cereal flakes with chocolate, with or without nuts, fortified with vitamins and minerals|399|8|74.5|6.3|||||
🥣|Pétales de céréales aux fruits, enrichis en vitamines et minéraux|Cereal flakes with fruits, fortified with vitamins and minerals|377|8.1|80.6|1.6|||||
🥣|Pétales de céréales aux fruits à coque, enrichis en vitamines et minéraux|Cereal flakes with nuts, fortified with vitamins and minerals|392|8.2|73.5|5.5|||||
🥣|Pétales de céréales au chocolat, avec ou sans fruits à coque, non enrichis en vitamines et minéraux|Cereal flakes with chocolate, with or without nuts, not fortified|413|7.6|73.6|8.4|||||
🥣|Pétales de céréales aux fruits, non enrichis en vitamines et minéraux|Cereal flakes with fruits, not fortified|378|8.4|79.7|1.6|||||
🥣|Pétales de céréales, nature, sucrées, enrichies en vitamines et minéraux|Cereal flakes, plain, with sugar(s), fortified with vitamins and minerals|372|8.5|77.7|1.5|||||
🥣|Céréales pour petit déjeuner, enrichies en vitamines et minéraux (aliment moyen)|Breakfast cereals, fortified with vitamins and minerals (average)|408|7.7|72.8|8.2|||||
🥣|Céréales pour petit déjeuner, non enrichies en vitamines et minéraux (aliment moyen)|Breakfast cereals, not fortified (average)|386|8.4|77.1|3.4|||||
🥣|Céréales pour petit déjeuner riches en fibres, aux fruits ou fruits à coque, enrichies en vitamines et minéraux|Breakfast cereals, rich in fibre, with fruits or nuts, fortified with vitamins and minerals|395|8.6|64.5|9|||||
🥣|Céréales pour petit déjeuner riches en fibres, aux fruits ou fruits à coque, non enrichies en vitamines et minéraux|Breakfast cereals, rich in fibre, with fruits or nuts, not fortified|374|8.5|71.1|3.9|||||
🥣|Céréales pour petit déjeuner riches en fibres, nature, enrichies en vitamines et minéraux|Breakfast cereals, rich in fibre, plain, fortified with vitamins and minerals|361|11.9|67.7|2.1|||||
🥣|Céréales pour petit déjeuner riches en fibres, nature, non enrichies en vitamines et minéraux|Breakfast cereals, rich in fibre, plain, not fortified|368|8.5|74.8|1.9|||||
🥣|Céréales pour petit déjeuner au chocolat et caramel, extrudées, enrichies en vitamines et minéraux|Breakfast cereals with chocolate and caramel, extruded, fortified with vitamins and minerals|410|8.1|74.7|7.2|||||
🥣|Céréales pour petit déjeuner au chocolat et caramel, extrudées, non enrichies en vitamines et minéraux|Breakfast cereals with chocolate and caramel, extruded, not fortified|394|9.1|76.2|4.4|||||
🥣|Céréales pour petit déjeuner fourrées au lait ou à la vanille, non enrichies en vitamines et minéraux|Breakfast cereals, vanilla or milk filling, not fortified|440|7.9|67.5|14.5|||||
🍚|Grains de blé soufflés au miel ou caramel, non enrichis en vitamines et minéraux|Puffed wheat, with honey or caramel, not fortified|382|8.9|77.6|2.5|||||
🥣|Mélange de flocons de céréales, nature, non enrichi en vitamines et minéraux|Breakfast cereals, mix of flakes, plain, not fortified|341|10.2|61.7|3.2|||||
🥣|Pétales de céréales, nature, sucrées, non enrichies en vitamines et minéraux|Cereal flakes, plain, with sugar(s), not fortified|377|8|80.1|1.5|||||
🥣|Pétales de céréales, nature, sans sucres ajoutés, non enrichies en vitamines et minéraux|Cereal flakes plain, no added sugars, not fortified|369|12.2|70.2|2.8|||||
🥣|Pétales de maïs glacés au sucre, non enrichis en vitamines et minéraux|Corn flakes, sugar frosted, not fortified|381|6.2|85.4|1|||||
🥣|Muesli croustillant aux fruits, avec ou sans fruits à coque et/ou graines, non enrichi en vitamines et minéraux|Granola with fruits, with or without nut and seeds, not fortified|442|8.7|62.7|15.7|||||
🥣|Muesli croustillant au chocolat, non enrichi en vitamines et minéraux|Granola with chocolate, not fortified|446|9.2|64.7|15.1|||||
🥣|Muesli floconneux aux fruits, fruits à coque et/ou graines, enrichi en vitamines et minéraux|Muesli, with fruits, nuts and/or seeds, fortified with vitamins and minerals|378|9.5|68.9|5.3|||||
🥣|Muesli croustillant aux fruits, avec ou sans fruits à coque et/ou graines, enrichi en vitamines et minéraux|Granola with fruits, with or without nut and seeds, fortified with vitamins and minerals|464|8.4|60.4|19.4|||||
🥣|Muesli croustillant au chocolat, enrichi en vitamines et minéraux|Granola with chocolate, fortified with vitamins and minerals|469|8|61.9|19.7|||||
🥣|Muesli floconneux aux fruits, fruits à coque et/ou graines, sans sucres ajoutés, non enrichi|Muesli, with fruits, nuts and/or seeds, no added sugars, not fortified|374|10.3|59.8|8.1|||||
🥣|Céréales pour petit déjeuner très riches en fibres, nature, enrichies en vitamines et minéraux|Breakfast cereals, very rich in fibre, plain, fortified with vitamins and minerals|327|13.4|43.3|3.8|||||
🥣|Pétales de maïs glacés au sucre, enrichis en vitamines et minéraux|Corn flakes, sugar frosted, fortified with vitamins and minerals|381|4.2|88.6|0.5|||||
🌽|Boules de maïs soufflées au miel, non enrichies en vitamines et minéraux|Breakfast cereals, puffed corn with honey, not fortified|389|5.8|87.3|1.4|||||
🍚|Blé khorasan complet soufflé|Khorasan wheat, wholegrain, puffed|378|6.7|80.5|2|||||
🍚|Riz soufflé chocolaté, enrichi en vitamines et minéraux|Puffed rice, with chocolate, fortified with vitamins and minerals|382|6.8|81.8|2|||||
🌽|Boules de maïs soufflées au miel, enrichies en vitamines et minéraux|Breakfast cereals, puffed corn with honey, fortified with vitamins and minerals|384|5.6|86.6|0.9|||||
🥣|Muesli floconneux aux fruits, fruits à coque et/ou graines, non enrichi en vitamines et minéraux|Muesli, with fruits, nuts and/or seeds, not fortified|371|10.6|60.9|7|||||
🥣|Muesli enrichi en vitamines et minéraux (aliment moyen)|Muesli, fortified with vitamins and minerals (average)|436|8.8|63.6|14.6|||||
🥣|Muesli non enrichi en vitamines et minéraux (aliment moyen)|Muesli, not fortified (average food)|409|9.6|61.8|11.6|||||
🥣|Céréales pour petit déjeuner au miel ou caramel, soufflées ou extrudées, enrichies en vitamines et minéraux|Breakfast cereals, puffed or extruded, with honey or caramel, fortified with vitamins and minerals|388|7.4|75.4|4.6|||||
🥣|Céréales pour petit déjeuner au miel ou caramel, soufflées ou extrudées, non enrichies en vitamines et minéraux|Breakfast cereals, puffed or extruded, with honey or caramel, not fortified|382|6.7|80.1|2.8|||||
🥣|Muesli croustillant aux fruits à coque et/ou graines uniquement, enrichi en vitamines et minéraux|Granola with nuts and/or seeds only, fortified with vitamins and minerals|433|9.8|63.3|13.8|||||
🥣|Muesli croustillant aux fruits à coque et/ou graines uniquement, non enrichi en vitamines et minéraux|Granola with nuts and/or seeds only, not fortified|450|10|61.2|16.5|||||
🍫|Barre céréalière pour petit déjeuner au lait, au chocolat ou non, enrichie en vitamines et minéraux|Cereal bar, for breakfast, with milk, with chocolate or not, fortified with vitamins and minerals|382|7.1|79.5|3.2|||||
🍫|Barre céréalière 'équilibre' aux fruits, enrichie en vitamines et minéraux|Cereal bar with fruit, fortified with vitamins and minerals|382|6.1|73.3|6.5|||||
🍫|Barre céréalière 'équilibre' au chocolat, enrichie en vitamines et minéraux|Cereal bar with chocolate, fortified with vitamins and minerals|407|6|70.3|10.9|||||
🍫|Barre céréalière diététique hypocalorique|Cereal bar, low calorie|391|5.9|71|11.2|||||
🍫|Barre céréalière au chocolat|Cereal bar with chocolate|451|6.5|73|14.9|||||
🍫|Barre céréalière aux fruits|Cereal bar with fruit|379|5.5|74.1|7.1|||||
🌰|Barre céréalière aux amandes ou noisettes|Cereal bar with almonds or hazelnuts|444|8.7|60.6|18.2|||||
🍫|Barre céréalière au chocolat et aux fruits|Cereal bar with chocolate and fruits|419|5.7|70.4|11.8|||||
🍰|Baba au rhum, rayon frais|Rum baba, refrigerated|174|2.8|28.3|2.4|||||
🍰|Gâteau (aliment moyen)|Cake (average)|410|5.5|51.8|19.6|||||
🍰|Cheesecake, préemballé|Cheesecake, prepacked|337|5.4|34.1|19.7|||||
🍰|Gâteau Paris-Brest (pâte à choux crème mousseline praliné)|Chou pastry with praline flavoured custard|327|5.4|29.1|20.5|||||
🍰|Forêt noire, pâtisserie type génoise au chocolat et crème multi-couches, avec ou sans cerises|Sponge cake with chocolate with or without cherry 'black forest cake'|317|3.7|39.1|14.8|||||
🍰|Gâteau mousse de fruits sur génoise, type miroir, bavarois|Sponge cake with fruit mousse|265|2.8|30.8|14.5|||||
🍰|Entremets type Opéra|Dessert, Opera cake type|392|5.2|37.6|24|||||
🍰|Fraisier ou framboisier|Sponge sandwich cake filled and topped with strawberries or raspberries|221|2.6|25|12|||||
🍰|Baba au rhum, artisanal|Rum baba, from bakery|243.3|2.2|36.3|9.9|||||
🧁|Canelé|Canelé cake|298|5|61|3.2|||||
🥐|Kouign amann, préemballé|Kouign amann, Buttered and caramelized milkbread cake, prepacked|489|3.6|53.2|28.8|||||
🍪|Macaron moelleux fourré à la confiture ou à la crème|Macaroon filled with jam or cream|448|11|56.5|19|||||
🍰|Bûche de Noël pâtissière|Christmas log cake|363|4.2|39.8|20.4|||||
🍰|Brownie au chocolat et aux fruits à coques, préemballé|Brownie (chocolate cake), with nuts, prepacked|466|6.6|45.9|27.7|||||
🍰|Brownie au chocolat, préemballé|Brownie (chocolate cake), prepacked|458|5.9|50.6|25.4|||||
🥥|Rocher coco ou congolais (petit gâteau à la noix de coco), préemballé|Rock-shaped coconut cake, prepacked|459|4|56.1|23|||||
🍪|Biscuit de Savoie|Savoy-style sponge cake|260|5.9|56.3|0.8|||||
🧈|Quatre-quarts (beurre, oeufs, sucre, farine), artisanal|Butter pound cake, traditional|440|5.9|46|25.6|||||
🧈|Quatre-quarts (beurre, oeufs, sucre, farine), préemballé|Butter pound cake, prepacked|434|5.9|48.2|23.9|||||
🍰|Barre pâtissière, préemballée|Pound cake, prepacked|378|5.4|54.7|14.9|||||
🍰|Gâteau moelleux au citron, préemballé|Soft cake, with lemon, prepacked|411|6.8|49.6|20.4|||||
🍰|Gâteau breton fourré à la crème de pruneaux, préemballé|Breton pudding cake with prunes filling, prepacked|453|5.2|59.3|21.3|||||
🍰|Far breton aux pruneaux|Breton pudding cake with prunes|229|5.1|32|8|||||
🥐|Kouign Amann, artisanal|Kouign amann, Buttered and caramelized milkbread cake, from bakery|449|5.8|48.7|25.1|||||
🍞|Pain d'épices, préemballé|Gingerbread, prepacked|318|3.1|71.8|1.1|||||
🍞|Pain d'épices fourré aux fruits ou nonnette, préemballé|Gingerbread with filling, prepacked|338|3.9|75|2.1|||||
🌰|Baklava ou baklawa (pâtisserie orientale aux amandes et sirop)|Baklava (oriental pastry with almonds and syrup)|459|10.4|49.2|24.5|||||
🌰|Corne de gazelle (pâtisserie orientale aux amandes en forme de croissant recouverte de sucre glace)|Gazelle horn (oriental pastry with almonds, crescent shaped and covered with icing sugar)|474|8.6|60.2|22.1|||||
🥬|Chou à la crème, sans précision (chantilly ou pâtissière)|Chou pastry filled cream (whipped or custard)|325|4.5|25.1|22.9|||||
🥬|Chou à la crème chantilly, Saint-honoré|Chou pastry filled with whipped cream|337|4.6|22.9|25|||||
🥬|Chou à la crème pâtissière|Chou pastry filled with custard cream|225|4.3|34.9|7.3|||||
🍰|Éclair|Eclair|264|5.8|31.6|11.8|||||
🥧|Tarte aux fruits et crème pâtissière|Fruit pie with custard cream|205|2.9|30|7.7|||||
🥧|Tarte normande aux pommes (garniture farine, oeufs, crème, sucre, calvados), artisanale|Apple pie with custard (flour, eggs, cream, sugar, apple alcohol), from bakery|313|4.4|38.7|15|||||
🥧|Tarte au citron|Lemon tart|319|5.6|43.1|13.6|||||
🥧|Tarte ou tartelette aux pommes|Apple tart|227|2.5|32.7|8.8|||||
🥧|Tarte aux fraises, artisanale|Strawberries tart, from bakery|318|3.2|31|19.8|||||
🥧|Crumble aux pommes, préemballé|Apple crumble, prepacked|226|1.7|35.4|8.2|||||
🥧|Tarte aux abricots|Apricots tart|285|3.2|41|10.7|||||
🥧|Tarte aux fruits rouges|Red berries tart|231|3.5|36.5|6.9|||||
🥧|Tarte tatin aux pommes|Tatin tart (caramelized upside-down apple tart)|245|1.8|38.1|9.2|||||
🥧|Tarte au chocolat, fabrication artisanale|Chocolate tart, from bakery|469|5.9|40.9|30.7|||||
🥧|Tarte ou tartelette aux fruits (aliment moyen)|Fruit tart (average)|245|3.2|34.1|10|||||
🍮|Flan pâtissier aux oeufs ou à la parisienne|Flan tart with eggs|211|4|33.2|6.8|||||
🍰|Charlotte aux fruits|Fruit charlotte|200|5.2|28.2|6.6|||||
🍰|Gâteau moka ou gâteau au café|Moka cake|386|4.1|23|30.8|||||
🍰|Gâteau au chocolat, préemballé|Chocolate cake, prepacked|445|5.9|51|24|||||
🍰|Gâteau au chocolat type fondant ou mi-cuit, préemballé|Chocolate soft cake, prepacked|467|6|43|29.7|||||
🍰|Gâteau ou cake au yaourt, préemballé|Yogurt cake, prepacked|409|5.9|52|19.1|||||
🍰|Gâteau moelleux nature type génoise, préemballé|Soft cake, plain, sponge cake type, prepacked|378|6.7|57.6|13.2|||||
🍪|Galette des rois feuilletée, fourrée à la pomme|Twelfth Night cake (puff pastry filled with applesauce)|289|3.4|29.1|17.2|||||
🍪|Galette des rois feuilletée, fourrée frangipane, et Pithiviers|Twelfth Night cake (puff pastry filled with almond paste)|438|7.6|33.4|30|||||
🥞|Crêpe, nature, préemballée, rayon frais|Crepe, plain, prepacked, refrigerated|257|6.3|41.6|6.8|||||
🥞|Crêpe, nature, préemballée, rayon température ambiante|Crepe, plain, prepacked, room temperature|389|7.7|59.9|12.8|||||
🥞|Galette de sarrasin, nature, souple (à garnir) préemballée|Buckwheat crepe, plain, to be filled, prepacked|161|5.3|30.5|1.7|||||
🍰|Gâteau basque à la crème pâtissière|Basque cake (shortbread), with custard cream|340|3.8|51.5|13|||||
🍰|Gâteau basque aux cerises|Basque cake (shortbread), with cherries|395|4.3|63.3|13.5|||||
🥞|Crêpe fourrée au chocolat et aux billes de céréales croustillantes, préemballée|Crepe filled chocolate and cerels balls, prepacked|448|6.8|58.3|20.3|||||
🥞|Crêpe fourrée au sucre, préemballée|Crepe filled with sugar, prepacked|406|6.6|58.7|15.8|||||
🥞|Crêpe fourrée à la confiture, faite maison|Crepe filled with jam, home-made|296|6.5|54|5.7|||||
🥞|Crêpe fourrée au chocolat ou à la pâte à tartiner chocolat et noisettes, faite maison|Crepe filled with chocolate or chocolate and hazelnut spread, home-made|388|7.8|54.3|15.1|||||
🥞|Pancake (petite crêpe épaisse), sucrée, préemballée|Pancake, with sugar(s), prepacked|358|5.5|45.3|16.6|||||
🥞|Pancake (petite crêpe épaisse), fourrée à la pâte à tartiner chocolat noisette, préemballée|Pancake filled with chocolate and hazelnut spread, prepacked|331|6.8|50.1|11|||||
🥞|Crêpe fourrée au chocolat, préemballée|Crepe filled with chocolate, prepacked|439|6.8|58.6|19.1|||||
🥞|Crêpe fourrée fraise, préemballée|Crepe with strawberry filling, prepacked|351|5|64.3|7.9|||||
🧇|Gaufre fine fourrée au miel, au caramel ou à la vergeoise, préemballée|Wafer biscuit, thin, filled with honey, caramel or soft brown sugar, prepacked|455|4.6|67|18.3|||||
🧇|Gaufre bruxelloise ou liégeoise nature, artisanale|Waffle, from bakery, plain, from bakery|301|8|36.1|13.4|||||
🧇|Gaufre moelleuse (type bruxelloise ou liégeoise), nature ou sucrée, préemballée|Soft waffle (Brussels-style), plain or with sugar(s), prepacked|455|6.2|52.1|24.1|||||
🧇|Gaufre moelleuse (type bruxelloise ou liégeoise), au chocolat, préemballée|Soft waffle (Brussels-style), with chocolate, prepacked|460|5.6|54.4|23.9|||||
🧇|Gaufre croustillante (fine ou sèche), nature ou sucrée, préemballée|Wafer biscuit, crunchy (thin or dried), plain or with sugar(s), prepacked|477|6.2|67.6|19.7|||||
🍩|Beignet ou donut rond moelleux, sans fourrage, saupoudré de sucre|Doughnut, plain, sprinkled with sugar|404|7.2|39.4|23.7|||||
🍩|Beignet ou donut fourré aux fruits (fourrage type confiture), préemballé|Doughnut filled with fruit filling (e.g. jam), prepacked-> ARCHIVE|391|5.1|49.5|19|||||
🍩|Beignet ou donut fourré ou nappé goût chocolat ou chocolat noisette, préemballé|Doughnut filled or covered with chocolate or with chocolate and hazelut paste, prepacked|407|5.3|48|21|||||
🍰|Pâtisserie (aliment moyen)|Pastry (average)|279|4.1|35.5|12.9|||||
🍰|Cake aux fruits (confits et/ou raisins secs), préemballé|Fruit cake (candied fruits and/or raisins), prepacked|360|4.2|55.2|12.6|||||
🍰|Gâteau marbré au chocolat, préemballé|Marble cake, prepacked|438|5.7|50.5|23.2|||||
🍰|Gâteau moelleux nature, préemballé|Soft cake, plain, prepacked|438|5.4|53.1|22.4|||||
🍰|Gâteau moelleux aux fruits, préemballé|Soft cake, with fruits, prepacked|382|3|69|10|||||
🍰|Gâteau moelleux aux fruits à coque, type gâteau creusois, préemballé|Soft cake with nuts, prepacked|418|6.3|48.8|21.5|||||
🍰|Gâteau moelleux fourré au chocolat, type mini-cake, mini-roulé, ourson…, préemballé|Soft cake filled with chocolate, prepacked|414|5.4|55.4|18.2|||||
🍰|Gâteau moelleux fourré aux fruits type mini-roulé ou mini-cake fourré, préemballé|Soft cake filled with fruits, mini sponge roll type, prepacked|374|4.6|57.7|12.8|||||
🍰|Gâteau moelleux aux pépites de chocolat, type mini-cake, préemballé|Soft cake, with chocolate chips, prepacked|442|5.4|50.2|23.6|||||
🍰|Gâteau moelleux fourré au chocolat et enrobé ou nappé de chocolat, préemballé|Soft cake filled with chocolate and with chocolate coating, prepacked|440|5|53.8|21.8|||||
🍰|Gâteau moelleux fourré au chocolat et au lait, enrobé de chocolat, préemballé|Soft cake filled with chocolate and milk, with chocolate coating prepacked|446|5.8|52.9|23.1|||||
🧁|Muffin, aux fruits (myrtilles et autres), préemballé|Muffin, with fruits (e.g. blueberries), prepacked|397|4.8|49.1|19.9|||||
🧁|Muffin, au chocolat, préemballé|Muffin, with chocolate, prepacked|444|5.6|52.5|23|||||
🧁|Madeleine, pur beurre, préemballée|Madeleine cake, pure butter, prepacked|453|5.9|52.4|24.1|||||
🧁|Madeleine au chocolat (nappage, pépites ou fourrage…), préemballée|Madeleine cake, with chocolate, prepacked|447|5.5|53.7|22.7|||||
🧁|Madeleine ordinaire, préemballée|Madeleine cake, prepacked|441|5.5|55.3|21.6|||||
🥧|Tarte aux poires amandine|Pear tart with almonds|310|4.9|37.7|14.9|||||
🍰|Gâteau aux amandes type financier, préemballé|Almond cake, financier, prepacked|447|8.3|44.3|25.7|||||
🍰|Mille-feuille|Mille-feuille pastry|292|3.9|43.7|11.3|||||
🍰|Gâteau moelleux sans gluten (cake, madeleine…), préemballé|Soft cake, without chocolate, gluten free, prepacked|443|4.7|50.7|24.2|||||
🍰|Gâteau moelleux sans gluten (cake, brownie…), au chocolat, préemballé|Soft cake, with chocolate, gluten free, prepacked|434|5.4|49.6|24.4|||||
🍨|Glace à l'eau ou sorbet ou crème glacée, tout parfum (aliment moyen)|Ice cream or sorbet or ice pop, any flavour (average)|249|2.7|32|11.9|||||
🍨|Barre glacée chocolatée|Ice cream bar, chocolate|354|4.8|37|20.5|||||
🍨|Glace ou crème glacée, bâtonnet enrobage chocolat|Ice cream, stick, chocolate-coated|329|3.3|33.3|20|||||
🍨|Glace ou crème glacée, cône (taille standard)|Ice cream, cone (normal size)|290|3.5|36.8|13.5|||||
🍨|Glace ou crème glacée, en bac|Ice cream, in box|191|2.5|26.1|8.4|||||
🍨|Glace au yaourt|Frozen yogurt|126|3.5|22.7|2.2|||||
🍨|Glace ou crème glacée, gourmande, en bac|Ice cream, gourmet, in box|231|3.3|29.4|11|||||
🍨|Glace ou crème glacée, gourmande, en pot|Ice cream, gourmet, in cup|256|3.9|29.2|13.6|||||
🍨|Glace ou crème glacée, mini cône|Ice cream, cone, mini|351|3.9|40.2|19|||||
🍨|Glace ou crème glacée, pot individuel|Ice cream, in individual cup|233|3.6|23.3|13.8|||||
🍨|Glace ou crème glacée, bac ou pot (aliment moyen)|Ice cream, box or cup (average)|171|2.8|25|6.5|||||
🍨|Glace ou crème glacée, petit pot enfant|Ice cream, in cup for children|170|2.3|24.9|6.6|||||
🍨|Glace ou crème glacée, bâtonnet enrobage fruits|Ice cream, stick, fruit-coated|160|1.5|26.8|5.1|||||
🍧|Sorbet, bâtonnet|Sorbet, stick|103|0.2|24.8|0.3|||||
🍧|Sorbet, en bac|Sorbet, in box|122|0.4|28.7|0.6|||||
🍧|Sorbet, pot individuel|Sorbet, in individual cup|126|0.5|28.4|1|||||
🍨|Glace à l'eau|Ice lolly|83.8|0.2|20.5|0.2|||||
🍧|Sorbet, cône|Sorbet, cone|216|1.8|38.2|5.8|||||
🍨|Profiterole avec glace vanille et sauce chocolat|Profiteroles (chou pastry), with vanilla ice cream and chocolate sauce|286|5.4|31.4|14.9|||||
🍑|Pêche melba|Peach melba (with vanilla ice cream and raspberry sauce)|119|2.1|18.8|3.6|||||
🍨|Dessert glacé type mystère ou vacherin|Frozen dessert, ice cream with meringue|226|2.9|32.9|9|||||
🍨|Dessert glacé type sundae|Frozen dessert, Sundae ice cream type|211|2.4|30.8|8.7|||||
🍨|Dessert glacé feuilleté, à partager|Frozen dessert, crispy chocolate and ice cream, to share|242|2.4|27.3|13.6|||||
🥚|Omelette norvégienne|Baked Alaska|212|3.6|34.8|6.5|||||
🍐|Poire belle Hélène|Belle Helene pear (cooked pear topped with hot chocolate sauce on a bed of vanilla ice cream)|196|2.7|23.5|9.6|||||
🍬|Nougat glacé|Iced nougat|249|4.5|26.4|13.4|||||
🍋|Citron givré ou orange givrée (sorbet)|Frosted lemon or orange (sorbet)|133|0.1|29.1|1.8|||||
🍨|Coupe glacée type café ou chocolat liégeois|Goblet of ice cream, coffe or chocolate ice cream topped with whipped cream|210|2.7|28.7|9.2|||||
🍰|Bûche glacée|Ice cream log|219|2.8|29.8|9.6|||||
🍨|Coupe glacée parfum pêche Melba ou poire Belle-Hélène|Goblet of ice cream, Belle-Hélène pear or Melba peach-style|160|1.5|28.9|4.1|||||
🧈|Beurre à 80% MG minimum, doux|Butter, 80% fat minimum, unsalted|753|0.6|0.7|83|||||
🫒|Huile de beurre ou beurre concentré|Butter oil or concentrated butter|900|0.3|0|99.9|||||
🧈|Beurre à 80% MG, demi-sel|Butter, 80% fat minimum, half-salted|725|0.8|0.5|80|||||
🧈|Beurre à 80% MG, salé|Butter, 80% fat minimum, salted|732|0.5|0.7|80.8|||||
🧈|Beurre à 80% MG minimum, doux, tendre|Butter, 82% fa minimumt, unsalted, easy-to-spread|755|0.7|0.5|83.4|||||
🧈|Beurre à 60-62% MG, à teneur réduite en matière grasse, doux|Butter, 60-62% fat, light, unsalted|550|0.6|0.7|60.6|||||
🧈|Beurre à 60-62% MG, à teneur réduite en matière grasse, demi-sel|Butter, 60-62% fat, light, half-salted|555|0.9|0.5|61|||||
🧈|Beurre ou assimilé allégé (léger ou à teneur réduite en matière grasse), doux (aliment moyen)|Butter spread, reduced fat, unsalted (average)|367|0.3|3.7|39.1|||||
🧈|Beurre sans précision sur la teneur en matière grasse (allégé ou non), demi-sel (aliment moyen)|Butter, unknown fat content, half-salted (average)|712|0.8|0.5|78.6|||||
🧈|Beurre ou assimilé sans précision sur la teneur en matière grasse, doux (aliment moyen)|Butter, unknown fat content, unsalted (average)|731|0.6|0.9|80.5|||||
🧈|Beurre à 39-41% MG, léger, doux|Butter, light, 39-41% fat, unsalted|390|0.3|3.6|41.7|||||
🧈|Beurre à 39-41% MG, léger, demi-sel|Butter, light, 39-41% fat, half-salted|376|0|4|40|||||
🧈|Matière grasse laitière à 15-25% MG, légère, 'à tartiner', doux, enrichie en vitamine(s)|Spreadable dairy fat 15-25% fat, light, spreadable, unsalted, fortified with vitamin(s)|197|0.2|6.2|19.1|||||
🫒|Huile ou beurre de cacao|Cocoa butter|900|0|0|100|||||
🫒|Huile ou graisse de coco, sans précision|Coconut fat or oil|897|0|0.4|99.5|||||
🫒|Huile ou graisse de coco, vierge|Coconut fat or oil, virgin|899|0.2|0|99.9|||||
🫒|Huile ou graisse de coco (coprah), raffinée|Coconut fat or oil, refined|900|0|0|100|||||
🧈|Matière grasse ou graisse végétale solide (type margarine) pour friture ou graisse à frire|Solid vegetal fat (margarine type), for frying|898|0.2|0|99.8|||||
🫒|Huile ou beurre de karité|Shea butter or shea oil|900|0|0|100|||||
🫒|Huile pour friture, sans précision|Frying oil|900|0|0|100|||||
🫒|Huile de palme, raffinée|Palm oil, refined|900|0|0|100|||||
🫒|Huile ou graisse de palmiste, sans précision|Palm kernel fat|900|0|0|100|||||
🫒|Huile végétale (aliment moyen)|Vegetable oil (average)|899|0.2|0|99.9|||||
🫒|Huile de noyaux d'abricot|Apricot kernel oil|900|0|0|100|||||
🫒|Huile d'amande|Almond oil|900|0|0|100|||||
🫒|Huile d'arachide|Peanut oil|899|0.2|0|99.9|||||
🫒|Huile d'avocat|Avocado oil|900|0|0|100|||||
🫒|Huile de germe de blé|Wheat germ oil|900|0|0|100|||||
🫒|Huile de colza|Rapeseed oil|900|0|0|100|||||
🫒|Huile de coton|Cottonseed oil|900|0|0|100|||||
🫒|Huile de lin|Linseed oil|900|0|0|100|||||
🫒|Huile de maïs|Maize/corn oil|900|0|0|100|||||
🫒|Huile de noisette|Hazelnut oil|900|0|0|100|||||
🫒|Huile de noix|Walnut oil|900|0|0|100|||||
🫒|Huile d'olive vierge extra|Olive oil, extra virgin|899|0.2|0|99.9|||||
🫒|Huile de pavot|Poppyseed oil|900|0|0|100|||||
🫒|Huile de pépins de raisin|Grapeseed oil|900|0|0|100|||||
🫒|Huile de son de riz|Rice bran oil|900|0|0|100|||||
🫒|Huile de sésame|Sesame oil|900|0|0|100|||||
🫒|Huile de soja|Soy oil|900|0|0|100|||||
🫒|Huile de tournesol|Sunflower oil|900|0.2|0|100|||||
🫒|Huile combinée (mélange d'huiles)|Combined oil (blended vegetable oils)|897|0|0.5|99.5|||||
🫒|Huile combinée, mélange d'huile d'olive et de graines|Combined oil (mix of olive oil and seeds oil)|900|0|0|100|||||
🫒|Huile de chanvre|Hemp oil|900|0|0.5|100|||||
🫒|Huile d'argan ou d'argane|Argan oil|889|0|0|98.7|||||
🧈|Matière grasse tartinable à teneur en MG <= 41%, doux, aux stérols végétaux|Spreadable fat <= 41% fat, unsalted, with plant strols|321.2|0.2|1.3|35|||||
🧈|Matière grasse tartinable à teneur en MG > 62%, doux, riche en oméga 3|Spreadable fat > 62% fat, unsalted, rich in omega 3|616|0|0|67.7|||||
🧈|Matière grasse tartinable à teneur en MG > 62%, doux, standard|Spreadable fat > 62% fat, unsalted, standard|650|0|0.1|72.1|||||
🧈|Matière grasse tartinable à teneur en MG > 41% et <= 62%, doux, standard|Spreadable fat > 41% fat and <= 62% fat, unsalted, standard|540|0.2|0.1|60|||||
🧈|Matière grasse tartinable à teneur en MG <= 41%, doux, standard|Spreadable fat <= 41% fat, unsalted, standard|366|1.4|2.9|38.6|||||
🧈|Matière grasse tartinable à teneur en MG > 62%, demi-sel, standard|Spreadable fat > 62% fat, half-salted|630|0.2|0.5|70|||||
🧈|Matière grasse tartinable à teneur en MG > 41% et <= 62%, demi-sel, standard|Spreadable fat > 41% fat and <= 62% fat, half-salted|516|0|0.3|57.3|||||
🧈|Matière grasse tartinable à teneur en MG > 41% et <= 62%, doux, aux stérols végétaux|Spreadable fat > 41% fat and <= 62% fat, unsalted, with plant sterols|547|0.2|0|60.8|||||
🧈|Matière grasse tartinable à teneur en MG > 41% et <= 62%, doux, riche en oméga 3|Spreadable fat > 41% fat and <= 62% fat, unsalted, rich in omega 3|508|0.1|0.1|56.4|||||
🧈|Matière grasse tartinable à teneur en MG > 41% et <= 62%, demi-sel, riche en oméga 3|Spreadable fat > 41% fat and <= 62% fat, half-salted, rich in omega 3|506|0|0|56.3|||||
🧈|Matière grasse tartinable à teneur en MG <= 41%, demi-sel, aux stérols végétaux|Spreadable fat <= 41% fat, half-salted, with plant sterols|321|0.2|1.4|35|||||
🧈|Matière grasse tartinable à teneur en MG <= 41%, doux, riche en oméga 3|Spreadable fat <= 41% fat, unsalted, rich in omega 3|308|0|0.4|34|||||
🧈|Matière grasse tartinable à teneur en MG <= 41%, demi-sel, standard|Spreadable fat <= 41% fat, half-salted, standard|356|0.8|2.8|38|||||
🧈|Matière grasse tartinable, sans précision sur la teneur en matière grasse, doux, standard (aliment moyen)|Spreadable fat, fat % unknown, unsalted (average)|557|0.3|0.4|61.7|||||
🧈|Matière grasse tartinable, sans précision sur la teneur en matière grasse, demi-sel, standard (aliment moyen)|Spreadable fat, fat % unknown, half-salted (average)|502|0.1|0.7|55.5|||||
🧈|Matière grasse tartinable, sans précision sur la teneur en matière grasse, doux, riche en oméga 3 (aliment moyen)|Spreadable fat, fat % unknown, unsalted, rich in omega 3 (average)|501|0.1|0.1|55.6|||||
🫒|Huile de foie de morue|Cod liver oil|900|0|0|100|||||
🫒|Huile de sardine|Sardine oil|900|0|0|100|||||
🫒|Huile de saumon|Salmon oil|900|0|0|100|||||
🫒|Huile de hareng|Herring oil|900|0|0|100|||||
🧈|Saindoux|Lard or pork fat|900|0|0|100|||||
🥓|Lard gras, cru|Pork fat, raw|810|2.9|0|88.7|||||
🍗|Graisse de poulet|Chicken fat|898|0|0|99.8|||||
🍗|Graisse de canard|Duck fat|898|0|0|99.8|||||
🍗|Graisse d'oie|Goose fat|898|0|0|99.8|||||
🍗|Graisse de dinde|Turkey fat|898|0|0|99.8|||||
🥫|Sauce (aliment moyen)|Sauce (average)|246|1.5|6.7|23.3|||||
🥫|Ketchup, préemballé|Ketchup, prepacked|108|1.2|23.7|0.2|||||
🥫|Sauce tartare, préemballée|Tartare sauce, prepacked|500|0.9|5.1|52.7|||||
🥫|Mayonnaise (70% MG min.), préemballée|Mayonnaise (70% fat min.), prepacked|692|1.3|3.4|74.5|||||
🥫|Ketchup allégé en sucres, préemballé|Ketchup, reduced sugar, prepacked|68.6|1.3|13.8|0.1|||||
🥫|Mayonnaise à teneur réduite en matière grasse ou mayonnaise allégée, préemballée|Mayonnaise, reduced fat or light mayonnaise, prepacked|297|1.1|8.8|28.5|||||
🥫|Sauce barbecue, préemballée|Barbecue sauce, prepacked|136|0.6|30.3|0.6|||||
🥫|Sauce soja, préemballée|Soy sauce, prepacked|39.9|7.2|1.7|0.5|||||
🥫|Sauce vinaigrette à l'huile d'olive (50 à 75% d'huile), préemballée|Salad dressing, olive oil (50-75% fat), prepacked|471|0.7|3|50.5|||||
🥫|Sauce vinaigrette allégée en matière grasse (25 à 50% d'huile), préemballée|Salad dressing, reduced fat (25-50% of oil), prepacked|251|0.2|2.4|26.4|||||
🥫|Sauce vinaigrette (50 à 75% d'huile), préemballée|Salad dressing, (50-75% of oil), prepacked|475|0.6|2.9|51|||||
🥫|Harissa (sauce au piment), préemballée|Harissa (hot spicy sauce), prepacked|76.4|2.7|7.3|2.9|||||
🥫|Sauce bourguignonne, préemballée|Burgundy-style sauce, prepacked|439|1.3|7.8|44.6|||||
🥫|Sauce moutarde, préemballée|Mustard sauce, prepacked|233|1.7|4.7|22.8|||||
🥫|Sauce au yaourt, faite maison|Yogurt sauce, homemade|98.5|3.6|5|6.9|||||
🥫|Sauce américaine, préemballée|American-style sauce, prepacked|409|1.3|10|39.8|||||
🥫|Sauce aïoli, préemballée|Aioli sauce (garlic and olive oil mayonnaise), prepacked|480|1.1|5.4|50.2|||||
🥫|Sauce crudités ou sauce salade, préemballée|Salad dressing, prepacked|303|0.6|6.2|30.5|||||
🥫|Sauce nuoc mâm ou sauce au poisson, préemballée|Nuoc mam sauce or fish sauce, prepacked|81.2|9.3|10.9|0|||||
🥫|Sauce burger, préemballée|Burger sauce, prepacked|427|1.3|13.2|40.4|||||
🥫|Sauce crudités ou sauce salade, allégée en matière grasse, préemballée|Salad dressing, reduced fat, prepacked|160|0.8|6.7|14.3|||||
🥫|Sauce kebab, préemballée|Kebab sauce, prepacked|433|1.2|6.9|44.1|||||
🥫|Sauce rouille, préemballée|Rouille sauce (mayonnaise with garlic, chilli pepper and fish broth), prepacked|551|0.6|2.7|59.8|||||
🥫|Sauce au poivre, froide, préemballée|Pepper sauce, condiment, cold, prepacked|472|0.7|5.8|49.3|||||
🥫|Sauce froide (aliment moyen)|Sauce, cold (average)|318|0.8|6.2|31.9|||||
🥫|Sauce soja sucrée, préemballée|Soy sauce, with sugar(s), prepacked|171|2.9|39.5|0.5|||||
🥫|Sauce pour nems à base de nuoc-mam dilué, préemballée|Sauce for fried spring rolls, nuoc mam based, prepacked|132|1.4|31.2|0.5|||||
🥫|Sauce végétale type bolognaise, aux protéines de soja, préemballée|Bolognese-type vegetarian sauce, with soya proteins, prepacked|68|3.6|5|3|||||
🥫|Sauce d'huître, préemballée|Oyster sauce, prepacked|50.7|1.4|10.6|0.2|||||
🥫|Sauce algérienne, préemballée|Algerian style sauce, prepacked|486|1.8|14|46.8|||||
🥫|Sauce andalouse, préemballée|Andalusian style sauce, prepacked|548|1.6|8|56.5|||||
🥫|Sauce cocktail, préemballée|Cocktail style sauce, prepacked|572|1.3|9.2|58.7|||||
🥫|Sauce pommes frites, préemballée|Pommes frites sauce, prepacked|330|0.8|10.3|31.6|||||
🥫|Sauce samouraï, préemballée|Samourai style sauce, prepacked|523|1.1|5.1|55.2|||||
🥫|Sauce au curry, froide, préemballée|Curry sauce, cold, prepacked|367|0.9|8.5|36.5|||||
🥫|Sauce Caesar, préemballée|Salad dressing, Caesar style, prepacked|448|1.8|7|45.7|||||
🥫|Sauce teriyaki, préemballée|Teriyaki sauce, prepacked|88.1|5.9|16|0|||||
🥫|Sauce béchamel, préemballée|Béchamel sauce, prepacked|105|2.6|6.2|7.4|||||
🥫|Sauce béarnaise, préemballée|Béarnaise sauce, prepacked|455|0.9|4.9|47.7|||||
🥫|Sauce hollandaise, préemballée|Hollandaise sauce, prepacked|197|1.2|3.2|19.8|||||
🥫|Sauce tomate aux oignons, préemballée|Tomato sauce, with onions, prepacked|78.8|1.5|7.7|4.2|||||
🥫|Sauce armoricaine, préemballée|Armorican-style sauce, prepacked|83.6|2.1|4|6.6|||||
🥫|Sauce tomate à la viande ou sauce bolognaise, préemballée|Bolognese sauce or tomato sauce with meat, prepacked|93.8|4.2|7.3|4.8|||||
🥫|Sauce au poivre vert, préemballée|Green pepper sauce, prepacked|88.9|1.3|5.3|6.7|||||
🥫|Sauce madère, préemballée|Madeira wine sauce, prepacked|37.6|0.6|3.6|2.2|||||
🥫|Sauce à l'échalote à la crème, préemballée|Cream sauce with shallots, prepacked|106|1.7|11.9|5.5|||||
🥫|Sauce carbonara, préemballée|Carbonara sauce (cream sauce with lardoons), prepacked|160|5.2|4.7|12.8|||||
🥫|Sauce chasseur, préemballée|Hunter-style sauce (white wine sauce with mushrooms, shallots and tomatoes), prepacked|38.8|1.2|4.7|1.6|||||
🥫|Sauce au curry, chaude, préemballée|Curry sauce, warm, prepacked|77.4|1|10.6|3.2|||||
🥫|Sauce au beurre blanc, préemballée|White butter sauce, prepacked|212|1.1|3.4|21.4|||||
🥫|Sauce béchamel au beurre, faite maison|Béchamel sauce, w butter, homemade|147|3.8|9|10.6|||||
🥫|Sauce au beurre, préemballée|Butter sauce, prepacked|192|2.2|5.2|17.9|||||
🥫|Sauce à la crème|Cream sauce|78.2|1.1|5.9|5.5|||||
🥫|Sauce aux champignons, préemballée|Mushroom sauce, prepacked|98.8|3.2|6.3|6.3|||||
🥫|Sauce à la crème aux épices|Cream sauce with spices|82.5|1.2|6.2|5.8|||||
🥫|Sauce à la crème aux herbes|Cream sauce with herbs|76.6|1.1|5.5|5.5|||||
🥫|Sauce aigre douce, préemballée|Sweet and sour sauce, prepacked|153|0.3|37|0.2|||||
🥫|Sauce au vin rouge, faite maison|Red wine sauce, homemade|64.5|0.8|7|2.2|||||
🥫|Sauce basquaise ou sauce aux poivrons, préemballée|Basque-style sauce or tomato sauce with sweet peppers, prepacked|63.1|1.2|7.4|2.7|||||
🥫|Sauce tomate aux champignons, préemballée|Tomato sauce, with mushrooms, prepacked|68.3|1.8|7.8|2.7|||||
🥫|Sauce tomate aux olives, préemballée|Tomato sauce, with olives, prepacked|110|1.4|7.5|7.3|||||
🥫|Sauce pesto, préemballée|Pesto sauce, prepacked|370|3.9|6.6|35.4|||||
🥫|Sauce au poivre, chaude, préemballée|Pepper sauce, warm, prepacked|160|1|4.8|14.8|||||
🥫|Sauce au fromage pour risotto ou pâtes, préemballée|Cheese sauce for risotto or pasta, prepacked|118|3.1|4.2|9.5|||||
🥫|Sauce au roquefort, préemballée|Roquefort sauce, prepacked|128|2.9|4.4|10.9|||||
🥫|Sauce aux champignons et à la crème, préemballée|Cream sauce with mushrooms, prepacked|75.5|1.4|6.2|5|||||
🥫|Sauce grand veneur, préemballée|Grand veneur sauce (reduction of red wine with garlic, shallots and red currant jelly), prepacked|103|1.5|8.4|7|||||
🥫|Sauce indienne type tandoori ou tikka masala, préemballée|Indian-style sauce, tandoori or garam masala type, prepacked|86.7|2.6|14.3|1.7|||||
🥫|Sauce tomate aux petits légumes, préemballée|Tomato sauce, with vegetables, prepacked|66.8|1.5|7.6|2.9|||||
🥫|Sauce tomate au fromage, préemballée|Tomato sauce, with cheese, prepacked|180|3.9|8.1|14.2|||||
🥫|Sauce pesto rosso, préemballée|Pesto rosso sauce, prepacked|305|4.8|8.6|27|||||
🥫|Sauce chaude (aliment moyen)|Sauce, warm (average)|123|2.7|7.7|8.7|||||
🥫|Sauce à l'oseille, préemballée|Sorrel sauce, prepacked|153|1.3|1.7|15|||||
🥫|Meloukhia, sauce, artisanale|Molokhia sauce, homemade|215|1.1|1.4|21|||||
🥫|Sauce au chocolat, préemballée|Chocolate sauce, prepacked|308|2.2|62.3|5.1|||||
🥫|Coulis de fruits rouges (framboises, fraises, groseilles, cassis)|Red fruit sauce|124|0.6|27.7|0.5|||||
🥫|Crème anglaise, préemballée|Light custard cream with vanilla, prepacked|97.3|3.4|14.8|2.5|||||
🥒|Cornichon, au vinaigre|Gherkin, pickled in vinegar|16|1.1|0.8|0.6|||||
🥫|Moutarde|Mustard|151|6.9|4.3|11.2|||||
🥫|Vinaigre|Vinegar|22.5|0|0.9|0.1|||||
🥫|Moutarde à l'ancienne|Mustard, with grains|142|6.6|2.2|9.9|||||
🥫|Câpres, au vinaigre|Capers, pickled in vinegar|30.5|2.2|3.5|0.9|||||
🧅|Oignon au vinaigre|Onion, pickled in vinegar|13.8|0.6|2.5|0.1|||||
🥫|Vinaigre de cidre|Vinegar, cider|3.7|0|0.9|0|||||
🥫|Vinaigre balsamique|Vinegar, balsamic|91.7|0.7|18|0.6|||||
🥒|Cornichon, aigre-doux|Gherkin, in sweet and sour sauce|36|1.2|5|0.3|||||
🥫|Vinaigre de vin rouge|Vinegar, red wine|20.6|0.2|0|0|||||
🫒|Olive noire, en saumure, égouttée|Olive, black, in brine|173|1.4|0.1|17.2|||||
🫒|Olive verte, en saumure, égouttée|Olive, green, in brine|164|1.1|0.6|16.6|||||
🫒|Olive noire, à l'huile (à la grecque)|Olive, black, in oil (Greek olive)|349|2.2|4.3|33.3|||||
🫒|Olives vertes, fourrées ou farcies (anchois, poivrons, etc.)|Olive, green, stuffed (anchovy, sweet peppers, etc…)|156|2.1|1.2|15.2|||||
🫒|Olive (aliment moyen)|Olive (average)|165|1.3|0.7|16.6|||||
🫒|Olive noire (aliment moyen)|Olives, black (average food)|182|1.4|0.3|18|||||
🥫|Miso|Miso|188|11.7|18.1|6|||||
🧂|Vin cuisiné (alcool évaporé)|Wine, cooked (alcohol evaporated)|15|0.1|3.7|0|||||
🧂|Alcool fort (type rhum), cuisiné (alcool évaporé)|Rum, cooked (alohol evaporated)|0|0|0|0|||||
🌾|Son de blé|Wheat bran|270|14.8|22.7|3.9|||||
🍚|Son d'avoine|Oat bran|361|16.8|50.6|6.5|||||
🌾|Son de maïs|Maize/corn bran|226|8.4|6.7|0.9|||||
🌾|Son de riz|Rice bran|398|14|28|20.9|||||
🌾|Germe de blé|Wheat germ|375|27.2|35.1|9.5|||||
🍲|Bouillon de boeuf, déshydraté|Broth or stock, beef, dehydrated|232|10.2|18|13.3|||||
🧂|Gélatine, sèche|Gelatin, dried|348|86.9|0|0.1|||||
🌾|Levure de bière en paillettes|Yeast, flakes|334|40.4|21.8|4.5|||||
🌾|Levure de boulanger fraîche|Baker's yeast, fresh|115|8.4|11.9|1.9|||||
🍲|Bouillon de légumes, déshydraté|Broth or stock, vegetables, dehydrated|287|9.7|26|16|||||
🥫|Tapenade, préemballée|Tapenade (puree of capers, black olives, anchovy and herbs)|229|1.9|3.3|21.9|||||
🌾|Levure de boulanger déshydratée|Baker's yeast, dehydrated|341|42.7|14.3|6.6|||||
🌾|Levure chimique ou poudre à lever|Baking powder or raising agent|108|0.1|26.9|0|||||
🧂|Vanille, extrait alcoolique|Vanilla, alcoholic extract|240|0.1|2.4|0|||||
🧂|Vanille, extrait aqueux|Vanilla, aqueous extract|57.7|0|14.4|0|||||
🥩|Fond de veau pour sauces et cuisson, déshydraté|Veal stock for sauce and cooking, dehydrated|343|8.5|59.5|7.4|||||
🍗|Fond de volaille pour sauces et cuisson, déshydraté|Poultry stock for sauce and cooking, dehydrated|336|10|63|4.5|||||
🍲|Court-bouillon pour poissons, déshydraté|Aromatic stock cube, for fish, dehydrated|260|5|7|23|||||
🍲|Bouillon de volaille, déshydraté|Broth or stock, poultry, dehydrated|193|13|17|8|||||
🧂|Gelée au madère, déshydratée|Madeira wine aspic, dehydrated|262|47|18|0.2|||||
🧂|Gelée au madère|Madeira wine aspic|136|24.4|9.8|0|||||
🌾|Extrait de levure, à tartiner|Yeast extract spread|187|42.4|3.5|0.4|||||
🐟|Fumet de poisson, prêt à consommer, préemballé|Fish stock, ready to eat, prepacked|53.6|5.1|3.8|2|||||
🥩|Fond de veau, préemballé|Veal stock, prepacked|40.9|3.1|2.4|2|||||
🧂|Bicarbonate de soude|Sodium bicarbonate|0.4|0.1|0|0|||||
🥥|Lait de coco|Coconut milk|199|1.9|4.3|19.2|||||
🧂|Sirop pour fruits appertisés au sirop|Syrup for canned fruits|73|0.2|17.7|0.5|||||
🧂|Sirop léger pour fruits appertisés au sirop|Light syrup for canned fruits|58.9|0.3|14.3|0.5|||||
🍐|Sirop léger pour poire appertisée|Light syrup for canned pears|57.9|0.2|14.6|0.3|||||
🥫|Sauce tomate cuisinée pour pizza|Tomato sauce for pizza|41.5|2|4.7|0.8|||||
🍲|Bouillon de viande et légumes type pot-au-feu, non dégraissé, déshydraté|Broth or stock, meat and vegetables, with fat, dehydrated|212|11.6|28.9|5.4|||||
🍲|Bouillon de viande et légumes type pot-au-feu, dégraissé, déshydraté|Broth or stock, meat and vegetables, defatted, dehydrated|197|10.8|30.9|3.1|||||
🍓|Gélifiant pour confitures|Gelling agent for jam|278|0|62|0|||||
🧂|Pollen, partiellement séché|Pollen, partially dried|358|21.9|52.5|4.2|||||
🧂|Pollen, frais|Pollen, fresh|304|17.5|42.3|5.2|||||
🍕|Base de pizza (pâte et sauce à la crème), crue|Base for pizza (dough + cream sauce), raw|261|7.7|51.1|2.6|||||
🍕|Base de pizza (pâte et sauce à la tomate), crue|Base for pizza (dough + tomato sauce), raw|232|6.9|44.6|2.7|||||
🫘|Lécithine de soja|Soy lecithin|779|0|8|83|||||
🧂|Sel blanc alimentaire, non iodé, non fluoré (marin, ignigène ou gemme)|Salt, white (sea, igneous or rock), no fortification|0|0|0|0|||||
🧂|Sel au céleri|Salt, with celery|49|1.8|4.1|2.5|||||
🧂|Sel blanc alimentaire, iodé, non fluoré (marin, ignigène ou gemme)|Salt, white (sea, igneous or rock), iodine added, no fluride added|0|0|0|0|||||
🧂|Fleur de sel, non iodée, non fluorée|Salt, pure sea salt, no fortification|0|0|0|0|||||
🧂|Sel marin gris, non iodé, non fluoré|Salt, sea salt, grey, no fortification|0|0|0|0|||||
🧂|Sel blanc alimentaire, iodé, fluoré à 25 mg /100 g (marin, ignigène ou gemme)|Salt, white (sea, igneous or rock), iodine added, fluoride added 25 mg/100 g|0|0|0|0|||||
🍛|Curry, poudre|Curry, powder|301|14.5|2.6|14|||||
🫚|Gingembre, poudre|Ginger, powder|335|9|58.3|4.2|||||
🧂|Poivre noir, poudre|Black pepper, powder|331|13.3|39.9|7.5|||||
🧂|Poivre blanc, poudre|White pepper, powder|313|12.1|48.3|2.1|||||
🧂|Cannelle, poudre|Cinnamon, powder|243|4|27.5|1.2|||||
🌿|Coriandre, graine|Coriander, seed|345|12.4|13|17.8|||||
🧂|Safran|Saffron|352|11.4|61.5|5.8|||||
🧂|Cumin, graine|Cumin, seed|427|17.8|33.7|22.3|||||
🌰|Noix de muscade|Nutmeg|506|5.8|27.4|36.3|||||
🧂|Paprika, poudre|Paprika, powder|318|14.1|18.8|12.9|||||
🧂|Clou de girofle|Cloves|335|6|31.6|13|||||
🌿|Laurier, feuille|Bay, leaves|353|7.6|48.6|8.4|||||
🧂|Quatre épices, poudre|Mix of 4 spices, powder|348|6.1|50.5|8.7|||||
🌻|Pavot, graine|Poppy, seed|534|21.2|13.7|41.6|||||
🧂|Carvi, graine|Caraway, seed|334|19.8|11.9|14.6|||||
🥬|Fenouil, graine|Fennel, seed|327|15.8|12.5|14.9|||||
🫚|Gingembre, racine fraîche|Ginger, raw|33.3|1.1|3.4|1.1|||||
🧂|Cardamome, poudre|Cardamom, powder|321|10.8|40.5|6.7|||||
🧂|Fenugrec, graine|Fenugreek, seed|350|27.1|33.8|6.4|||||
🧂|Epice (aliment moyen)|Spice (average)|327|12.6|37.8|7.8|||||
🧂|Poivre de Cayenne ou piment de Cayenne, poudre|Cayenne pepper, powder|376|12|29.4|17.3|||||
🫚|Curcuma, poudre|Turmeric, powder|291|9.7|44.4|3.2|||||
🧄|Ail, cru|Garlic, raw|109|5.3|18.6|0.5|||||
🌿|Cerfeuil, frais|Chervil, raw|48.3|3.3|6.2|0.6|||||
🌿|Ciboule ou ciboulette, fraîche|Chive or spring onion, fresh|30.8|2.5|2.9|0.5|||||
🌿|Persil, frais|Parsley, fresh|42.5|3|4.1|0.6|||||
🫚|Raifort, frais|Horseradish, raw|73.2|5.2|7.8|0.5|||||
🌿|Menthe, fraîche|Mint, fresh|57.6|3.5|5.3|0.8|||||
🌿|Basilic, frais|Basil, fresh|35.2|3.1|3.4|0.6|||||
🌿|Romarin, frais|Rosemary, fresh|121|3.3|6.6|5.9|||||
🌿|Sauge, fraîche|Sage, fresh|34.9|4|1|0.5|||||
🌿|Thym, frais|Thyme, fresh|107|5.6|10.5|1.7|||||
🌿|Herbes aromatiques fraîches (aliment moyen)|Herbs, fresh (average)|51.2|3.3|4.7|0.9|||||
🌿|Aneth, frais|Dill, fresh|48.2|3.9|3.9|1.1|||||
🌿|Coriandre, fraiche|Coriander, fresh|22.3|2.1|0.9|0.5|||||
🧄|Ail, rôti/cuit au four|Garlic, roasted/baked|125|5.6|23.8|0.5|||||
🧄|Ail, grillé/poêlé, sans matière grasse|Garlic, grilled/pan-fried, without fat|130|6|22|0.4|||||
🌿|Cerfeuil, séché|Chervil, dried|302|23.2|37.8|3.9|||||
🧄|Ail séché, poudre|Garlic, dried, powder|346|16.6|63.7|0.7|||||
🌿|Persil, séché|Parsley, dried|291|29|16.8|5.3|||||
🌿|Menthe, séchée|Mint, dried|283|19.9|22.2|6|||||
🌿|Basilic, séché|Basil, dried|244|23|10.1|4.1|||||
🌿|Marjolaine, séchée|Marjoram, dried|276|12.7|20.3|7|||||
🌿|Origan, séché|Oregano, dried|265|9|26.4|4.3|||||
🌿|Romarin, séché|Rosemary, dried|328|4.9|21.5|15.2|||||
🌿|Sauge, séchée|Sage, dried|320|10.6|20.4|12.8|||||
🌿|Thym, séché|Thyme, dried|285|9.1|26.9|7.4|||||
🌿|Estragon, séché|Tarragon, dried|342|22.8|42.8|7.2|||||
🌿|Herbes de Provence, séchées|Herbes de Provence, dried|283|11.5|23.1|7.2|||||
🌿|Sarriette, séchée|Savory, dried|264|6.7|23|5.9|||||
🌿|Aneth, séché|Dill, dried|315|20|42.2|4.4|||||
🌿|Meloukhia, feuilles de corète séchées, en poudre|Molokhia powder (dried jute leaves)|239|23|12.7|1.8|||||
🌊|Agar (algue), frais, cru|Seaweed, agar, raw|28.4|0.5|6.2|0|||||
🌊|Spiruline (Spirulina sp.), séchée ou déshydratée|Spirulina (spirulina sp.), dried or dehydrated|374|60.4|17.7|6.3|||||
🌊|Spiruline (algue), fraîche, crue|Seaweed, Spirulina (spirulina sp.), fresh, raw|36.1|5.9|2|0.4|||||
🌊|Criste marine, fraîche, crue|Seaweed, Sea fennel, fresh, raw|39.4|2.6|3.4|0.7|||||
🥬|Laitue de mer (Ulva sp.), séchée ou déshydratée|Sea lettuce (Ulva sp.), dried or dehydrated|203|15.7|13.8|1.9|||||
🌊|Kombu royal (Saccharina latissima), séché ou déshydraté|Sea belt (Saccharina latissima), dried or dehydrated|205|9.9|23.1|1.4|||||
🌊|Nori (Porphyra sp., Pyropia), séchée ou déshydratée|Laver (Porphyra sp.), dried or dehydrated|257|30.2|11.7|1.8|||||
🌊|Dulse (Palmaria palmata), séchée ou déshydratée|Dulse (Palmaria palmata), dried or dehydrated|221|16.9|20.8|1.4|||||
🌊|Kombu ou kombu japonais (Saccharina japonica), séché ou déshydraté|Kombu or Japanese kelp (Saccharina japonica), dried or dehydrated|222|7.9|24.9|2.6|||||
🌊|Kombu breton (Laminaria digitata), séché ou déshydraté|Tangle (Laminaria digitata), dried or dehydrated|211|8.9|22.9|1|||||
🫘|Haricot de mer (Himanthalia elongata), séchée ou déshydratée|Sea thong (Himanthalia elongata), dried or dehydrated|227|9.9|26.4|2.3|||||
🌊|Gracilaire ou ogonori (Gracilaria verrucosa), séchée ou déshydratée|Gracilaria seaweeds (Gracilaria sp.), dried or dehydrated|232|17.8|23.4|1.8|||||
🌊|Fucus vésiculeux (Fucus serratus ou Fucus vesiculosus), séché ou déshydraté|Toothed wrack or bladder wrack (Fucus serratus et vesiculosus), dried or dehydrated|194|9.1|12.4|1.7|||||
🌊|Ao-nori (Ulva sp., ex Enteromorpha sp.), séchée ou déshydratée|Gut weed (Ulva sp.), dried or dehydrated|225|13.6|19.5|2.5|||||
🌊|Lichen de mer ou pioca ou goémon rouge (Chondrus crispus), séché ou déshydraté|Carragheen mosses (Chondrus crispus), dried or dehydrated|215|16.7|15|1.9|||||
🌊|Chlorelle (chlorella), séchée ou déshydratée|Chlorella, dried or dehydrated|420.2|48.5|30.9|11.4|||||
🌊|Ascophylle noueux ou goémon noir (Ascophyllum nodosum), séché ou déshydraté|North Atlantic rockweed (Ascophyllum nodosum), dried or dehydrated|206|7.4|16.3|2.7|||||
🌊|Wakamé atlantique (Alaria esculenta), séché ou déshydraté|Atlantic wakame (Alaria esculenta), dried or dehydrated|201|12.2|13.3|1.5|||||
🍽️|Substitut de repas hypocalorique, crème dessert|Meal replacement, low calorie, custard cream dessert type|89.4|6.4|9.3|2.8|||||
🍽️|Substitut de repas hypocalorique, prêt à boire|Meal replacement, low calorie, ready-to-drink|87.9|6.8|9.8|2.5|||||
🍽️|Substitut de repas hypocalorique, poudre reconstituée avec lait écrémé|Meal replacement, low calorie, powder, reconstituted with skimmed milk|79.1|6.1|9.3|1.7|||||
🍽️|Substitut de repas hypocalorique, poudre reconstituée avec lait écrémé, type milkshake|Meal replacement, low calorie, powder, reconstituted with skimmed milk, milkshake type|86.6|6.2|10.1|2.3|||||
🫘|Préparation culinaire à base de soja, type 'crème de soja'|Soy 'cream'|152|3.2|2|14.7|||||
🫘|Protéine de soja texturée, réhydratée|Soy protein, textured, rehydrated|150|18.6|7|2.9|||||
🫘|Isolat de soja|Soy protein|402|80.5|1.8|3.4|||||
🍽️|Tofu nature, préemballé|Tofu, plain, prepacked|147|13.4|2.9|8.5|||||
🍽️|Tofu soyeux, préemballé|Tofu, silky, prepacked|54.3|4.6|1.5|2.9|||||
🍽️|Tofu fumé, préemballé|Tofu, smoked, prepacked|164|14.9|2.9|9.5|||||
🍽️|Tempeh|Tempeh|157|16.1|7.9|4.7|||||
🍽️|Seitan, préemballé|Seitan, prepacked|134|20.6|6.7|2.5|||||
🐟|Caviar de tomates|Tomato caviar (seasoned tomato puree)|218|2.2|6.8|19.2|||||
🍽️|Ktipiti, tartinade de fromage frais aux poivrons rouges, préemballé|Ktipiti, fresh cheese and red pepper dip, prepacked|154|7.2|3.9|11.9|||||
🍽️|Tzatziki à base de yaourt, préemballé|Tzatziki, with yogurt, prepacked|138|6.2|3.8|10.9|||||
🧀|Tzatziki à base de fromage frais, préemballé|Tzatziki, with quark, prepacked|132|6.5|3|10.2|||||
🍽️|Guacamole, préemballé|Guacamole, prepacked|191|1.8|4.6|17.2|||||
🍽️|Houmous, préemballé|Hummus, prepacked|258|8.1|9|19.9|||||
🐟|Caviar d'aubergine, préemballé|Aubergine caviar, prepacked|154|1.3|4.4|13.8|||||
🍼|Lait 1er âge, poudre soluble (préparation pour nourrissons)|Baby milk, infant formula, powder|496|10.9|55|25.3|||||
🍼|Lait 2e âge, poudre soluble (préparation de suite)|Baby milk, follow-on formula, powder|484|11.6|56.3|23.2|||||
🧃|Boisson aux fruits pour bébé dès 4/6mois|Baby fruit-based beverage, from 4/6 months|35.1|0.2|8.6|0.5|||1||
🥤|Boisson à base de plantes pour bébé|Baby plant-based beverage|23.2|0.2|5.8|0.5|||1||
🥤|Boisson infantile céréales lactées aux légumes pour dîner dès 4/6 mois|Dairy and cereal-based beverage for baby's dinner, with vegetables, from 4/6 months|82.1|2.1|11.6|2.8|||1||
🥤|Boisson infantile céréales lactées aux fruits pour le goûter dès 4/6 mois|Dairy and cereal-based beverage for baby's snack, with fruits, from 4/6 months|67.6|1.8|7.7|3|||1||
🥤|Boisson infantile céréales lactées pour le petit déjeuner dès 4/6 mois|Dairy and cereal-based beverage for baby's breakfast, from 4/6 months|80.7|2|12.1|2.7|||1||
🥤|Boisson infantile céréales lactées pour le petit déjeuner dès 8/9 mois|Dairy and cereal-based beverage for baby's breakfast, from 8/9 months|81.2|2.4|11.6|2.8|||1||
🥤|Boisson infantile céréales lactées pour le petit déjeuner dès 12 mois|Dairy and cereal-based beverage for baby's breakfast, from 12 months|86.3|2.2|12.6|2.8|||1||
🥤|Boisson infantile lactées aux fruits pour le goûter dès 4/6 mois (sans céréales)|Dairy beverage for baby's snack from 4/6 months, with fruits (without cereals)|72.5|1.9|10.4|2.6|||1||
🥤|Boisson infantile céréales lactées pour le petit déjeuner|Dairy and cereal-based beverage for baby's breakfast|85.5|1.9|12.7|2.9|||1||
🥤|Boisson infantile céréales lactées (aliment moyen)|Dairy and cereal-based beverage for baby (average)|86|2.2|12.6|2.8|||1||
🍼|Lait de croissance infantile, liquide (aliment lacté destiné aux enfants en bas âge)|Baby milk, growing-up milk, ready to drink|60.9|1.3|7.8|2.7|||||
🍼|Lait 1er âge, prêt à consommer (préparation pour nourrissons)|Baby milk, infant formula, ready to drink|71.3|1.2|8|3.8|||||
🍼|Lait 2e âge, prêt à consommer (préparation de suite)|Baby milk, follow-on formula, ready to drink|65.1|1.2|8.2|2.9|||||
🍼|Petit pot légumes, dès 4-6 mois|Baby food jar with vegetables, from 4-6 months|24|0.9|3.8|0.5|||||
🍼|Petit pot légumes, avec féculent, dès 4/6 mois|Baby food jar with vegetables and starchy food, from 4-6 months|41.7|1.3|6.5|0.8|||||
🍼|Plat légumes, avec féculent, dès 6-8 mois|Baby meal, vegetables and starchy food, from 6-8 months|42.9|1.2|6.9|0.7|||||
🍼|Plat légumes, avec féculent et lait/crème, dès 6/8 mois|Baby meal, vegetable with milk/cream and starchy food, from 6-8 months|70.2|2.4|9.1|2.3|||||
🍼|Plat légumes, avec féculent et lait/crème, dès 8/12 mois|Baby meal, vegetable with milk/cream and starchy food, from 8-12 months|77.5|2.1|8.1|3.5|||||
🍼|Plat légumes, avec féculent et lait/crème, dès 12 mois|Baby meal, vegetable with milk/cream and starchy food, from 12 months|71.6|2.9|8.5|2.3|||||
🍲|Soupe pour bébé légumes et pomme de terre|Baby soup, with vegetables and potatoes|38.1|1|5.9|0.9|||||
🍲|Soupe pour bébé légumes, céréales et lait|Baby soup, with vegetables, cereals and milk|59.5|1.5|7.2|2.5|||||
🍼|Plat légumes, avec féculent et lait/crème, dès 18 mois|Baby meal, vegetable with milk/cream and starchy food, from 18 months|70.3|2.6|8.6|2.4|||||
🍼|Plat légumes, avec féculent et viande/poisson, dès 6/8 mois|Baby meal, vegetables with meat/fish and starchy food, from 6-8 months|59|3.6|5.9|1.6|||||
🍼|Plat légumes, avec féculent et viande/poisson, dès 8/12 mois|Baby meal, vegetables with meat/fish and starchy food, from 8-12 months|54.6|2.8|6.8|1.3|||||
🍼|Plat légumes, avec féculent et viande/poisson, dès 12 mois|Baby meal, vegetables with meat/fish and starchy food, from 12 months|75.7|2.5|8.9|2.9|||||
🍼|Plat légumes, avec féculent et viande/poisson, dès 18 mois|Baby meal, vegetables with meat/fish and starchy food, from 18 months|66.7|2.8|9|1.8|||||
🍌|Petit pot fruit avec banane pour bébé|Baby food jar, fruits with banana|56.6|0.6|12.1|0.5|||||
🍌|Petit pot fruit sans banane pour bébé|Baby food jar, fruits without banana|49.2|0.3|10.9|0.5|||||
🍮|Dessert infantile lacté type crème dessert|Dairy dessert for baby, custard type|87|3.3|11.3|3.1|||||
🍚|Dessert infantile lacté au riz ou à la semoule|Dairy dessert for baby, with rice or semolina|90.8|3.5|11.7|3.3|||||
🍼|Dessert infantile lacté, sucré, nature ou aux fruits|Dairy dessert for baby, with sugar(s), plain or with fruits|97|3.2|12.5|3.5|||||
🥣|Céréales instantanées, poudre à reconstituer, dès 4/6 mois|Baby instant cereal (powder to be reconstituted), from 4/6 months|393|5.1|88.3|1.7|||||
🥣|Céréales instantanées, poudre à reconstituer, dès 6 mois|Baby instant cereal (powder to be reconstituted), from 6 months|391|10|81.1|2|||||
🍪|Biscuit pour bébé|Baby biscuit|439|7.5|73.3|12.3|||||
🍫|Poudre cacaotée pour bébé|Cocoa powder for baby beverage|396|8.5|85|1.9|||||
🍲|Alvalle Gazpacho l'original||40|0.9|3.5|2.2|part|200|1|ALVALLé|3168930163480
💧|Eau minérale naturelle||0|0|0|0|part|330|1|Sidi Ali|6111035000058
🥛|Lait Amande Grillée Sans Sucres||15|0.5|0|1.1|||1|Alpro|5411188112709
🥤|Coca-Cola sans sucres||1|0|0|0|part|330|1|Coca Cola|5449000214799
💧|CRISTALINE Eau De Source 0.5L||0|0|0|0|part|1000|1|Cristaline|3268840001008
🥤|Coca-Cola Original||42|0|10.6|0|part|330|1|Coca-Cola|5449000214911
🥤|Avoine Sans Sucres||44|0.8|6.4|1.5|||1|Danone Belux nv|5411188124689
💧|Eau Minérale Naturelle||0|0|0|0|part|1000|1|Volvic|3057640257773
🥤|Amande sans sucres||25|0.7|1.6|1.7|||1|Bjorg|3229820787015
🥤|Avoine||45|0.5|7|1.5|||1|Bjorg|3229820792132
🥤|Coca-Cola||44|0|10.9|0|part|330|1|COCA-COLA SERVICES SA/NV|5449000000996
🥤|Aquafina||0|0|0|0|part|330|1|AQUAFINA|6111252421568
🥤|Amande Grillée de méditerranée||23|0.5|2.6|1.2|||1|Danone Belux nv|5411188110835
💧|S.PELLEGRINO eau minérale naturelle gazeuse 1L||0|0|0|0|||1|San Pellegrino|8002270014901
💧|Eau minérale naturelle||0|0|0|0|||1|Ain atlas|6111035502828
🥤|Alpro smooth subtle creamy oat||42|0.8|6|1.5|||1|Alpro|5411188115366
🥤|Zéro Sucre||0.2|0|0|0|part|500|1|COCA-COLA SERVICES SA/NV|5449000131836
💧|Eau minéral naturelle||0|0|0|0|part|1000|1|La Salvetat|3068320123264
🥤|Mont Roucous||0|0|0|0|part|1000|1|Mont Roucous|3257971309114
🥤|Cappy Pulpy||21|0|4.7|0|part|250|1|Cappy|5449000147417
🥤|Coca Cola Original taste||45|0|11.2|0|||1|Coca Cola|5449000000439
🥛|Lait d'amande||29|0.5|4.6|1.2|||1|Bjorg|3229820787008
🥤|Coca-Cola zero sugar||0.3|0|0|0|part|250|1|COCA-COLA SERVICES SA/NV|5449000133328
🥤|Alpro tempting and tropical coco low fat||20|0.1|2.7|1|||1|Alpro|5411188116592
🥤|Avoine sans sucres||29|0.8|4.5|0.9|||1|Bjorg|3229820801087
🥤|Coca-Cola sans sucres sans caféine||0.3|0|0|0|part|330|1|Coca-Cola|5449000233295
🍵|Ice Tea Pêche||19|0|4.4|0|part|330|1|Lipton|3168930159896
🥤|Canette Coca-Cola Zero||0|0|0|0|part|330|1|Coca Cola|5449000131805
🥤|Avoine||37|0.4|5.6|1.2|part|250|1|VEMONDO BIO|4056489997511
💧|Ain Saiss Eau Minerale Naturelle||0|0|0|0|part|330|1|Danone|6111128000163
🥤|Shot de gingembre bio||35|0.4|7.9|0.4|||1|LIDL|4056489028109
🥤|Orangina et sa pulpe||38|0.1|9|0|part|330|1|ORANGINA|3124480184344
🥤|Coca-Cola||45|0|10.6|0|part|250|1|Coca-Cola|5449000000286
🥤|Soja nature sans sucre ajouté bio||43|3.9|0.7|2.6|||1|Bjorg|3229820019604
🥤|Ciel||0|0|0|0|part|1000|1|Ciel|5449000061515
🥤|Danone ALPRO® Boisson à la noisette 1L||29|0.4|3.2|1.6|||1|Alpro|5411188110842
🥛|Lait d'Avoine Barista Edition||61|1.1|7.1|3|||1|Oatly EMEA AB|7394376616709
💧|Eau minérale naturelle||0|0|0|0|part|250|1|Évian|3068320120256
🥤|Alpro Boisson à base de soja, Original 1L||39|3|2.5|1.7|||1|Alpro|5411188115472
🍵|FuzeTea Thé noir glacé saveur pêche||19|0|4.4|0|part|330|1|FUZE TEA|5449000232311
🥤|Épeautre noisette||66|1.3|10|2.2|||1|Bjorg|3229820783338
🥛|Bio lait d'amande||14|0.5|0|1.2|part|250|1|Vemondo|4056489346357
🥤|Pet 2l oasis tropical||28|0.1|6.1|0|part|200|1|Oasis|3124480191182
🍵|Infusion touche d'Hibiscus||13|0.5|3.1|0.5|part|750|1|Volvic|3057640508813
🥤|Avoine||43|0.5|7.2|1.2|||1|Carrefour Bio|3245413451804
💧|MONT BLANC Eau Minérale Naturelle 1.50 L||0|0|0|0|part|1000|1|Mont blanc|8024884600301
🥤|Scheweppes agrume||130|0|31|0|||1|SCHWEPPES|5410221305085
🥛|Lait de soya||33|3.3|0|1.9|part|150|1|Alpro|5411188115496
🍵|Ice tea||13|0|3.1|0|part|250|1|Lipton|3168930170549
💧|HEPAR eau minérale naturelle 75cl||0|0|0|0|part|1000|1|Hepar|8445291061132
🥤|Pago Ace - Orange - Carotte - Citron||40|0.5|9.2|0.5|||1|Pago|9002515601018
🥤|Coco sans sucres||18|0.6|0.8|1.4|||1|Bjorg|3229820797922
🥤|Coca-Cola (format familial, goût original)||42|0|10.6|0|part|250|1|Coca Cola|5000112611861
🥤|Amande vanille||37|0.5|5.4|1.4|||1|Bjorg|3229820789002
🥤|Fuzetea saveur pêche 1l25||19|0|4.4|0|part|250|1|Fuze Tea|5449000232250
🥤|Coco Sans Sucres||14|0.1|0|1.2|||1|Danone Belux nv|5411188128311
🥤|Amande Sans sucres||26|0.7|1.7|1.7|part|200|1|Carrefour|3560071014094
🍵|Kombucha Dragon Fruit||15|0|2.4|0|part|330|1|Ciao|3770037280016
🥤|Coca-Cola goût original||42|0|10.6|0|part|250|1|Coca Cola|5449000267412
🧃|Jus de citron à base de concentré||28|0.4|2.2|0.5|part|15|1|Italiamo|20019907
🥛|Kéfir Saveur myrtille||72|3.1|8|3.1|part|280|1|Activia|3033491993176
💧|Eau de source de montagne d'auvergne||0|0|0|0|||1|Classic/'|3270190113508
💧|BADOIT finement pétillante||0|0|0|0|part|250|1|BADOIT|3068320114453
🥤|Courmayeur||0|0|0|0|part|1000|1|Courmayeur|8024884500403
🧃|Jus de citron||31|0|1.7|0.8|||1|Jardin Bio|3456300002508
🥤|SOJA Sans sucres ajoutés||41|3.8|1.4|2.1|part|125|1|Carrefour Bio|3270190128717
🥛|Lait Amande calcium||24|1|1.1|1.7|||1|Bio Village|3564707117203
🍵|Kombucha Pêche||17|0|2.7|0|part|330|1|CIAO Kombucha|3770037280023
🥛|Lait noisette||51|1.7|2|4.2|part|1000|1|Bjorg|3229820804118
🥤|Grenadine||330|0|81|0|part|15.4|1|Teisseire|3092718637064
🥤|Theoni Natürliches Mineralwasser||0|0|0|0|||1|ΘΕΟΝΗ|5200120690012
🥤|Vita Coco||13|0|3.3|0|part|236.6|1|The Vita Coco Company Inc.|0898999000503
🥛|Crème de coco||246|2.7|4.4|24.5|part|15|1|Kara|8886303210207
🥤|Shot de Gingembre Bio||35|0.5|7.9|0.5|||1|Solevita|4056489336136
💧|CONTREX eau minérale naturelle||0|0|0|0|||1|Contrex|7613035866386
🥛|Boisson avoine||49|0.5|7.2|1.2|||1|Bio Village|3564707105675
🥛|Coconut milk||170|1.7|2.6|17|part|400|1|Jardin bio|3760020500559
🥤|Bio Barista - Boisson à base d'avoine moussante||59|1|6.3|3.2|||1|OAT-LY!|7394376621680
🍋|Citronnade||21|0|4.9|0|part|500|1|Pulco|3124480167170
🥤|Amande intense||61|1.2|4.5|4|||1|Bjorg|3229820129112
💧|Eau de source de montagne Laqueuille||0|0|0|0|||1|Marque Repere|3564700371107
🥤|Coca-Cola® Coke Zero®||0.2|0|0|0|part|250|1|COCA-COLA SERVICES SA/NV|5449000131843
🥤|Aïn Soltane||0|0|0|0|part|330|1|سلطان|6111248360130
🥤|Oranges sans pulpe||40|0.8|9.3|0|part|150|1|Tropicana|3502110009449
🥤|Soja nature sans sucre||43|4.7|0.5|2.6|||1|Sojasun|3273220080108
🍵|Ciao Kombucha Fruits Rouges||14|0|2|0|part|330|1|CIAO KOMBUCHA|3770037280054
🥤|Rozana||0|0|0|0|part|1000|1|sarl ROZANA|3468570116601
🥤|Boisson Noisette||69|1|5.5|4.5|part|240|1|Bjorg|3229820181424
🥤|Premium ginger beer||40|0|10.1|0|||1|FEVER-TREE|5060108450386
🥤|Pet 1l ocean spray class||39|0|9.3|0|part|200|1|Ocean Spray|1200101017825
🧃|Jus de cranberry||10|0|1.5|0|||1|Ocean Spray|1200101017955
🥤|Barista Hafer||59|0.8|6.7|3|part|200|1|Alpro|5411188127697
💧|Eau de table||0|0|0|0|part|1000|1|Ciel|5449000206770
🥤|Tourtel 27.5 cl Tourtel Twist Citron 0.0 DEGRE ALCOOL||27|0.5|6.4|0|part|275|1|Tourtel|3080216043807
🍵|Kombucha Mangue Passion||16|0|2.4|0|part|330|1|CIAO|3770037280078
🥤|Monster Ultra White||2|0|0.9|0|part|500|1|Monster|5060335635808
🥤|Orangina||39|0.1|9.2|0.1|part|200|1|Orangina|3124480200433
🥤|Avoine Fibres||44|0.6|6.1|1.3|||1|Bjorg|3229820805238
🥤|Coca Cola Zéro Sucres Zéro Caféine||0.1|0|0|0|part|250|1|Coca-Cola Company|5449000223555
💧|Eau de coco original||18.2|0|4.5|0|part|330|1|Vita coco|0898999000022
🥤|Amande protéines||28|1.8|2.6|1.2|||1|Bjorg|3229820796550
🥛|Boisson avoine 1l||43|0.5|7|1.2|part|200|1|U|3256223377406
🥤|Boisson végétale Coco||24|0.5|2.4|1.6|||1|Bjorg|3229820780979
🥤|High Protein drink vanille||65|10.6|5.2|0.2|part|330|1|Milbona|4056489406662
🥛|Lait de soja BIO||30|3|1.5|1.3|||1|Vemondo|4335619019614
🥛|Boisson Amande||29|0.5|4.6|1.2|||1|Bjorg|3229820793764
💧|ST YORRE Eau Minérale Naturelle Naturellement Gazeuse 1.15 L||0|0|0|0|||1|VICHY|3100881040809
🥤|Boisson énergisante||46|0|11|0|part|250|1|Red Bull|9002490100070
🥤|Sirop Grenadine Zéro||11|0|3.1|0|part|30|1|Teisseire|3092718637927
🥛|Boisson au soja nature bio||37|3.7|1.1|1.8|||1|Bio Village|3564707095723
🥤|25 cl Red Bull - Energy Drink||46|0|11|0|||1|Red Bull GmbH|9002490205973
🥤|Multivitamin Capri-Sun||30|0|7.1|0|part|200|1|Capri-Sun|4000177158319
🥤|Tropicana 100% oranges pressées sans pulpe format familial 1,5 L||43|0.8|8.9|0|part|150|1|Tropicana|3502110006790
🥤|Pulco citron gingembre||121|0.2|25.7|0|||1|Pulco|3124480198228
🥛|Boisson avoine BIO 1l||44.1|0.7|6.6|1.5|part|200|1|Regain|3250392243517
💧|S.PELLEGRINO eau minéral naturelle gazeuse 50cl PET snacking||0|0|0|0|part|200|1|Nestle|8002270116544
🍵|Pêche Ice Tea||19|0|4.4|0|part|250|1|Lipton|3168930171058
💧|SAINT ANTONIN Eau Minérale Naturelle Naturelle 1 L||0|0|0|0|||1|Saint-Antonin|3760021251184
🥤|Goût vanille||57|3|6.7|1.8|||1|Alpro|5411188115533
🧃|Pur jus de citron||31|0|1.7|0.8|||1|Jardin Bio Etic|3456300002492
🥤|Soja vanille||50|3.4|3.9|2.1|||1|Bjorg|3229820793689
🥤|SCHWEPPES can 33 cl||19|0|5.8|0|||1|Schweppes|3124480186850
🥛|Boisson avoine naturel||52|0.9|8.2|1.6|||1|The Bridge|8019428000105
💧|1,5l citron volvic||4|0|0.9|0|part|250|1|Volvic|3057640379048
🥤|Sirop de grenadine||337|0|83.2|0|||1|La Maison Guiot|3265266075019
🥤|Pepsi Zéro sucres 1,5 L||0.4|0|0|0|part|250|1|Pepsi|3502110009357
🥛|Lait d'amande non sucré||13|0.5|0|1.1|||1|Alpro|5411188122661
💧|Eau gazeuse au citron||11|0.5|3.3|0.5|||1|Badoit|3068320118437
🥤|Oasis Pomme Cassis Framboise||34|0|8.1|0|||1|Oasis|3124480186584
🥤|Amande intense||63|1.7|4.9|4.1|||1|Carrefour Bio|3560070387427
🥤|Coca Cola Zéro sans caféine||0.2|0|0|0|part|250|1|Coca-Cola|5449000169358
🥛|Boisson avoine vanille||39|0.5|6.3|1.3|||1|Bjorg|3229820804217
🥤|Boisson de riz à la noix de coco||19|0|2.8|0.9|part|250|1|Vemondo|4056489346364
🥤|Shot de Mangue, Gingembre, Citron Vert||47|0.5|9|0.5|part|150|1|Solevita|4056489791799
🥛|Lait de coco bio||178|2|2.4|18|part|15|1|Kara|8997212610412
💧|Eau Evian - 1L||0|0|0|0|part|1|1|Evian|3068320080000
💧|Volvic essentiel bio||2|0|0|0|part|250|1|Volvic|3057640514098
🥛|Lait d'Avoine||48|1.1|7.2|1.5|||1|Oatly|7394376615979
🧃|Le bio pour toute la famille multifruit||38|0|8.9|0|||1|Pressade|3254691586054
🥤|SANPELLEGRINO boisson gazeuse aromatisée orange sanguine 33cl||38|0|9.1|0|part|330|1|Nestle|8002270506802
🍺|1664 25 cl 1664 0,0 0.0 DEGRE ALCOOL||15|0.3|3.4|0|part|250|1|1664|3080216055428
🥤|Pepsi Zéro Sleek 33 cl||0.4|0|0|0|part|330|1|Diet pepsi|3168930159742
🥤|Shwips citron 90cl||19.2|0|4.5|0|||1|Schweppes|5449000334343
🍫|Amande chocolat||59|0.8|9.2|1.9|||1|Bjorg|3229820784946
🥛|Boisson soja nature BIO 1l||34.1|3.4|0.5|1.9|part|200|1|Regain|3250391318353
🥤|Schweppes Agrumes Zero||2.3|0|0|0|part|330|1|Schweppes|5410221305108
🍵|Matcha Coconut||38|1.6|4.3|1.5|part|300|1|Alpro|5411188142522
🍋|Citronnade||23|0.1|5.6|0|part|250|1|J. GARCIA CARRION S.A.|8410261657424
💧|Volvic Zest Citron||4|0|0.9|0|part|250|1|Volvic|3057640317743
🥛|Lait d’épeautre||58|0.8|11|1.2|||1|Bjorg|3229820181417
🥤|Lala kheddidja||0|0|0|0|||1|Cevital|6130234001147
🥛|Lait de coco fluide||182|2|2.9|18|part|490|1|Kara|8886303210535
🥤|Pet 1,5l schweppes agrumes||19|0|4.5|0|part|200|1|SCHWEPPES|3124480196262
🥤|Infatigableu||41|0|10|0|part|150|1|Innocent|5038862130929
💧|Eau minérale salveta citron||1|0|0|0|||1|Salvetat|3068320123424
🥤|Soja Protéines||58|5.2|2.7|2.6|||1|Bjorg|3229820804200
🥤|Boisson de soja Calcium Vitamine D||39|3.3|2.4|1.7|||1|Sojasun|3273220080207
🥤|Pet 1.25l fuzetea peche hib||19|0|4.3|0|||1|FUZE TEA|5449000232304
🥤|Pet 1.2l maytea peche||20|0|4.8|0|||1|May Tea|3124480195319
🥤|Coconut Water no Added Sugar||17|0|4.3|0|||1|TROPICOCO|8712857978013
🍵|Thé glacé pêche intense||19|0|4.4|0|part|250|1|COCA-COLA|5449000295750
🍫|Candy'Up Goût Chocolat🍫||62|3.2|10|0.9|part|200|1|SODIMA|3176571744289
🥤|Soja Douceur||49|3.9|3|2.2|||1|Bjorg|3229820019611
🥤|Coca-Cola Sabor Original||42|0|10.6|0|part|250|1|COCA-COLA SERVICES SA/NV|5449000009067
🥤|Fanta Orange||33|0|8|0|part|330|1|Fanta|5449000335906
🥤|Desperados Original aguardiente||57|0|5.6|0|part|330|1|DESPERADOS|3119783007483
💧|CONTREX eau minérale naturelle 1L||0|0|0|0|part|1000|1|Contrex|3179730115821
🥤|Amande Noisette||32|0.5|5.7|1|||1|Bjorg|3229820789910
🥛|Lait amande intense bio||63|1.7|4.9|4.1|||1|Bio Village|3564707105637
🥤|S.PELLEGRINO Essenza Orange Sanguine Framboise Noire 33cl||1|0|0|0|part|330|1|Nestle|8002270776823
💧|Eau minérale||0|0|0|0|||1|Volvic|3057640265358
🍵|Thé vert saveur menthe||14|0|3.3|0|||1|May Tea|3124480195326
🥤|Alpro Vanille Amande||57|3|6.7|1.8|||1|Alpro|5411188120742
🥤|Vitamin +||1|0|0|0|part|250|1|Volvic|3057640604348
🥤|Bulles de fruits Pamplemousse Touche de citron||21|0.5|4.9|0.5|||1|Badoit|3068320118420
🥤|Pet 1.5l orangina light||5|0.1|0.7|0.1|part|200|1|Orangina|3124480185020
🥤|Schweppes agrumes zero 1,5l||2.3|0|0.3|0|part|250|1|S.A Schweppes International|3124480196248
🥛|Boisson soja nature||41|3.8|1.4|2.1|part|200|1|U|3256223377437
🥤|Boisson végétale - Amande sans sucre||18|0.7|0|1.7|||1|Biocoop|3760121216571
🥛|Lait de noisettes||31|0.4|3.1|1.8|part|220|1|Vemondo|4056489687627
🥤|Boisson Matcha Avoine||63|1.1|7.8|2.8|||1|Oatly|7394376623769
🥤|Boisson de Soja à la vanille, stérilisée UHT||47|3.3|4.2|1.8|part|250|1|Sojasun|3273220080306
💧|VITTEL eau minérale naturelle 50cl||0|0|0|0|part|500|1|Vittel|3048431001958
💧|THONON Eau Minérale Naturelle 1.5L||0|0|0|0|part|1000|1|Thonon|3468570726299
🥤|Coca-Cola Cherry||142|0|35|0|part|330|1|Coca-Cola|5449000214843
🥛|Lait Ribot||58|3.3|4|3.2|||1|Paysan Breton|3218930156002
🥛|Not Milk Entier Végétal, 3,5% M.G.||59|0.7|5.6|3.5|||1|Alpro|5411188134985
🥤|SANPELLEGRINO boisson gazeuse aromatisée Limonata 33cl||35|0.1|8|0|part|330|1|San Pellegrino|8002270936777
🥤|Pétillante saveur citron||0|0|0|0|||1|SAGUARO|20656935
🥛|Lait d’avoine bio||45|0.5|7|1.5|||1|Bjorg|3229820795515
🥛|Lait soja vanille||48|3.2|4.4|1.8|part|200|1|Bio Village|3564707095730
🥛|Lait D'avoine Bio||40|0.6|6|1.4|||1|Aldi|4068262049546
🥛|Carrefour Sensation Kefir Lait Demi-Écrémé Fermenté||46|3.7|4|1.7|part|200|1|Carrefour|5400101076556
🥤|Fanta orange 1.5l||48|0|11.7|0|part|250|1|Fanta|5449000052926
💧|Eau minérale naturelle gazeuse 50cl PET||0|0|0|0|part|500|1|Nestle|8002270015328
🥤|Sirop de Pêche blanche de Méditerranée||321|0|79|0|part|1|1|La Maison Guiot|3265266075118
🥛|Kéfir nature||46|3.3|5.2|1.5|part|250|1|Beautiful immunity|5060337222600
🥤|Pulpy pècne||34|0|7.9|0|part|250|1|Cappy|5449000203823
🥛|Coconut milk||207|1.8|2.2|21|||1|Freshona|20103644
🥤|Oasis pomme cassis framboise 2l||26|0|6|0|||1|Oasis|3124480204127
💧|CRISTALINE Eau de Source Pétillante 0,5L||0|0|0|0|||1|Cristaline|3254381016922
🥤|Energy goût pêche blanche||17|0.5|4.2|0|part|250|1|CIAO|3770037280108
🥤|Fanta orange||19|0|4.5|0|part|330|1|COCA-COLA SERVICES SA/NV|5449000011527
🥤|Antésite réglisse anis||26|1.8|2.7|0.9|part|1|1|Antésite|3109850018511
🥤|SOJA à la VANILLE||46|3.2|4|1.8|||1|Carrefour Bio|3245411157944
🥤|Red Bull light||3|0|0|0|part|250|1|Red Bull|90162800
🧃|Jus de pomme||39|0|8.9|0|||1|Pressade|3254691592086
🥤|Tropicana Multivitamines 1 L||45|0|11|0|part|150|1|Tropicana|3502110003201
🧃|Pur jus de citron BIO||27|0|1.7|0.1|||1|Solevita|4056489870326
🍹|Super Smoothie Antioxydant||54|0.5|13|0.5|part|150|1|Innocent|5038862234115
🧃|100% Pur jus oranges||62|0.9|14|0.2|part|150|1|Andros|3045320104127
🥤|Aquarius lemon||18|0|4.4|0|part|330|1|COCA-COLA SERVICES SA/NV|5449000058560
🥤|SANPELLEGRINO MELOGRANO & ARANCIA 33cl||38|0|9|0|part|330|1|Nestle|8002270266805
🥛|Boisson amande légère BIO||34.9|0.7|4.4|1.5|part|200|1|Regain|3250392540722
🥤|Avoine Bio||43|0.5|7.2|1.2|part|200|1|Auchan Bio|3596710354238
🥤|Soja cuisine||172|2|2.5|17.1|part|250|1|Vemondo|4335619082106
🍺|Grimbergen Blonde||54|0.6|3.7|0.1|part|250|1|Grimbergen|3080216049632
🥛|Boisson amande légère||18|0.7|0.3|1.7|||1|U|3256228103352
🧃|Pur jus de citron||27|0|2|0|||1|Carrefour Bio|3560070483471
🥤|Gelbe Bohnen||58|3|7.3|1.7|part|1000|1|Alpro|5411188116905
🥤|Boisson Pétillante Fraise Fruit De La Passion||3|0|0|0|||1|Celsius|6430056289885
🥤|SANPELLEGRINO Momenti boisson gazeuse aromatisée clémentine pêche 33cl||11|0|2.2|0|part|330|1|Nestle|8002270666667
🥛|Boisson avoine bq 1l||50.4|0.1|8.3|1.6|part|200|1|Paturages|3250392977856
🥤|Monster Energy||37|0|9.4|0|part|500|1|Monster Energy|5060335632302
🍵|Kombucha Gingembre Bio||0|0|2.5|0|||1|Ucha|3760192493819
💧|Eau||0|0|0|0|||1|Ain Soltane|6111248360116
🥛|Lait d'Avoine sans sucres||44|1|6.3|1.5|||1|Oatly|7394376621277
💧|Badoit Fruits Rouges||21|0.5|4.7|0.5|part|330|1|BADOIT|3068320132242
🥤|RIZ NOISETTE Sans sucres ajoutés**||60|0.8|8|2.6|||1|Carrefour Bio|3560071257187
🥤|Zest Défense||40|0|10|0|part|150|1|Innocent|5038862134330
🥤|Schwippes||20|0|4.6|0|part|250|1|Schweppes|54022263
💧|SAN PELLEGRINO CIAO boisson gazeuse aromatisée Pêche 33cl||2|0|0.3|0|part|330|1|Ciao|8002270416972
💧|CRISTALINE Eau de Source au jus de fruits FRAISE 50cl||16|0|3.7|0|part|500|1|Cristaline|3254381048343
🍫|Alpro soja chocolat||61|3.1|7.9|1.8|part|160|1|Alpro|5411188115458
🥛|Coconut milk||33|1.5|3.3|1.4|part|200|1|Alpro|5411188119753
🥤|Essentiel Citron, Pamplemouse et Romarin||2|0|0|0|part|250|1|Volvic|3057640513428
🥤|Tourtel 27.5 cl Tourtel Twist Lime 0.0 DEGRE ALCOOL||32|0.2|7.6|0|||1|Tourtel|3080216050751
🥤|Douceur Amande sans sucres ajoutés||25|0.7|1.6|1.7|part|200|1|Evernat|3396411217395
🥤|Tropicana 100% oranges pressées avec pulpe 1 L||42|0.8|8.6|0|part|150|1|Tropicana|3502110009401
🥤|Boisson d'Avoine||55|0.5|8.5|2|||1|Marque Repere|3564700868546
🥤|Spa reine||0|0|0|0|||1|Spa|5410013100003
☕|Coca zéro sans caféine||0.3|0|0|0|part|250|1|Coca-Cola|5449000201935
🍵|Touche de Thé noir pêche||14|0.5|3.3|0.5|part|250|1|Volvic|3057640556913
💧|MAISON PERRIER FOREVER Boisson Pétillante Saveur Citron 50cl||0|0|0|0|part|250|1|Maison Perrier|8445291037809
🥤|Monster Energy Ultra||2|0|0.9|0|part|500|1|Monster Beverage Corporation|5060337500401
🥤|Boisson noisette||61|1.1|3.9|4.3|||1|Bio Village|3564707184250
🧃|Pur jus pomme||45|0.5|10|0.1|||1|Lidl Solevita|4056489249603
🥤|Jibi||77|3.3|12.3|1.6|||1|بوني|6111032007128
🥤|Châtaigne Avoine||51|0.3|9|1|||1|Bjorg|3229820803920
🥤|Schweppes citron 45cl||19.2|0|0|0|||1|Schweppes|5449000318947
🥤|SANPELLEGRINO Momenti boisson gazeuse aromatisée Grenade Cassis 33cl||11|0|2.2|0|part|330|1|Nestle|8002270686672
🥤|Winter édition mûre givrée & vanille||55|0|13|0|part|250|1|Red bull|9002490274641
🧃|Jus Frais clémentines pressées||44|0.7|10|0.1|||1|Andros|3045320104172
💧|Badoit rouge||0|0|0|0|part|1000|1|Badoit|3068320110097
🥤|Boisson végétale amande intense brique 1 litre||63|1.7|4.9|4.1|part|200|1|U|3256221675603
🥤|Gingembre hibiscus||19|0|3|0|||1|Ciao KOMBUCHA|3770037280009
🥤|Paradis Bleu||40|0.3|9.4|0|part|150|1|Solevita|4335619083677
🥤|Pet 50cl oasis tropical||28|0.1|6.6|0|||1|Oasis|3124480167057
🥤|Capri-Sun Tropical||21|0|5|0|part|200|1|CAPRI-SUN.|4000177211311
🥤|Cacolac nature boîte 25 cl||65|3|11|1|part|250|1|Cacolac|3181550000126
💧|Volvic Juicy au Jus de Fraise||20|0.5|4.9|0.5|part|250|1|Danone|3057640467233
🧃|1l pur jus orange joker new||41|0.8|9|0|part|150|1|Joker|3123349011227
🥤|Riz||37|0.5|8|0.6|||1|Bjorg|3229820112015
🍫|Soja chocolat||72|3.9|8.4|2.3|||1|Bjorg|3229820793665
🍋|1l limonade artisanal lorina||34|0|8.4|0|part|1000|1|Lorina|3551720003941
🧃|100% pur jus JUS DE POMME||43|0|10|0|part|200|1|Carrefour Bio|3560070820597
💧|Eau minérale naturelle||0|0|0|0|||1|Uliveto|8008490000021
🥤|Auchan, Auchan Bio - Amande Bio - goût léger||26|0.7|1.7|1.7|part|200|1|Auchan|3596710467099
🥤|Energy Drink Framboise Abricot||17|0.3|4.2|0.4|||1|Ciao|3770037280115
🥤|Club-Maté Original||20|0|5|0|||1|Club Mate|4029764001807
☕|Spécial pour café avoine||59|0.8|6.7|3|||1|Alpro|5411188139348
🥤|35.5cl celsius peach vib||3|0|0|0|part|355|1|Celsius live fit|6430056289731
💧|MAISON PERRIER FOREVER Boisson Pétillante Aromatisée Citron Vert 33cl||1|0|0|0|part|250|1|Maison Perrier|8445291038226
🥤|Red Bull Zero||2|0|0|0|part|250|1|Red Bull|9002490278151
💧|Evian 150cl PET||0|0|0|0|part|250|1|Evian|3068320084602
🥤|Barista Avoine||56|1|9.7|1.2|||1|Bjorg|3229820805900
🥤|Riz||54|0.5|11|1.1|part|125|1|Carrefour Bio|3245411573669
🥤|Teriyaki Marinade & Sauce||99|7|12|0|part|20|1|Kikkoman|8715035210301
🥤|Tourtel 27.5 cl Tourtel Twist Pêche 0.0 DEGRE ALCOOL||27|0.5|6.4|0|part|275|1|Tourtel|3080216049250
🥛|Boisson soja Nature||37|3.8|0.4|2.1|||1|Sojade|3273220180112
🥤|Avoine VÉGÉtal Sensation||49|0.5|7.1|1.8|||1|Carrefour|3560071182151
🥤|Coca Cola zéro sans caféine||0.2|0|0|0|part|330|1|COCA-COLA SERVICES SA/NV|5449000169327
🥤|1,5l schweppes indian tonic pe||19|0|4.4|0|||1|SCHWEPPES|3124480196361
🥤|Pj pomme pet 1l||44.3|0|11|0|part|200|1|Paquito|3250390880479
🥤|Pepsi 1,5L||18|0|4.6|0|part|250|1|Pepsi|3502110008329
🥤|Ciao energy gout double litchi||17|0.5|4.2|0.5|||1|Ciao|3770037280160
🥤|Almond Sugar-Free U.H.T.||35|1|3.2|1.9|part|200|1|Ecomil|8428532230061
🍋|Citronnade L'Originale||21|0|4.9|0|part|200|1|Pulco|3124480167125
🍵|Thé vert glacé saveur citron vert & menthe||19|0|4.4|0|part|250|1|FUZE TEA|5449000266002
🥛|Lait d'avoine Barista Edition||61|1.1|7.1|3|||1|Oatly|7394376620546
💧|SAN PELLEGRINO CIAO boisson gazeuse aromatisée Citron 33cl||2|0|0.2|0|part|330|1|Ciao|8002270436956
💧|MAISON PERRIER FOREVER Boisson Pétillante Aromatisée saveur Citron 1L||0|0|0|0|part|250|1|Maison Perrier|8445291046382
🥤|Aloe Vera Drink||20|0|5|0|||1|Aloi|8712857005900
🍵|The Summer Edition White Peach||45|0|11|0|part|250|1|Red Bull|9002490278229
🥤|Sirop de citron jaune de Sicile||316|0|77.2|0|||1|La Maison Guiot|3265261231601
🥤|Coca cola 50cl||42|0|10.8|0|part|250|1|Coca-Cola|5000112558272
🥤|Fanta citron 33cl||32|0|7.8|0|part|330|1|Fanta|5449000214829
🥤|Vitamin Well Reload||17|0|4.2|0|part|500|1|Vitamin Well|7350042711505
🥤|Bulles de fruits citron fraise||22|0.5|4.9|0.5|||1|Badoit|3068320118451
🥤|Tourtel 27.5 cl Tourtel Twist Framboise 0.0 DEGRE ALCOOL||28|0.5|6.6|0|||1|Tourtel|3080216048543
🥤|Vitamin Water & Fruit||13|0|3|0|part|500|1|Joker|3123349018073
🥤|Canada dry||21|0|4.9|0|||1|Orangina - Schweppes|3124480197344
🧃|Jus d'orange sans pulpe||35|0.7|7.8|0.5|part|150|1|Innocent|5038862134729
🥤|Spécial petit-déj à l'avoine||46|0.7|6.3|1.8|||1|Alpro|5411188136552
🥤|Fawakih mchmach khokh||55|1.5|12.1|0|||1|Chergui|6111126001599
🥤|Live Fit Sparkling Raspberry Peach Flavour||3|0|0.1|0|part|355|1|Celsuis|6430056289779
💧|PERRIER FINES BULLES Eau minérale naturelle gazeuse 1L PET||0|0|0|0|||1|Nestle|7613035833302
💧|Evian 75cl PET||0|0|0|0|part|250|1|Evian|3068320014067
🥤|Twist - Citron||9|0.5|1.8|0|part|275|1|Tourtel|3080216064697
🥤|Ginger Beer||18|0|4.3|0|part|200|1|Schweppes|3124480193698
🥤|3 noix||64|1.8|7.4|2.8|||1|Bjorg|3229820803418
🥛|Boisson amande bq 1l||26.2|0.6|3|1.2|part|200|1|Paturages|3250392548094
🥤|Apfelsaft aus Apfelsaftkonzentrat||44|0.1|10.5|0.1|part|250|1|Naturis|4056489126669
🥤|Tropico||30|0.1|7.2|0.5|part|330|1|Tropico|5449000012814
🥤|Fawakih mangue 900ml||54.6|1.5|12.1|0|part|900|1|Chergui|6111126001605
🥤|Sting - Berry Blast||28|0|7|0|part|250|1|Sting|6111252422169
💧|Eau minérale naturelle||0|0|0|0|part|1000|1|Vittel|3179732333919
🥤|Minzen Sirup / Sirop de menthe verte||310|0|76.9|0|||1|La maison guiot|3265266075026
🥤|ÉPEAUTRE BIO Sans sucres ajoutés**||59|0|11|1.3|||1|Carrefour Bio|3560071257194
💧|Eau Minérale Naturelle des Alpes||0|0|0|0|||1|Marque Repere|3564700126790
🥤|Juver Disfruta ananas 1l||25|0.2|5.7|0.1|||1|JUVER ALIMENTACION S.L.|8410707000203
🥤|Red Bull Sans Sucre||3|0|0|0|part|250|1|Red Bull|9002490208592
🧃|Jus d'orange sans pulpe||42|0.7|9|0.1|||1|Solevita|20245900
🧃|Jus de pommes pressées||46|0.2|11|0.1|part|150|1|Andros|3045320104165
🍵|Ice tea saveur pêche||13|0|3.1|0|part|250|1|Lipton|3228886043714
🥤|Bio Caffeine Shot||42|0.2|9.9|0.2|part|150|1|Solevita|4335619166769
🥤|Pago ananas||46|0.5|11|0.5|part|750|1|Pago|9002515425188
🥤|Amande||25|0.5|3.1|1.1|||1|Marque Repere|3564700868522
💧|Eau minérale naturelle||0|0|0|0|part|1000|1|Saguaro|4056489105565
🥤|Haway tropical slim 25cl||37|0|9|0|||1|Hawai|5449000025272
🧃|Valencia 100% jus orange 1l||50|0.7|10.9|0|||1|Valencia|6111251750720
🥤|Bebida Avena Oatly Bio||39|1.1|7.2|0.5|||1|Oatly EMEA AB|7394376615849
🍹|Cocktail Tropical Multivitaminé||50.5|0.5|11|0.5|||1|Pago|9002515600530
🥤|Schweppes Zero INDIAN TONIC||1|0|0|0|part|200|1|Schweppes|3124480001429
🥤|Bon matin végétal !||24|0.5|2.8|1.4|||1|Bjorg|3229820801131
🥤|Boisson à la noisette||36|0.5|3.1|2|part|250|1|Marque Repere|3564700868553
🥤|Amande Sans Sucres Ajoutés||15|0.5|0.5|1.2|||1|Marque Repere|3564706580732
🧃|Jus - Tutti Frutti||67|0.7|16|0.1|part|150|1|Innocent|5038862134590
🥤|ice POMME 1.5l||58|0|9.9|0|||1|Ice|6111243860383
🥛|Lait avoine original - Boisson biologique à base d'avoine||51|1|9|1|||1|Isola Bio|8023678161363
🧃|Jus Frais Citrons pressés||43|0.2|10|0.1|part|150|1|Andros|3045320104530
🥤|Vitamin water||13|0|2.9|0|||1|Joker|3123349018011
🧃|Jus Pomme nature||44|0|11|0|||1|Sous le pommier|3271471000609
🧃|Pur jus de citron bio||31|0|1.7|0.8|||1|Jardin Bio Etic|3456300009224
🥤|RIZ COCO Sans sucres ajoutés**||51|0.5|10|1.2|part|1000|1|Carrefour Bio|3560071046897
🥛|Lait végétal Coco sans sucres ajoutés||26|0|1.8|1.8|||1|Carrefour Bio|3560071261030
🥤|NOISETTE Pauvre en acides gras saturés (encart vert)||59|0.9|4.1|4.1|||1|Carrefour|3560071500788
🥤|Boisson riz coco bio||56|0|11|1.3|||1|Bio Village|3564707143011
🥤|Energy Drink Pomme Rhubarbe||17|0.5|4.2|0.5|||1|C4|3770037280153
🧃|Jus de citron vert||28|0.4|1|0.5|part|15|1|LIDL|4056489009412
💧|Eau minerale||0|0|0|0|||1|Saguaro|4335619018297
🥤|Monster Energy Ultra||2.2|0.2|0.9|0|part|500|1|Monster Energy Ltd|5060337501316
💧|Volvic Juicy Fraise||20|0.5|4.9|0.5|part|250|1|Volvic|3057640458828
🥤|Le bio pour toute la famille orange||40|0|9.6|0|||1|Pressade|3254691591997
🥤|Boisson végétale à base d'avoine||45|0.7|7|1.4|||1|Bonneterre|3396411221972
🥛|Boisson amande intense sans sucre||45|1.7|0.7|3.9|||1|Biocoop|3760121216588
🥤|Vache à boire vanille de Madagascar||67|3|11|1.3|||1|Michel et Augustin|3760122960749
🧃|Pur jus de 6 fruits pressés myrtille, cassis, pomme, cranberry||46|0.2|11.3|0|part|150|1|Innocent|5038862139137
🥤|Fuze Tea sans sucre||1|0|0|0|||1|Coca-Cola|5449000335135
🥤|Voda||0|0|0|0|||1|Essalsabil|6130576000020
🥤|Boisson biologique à l'avoine||61|0.8|8.2|2.6|||1|The Bridge|8019428007579
🥤|Douceur avoine sans sucre||35|0.6|6|1|||1|Evernat|3396411241963
🥤|Boisson Épeautre||55|0.5|9.8|1.4|||1|Bio Village|3564707142977
💧|SAN PELLEGRINO CIAO! boisson gazeuse aromatisée Orange sanguine 33cl||3|0|0.4|0|part|330|1|Ciao|8002270376962
💧|Pet 50cl volvic juicy fraise||20|0.5|4.9|0.5|part|250|1|Volvic|3057640431098
🍋|Pet 1,25l lorina limonade doub||16|0|3.9|0|||1|Lorina|3551720205048
🥤|Amande à la vanille||36|0.5|4.9|1.4|part|250|1|Carrefour Bio|3560071417628
🧃|Innocent jus pomme, pêche & poire 900ml||42|0.4|9|0|part|150|1|Innocent|5038862161503
🥤|Sprite||85|0|20.8|0|part|250|1|Coca-Cola|5449000006295
🥤|Schweppes lemonade||2.1|0|0.1|0|part|330|1|Schweppes|5449000272256
🥤|Antioxidant||17|0|4.2|0|part|500|1|Vitamin Well|7350042711604
🧃|100% Pur Jus - Pomme||41|0|10|0|||1|CMI (Carrefour Marchandises Internationales)|3560070275267
🥤|Soja douceur||47|3.7|3|2.1|part|60|1|Carrefour Bio|3560071478377
🥤|Jafaden||45|0.6|9.7|0.5|||1|Marque Repere|3564700494493
🥤|Noisette bio||59|0.9|4.1|4.1|part|200|1|Auchan|3596710481330
🍵|Kombucha Framboise||11|0|2.5|0|||1|Ucha|3760192494151
🥤|Multi-Vitamin||30|0.5|7.1|0.5|||1|Capri-Sun|4000177033708
🥤|Boisson de Riz - The Bridge||65|0.5|13|1.3|||1|The Bridge|8019428000013
🥤|Coconut nature||34|0.2|2|2.7|part|200|1|Ecomil|8428532121437
💧|Eau de Montagne||0|0|0|0|part|1000|1|Saguaro|20562175
💧|Eau de source Sainte Cécile ou Cristal Roc||0|0|0|0|part|1000|1|Rocheval|26003511
💧|Eau minérale naturelle volcanique||0|0|0|0|||1|Volvic|3057640257858
🥤|Fruit shoot tropical||23|0|5.2|0|part|200|1|Fruit Shoot|3092718603014
🥤|Vitamin Water & Fruit saveur Fraise + Framboise||13|0|2.8|0|part|750|1|Joker|3123349018134
🧃|Pur jus de citron de Sicile||28|0.5|1.8|0.8|part|13|1|Bio Village|3564707129985
🥤|Soja Bio||38|3.5|1.3|1.9|part|200|1|Auchan Bio|3596710307555
🥤|CIAO Energy goût kiwi concombre||17|0|4.2|0|part|250|1|Ciao Energy|3770037280177
🥤|50cl monster mango loco (juiced energy)||39|0|10|0|part|500|1|Monster|5060517889852
🥤|S.PELLEGRINO Essenza Citron Zeste de Citron 33cl||1|0|0|0|part|330|1|Nestle|8002270766817
🥛|Crème de coco bio||242|2.9|3.6|24|part|15|1|Kara|8997212610405
🥤|Red Bull 250 ml||46|0|11|0|part|250|1|Red Bull|90162909
🥤|Sirop La Pêche — Teisseire||338|0|82|0|part|17|1|Teisseire|3092718637699
🥤|Célestins||0|0|0|0|||1|Vichy|3108021065507
🥤|Saveur gingembre||24|0|5.7|0|part|200|1|Canada Dry|3124480000378
🥤|Pulco citron||23|0.2|1.6|0|||1|Pulco|3124480182982
🥤|Tropicana Réveil des Tropiques||44|0.4|11|0|part|150|1|Tropicana|3168930156925
🧃|L'original - Jus de pomme pétillant||46|0|11.5|0|part|200|1|Champomy|3192200002117
🥤|Abc pomme brique 1l||40|0|10|0|part|150|1|Paquito|3250390576600
🥛|Boisson soja calcium||40|3.2|3.2|1.6|||1|Pâturages|3250392548063
🧃|100% Pur jus Orange Sans pulpe||44|0.7|9.4|0.5|part|200|1|Carrefour Bio|3560070820542
🍺|Biere bud||12|0.4|2.5|0|part|250|1|Budweiser|5014379007237
🥤|100% oranges sans pulpe||41.3|0.7|9.3|0|part|150|1|Innocent|5038862162500
🧃|Innocent jus ananas & fruit de la passion 900ml||43|0.4|10|0|||1|Innocent|5038862166508
🥤|Sprite||37|0|9|0|part|330|1|Sprite|5449000214775
🥤|Fanta mangue / fruit du dragon||26|0|6.1|0|part|330|1|Fanta|5449000247872
🥛|Lait fermenté||48|3.3|5.3|1.6|part|250|1|Luxlait|5450168551015
🧃|Jus de fraises||49|0.5|12|0.5|||1|Pago|9002515600653
🧃|Jus de citron de sicile bio bouteille de 25cl||25|0.4|6.5|0.5|||1|U|3256222973180
🥤|Tropicana Multivitamines format familial 1.5 L||47|0.5|11|0|part|200|1|Tropicana|5410188011326
☕|Spécial pour café amande||25|0.5|2.5|1.2|||1|Alpro|5411188139409
🥤|Sprite Goût Original||33|0|7.9|0|part|330|1|Sprite|5449000286291
🥤|Oasis||26|0|6.1|0|part|200|1|Oasis|3124480100016
🥤|Oasis tropical||26|0.1|6.1|0|||1|Oasis|3124480193582
🥤|Boisson noisette 1l||28|0.4|3.2|1.5|part|200|1|Pâturages|3250393194467
🥤|Sirop Pêche blanche||31|0|7.9|0|||1|Moulin de Valdonne|3272036006159
🥛|Kéfir-lait fermenté||62|3|4.2|3.7|||1|Kerghillet|3442310011746
🥛|Lait noisette vegan||29|0.4|3.2|1.6|part|1000|1|Vemondo|4335619428430
🥤|Boisson rafraîchissante au jus d'orange avec sucre et édulcorants||27|0|6.5|0|part|250|1|Fanta|5449000052179
🥤|Red Bull Blue Edition||46|0|11|0|||1|Red Bull|9002490219567
🥤|Coconut Water||15|0.5|2.9|0.5|part|500|1|Vitasia|20082925
🥤|Pet 1,5l oasis tropical zero||3|0|0.5|0|||1|Oasis|3124480196774
💧|CRISTALINE Eau de Source au jus de fruits PECHE 1.5L||13|0|3.1|0|||1|Cristaline|3254381047995
🥤|Coca-Cola Zero||0.3|0|0|0|||1|Coca-Cola|5000112558265
🥤|Biosoy Nature||41|3.8|1.4|2.1|||1|Biosoy|3259010500018
🥤|Tropicana Pommes pressées Pink Lady 1 L||47|0.1|11|0|part|150|1|Tropicana|3502110005670
🥤|Noisette||29|0.5|3.1|1.7|||1|Carrefour|3560071182144
🥤|Protein Shake Vanille||53|9.2|3.7|0.1|||1|Inshape Protein|3662072158279
🥤|Boisson végétale à l'avoine||44|0.8|7.1|1.4|||1|Biocoop|3760121219961
🥤|Ciao Energy goût coco||17|0.5|4.2|0.5|||1|Ciao|3770037280092
🥤|Coconut water||14|0.2|3.2|0|part|500|1|Innocent|5038862138161
🍵|Thé noir glacé saveur pêche intense||19|0|4.3|0|part|400|1|Fuze Tea|5449000232465
🥤|Xixo Strawberry||29|0|7|0|||1|Xixo|5999885747061
🍹|Nectar Mangue||48|0|12|0.1|part|1000|1|Al Boustane|6111179003854
🍵|The Original Oat-ly Oat Drink Whole||57|1|6.6|2.8|||1|Oatly|7394376665035
💧|MAISON PERRIER FOREVER Boisson Pétillante Aromatisée Citron Vert 1L||0|0|0|0|part|250|1|Maison Perrier|8445291038066
🍵|Red Bull The Apricot Edition Goût abricot-fraise||45|0|11|0|part|250|1|Red Bull|9002490255916
🥤|Pressed cocunut water||22|0|3.5|0.6|part|236.6|1|Bamboo Tree|0898999011288
🥤|Boisson cajou sans sucres||32|0.9|2.7|1.9|||1|Bjorg|3229820797915
🥤|Barista avoine vanille||61|1|11|1.2|||1|Bjorg|3229820806006
💧|CRISTALINE Eau de Source au jus de fruits PECHE 50cl||13|0|3.1|0|||1|Cristaline|3254381048350
🥤|Boisson végétale au riz 1l||56|0|11|1.3|part|200|1|U|3256223377420
🥛|Lait d’Amande||45|1.5|0.4|4|||1|Perl'amande|3267110008334
🧃|Jus Orange & Carotte||41|0.6|9.3|0|part|150|1|Innocent|5038862136532
🍵|Black Ice Tea Peach||19|0|4.3|0|part|250|1|FuzeTea|5449000236623
🥤|Frutas Mezcladas||53|0.3|12.8|0|||1|Rostoy|8410261775142
🥛|Lait de coco premium saveur||185|1.6|2|19|||1|Real Thai|8858135001322
🥤|Pamplemousses roses||35|0.5|7.9|0.1|||1|Andros|3045320104158
🧃|Jus d'ananas pressés||47|0.4|11|0.1|||1|Andros|3045320104196
🍺|Bière||42|0|3.2|0|||1|Heineken|3119780237838
🍋|1l citronnade pulco||23|0|5.1|0|||1|Pulco|3124480185877
🥤|Pacific sans alcool||0|0.5|1|0.8|||1|Pacific|3163937310004
🥤|Fiée des Lois||0|0|0|0|part|1000|1|Fiee-des-lois|3250390050124
🥛|Lait de coco 200ml||180|1.7|2.9|18|part|200|1|U|3256225148370
🥤|Boisson végétale noisette 1l||59|0.9|4.1|4.1|||1|U|3256228103376
🥛|Boisson au soja vanille||47|3.1|5.4|1.3|||1|Marque Repere|3564700685105
🥛|Lait d'amande||37|2|0.5|3|part|200|1|La Mandorle|3760030725119
🥤|Yass prébiotique soda||14|0|2.6|0|||1|Yass|3760269851221
🥤|Cranberry||28|0.5|6.6|0.5|||1|Mcennedy|4056489651086
🧃|Jus d'orange avec pulpe||64|1.1|14|0|part|150|1|Innocent|5038862160506
🥤|Mélanges de fruits||53|0.3|12.8|0|||1|Rostoy Selección|8410261775098
🥤|Fruit du Dragon Goyave||44|0.5|10|0.5|||1|Pago|9002515601926
🥤|Sirop de citron||281|0|66|0|part|200|1|Teisseire|3092718637002
🥤|Classic Menthe||282|0|71|0|part|7.7|1|Carrefour|3270190005094
🥤|Boisson noisette sans sucre||31|0.6|0.6|2.9|||1|Biocoop|3760121216595
🥤|Melocoton||55|0.3|13.9|0|||1|J. GARCIA CARRION S.A.|8410261775234
🥤|Pet 1.5l schweppes zero lemon||1.5|0|0|0|part|200|1|Schweppes|3124480002129
🥤|Boisson riz choco noisette||76|0.8|11|2.8|||1|Bjorg|3229820789927
☕|Amande cappuccino||45|0.6|7.7|1.3|||1|Bjorg|3229820791821
🥛|Boisson soja vanille BIO 1l||54.7|3.4|5.5|1.9|part|200|1|Regain|3250391318322
🥤|Capri-Sun mango & maracuja||34|0|8.1|0|||1|Capri Sun GmbH|4000177172650
🥤|Aquarius Naranja||19|0|4.5|0|||1|Aquarius|54490802
🥤|Deer Park Natural Spring Water||0|0|0|0|||1|Deer Park|0082657500638
🥤|Sirop Zéro Citron||22|0|2.9|0|part|10|1|Teisseire|3092718637989
💧|CRISTALINE Eau de Source au jus de fruits CITRONNADE 50cl||13|0|2.9|0|||1|Cristaline|3254381058694
🧃|Jus de pomme poire||40|0|10|0|part|150|1|Sous le pommier|3271471000630
🧃|Pur jus de pomme||40|0.5|10|0.5|part|200|1|Marque Repere|3564700628980
🧃|Pur jus d'Orange||47|0.5|11|0|part|200|1|Auchan|3596710309634
🍹|Innocent smoothie fraise banane 75cl||51|0.5|12|0.5|part|150|1|Innocent|5038862362504
🥤|Orange juice||45|0.6|10.4|0.1|||1|Olympus|5202178300004
🥛|Boisson Avoine||39|1.1|7.2|0.5|||1|Oatly|7394376123337
🥛|Boisson amande gourmande||38|1.5|0.8|3.2|||1|The Bridge La Famiglia Organic|8019428007418
🥤|Bundaberg Non Alcoholic Ginger Beer||45|0.5|10.8|0.5|||1|Bundaberg|9311493002220
🥤|Ice Mountain water||0|0|0|0|part|500|1|Ice Mountain|0083046000135
💧|Eau minérale naturelle||0|0|0|0|part|1000|1|Eau de Beckerich|26003146
💧|Badoit Zest Citron||0|0|0|0|part|250|1|Badoit|3068320105192
🍫|Candy up goût chocolat||62|3.2|9.7|0.9|part|200|1|Candia|3176571731289
🥤|Avoine vanille douceur||37|0.5|5.7|1.2|||1|Bjorg|3229820804866
🥤|Pj pomme merci ! brique 1l||44|0|11|0|part|150|1|Les agriculteurs vous disent merci|3250393004209
🍲|Gazpacho brique de 1 litre||49|0.8|2.9|3.6|part|200|1|U|3256221115536
🥤|Plein Sud Citron||16|0.5|0.8|0.5|||1|PLEIN SUD|4056489850038
🥤|Tasty Food in a Bottle Saveur Fruits Rouges||100|7|6.8|4.6|part|250|1|Tasty|4056489920021
🥤|Soya Unsweetened||33|3.3|0|1.9|||1|Alpro|5411188543398
💧|1.5l volvic juicy fr.exo.||21|0.5|4.9|0.5|||1|Volvic|3057640467578
🥤|Boisson coco sans sucres BIO - 1L||21.3|0.2|1.9|1.3|part|200|1|Regain|3250393048906
🥤|Grand barbier||0|0|0|0|||1|eau de montagne d/'auvergne U|3256223510018
🥤|Soja pistache toastée||48|3.3|4.2|1.9|||1|Sojasun|3273221113973
🍋|Limonade artisanale||32|0|7.9|0|part|200|1|Lorina|3551720022683
🥤|Danao pêche abricot||40|0.8|8.8|0.1|||1|Danao|3661505086530
🥤|Capri-sun Cerise et Grenade||36|0.5|8.5|0.5|||1|CAPRI-SUN|4000177172629
🥤|Orangina zero||8|0|1.4|0.1|||1|Orangina|8435185962379
🥤|Zest à l'arôme naturel de citron||13|0.5|4.6|0.5|part|250|1|Volvic|10576403
🥤|Boisson à la pomme, sucrée, aromatisée.||28|0.5|6.8|0.5|part|200|1|Solevita|20062675
💧|Eau minerale naturelle, naturellement pétillante||0|0|0|0|part|1000|1|Saguaro|20940713
🍺|1664 0,0% Bière blonde sans alcool 33 cl||15|0.3|3.4|0|||1|0%|3080216055756
🥛|Crème de coco||210|1.2|3.3|21|||1|Carrefour Bio|3560071261603
🥤|Amande douceur||33|0.6|4.1|1.5|||1|Carrefour|3560071468187
🥛|Boisson soja au chocolat||70|3.2|9.4|1.9|||1|Bio Village|3564707105590
💧|NESTLE PURE LIFE eau de source 50cl||0|0|0|0|part|500|1|Nestle|3700123300380
🥤|Boisson à l'amande nature||36|1.1|0.5|3.3|||1|Alnatura|4104420186316
🥤|Pet 1.25l sprite /original||33|0|8.1|0|||1|Sprite|5449000286284
🥤|Live Fit Kiwi Goyave||3|0|0|0|||1|Celsius|6430056289960
🥤|Zumo Juver Disfruta Melocot. 1L||21|0.4|4.4|0.1|||1|Juver|8410707000197
🧃|Jus multifruits||46|0.5|10.3|0.1|part|150|1|Solevita|20190736
🥤|Pétillante Saveur Citron vert||0|0|0|0|||1|Lidl|20656942
🥤|Detox alcachofa||45|0.2|10.6|0.1|||1|Solevita|20659547
🍵|Thé Vert Glacé Citron Vert et Menthe||10|0|2.3|0|part|250|1|Lipton|3168930170693
🍫|Avoine Chocolat||59|1.4|8.4|2|||1|Bjorg|3229820801117
🥤|Boisson végétale soja à la vanille 1l||48|3.2|4.4|1.8|part|200|1|U|3256223377444
🥛|Boisson soja nature||38|3.2|1.8|1.8|||1|Carrefour|3560071182199
💧|100 % Pure Eau de Coco Bio||15|0.5|2.9|0|||1|Carrefour|3560071184483
🥤|Corona cero||17|0.2|4|0|part|330|1|Corona|5410228292241
🥛|Almond - Lait d'amande||24|0.5|2.5|1.2|part|250|1|Alpro|5411188125341
🥤|Hawai Tropical||54|0|13.3|0|part|250|1|Hawai|5449000101310
🥤|Minute Maid||45|0|10.6|0|part|330|1|Minute Maid|5449000257796
🥤|Jutos||40|0|10|0|part|1000|1|Jaouda|6111242106673
🥤|Boisson Vitaminée Framboise||16|0|3.9|0|||1|Vitamin Well|7350042719204
🥤|SANPELLEGRINO boisson gazeuse aromatisée Limone & Menta 33cl||37|0|8.3|0|part|330|1|San Pellegrino|8002270946783
🥤|Agua Mineral Natural||0|0|0|0|||1|Mondariz|8412042502312
🥤|Mogu Mogu Lychee||53|0|13|0|part|320|1|Sappe Public Company Limited|8850389100684
🍵|Iced tea saveur pêche||18|0|4.3|0|||1|Freeway|20068295
🧃|Pj multifruit pet 1l||44.8|0.2|11|0|part|150|1|Paquito|3250390774242
💧|CRISTALINE Eau de Source au jus de fruits FRAISE 1.5L||16|0|3.7|0|||1|Cristaline|3254381047988
🥛|Boisson au soja nature brique||35|3.1|2.3|1.4|part|200|1|Marque Repere|3564700396612
🍵|Kombucha mangue passion||11|0|2.5|0|||1|Ucha|3760192493857
💧|Eau minérale naturelle de montagne||0|0|0|0|part|1000|1|Compagnie des Pyrénées|3760322850307
🥛|Lait de coco light||77.2|0.8|0.7|8|||1|Suziwan|4002359006975
🥛|Bulk Deal 8 X Plenish Organic Almond Milk||26|0.9|0.4|2.2|||1|Plenish|5060362070474
🥤|Sant'anna Acqua Naturale LT 0.5||0|0|0|0|part|1000|1|Sant'Anna|80582588
🥛|100% Coconut Milk Original||188.9|1.1|2.2|18.9|part|90|1|Aroy D|8851613101378
🍵|Lipton citron Ice Tea||19|0.5|4.6|0.5|||1|Lipton|9000144069520
🥤|Purified Drinking Water||0|0|0|0|part|499.8|1|Aquafina|01210806
💧|Volvic awake vitamine +||1|0|0|0|part|250|1|Volvic|3057640604683
🥤|Schweppes Agrum'||19|0|4.5|0|part|330|1|Schweppes|3124480167064
🍵|Thé blanc saveur framboise||20|0|4.7|0|part|200|1|May Tea|3124480195340
🥤|Pj pomme bio brique 1l||51.5|0.5|11|0.5|part|200|1|Paquito|3250393446160
🥤|Boisson végétale saveur avoine 1l||48|0.5|7.1|1.8|||1|U|3256226680985
🥤|Sirop de cerise griotte||300|0|72|0|part|10|1|La Maison Guiot|3265266075248
🍵|Kombucha Gingembre Citron||17|0|4.2|0|||1|Kiva|3289196220097
🧃|100% pur jus jus d'orange sans pulpe||38|0.7|8.7|0|||1|Carrefour|3560070823246
🥤|Ginger shot||32|0|7.1|0|part|150|1|Carrefour|3560071556105
🥤|Vache à boire myrtilles sauvages||69|2.5|12|1.3|||1|Michel et Augustin|3760122960770
🥛|Lait de coco nature||170|1.6|2.8|17|part|400|1|Yooku|3760311990380
🥤|Premium Indian Tonic Water||38|0|9|0|||1|FEVER-TREE|5060108450263
🥤|Alpro Hafer & Mandel||23|0.4|2.4|1|||1|Alpro|5411188124726
🥤|Ice cola strong||45.1|0|11.3|0|||1|Ice|6111243860352
🧃|LE PUR JUS Multifruits||48|0.5|11|0|||1|Joker|3123340003054
🧃|Pur jus de Grenade||61|0.5|15.2|0.5|part|500|1|Bjorg|3229820780986
🥤|Sirop de grenadine||336|0|83|0|||1|Carrefour|3270190005100
🧃|100% pur jus orange sans pulpe||39|0.5|9.4|0|part|200|1|CARREFOUR FRANCE|3560070478637
🥤|Sirop de grenadine||323|0|80|0|||1|Carrefour Bio|3560071015480
🥤|Épeautre Noisette||79|0.8|12|3.1|||1|Carrefour|3560071500795
🍫|Chocolat High Protein Shake||55|9.2|3.8|0.2|part|330|1|InShape Nutrition|3662072158262
🧃|Briquettes de jus de pomme||45|0.1|10.5|0.1|||1|Solevita|4056489024194
🥤|Coca-Cola Zero Sugar||0.2|0|0|0|part|250|1|Coca Cola|5000112552232
🥛|Kéfir fruits rouges||56|3.3|8.4|1.3|part|250|1|Beautiful Immunity|5060337222624
🧃|Boisson aux fruits CITRON-CITRON VERT||55|0.5|13|0.5|||1|Pago|9002515601070
🥤|Joker le fruit osp pet||42|0.6|8.7|0|||1|Joker|3123349014709
🥤|Pepsi||18|0|4.6|0|part|330|1|Pepsi|3168930159711
🥤|Boisson végétale au lit de riz et coco 1l||51|0.5|10|1.2|||1|U|3256228103390
🍫|Soja chocolat||55|3.4|6|1.8|part|200|1|Sojasun|3273220080382
🥤|Pac||274|0.1|68|0.1|||1|Distillerie A. Blachère|3365340000057
🥤|Cola||37.7|0.5|9.4|0.5|||1|Breizh Cola|3484702000006
🥤|Amande||24|0.5|3|1.1|||1|Carrefour|3560071182137
🥤|Crema con « aceto balsamico di modena I.G.P » all’ arancia||268|1.1|62.5|0|||1|Italiamo|4056489441007
☕|Starbucks cappuccino cafe frais||70|2.8|9|2.3|part|220|1|Starbucks|4100290056551
🥤|Organic Oat Drink||49|0.5|6.3|2.3|||1|Rude Health|5060120281975
🥤|Sprite Lemon-Lime Low Sugar||19.1|0|4.5|0|part|330|1|Sprite|5449000014535
🥤|Puleva omega 3 nueces||50|2.8|4.4|2.3|||1|LACTALIS PULEVA S.L.U.|8411700011302
💧|MAISON PERRIER CHIC Boisson Gazeuse Sans Alcool Lemonjito 25cl||8|0|1.9|0|part|250|1|Maison Perrier|8445291045941
🥤|Blackcurrant Flavored Drink with Nata de Coco||50|0|12|0|part|320|1|Mogu Mogu|8850389115367
🥤|Bulles de fruit citron touche de menthe||22|0.5|4.9|0.5|||1|Badoit|3068320118444
🥤|Bulles de fruits||19|0.5|4|0.5|part|330|1|Badoit|3068320132204
🧃|Jus joker multifruit||47|0|11|0|||1|Boss|3123349014556
🧃|Jus Frais oranges pressées sans pulpe||41|0.8|9.3|0|part|150|1|Tropicana|3168930156376
🥤|Riz amande||58|0.6|9.8|1.8|||1|Bjorg|3229820795492
🥤|Pj orange sans pulpe pet 1l||39.6|0.7|9.2|0|part|150|1|Paquito|3250390001287
🧃|Jus multifruits à base de concentrés et de purées||44.4|0.1|11|0|part|150|1|Paquito|3250390866411
🥤|Boisson à base de noix de coco||18|0.6|0.8|1.4|part|50|1|Evernat|3396411235627
🧃|100% pur jus multifruits||48|0|11|0.5|||1|CMI (Carrefour Marchandises Internationales)|3560070275328
🧃|Jus de pomme 100% non filtré||44|0.5|10|0.5|part|150|1|C'est qui le patron ?!|3700490809448
🧃|Jus de clémentine||47|0.5|10.4|0.1|||1|Solevita|4056489249627
🧃|Innocent jus de pomme 900ml||41|0.1|10|0|part|150|1|Innocent|5038862164504
🥤|Mangue Citron||3|0|0|0|part|355|1|Cels|6430056289892
💧|S.PELLEGRINO eau minéral naturelle gazeuse 1L verre consigné||0|0|0|0|part|1000|1|Nestle|8002270015809
🥤|Fraise et Nata de coco||52|0|12|0|||1|Mogu mogu (Sappé)|8850389111239
🥤|Redbull Juneberry||45|0|11|0|part|250|1|Red bull|9002490263195
🥤|Destination Kyoto||42|0|9.8|0|||1|Pago|9002515602855
🥤|Sirop de fraise||33|0|8.2|0|||1|Plein sud|20020415
💧|Eau minérale pétillante Citron||0|0|0|0|||1|Fou D'O|2006050061273
🥤|Fruit shoot||22|0|5.2|0|part|200|1|TeisseireFruit Shoot|3092718605971
🧃|Jus de fruit ACE||36|0.5|7.8|0|||1|JOKER|3123349016079
🥤|Dr Pepper||17|0|4.3|0|||1|DR PEPPER|3124480197368
🍵|Lipton Ice Tea saveur framboise 1,25 L||20|0|4.6|0|part|250|1|Lipton|3168930170938
🥛|Lait de coco fluide bio||171|1.2|1|18|||1|Bjorg|3229820798868
🥤|Pj clementine pet 1l||41.2|0.3|10|0|part|150|1|Paquito|3250391138654
🥤|Boisson végétale au riz BIO 1L||53|0.3|7.5|0.6|part|200|1|Intermarché|3250391887439
🍹|Nectar de pommes - Doux - Bio||35|0.5|8.8|0|||1|Pressade|3254691586115
🥤|Le Bio Pomme||37|0|8.4|0|part|200|1|Pressade|3254691592116
🥤|Boisson épeautre sans sucres ajoutés brique 1 litre||59|0.5|11|1.3|part|200|1|U|3256229032880
🧃|100% pur jus tomate||12|0.6|2.7|0.1|part|200|1|Carrefour|3560070479900
🥤|Boisson coco||21|0.5|2.4|0.9|||1|Marque Repere|3564706535800
🥤|Ginger Beer||15|0|3.7|0|||1|Biogroupe|3760192492614
🍺|Perlembourg Panaché||21|0.5|4.7|0.5|part|250|1|Lidl|4056489970569
🥤|As de Pink||46.7|0.2|10.7|0|part|150|1|Innocent|5038862438728
🥤|Soya Wholebean Unsweetened Drink U.H.T.||33|3.3|0|1.8|||1|Alpro|5411188079996
🍵|Black ice tea peach hibiscus||19|0|4.4|0|||1|FuzeTea|5449000236630
🥤|Refresco Simon Life Mandarina 1 '5L||20|0.1|4.8|0|||1|J. GARCIA CARRION S.A.|8410261641423
🧃|Clémentine de Méditerranée Pur Jus||47.3|0.7|10.7|0.1|part|150|1|Tropicana|1210002002332
🥤|Tourtel 27.5 cl Tourtel Twist Ananas Citron 0.0 DEGRE ALCOOL||29|0.2|7.1|0|||1|Tourtel|3080216054797
🧃|Jus à base de jus et purées concentrés.||46|0|10.4|0|part|150|1|Joker|3123340008264
🥤|Pet 1.5l pomm schweppes||23|0|5.6|0|||1|Schweppes|3124480170088
🥤|Tropicana Multivitamines||45|0|11|0|part|150|1|Tropicana|3168930156680
🥤|Candy'Up goût Fraise||57|3|10|0.6|part|200|1|Candia|3176571744012
🧃|Jus de Carotte Bio||26|0.5|6.5|0.5|||1|Bjorg|3229820108605
🥤|Pj orange sans pulpe brique 2l||41.6|0.7|9.7|0|part|150|1|Paquito|3250390769811
🥤|Tropicana Raisin 1 L||63|0.1|15|0|part|150|1|Tropicana|3502110005069
🥤|Tropicana Pomme origine France 1 L||47|0.1|11|0|part|150|1|Tropicana|3502110005663
🥤|Vache à boire Mangue||70|2.9|12|1.2|part|250|1|Michel et Augustin|3760122960848
🍵|Kombucha Energy Gingembre||11|0|2.5|0|||1|Ucha|3760192493284
🍫|Tasty Chocolate Food in A Bottle||100|7|7|4.5|part|500|1|Tasty|4056489920007
🥤|Coca-Cola Original Taste||42|0|10.6|0|part|330|1|Coca-Cola Europacific Partners Services Bulgaria EOOD|5000112545326
🧃|Jus pressé Orange sanguine, grenade, orange, citron vert||43|0.6|10|0|||1|Innocent|5038862432269
🥤|Fanta tropical exotic||53|0|13.2|0|part|250|1|Fanta|5449000083142
🥤|Tea Lemon Lemongrass||19|0|4.4|0|part|250|1|Coca-Cola|5449000235947
🥛|Kefir||45|3.7|3.9|1.6|||1|Luxlait|5450168551701
🥤|Valencia pomme 1l||48|0.4|10.9|0|||1|Valencia|6111251750744
🍵|SANPELLEGRINO MOMENTI Thé Blanc Pêche 33cl||11|0.1|2.4|0|part|330|1|San Pellegrino|8002270866814
💧|Eau de source de Montagne (Source Roche des Écrins)||0|0|0|0|||1|Aldi|2006050059706
🥤|Indian Tonic||25|0|5.8|0|||1|Schweppes|3124480164193
🥤|Pet 1,5l oasis ice yea peche||19|0|4.5|0|||1|Oasis|3124480195388
🍵|Ice tea saveur framboise||20|0|4.6|0|part|330|1|Lipton|3168930159988
🧃|Pur jus de pomme 1l||46|0.5|10|0.5|part|200|1|U|3256220023931
🥛|Lait de coco 400ml||171|0.9|2.6|17|||1|U|3256226107482
🥛|Boisson à l'avoine nature||46|0.5|8|1.2|||1|La Vie Claire|3266191090047
🥤|Sirop de Fraise||328|0|81|0|part|10|1|Moulin de Valdonne|3272030009231
🥤|Sirop recette provençale||334|0|82|0|||1|Moulin de Valdonne|3272036008375
💧|Eau de source Les Chesnaux||1|0|0|0|||1|Intermarché|3410280078397
🥤|Pepsi Zéro sucres 2 L maxi format||0.4|0|0|0|part|250|1|Diet pepsi|3502110008039
🥤|Boisson riz nature bio village||45|0.5|8.7|0.8|||1|Bio Village|3564707184281
🥤|Energy crazy tiger||20|0.5|4.4|0|||1|Crazy Tiger|3760205590009
🥤|Yass Citron & Citron Vert||18|0|3.3|0|part|330|1|Yass|3760269851184
🥤|OAT Avoine drink natural||48|0|8.4|1.3|part|200|1|Lima|5411788041157
🥛|Lait Fairebel||47|3.3|5|1.6|||1|FAIREBEL|5425027280016
🥤|boisson citron vert 1.5L sprite btl||13|0|3.1|0|part|250|1|Sprite|5449000012203
🥤|Pet 1.25l tropico orig or. ana||30|0|7.2|0|||1|Tropico|5449000321060
🥤|White Édition - Coco Acaï||45|0|11|0|||1|Red Bull|9002490246624
🧃|Pur jus de pomme troubleBio||44|0.2|10.3|0.2|part|150|1|Solevita|20713683
🧃|Pur jus d'orange||39|0.6|9.2|0|part|200|1|Solevita|20713690
💧|Badoit 0,5L PET EW||0|0|0|0|part|250|1|Badoit|3068320011820
🥤|Tourtel twist||31|0.2|7.4|0|||1|TOURTEL|3080216054834
🥤|Teisseire cassis||339|0|83|0|||1|Teisseire|3092718637309
🥤|Candy'Up Goût Vanille||57|3|10|0.6|part|200|1|Candia|3176571744067
🥤|Boisson riz et coco BIO 1L||70.9|0.6|11|2.5|part|200|1|Regain|3250392653361
🥤|Sirop de Citron vert||304|0|76|0|||1|Moulin de Valdonne|3272030030235
🧃|Jus de tomate||17|1|3|0.2|||1|Granini|3503780004215
🧃|JUS D'ORANGE avec pulpe 100% pur jus||40|0.7|9|0|||1|Carrefour Bio|3560071252526
🥤|Soja vanille Bio||61|3.7|6.8|2|part|200|1|Auchan|3596710307579
🥤|Amande Bio||62|1.7|4.7|3.8|part|200|1|Auchan|3596710411177
🍵|Kyo Kombucha Citron Gimgembre||12|0|2.7|0|part|750|1|Kyo|3760269851139
🥤|Ginger||33|0.5|7.1|0.5|part|150|1|Rio d'oro|4068262077396
🥛|Coconut & almond Milk||24|0.3|2.5|1.3|||1|Alpro|5411188118732
🥤|Coca cola zero cherry||0|0|0|0|part|250|1|Coca-Cola-light|5449000195340
🥤|Coca cola||42|0|10.6|0|part|150|1|Coca-Cola Company|54491014
🥤|Lalla Khedidja||0|0|0|0|part|1000|1|Cevital|6130234001161
🥛|Lait Avoine complete||56|0.9|9.7|1.2|||1|Isola Bio|8023678730873
💧|VITTEL 100% NATUREL eau aromatisée Citron Citron vert 50cl||7|0|1.6|0|part|250|1|Vittel|8445290172846
💧|MAISON PERRIER FOREVER Boisson Pétillante Aromatisée Citron Vert 50cl||0|0|0|0|part|250|1|Maison Perrier|8445291038127
🥛|crème de Coco||249|2.7|3.4|25|part|200|1|Ayam|8886009900013
🍹|Spritz||36|0|8.1|0|||1|Venezzio|3012993070554
🍺|Bière blanche 1664||45|0.5|3.3|0.1|||1|1664|3080216051529
🍺|1664 blanc bière blanche sans alcool||29|0.4|6.7|0|part|250|1|1664|3080216058597
🥤|Sirop de grenadine||331.2|0|77.9|0|part|15.4|1|Teisseire|3092718637187
🥤|Cassis Sirup / Sirop de cassis||324|0|78.9|0|||1|La Maison GUIOT|3265261606676
🧃|100% pur jus orange avec pulpe||38|0.7|8.7|0|part|200|1|Carrefour|3560070717712
🥛|Crème de coco||201|2.5|1.9|20|||1|Carrefour|3560071253264
🧃|100% pur jus Orange||39|0.5|9.1|0.5|||1|Bio Village|3564707079884
🧃|Pur jus orange Brésil||42|0.7|9.4|0.1|part|200|1|Grand frais|3580283512201
🍹|Mojito cocktail sans alcool||36|0.1|8.3|0|||1|Andros|3608580788362
🥤|Danao orange banane fraise||41|0.8|8.8|0.1|||1|Danao|3661505086578
🥛|Lait de coco 15 % 400 ml||165|2|5|15|||1|La maison du coco|3760200010014
🥤|Ananas Coco Passion||34|0|8.5|0|||1|Cidou|3760225494806
🥤|Baileys - Original Irish Cream||327|3|25|13|part|30|1|Baileys|5011013100156
🥤|Sirop fleur d||17|0|4.3|0|part|35|1|Belvoir|5022019010202
🧃|Jus pressé ananas, fraise & pomme||47|0.9|11|0|||1|Innocent|5038862003452
🥤|Schweppes Orange Passion||17|0|4.1|0|part|330|1|SCHWEPPES|5410221309823
🥤|Sprite slim 25cl||47|0|11.8|0|||1|Sprite|5449000000729
🍹|Nectar orange 0%||25|0.9|4.9|0.1|part|1000|1|Valencia|6111251750751
🥤|Barista Edition Coconut Flavour||38|0.5|5.2|1.6|||1|Oatly|7394376624032
🍵|Ice Tea culte Citron||28|0|7|0.5|part|250|1|Migros|7616800204086
💧|SAN PELLEGRINO CIAO boisson gazeuse aromatisée Pêche 4x33cl||2|0|0.3|0|part|330|1|Ciao|8002270416965
💧|SAN PELLEGRINO CIAO boisson gazeuse aromatisée Citron 4x33cl||2|0|0.2|0|part|330|1|Ciao|8002270426971
🥤|Cocacola mini zero sugar||0|0|0|0|part|150|1|Coke ZERO|90357473
💧|Bulles de Fruits par Badoit (Pamplemousse touche de Citron)||21|0.5|4.9|0.5|part|330|1|Danone|3068320132280
💧|Eau à l'arôme naturel de citron||1|0|0|0|part|200|1|Carrefour|3245411377816
🥤|Saveur fraise||1|0|0|0|part|200|1|Carrefour|3245412354724
💧|Eau minérale d'Aix les Bains||0|0|0|0|part|1000|1|Aix|3250390006657
🧃|Pj multifruit brique 2l||44.8|0.2|11|0|part|150|1|Paquito|3250391122080
🥛|Boisson amande intense bio 1L||66.7|1.5|4.6|4.5|part|200|1|Regain|3250392615246
🥛|Boisson amande 1l||24|0.5|3|1.1|||1|U|3256226681098
🥤|Boission au Soja||54|3.4|5.9|1.9|||1|SOY|3259010500032
🥛|Lait de Coco fluide||171|2|2.6|17|||1|Jardin biologique|3456300015416
🧃|100% pur jus jus de pomme||41|0.5|10|0.5|part|200|1|Carrefour|3560070797493
💧|Eau minérale source prince noir||0|0|0|0|||1|Carrefour|3560071256098
🍋|Citronnade||24|0|5.5|0|part|150|1|Andros|3608580003113
🥤|Capri Sonne, Monster Alarm, Mehrfrucht||37|0.5|8.1|0.5|part|200|1|Capri-Sun|4000177171912
🧃|Pomme trouble pur jus||44|0|10.5|0|part|200|1|Solevita|4056489105138
🧃|Ananas pur jus||50|0.4|11.5|0|||1|Solevita|4056489450672
🥤|Sirop grenadine zéro sucres||8|0.5|0.9|0.5|||1|Lidl|4056489841234
🍹|Super smoothie energy||53|1.5|11|0|||1|Innocent|5038862239677
🥤|Ultra Strawberry Dreams||2|0|0.8|0|part|500|1|Monster|5056784900635
🥤|Coca Cola sans sucre sans caféine||0.3|0|0|0|part|200|1|Coca Cola|5449000261748
🥛|Linea 0% - Lait||32|3.1|0|0|part|58|1|Linea|6111242100800
🥛|Lait amandes||26.5|0.8|0|2.5|||1|Isola Bio|8023678732402
🥤|Vive Soy De Pascual Bebida De Almendra||26|0.5|3.2|1.2|part|1000|1|CALIDAD PASCUAL S.A.|8410128169916
🥤|Saguaro saveur citron sans sucre||1|0|0|0|||1|Saguaro|20092870
🧃|Pur Jus 4 agrumes||44|0.7|9|0|part|250|1|Solevita|20221478
🍺|1664 6x25cl vr 1664 0.0 0.0 degre alcool||15|0.3|3.4|0|part|250|1|1664|3080216055442
🥤|Desperados||59|0|6.3|0|||1|Desperados|3119780250110
🥤|Joker ananas||49|0|11|0|part|150|1|Boss|3123349014822
🥤|Mon premier cacolac format familial 1l||61|3.5|7.5|1.8|part|200|1|Cacolac|3181550000522
💧|Eau minérale naturelle||0|0|0|0|part|1000|1|Wattwiller|3448781300006
🥤|Intensément pétillante saveur citron||2|0|0|0|||1|Carrefour|3560071453275
🧃|Jus d'orange pour jus||45|0.6|9.7|0.5|part|200|1|Marque Repere|3564700002841
🥤|Boisson vegetable avoine||39|1|5.2|1.4|||1|Grand frais|3580288090025
🥛|Lait de coco semi-épais||240|2|2.9|24|||1|Auchan|3596710514830
🥤|JOMO Pêche hibiscus||17|0.1|4|0|||1|Jomo|3701260600036
🥤|Boisson vegetale soja||40|3.8|2.3|1.7|||1|Biocoop|3760121219954
🥤|Coca Cola 33cl||42|0|10.6|0|part|330|1|Coca-Cola|5000112638769
🥤|Ginger Cordial||17|0|4.5|0|part|25|1|Ginger Cordial|5022019090204
🥤|Ultra Rosá||3|0|1.4|0|part|500|1|Monster|5060947541184
🥤|Gimber N°1 Original - Concentré de gingembre biologique||141|0.4|34.5|0.2|part|30|1|Gimber|5430001598032
🥤|Aquarius Orange||19|0|4.5|0|part|250|1|COCA-COLA SERVICES SA/NV|5449000133847
🧃|Jus de citron de Sicile||27|0.4|2|0|||1|Siracuse|8009490001742
🍵|Red bull the summer edition agrume||46|0|11|0|||1|Red Bull|9002490290276
🧃|PUR JUS MULTIFRUITS 100% Pressés||44|0.3|10.1|0|part|150|1|Solevita|20369866
🥤|Tourtel 6X27,5CL TOURTEL TW CITRON 0.0 DEGRE ALCOOL||27|0.5|6.4|0|||1|Tourtel|3080216055336
🥤|Grimbergen 25 cl Grimbergen 0,0% 0.0 DEGRE ALCOOL||27|0.3|5.9|0|||1|0%|3080216056036
🥤|Sirop Zero Sucres Fraise||0.5|0|0.2|0|||1|Teisseire|3092718638054
🧃|Jus de pruneaux||80|0.6|19|0|||1|Bjorg|3229820105260
🥤|Sirop Zéro saveur Grenadine 75cl||14.5|0.5|0.9|0.5|part|10|1|Paquito|3250390953616
🥛|Boisson soja chocolat BIO 1l||65.2|3.2|8.6|2|part|200|1|Regain|3250391318414
🥤|Boisson végétale saveur noisette 1L||29|0.5|3.1|1.7|part|200|1|U|3256226681272
🥤|Boisson végétale Amande grillée sans sucre 1 litre||13|0.5|0.5|1.1|||1|U|3256226771874
🥛|Amandina, Lait d'Amande Bio||61.5|1.6|4.3|4.1|||1|PERL'AMANDE AMANDINA|3267110000024
🧃|Pur jus citron vert||40|0.5|7|1|||1|Jardin bio'|3478820088879
🥤|Tropicana réveil fruité 1 L||51|0.6|11|0|part|150|1|Tropicana|3502110003652
🧃|100% pur jus orange sans pulpe||39|0.5|9.4|0|part|200|1|Carrefour|3560070167470
🧃|Jus de Carotte||27|0.5|6|0|||1|Carrefour|3560071083663
🧃|JUS DE GRENADE 100% pur jus||48|0|12|0|part|200|1|Carrefour Bio|3560071418205
🧃|100% pur jus POMME||42|0.5|10|0.5|part|150|1|Auchan|3596710178780
🧃|Boisson aux fruits Doux California||34|0|8|0|part|200|1|Sunny Delight|3661138600585
🥤|Yass Soda Cherie Cherry Coca||18|0|3.2|0|part|330|1|Yass Soda|3760269851047
🧃|Pur jus pomme||45|0.5|10|0.5|||1|Aldi|4068262028237
🧃|Jus pomme & framboise||42.7|0.2|10|0|part|150|1|Innocent|5038862165501
🥤|Monster Lando Norris 🏆||9|0.7|0.7|0|part|500|1|Monster Energy|5056784906880
🥤|Organic Coconut Drink||58|0.5|10.4|1.2|||1|RUDE HEALTH|5060120282347
🍵|Ice tea peach||20|0|4.6|0|||1|Lipton|5201156030223
🍫|Almond dark chocolate drink||47|0.8|7.6|1.3|part|250|1|Alpro|5411188114666
🥤|Fanta zero orange||3|0|0.4|0|part|330|1|Fanta|5449000235367
🥤|Juper orange 1l||25|0.9|4.9|0.1|||1|Juper|6111251751888
💧|Perrier Agrumes||0|0|0|0|||1|Perrier|7613033125782
🥤|Frutti Rossi Zero||17|0.1|3.8|0|||1|San Benedetto|8001620015643
🥤|Boisson concentrée Avoine||52|0.9|8.2|1.6|||1|The Bridge|8019428000341
🥤|Riz Coco||60|0.5|13|0.8|part|200|1|Isola Bio|8023678162322
💧|VITTEL fruité eau aromatisée fraise framboise 1L||18|0|4.3|0|part|250|1|Fruite|8445291598676
💧|VITTEL fruité eau aromatisée pêche abricot 1L||19|0|4.2|0|part|250|1|Fruite|8445291599109
🥤|Pet 1l joker le fruit pomme||45|0|10|0|||1|Boss|3123349014761
🥤|Noisette||69|1|5.5|4.5|||1|Bjorg|3229820805894
🥤|Orangina rouge||19|0.1|4.4|0|part|200|1|Orangina|3249760017096
🥤|Sirop de menthe 1L||284|0.5|71|0.5|part|25|1|Paquito|3250390001591
💧|Pj eau de coco brique 1l||14|0.1|2.6|0.1|part|150|1|Paquito|3250393378362
🧃|Pur jus raisin rouge muscaté||69|0.3|16.7|0|part|200|1|U|3256220177948
🍵|Kombucha||16|0|4|0|part|750|1|Kiva|3289196220080
🥤|RIZ saveur AMANDE Sans sucres ajoutés**||55|0|8.5|2|||1|Carrefour|3560071261023
🧃|100 % pur jus d'ananas||46|0.5|10.9|0.5|part|200|1|Marque Repere|3564700265147
🥤|Avoine||49|0.5|7.1|1.8|part|200|1|Auchan|3596710463824
🥤|Multivitamin||20|0|4.8|0|part|200|1|Solevita|4056489687696
🥤|Citronade bio||24|0|5.7|0|||1|Honest|42358664
🥤|Ultra Peachy Keen||3|0|0.7|0|||1|Monster|5061013945363
🥤|Mapata||0|0|0|0|||1|Μαράτα|5202576464308
🍵|Fuzetea thé vert infusé||19|0|4.4|0|||1|Fuze Tea|5449000284433
🥤|Riso nocciola||74|0.8|13|1.9|||1|Isola Bio|8023678162315
🥤|Horchata de chufa original||78|0.6|13|2.5|||1|LACTALIS PULEVA S.L.U.|8411610006290
🥤|Mogu mogu||50|0|12|0|part|320|1|Sappe Public Company Limited|8850389111352
🥛|Leben Lait Fermenté||43|3.4|4.8|1.1|||1|Leben|20293406
💧|Volvic Infusion Bio||25|0.5|2.4|0.5|part|250|1|Volvic|3057640511363
💧|Eau minérale naturelle Evian||0|0|0|0|part|1000|1|Evian|3068320055008
🥤|Tourtel Twist sans sucres Citron||9|0.4|1.8|0|||1|Tourtel|3080216064703
🥤|Teisseire framboise||341|0|84|0|||1|Teisseire|3092718637422
🥤|Teisseire zero||24|0|3.5|0|||1|TEISSEIRE|3092718638207
🍋|Limonade des neiges||31|0|7.8|0|||1|Ogeu|3119070064359
🧃|DÉFENSE - Jus d'orange kiwi banane & orange||37|0.5|8.2|0|part|150|1|Joker|3123349016017
🥤|Zéro sucres* Saveur Grenadine||6|0|0.9|0|part|20|1|Carrefour|3245413758866
🥤|Pressade||38|0|8.9|0|||1|Multifruits le bio|3254691585934
🥤|Pepsi Zéro sucres 50 cl||0.4|0|0|0|part|250|1|Pepsi|3502110000651
🧃|100% pur jus RAISIN||66|0.5|16|0.5|part|200|1|Carrefour Bio|3560070820566
🧃|100% pur jus Multifruits||48|0.5|12|0.5|part|200|1|Bio Village|3564707095334
🥛|Boisson Avoine Bio||43|0.6|7.3|1.2|||1|La Fourche|3760324840986
🥤|Capri Sun Électrolytes||59|0|14|0|part|330|1|CapriSun ELECTROLYTES|4000177037423
🥤|Petit déjeuner||47|0.5|10.4|0.1|part|150|1|LIDL|4056489644910
🧃|Jus d’orange||48|0.5|10|0.5|part|150|1|Aldi|4068262028244
🥤|Tropical||3|0.9|0.9|0.9|||1|Solevita|4335619352698
🍵|Kombucha Mixed berry||2|0|0|0|||1|Nexba|5060770730281
🥤|Lemon||25|0.1|5.7|0|part|33|1|SCHWEPPES|5410221305160
🥤|Fuze tea peach||19|0|4.5|0|||1|Fuze Tea|5449000235770
🥤|Coca-Cola Sans Sucres Sans calories||0.3|0|0|0|||1|Coca-Cola|5449000283870
🥤|Casamançaise||0|0|0|0|part|1000|1|Casamancaise|6046000010810
🍹|Tropico ( cocktail de fruits )||53|0.1|12|0.1|part|200|1|Tropico|6194007891793
🥛|Vanille milkshake||58|7.3|3.8|1.4|||1|Barebells|7340001804881
🥤|Épeautre original||57|0.8|10.5|1.1|||1|Isola Bio|8023678162209
🥤|Bifrutas tropical||21|0.3|4.8|0|||1|CALIDAD PASCUAL S.A.|8410128891169
💧|MAISON PERRIER FOREVER Boisson Pétillante Aromatisée Orange 1L||0|0|0|0|part|250|1|Maison Perrier|8445291038097
🍵|The Red Edition Goût pastèque||45|0|11|0|part|250|1|Red Bull|9002490246594
🍹|Pago Nectarde Mangue🥭 Et Fruits de la Passion||54|0.5|12|0.5|||1|Pago|9002515426222
🥤|Red ACE||39|0.5|9.1|0.5|||1|Pago|9002515600981
🥤|Ocean Spray cranberry Sans Sucres Ajoutés||10|0|1.5|0|part|200|1|Ocean Spray|1200101466593
🥤|Edition limitée pure passion||35|0|8.5|0|part|150|1|Tropicana|1210002002530
💧|VITTEL eau minérale naturelle 33cl||0|0|0|0|part|1000|1|Vittel|3048431001910
🍺|Heineken||42|0|3.2|0|part|330|1|Heineken|3119780259625
🥤|Oasis Fraise Framboise||31|0|7.5|0|part|330|1|Oasis|3124480186607
💧|Eau||0|0|0|0|part|1000|1|Sainte marguerite|3250391008728
🥤|Sirop de citron||265|0|64.5|0|||1|Moulin de Valdonne|3272036007057
🥛|Lait avoine amande||52|1.1|5.6|2.8|||1|Bonneterre|3396411239496
🍋|Limonade artisanale bio||32|0|7.9|0|||1|Lorina|3551720023604
💧|Eau de source de Montagne||0|0|0|0|part|50|1|Marque Repere|3564700371091
🥤|Mystic Dragon||34.8|0|8.7|0|||1|Capri Sun|3760079798310
🥤|Multivitamin||30|0|7.1|0.1|part|200|1|Capri Sun GmbH|4000177032695
🥛|Ayran - Boisson rafraîchissante au yaourt à la façon turque||39|2.1|3|2.1|part|250|1|SuntatBaktat|4040328033096
🧃|Pur jus multifruits||48|0.5|10.8|0.1|part|150|1|Solevita|4056489682882
☕|Caffe latte||69|2.8|8.8|2.3|part|220|1|Starbucks|4100290056490
🥤|Macchiato caramel||61|2.9|9.3|1.3|part|220|1|Starbucks|4100290056520
🍹|Smoothie triple pink||57|0.5|13|0|||1|True Fruits|4260122392049
🥤|Indian Tonic||36|0|9|0|part|200|1|FEVER-TREE|5060108450003
🥤|Gimber Pétillant Gingembre, Citron & Herbes||19|0|4.8|0|part|250|1|Gimber|5430003091630
🥤|Pet 1.25l fanta orange||27|0|6.5|0|||1|Fanta|5449000308054
🥤|Sprite sans sucre||11|0|0|0|||1|Sprite Zero|5449000317698
🥤|Guaraná||30|0|7.3|0|part|330|1|Guaraná Antarctica|5601045300022
🥤|Oshee vitamin water||20|0|4.9|0|part|555|1|Oshee|5908260250522
🥤|Marrakech pomme 1l||46|0.2|11.3|0|||1|Marrakech|6111242923584
🥤|Prolom Voda 1.5 / 1-Tr@.||0|0|0|0|||1|AD PLANINKA|8600169600022
🥤|pet 50 cl Arizona green tea with honey||19|0|5|0|part|500|1|Arizona|0613008730734
🥤|Multivitaminé x5||53|0.3|12.7|0|||1|Solevita|20008086
🍹|Smoothie, Banane, Raisin, Canneberges, Grenade, Açaï||72|0.7|14|0.8|||1|Chef Select|20803896
🧃|100% Pur Jus Oranges pressées sans pulpe||40|0.6|9.1|0.1|part|200|1|Andros|3045320104776
💧|Volvic Juicy Exotique 50cl PET||21|0.5|4.9|0.5|part|250|1|Volvic|3057640422768
💧|Badoit Zest citron vert||1|0|0|0|part|250|1|Badoit|3068320112893
🥤|Ginger beer||39|0.5|7.9|0.5|||1|KASKAD|3119073707840
🥤|Agrum' aux saveurs de 4 agrumes||19|0|4.5|0|part|200|1|Schweppes|3124480183217
🥤|Cacolac Pack de 8 Bouteilles 20 cl||65|3|11|1.2|part|200|1|Cacolac|3181550000225
🥤|Zéro sucre parfum grenadine||7|0.5|0.8|0.5|part|750|1|Fruiss|3217690068617
🥛|Crème de coco légère||184|1.3|5.9|17|||1|Bjorg|3229820799261
🥤|Sirop de Grenadine||309|0|77|0|||1|Eyguebelle|3242611000032
🥤|Boisson Riz Amande||67.4|0.7|11|2.2|part|200|1|Regain|3250392409524
🥤|Pj orange sans pulpe bio brique 1l||45.1|0.6|9.3|0.5|part|150|1|Paquito|3250393446153
🥤|Sirop de Violette||311|0|77|0|||1|Moulin de Valdonne|3272036003042
🥤|Breizh Cola||38|0.5|9.4|0.5|part|330|1|Breizh Cola|3484700007823
🥤|7UP Free saveur citron & citron vert||0.1|0|0|0|part|250|1|7UP|3502110001900
🧃|Jus de Pomme||44|0|11|0|part|200|1|Carrefour|3560070828708
🧃|Pur jus multifruits pet||50|0.5|10|0.5|part|200|1|Marque Repere|3564700644782
🧃|Jus de Citron de Sicile||25|0|2|0|||1|Marque Repere|3564700737194
💧|NESTLE PURE LIFE eau de source 1,5L||0|0|0|0|part|1000|1|Nestle|3700123300014
🥛|Kéfir kokaz||65.2|3.3|7.1|2.6|part|250|1|Le Fromager Des Halles|3701002411104
🥤|JOMO Menthe citron gingembre||16|0|3.7|0|part|350|1|JOMO|3701260600012
🥤|JOMO Passion citron vert||13|0|3.3|0|||1|Jomo|3701260600081
🥤|Vache à Boire Framboise||66|2.8|11|1.2|||1|Michel Et Augustin|3760122960756
🥤|Organic Ginger Turmeric Shot||32|0.5|5.8|0.5|part|150|1|Solevita|4056489181415
💧|Eau st Antonin||0|0|0|0|||1|Saguaro|4056489494485
🥛|Boisson amande sucrée||28|0.6|3.3|1.3|||1|My Vay|4068262075835
🍋|Limonade Bio Fruit De La Passion||25|0|5.5|1|||1|Lemonaid beverages gmbh|42282143
🍹|Smoothie triple yellow||61|0.8|14|0.2|||1|True Fruits|4260122392032
🧃|Pur jus pomme mangue||47.1|0|11|0|part|150|1|Innocent|5038862167505
🍹|Smoothie mangue, fruit de la passion & pomme||51|0|12|0|part|150|1|Innocent|5038862364508
🥤|Top Speed Zero Sugar||3|0|0.8|0|||1|Monster Energy|5060896625379
🥤|Sprite||19|0|4.4|0|part|250|1|Coca-Cola Company|5449000004864
🍵|Thé noir glacé framboise menthe||2|0|0.2|0|part|250|1|FUZE TEA|5449000041951
🥤|Fuze tea||19|0|4.4|0|part|250|1|FUZE TEA|5449000232274
🥤|Boisson orange pasteurisée||43|0|10.7|0|||1|VITA KID'S|6111242923829
🧃|Jus de citron||27|0.4|2|0|||1|Siracuse|8009490000196
🥤|Bebida de almendros sin azúcar||24|0.6|0|2.4|part|200|1|LIQUATS VEGETALS S.A.|8423352800142
💧|MAISON PERRIER CHIC Boisson Gazeuse Sans Alcool Citrus Fizz 25cl||10|0|2.2|0|part|250|1|Maison Perrier|8445291046023
💧|VITTEL fruité eau aromatisée citron mandarine 1L||18|0|4.1|0|part|250|1|Fruite|8445292217422
🥛|Crème de coco allégée||129|1.4|1.7|13|||1|Ayam|9556041610056
🥤|Coral Elephant - 10CM||0|0|0|0|||1|Kirkland Signature|0096619482016
🥤|Red Bull,bois.ener.(caisse bleue),24 X 250ML||44|0|11|0|part|250|1|Red Bull|0611269991000
💧|Volvic Nature 150cl PET||0|0|0|0|part|250|1|Volvic|3057640100178
🥤|Oasis Pomme - Poire||36|0|8.5|0|||1|Oasis|3124480186621
🥛|Paysan Breton - Le Lait Ribot||58|3.3|4|3.2|||1|Paysan Breton|3218930167008
🥤|Pj orange avec pulpe pet 1l||33.2|0.2|8.1|0|part|150|1|Paquito|3250391334605
🥤|Vinaigre balsamique de Modène||70|0|17|0.5|||1|Itinéraire des saveurs|3250391593422
🧃|Jus à base de concentré de pomme 1l||45|0.5|10|0.5|part|200|1|U|3256223028377
🍺|Biere blonde sans alcool||24|0.1|5.4|0.5|||1|LA GOUDALE|3261570007883
🥤|Sirop de pamplemousse rose||288|0|70.7|0|||1|La maison guiot|3265266075484
🥤|CAROLA Rouge Fortement Pétillante PET 1,25L||0|0|0|0|part|1000|1|Carola|3268650004053
🥤|Chanvre nature||22|0.5|0|2.2|||1|Soon|3273221110392
🥤|Boisson citron gingembre||28|0|6.9|0|||1|Jardin Bio Etic|3289196040640
🥛|Lait Demi-Ecrémé - Stérilisé UHT||47|3.3|4.8|1.6|||1|E.Leclerc|3450970102124
🥤|Sirop de menthe||284|0|71|0|||1|Carrefour Bio|3560070491476
🧃|100% pur jus PAMPLEMOUSSE ROSE||35|0.7|7.6|0.5|part|200|1|Carrefour Bio|3560070823277
🥛|Lait des campagnes du centre de la France||47|3.3|4.8|1.6|||1|Carrefour|3560071013455
🧃|Jafaden - Pur jus d'orange pulpe pet||39|0.5|11|0|part|200|1|Marque Repere|3564700410837
🧃|100% pur jus multifruits||40|0.5|10|0.5|part|200|1|Marque Repere|3564700843802
🧃|Pur jus de citron vert||27|0|1|0.5|||1|Bio Village|3564707146593
🍫|Soja chocolat biologique||69|3.5|8.6|2|part|200|1|Auchan|3596710307562
🧃|Jus de citron||27|0.4|2|0.5|||1|Auchan Bio|3596710440948
🥤|Boisson à La Cranberry||40|0|10|0|part|1000|1|Andros|3608580003564
🍵|Kombucha||11|0|2.5|0|part|350|1|Ucha|3760192494137
🥤|Capri sun AG||17.9|0|4.2|0|part|330|1|Capri-Sun|4000177037324
🥤|Soja Drink Calcium||30|3|1.7|1.6|||1|Alnatura|4104420095021
🥛|Coconut Milk||136|0|3.3|13.6|||1|Grace|5035139210216
🍹|Super smoothie||54|0.5|13|0.5|part|150|1|Innocent|5038862234214
🥤|Énergie||17|0|4.1|0|part|250|1|The Coca-Cola Company|54023857
🍺|Leffe Blonde 🍺||58|0.4|5.4|0|part|330|1|Leffe|5410228142218
🥤|Oat avoine drink omega-3||50|0.4|8.9|1.4|||1|Lima|5411788049023
🥤|Poms||41|0|10.8|0|||1|COCA-COLA|5449000036964
🥤|Powerade Zero Sugar||1|0|0|0|part|500|1|Powerade|5449000158987
🥤|Coca-Cola Zéro sucres Zéro calories||0.3|0|0|0|||1|Coca-Cola|5449000275448
🍹|Anti-Ox Nectar Red Grapes||55.2|1|12.8|0|part|1000|1|VALENCIA ESSENTIEL|6111251751338
🥤|Bio Oat Barista||61|0.8|8.2|2.6|||1|The Bridge|8019428000365
🥛|Lait d'amande Barista||18|0.6|0.5|1.5|||1|The Bridge|8019428007678
🥤|Avena||51|1|9|1|||1|Isola Bio|8023678263104
🥤|Disfruta TROPICAL Fruit's imp||26|0|6|0.1|||1|Juver|8410707000227
🥤|Arizona Original Green Tea and Honey||19|0|5|0|||1|Arizona|0613008743888
🧃|Jus orange sans pulpe||40|0.6|9.1|0.1|||1|Andros|3045320104141
🍺|Grimbergen 25 cl Grimbergen Double Ambrèe 6.5 DEGRE ALCOOL||57|0.5|4.4|0.1|||1|GRIMBERGEN|3080216049618
🥤|Tourtel 27.5 cl Tourtel Twist Cerise 0.0 DEGRE ALCOOL||31|0.2|7.3|0|part|10|1|Tourtel|3080216050225
🥤|Desperados Virgin-0,0%||29|0.5|7|0.6|||1|Desperados|3119783021502
🧃|Jus de grenade||45.8|0|11.4|0|||1|Gayelord Hauser|3229820181646
🥤|Abc orange sans pulpe brique 1l||41.7|0.8|9.4|0.1|part|200|1|Paquito|3250390576624
🧃|Jus à base de concentré d'ananas 1l||49|0.5|11|0.5|part|200|1|U|3256223028346
🍹|Piña colada||62|0|13|0.9|||1|Caraïbos|3287121175405
🧃|Tomate de Marmande Jus de tomate salé à 3g/L||17|0.9|3.4|0|||1|Carrefour|3560070788644
🥤|Cranberry||41|0.5|9.8|0|part|200|1|Carrefour Bio|3560070794744
🍋|Limonade à l'arôme naturel de citron||0|0|0|0|||1|Carrefour|3560070824441
🧃|Spécialité au Jus de Citron||26|0|2|0|part|5|1|Carrefour|3560071102944
🥤|La pétillante Citron||0|0.5|0.5|0.5|part|200|1|Marque Repere|3564700631072
🍋|Limonade zéro||9.5|0.5|0.5|0.5|part|187|1|Marque Repere|3564700716519
🧃|Pur Jus Multifruits||49|0.3|11.5|0.1|part|200|1|Grand Frais|3580283512218
🥤|Boisson coco sans sucres bio||20|0.5|0.5|1.8|part|200|1|Auchan|3596710523085
🧃|Oranges pressées 100% pur jus||41|0.6|9.1|0.1|part|150|1|Andros|3608580844136
🥤|Boisson à l'amande||27|0.8|0|2.5|||1|Naturalia|3700036908741
🥛|Kéfir||59|3.5|4.6|2.9|part|250|1|Kokaz|3701002408395
🧃|Pur Jus de Pomme Naturel 1L Cœur de Pom'||45|0.5|11|0.5|||1|Cœur de pom'|3760195900000
🥤|Boisson végétale bio avoine & spiruline||50|0.8|8.4|1.4|||1|Hoope|3760286460307
🧃|Pur jus de pommes Transition - conversion biologique||44|0.5|11|0.5|||1|Transition|3770014111449
🥛|Boisson avoine||37|0.4|5.6|1.2|part|200|1|Vemondo|4056489041320
💧|Eau pétillante citron||0|0|0|0|||1|Saskia|4056489305194
🧃|Innocent jus d'orange avec pulpe 1.5L||39|0.8|8.3|0|part|150|1|Innocent|5038862133838
🥛|Coconut Milk||151|0.9|3.2|15|||1|TESCO|5054269746884
🥤|Ultra Fantasy Ruby Red||3|0|0.9|0|||1|Monster Energy|5056784908075
🥤|Organic Almond Drink||56|0.5|10|1.5|||1|Rude health|5060120282019
🥤|Citron frappé||19|0|4.5|0|part|330|1|COCA-COLA SERVICES SA/NV|5449000006004
🥤|Diet Coke (made In GB)||0.3|0|0|0|part|330|1|Coca-Cola|5449000053879
🧃|Minute Maid Multifruit||37|0.3|8|0|||1|Minute Maid|5449000295989
💧|Eau Minérale Pétillante||0|0|0|0|part|1000|1|San Benedetto|80007838
🥤|Succoso fruttamix||18.5|0.2|3.6|0|part|200|1|San Benedetto|8001620015636
🥤|Mineral||0|0|0|0|||1|Nestle|8002270516597
🍵|Thè al limone||24|0|5.8|0|part|250|1|San Benedetto|80165484
🥤|Céréales Noisettes||76|1|11|3|||1|Isola Bio|8023678427223
🥤|Nature Coconut U.H.T.||34|0.2|2|2.7|||1|Ecomil|8428532192758
💧|MAISON PERRIER & JUICE Boisson Gazeuse Ananas Mangue 25cl||13|0|3|0|part|250|1|Maison Perrier|8445291135925
🥤|Zumo de manzana||53|0.3|12.6|0.2|part|250|1|MERCADONA|8480000399229
🍹|Sir James Mojito mocktail||39|0|9.4|0|part|250|1|Sir. James 101|8717953274755
🥤|Powerade montain blast zero||1|1|0|0|||1|Cocacola|90370175
🥤|Pure douceur||40|0|9.7|0|part|150|1|Tropicana|1210002002561
🧃|Baies Sauvages Pur Jus Pressé||47|0.2|10.6|0.1|||1|Solevita|20112813
🍹|Smoothie Mangue-nifique||56|0.6|12.3|0.1|part|150|1|Solevita|20208639
🥤|Soia drink vanilla||57|3.6|5.9|1.9|part|250|1|Milbona|20451530
🥤|Solevita||44|0.7|9|0.2|part|200|1|Solevita|20759605
🍷|Maille Vinaigre de Vin Blanc aromatisé Noix 50cl||23|0.5|0.6|0.5|||1|Maille|3036810230341
🍋|Juicy Citronnade - Eau minérale naturelle||40|0.5|4.9|0.3|part|250|1|Volvic|3057640430343
🥤|Pet 1.5l schweppes lemon||25|0.1|5.7|0|part|200|1|Schweppes|3124480183927
🍋|Citronnade - Citron - Framboise||21|0|4.9|0|||1|Pulco|3124480195227
🥤|Tropicana Pure premium réveil fruité 1,1 L||49|0.5|11|0|part|150|1|Tropicana|3168930157854
🍵|Citron-citron vert Ice tea||13|0|3.1|0|part|250|1|Lipton|3168930170600
🥛|Lait d'Amande Chocolat||59|0.8|9.2|1.9|part|200|1|Bjorg|3229820793924
🥛|Lait épeautre sans sucres||28|0.5|5.5|0.7|||1|Bjorg|3229820802077
🍋|Limonade zero*||0|0|0|0|||1|Carrefour|3245411441920
🥤|Pj tomate france pet 1l||15.2|0.8|3|0|part|150|1|Paquito|3250390003656
🍋|Look Limonade Bouteille 1.5L||17.6|0|4.4|0|part|150|1|Look|3250390006312
💧|Eau de source||0|0|0|0|part|1000|1|Ondine|3250390193203
🥤|Abc ananas brique 1l||44|0|11|0|part|150|1|Paquito|3250390576648
🥤|Pj ananas pet 1l||45.6|0.4|11|0|part|150|1|Paquito|3250391138715
🥤|Concentré Citron BIO bt verre 70cl||4.4|0|1.1|0|||1|Paquito|3250393110023
🧃|Pur jus pomme bio brique 1l||46|0.5|10|0.5|||1|U|3256222010106
🧃|Pur jus d'orange sans pulpe pet 1,5L||40|0.7|8.7|0.5|part|150|1|U|3256224059066
🥤|Boisson végétale au soja calcium 1l||38|3.2|2.8|1.4|||1|U|3256226759155
🥤|Boisson pomme/courgette/citron/gingembre brique 1L||34|0.9|6.8|0.5|||1|U|3256228435989
🥤|Soja 40g Proteines||50|5.4|0.2|3|||1|Sojade|3273221115359
🥛|Lait d'amandes sans sucres||25|0.7|1.7|1.7|||1|MONOPRIX|3350033462915
🥛|Le Lait Fermenté extra doux||37|3.1|4.9|0.5|part|200|1|Paysan Breton|3412290001372
🧃|Tropicana Bio Jus de fruit pressé pomme 75 cl||48|0.1|10.8|0|part|200|1|Tropicana|3502110010780
🍵|Lipton Thé vert glacé saveur citron vert menthe||10|0|2.3|0|part|250|1|Lipton|3502110010810
🍫|Candy'Up Goût Chocolat allégé||49|3.2|7|0.8|part|200|1|Candia|3533631722289
🧃|Jus de Pomme||44|0|11|0|part|200|1|Carrefour Bio|3560071190149
🧃|Jus de pomme||45|0.5|11|0.5|||1|Marque Repere|3564700002872
🧃|Jus d'orange sans pulpe||43|0.6|9.7|0.5|part|200|1|Marque Repere|3564700378601
🥛|Boisson amande sans sucres ajoutés||13|0.5|0.5|1.1|part|200|1|Auchan|3596710481118
🥤|Multi vitaminés 9 fruits||51|0.6|11|0.2|||1|Andros|3608580113591
🥛|Boisson au Soja||35|3.2|1.7|1.5|||1|ALEVIA DÉLICE VEGETAL|3701002406841
🍵|Kombucha citron vert & gingembre||18|0.5|4.6|0.5|||1|Voelkel|4015533050688
🧃|Ananas Passion Pur Jus||43|0|10.3|0|||1|Solevita|4056489450665
🥤|Hit Lean & Green Apple + Elderflower + Maté Tea + L-Carnitine||7|0.5|1.4|0.5|part|500|1|VIT-HIT|5034033000220
🥤|Coconut water||15|0|3.6|0|||1|Grace|5035139217888
🥤|Monster Energy Ultra zéro||2|0|0.9|0|part|500|1|Monster|5060337500708
🥤|Tropicana Réveil fruité format familial 1,5 L||51|0.6|11|0|part|150|1|Tropicana|5410188013085
🍺|Blonde||58|0.4|5.4|0|||1|Leffe|5410228222941
🥤|Barista coconut||25|0.9|1.1|1.8|part|200|1|Ecomil|8428532193250
🥛|So Good Unsweetened Almond Milk Dairy Substitute Uht||41|1.4|0.8|3.5|part|250|1|Sanitarium So Good|9300652803495
🧃|Solevita Jus de Pomme 100% Pur Jus||45.3|0.1|10.4|0.1|part|150|1|Solevita|20569105
🥤|Abatilles - Saintes Anne||0|0|0|0|part|1000|1|Abatilles|3048431001996
💧|Eau minérale naturelle de citron verdelli de Sicile||0.8|0|0|0.2|part|250|1|Danone|3068320123455
🥤|Zero tropical||18|0|4.2|0|part|15|1|Teisseire|3092718638177
🥤|Oasis ice tea saveur pêche||19|0|4.5|0|||1|OASIS|3124480195401
🥤|Tropicana Sanguinello||47|0.6|10|0.1|part|150|1|Tropicana|3168930156987
🥤|Lipton saveur peche petillant||20|0|4.6|0|part|1.2|1|LIPTON THÉ GLACÉ|3168930175681
🍵|Thé glacé pêche sans sucre||1|0|0.5|0|||1|Lipton|3168930176367
🥤|Sirop Grenadine||308|0|76.3|0|||1|Sirop Sport|3191010132304
🥤|Paq. Boisson Cranberry PET 1L||41|0|8.7|0|part|150|1|Paquito|3250391538850
🥤|Boisson à base d'épeautre||56.1|0.4|10|1.5|part|200|1|Regain|3250393467677
💧|CRISTALINE Eau de Source Aromatisée saveur Citron 0L5||1|0|1|0|||1|Cristaline|3254381018001
🥤|Sirop fraise||327|0|81|0|||1|Carrefour|3270190006954
🧃|100% PUR JUS Raisin||64|0.5|16|0.5|part|200|1|Carrefour|3560070797462
🍫|AVOINE au CACAO||54|1.3|7.5|1.9|||1|Carrefour|3560071417536
🥤|A. c. e||44|0.5|10|0.5|part|200|1|Marque Repere|3564700845745
🥤|Boisson végétale épautre||50|0.5|9.8|1|||1|Biocoop|3760121219947
🥤|Ginger Beer||26|0|6.5|0|||1|La French|3770009345095
🥤|Bio ginger turmeric shot||32|0.5|5.8|0.5|||1|Solevita|4056489424406
🧃|Clémentine pur jus de fruit||46|0.6|10.2|0|||1|Solevita|4056489450689
🥛|Lait d’avoine bio||38|0.4|6|1.2|||1|Vemondo|4056489626633
🍵|Kombucha Fleur de sureau & Citron||1|0|1|0|||1|Nexba|5060770730267
🥤|Soja Original||42|3.3|2.6|1.9|||1|Alpro|5411188083191
🥤|Soya Fruits Rouges||53|2.6|6.7|0.3|part|250|1|Alpro|5411188116844
🥤|Coca cola light 330ml||0|0|0|0|part|330|1|Coca-Cola|5449000214812
🥤|Candy Choco 1L||82|2.6|12.8|2.3|part|1000|1|Candia|6130433000262
💧|S.PELLEGRINO eau minéral naturelle gazeuse 6x1L PET||0|0|0|0|part|1000|1|San Pellegrino|8002270044892
🥤|Chinotto||57|0|14.3|0|part|275|1|Lurisia|8032919465030
🍫|Batut cacaolat cacau ampolla||67|3|10.2|1.5|||1|GRUPO CACAOLAT S.L.|8412700130468
🧃|Jus Pago Destination Marrakech||43|0|10|0|part|750|1|Pago|9002515602824
🥤|Coca-cola Classique||39.4|0|11|0|part|355|1|Coca-Cola|06782900
💧|Eau de Source Saveur Citron Citron Vert||0|0|0|0|||1|ROCHEVAL|2006050011933
🥤|BIO BEVANDA SOIA senza zuccheri||33|3|1|1.7|||1|Vemondo|20230524
🍹|Nectar Multivitamines - Light||22|0.5|4.6|0.5|part|150|1|Solevita|20377120
💧|Evian 50cl PET||0|0|0|0|part|250|1|Evian|3068320353500
🥤|Boisson||9|0.5|1.9|0|part|275|1|Tourtel|3080216064741
🥤|Sirop de cassis sans sucres||16|0|3.2|0|||1|Teisseire|3092718638085
🥤|Tropicana Orange Mangue||47|0.8|10|0|part|150|1|Tropicana|3168930158301
🥤|Cranberry sans sucres ajoutés||48|0.5|12|0.5|||1|Gayelord Hauser|3229820159485
🥤|Sirop Menthe bidon 75cl||33.5|0.5|6.5|0.5|part|7.7|1|Paquito|3250390001508
🥛|Lait ecreme poudre 300 g||35.2|3.6|5.2|0|part|250|1|Pâturages|3250390034179
🥛|Lait fermente bq 1l||44.6|3.3|4.9|1.2|||1|Paturages|3250392041113
🧃|Pur jus de clémentine 1l||45|0.5|10|0.5|part|200|1|U|3256220887984
🥤|Sirop de grenadine bouteille de 50cl||27|0.5|6.9|0.5|part|25|1|U|3256221116618
🧃|Jus à base de concentré d'orange 1l||41|0.7|8.7|0.5|part|200|1|U|3256223028285
🧃|Jus de citron 1l||25|0.5|1.8|0.5|||1|U|3256227766138
🧃|Pur jus d'orange Bouteille PET 1L||42|0.7|8.7|0.5|||1|U|3256229216587
🍺|Blonde sans alcool||18|0.5|4|0|||1|Jade|3272460123941
🥛|Boisson Avoine cacahouète||79|2.9|7.7|3.9|||1|Bonneterre|3396411250941
🍹|Nectar orange||45|0.5|10.1|0.2|||1|Granini|3503780004307
🥤|Plancoët Fines bulles||0|0|0|0|part|1000|1|Plancoët|3534290010007
💧|Eau minérale naturelle pétillante||0|0|0|0|part|1000|1|Abatilles|3546635070782
🧃|100% Pur jus MULTIFRUITS||44|0|10|0|part|200|1|Carrefour Bio|3560070820603
🥛|Lait fermenté Leben||43|3.3|4.9|1.1|part|250|1|Carrefour|3560070860197
🥤|Soja Calcium||38|3.1|3.7|1.1|part|200|1|Delisse|3564700396629
🥤|Fresh Tea - Saveur pêche||1|0|0|0|part|200|1|Marque Repere|3564700704172
🥤|Sirop de Citron||20|0.5|1.1|0.5|||1|Marque Repere|3564706782457
🥤|Boisson riz calcium||56|0.5|11|1.3|||1|Bio Village|3564707105712
🧃|Pur jus d'orange avec pulpe||47|0.5|11|0|part|200|1|Bio Village|3564707109635
🧃|Jus de Pomme||38|0.5|9.5|0.5|||1|Bio Village|3564707153539
🧃|100% Pur jusOrangesans pulpeRiche en vitamine C||39|0.7|8.7|0.5|part|150|1|Auchan|3596710379903
🥤|Epeautre Bio||59|0.5|11|1.3|part|200|1|Auchan|3596710467075
🥛|Crème de coco à cuisiner||210|2.2|3.5|21|||1|La maison du coco|3760200010038
🍵|Vive Kombucha Citron Gingembre||13|0|3.3|0|||1|KYO Kombucha|3760269850217
🥤|Boisson aux graines de basilic et jus de fruits / Kiwi||42|0|10.5|0|||1|HAPPY BASIL|3760287010303
🍵|Kombucha pétillant passion framboise||23|0.2|4|0.3|||1|Atika|3760418295036
🍋|Citronnade citron vert||24|0.5|5.7|0.5|part|150|1|Montebelo Brasil|3770032519432
🥤|Club-Mate Zero||1|0|0|0|||1|Club-Mate|4029764001906
🥤|Kong Strong Wild Power Energy Drink Classic||20|0.4|4.1|0.1|part|250|1|Kong Strong|4056489005568
💧|SAGUARO Eau minérale pétillante||0|0|0|0|||1|Saguaro|4056489105619
🥤|Spezi||37.3|0|9.2|0|||1|Paulaner|4066600300458
🥛|Coconut milk bio (Kokosnussmilch)||175|1.3|1.9|18|||1|Thai Kitchen|5021047000087
🥤|Juicy water||28|0|6.5|0|||1|Innocent|5038862005463
🥤|Tutti frutti||45|0.4|11|0.1|part|150|1|Innocent|5038862433600
🥤|Ribena Concentrated Blackcurrant 1.5L||21|0|4.7|0|||1|Ribena|5054267003460
🍞|Brioche Tranchée Bio 400g||336|8.8|52|9.4|part|26.7||La Boulangère|3284230006408
🍞|Harrys brioche tressee nature au sucre perle sans additifs 500g||356|8.6|49|13|part|50||Harrys|3228857001231
🥘|Ratatouille Cuisinée à la Provençal||72|1.3|5.7|4.1|part|380||Cassegrain|3083681095296
🧁|Petites Madeleines||419|5.5|54|21|part|17||St Michel|3178530410105
🍞|Brioche Tranchée Recette Classique||345|8|51|11|part|27||Harrys|3228857001316
🧁|Petites madeleines St Michel Pépites chocolat - 400g||425|5.1|55|21|part|15||St Michel|3178530410143
🛒|Toffifee||521|6|58.9|29|part|8||Storck|4014400400007
🧁|La Madeleine Pur beurre||435|5.9|47.3|25|part|25||Bonne Maman|3178530402728
🥘|la Brandade à la Morue||158|8.2|7.7|10|part|250||Briau|3571492210019
🥘|Ratatouille à la provençale||64|1.2|6.1|3.5||||Jardin Bio Etic|3307130803004
🍮|Mousse au chocolat à l'ancienne||356|8.3|25|25||||Marie Morin|3372900020059
🍫|Chocolate Flavour Mousse||86|10|5.8|2.2|part|175||Milbona|4056489724070
🧁|Petites madeleines - 30% de sucres||419|5.8|49|22|part|17||St Michel|3178530423815
🧇|Gaufre de Liège - Perles de sucre||442|5|55|22|part|45||Lotus|5410126832051
🛒|Toblerone||529|5.6|61|28|part|25||Toblerone|7614500010013
🍞|Brioche tranchée à la crème fraîche||310|8.3|50|8|part|33||La Fournée Dorée|3587222521508
🥞|crêpes de Landerneau||407|8.2|57|16|part|25||Le Ster|3322680010290
🌭|Mini Saucissons||367|36|9.2|20|part|75||La Vie|3770018078649
🍞|Harrys brioche tranchee pepites de chocolat sans additif 485g||357|7.5|50|13|part|27||Harrys|3228857001347
🍞|Brioche tressée à la main||342|8|50|13|part|30||Pasquier|3256540001787
🧁|La Madeleine chocolat au lait||463.3|6.1|48|27|part|30||Bonne Maman|3178530404050
🐟|Colin d'Alaska MSC façon Fish & Chips||207|11|19|9.5||||Findus|3599741003380
🍞|Brioche tranchée||357|7.3|53.2|12.4|part|35||Maître Jean Pierre|20840273
🥞|Whaou 8 Crêpes Chocolat||465|6.6|59|22|part|32||Whaou!|3322680010801
🍲|Le Cassoulet Mitonné||115|7.3|8.9|4.7||||William Saurin|3261055930422
🧇|Gaufres Miel||464|4.4|72|17|part|29||Bjorg|3229820791081
🍞|Brioche tranchée nature ss additif||345|8|51|11|part|26||Harrys|3228857001323
🍾|Maille Vinaigre de Cidre adouci au Jus de Pomme Concentré 500ml||64|0.5|11|0.5|||1|Maille|3036810230860
🍞|Brioche Tranchée -30% De Sucres||330|6.5|47|11|part|32||Brioche Pasquier|3256549997296
🥘|La brandade de Morue parmentière gratinée||148|8.2|9.9|8.1||||Briau|3571495140009
🥓|Terrine forestière veggie||234|4.1|10|19||||Bjorg|3229820151205
🛒|Pasquier||334.4|7.8|50|10.9|part|32||Brioche Pasquier|3256540001756
🍞|Brioche Muffin x 5 250g||320|11|48|8.5|part|50||La Boulangère|3760049798937
🍮|Gourmand & Végétal Mousse au chocolat 4 x 55 g||163|2.2|19.3|8.2|part|55||Andros|3608580942764
🍞|Pain d'épices miel||329|3.2|78.6|1|part|15||Bjorg|3229820004341
🥘|Ratatouille||68|1.1|5.3|4.3||||Carrefour Bio|3270190174356
🍗|Poulet au curry et au lait de coco, duo de riz||131|6.7|16|4.4|part|300||Picard|3270160812936
🥞|Crêpes dentelle - L'authentique||428|5.5|78|10|part|10.5||Gavottes|3431410001023
🍞|Brioche Chocolat||405.3|5.9|55|11||||PITCH|3256549999405
🥘|Ratatouille cuisinée Bio||44|1.2|4|2.2|part|300||Picard|3270160598373
🥘|Ratatouille à la provençale||70|1.1|6.5|4||||Bio Village|3564707081023
🥘|Brandade de Morue parmentière 2 personnes||153|6.6|8.9|9.8||||Pêcheries Basques|3760002340456
🍞|Brioche tressée nature allegée en sucres sans additifs 450g||351|8.7|44|14|part|45||Harrys|3228857002313
🍞|Brioches barre chocolat au lait||420|7.7|52|19|part|37.5||Pitch|3256549999337
🧁|Madeleines aux œufs de poules élevées en plein air||476|5.7|52|27||||St Michel|3178530410136
🧁|La madeleine d armor x13||465|6.2|55|25|part|33||Armor délice|3368390000985
🍞|Toast brioché||438|14|74|8.7||||LU|3392460488809
🐟|Rilettes de thon||275|17|1.5|22||||Petit Navire|3019089042228
🥓|Rillettes au poulet roti en cocotte||358|15.1|0.5|32|part|40||Bordeau Chesnel|3024720026994
🍫|La Gâche Tranchée aux pépites de chocolat||350|8.2|51|12|part|73||La Fournée dorée|3587220551507
🥓|Rillettes de saumon||263|16|1.8|21||||PETIT NAVIRE|3019089042242
🥓|Rillettes du Mans - La véritable||431|16.2|0.4|40.5|part|40||Bordeau Chesnel|3024720022422
🧁|Madeleines||450|5.8|43|29||||St Michel|3178530426762
🍞|Brioche Muffin||305|8.9|50|6.7|part|50||La Boulangère|3760049790955
🍞|Brioche tressée pépites de chocolat||373|8.3|49|16|part|30||Pasquier|3256540001794
🧁|La madeleine classique||497|5.9|55|28|part|26||Maison Colibri|3700157500695
🛒|Crumpet||168|6|34|0.7||||Regent's Park|3513851561318
🍞|Brioche Pépites de Chocolat||382|7.8|50|16||||PITCH|3256549999368
🍮|Mousse au chocolat intense||323|7.5|15|25|part|50||Bonne Maman|3608580765653
🧁|Petites madeleines aux œufs saint Michel||469|6.2|52|26|part|17||St Michel|3178530416701
🍮|Crème brûlée 2 x 100 g||247|3.7|17|19||||Rians|3184670007808
🍞|Géant brioché||288|9.6|48|5.4|part|75||Jacquet|3029330801931
🍪|Galettes de Riz Chocolat au Lait||497.8|7.4|62|24|part|11.2||Bjorg|3229820788067
🍮|Riz au Lait Vanille de Madagascar 2 x 160g||149|3.4|20|6.5|part|160||La Fermière|3279231500000
🥘|Ratatouille BIO 600g||49.7|0.9|5.6|2.1|part|200||Saint Eloi|3250391824335
🧁|Financiers amandes||435|8.1|52.2|22|part|25||Bonne Maman|3178530408379
🍞|Pain brioché burger||298|9.9|47|6.7|part|62.5||Jacquet|3029330802150
🍮|Riz au lait vanille||142|2.8|25.4|3.2|part|115||Nestle|3023290036686
🧁|Madeleines Longues Marbrées chocolat x 20||446|6.2|55|22|part|12||Le Ster|3252755250002
🥘|Parmentier de canard confit||122|7.3|9.4|5.9|part|300||Fleury Michon|3302740076466
🧁|Madeleines au bon lait Frais||439|6.5|49|24||||Le Ster|3255290254573
🍲|Cassoulet au canard||134|11|6.7|6|part|420||La Belle Chaurienne|3245361001120
🍟|Bret’s Chips Crêpes Nature||495|11|62|22|part|30||Brets|3497917004288
🛒|DooWap pépites chocolait ss additif||340|8.3|47.4|12.1|part|40||Barilla|3228857001156
🍞|Brioche vendéenne Igp||366|7.5|52|14|part|61||CARREFOUR FRANCE|3245390068682
🧇|Fine gaufre||427|7.5|60|21|part|20||Karelea|3760020502225
🧁|Madeleines recette de Commercy||437|6|56|23|part|25||St Michel|3178530410150
🥞|Crêpes bretonnes||424|7|57|19|part|26.2||St Michel|3178530405774
🍾|Vinaigre de cidre bio 1/2 l||0|0|1|0|part|50|1|Carrefour|3270190136873
🧁|Madeleine citron||418|5.9|44|24|part|25||Bonne Maman|3178530414431
🧁|20 madeleines longues aux œufs frais||445|6.1|55|22||||Le Ster|3252755150005
🥪|Tartine p'tit dej Brioché||287|9|49|4.9||||Jacquet|3029330069904
🌾|Ma levure boulangère||360|46|14.9|7.4|part|5||Francine|3068111752222
🍞|Brioche tressée tranchée||342|8|50|13|part|45||Brioche Pasquier|3256540035119
🍞|Brioche tressée pur beurre 800g||319|8.5|48|9.5|part|40||La boulangere|3284230001991
🍮|Gourmand & Végétal Riz au Lait de Coco||115|1.2|18.7|3.9||||Andros|3608580968252
🥘|Ratatouille cuisinée||46|1.2|3.7|2.6||||Picard|3270160114382
🍞|Grilletine Briochée x18||431|12|66|12||||Brioche Pasquier|3182180000692
🥘|Brandade de morue parmentiere gratinée||152|7.7|10|8.7||||Maison Tino|3338310000609
🧁|Ss glut madeleines||411|4.6|49|22|part|28||Gerble|3175681054158
🧇|Gaufres au sucre perlé||443|5.8|54|23|part|50||Bonne Maman|3178530411492
🧇|Gaufres moelleuses aux oeufs||453|7.1|53.2|23.3|part|21||Lidl|4056489182528
🛒|Chinois crème pâtissière||280|6.1|46|7.6|part|50||La Fournée Dorée|3587221227609
🍞|Pain d'Épices au Miel||295|3.1|65|1|part|21.9||Brossard|3498425800058
🍫|Secret de Mousse Chocolat Noir||153|5|20.5|5.1|part|59||Nestle|3023290009086
🥯|4 Brioch'Bagel||330|8.9|52|9|part|75||La Fournée Dorée|3587220003525
🍗|Gésiers de volaille confits||156|23|0|7.1||||LDC|3266980035303
🥓|Terrine Aubergine||197|5.2|8.3|15||||Bjorg|3229820174891
🍩|Beignet chocolat noisette x 6||360|5.6|50|16|part|45||Brioche Pasquier|3256540003378
🥪|PRESIDENT CROQUE EMMENTAL 12 TRANCHES 200g||230.3|13.5|6|17|part|30||PRESIDENT|3032220061193
🍞|Harrys brioche tranchée farine complète||336|8.5|47|11|part|27||Harrys|3228857001330
🍞|Brioche Tranchée||340|7.9|52|11|part|56||Carrefour|3270190207924
🐟|Colin d'Alaska façon Fish and Chips||230|11|19|12|part|84||Findus|3599741003359
🍫|La madelein coeur chocolat||420|5.1|54.3|22|part|30||Bonne Maman|3178530420395
🧁|La madeleine cœur framboise||399|4.5|56.4|19|part|30||Bonne Maman|3178530421224
🍲|Hachis parmentier emmental||141|7.6|10|7.9||||Fleury Michon|3302740057465
🍎|Tisane pomme cannelle||1|0.1|0|0||||Éléphant|8720608025152
🍞|Brioche tranchee sans sucres ajoutes 450g||328|8.9|44|12|part|50||La boulangere|3760049799392
🍫|L'incroyable Mousse, chocolat noir||384|6.8|29|27||||Michel Et Augustin|3760122966000
🍞|La brioche ultra moelleux||296|10|47|6.5|part|82.5||Jacquet|3029330802389
🛒|Bt nature||345|8|51|11|part|25||Harrys|3228857001972
🍮|Riz au lait a la vanille naturelle||155|3.3|22|5.9||||Bonne Maman|3608580908197
🍪|Galettes Bretonnes||493|6.5|67|22||||Carrefour Bio|3560071266769
🧇|Gaufre de Liège Chocolat||457|5.2|54|24||||Lotus|5410126832372
🍞|Brioche tranchée||325|8.7|50.6|9.1|part|27.7||Chabrior|3250390148999
🥘|Rana Ratatouille de Légumes Grillés||227|7.8|28|8||||Giovani Rana|8001665726535
🥓|Rillettes de thon||195|15|2.3|14||||Cap Océan|3283260108007
🍪|Galettes Bretonnes Pur Beurre||479|6.8|67|20|part|23.4||Lidl|20093709
🥫|Tapenade Olives noires||278|1.6|3.7|28||||Florelli|3760077532183
🍞|Pain d épices artisanal||329|4.9|71|1.9||||Jardin Bio|3456300020335
🧁|Madeleines de Commercy||435|5.5|54|23||||Reflets De France|3560071259563
🍫|Mousse intense Chocolat noir||325|6.9|16|25|part|70||La Fermière|3279231710010
🧇|LOTUS Gaufre de Liège Perles de sucre Format Familial 450g (10x1p)||442|5|55|22|part|45||Lotus|5410126502404
🥘|Brandade à la morue parmentière||153|6.5|8.9|9.8||||Les plats à partager|3456700231560
🥘|La Brandade de morue parmentière||156|7.2|10.1|9.6||||Maison briau|3571492180008
🍪|Speculoos sans sucres||419|7.8|68|15|part|25||Karéléa|3760020503628
🥞|Crêpes Chocolat x 15||465|6.6|59|22|part|32||Whaou !|3322680010818
🥓|Rillettes de thon aux olives vertes||265|17|1.5|21||||Petit Navire|3019089042235
🧁|Madeleine||380|5.7|63|13|part|25||Le Ster|3243610097221
🍫|Feuilleté de Mousse Chocolat||206|5.6|18.7|11.6|part|57||La Laitière|3023290050255
🍲|Cassoulet toulousain, cuisiné à la graisse d'oie||123|8.9|8.6|5|part|420||Raynal et Roquelaure|3021690101232
🛒|Bâton de Berger Mini nature||510|29|4.1|42|part|30||Justin Bridou|3449865240898
🍫|Mousse irrésistible Chocolat noir||323|6.2|15.4|25.5|part|50||La Laitière|3023290076699
🍪|4 Galettes de Bretagne au sarrasin||165|5.8|31|1.4|part|57.5||Nos Régions ont du Talent|3564709029160
🍞|Brioche vendéenne tranchée IGP||366|7.5|52|14||||Reflets De France|3560071266806
🧁|Madeleines moelleuses||476|5.7|52|27|part|25||St Michel|3178530404784
🍪|Galettes Bretonnes au bon beurre||493|6.9|68|21|part|32.5||Pleyben|3230690100163
🍪|Galettes Bretonnes Spécialité de Pont-Aven au beurre||512|6|65|25||||Reflets de France|3245390084453
🍟|La chips de crêpes caramel au beurre salé||482|11|63|20||||Brets|3497917004318
🍲|Hachis végé parmentier||101|5.2|10|4.1|part|300||Fleury Michon|3302740100604
🥓|Rillettes thon||228|14|2.1|18||||Carrefour|3245413780287
🥞|Galette bretonne pur beurre||494.6|6.4|69|21|part|16||Chabrior|3250391737109
🦪|La Coqueline (fraise)||384|4.4|61|13|part|6.9||LU|3017760015097
🧁|Petites Madeleines Pépites Chocolat||452|5.5|56|22|part|1||St Michel|3178530414394
🧁|La Madeleine Classique - Coque chocolat au lait||461|6.1|50|26|part|26||Maison Colibri|3700157500718
🥓|Rillettes de poulet rôti||358|15.1|0.5|32.8|part|40||Bordeau chesnel|3024720026895
🍮|Création Crème Brûlée||585|5.6|52|39|part|25||Lindt CREATION|3046920042567
🧁|Madeleines extra moelleuses||465|4.9|50|27|part|1||Ker Cadélac|3259426030666
🥞|Crêpe Dentelle Chocolat au lait||480|5.9|68|20|part|10||Gavottes|3431410131003
🍟|Chips crêpes beurre citron||473|11|63|19||||Brets|3497917004301
🥘|Ratatouille||46|1|4.9|2.1||||Freshona|4056489565314
🥘|Brandade parmentier de morue||138|5.9|8.5|8.7|part|300||Picard|3270160490615
🍮|Mousse aux oeufs frais chocolat au lait||303|7.9|20|21|part|50||Bonne Maman|3608580765684
🧇|LOTUS Gaufres Fourrées cœur fondant Vergeoise 310g (5x2p)||442|3.4|61|20|part|31||Lotus|3215061062776
🥞|Crêpes Cracky x8||472|6.8|57|24|part|32||Whaou|3322680009966
🍞|Brioche chocolat au lait||352|5.9|55|12||||Pitch|3256549999382
🍞|Brioche tranchée bio||349|8.7|49|12||||Brioche Fonteneau|3279840003091
🍮|Flan pâtissier||125|3|25|1.5||||Alsa|3027030015139
🥘|Ratatouille à la provençale||69|1.2|5.7|4.1||||Carrefour|3560070331703
🍾|Le vinaigre de Cidre||0|0|0|0|||1|Bouton d'or|3250390100232
🍞|La Brioche Tranchée (crème fraîche)||315|7.3|52|8.1|part|64||La Fournée Dorée|3587220005710
🌭|Saucisson nature||282|32|10|12||||LA VIE|3770018078663
🥞|Paysan Breton - 12 Crêpes||356|8|60|9|part|30.8||Paysan Breton|3218930313023
🍫|Pate à tartiner cacao aux éclats de crêpe dentelle||569|4.3|52|38||||Gavottes|3535800940005
🛒|Pitch||420|7.7|54|19|part|38.8||Brioche Pasquier|3256540001312
🥓|Rillettes de Poulet Rôti en cocotte||309|15|2|27||||Saint Alby|20334734
🥓|Rillettes De Thon||275|17|1.5|22||||Petit Navire|3019089042266
🧁|La madeleine noisette||493|6.5|52|30||||Maison Colibri|3700157500701
🥓|Tendre Croc' L'original Jambon et Fromage x2||266|12|29|11|part|13||HERTA|3154230800484
🧁|Madeleines Moelleuses||435|5.6|53|22|part|31||Carrefour|3245412343810
🥞|Crêpes Jambon Emmental||127|6.8|18|2.8||||Picard|3270160470716
🍞|Brioche tranchée nature||341|8.5|52|11||||Marque Repere|3564700019313
🍪|Galettes Bretonnes de blé noir||165|5.8|30|1.6|part|50||Lidl|4056489678151
🥫|Les Tartinables Tapenade d'Olives Vertes||235|1.4|0.9|25||||Florelli|3760077533173
🧇|Pâtisserie mini gaufres œufs 165g||58|1|2.6|4.4|part|165||Les légumes cuisinés|3270160599783
🍪|Galettes de blé noir x4||173|6|34|1.1|part|50||Bio Village|3564707091701
🍞|Brioche Tressée Tranchée Pépites||346.7|8.3|49|16|part|50||Pasquier|3256540035126
🍪|Galette de riz nappée de chocolat au lait , 100g||501|7.5|63|24|part|12.5||U|3256229266568
🍬|Choco Hazelnut Pillows/ Nougat Pillows||443|6.1|65.6|16.3|part|30||CROWNFIELDS|20101268
🍞|Pains burger||313|9|51|7.2|part|50||Bien|3760049797862
🥘|Ratatouille bio - bocal 520g||67|1.1|4.2|4.8||||U|3256222645612
🍰|Goûter moelleux fourrés chocolat choco mousse moins de sucres 280g x8||356|7.8|44.8|15.2|part|35||Harrys|3228857002290
🥞|Crêpes Natures sans sucre ajouté x8||193|6.1|26|7|part|50||Dessaint|3505700006156
🍩|Beignet Pomme||314|5.4|53|14|part|45||Brioche Pasquier|3256540003255
🍞|Brioche tressée||326|8.7|53.1|8.3|part|30||Lidl|4056489915683
🍟|Chips Saveur Tartiflette||527|6.4|51|32|part|30||Brets|3497917003380
🍲|Choucroute william saurin||64|0.6|0.5|5.9||||William Saurin|3049580553572
🍮|Notre mousse au chocolat||186|2|18|10||||Agrial|3523230055246
🍮|Mousse au chocolat||349|7.5|20|26||||Bonne Maman|3608580787631
🍮|Mousse au Chocolat à l'ancienne||356|8.3|25|25||||Null|3701002405110
🍮|Riz au lait||160|3.4|18|6.6|part|160||La Fermière|3279231501007
🧁|Madeleines coquilles - BIO||445.8|5.5|51|24|part|25||Chabrior|3250392553364
🍞|La brioche tressée tranchée||337|8.2|53|9.8|part|73||La Fournée Dorée|3587220003822
🥘|Ratatouille au thym||108|1.3|4.8|8.8||||Jean Martin|3271514124125
🍪|Galettes Bretonnes au beurre de baratte||502|6.8|66|23|part|15||Carrefour Bio|3270190182153
🐟|Merlu blanc sauce au cidre et pommes de terre grenaille||87|6.8|8.4|2.6|part|350||Picard|3270160866786
🥧|Clafoutis aux cerises||195|5.4|24.7|8.2|part|85||Nestle|3023290643488
🧇|Gaufres caramel bio||450|3.4|68|15|part|32||Bjorg|3229820788098
🍞|Brioche tranchee bio* nature 400g||349|8.7|55|10||||Bien|3700679606035
🍲|Blanquette de veau à la crème d'Isigny et riz cuisiné||126|9|10|5.1||||Picard|3270160862337
🍗|Confit de canard pommes de terre à la Sarladaise||162|12|8.4|8.7|part|300||La Belle Chaurienne|3245361341950
🛒|Pâte végétale faux gras||261|4.5|9.5|22|part|10||Gaia|8711812380571
🧁|Madeleine pistache||483|6.1|51|29|part|25||Maison Colibri|3700157500787
🍪|Galettes riz à la cannelle||413|7.5|71|10||||Agrino|5201502210057
🍮|Mousse au Chocolat Noir Intense||320|9.9|14|24||||Marie Morin|3372900901570
🛒|Buddha Bowl Saté||118|6.7|8.6|5.4|part|350||Picard|3270160865017
🥘|RATATOUILLE ITINERAIRE DE NOS REGIONS 650g||74.6|1.1|6.8|4.2||||Itineraire de nos regions|3250392138325
🧁|La Madeleine coeur myrtille||390|4.4|55|18|part|30||Bonne Maman|3178530421392
🧁|Madeleines longues - Perles de sucre||442|5.8|59|20|part|12.5||Le Ster|3255290250285
🧇|LOTUS Gaufre de Liège Chocolat au lait 363g (7x1p)||458|5.2|55|24|part|51.8||Lotus|5410126832570
🍞|Brioche vendéenne pur beurre||367|8.2|49|15||||Brioches Fonteneau|3279840001882
🍞|Petits pains grillés briochés||417|9.9|70|10|part|37.5||Marque Repere|3564700815229
🥘|Saveur Aligot à l'Aveyronnaise||527|6.4|51|32|part|30||Brets|3497917003854
🍲|Cassoulet toulousain à la graisse de canard||151|8.3|8.9|8.2||||William Saurin|3049580541258
🥘|Ratatouille cuisinée en Provence - Bocal 520g||79|0.9|6.7|5.1|part|130||U|3368956845869
🍮|Mousse au chocolat à l'ancienne||356|8.3|25|25||||Les desserts du crémier|3701002405127
🧇|LOTUS Gaufres Fourrées cœur fondant saveur Vanille 310g (5x2p)||447|3.4|58|22|part|31||Lotus|3215061072737
🧇|Gaufres de Liège perles de sucre||444.4|5.1|55.6|22.2|part|45||Lotus|5410126812039
🐟|2 dos de cabillaud façon fish and chips||153|14|7.5|7||||Picard|3270160744824
🍞|Pain d'épices au miel||295|3|67|0.9|part|22||Carrefour|3560071097967
🍫|Chocolat au lait riz soufflé||550|9|53|33||||Ethiquable|3760091721617
🥘|Ratatouille à la Provençale||70|1.2|5|4.3||||Nos Regions Ont Du Talent|3564709161525
🍪|Galettes bretonnes au sarrasin||516|7.1|62|26||||Reflets De France|3560071062255
🍾|U Vinaigre de cidre 5° bouteille en verre de 75cl||6|0|1.3|0|||1|Carrefour|3270190006794
🍞|Pains d'épices multiparts||313|3|72|0.8|part|43.8||Gerble|3251490350558
🛒|Nippon||533|5.6|59|30|part|12.5||Kosta|4021700900021
🥘|Ratatouille||70|1.1|4.3|4.9||||Florette|3422440006980
🥓|Rillettes du Mans de Porc Fermier Label Rouge||410|17|0|38||||Maison Prunier|3350240040111
🥓|Rillettes de poulet rôti en cocotte||332|17|0.4|29||||Marque Repere|3661112069339
🥞|Petites crêpes bretonnes bio 6x240g||280|6.8|30|14|part|40||U|3256226091712
🍞|Mini brioches tressées||368|7.9|48.7|14.9|part|35||Harris|3228857000661
🍞|Brioche goût Fraise||332|5.6|54|9.5|part|37.5||Pitch|3256549999399
🍞|Brioche vendéenne IGP||345|8.1|48|13||||Nos Régions Ont du Talent|3564709015408
🥘|Brandade de morue Parmentiere gratinée||146|8|10|8||||LES PLATS À PARTAGER|3456700231140
🥩|Foies de volailles confits||145|20|1.2|6.7||||LDC|3266980035297
🍞|Pains Burger brioché Géant||288|9.6|48|5.4|part|80||Jacquet|3029330800071
🍪|Galettes de riz chocolat au lait||501|7.5|63|24||||Carrefour Bio|3560071469740
🍚|Riz basmati coco pointe d'épices||164|3.1|29|3.8|part|220||Taureau Ailé|3760341070595
🍲|Cassoulet Toulousain, cuisiné à la graisse de canard||137|8.1|8.4|7|part|420||Raynal et Roquelaure|3021690101249
🍲|Cassoulet de Castelnaudary||130|9|8|6|part|420||La Belle Chaurienne|3245362072242
🍲|Véritable cassoulet de Castelnaudary||151|11|10|7.6||||Lidl|4056489194859
🍲|La Choucroute Garnie||84|3.7|1.4|6.5||||William Saurin|3049580530160
🧁|Madeleines coquilles||439|6|56|21|part|25||Sondey|20927905
🧁|Madeleines longues pépites de chocolat||454|6.3|55|23||||Le Ster|3255290254078
🍪|Les Palets Recette à la Madeleine||523|7.5|66|25|part|31.3||Carrefour|3560070983247
🧇|Gaufres Liégeoises aux perles de sucre||469|6.1|53.8|25.1|part|55||Sondey|20061166
🥞|10 Crêpes Jambon Emmental||127|6.8|18|2.8|part|50||Picard|3270160470556
🍞|Brioche tressée pépites de chocolat||364|7.8|49|14|part|50||Harrys|3228857002412
🍞|Brioches aux pépites de chocolat||366|7.5|55|14||||Brioche Pasquier|3256549998170
🍞|4 Pains Burger Brioché Bio 200g||313|9|51|7.2|part|50||La boulangere|3760049797756
🍮|Riz au lait||153|3.3|23|5.3|part|115||Nestle|3023290205068
🥘|La Raclette Classique||328|23|0.5|26|part|105||CF&R|3176582016252
🍝|6 quenelles de veau||112|3.4|9.3|6.7||||Petitjean|3038353912203
🥘|Ratatouille A la provençale||70|1.2|5|4.3||||Reflets De France|3245390221780
🥫|Moutarde à l'ancienne au vinaigre cidre bio||185|7.1|2.4|15||||U|3256226759056
🧁|La madeleine d'Armor pur beurrepur beurre||465|6.2|55|25|part|33||Armor Délices|3368390000848
🐟|Tartinable de Thon Piquant||307|8.3|2.6|29|part|12||Delicemer|3760036824656
🍪|Galette des rois frangipane amande||408|7.6|32|27||||Picard|3270160585816
🍞|Pain d'épices||326|2.9|74|1.2||||Jardin Bio Etic|3760020503994
🥤|Cassoulet au Canard et Saucisses de Toulouse||134|11|6.7|6|||1|Asève|0815126006542
🍗|Canard confit & écrasé de Pommes de terre||444|21.6|26.4|27.3|part|300||Marie|3248830692287
🍾|Vinaigre de cidre5% d'acidité||4|0.4|0.1|0.1|||1|Auchan|3596710308972
🧁|Madeleine Equilibre||371|6.6|41.2|19.8||||Bio Soleil|3423720002777
🧁|Madeleines coquilles||426|6|55|20|part|25||Marque Repere|3564700525166
🍫|Viennois mousse chocolat||176|3.5|16.5|10.5|part|90||Nestle|3023292259014
🧇|Gaufres aux oeufs frais au sucre glace||467|7.4|49|27||||Lotus|5410126152159
🥞|Crêpe||457|6.9|59|21|part|32||Lidl|4335619019683
🍞|Pain brioché||262|3|48|5.5|part|31||Schar|8008698006511
🍲|Soupe Kao Soi||101|3.7|8.8|5.7|part|350||Picard|3270160722600
🍝|Quenelles à la lyonnaise||223|8|18|14|part|80||Carrefour|3245390021557
🛒|Toblerone Blanc||537|6.1|62|29|part|25||Toblerone|7614500010310
🍞|Petits pains grillés briochés||422|9.8|69|11||||Lidl|4056489728788
🍞|Biscottes briochées||430|10|71|11||||Maître Jean Pierre|4056489761938
🍲|Cassoulet au porc||128|11|6.9|5.3||||La belle chaurienne|3245362071122
🥞|La galette bretonne pur beurre||482|6.8|69|20|part|23||Marque Repere|3564700000649
🌭|HERTA Cervelas Saucisson Pur Porc sans nitrite 400g||282|11|1|26|part|40||Herta|3154230807322
🧁|La madeleine Bio||463|6.5|52|25|part|25||Bjorg|3229820764412
🍫|Pâte à tartiner aux noisettes||551|3.7|57.3|33.3|part|15||Lidl|20160326
🍟|Chips de crêpes saveur fruits rouges||477|11|64|19||||Brets|3497917004295
🍲|Blanquette de veau riz et champignons à la crème||125|6.5|14|4.7|part|285||William Saurin|3261055954831
🥘|Brandade de morue||152|6.1|9.3|9.8|part|250||Tipiak|3282740301334
🥓|Rillettes de Poulet Rôti En cocotte||308|15|1.7|27|part|55||Carrefour|3560070507832
🌭|Bâton de berger Mini x15 (Saucisson sec supérieur)||510|29|4.1|42||||Bâton de Berger Mini|3449865328688
🍮|Mousse au chocolat||174|4.3|20.4|8|part|60||DANETTE|3033490005221
🥞|EVEN - 12 Crêpes Bretonnes||359|11|62|7|part|29.2||Even|3218930311005
🍞|Biscottes goût brioché x36||394.2|10|73|5.4|part|33||Chabrior|3250392393304
🛒|Gâche tranchée||373|7.2|49|16||||Reflets|3560071259686
🍞|Brioche tranchée||341|8.6|51|11|part|56||Marque Repere|3564700562802
🛒|Milka - Riso soffiato||515|6.5|61|27|part|16.7||Milka|3045140280803
🍲|Choucroute garnie||95|3.9|2.6|7.3||||William Saurin|3049580530177
🧈|Quiche Lorraine pur beurre||241|8.1|18|15|part|200||Marie|3248830000587
🥞|Galette bretonne pur beurre (16)||429|6.7|62|17||||Bio Roc'Hélou|3760121211071
🐟|Filet de maquereau marinée au cidre de Bretagne||163|13|3|11||||Carrefour|3560071191641
🥧|Tarte Tatin||197|1.7|34|5.7||||Picard|3270160420261
🍞|Brioche tranchée BIO||357.5|8.8|50.6|12.7|part|30.7||Chabrior|3250392485030
🍞|Pain grillé palletier||442|12|65|14|part|11.5||Lu|3392460482906
🍞|Brioche Tranchée Maître Jean Pierre||342|8.4|53.4|10|part|28||Lidl|4335619344266
🍞|Pain épice au miel||328|3|75|1.2|part|28.6||Bio Village|3564707999625
🍲|Cassoulet classic||125|8|8.1|5.8|part|420||Carrefour|3245414164093
🥘|Ratatouille provencale 4/4||46|1.4|5.1|2|part|187.5||Marque Repere|3564700013298
🍲|Hachis parmentier||110|6.3|10|4.7|part|400||Picard|3270160897810
🍕|Flammekueche Crème fraîche - Lardon - Oignon||251|6.1|22|15||||Picard|3270160405817
🍮|Mousse au chocolat au lait||372|8.4|26|26||||Marie Morin|3372900901075
🧇|4 gaufres aux légumes||190|6.5|11|13|part|77.5||Picard|3270160874330
🍩|Beignets de poulet x10||225|12|15|11||||Le gaulois|3266980034641
🛒|Gâche vendéenne IGP||373|7.7|49|16||||Reflets De France|3245390068675
🍞|Brioche Tranchée||362|8.5|52|13|part|34||Brioche Pasquier|3256540002227
🍞|Brioche tréssée||342|8|50|13|part|30||Brioche Pasquier|3256540003538
🛒|La Pogne de Romans||353|8.4|54|11||||Brioches Podis Sas|3760233460367
🍮|Riz au lait||127|3.4|22|2.8||||Carrefour|3560071073947
🥘|La brandade de morue||158|8.2|7.7|10||||Briau|3571495140931
🥓|Rillettes de Saumon||228|12|2.1|16|part|25||Carrefour|3245413780270
🧁|Madeleines longues||457|6.6|54|24||||Sondey|4056489615538
🥞|Crêpes dentelle||464|6.2|70|17||||Reflet de France|3560071338084
🍞|Brioche vendéenne||384|9.1|49|16||||Thomas brioche|3173310019325
🍞|Brioche tressée aux perles de sucre||347|7.5|56|10|part|50||Carrefour|3560070962037
🍞|Brioche tranchée aux pépites choco||329|7.5|51|10||||Maître jean pierre|4056489040569
🍲|Cassoulet Toulousain||145|9.5|7.4|7.7||||William Saurin|3038355841402
🥘|Ratatouille cuisinée à la provençale||83|1.5|5.9|5.1||||Cassegrain|3083681095302
🥘|Ratatouille||62|1.2|4.6|3.7|part|162||Auchan|3596710308934
🥓|Véritables rillettes du Mans||382|15|0.5|36||||Saint Alby|20021320
🥓|Rillettes du Mans sans graisse ajoutée||345|17.8|0.5|30.4||||Bordeau Chesnel|3024720022439
🧁|Madeleines aux œufs||442|5.5|57|21.3||||Chabrior|3250390011903
🧁|Madeleines Coquilles aux Pépites de Chocolat||447|6.1|51|24|part|25||Le Ster|3255290254566
🧁|Madeleines extra-moelleuses x 24 madeleines en sachets individuels||475|5.3|50|28|part|25||Ker Cadelac|3259426041266
🍮|Liégeois au Chocolat||155|3.5|18|7.6||||Carrefour Bio|3560071182106
🍞|Cracotte saveur briochée||380|11|77|2.6|part|7.3||LU|3017760751995
🍞|Brioche Tressée aux perles de sucre||340|8|54|9.8||||Maître Jean-Pierre|4056489040552
🍮|Riz au lait tradition||123|3.9|17|4.4|part|140||GABORIT BERNARD|3438860001207
🥓|Rillettes de Saumon||231|12|2.5|19||||Deluxe|4056489361930
🛒|Tendre Croc’ Le Comtois||258|12|27|11|part|200||HERTA|3154230800576
🍾|Vinaigre de cidre bouteille en verre de 50cl||22|0|0|0|||1|BIO U|3256220280129
🧁|Madeleines||430|5.5|54|21|part|17.5||Délices de Kerloch|20396138
🍫|Feuilleté de mousse chocolat noir||208|5.2|19.1|11.7||||Nestle|3023290029862
🧇|Mini Gaufres au chocolat au lait||447|6.3|46|26||||Lightbody|3700442605227
🧇|Gaufres de maïs, nature||384|7|85|1.4|part|6.9||Dmbio|4066447584035
🍞|HARRYS PAIN BURGER BRIOCHE NATURE X 4 Burger Beau & Bon Brioche Natuur||294|9.5|50|5.5|part|75||Harrys|3228857001606
🍞|Petits pains grilles||422|9.8|69|11||||Carrefour|3560070573011
🍔|4 burgers briochés||315|7.7|53|7.4||||Lidl|4335619101531
🍮|Riz au lait||130|3.7|21.4|3.2||||LES DESSERTS DE JO|3701002400801
🥘|4 Mini-gratins dauphinois||123|3.9|12|6.4|part|120||Picard|3270160596553
🍲|Cassoulet||125|8|8.1|5.8|part|420||CMI (Carrefour Marchandises Internationales)|3245414164086
🍝|Quenelles de brochet sauce Nantua||115|3.3|8.8|7.1||||Petitjean|3038353911909
🥘|Brandade de morue||147|9.3|8.4|8.3||||Gastromer|3269660014582
🥓|Rillettes de thon||258|19|0.4|20|part|125||Nixe|4056489715344
🥓|Rillettes de saumon||244|17|1|19||||Nixe|4056489715351
🍕|2 Flammekueches d'Alsace||278|9.5|25|15|part|120||Reflets De France|3560070896400
🧁|Les mini madeleines||465|6.1|51|26||||Bjorg|3229820806037
🧁|La madeleine coque chocolat noir||461|5.3|50|26|part|30||Maison Colibri|3700157521850
🍫|L'Incroyable Mousse, chocolat au lait||409|6.8|27|30||||Michel Et Augustin|3760122966451
🧇|Gaufres liègeoises nappage saveur chocolat||476|6.1|52.7|26.3|part|60||Lidl|20061173
🧇|6 Gaufres||297|6.4|39|12|part|40||Picard|3270160434558
🥞|Crêpes au lait entier||230|6.6|27|11|part|70||Picard|3270160434213
🍞|Brioches Parisiennes Beurre||357|8|51|13|part|45||La Fournée Dorée|3587220003587
🍲|Cassoulet toulousain au porc 840g||128|9.7|7.5|5.9||||Maison Rivière|3375644008802
🍲|Cassoulet||113|6.8|8.8|4.8||||Marque Repere|3564700009925
🥘|Ratatouille||63|1.1|7.2|2.8||||Simplement Bon Et Bio|26095660
🥘|Ratatouille à la Provençale||69|1.2|5.7|4.1||||Marque Repere|3564706601338
🌭|Saucisson classique||416|24|3.5|34||||Cochonou|3449865293757
🥩|Tripes à la mode de Caen||87|14.7|0.6|2.9|part|200||Paul & Louise|3379670012468
🥧|Clafoutis aux Abricots||200|5.4|26.1|8.1|part|85||Nestle|3023290208137
🧁|Gerblé - No Sugar Added Almond Financiers, 175g (6.2oz)||341|7.8|58|16|part|25||Gerble|3175681239159
🧁|Madeleine 250g st michel||419|5.5|54|21||||St michel|3178531008110
🧁|Les minis madeleines||465|6.1|51|26||||Bonneterre|3396411253195
🧁|Madeleines aux oeufs frais||423.2|5.5|57|19||||Marque Repere|3564700013939
🧁|Madeleines coquilles bio||445.8|6.4|55|22|part|25||Bio Village|3564707091749
🍪|Le Spéculoos||484|5.7|74|18|part|8.6||Marque Repere|3564700530078
🧇|Gaufres Liégeoises nappage chocolat belge||462|5.5|53.6|24.6|part|57.5||Chabrior|3250392806958
🍟|Brets - La Chips de crêpe - Goût vanille||476|11|64|19||||Brets|3497917004431
🍞|Brioche tressée 600g||365.2|7.7|51|14|part|50||Chabrior|3250391588749
🍞|Pitch Brioche goût pomme poire||332|5.7|51|10|part|37.5||Pasquier|3256549998293
🍞|Biscottes goût brioché x 36||430|10|73.4|9.1|part|40||Marque Repere|3564700676844
🍞|Pain d'epices au miel 350g||310.5|3.2|69.9|1.1|part|22||Chabrior|3250391478248
🍝|Quenelles de volaille sauce forestière||114|3.3|9.3|6.9||||Petitjean|3038353912708
🥘|Ratatouille à la niçoise 1/2||46|1.4|5.1|2|part|187.5||Marque Repere|3564700610510
🍲|Hachis Parmentier||136|7.7|13|5.7|part|300||Esprit de famille|3270160227495
🥓|Rillettes de thon - 150g||267.6|16|1.4|22|part|30||Odyssee|3250390453505
🥓|Rillettes de maquereau||241|15|1.9|19|part|60||Sable-Hoise|3660088173286
🍪|4 galettes Bretonnes au ble noir||169|5.8|31.2|1.4|part|50||Auchan|3596710530311
🍮|La creme brulée au Rhum||267|3.4|18|19||||Rians|3184670008089
🧁|Madeleines coquilles||440|5.8|51|23|part|25||U|3256222746494
🍪|Galette des rois frangipane amande bio||409|6.9|32|28|part|112.5||Picard|3270160824052
🧇|Gaufres de Liège Chocolat||457.5|5.2|54.1|23.2|part|51.8||Lotus|5410126812473
🍪|2 galettes au sarrasin jambon - emmental||181|10|14|8.8|part|125||Picard|3270160334315
🍞|Brioche tranchée pur beurre (Aldi) / Wassermelone-Viertel (Penny)||354|7.1|52|13||||Les Pâtissades|26073521
🥫|Moutarde à l'ancienne au vin blanc AOP Bourgogne Aligoté||155|7.4|4.1|11|part|200||Nos Régions ont du Talent|3564709042640
🍲|Cassoulet au confit de canard, recette de castelnaudary||150|12|7.9|7||||Raynal & Roquelaure|3021690029789
🍲|Cassoulet de Castelnaudary||155|11|7|8.5|part|840||Maison Rivière|3375640002156
🍲|Cassoulet Saucisses & saucisson fumés||113|7.3|8.8|4.5||||Marque Repere|3564700009918
🍲|Choucroute royale mitonnée au Riesling||129|5|1.2|11|part|400||William Saurin|3049580539569
🌭|Boudin à l'ancienne||231|11|3|19||||Bahier|3180054548004
🌭|Saucisson au poivre Veggie||282.5|32|10|12|part|3.4||La Vie|3770018078670
🥧|2 Clafoutis aux tomates et aux fromages de chèvre et de brebis||179|5.7|10|12|part|150||Picard|3270160478811
🧁|Le Ster - Madeleines Long Raisins, 250g (8.8oz)||430|5.5|58|19||||Le Ster|3252755350009
🧁|Madeleine a la vanille||443|5.7|50|24|part|25||Le Ster|3255290254559
🛒|50g toblerone lait suchard||508|5.6|60|28|part|25||Toblerone|76145513
🧇|Gaufres au miel||447|4.2|69|16||||Carrefour|3560071489885
🥞|Crepes chocolat||465|6.6|59|22|part|32||WHAOU!|3322680010689
🛒|Mini Gâches||354|8.8|50.9|12.5|part|45||Maître Jean Pierre|20594251
🍞|Brioche tranchée 500g||342|8|54|10|part|26||U|3256224801214
🍞|Crousti Brioche Barre chocolat céréales croustillante x 8||415|7.9|52|18|part|37||Pitch|3256549999313
🍮|Riz au lait de Normandie à la Vanille||130|3.7|21.4|3.2||||Les Desserts De Jo|3479574190382
🍲|Choucroute nature||16|1|1.5|0.2|part|195||Charles Christ|3022820007486
🥩|Boeuf bourguignon aux pommes de terre||67|6.2|7.4|1|part|300||Lidl|20224035
🥘|Brandade de morue||165|9.5|6.9|11|part|350||Picard|3270160299584
🥘|Brandade de morue parmentier||148.7|7.7|10|8.4|part|310||Tipiak|3282740301365
🥪|Croque Monsieur fondant (23 % MG) 10 tranches||263|16.3|5.4|19.3|part|20||Tenery|20008697
🥫|Moutarde à l'ancienne au vinaigre de cidre||138|6.5|2.4|9.8||||Auchan Bio|3596710463299
🍮|Crème Brûlée avec Sachet d'Éclats de Caramel||268|4.2|17.1|20.3|part|98||Nestle|3023290797365
🧁|Financiers aux amandes Bio||468|8.8|44|28|part|25||Sondey|20297091
🧁|Petites Madeleines||437|5.5|56|22|part|13.1||Bonne Maman|3178530423839
🍫|Profiteroles au chocolat||177|4.4|23.9|5.9|part|90||Nestle|3023290456538
🍪|Galette des Rois - Frangipane||453|7.2|46|26||||Lidl|20070472
🧇|Gaufres de Liège aux perles de sucre x7 - 350g||443|5.3|54.1|22.5|part|50||Chabrior|3250392806989
🥞|Crêpe fourrée chocolat au lait||478|7.5|57|24|part|32||Whaou!|3322680010405
🍞|Toast rond brioche||305|7.3|49|7.9|part|27.8||Jacquet|3029330001652
🍞|Brioche tressée 600g||367|7.1|52|14|part|40||U|3256220513395
🍞|Pain burger brioché x4 - 308g||304|8.5|51|6.9||||U|3256227434389
🍞|Brioche tranchée||333|7.8|52|10|part|20||La Fournée Dorée|3587222022500
🍮|Riz au lait Rhum Raisins||147|2.6|27|2.9|part|115||Nestle|3023290169940
🥘|Ratatouille||38|1|4.3|1.4||||Saint Eloi|3250390120100
🥘|Brandade à la morue parmentière, transformé France, barquette, 750g||151|8.6|6.5|9.6||||U|3256225042784
🍗|Rillette au poulet roti en cocotte||358|15.1|0.5|32.8||||Bordeau Chesnel|3024720026987
🍪|Galettes bretonnes au beurre spécialité de Pont-Aven 100g||512|5.9|65|25|part|33.3||Intermarché|3250391704026
🛒|Fine saveur de viande séchée||294|40.3|3.4|13.2||||Saint Agaûne|3450160005044
🧁|Madeleines Folifree||469|6.1|52|26|part|17||Folifree|3178536004643
🧁|Madeleine||447|6.1|53|23||||La Vie Claire|3266191002071
🍫|Mousse chocolat noir||373|6.8|24|27||||Grandeur Nature|3252920038008
🍫|Mousse Chocolat au lait||379|6.9|21|29|part|70||La Fermière|3279231715015
🍬|Nougat||508|7.3|61.8|27|part|130||Côte d'Or|7622300630676
🧇|Gaufres au miel bio||478|4.8|69|20||||Bio Village|3564707088718
🥞|10 Mini crêpes bio||211|6.9|29|7.2|part|15||Bio par Picard|3270160431410
🥞|6 crêpes moelleuses au lait entier et sucre de canne||262|7.3|28|13||||MONOPRIX|3350033882287
🥞|Crêpe Dentelle Chocolat noir||476|5.4|64|21||||Gavottes|3431410132000
🥞|Crêpes dentelle de Bretagne pur beurre||472|5.9|73|17||||Nos Régions ont du Talent|3564709196305
🍞|Pain burger le brioche||341|7.9|51|11||||Brioche Pasquier|3256549997531
🍞|Brioche tranchée||346|8.6|49|13||||brioches Fonteneau|3279840005620
🍞|Régamiel. Pain d'épices bio prétranché||318|2.8|72|1.2||||Bisson|3760005045068
🍮|Morice riz au lait de coco nature||144|1.5|16|8.2||||Morice|3770011009183
🍝|QUENELLE NATURE (6x40g) 240g||217|5.9|14.5|14.7||||Monique Ranou|3250391684779
🍕|Flammekueche l'Originale||254|7.8|30|11|part|190||Stoeffler|3180950019509
🛒|Les p‘tites tranches nature||313.3|39.4|2.1|16.5|part|70||Saint Agaune|3450160001831
🧁|Madeleines cœur au bon chocolat||455|6|53|25||||St Michel|3178530419719
🧁|Madeleine coquilles||464|6.2|52|26||||Carrefour|3560071232726
🧁|Madeleines Coquilles aux oeufs frais||444|4.8|54|23|part|25||Auchan|3596710393831
🧁|Madeleines amande||440|4.6|53|23|part|30||les recettes de Céliane|3700566453063
🧇|Gaufre de liège Chocolat au lait||458|5.2|54.9|23.9|part|51.8||Lotus|5410126012590
🥞|Crêpes champignons||124|3.5|19|3.4|part|50||Picard|3270160715503
🥞|Crepe Chocolat Noisette||473|7.8|55|24|part|32||Whaou!|3322680009799
🍞|Brioche tranchee bio 400g||349|8.7|49|12||||Brioche FONTENEAU|3279840002001
🍞|Toasts briochés||401|14|69|6.9||||Epi d'Or|3564700434444
🍮|Préparation pur crème pâtissière et flan pâtissier||357|0.4|87|0.7||||Imperial|5414972108063
🍝|Les Quenelles nature||238|6.7|16|16|part|120||Grand Frais|3701002407268
🥘|Ratatouille - Boîte de 750g||36|0.9|4.5|1.3|part|125||U|3256225429158
🥩|Boulettes party au boeuf, riz et légumes||132|6.5|15|4.9|part|200||Picard|3270160865079
🥓|Bordeau Chesnel Rillettes du Mans The true||431|16.2|0.4|40.5|part|40||Bordeau Chesnel|3024720020121
🥓|Rillettes Bordeau Chesnel Format Familial||431|16|0.4|40.5||||Bordeau Chesnel|3024720020329
🥓|La Terrine aux Noix de Saint-Jacques à la Bretonne||186|8|5.4|15|part|60||Guyader|3276770006208
🌭|HERTA Saucisson Le Fuet - 180g||423.6|28|1.4|34|part|25||Herta|3154230806646
🧁|Madeleines longues||469|5.7|57|24|part|11||Ker Cadélac|3259426044748
🍰|Gâteau Spéculoos biscuit belge canelle sans huile de palme sachet 168g||485|5.6|74|18||||U|3256227762222
🍪|Spéculoos au miel sablés à la cannelle||499|6.5|75|19||||Bisson|3760005450336
🍫|Toblerone Milk Chocolate Bar with Honey and Almond Nougat||528|5.6|61|29|part|25||Toblerone|7614500035788
🧇|LOTUS Gaufre de Liège Format Familial Chocolat 518g (10x1p)||457|5.2|54|24|part|51.8||Lotus|5410126502541
🥞|Mini crêpes moelleuses||244|6|40|6.5|part|50||LES SAVEURS DE HAUTE BRETAGNE POUR LE FROMAGER DES HALLES|3701002408418
🐟|Lieu MSC* façon FISH&CHIPS||205|13|12|12||||Carrefour|3523680434196
🍞|Brioche tressée tranchée au levain maison||338|9.3|50|9.9||||Thomas Brioche|3173310026026
🍞|Toast gourmand brioché||400|13|70|7.1||||Carrefour|3560070204908
🍪|Galettes de riz bio||499|7.2|59.9|24.6|part|16.7||Sondey|20115777
🍮|Riz au lait||143|5.2|18|5.7||||Carrefour Bio|3560071182649
🍫|NESTLE FITNESS Chocolat au Lait Céréales 450g||397|8.8|69.7|7.3|part|30||Nestle|7613287514219
🥜|Mmmax Cacahuète & Caramel||546|9.1|51|33|part|34.5||Milka|7622210604187
🥘|Brandade de morue parmentiere||153|6.6|8.9|9.8||||Pecheries Basques|3760002340944
🥓|Rillettes de thon citron thym||269|17|2.1|21|part|125||Petit Navire|3019089045731
🥓|Rillettes du Mans Pur porc||451|14|0.5|44|part|55||Carrefour|3270190020677
🌭|Boudin à l'ancienne aux pommes du verger||247|10|5.7|20||||Bahier|3180054547007
🛒|Semoulier Pastier Fusili||361|12|72|2||||Panzani|3038359913242
🧁|Financiers aux Amandes pur beurre||446|6.3|37.9|29|part|25||Bio soleil|3423720002463
🍫|Mousse intense Chocolat Noir du Pérou 2 x 80 g||208|4|16|14.4|part|125||La Fermière|3279231711000
🧇|Mini Gaufres au sucre perlé||411|6.7|47|22||||Lightbody|3700442605210
🥞|Cracky Crêpes||468|6.9|56|24||||Whaou!|3322680000062
🥞|Crêpes au chocolat||457|6.9|59|21|part|32||Carrefour|3560070463800
🥞|10 Crêpes||378|7.8|59|12|part|30||CARREFOUR FRANCE|3560071474836
🍞|Pain d'Épices aux Fruits||327|2.4|74.7|1.4||||Deluxe|20278144
🥘|Raclette Slices||298|0.1|22|23||||Violife|5202390031861
🥘|Aligot de l'Aveyron et saucisse de Toulouse||167|11|6.3|11|part|330||Picard|3270160865314
🍲|Cassoulet au Confit d'Oie||132|10|7.9|5.8||||La Belle Chaurienne|3245360071124
🍲|Cassoulet toulousain||139|10|8.2|6.6|part|420||Carrefour|3270190125761
🥘|Ratatouille cuisinée portion surgelée||50|1|3.5|4.6|part|200||Notre Jardin|3564700458396
🥘|BRANDADE à la morue et au colin d'Alaska parmentière||138|6.3|9.7|8|part|266||Carrefour|3276558544854
🍗|Cuisse de canard confite||165.7|9.4|14|9.1|part|350||Picard|3270160811106
🌭|2 Boudins noirs aux oignons||306|12|2.1|28|part|125||Picard|3270160158133
🍪|Fines Galettes Bretonnes||512|5.8|65|25||||U|3368954000017
🥪|Wrap Trip Poulet Avocat||208|8.3|23|8.3|part|180||Mix buffet|3700009282274
🛒|Yaourts pâtissiers multi saveurs 12 x 125 g||109|3.2|16.8|2.8|part|125||La Laitière|3023290600023
🧁|Madeleines coquille individuelles||432|5.2|53.7|23.6|part|25||Chabrior|3250391704088
🧁|Madeleines Bretonnes Royales - Le Guillou||476|5.2|50|28|part|25||Le Guillou|3259426032196
🧁|Madeleines du Pâtissier 100% epeautre||354|7.2|46|15|part|22.5||Bio Soleil|3423720002234
🍪|Biscuits bio Cannelle saveur pomme||414|9|58.7|14.8||||LA BARONNIE DES LYS|3760243750762
🍨|Ben & Jerry's Glace en Pot Spectacu-love 465ml||294|3.8|26|19|part|392||Ben Jerry S|8711327629394
🍮|Mousse au chocolat noir||347|7.7|27|22||||Malo|3278692500840
🥞|Paysan Breton - Les Crêpes au fondant et morceaux de chocolat X6||438|7|62|18|part|30||Paysan Breton|3412290057713
🛒|Crumpets nature||193|6|39|0.8|part|48||Regent's Park|3513851557823
🍮|RIZ AU LAIT NATURE 4x115g||121.5|3.7|20|2.9|part|115||Paturages|3250390012276
🍮|RIZ AU LAIT SAVEUR VANILLE 4x115g||137|3.6|19|2.8|part|115||Paturages|3250391590377
🥘|Gratin dauphinois surgelé||128|3.9|10|7.7|part|225||Picard|3270160591923
🍲|Cassoulet 420g||113.5|7.2|8.1|5.1|part|420||Monique ranou|3250390009511
🍲|Cassoulet de Castelnaudary||164|11|6.2|9.9||||Reflets De France|3560070851416
🍲|Blanquette de veau, Riz crémeux et Champignons émincés||132|7|11|6|part|300||Marie|3248830227236
🍝|Quenelles de Saumon Sauce Océane||115|3.4|9.2|7||||Petitjean|3038353912500
🥘|Ratatouille cuisinée||69|1.3|4.8|4.5|part|200||U|3256224160519
🍲|Hachis parmentier||124|6.4|9.9|6.2|part|300||Marie|3248830116547
🍲|Hachis parmentier purée à la crème fraîche||142|7.9|11|7.8|part|300||Fleury Michon|3302741968104
🥓|L'original Jambon & Fromage sans croûte||244.6|12|26|10||||HERTA|3154230800729
🛒|Bat.a picorer nature jb 160g||465|28|2.7|38|part|30||Bâton de Berger Petit|3449860415727
🥫|Léa Nature - Moutarde à l'ancienne||140|7.2|6.1|8.8||||Jardin Bio Etic|3478820062794
🧃|Sauce vinaigrette au jus de pomme||497|0.7|8.4|51|||1|Carrefour|3560071238384
🍮|Crème brûlée à la vanille naturelle||232|4.3|20|15||||Envia|4335619113862
🍪|Macarons bio aux amandes||496|13|51|26||||La Petite Fabrique Provençale|01127435
🧁|Madeleine chocolat||432|4.5|52|22||||Gerble|3175681297135
🧁|Madeleine pur beurre||435|5.9|46|25||||Bonne Maman|3178530425376
🥞|Cracky Crêpes chocolat et Billes de céréales x 15||472|6.8|57|24|part|32||Whaou!|3322680009980
🥞|Crepes Pour Dessert Asst. 100G Les Gavottes||480|6.5|73|18||||Gavottes|3535800503002
🥞|Crêpes moelleuses (6) 210g CC||278|7.4|29|14||||Biocoop|3760121215161
🍞|Pain d'épices||329|4.9|71|1.9||||France Cake BIO|3517472263033
🍮|Flan pâtissier||188|3.5|28|7.1|part|160||Picard|3270160821518
🍝|Gnocchi a poeler extra raclette 280g lustucru||237|8.5|31|8.4|part|140||Lustucru|3240931544335
🍝|QUENELLES LYONNAISES NATURE (4x80g) 320g||253|7.4|17|17||||Itinéraire de Nos Régions|3250391468973
🥘|Ratatouille Bio aux Herbes de Provence||40|1.2|5.1|1.3||||Jardin Bio Etic|3478820008969
🌭|Boudins noirs à l'ancienne||248|11|2.1|21|part|125||Carrefour|3560070506040
🛒|Quiche Lorraine sans Pâte||148|13|8.9|6.7|part|180||Marie|3248830002864
🍪|Les Galettes Bretonnes Pur beurre||478|6.5|67|20|part|15.6||Carrefour|3560070712212
🥫|Snacks poppés saveur tapenade sachet 85g||423|11|70|10||||U|3256229860735
🥓|Terrine De Campagne Traditionnelle||316|13|3|28||||J. HÉNAFF|3537580702583
🌭|Saucisson||411|27|1.6|33||||Justin Bridou|3449865293139
🌭|Saucisson sec - Tranches fines||429|25|3.4|35||||Cochonou|3449865294020
🧁|La Madeleine d'Armor||465|6.2|55|25||||Armor Délices|3368391001301
🥞|6 crêpes moelleuses||280|6.8|30|14|part|35||Carrefour Bio|3560070962723
🥣|Barres Céréales Coco Pops Kellogg's - 6x20g||410|5.3|69|13|part|20||Kellogg S|3159470200049
🍮|Riz au lait à la vanille 4x115g||128|3.4|22|2.8||||U|3256221663976
🦐|Crevettes marinees lait de coco riz quinoa légumes||111|5.1|12|4.5|part|350||Picard|3270160861019
🍪|Galettes de riz au chocolat au lait||508|7|60|26||||Alnatura|4104420053069
🥘|La raclette - sans croute, 16 tranches||340|23|0.5|26|part|26||Riches monts|3176582016269
🍲|Cassoulet 840g||114|7.2|8.1|5.1|part|420||Intermarché|3250390009504
🍲|Cassoulet de Castelnaudary||161|11.2|7.3|8.7||||Leclerc|3564709042039
🍲|Mon moment Choucroute aux 4 charcuteries au Riesling d'Alsace||122|5.9|4.3|8.6|part|410||Stoeffler|3180950063731
🥩|Boeuf bourguignon pommes de terre vin rouge||70|5.6|7.2|1.8|part|300||William Saurin|3261055954848
🍝|Petites quenelles de veau au naturel||161|4.4|8.5|12||||Petitjean|3038353910506
🍝|Quenelles de volaille au naturel||152|4.4|8.5|11||||Petitjean|3038353910803
🍝|4 quenelles fraîches nature||291|7.1|18.5|21.5||||Giraudet|3100080001069
🍝|6 Quenelles nature recette lyonnaise||242|6|18|16|part|240||Lustucru|3240937200051
🥘|Ratatouille à la provençale||95|0.9|4|8.1||||Biocoop|3760121219473
🥓|Rillettes du mans 220g||368|20|0|32|part|30||Monique ranou|3250390015123
🥓|Rillettes de poulet - 220g||340|17|0.5|30|part|40||U|3256220368940
🥓|Rillettes saumon||226|12|2.5|19|part|50||Marque Repere|3564700497463
🍪|Galettes Bretonnes||492|6.5|68|21||||La Vie Claire|3266191085609
🌭|HERTA Saucisson ail 300g||257.6|14|0.9|22|part|30||Herta|3154230091677
🛒|Sea Salt & Cider Vinegar||502|5.8|51|25|part|40||Tyrrells|5060042640690
🍮|Crème brûlée||232|4.3|20|15||||Deluxe|20281151
🍮|La Crème Brûlée, façon Noix de pécan||259|3.8|18|19||||Rians|3184670008461
🍮|Crème brulée Pistache||236|4.1|19|16||||Rians|3184670008577
🧂|Gifflar Cannelle||373|7.3|52|14|part|22||Pagen|7311070346916
🍫|Mousse végétale chocolat - 4x55g||150|1.5|18|7.5||||U|3256222713496
🍫|Mousse chocolat noir, pépites de chocolat||349|7.3|26|23|part|80||LES DESSERTS DU CRÉMIER|3701002404977
🍫|Mousses chocolat coulis assorties||136|4.8|20.4|3.4||||Envia|4056489223078
🧇|Gaufre au miel et à la farine d'épeautre bio boîte de 175g||446|5.3|68|17|part|29||U|3256220368278
🥞|Crêpes Chocolat||464|6|59|23|part|28.8||St Michel|3178530426991
🥞|Crêpes de Bretagne au froment||258|7.8|46|4.5||||Reflets De France|3245390089816
🍩|8 Mini beignets||428|8.1|46|23||||Lidl|3666729003011
🥘|L'aligot de l'Aubrac au lait cru||167|6.8|9.7|11||||Coopérative Fromagère Jeune Montagne|3321271221046
🍲|Choucroute garnie cuisinée au Riesling||137|5.5|2.5|11|part|300||La Belle Chaurienne|3245366921959
🥩|1898 Boeuf Bourguignon||61|5.8|6.3|1|part|400||William Saurin|3049580540145
🍝|Quatre quenelles fraîches natures||264|8.4|19|17.7||||Giraudet|3100080001021
🥘|Ratatouille cuisinée à l'huile d'olive vierge extra 3,2% Bio||63|1.1|4|4.3|part|200||Carrefour Bio|3560070465866
🥘|Ratatouille a la provencale||71|1.1|7.1|3.8||||Saveurs de nos Régions|4056489615132
🥓|Rillettes de thon||224|14|3.2|17|part|15||U|3256221016215
🥓|Rillettes de saumon||227|12|3|19||||Cap Ocean|3283260108014
🥓|Rillettes de Sardines aux tomates||189|15|1|14|part|125||Les Mouettes d'Arvor|3365629120018
🍪|Galettes bretonnes||127|16.5|2.5|5.5||||Pikok|20073862
🥞|Galette bretonne - 125g||472|6.9|74|16|part|16||Chabrior|3250390005773
🍪|Galettes bretonnes pur beurre||489|5.7|69|21|part|23.4||U|3256220271578
🍪|Galettes breton es au sarrasin||498|7.4|63|24||||NOS RÉGIONS ONT DU TALENT|3564709192314
🍾|Vinaigre de cidre 5% acidité||6|0.4|0.7|0.5|||1|Auchan|3254560024342
🍋|Limonade au sucre de canne||30|0|7.4|0|part|200|1|Bio Village|3564707087346
🍋|Limonade artisanale||20|0|5|0|||1|La French|3770009345408
🍮|Crème brûlée||258|3.7|17|19||||Rians|3184670009222
🥧|Clafoutis aux pommes façon tatin||176|4.8|25.3|5.9|part|85||Nestle|3023290719329
🧁|La Madeleine d'Armor pur beurre||477|6.4|53|28||||Armor Délices|3368390000749
🧁|Madeleines à l'extrait de citron||403|4.4|51|20||||Gerble|3551100781674
🧁|Madeleines aux Pépites de chocolat||431|4.9|57|20||||Carrefour|3560071010065
🧁|Madeleine coquilles au sel de Guérande||467|6.2|47|28||||Nos régions ont du talent|3564709163871
🍫|Mousse irrésistible chocolat au lait||173|3.2|9.6|13.3|part|50||Nestlé La laitière|3023290076668
🍮|Mousse au Chocolat Noir||340|7.7|28|21|part|90||Carrefour|3560070884759
🍮|Mousse au chocolat noir||337|8.1|23.1|22.8||||Deluxe Lidl|4335619178311
🍪|Galette des rois||450|6.4|45|27|part|67||Pasquier|3256549999696
🍬|Nougatti||467|6|58|23|part|30||CÔTE D'OR|7622200348084
🧇|Gaufres coeurs||344|6.3|32|21|part|20||Picard|3270160822324
🧇|Gaufres fines du Nord pur beurre||461|6.6|70|17||||Leclerc|3564709047317
🧇|Gaufres de Liège au Sucre||473|5.9|53|26||||Carrefour|5400101206168
🌰|Poulain 1848 Craquant Noir feuilleté noisettes entières||533|5.8|51|32|part|10||Poulain|3664346354820
🍞|Pain d'épices||318|4.9|67|2|part|43||Carrefour Bio|3560070478781
🍮|Riz au lait Bio||117|3.2|19|3|part|140||Auchan|3596710399802
🍚|Lait riz soufflé croquant||546|7.4|56|32||||Alter Eco|3700214618127
🍮|Riz au Lait||151|3.3|19|6.6||||Le Fromager Des Halles|3701002404588
🍮|Riz au lait à la Vanille de Madagascar||122|3.7|18|4||||LES DESSERTS DU CRÉMIER|3701002405134
🍲|Cassoulet boîte de 420g||110|7.6|7.9|4.5|part|420||U|3256225733828
🍲|Cassoulet Recette toulousaine||139|10|8.2|6.6|part|420||Carrefour|3270190125778
🍲|Choucroute d’Alsace||47|1.1|1.9|3.5||||Lidl|3760049231458
🍝|4 quenelles fraîches de brochet||201.8|11.8|14.8|11|part|160||Giraudet|3100080001229
🥘|Ratatouille à la Provençale||98|1.1|6.2|7.6||||Prosain|3335880005959
🥘|Ratatouille cuisinée||69|1.5|5.4|4.1|part|162||Auchan|3596710310210
🍲|Hachis parmentier||101|7.5|4.5|5.6|part|300||Carrefour Bio|3560070482818
🥓|Rillettes de poulet rôti en cocotte||358|15.1|0.5|32.8|part|40||Bordeau Chesnel|3024720026970
🥓|Rillettes de thon||230|16|1.5|17|part|125||Carrefour|3560070272129
🥓|Rillettes de sardine zeste de citron||218|11|3.7|17||||Marque Repere|3564700842966
🥪|CROQUE-MONSIEUR NATURE Fromage Fondu||258|19|8.3|16|part|200||Carrefour|3560070906987
🥓|Terrine au Saumon et Saumon fumé||188|9.2|5.2|15|part|60||Guyader|3276770006185
🌭|Spécialité saucisson sec||254|41|2.2|9||||Saint Alby|20328863
🌭|HERTA Cervelas Saucisson Pur Porc Sans nitrite 200g||282|11|1|26|part|40||Herta|3154230807292
🌭|Saucisson sec d'Auvergne IGP||393|30|0.7|30||||Reflets De France|3245390021298
🌭|Mini Saucissons Secs||474|29|3.5|38|part|37.5||Carrefour|3560070692842
🍋|Look Limonade zéro PET 1,5L||0|0|0|0|part|150|1|Look|3250391214921
🍋|Limonade||30|0.5|7.4|0.5|part|200|1|Carrefour Bio|3560070791118
🍮|Liégeois pâtissier façons Paris-Brest||156|3.1|20|7|part|90||Danone|3033492071880
🧁|Madeleines longues Moelleuses||449|5.5|52|24||||Carrefour|3245414174221
🧁|(Madeleine) Coquilles aux oeufs - SANS GLUTEN - 180g||432.6|4.9|51|23|part|30||Regain|3250392053383
🍪|Palet à la madeleine||523.2|7.5|66|25|part|31.2||Chabrior|3250392383800
🧁|Madeleines saveur citron||459|4.8|51|26||||Ker Cadélac|3259426039294
🧁|Madeleines du Pâtissier sans beurre||346|7.5|48|15|part|22.5||Bio Soleil|3423720002210
🍮|Mousse au chocolat||288.2|6.9|11.8|22.3||||La Maison des Desserts|3770005328016
🍰|Fraisier||219|2.6|24|12||||Bonne Maman|3045320525106
🥞|Crêpes bretonnes - Le Guillou||398|8.3|59|14||||Le Guillou|3259426032387
🥞|8 crepes moelleuses vanille||278|6.7|32|13.5|part|25||Bernard Jarnoux|3336413246771
🐟|Filets de Cabillaud façon FISH & CHIPS Pâte à beignet croustillante||203|13|13|11||||Carrefour|3523680496569
🍩|Les Beignets de morue||194|9.4|16|10||||Briau|3571495140382
🍩|Mini beignets fourrés chocolat noisettes||415|6.8|45|24||||Délices & saveurs|3760008852861
🍗|Poulet curry lait de coco Riz aux légumes||135.5|7.7|20|2.4|part|300||Carrefour|3560071534462
🍮|Riz au lait saveur vanille||127|2.6|21|2.8|part|115||Delisse|3564700379592
🍲|Cassoulet Toulousain 4/4 - Boîte de 840g||128|8.7|7.5|6.1||||U|3256228125538
🍲|cassoulet de Castelnaudary au confit de canard||153|9.5|5.7|9.2|part|420||LA MAISON RIVIÈRE|3375640002149
🥘|Ratatouille à la Catalane||92|1.5|5.3|7.2||||Prosain|3335880006000
🍲|Hachis parmentier||103|6|8.3|4.7|part|300||William Saurin|3261055954855
🥓|Rillettes de thon blanc||255|16|3.3|19||||Reflets De France|3245390082589
🥓|Rillettes de poulet rôti||297|18|0.5|29||||Monique Ranou|3250393473722
🫑|Rillette végétale piment||98.3|3.1|7.7|5.6|part|120||Nudj|3770020560200
🛒|2 Quiches lorraines||273|11|18|18|part|180||Picard|3270160891382
🍪|Galettes bretonnes au blé noir||167|5.4|35|1.4|part|62.5||BERTEL|3459071270114
🍪|Galettes bretonnes - Spécialité de Pont-Aven||534|6.5|61|29|part|8||Nos Régions ont du Talent|3564709053226
🥫|Tapenade Noire à Tartiner||289|2.4|0.5|29||||Lucien Georgelin|3330720650160
🌭|Le saucisson classique||420|25|3.5|34||||Cochonou|3449865389344
🍋|Limonade||1|0|0|0|part|200|1|Eco+|3450970004657
🛒|Le Paris Brest - Praliné||306|4.7|35.4|14.6|part|90||Mamie Nova|3456774797535
🧁|Madeleines nappées chocolat||461|5.5|50|27|part|25||St michel|3178530408447
🧁|Madeleines 500g||419|5.5|54|21||||U|3256222734644
🧁|Madeleine||444|5.5|53|23|part|28||Arenas|8412997000666
🧇|Gaufre de Liège au Chocolat au lait 10x1p||458|5.2|55|24||||Lotus|5410126842579
🥞|Fines crêpes dentelle de Bretagne au beurre , paquet 120g||462|6.2|70|17|part|8.6||U|3256229540422
🥞|Crêpes sucrées parfum vanille||247|5.6|39|7.3|part|50||Dessaint Traiteur|3505700006200
🥞|Crêpe Dentelle Saveur Chocolat Noisette||476|5.9|67|20|part|10||Gavottes|3535800015109
🥞|Crêpes pur beurre||354|8|60|8.9|part|30||Lidl|4056489362937
🍗|Nuggets blanc de poulet||197|17|16|6.9|part|150||U|3256220269254
🍞|Pain d’épice au Miel en tranches bio||330|2.8|76.2|0.8||||Apidis|3263626765112
🥪|HERTA Croque-Monsieur Maxi montagnard CSN x2 310G||267.2|13|24|13|part|155||HERTA|3154230815877
🍰|Les Fondantes Végétales||265|0.5|19|21||||RichesMonts|3176582087399
🥘|Raclette nature 400g||336.6|23|0.4|27|part|25||Paturages|3250390224747
🍲|Cassoulet pur porc||115|7.3|8.9|4.7|part|420||Toque du Chef|20023966
🍲|Cassoulet de Castelnaudary au confit de canard||142|11|6.7|6.8||||Nos Régions ont du Talent|3564709017280
🍲|Choucroute garnie cuisinée au Riesling||86|4.1|1.5|6.7||||Charles Christ|3022820007561
🍝|Quenelles Nature 6 quenelles||219|5.9|15|15||||Saint jean|3289944062405
🥓|Rillettes de Thon Blanc aux tomates séchées||298|14.8|2.2|25.6|part|125||Les Mouettes d'Arvor|3365629100010
🥪|Croque Monsieur||235|13|7.5|17|part|20||Marque Repere|3564700568781
🍕|Flammekueche||242|7.2|28|11||||Chef Select|20085018
🍕|Flammekueche d'Alsace||241|7.1|28|11||||Leclerc|3564709162201
🍪|Galettes pur beurre, certifié AB||483|0.4|68|21.7|part|6.3||Monoprix|3350031526725
🥧|Tartelettes Tatin||212|1.7|36|6.7|part|150||Picard|3270160248964
🧁|Madeleines longues marbrées||418|5.2|54.6|19.4|part|25||Chabrior|3250390012924
🧁|Madeleines torsadées aux pépites de chocolat||436|5.1|57|21|part|30||Chabrior|3250392366568
🧁|Madeleines de Liverdun||311|4.6|43|13|part|21||Biscuiterie Chenel|3383390011205
🧁|Madeleines au chocolat noir équitable||421|6.7|43.1|24.1||||Bio Soleil|3423720002791
🍮|Mousse au chocolat sur ganache||375|4.5|16.2|31.8|part|88||Le Petit Basque|3280242880005
🍮|Mousse au chocolat||314|6.8|23|21|part|70||Carrefour Bio|3560071193560
🧇|Fines gaufres pur beurre||491|6.1|69|21|part|10||U|3368952640239
🧇|Gaufre Au Chocolat||465|7.2|56|23||||Biscovit|5425005483606
🥟|Samossas aux légumes avec sauce aigre-douce||218|3.9|23|12||||Cuisine évasion|3270160391042
🥞|Crêpes moelleuses||277|6.8|30|14|part|25||Bio Village|3564707119931
🧀|La Pizz 4 Fromages||242|12|27|8.4|part|157||Sodebo|3242272501053
🥘|LA Raclette classique||360|26|1|28|part|133||Carrefour|3270190207702
🍕|La Pizza 3 Fromages||276|14.4|19.9|15.1||||La pizza de Manosque|3498424203553
🍲|Cassoulet Castelnaudry||149|11|6.8|7.7||||Leclerc|3564709052557
🍲|Choucroute cuisinée||25|1.2|3.3|0.5||||André Laurent|3442610002857
🍝|16 quenelles fraîche nature||264.5|8.4|19|17.7||||Giraudet|3100080001052
🍲|Hachis parmentier les classiques du chef||108|6.4|12|3.6||||Lidl|4056489194873
🍗|Confit de Canard du Sud-Ouest||168|12|7.7|9.6||||Reflets De France|3560070846818
🍗|Gésiers de Volaille, confits dans la graisse de canard||175|19|0.5|11||||Volandrie|3564700405505
🥓|Rillettes au crabe - 150g||203.8|13|1.8|16|part|30||Odyssee|3250390453482
🥓|Rillettes de poulet roti||340|18|0.6|30||||Auchan|3596710527403
🥓|Rillettes du Mans||423|16|0.2|40||||Marque Repere|3661112054953
🛒|Rillette végétale - provençale||118|3.7|9.2|6.7|part|20||Nudj|3770020560224
🥪|Les tranchettes croque monsieur à l'emmental||249|18|6.1|17|part|40||Intermarché|3250391799930
🥧|Tarte flambée||235|7.2|28|10|part|175||Marque Repere|3564700528556
🍪|Galettes bretonnes||484|7|68|20||||PAYS GOURMAND|2006050027415
🥪|Wrap Trip Poulet Pané||236|7.8|30|8.7||||Mix buffet|3700009280508
🛒|Ogeu Limonade Zero||1|0|0|0||||Ogeu|3119070055104
🛒|Limonade L'Originale||32|0|7.9|0||||Lorina|3551720206335
🧁|Financiers aux amandes pur beurre x8 - 200g||465|8.9|47|27|part|25||U|3256222626895
🥫|Moutarde de Dijon verre cannelé 17cl 150g||149|7.2|3.2|11.5||||U|3256227741791
🍎|Pomme & Canelle||81|4.6|9.6|2.7||||Sojade|3273221121121
🍫|Mousse chocolat au lait de coco||130.7|1.9|15|6.7|part|55||Paturages|3250393395802
🍮|Mousse au chocolat noir 2x70g||320|6.9|24|21|part|70||U|3256227763373
🍪|Galette des rois||473|7.8|36.5|32.2||||Côté Pains|20382544
🧇|LOTUS Gaufres fourrées coeur fondant - chocolat - 290g (5x2p)||437.9|3.8|55|22||||Lotus|3215061602750
🧇|Gaufres sans gluten||489|8.9|65|18||||Bjorg|3229820806853
🧇|Gaufres aux oeufs frais et sucre glace||470|7.2|49|28||||Lotus|5410126152142
🥞|Crêpes, arôme vanille||263|7.9|40|7.6||||Saveurs De Nos Régions|20281274
🥞|Crêpes pur beurre x10||395.4|7.8|59|14|part|30||Chabrior|3250391979448
🥞|Crêpes Bretonnes nature x10 - 300g||382|7.4|58|13|part|30||U|3256224802013
🥞|10 crêpes bolognaise mozarella||138|6.3|17|4.5||||Picard|3270160895236
🥭|Saveur mangue & poivre sichuan noir||499|5.8|57|26|part|20||Carrefour|3560070821266
🍩|Beignets de calmar à la romaine surgelés||173|7.4|21|6.4||||Picard|3270160189359
🍞|Pain d'épices pur miel||329|2.9|76|0.8||||Monoprix|3350033768796
🍪|Galettes de riz chocolat au lait & coco||505|7.6|58|26|part|16.7||Sondey|20116712
🍮|Riz au lait Chocolat||128|3.3|20.5|3.5|part|115||Nestle|3023290092088
🥣|Pétales riz, blé complet et orge, chocolat au lait||410|7.9|80|5.4|part|30||U|3256229401204
🍚|Lait riz soufflé||534|9|52|31||||Leclerc marque repère|3564706822023
🍚|Lt2x100g riz milka||515|6.5|61|27|part|16.7||Milka|7622210439994
🥘|La tartiflette au Reblochon cuisinée aux petits oignons||133|4.2|12|7.3|part|300||Fleury Michon|3302740030963
🥘|Aligot 32% de Tome||175|8.4|9.1|11|part|450||Coeur d'Aveyron|3338310230006
🥘|Aligot||167|8.2|11.1|9.8||||Cœur d'Aveyron|3338310230013
🍲|Cassoulet Toulousain au porc||133|11|11|4.3||||Maison Rivière|3375644008796
🍲|Cassoulet de Castelnaudary au confit canard||153|12|7.1|8||||Carrefour|3560070846849
🥘|Ratatouille - Boîte de 375g||36|0.9|4.5|1.3|part|125||U|3256225429165
🥘|Ratatouille||34.9|0.9|4.5|1.2||||Eco+|3450970055918
🍗|Gésiers de Canard Confits||160|25|0|6.5||||LDC|3266980034627
🍗|Au Canard||355|16|0.5|32||||Bordeau Chesnel|3024720026307
🥓|Rillettes de saumon||283.6|14|1.9|24|part|25||Odyssee|3250390686804
🥓|Rillettes de St Jacques à la Bretonne||168|12|2.9|12||||Guyader|3276770010731
🍪|Galettes bretonnes||479|6.8|67|20|part|7.8||Biscotto|4068262076399
🛒|Petits Bâton De Berger Nature||465|28|2.7|38|part|30||Justin Bridou|3449860415703
🍋|Limonade bio||20|0|4.9|0|||1|Freeway|20298555
🍋|Limonade artisanale sans sucres||1|0.5|0.1|0.5|||1|Lorina|3551720206311
🥤|Sprinks||20|0.5|4.9|0.5|||1|Marque Repere|3564700813751
🍋|Limonade Japonaise Hatakousen Ramune Ichigo (fraise)||40|0|10|0|part|200|1|Hata|4902494090153
🥣|Muesli croustillant pomme et cannelle||426.7|8.4|66|13|part|45||Favrichon|3111900350311
🛒|Barkleys Cinnamon||385|0.5|98|0.9||||Barkleys|87313277
🍫|Mousse chocolat noir||166|5.8|20|6.5|part|60||Carrefour|3245412730627
🍮|Mousse au chocolat||373|6.8|24|27||||Grandeur Nature|3252920038381
🧇|LOTUS Tendre Gaufre - 224g (8x1p)||428|5.6|54|21|part|28||Lotus|5410126032284
🧇|Gaufres sans gluten||478|4.8|52|28||||Schar|8008698023129
🥞|Crêpes apéritives saveur sarrasin échalotes et sel de guerande||551|6.9|49|36||||Gavottes|3535800012849
🥞|6 Crêpes emmental||137|6.6|19|3.6|part|50||Marque Repere|3564700157886
🍞|Coeurs pain d'épices chocolat noir||362|4.5|63.3|9|part|15||Favorina|20154691
🍞|Pain d'épices||295|3|67|0.9||||Carrefour|3237580171838
🥣|Céréales Special K Kellogg's Chocolat Noir||424|8.2|81|6.1|part|30||Special K|3159470202166
🍮|Riz au lait vanille - 4X100g||119|3.3|20|2.9||||U|3256222809649
🍪|Les galettes de riz Bio chocolat lait||495|7.5|59|24|part|12.5||Franprix|3263851433510
🍮|Riz au lait à la vanille||118|3.3|20|2.7||||Bio Village|3564707107846
🍪|Galettes de riz nappées de chocolat au lait||499|7.6|61|24||||Agidra|3580281020111
🥘|L'Aligot de l'Aubrac||180|7.4|10|12|part|250||Coopérative fromagère Jeune Montagne (Laguiole)|3321271192247
🥘|Aligot||180|7.4|10|12||||COOPÉRATIVE FROMAGÈRE JEUNE MONTAGNE LAGUIOLE 12210|3321271196894
🍲|Cassoulet pur porc||108|7.6|7.5|4.6|part|410||Charles Christ|3022820007578
🍲|Cassoulet Toulousain Boîte de 1/2 - 420g||128|8.7|7.5|6.1||||U|3256228125521
🍲|Choucroute au naturel||21|1.4|2.8|0||||Jardin Bio Etic|3456300020939
🍲|Blanquette de veau et son riz||132|6.4|16|4.4||||LES LÉGENDAIRES|26071534
🍝|Quenelles Nature||216|6.8|15|14|part|320||Leclerc|3564709041117
🥘|Ratatouille||35|0.9|4.5|1.2|part|150||CARREFOUR FRANCE|3560070486274
🍲|So Soupe bouillabaisse||63|5.8|3.5|2.8|part|400||Picard|3270160137664
🍗|Confit de canard, cuisse x2||315|22|0.5|25||||Maison Montfort|3104544017122
🥓|Rillettes de saumon - ODYSSEE - 150g||256|12|1.9|22|part|30||Odyssee|3250390453529
🍟|Chips Saveur Croque Monsieur||511|6.6|51|30|part|120||Lay S|3168930179948
🥓|Tendre croc' - maxi jambon fromage||263|12|25.5|12.5|part|150||Herta|7613035556225
🍪|Galettes Bretonnes||506|6.9|66|23.3||||Bio Roc'Hélou|3293682102316
🍕|2 pissaladières oignons, olives noires, anchois||278|4.4|25|17||||Picard|3270160892778
🐟|Les Tartinables (Sardines & Tapenade d'Olives)||239|12.1|0.4|21|part|90||Les Dieux|3188720000917
🍟|Chips Paysanne Sel et Vinaigre de Cidre||502|6.2|54|28||||Lay S|3168930176329
🍋|Limonade artisanale 1L IDR||37.1|0.5|7.4|0.5|part|150|1|Itineraire De Nos Regions|3250393381775
🥣|Compotée pommes à la canelle||69|0.2|15|0.2|part|65||Bonne Maman|3608580931614
🧇|Gaufres à l'épeautre et aux oeufs frais||469|8.8|46|27||||Pural|3184340030006
🥞|Les crêpes dentelle de Bretagne||462|7.6|73|15||||Le Moulin du Pivert|3268350000317
🍫|Chocolat Noir à la Crêpe Dentelle Bio||546|6.3|50|34||||Kaoka|3477730007062
🍫|Rochers Chocolat & Crêpe dentelle||490|6|70|20||||Gavottes|3535800015123
🥞|Crêpes dentelle de Bretagne||489|5.7|65|22||||Leclerc|3564709041391
🍫|Chocolat Villars Noir Noisettes et Crêpe Croustillante 180g||540|6|47|37||||Villars|7610036012507
🍩|Beignets chocolat noisette||385|6.5|47|18|part|75||Lidl|3187670998404
🍞|Pain d'épices||310.1|3.2|70.4|0.9|part|44||Marque Repere|3564700467497
🍞|Pain d'épices fondant au miel||295|2.9|67|1|part|21.9||Auchan|3596710403851
🍞|Naturmiel Pain d'épices bio||321|2.8|73|1||||Bisson|3760005005079
🍮|Riz au lait saveur vanille||134|2.6|23.9|3|part|115||Milbona|20692421
🥓|Mousse de riz au lait||128|3.6|18.3|4.4|part|80||Nestle|3023290055526
🥛|Lait BIO Riz Amande||61|0.5|11|1.5|part|200|1|Auchan|3596710481347
🥘|Gratin dauphinois||126|2.8|12|7.5|part|225||Picard|3270160117000
🍲|Cassoulet à la graisse de canard||151|8.8|8.5|8.3||||William Saurin|3261051670308
🍲|Choucroute cuisinée bio||30|0.4|0.1|3.4||||Chou'Delis|3544800001357
🥘|Parmentier de canard||128|6.3|9.1|7||||Carrefour|3276558528687
🥘|Brandade de Morue parmentière||201|7.8|7.7|15|part|150||Odyssee|3250392275754
🥘|Brandade de morue parmentière du Sud-Est||141|7.2|8.3|8.6||||Nos Régions ont du Talent|3564709191836
🥓|Rillettes du Mans||364|20|0|32||||Carrefour|3245390024572
🥓|Rillettes de sardines préparées en Bretagne||231|13|4.1|18||||Reflets De France|3245390220660
🥓|Rillettes de sardines||266|15|3.7|21||||Phare d'Eckmühl|3263670801224
🥥|Les Cocottes rillettes de poulet roti||342|16.7|0.1|30.9||||Marque Repere|3661112069438
🌭|Boudins noirs aux oignons bio||227|10|6.3|18||||Le Bio des éleveurs|3483190000291
🍪|Galettes bretonnes||482|6.8|69|20|part|23||Marque Repere|3564700432761
🥓|Terrine vegetale champignons Shiitake||234|4.1|10|19||||Tartex|4005514085693
🥓|Terrine de porc au piment d'Espelette||317|16.1|2.5|27||||Saveurs de nos régions|4056489277705
🌭|Saucisson cochonou généreux||438|25|3.4|36|part|30||Cochonou|3071500419958
🌭|Saucisson sec affiné nature||418|27|1|34||||Montagne noire|3339720411429
🛒|Bâton de Berger mini||510|29|4.1|42||||Justin Bridou|3449853083001
🥘|Piperade 446 mL||52.9|1.2|7.1|1.7||||Saint Eloi|3250392859756
🥘|Piperade Basquaise||56|0.7|9.8|1.1||||Nos Régions ont du Talent|3564709185019
🥩|Tripes à la mode de Caen||103|20|0.5|2.5||||Carrefour|3560070455041
🥤|TRIP Raspberry Orange Blossom mindful blend Sparkling drink||10|0|2.8|0|part|330|1|Trip|5060884851803
🍾|Vinaigrette légère - vinaigre de cidre et échalote - 50cl||390.4|0|7.6|40|||1|Bouton d'or|3250391554447
🥤|Breizh Cola Zéro||3|0.1|0.3|0.1|||1|Breizh Cola|3484700000831
🍋|Limonade Bio goût citron||32|0|7.9|0|||1|Agidra|3580288087681
🍋|Limonade zéro* - A l'arôme naturel *Sans sucres||1|0.5|0.5|0.5|part|150|1|Auchan|3596710355327
🍮|Mousse au chocolat||138|3.9|18.3|5.2|part|54||Campagne de France|3265774405414
🛒|Bio||422|3.7|64|17|part|29.2||Monoprix|3350033311107
🥞|Crêpes dentelles||470|5.9|72|17||||ITINERAIRES DE NOS REGIONS|3250393212802
🥞|Crêpes fourrées chocolat x 8||437.4|6.3|56|20.4|part|32||Marque Repere|3564700261132
🥞|La crêpe||394|7.7|61|13|part|60||Marque Repere|3564700556474
🍫|Chocolate filled crepes||421.9|6.2|62.5|15.9|part|32||St Pierre|5027952009542
🍩|Beignets chocolat noisette||388|6.4|49|17||||Auchan|3187670235608
🍞|Pain D'épices Nature||330|4|56|9.7||||Baramel|3594480001024
🍞|Pain d'épices au miel bio||318|4.7|68|2|part|42||Auchan|3596710327423
🍞|Pain d'épices tranché au miel||328|4.9|70|2.5||||Biocoop|3760121211064
🍮|Riz au lait nature||122|3|20.2|3.2|part|115||Nestle|3023290170403
🍮|Riz au lait rhum raisins||163|3.1|21|6.7|part|160||La fermière|3279231503001
🍮|Riz au lait à la vanille de Madagascar||132|3.4|17|5.6|part|140||Marie morin|3372900900306
🥤|Rice drink coco||53|0.5|10|1.2|part|200|1|Lima|5411788046930
🍮|Flan Pâtissier||171|4.4|26|5.4||||Aldi|4068262056001
🥘|Gratin dauphinois à la crème fraîche||72|1.6|11|2.3||||Les legendaires|26021263
🍲|Cassoulet de Castelnaudary||166|11|6.2|9.9|part|420||CMI (Carrefour Marchandises Internationales)|3245390035165
🍲|Cassoulet, Boîte 4/4 de 840g||110|7.6|7.9|4.5|part|420||U|3256225733835
🍲|Cassoulet à la saucisse de Toulouse||132|9|8.8|6||||Carrefour Bio|3560071235048
🍲|Véritable Cassoulet de Castelnaudary au porc||126|9.7|6.3|6.1||||Saveurs de nos Régions|4056489842750
🍲|Knorr Soupe Liquide Légumes du Pot-au-Feu 1L||28|0.7|4.2|0.7|part|250|1|Knorr|8712100567360
🍝|Quenelles à la Lyonnaise Nature||205|6.4|15|13||||Ecochard|3153571002311
🍝|Quenelle nature x6 240g||200|6.3|16|12|part|120||U|3256229222373
🍝|Quenelles et Jean nature au beurre français||228|8|15|19||||Saint jean|3266140062385
🍝|Quenelles nature||187|6.5|15|11||||Bio Village|3564707122733
🥘|La ratatouille||82|0.8|5.4|6|part|630||Maison Rivière|3375644007157
🥘|Légumes pour Ratatouille||19|1.1|2.6|0.2|part|200||Notre Jardin|3564700005774
🥘|Ratatouille provençale||73|1.1|6.3|4.4||||Élibio|3760294960134
🥘|Brandade de morue à la Nîmoise||470|5.7|1.5|49||||Reflets De France|3245390031297
🍗|2 cuisses de canard du Sud-Ouest confites surgelées||244|26|0|16|part|180||Picard|3270160203796
🥓|Rillettes de maquereaux préparées en Bretagne||242|12|4.8|19||||Reflets De France|3245390082596
🥓|Rillettes de saumon||197|14|2.5|14||||U|3256221016246
🥓|Rillettes d'oie rôtie en marmite||426|12|0|42||||Maison prunier|3350240051018
🥓|Rillettes de Lieu aux Baies de Sichuan||192|14.6|3|13.3||||LA BELLE ILOISE|3660088141063
🌭|Véritables Andouillettes De Troyes||245|18|0.5|19|part|150||Lidl|20046996
🌭|3 boudins noirs à l'ancienne||231|11|3|19|part|125||Saint Alby|20021467
🥪|HERTA Croque-Monsieur Jambon fromage sans nitrite x4 400G||266|12|29|11||||HERTA|3154230800514
🥓|Jambon cuit pour croque-monsieur||93|18|1|1.9||||Saint Alby|4056489034971
🍕|4 fonds pour flammekueche||284|8.7|52|4||||SCHNEIDER LE GOÛT DE L’ALSACE|3052420930310
🍕|Flammekueche||243|7.3|28|11|part|120||Pierre Schmidt|3234510045139
🍕|Flammekueche d'Alsace||247|7.1|29|11||||Reflets De France|3560071012519
🍪|Grandes Galettes Bretonnes pur beurre - Le Guillou||492|7.1|68|21||||Le Guillou|3042791100351
🍗|Magret de Canard du Sud-Ouest séché||380|23|2|31||||Carrefour|3245390021229
🥓|Terrine de campagne dorée au four||272|15|3.6|22|part|30||Madrange|3180940084371
🌭|Spécialité saucisson sec||248|43|1.4|6.5|part|30||Marque Repere|3564700563878
🥘|Piperade à la basquaise||59|1.4|7.7|2|part|130||Carrefour|3560070434169
🥃|Ricard||0|0|0.6|0|part|4|1|Ricard|3163937104085
🍋|Limonade zéro||1|0.5|0.1|0.5|||1|LORINA|3551720205055
🥐|Kouign Amann||497|3|53|30||||Saveurs de Nos Régions|20290955
🍪|Macarons de coco||476|4.5|60|23|part|60||Sondey|20715809
🍪|16 macarons (Pistache, Chocolat, Framboise, Vanille)||418|10|53|18||||Picard|3270160821709
🍫|Secret de Mousse Duo Chocolat au Lait Chocolat Blanc||155.9|4.8|19.3|6.4|part|59||Nestlé La Laitière|3023290230183
🛒|Feuilleté de Mousse||229|5|20.7|13.4|part|57||Nestle|3023290234518
🍫|Mousse Chocolat 🍫 Nova||139|3.9|18|5.2|part|54||Nova|3456774707244
🍫|Mousse chocolat noir||323|7.7|24|21||||LES DESSERTS DU CRÉMIER|3701002406865
🥫|Profiteroles et sa sauce au chocolat 4 x 90 g||284|4.5|36.6|11.8|part|90||Envia|40879079
🍪|Galette frangipane||459|7.3|36|31||||U|2000000108995
🧇|Gaufre liégeoise||471|6.1|53|26|part|90||L'Atelier des gourmands|3760250173684
🧇|La Gaufre perles de sucre||443|6.2|52|23|part|45||LU|7622201795986
🧇|La Gaufre chocolat noir 70% cacao||462|6.2|50|26||||Côte d'Or|7622201800420
🧇|Gaufres Fourrées Goût Caramel||429|3.5|67|16|part|40||Patisserie|8714065110605
🥞|Crêpe Dentelle L’Authentique||438|5.8|80|10||||Gavottes|3535800007623
🍩|Beignets de fleurs de courgette||283|3|16|23||||Picard|3270160894499
🍞|Pain d'épices au miel||309|3.2|70.4|0.9|part|22||U|3256224377993
🍞|Pain d'épices au Miel nature||329|2.8|76|0.8||||La Vie Claire|3266191008493
🍮|Riz au lait nature sur lit au caramel beurre salé||129|2.7|22.4|3.1|part|115||Nestle|3023290003022
🍮|Riz au lait||142|2.8|25.4|3.2|part|115||Nestlé La Laitière|3023290169957
🍮|La Laitière riz au lait vanille x4||142|2.8|25.4|3.2||||Nestle|3023290170892
🥣|Céréales Pépites et pétales aux 3 chocolats paquet de 400g||434|8.7|67|13|part|45||U|3256224357995
🍚|Riz soufflé au chocolat au lait||396|7.7|81|3.8|part|30||E.C.O.|3450970134903
🥣|Muesli croustillant3 Chocolats||446|8.6|69|14|part|45||Auchan|3596710446575
🍮|Riz au lait de coco||142|1.2|14|8.2||||MoRice|3770011009251
🍚|Choco-Riz||494|5.7|62|25||||Wawi|4006814001529
🥘|Tartiflette||152|5.4|13|8.5|part|300||Marie|3248830242383
🧀|4 fromages||247|12|28|9.3|part|150||Carrefour|3560070593330
🍲|Authentique cassoulet au porc||138|9.5|7|7||||La Belle Chaurienne|3245360004085
🍲|Cassoulet de Castelnaudary||130|9|8|6||||Nos Régions ont du Talent|3564709197142
🍲|Blanquette de veau aux champignons et son riz||121|6.2|13|4.7|part|285||William Saurin|3261055850607
🍲|Blanquette de veau & son riz||121|7.9|11|4.7||||Carrefour|3560071444754
🥩|Boeuf bourguignon||128|14|3.3|6.3|part|210||Picard|3270160604890
🥘|Ratatouille bio||59|1.3|4.5|3.4|part|200||U|3256225048854
🍗|Poulet au pesto rosso mini penne et ratatouille||102|5.9|10|4||||William Saurin|3261055954138
🥘|Brandade de morue parmentière||132|8.4|9.2|6.6||||U|3256228586858
🥓|Rillettes de saumon rose||259|19|0.5|20|part|125||Les Doris|2006050133062
🥓|Les Rillettes Hénaff, Pur Porc||421|15|0.5|40||||Hénaff|30000148
🥓|Rillettes de maquereaux a l'echalote||218|12|1.6|18||||Petit Navire|3019081237233
🥓|LOT RILLETTES de PORC Hénaff||416|18|0.5|38|part|78||Hénaff|3021210029909
🥓|Rillettes poulet rôti||330|16.8|0.5|29||||Bordeau Chesnel|3024720026543
🍗|Rillette au poulet||348|14|1.1|32|part|40||Bordeau Chesnel|3024720027120
🥓|Rillettes de Sardine au citron||171|11|1.6|13||||Gastromer|3269660009243
🥓|Rillettes de thon blanc au sel de Guérande||281|17|1.3|23||||Mouettes d'Arvor|3365629100027
🌭|Boudin noir aux oignons||273|11|3.3|24|part|125||Marque Repere|3661112057466
🍕|Flammekueche recette alsacienne 600g||241|7.1|28|11||||U|3368952277497
🍪|6 galettes bretonnes de blé noir||168|6.3|30|1.8|part|60||Saveurs de nos régions|20377045
🍪|Galettes Bretonnes pur beurre||496|6.6|69|21|part|31.2||Auchan|3254560028715
🥫|Tapenade aux olives noires||347|2.1|5.4|33|part|110||Champlat|3493833240144
🥫|Tapenade noire||300|2|3.8|30||||Carrefour|3560070614837
🥩|Pâté au foie de canard||422|11|1.3|41|part|180||Carrefour|3560070976140
🥓|Terrine de campagne -180g||302|14|0.9|27||||U|3256221406917
🍾|Sauce vinaigrette biologique au vinaigre de cidre||499|0.8|7|51|||1|Marcel Recorbet|3258831011338
🛒|Pipers Burrow Hill Cider Vinegar & Sea Salt Crisps||523|5.2|57|29.7|part|40||PIPERS|5033060100156
🍋|Limonade citron vert||20|0|4.8|0|||1|La Salvetat|3068320132396
🍋|Limonade bouteille de 1l||34|0|8.4|0|||1|U|3256221134742
🍋|Limonade zéro sans sucres - Bouteille 1,5L||0|0.5|0.5|0.5|part|150|1|U|3256223010532
🍋|Limonade la Mortuacienne||28|0|6.9|0|||1|Rième Boissons|3292481210031
🍋|Limonade||25|0|5.9|0|part|200|1|Carrefour BioCarrefour|3560071176457
🛒|Amaretti||432|6.9|77|10||||Italiamo|20034184
🥛|2 Mini-pots Crème Glacée Lait D'amandes Et Griottes, 200ml||242|4.2|32|9.5|part|90|1|Picard|3270160450657
🧁|Financiers pur beurre aux amandes||425|8.7|44|24|part|25||Véritable Délice|26018348
🧁|Financiers aux amandes - Pur Beurre||425|8.6|49|21||||Bonneterre|3396413710658
🍎|Barres Pomme Cannelle||533|15|45|31||||Evernat|3396411217128
🍐|Infusion ayurveda poire miel cannelle||1|0.1|0.2|0||||Twinings|5055953903019
🍮|Mousse liégeoise chocolat||182|3.9|18.9|9.7||||Lidl|20702366
🍫|Mousse chocolat saveur noisette||178|4|21.9|8|part|60||Danone|3033491753558
🍫|Mousse Chocolat au Lait||174|5.1|22|7|part|60||Carrefour|3245412730535
🍪|Kit galette des rois||382|5.4|52|15||||Le Fromager Des Halles|3701002405332
🧇|Gaufres au caramel||461|3.1|64.9|20.7||||Sondey|20618995
🧇|Gaufres Vanille||439|6.4|56.6|20.1|part|25||Biscovit|5425005482609
🛒|Corn crakers||411|7.8|75|8||||Ted's favorites|8720618496546
🥞|Pancakes nature||349|7.1|50|13|part|40||Aldi|26007007
🥞|12 crêpes bretonnes traditionnelles||219|5.2|35.5|6.3||||Tremven|3370620004007
🍓|Saveur framboise & crêpe dentelle noir||509|6.2|54|28||||Carrefour|3560071276621
🍗|Nuggets de poulet||238|9.5|18|13||||Carrefour|3560070598021
🍗|VEGEtal Nuggets||281|17|18|15||||Carrefour|3560071548308
🍞|Coeur de pain d'épices chocolat au lait||364|4.9|63.3|9.3|part|16||Favorina|20036171
🍞|Pains d'épices enrobés de chocolat noir||385|6.1|68.4|10.5|part|29||Favorina|20154653
🍞|Pain d'épices||309|2.9|70.5|0.9||||Eco+|3450970070911
🍮|MONT BLANC Crème dessert Coupelles Riz au lait Vanille 4x125g||114|2.5|21|2.2|part|125||Mont Blanc|3033710037117
🍮|Riz au lait nature 4x115g||126|3.4|22|2.8||||U|3256221663969
🥤|Boisson riz épeautre noisette||75|1.4|10.1|3|||1|Bonneterre|3396410048105
🍛|Curry de riz complet et lentilles au lait de coco||141|5.5|18|4.3|part|250||Carrefour|3560071179601
🍮|Flan Pâtissier Aux oeufs entiers||216|5.2|32|7.4|part|140||Pâtissons!|3456580128332
🧀|Le Fromage pour Tartiflette (30% MG)||335|17|0.1|30||||CF&R|3176582005065
🥘|Panés savoyard façon tartiflette||231|9.2|20|12||||Le gaulois|3266980257958
🥘|Raclette Saveur d'Antan||349|22|0.5|29|part|116.7||Entremont|3123931280505
🧀|Fromage à raclette Classique & Fumée||328|23|0.5|26|part|26||CF&R|3176582016306
🥘|Aligot de l'Aveyron||160|7.6|9.5|9.9||||Lidl|4056489138815
🥩|Rôti de Porc Gratin Dauphinois||140|8.8|7.5|8|part|300||la Cuisine d'Océane|3188720002447
🥘|4 mini Gratins dauphinois||129|3.7|13|6.7||||Lidl|4056489970262
🍲|Cassoulet de Castelnaudary pur porc||130|9|8|6||||Nos Régions ont du talent|3564709197104
🍲|Choucroute garnie 790g||91|3.9|2.5|6.7||||Biocoop|3760121214096
🍝|Quenelles nature 320g||224|6.7|15|15|part|80||U|3368956337326
🥘|Monoprix Ratatouille Provençale||47|1.4|5.1|2||||Monoprix|3248650098566
🥘|Ratatouille||84|1.3|4.5|6.4||||Cap Bio|3493370002083
🥘|Ratatouille cuisinées bio||46|1|4.7|3.8|part|200||Bio Village|3564707098892
🍲|Hachis Parmentier||142|7.9|9.5|7.8|part|300||Carrefour|3560070758586
🥘|Brandade de Morue parmentière et sa purée bio||130.9|13|8.7|4.9||||L'Assiette Bleue|3551610008568
🍗|Sot-l'y-laisse de Dinde||169|25|0|7.7||||LDC|3266980382155
🥓|Rillettes du Mans à l'ancienne label rouge||395|15|0.5|37||||Bahier|3180050148000
🥓|Rillettes de maquereau - 150g||239|11|1.1|20||||Odyssee|3250392342418
🥓|Rillettes de thon||274|19|0|26|part|125||Marque Repere|3564706546356
🌭|Boudins blancs aux cèpes - x3, 375g||267|11|2.8|24||||U|3368956412351
🥪|HERTA Croque-Monsieur Maxi jambon fromage CSNx2 310G||275.2|12|27|13|part|155||HERTA|3154230815815
🍪|Biscuits Galettes bretonnes pur beurre 2 paquets||480|6.1|68|20|part|23||U|3256220031080
🥫|Tapenade noire bocal 190g||234|1.8|1.7|24||||U|3256228924810
🥓|Bloc de foie gras de canard du sud-ouest avec morceaux||511|6.4|2|53||||Labeyrie|3033610043218
🥓|La Terrine aux noix de St-Jacques||186|8|5.4|15||||Guyader|3276770242323
🥓|Terrine de foie de volaille||268|16|1.4|22||||Carrefour|3560071180669
🌭|HERTA Cervelas Saucisson Pur Porc - 400g||300|11|1|28|part|40||Herta|7613034684844
🌭|HERTA Cervelas Saucisson Pur Porc - 200g||300|11|1|28|part|40||Nestle|7613034684875
🥘|Piperade 520g||71|1.2|8.3|3.3||||U|3256228459039
🥩|Tripes à la mode de Caen||111|18|0.2|4.2||||Leclerc|3564709000879
🍋|Limonade||20|0.1|4.9|0.1|part|200|1|Carrefour|3560070559084
🍮|Creme Brulée Bio dessert||390|6.9|86|2.1||||Nat Ali|3176800033412
🍮|Crème Brûlée||292|4.4|19|22||||Carrefour|3560070999941
🍎|Pomme morceaux canelle||63|0.5|15|0.5|part|97||Charles & Alice|3297760092193
🍪|Biscuits à la cannelle||484|5.7|74|18||||P'TIT DÉLI|3564706653061
🍊|Thé saveur orange cannelle||1|0.1|0|0||||Twinings|5055953903705
🍮|Île flottante à la Vanille||126|4.7|22|2.1||||Carrefour|3270190204367
🍮|Mousse au chocolat noir 4x60g||141.9|4.4|19|4.9|part|60||Pâturages|3250395016262
🍮|Mousse au chocolat noir 4x60g||155|4.9|20|5.6|part|60||U|3256224242475
🍮|Mousse au chocolat au lait aux oeufs||344|7.2|22|25||||Malo|3278692501007
🍮|Mousse au chocolat noir , 280g||308|7.1|21.1|20.7||||U|3368951868238
🍮|MOUSSE AU CHOCOLAT VEGEtal||149|1.5|18|7.3||||Carrefour|3560071423537
🍮|Crèmes à la liégeoise au chocolat||194|4.4|20|10|part|80||Delisse|3564700149898
🍫|Mousse chocolat noir||156|4.9|19.9|5.9||||Doux Secrets|3701002400238
🍪|2 galettes des Rois frangipane amande||402|6.4|34|27||||Picard|3270160661770
🛒|Frangipane||433|4.6|55.4|22||||Lotus|5410126370928
🧇|Gaufre goût chocolat||458|6.5|55.6|23.3|part|80||Erté|3281322020809
🧇|Gaufres au miel||444|4.2|69|16|part|29||Auchan Bio|3596710536856
🧇|LOTUS Gaufre de Liège Perles de sucre 180g (4x1p)||442|5|55|22||||Lotus|5410126842050
🥞|Format pocket crêpes chocolat||465|6.6|59|22||||Whaou!|3322680011020
🥞|Crêpe dentelle au chocolat noir||509|5.5|68|23||||Carrefour|3560070972982
🥞|Pancakes||349|7.1|50|13||||Carrefour|3560071259570
🥞|20 Crêpes Jambon emmental||120|7.3|18|2.1|part|50||Cote Table|3564700349830
🍫|Chocolat au lait crêpes dentelle||552|7.8|51|34||||Merveilles du Monde|3770024649536
🍩|Beignets À la Romaine||244|5.2|27|12||||Carrefour|3560070778379
🐟|Filets de colin d'Alaska||231|10|16|14||||Carrefour|3560071415044
🍩|Beignets de calamars||345|8.1|16.8|27.6||||Apéro!|3760056562712
🍞|Pains d'épices chocolat noir||374|4.8|68.7|8|part|33.3||Favorina|20036188
🍮|Riz au lait saveur Vanille||126|3.4|21.7|2.8||||Ursi|26099538
🥤|Riz calcium||67|0.2|13|1.5|||1|Bonneterre|3396410003821
🍮|Riz au lait à la vanille||116|2.8|20|2.7|part|115||Auchan|3596710474127
🍮|Riz au lait à la vanille de Madagascar||130|3.4|19.5|4.2|part|105||KER RONAN|3760176401625
🍮|Riz au lait à la vanille Bourbon||116|3.3|18.3|3.5|part|125||Invitation à la Ferme|3770000451061
🍮|Flan patissier vanille bourbon||123|3|24|1.5||||Alsa|3027030013289
🥘|Raclette lover classique||328|23.2|0.4|26|part|25||Richesmonts|3176582088419
🥘|La Raclette Vegan||299|10|16|19||||New Roots|7640182884703
🥘|Mini Gratins Dauphinois||128|3.7|12|6.7|part|120||Carrefour|3245413529022
🍲|Choucroute garnie d'Alsace||117|5.2|2.8|9|part|1000||Saveur de nos régions|20021405
🍲|1898 - Choucroute Royale au Riesling||107|5.5|1.2|8.4||||William Saurin|3049580539576
🍲|Choucroute garnie d'Alsace||147|6|1.8|12|part|360||Reflets De France|3560071012946
🍲|Choucroute royale alsacienne||122|6.8|0.1|10|part|370||Nos Régions ont du Talent|3564709159379
🍲|Choucroute||24|1.3|3.3|0.5||||Alnatura|4104420033849
🍝|Mini quenelles fraîches nature à poêler||265|8.4|19|17.7||||Giraudet|3100080001076
🥘|Ratatouille cuisinée||57.3|1.4|4.6|3.3||||all Seasons|2006050131518
🥘|Ratatouille Provencale Bio||92|1|5.6|6.8||||Rochefontaine|3255691008263
🥘|Ratatouille cuisinée||46|1.5|4.4|2||||Carrefour|3560071418908
🥘|Brandade de Morue parmentière et sa purée bio||130|13|8.7|4.9||||Bleu Vert|3551610008575
🥘|Brandade de morue parmentiere||153|6.6|8.9|9.8||||ETXE BERRI|3760002344027
🥓|Rillettes de poulet roti bordeau chesnel 220g offre decouverte||330|16.8|0.5|29||||Bordeau Chesnel|3024720026529
🥓|Rillettes de sardines||212.8|17|1.8|15||||Capitaine Cook|3250393470882
🥓|Rillettes au crabe||192|11|4|14|part|15||U|3256221016253
🥓|Rillettes de maquereaux à la moutarde à l’ancienne||255|12.6|1.4|22.1|part|125||Les Mouettes d'Arvor|3365629130017
🥓|Rillettes de Noix de Saint-Jacques||189|11|5|13||||Les Mouettes d'Arvor|3365629160014
🥓|Rillettes au crabe||161|11|1.8|12||||Marque Repere|3564700573792
🌭|2 Boudins noirs aux pommes (cuits, congelés)||255|10|7|20|part|125||Picard|3270160158973
🍞|Pain de mie spécial croque monsieur||262|8.6|49|4|part|55||Marque Repere|3564700756294
🛒|Mini Quiches||296|8.7|27|17||||Picard|3270160897087
🍕|Flammekueche l’Originale 190g||233|6.9|26|11||||Stoeffler|3180950019462
🍕|Flammekueche||249.2|7.5|27|12||||Itineraire de nos regions|3250390637134
🍕|Flammekueche recette alsacienne , 375g||241|7.1|28|11||||U|3368955800128
🍪|Galettes bretonnes pur beurre||496|6.8|65|23|part|9.3||La Trinitaine|3260260035755
🥫|Tapenade||291|1.6|2.6|29.6||||Eridanous|20560614
🥓|Terrine De Campagne à L'ancienne||268|15|2.5|22||||Carrefour|3560070482696
🥓|Terrine de canard au poivre vert||257|15|2|21||||Carrefour|3560070558575
🥓|Terrine de campagne dorée au four||272|15|3.6|22||||Lidl|4056489678472
🌭|LS saucisson auvergne LR 300G||373|30|0.4|28|part|25||Intermarché|3250390408970
🥪|Wrap Trip Burger||217|8.1|22|9.9|part|180||Mix buffet|3700009280515
🥪|Wrap trip saumon fumé||211|7.1|21|10|part|180||Mix|3700009282281
🍪|12 macarons||405|9.2|57|15||||GIE BPGR|3187670997889
🛒|Macaroons italian||352|4|5.3|35||||Zanetti|8002710332992
🥣|Porridge Style Pomme Cannelle||92|3.6|13.1|2.4||||Activia|3033491878657
🍫|Mousses chocolat au lait avec coulis||151|4.2|20.6|5.4|part|59||Milbona|20961725
🍫|Mousses au chocolat noir x 4||148.9|5|20|5.1|part|60||Delisse|3564700281291
🍮|Mousse au chocolat noir||356|7|21|26||||Biocoop|3760121216953
🍮|Mousse au chocolat||406.5|6.6|27.3|30.1|part|140||Bonplet|3770005328023
🍫|Mousse double chocolat noir||367|3.1|22|28|part|55||Côte d'Or|5415049001058
🍪|Galette des Rois - Frangipane Pépites De Chocolat||484|6.1|46|30||||Lidl|20723613
🍪|Galette Frangipane||457|7.2|42.8|28.1||||Intermarché|2831032026175
🍬|Nougat aux amandes||437|6.9|66.5|15.5|part|60||Eridanous|20110499
🛒|Hazelnut spread||562|4.5|52.8|36.2||||Deluxe|20266943
🍬|Nougat Bits, Nougat||482|6.7|62|22|part|50||Knusperone|22141750
🍬|Nougat||550|6.3|51|35||||Maitre Truffout|9002859107054
🧇|Gaufres soft waffles||478|4.8|52|28||||Schar|06175108
🧇|Gaufres liégeoises perles de sucre||448|6.6|49|24.3|part|55||U|3256224059615
🧇|Gaufres poudrées||452.1|7.4|51.4|24.1||||Leader Price|3263852672819
🧇|Gaufres Fines Pur Beurre||469|6.3|69|18||||Auchan|3267620000262
🧇|6 Gaufres saupoudrées, aux œufs frais||452|7|50|24.7|part|43.3||Marque Repere|3564700818404
🧇|Suzy Gaufre de Liège||442|5.3|54|22|part|50||Lotus|5410126042030
🥞|Crêpes Jambon Fromage x20 surgelées 1kg||150|6.6|17|5.8||||Monique Ranou|3250390308003
🥞|Crêpes dentelle nature||436|5.1|80|10||||Picard|3270160306404
🥞|Crêpe chocolat blanc||471|6.9|58|23|part|30||Whaou!|3322680011150
🥞|Crêpes de Bretagne x 4||249|7|46|3.8|part|45||Nos Régions ont du talent|3564709029207
🍩|4 beignets Pomme||313|7|47|10||||PASQUIER|3187670235103
🍩|Beignets À La Morue||194|9.4|16|10||||DU GOÛT C'EST TOUT|3456700230372
🍗|Nuggets 100% filets de poulet||181|13|16|7||||Auchan|3596710532582
🍞|Pain d’épices tranché au miel||311|4.2|70|0.8||||Lidl|4056489569381
🍮|Riz au lait vanille 4X115g||126|3.5|21.6|2.8||||U|3256227763359
🥣|Muesli croustillantchocolat lait||445|9.2|65|15|part|45||Auchan|3596710496990
🧀|Fromage pour tartiflette||326|20|1|27||||Ermitage|3250554107930
🧀|Fromage pour Tartiflette||327|20|1|27||||Carrefour|3560070252114
🥘|Raclette en Tranchettes||340|22|0.5|28||||Chêne d'Argent|20534523
🥘|La Raclette de Caractère||347|21|0.5|29|part|140||RichesMonts|3176582016283
🥘|La Raclette Classique||328|23|0.5|26||||RichesMonts|3176582071657
🍗|Cordon bleu de poulet raclette||232.3|13|13|14||||Maitre Coq|3230890005633
🍝|Gnocchi a poêler extra raclette||237|8.6|30|9||||Lustucru|3240931547664
🥘|Le plateau Raclette - Jambon de Vendée Bacon fumé Rosette Coppa||234|24.5|1|14.5||||Petitgas|3275461000914
🥘|Le Gratin dauphinois au jambon supérieur||130|7.4|9.2|6.9|part|300||Fleury Michon|3302740047541
🥘|Gratin dauphinois||147|2.1|12|10||||Maison Tino|3338310002054
🥘|Gratin dauphinois||70|1.6|12|2.4||||Marque Repere|3564700010013
🍲|Cassoulet||102|6.9|8.1|3.9||||Toque du Chef|20928278
🍲|Cassoulet de Toulouse||133|11|8.1|5.5||||Raynal & Roquelaure|3021690029796
🍲|Cassoulet au Confit de Canard||140|11|4.8|7.9|part|400||Carrefour|3560070610563
🛒|Jus de légumes||19|0.9|3.5|0.5||||Alnatura|4104420072862
🍲|Blanquette de Veau aux champignons & riz||128|7.6|15|4|part|285||Toque du chef|20065645
🍲|Blanquette de veau Riz de Camargue||151|7.2|18|5.3|part|300||CARREFOUR FRANCE|3560071240264
🍲|Blanquette de Veau et son riz||107|8.2|13|2.3||||Marque Repere|3564700653234
🍝|4 Quenelles de Brochet Fraîches||201.8|11.8|14.8|11||||Giraudet|3100080001212
🥘|Ratatouille aux petits oignons||74|1.1|5.1|5.1||||Sol'via|3337730909240
🍲|Bledichef Hachis Parmentier||91|3.6|11.6|3.2||||Blédina|3041091422071
🍲|HACHIS PARMENTIER de bœuf||134|7.1|8.3|7.4||||Carrefour|3276558528694
🥘|Brandade de Morue Parmentière||97|4.7|9.3|4.4|part|300||La Cuisine d'Océane|3188720600438
🥘|Brandade de morue - IDR - 200g||457.8|5.7|3|47||||Itineraire de nos regions|3250391718627
🥘|Brandade de morue à la nimoise||458|5.7|3|47||||Leclerc|3564709036014
🥘|Brandade de morue gratinée||146|7.5|7|10||||Les cuisinés du marin Vendéen|3760000754972
🥓|Rillettes de Poulet Rôti en cocotte||332|15.7|0.5|29|part|40||Le Marsigny|26017334
🥓|Rillettes de thon MCS||241|19|0.6|18||||U|3256226089238
🥓|Rillettes de thon pêché à la ligne boîte de 1/4 - 220g||241|19|0.6|18||||U|3256229267213
🥓|Rillettes de sardine aux zestes de citron - 140g||184|12|3.9|13||||U|3256229487765
🥓|Rillettes de saumon||262|15|2.7|21||||Phare d'Eckmühl|3263670001525
🥓|Rillettes de Thon||199|20|2.3|12||||Phare d'Eckmühl|3263670455014
🥓|Rillettes de thon blanc||264|17|1.3|21||||Phare D’Eckmuhl|3263670801200
🥓|Rillettes de saumon au citron et à l’aneth||202|15|1|15|part|125||Les Mouettes d'Arvor|3365629180012
🥓|Rillettes de sardines||231|13|4.1|18||||Nos Régions ont du Talent|3564709042374
🥓|Rillettes thon blanc||229|16.2|2.2|17||||Nos Régions Ont Du Talent|3564709164137
🥓|Rillettes de thon fromage et ciboulette||234|13|2.1|19|part|30||Auchan|3596710453221
🥓|Rillettes de thon au Poivre Vert||254|17|0.9|21||||LA BELLE ILOISE|3660088171503
🌭|Boudins noirs aux Pommes||266|11|6.7|21|part|125||Carrefour|3245412991349
🌭|2 Boudins blancs||196|11|7.8|13|part|120||Picard|3270160884124
🌭|Boudin blanc de Rethel||292|12.3|1.1|24.7||||Demoizet|3483000480121
🥪|HERTA Croque-Monsieur Maxi chèvre jambon CSNx2 310G||271.2|13|25|13|part|155||HERTA|3154230815785
🍕|Flammekueche Gratinée||261|9.2|30|11|part|190||Stoeffler|3180950019516
🍟|Chips saveur paysanne tapenade||508|6.2|51|30|part|60||Lay S|3168930177647
🌭|LS saucisson de l'Ardèche IGP 300G||439.4|25|1.6|37||||Itineraire de nos regions|3250390308133
🌭|Mini sticks Saucisson Sec Pur Porc||524|27|5.1|44||||U|3256224375654
🥘|Piperade||50|1.1|5.8|2.2||||Jardin Bio Etic|3760020509361
🥘|Piperade basquaise||43|1.8|4.9|1.4||||Lidl|4056489136354
🥪|Wrap Trip Kebab||198|8.5|19|9.2||||Mix buffet|3700009280492
🍾|Boga - pomme cidre||28.3|0.1|7.1|0.1|part|250|1|Boga|6194019605258
🛒|Orangina pik 250g||352|6|79.9|0.5||||Haribo|3103220035580
🍮|Creme brulee 2x100g||219.6|4.4|19|14||||Paturages|3250391262038
🍪|Biscuit cannelle saveur pomme||414|9|59|15|part|32.5||Auchan|3596710493364
🍮|L'île Flottante à la Vanille Bourbon||138|4.4|21|4|part|95||Rians|3184670008928
🍮|Mousse au chocolat noir||276|7.7|24|16||||MILSA|26032207
🍮|Mousse liegeoise chocolat 4x80g||179.5|4.2|18|9.7|part|80||Paturages|3250390466888
🍮|Mousse Liégeoise Chocolat||182|3.9|19|9.7|part|80||Carrefour|3270190216797
🍫|Mousse chocolat au lait||311|8|23|20||||Desserts Du Crémier|3701002406988
🍫|Profiteroles au chocolat||244|5.3|32|9|part|90||CARREFOUR FRANCE|3245412435263
🍬|Tresor Choco Nougat||452|6.9|68|16|part|30||Kellogg S|5050083123313
🍫|Chocolat Villars Lait Amandes et Nougat 180g||565|9.8|46|37|part|18||Villars|7610036012323
🛒|Toblerone noir||516.8|5.8|48.9|30.3|part|32.7||Toblerone|7622210477934
🍪|Galettes au beurre||469|6.6|74.1|16.1|part|50||Sondey|20276607
🧇|Gaufres Liègeoises||456|7|51|25|part|55||Bourdon|3267620002143
🧇|Gaufres fourrées à la vergeoise||423|5.6|60.2|17.8|part|60||La Dunkerquoise|3438351360615
🧇|Simpl Gaufres de Liège avec Fantaisie au Cacao||471|5.9|52|26||||Simpl|5400101011656
🧇|Gaufres de Liège||442|5|55|22|part|55||Lotus|5410126002003
🥞|Crêpes chocolat||457|6.8|59|21|part|32||Duc de Coeur|20057602
🥞|Crêpes Jambon Emmental x6 surgelées 300g||150|6.6|17|5.8||||Monique Ranou|3250390025863
🥞|Crepes de froment x6||292.8|8.6|44|8.8|part|40||Itineraire de nos regions|3250391969159
🥞|20 Crêpes Jambon Emmental||120|6.7|18|2.2||||Carrefour|3270190021100
🥞|6 Crepes Bretonnes au beurre et au sucre TREMVEN||282|4.8|39|11.8|part|43||Tremven|3370620000900
🥞|Crêpe dentelle - Caramel au Beurre Salé||463|6.3|68|18|part|5||Gavottes|3535800242000
🥞|6 crêpes jambon emmental||154|7.1|18|5.7|part|50||Cote Table|3564700157893
🥞|Crepes bretonnes||312|8.6|44|11|part|50||Saveurs de nos Régions|4056489613626
🍩|Beignets à la framboise||313|5.4|54|8.9||||Brioche Pasquier|3256540003385
🍞|Pains d'épices enrobés de chocolat au lait||389|6.4|66.2|10.4|part|27||Favorina|20036157
🍞|Pain d'épices||322|3.2|72|1.4||||Aldi|2006050170937
🍞|Pain d'épices Figues et Noix||357|5.2|67|6.5||||Deluxe|20334697
🍞|Pain d'epices 470g||295.9|3|67|0.9|part|25||Top budget|3250393457166
🍞|Pain d'épices pur miel||328|2.8|76|0.8||||La vie claire|3266191008516
🍫|Tablette familiale chocolat au lait au riz croustillant - 2x100g||507|7.8|61|25||||Intermarché|3250390009252
🍮|Riz au lait rhum raisin 4x115g||120.1|3.4|21|2.5|part|115||Paturages|3250390822943
🍮|Riz au Lait de Brebis||136|5.2|15.5|5.9|part|125||Bernard gaborit|3438860001757
🍮|Riz au lait||155|3.3|22|5.9||||Bonne Maman|3608580966111
🥘|Tartiflette a la creme fraiche||95|3.3|9.7|4.4|part|400||Carrefour|3245413951373
🥘|Raclette en tranches||358|25.5|1|28|part|160||Le Cavalier|26065847
🥘|Raclette sans croûte||341|23|0.5|28||||EntreMont|3123931281045
🍲|Velouté Pommes De Terre Et Raclette De France||49|2.1|5.2|2|part|250|1|Knorr|3274935203035
🥘|Aligot saucisse||168|10.3|5.7|11.4|part|350||Cœur d'Aveyron|3338310230068
🥘|Aligot à la tomme fraîche||175|7.5|11|11||||Aldi|4068262056315
🥘|Gratin dauphinois||115|2.5|13|5.5||||Reflets De France|3560071253806
🍲|Cassoulet au confit de canard du sud-ouest 2 parts 840g||159.6|10|11|7.6|part|395||Itineraire de nos regions|3250390117988
🍲|Cassoulet||114|8|8|4.7|part|420||Auchan|3254560070486
🍲|Cassoulet à la saucisse de Toulouse||157|9.3|8.1|8.7|part|420||Marque Repere|3564700356197
🍲|Choucroute||89|4.8|2.8|7|part|395||Charles christ|3022822850110
🍲|Choucroute aux petits lardons & riesling||29|1|0.7|1.9|part|200||Charles Christ|3022823850119
🍲|Choucroute garnie Pur Porc||73|3.8|1.8|5.1|part|400||Carrefour|3270190179221
🍲|Choucroute garnie||127|6.2|2.1|9.9||||Carrefour|3276558578835
🍲|Choucroute garnie||97|4.1|2.4|7.4||||Marque Repere|3564700009987
🍲|Choucroute royale Alsacienne||107|5.7|1.6|8.1||||Leclerc|3564709158884
🥩|Boeuf bourguignon boîte de 400g||74|5.3|7.4|2.3|part|200||U|3256221923339
🍝|Quenelles au brochet 320g||209|7.3|13|14|part|80||U|3368956337333
🥘|Ratatouille cuisinée BIO||62.3|1.6|3.4|4.3|part|200||Saint Eloi|3250392476892
🥘|Ratatouille à la provençale||108|1.3|4.8|8.8||||Jean Martin|3271510000256
🍲|HACHIS PARMENTIER 300g||124|5.2|11|6.2|part|300||Monique Ranou|3250392227685
🥘|Brandade de morue||145|7|11|7.7|part|300||Qualité Traiteur|3181580284329
🥘|Brandade de morue parmentier (MSC) 1 kg RANOU||119.2|4.9|9.8|6.4|part|300||Monique Ranou|3250391322091
🥘|Brandade parmentier de morue||146|7.6|9.2|8.4|part|325||Monoprix|3350030215798
🥘|Brandade de morue parmentière||150|7.5|7.7|9.6|part|300||Auchan|3596710450039
🍗|Gésiers confits de canard||152|30|0.5|3.5||||Maison Monfort|3104544073678
🥓|RILLETTES DE CANARD 220G Massif TRAD||378.4|18|0.1|34|part|30||Monique ranou|3250391226382
🥓|Rillettes De Maquereau au vin blanc||207|11|1.5|17||||Guyader|3276770010540
🥓|Rillettes de Truite de Bretagne||207|13|4.1|16||||Guyader|3276770242897
🌭|Boudins blancs aux cèpes||259|9|4|23||||Deluxe|20441685
🌭|Boudin blanc Nature au lait frais||282|10|3.7|25|part|125||Bahier|3180054543009
🌭|Boudin à l'ancienne aux oignons frais||231|11|3|19|part|125||Bahier|3180054548059
🌭|BOUDIN NOIR OIGNONS 3x125g 375g Massif TRAD||234.4|13|2.2|19||||Monique ranou|3250392985981
🌭|Boudins Blancs au Porto||275|9.1|4.3|24|part|125||Carrefour|3560070818334
🛒|Quiche lorraine surgelée 400g||236|9.6|23|11||||Claude Léger|3250390884033
🍕|Pâte à Flammekueche||290|6.9|47|6.1||||Stoeffler|3180950019561
🍪|Galettes Bretonnes pur beurre - Le Guillou||479|7.2|69|19||||Le Guillou|3259426013829
🍪|Galettes x2 pur beurre||496|6.8|65|23|part|19||La-trinitaine|3260260031412
🍪|Galettes Bretonnes Citron||478|6.6|69|19||||Marque Repere|3564706754270
🐟|Sardines à la tapenade||313|16.8|0.2|27||||La Belle-Iloise|3660088138070
🍗|Magret de Canard du Sud-Ouest FUMÉ AU BOIS DE HÊTRE||365|20|1.5|31||||Carrefour|3245390021212
🥩|Pâté du Dimanche au Foie de Canard||242|12|2.2|20||||Lucien Georgelin|3330720650078
🥓|Terrine d'olives||218|4.5|10|17||||Bjorg|3229820789620
🥓|Terrine campagne||316|15|1.1|28||||Biocoop|3275411808201
🥓|Terrine Végétale Champignons||150|2.1|10.9|10.8||||Senfas|3412940100028
🥓|Terrine de campagne||310|13|1.6|28|part|40||Bio Village|3564707141741
🌭|Spécialité de Saucisson Sec - 200g||236|43|1.4|6.5||||SUPER U|3256228198020
🌭|Les minis saucissons secs nature||478|31|3.1|38||||Montagne Noire|3700133921452
🍕|Pizza Diavola||242|13|34|6||||L'italie Des Pizzas|8059070740806
🥩|Porc au cidre Paysan Breton 300g||91|6.7|6.2|3.8|part|300||Paysan Breton|3017800514719
🥤|Effervescent sans alcool Pêche||29|0.5|7.3|0.5|||1|Bardinet|3138670640015
🍾|Isio 4 Vinaigre de Cidre & Pomme Miel||328|0.1|9.2|32|||1|Lesieur|3265479127000
🍾|Vinaigre de cidre, non pasteurisé, non filtré||3|0.1|0.6|0.1|||1|La Vie Claire|3266191018645
🥤|Orangina||40|0.1|9.5|0.1|part|330|1|Orangina Schweppes France|3124480200488
🍋|Top Budget Limonade PET 1,5L||1|0|0|0|||1|Top budget|3410280022666
🍋|Limonade au fruit de france||32|0.5|7.9|0.5|||1|Lorina|3551720042773
🍋|Limonade||30|0|7.4|0|||1|Lidl|4335619018976
🍋|Limonade Japonaise Ramune Chandelier||40|0|10.5|0|part|200|1|Hatakosen|4902494008004
🍋|Saveur limonade sans sucres||1|0|0|0|||1|Sodastream|7290113762763
🛒|Poms - Limonade 1,5L||24|0|6|0||||Poms|8435068852445
🍋|Sod-concentre sav limonade 440||16.6|0|4.1|0|||1|Sodastream|8718692616301
🍪|12 Macarons||390|9.2|60|12|part|13||Picard|3270160820856
🧁|Financiers aux amandes||442|8.9|45|25|part|25||Carrefour|3560070403011
🧁|Financiers aux amandes||417|8.2|50|20|part|25||Carrefour Bio|3560070976775
🧁|Les financiers||437|8.8|47|24||||les préférés d'Amandine|3760026381923
🧁|Canelés de Bordeaux||291|4.9|59.8|3|part|60||Saveurs de nos régions|20430764
🍮|Teurgoule Riz au lait à la cannelle||135.5|3.7|25.9|1.9||||De Janville|3479576241129
🍮|Mousse au chocolat au lait 4x60g||156.4|4.7|20|6|part|60||Paturages|3250395012080
🍮|Mousse au chocolat noir||331|6.8|27|21||||Monoprix|3350033641365
🍮|Mousse aux oeufs au chocolat noir 2x90g||308|7.1|21|21||||U|3368951868030
🛒|COEUR de Mousse||544|7.1|46|35||||Carrefour|3560070423941
🍫|Vegan chocolate mousse||323|1.9|26.6|22.6||||Vemondo|4056489365525
🍮|Mousse au chocolat noir||337|8.1|23.1|22.8||||Deluxe|4335619103252
🍪|Galette des rois frangipane pur beurre 6 pers||425|7.1|34|29||||Auchan|2030500476935
🍪|Galette Frangipane 6P||415|5.8|52.1|20||||Brioche Pasquier|3276550576587
🍬|Nougat de Montélimar||447|8.2|65|16|part|10||Reflets De France|3245390021700
🥤|Glace au Toblerone||360|3.8|37.2|21.4|part|66|1|Toblerone|4007993020264
🍬|Haselnuss-nougat-creme 300g Tasse Piacelli||534|4.1|65|28||||Piacelli|9002859058639
🧇|Gaufres sucrées nappées parfum cacao||468|6|53|25|part|60||Aldi|26036878
🧇|Gaufres au Miel||450|4|69|17||||Bjorg|3229820792231
🧇|Gaufres molles poudrées au sucre||462.4|7.3|51|25|part|43.1||Biscuit International|3250390761204
🧇|Gaufres, perle de sucre||429|5.2|57|20|part|40||Brioche Pasquier|3256549997470
🧇|Gaufres fines pur beurre||473|6.7|70|18||||La Vie Claire|3266191085760
🧇|Gaufre Liégeoise aux Perles de Sucre||463.6|7|51|25||||Bourbon|3267620002129
🛒|Gauffres apéritives||288|14|15|19||||Picard|3270160898824
🧇|Gaufres Liégeoises aux perles de sucre||424|6.3|55.5|19.1||||Dans Mon Panier|3513851000947
🧇|la Gaufre Liégeoise aux Perles de Sucre||471|5.5|55|25|part|55||Marque Repere|3564700695036
🧇|Les gaufres||441|7.6|50|23||||À TABLE !|3760099533595
🛒|Lotus gauffres softs||461|5.7|52.6|25.5||||Lotus|5410126112146
🥞|Crêpes Emmental x20 surgelées 1kg||132.9|5.3|17|4.5||||Monique ranou|3250390858287
🥞|Petites crêpes au sucre de canne||284|6.8|32|14||||U|3256226091705
🥞|Crêpes dentelle enrobées de chocolat au lait||478|5.7|70|19||||La petite épicerie par Picard|3270160801534
🐟|BÂTONNETS DE COLIN D'ALASKA Style Fish & Chips||185|11|14|9.2||||Carrefour|3560071414948
🍞|Le pain d’épices pur miel||329|2.9|76|0.8||||Franprix|3263852703612
🍞|Assortiment de pains d'épices enrobés de sucre et de chocolat||356|5.5|77.2|1.9||||Fortwenger|3279130106921
🍮|Le Riz au Lait Bio||143|3.4|20.3|5.3||||Nestle|3023290002193
🍪|Galette de riz chocolat lait saveur noinette||464|7.8|62|19||||Gerble|3175681233935
🍪|Galette de riz chocolat au lait||489|7.1|62|23||||Leader Price|3263852557918
🍚|Riz gluant au lait de coco et à la mangue||215|2.7|34|7.8|part|120||Picard|3270160866175
🍮|Le Riz au Lait à la vanille sur lit au caramel 2x160g||151|3|22|5.7|part|160||La Fermière|3279231543007
🍮|Riz au lait||121|2.6|20.6|3||||ENVIA|4056489109921
🍕|Pizza Raclette Bacon||243|12.7|27.4|8.8||||Lidl|20058449
🥘|La Raclette||330|23|1|26||||Carrefour|3560070753925
🧀|Cordons Bleus de Poulet Façon Raclette||218|14.5|15|10.8||||Lidl|4056489513339
🥘|Aligot de l'Aubrac , 500g||177|7.5|9|12|part|250||U|3368957856307
🥘|Aligot de l’Aveyron||187|8.8|10.6|11.8||||Saveurs De Nos Regions|4056489278115
🍲|Cassoulet au confit de canard||125|11|8.7|4.4|part|450||PAYS GOURMAND|2006050001439
🍲|Authentique cassoulet||138|9.5|7|7||||LA BELLE CHAURIENNE|3245360004078
🍲|Cassoulet||144|9.2|8|7.5|part|300||Carrefour|3245414146389
🍲|Choucroute garnie d’Alsace VPF VBF 700g||133|5.4|4.6|9.9|part|350||Stoeffler|3180950016928
🍲|Choucroute||26|1.4|2.8|0.5||||Primeal|3380380114113
🍝|16 quenelles fraîches nature bio||294.4|7.1|18.5|21.5||||Giraudet|3100080001397
🍝|Quenelles à la lyonnaise||208|9.4|13|13||||Reflets De France|3245390043474
🍝|Quenelles de Saumon avec morceaux de saumon fumé sauce Crevette||135|4|9.4|8.9|part|200||Marque Repere|3564700415139
🍝|Quenelles Nature||216|5.9|14|15|part|120||Auchan|3596710340149
🥘|Ratatouille||33|1.1|4.9|0.6||||Aldi|26043241
🥘|Ratatouille cuisiner à la provençale p||82|1.5|5.8|5.4||||Cassegrain|3083681170214
🥘|Legumes pour ratatouille 1 kg||22.6|0.8|3.7|0|part|200||Saint Eloi|3250390022015
🥘|Ratatouille||97|1.1|7|7.2||||La Vie Claire|3266191151496
🥘|Ratatouille à La Provençale||89|1.3|3.7|7.3||||La Conserverie Familiale|3580288100052
🥘|Fine ratatouille au thon fumé||112|5.1|7|8.9||||La belle-iloise|3660088163577
🥘|Ratatouille||46|1.3|6.5|1.3||||All Seasons|4068262002329
🥘|Ratatouille cuisinée||61|1.2|4.7|3.7||||Freshona|4335619063679
🥘|Brandade de morue parmentiere||113|6.2|8.3|5.5||||Thiriet|3292590876067
🥧|Tarte à la sarladaise canard confit||222|7.4|18|13|part|220||MARIE|3248830001522
🍗|Confit de canard||308|23.7|0.2|23.6||||Mets des Rois|3760044390150
🌭|2 Véritables andouillettes de Troyes||247|18|0.5|20||||Reflets De France|3560071195670
🌭|Boudin blanc au porto||272|8.1|6.2|24|part|125||Marque Repere|3661112057565
🧀|Fromage fondu pour croque-monsieur||248|14|7.5|18||||Eco+|3450970063395
🍕|Flammekueche d'Alsace||254|7.9|24|14||||Pierre schmidt|3234510010373
🍕|2 Flammekueche||258|6.6|23|15|part|120||Picard|3270160714933
🍪|Les galettes de Pont-Aven||515.2|6.1|66.7|25.2|part|33||Traou Mad|3106130000235
🍪|Galettes bretonnes||478|7.2|69|19|part|7.5||Ker Cadélac|3259426013812
🍪|Galettes Bretonnes - Le Guillou||479|7.2|69|19||||LE GUILLOU|3259426014000
🍪|Galettes et Palets Bretons||496|6.8|65|23||||La Trinitaine|3260260064427
🍕|Les Pissaladières||220|5.4|28|10||||Coudène|3257630000444
🥫|Tapenade noire barquette||129|1.2|0.3|13||||Cruscana|3253331501013
🧄|Tartinable d'ail||105|3.4|1.5|10||||Biorganica Nuova|8029689006457
🥓|Terrine de campagne||403|14|1.2|27||||LE BIO DES ELEVEURS|3483190093385
🥓|La terrine bretonne||313|15|2.4|27||||Hénaff|3537580702101
🥓|Terrine aux noix de saint jacques||186|8|3.7|15||||Carrefour|3560071433956
🥓|Terrine de campagne à l'ancienne||368|11.3|6.1|33.1||||Lidl|4056489679066
🍞|Véritable brioche au saucisson de Lyon aux pistaches||287|15|23|15||||Maison Bolard|3033124694708
🌭|Saucisson de l'Ardèche IGP||410|27|1.5|33||||Reflets De France|3245390093769
🌭|LS mini-saucissons secs natures 200g||501.6|28|2.9|42||||Monique ranou|3250391782642
🌭|Saucisson à l'ail à l'Ancienne Fumé au bois de hêtre||226|19|0.8|17|part|25||Carrefour|3560070347360
🌭|Saucisson sec d'Auvergne||386|28|1|30||||Leclerc|3564709008660
🛒|Coq au vin des Corbieres||97|7.9|6.7|4.2||||La Belle Chaurienne|3245360004931
🛒|Pastis sans alcool lidanis||3|0.5|0.5|0.5||||Lidanis|4335619017955
🍋|Limonade||20|0.5|4.9|0.5|part|150|1|Auchan|3254560599741
🍋|Limonade - Bouteille 1,5L||24|0.5|6|0.5|part|200|1|U|3256223010211
🍋|Limonade d'antan||40|0|10|0|||1|Vitamont|3289196810014
🛒|Lorina limonade artisanale sans sucres ,1.25 L||0.7|0|0.5|0||||Lorina|3551720026414
🍮|Crème brûlée||247|4.1|15|19||||Milsa|26061337
🍮|Crème brûlée||237|4.5|21|15|part|96||Bonne Maman|3608580729082
🥐|Kouign Amann||495|3.9|54|29||||Pays Gourmand|2006050068012
🥐|Kouign Amann Pur Beurre - Le Guillou||495|3.9|54|29||||Le Guillou|3259426032127
🍪|Macaron aux framboises||264|5.2|25|16|part|93||Picard|3270160584321
🧁|Financiers||465|8.4|47|26||||La Vie Claire|3266191109473
🧁|Financiers au beurre frais||483|7.1|42|31||||Astruc Pâtisserie|3286790112230
🧁|9 petits canelés||290|6|60|2.7|part|30||Picard|3270160588961
🛒|Yaourt brassé aux fruits saveurs d'Orient||98.3|3.5|15|2.7|part|125||Delisse|3564706523623
🍬|Becher Double Gold Caramel Billionaire||304|3.8|34|17||||Magnum|8711327480438
🍮|La Laitière mousse au chocolat au lait||167|5|21.2|6.5|part|59||Nestle|3023290623466
🍫|Mousse chocolat noir||130|4.1|20.8|3|part|54||Campagne de France|3265774405438
🍫|Chocolat noir fourré mousse||544.8|7.1|47|35|part|16||Marque Repere|3564700499504
🥥|Mousse coco chocolat noir||147|1.8|20|6.1||||Nat Vie|3564706690035
🍫|Mousse chocolat lait||148|4.9|21|4.5|part|60||Auchan|3596710520312
🍮|Mousse liégeoise au chocolat||182|4|19|9.8||||Milsani|4068262049973
🍪|Galette des rois Frangipane||424|7|34|29||||Auchan|2030500402262
🍪|Galette des Rois à la Pomme||389|4|50|19||||Brioche Pasquier|3256549999672
🍪|Galette des rois à la frangipane||407|6.1|29|29||||Maison Thiriet|3292590899509
🛒|Lotus Mini Frangipane 36X33G 1 Pièce||445|4.6|55.4|23.3||||Lotus|5410126000528
🍬|Energy nougat bar x5||418|5.1|76|10|part|25||Aptonia|3583788207948
🧇|Gaufres de Liège au sucre perlé||450|5.8|54|23||||Belgix|20958848
🧇|Gaufres fourrées au miel||443|3.4|57|22||||Lotus|3215061072751
🧇|Gaufres pâtissières au sucre, 260g||452|7.6|50|24|part|43.3||U|3256220178334
🧇|Gaufres Liègeoises Choco||470|7|53|26||||Le Chalet des Gaufres|3267620300041
🧇|Gaufres fines pour beurre||471|6.7|70|18||||La Dunkerquoise|3438351360295
🧇|Gaufres pur beurre Bio||476|6.9|54|26|part|20||Auchan|3596710477838
🧇|Gaufres soft||458|5.4|54.3|24.5|part|26.2||Lotus|5410126112153
🧇|Gaufres Fourrées Vergeoise||420|5|65|15|part|30||Rita|5411823026514
🧇|Gaufres au miel||437|4.8|64.9|17|part|30||Terra sana|8713576130355
🧇|Gaufres hollandaises mini||464|3.5|62|22||||Hema|8713745046975
🍩|6 Beignets de Crevette sauce aigre douce||264|10|18|16||||Cuisine évasion|3270160393107
🍟|Fish ans chips||178|13|13|8.2||||Auchan|3596710530304
🥐|Chouquettes au sucre||389|7.6|51|17||||Aldi|26007922
🍞|Pain d'épices au miel||325|3.1|74|1.1||||Apidis|3263629965526
🍮|Riz au lait saveur vanille||102|3.4|17|2.3|part|125||Casino|3222477066564
🍮|2 Parts de Flan Pâtissier||191|4.2|31|5.5|part|140||Pâtissons|3456580910432
🍕|Pizza Savoyarde au feu de bois||241|9.5|25|11|part|225||Alpenfest Style|20056285
🍕|Pizza tartiflette||236|9.2|27|9.7||||Marie|3248830721628
🥘|Tartiflette Claude Léger||96.2|2.8|7.3|6.2|part|300||Claude Léger|3250391899258
🥘|Tartiflette au reblochon de Savoie||160|6.7|11|9.8|part|300||Aldi|4068262056155
🥘|Aligot de Thérondels||175|7.5|11|11|part|250||Cooperative alsace lait|3760152560230
🥘|Gratin dauphinois au crème fraîche & emmental||125|4|11|6.7||||Saveurs De Saison|20057329
🥘|Gratin dauphinois||133|3.8|10|8.2|part|225||Carrefour|3245411442262
🥘|Gratin Dauphinois et Jambon supérieur lentement gratiné au four||149|4.2|12|9.2|part|300||Marie|3248830242390
🥘|Gratin dauphinois à la crème fraîche||67|1.4|9.5|2.3|part|210||Carrefour|3560070749027
🍲|Cassoulet||114.3|8.4|7.1|4.9|part|420||Stéphan|3261830407200
🍲|Cassoulet au confit d'oie||149|9.2|7.5|8.2|part|420||Maison Rivière|3375640001142
🍲|Cassoulet de Castelnaudary au confit d'oie||157|10.4|7.4|8.6|part|840||Maison Rivière|3375640001159
🍲|P'tite Choucroute du Jour||123|5.4|3.3|9.4|part|370||Stoeffler|3235080008531
🍲|Choucroute garnie alsacienne||137|6.1|2.2|11|part|400||Pierre Schmidt|3237550029213
🍲|Choucroute garnie 400g||88|3.6|1.8|6.4|part|400||Claude Léger|3250390105527
🍲|Choucroute garnie boîte de 400g||88|4.3|1.9|6.5|part|400||U|3256222415147
🥩|Bœuf bourguignon||70.6|6.7|6.8|1.4|part|300||Monique ranou|3250391490660
🍲|Bouillon kub pot au feu||240|3.6|32.8|10.3||||Maggi|8585002441041
🍝|QUENELLES LYONNAISES DE BROCHET PUR BEURRE (4x80g) 320g||217|9.3|13|14|part|320||Itineraire de nos regions|3250392195977
🍝|Quenelles de Brochet façon beurre blanc||220|8.4|15|14||||Saint Jean|3266140062392
🍝|Quenelles||207|6.8|18|12||||Maison Truchet|3266140065409
🍝|Quenelles de volaille au naturel||175.1|4.5|10.4|12.5||||Marque Repere|3564700550182
🥘|Ratatouille sans sel ajouté||112|1.1|6|9.3||||Prosain|3335880004266
🥘|Ratatouille tomates aubergines courgettes poivrons||67|1.3|3.3|4.9||||Monoprix|3350031659133
🥘|Ratatouille||65|0.7|3.5|5||||MONOPRIX BIO !|3350031979286
🥘|Ratatouille Kilo||97|1.1|7|7.2||||Naturalia|3700036900301
🍲|Hachis Parmentier à l'Emmental||136|7.4|9.7|7.7|part|300||Lidl Stiftung & Co. KG|20534738
🍲|Hachis parmentier 1kg||119.4|4.7|9.6|6.6|part|250||Monique Ranou|3250390380948
🍲|Hachis parmentier pur boeuf||112|5|9.3|5.8|part|350||Marque Repere|3564700859469
🍲|Hachis Parmentier||124|5.8|10|6.5|part|300||Auchan|3596710484836
🍲|Hachis parmentier||131|4.4|9.1|8.3||||Toque du Chef|4335619134645
🥘|Brandade de morue parmentiere||142|5.5|9.7|9||||Du Goût et c'est tout !|3257630014045
🥘|La Brandade de Morue||470|5.7|1.5|49||||Coudène|3257630068437
🥘|Brandade de morue||112|8.7|8.6|4.5||||Le Grand Lejon|3394610005805
🍗|Confit canard du sud ouest||310|23|0.6|24||||Delpeyrat|3067163648989
🍗|Confit de canard||283|25|0.6|20||||Montfort|3104544016149
🌭|Boudins blancs à la truffe 1,1%||259|9|4|23|part|125||Deluxe|20278991
🌭|Boudin||231|11|3|19|part|125||U|3256220031141
🌭|Boudin noir à l'ancienne - 2x125g||242|1.1|2.8|20||||U|3256222810126
🌭|Boudin noir (2)||299|15|0.8|27|part|110||Biocoop|3462800000791
🌭|Boudins Noirs Aux Oignons X2 Env||272|14|4.6|22||||Bioporc|3483190011747
🌭|Boudins blancs au lait||277|11|2|25|part|200||Bioporc|3483190092098
🌭|Boudin blanc de Rethel||237|12|1.5|20||||Reflets De France|3560070505951
🥪|HERTA Croque-Monsieur Maxi Jambon fromage ss nitrite x2 300G||266.8|12|27|12|part|150||HERTA|3154230800668
🍐|Quiche poireau parmesan||285|8.1|19.3|19.2||||My Pie|3770007763983
🍕|Flammekueche Alsacienne||201|6.1|19.5|10.8|part|250||Saveurs De Nos Regions|20430252
🍕|Garniture Pour Flammekueche||121|6.3|7.2|7||||SCHNEIDER LE GOÛT DE L’ALSACE|3052420930327
🥫|Tapenade aux olives noires pot de 200g||211|1.3|0.8|22||||U|3256226081225
🥫|Tapenade verte 190g||349|1.3|1.3|37||||U|3256228924841
🥓|Terrine poivre vert au soja||96|9.9|5.3|2.8||||Cereal Bio|3175681225046
🥓|Terrine Marine||168|8.4|3.4|14||||Guyader|3276770006192
🥓|Terrine de Campagne, recette traditionnelle||349|13|2.1|32||||Maison prunier|3350240650112
🥓|Terrine au saumon et saumon fumé||157|8.5|4.6|12||||Carrefour|3560071433987
🥓|Terrine de Campagne aux Cèpes||290|15|3.4|24|part|45||Marque Repere|3564700025031
🥓|Terrine de Campagne biologique||306|15|1.1|28||||Auchan Bio|3596710324446
🥓|Terrine végétale légumes de soleil||222|4.5|13|16||||Tartex|4005514085747
🌭|Saucisson Cuit à l'Ail Fumé||271|15|1|23|part|30||Brocéliande|26006758
🌭|Saucisson à l'ail fumé||252|17|0.7|20||||CMI (Carrefour Marchandises Internationales)|3270190208631
🌭|Saucisson Sec d'Ardèche Pur Porc||390|26|1.3|31||||U|3368958712060
🍰|Les Mini Bûchettes, nature||521|31|3|43||||Galibier|3375220200033
🌭|Saucisson sec tranches fines -25% de sel||429|24|3.2|36||||Cochonou|3449865232466
🧂|Mini bâton berger -25% de sel||530|29|4.1|44||||Bâton de Berger Mini|3449865267482
🛒|Mini Sticks||492|26|2.6|42||||Carrefour|3560071464486
🥘|La piperade||96|0.8|1|9.4||||Maison Rivière|3375644007195
🥩|Tripes à la mode de Caen||81|14|0.6|2.5||||Bigard|3273230261924
🥩|Tripes à la sauce catalane||108|15.7|2.5|3.9|part|200||Paul & Louise|3379670016442
🍾|Cidre bouché bio 4 °||44|0|4|0|||1|Bio Village|3564707089647
🍋|Diabolo saveur grenadine||27|0|6.2|0|part|200|1|River|4068262028480
🍋|Limonade LOOK BIO PET 1L||29.6|0|7.4|0|part|150|1|Look|3250391638987
🛒|Limonade 125 cl||36|0|9|0||||Liness|3256860702029
🍋|Limonade Bio d'Antan||40|0|10|0|||1|Vitamont|3289196810069
🍋|Limonade à l'ancienne , Bouteille verre 1L||32|0.5|8|0.5|part|200|1|U|3368952621207
🥤|Citron de Sicile||32|0.5|7.9|0.5|||1|Lorina|3551720029262
🍋|Limonade RIEME||32|0|8|0|||1|Nos régions ont du talent|3564709000114
🛒|Freeway limonade||30|0|7.4|0||||Freeway|4056489009917
🍑|Tic Tac Mixer peche limonade||388|0.1|93.5|0.4||||Ferrero|8000500296578
🥧|Tarte façon tatin mangue-passion||178|3.4|27|5.6||||Picard|3270160822751
🍮|Crème brûlée, à la vanille bourbon et aux éclats de caramel||218|4.1|17|15||||Monoprix|3350033188327
🍮|2 Crème Brûlée||237|4.5|21|15||||Bonne Maman|3608580005469
🥧|Un goût d'enfance - Clafoutis aux griottes||228|4.8|28|10|part|130||Picard|3270160821761
🍫|4 Éclairs au Chocolat||253|6|30|12|part|60||Picard|3270160827398
🍪|12 Macarons||366|7.6|59|11|part|12||Carrefour|3523680481947
🥥|Coconut Macaroons||417|3.4|46.9|22.9|part|225||Lidl|4056489406952
🧁|Financiers aux Amandes||447.2|7.6|51|23|part|25||Chabrior|3250391587698
🧁|Financiers Pur beurre Citron||442|7.9|49|23||||La Vie Claire|3266191109497
🧁|Petits fours, Financiers à la pâte d'amandes||456.8|7.7|53.5|23||||La Maison Du Biscuit|3449610172009
🥤|Santal amande saveur cannelle||43|0.8|5.5|2|||1|Santal|3428273180033
🧂|Infusion de cannelle||1|0.1|0|0||||ETHNOSCIENCE|3760087362664
🧁|Mini canelé||305|5.6|65|2.5|part|15||Deluxe|4335619102569
🍐|Infusion saveur poire, miel, cannelle, gingembre||1|0.5|0.5|0.5||||Deluxe|4335619249806
🍫|Chocolat noir saveur orange bio||554|7.4|44|37|part|18||Côte d'Or|7622210724595
🍮|Mousse au chocolat||154|4.5|18.4|6.7|part|59||Nestle|3023290091586
🍮|Mousse au chocolat noir||348|8|19|26||||Grandeur Nature|3252920039395
🍮|Mousse au chocolat Noir - Recette aux œufs||332|7.6|26|21|part|90||Malo|3278699500058
🍮|Mousse au chocolat au lait||379|6.9|20|29||||La Fermiere|3279231714001
🍮|Mousse au chocolat noir x 2||323|7.5|25|21|part|90||Delisse|3564700880623
🍮|Mousse au chocolat noir||348|8.9|22|24||||Equador|3564706700611
🍮|Mousse au chocolat coco||149|1.5|18|7.3|part|55||Marque Repere|3564706785823
🍫|Mousse chocolat noir bio||314|7.2|25|19|part|70||Bio Village|3564707122108
🍮|Mousse au chocolat noir biologique||328|6.6|23|23|part|70||Auchan|3596710464975
🍮|Mousse au chocolat doux au lait de coco||177|1.4|23.8|8.2|part|55||Andros|3608580166979
🥥|Ritter sport COCOA MOUSSE||567|6.7|50|37||||Ritter Sport|4000417294005
🍮|Mousse au chocolat||159|4.8|21.2|6||||Dia|8480017469236
🍪|Kit Crème Frangipane Galette des Rois||495|13|52|25||||Vahiné|3179142063246
🍪|Galette des rois chocolat||470|6|51|27||||Brioche Pasquier|3256549999641
🍪|Galette des Rois aux Pommes||305|3.4|34|17||||Picard|3270160820788
🛒|Préparation pour crème Frangipane||495|13|52|25||||Vahiné|3179142030330
🍬|Nougat glacés||345|6.2|29.9|21.7||||Picard|3270160585151
🧇|Gaufres au caramel||462|3.1|69.3|19|part|40||Lidl|20031077
🧇|5 gaufres sucrées||453|6.3|54|23|part|55||Tante Odile|26036144
🧇|Gaufres moelleuses||453|5.7|53|24|part|55||Tante Odile|26039893
🧇|Gaufres Fourrées à la Vanille||411|3.6|64|15|part|30||Tante Odile|26052823
🧇|Preparation pour gaufres||336|8|70.3|1.9|part|60||Francine|3068111512222
🧇|Gaufres Hollandaises Fourrage Caramélisé||473|3.5|67|21||||Casino|3222471915400
🧇|Gaufres fourrage au miel - BIO||427|3.7|64|17|part|29.2||Biscuit International|3250391773879
🧇|Gaufres pâtissières aux oeufs frais||438|7.7|49|23|part|41.7||U|3256220178341
🧇|Gaufres Fines à la Chicorée||470|6.7|67.8|18||||Le Moulin Bon|3267620200075
🧇|Gaufres Liègeoises||464|7|54|24||||Le Chalet des Gaufres|3267620300034
🧇|Gaufre liégeoise||443|6.1|53.9|22.1|part|90||Erté|3281322000900
🧇|Gaufres fourrees vanille||421|5|61.3|17.3||||La Dunkerquoise|3438351360608
🧇|5 gaufres liégeoise||472|6.2|53|26||||Eco+|3450971450422
🧇|Gaufres fines||492|7.5|72|19||||Reflets De France|3560070961887
🛒|Chicken Pakoras||192|24.5|6.7|7||||Marks & Spencer|00685184
🍩|320G Beignet Chocolat X 4 Blis||389|7.5|46|18||||Carrefour|3245415141093
🥫|Plateau asiatique 12 pièces + sauces||228|5.7|25|11||||U|3256225426584
🍩|Beignet pomme||403|4.8|43.7|23|part|43.8||Pasquier|3256540010864
🍩|Beignet au Chocolat||385|7.5|47|17||||Carrefour|3523680256217
🛒|Oreillettes||469|6.8|59.3|22.2||||Gozoki|3760061401686
🍩|Beignets de courgettes au parmesan||228|4.7|27|11.3||||L’apéro du chef|3760198780135
🍞|Pain d'épices aux noix Bio||361|3.9|70|6.6||||Vondelmolen|20237998
🍞|Pain d'épices au miel à l'ancienne||332|3|76|0.9||||Apidis|3263629965328
🍞|Les pains d'épices des Gourmets, pur miel 53%||361|3.1|73.1|5.4||||Fortwenger|3279130112892
🍞|Pains d'épices Cœurs / Ètoiles / Bretzels||398|5.8|63.8|12.2||||Fortwenger|3279130922699
🍞|Réconfort thé noir saveur pain d'épices Léa nature||1|0.1|0|0||||Léa Nature|3456300018103
🍞|Apiculteurs Associes Pain D'epices Nature 330G||307|4.9|65.8|1.8|part|330||Coté Miel|3520052501166
🍞|Pains d'epices||392|9.2|57.6|12.7|part|30||Weissella|4003160036519
🍞|Pain d'épices Noix et Dattes Lidl||341|3.6|71|3.9|part|10.7||Deluxe|4056489133490
🍞|Pain d'épices tranché au miel et sucre perlé||328|3.2|75|0.9||||Aldi|4068262100407
🛒|Schoko Lebkuchen||387|6.1|64.9|10.7||||Brink|8710445011821
🍮|Préparation Pour Flan Pâtissier||376|0.8|91|0.6||||France Délices|3507570019564
🥘|Tartiflette au Reblochon de Savoie AOP||134|5.3|9.8|7.8|part|300||La Belle Chaurienne|3245360001107
🥘|Tartiflette||163|6.8|11|9.9|part|300||Carrefour|3245390147943
🧀|Fromage pour tartiflette 30% Mat. Gr.||327|20|1|27||||Marque Repere|3564700385227
🥘|La Raclette Autrement Bonne Nature & Fruitée||331|22|0.5|27||||Entremont|3123931282844
🥘|La raclette spéciale burger||328|23|0.5|26||||CF&R|3176582030111
🥘|Raclette Lover sans croute||328|23|0.5|26||||RichesMonts|3176582088426
🍔|Hamburger a la raclette||259|20|2|19||||Carrefour|3560071533533
🥘|Raclette sans croûte 28 % Mat. Gr.||360|26|1|28||||Marque Repere|3564700604120
🍗|Cordon bleu poulet raclette||206|15|13|10||||Père Dodu|3596690136046
🥘|Aligot de l'Aveyron XXL||175|7.5|11|11||||Saveurs De Nos Regions|4056489513742
🥘|Gratin dauphinois boîte de 425g||69|1.5|10|2.2|part|200||U|3256220065290
🥘|Gratin dauphinois Cote Table||148|3.9|10|9.8|part|280||Marque Repere|3564700423103
🍲|1 boîte Cassoulet (2 Pers.)||105|7.2|9.3|3.6|part|420||Les Légendaires|26021331
🍲|Cassoulet au canard cuisiné avec ses haricots lingots||145|11|7.4|7|part|420||Raynal et Rauquelaure|3021690030051
🍲|Cassoulet toulousain 840g||144.6|8.8|8|7.8|part|420||Monique ranou|3250391591565
🍲|Cassoulet volaille boîte 1/2 420g||103|7.4|8.4|3.5||||U|3256228649218
🍲|Cassoulet William Saurin 4/4x2||114|7.3|8.9|4.7||||William Saurin|3261055938299
🍲|Cassoulet de Castelnaudary au Confit de Canard||144|11|9.2|7||||Audary|3288967428205
🍲|Cassoulet ECO+||102|6.8|9.7|3.3|part|420||Eco +|3450970006347
🍲|Cassoulet aux manchons de canard confits||149|11|6.1|8.2|part|420||Auchan|3596710409686
🍲|Choucroute cuisinée||46|0.6|1.9|3.4|part|500||Stoeffler|3180950007360
🍲|Choucroute royale 400g||95.8|6.7|1.3|6.6|part|400||Monique ranou|3250391648320
🍲|La Choucroute cuisinée||32|0.8|0.6|3.4||||Choucrouterie Meyer Wagner|3544800000206
🍲|Choucroute lacto fermentee||25|1.3|3.1|0.5||||CHOU'DELIS|3544800001739
🍲|Blanquette de veau||82|5.4|6|3.7|part|400||U|3256229033023
🍲|BOUILLON GOÛT Pot-au-feu||5|0.5|0.7|0.5||||Carrefour|3560071472993
🍝|Quenelles fraîches nature||291.4|7.1|18.5|21.5||||Giraudet|3100080003131
🍝|Quenelles de brochet sauce nantua aromatisée Boîte 1/2 de 400g||146|3.7|12|9||||U|3256229033078
🍝|Quenelles Lyonnaises Nature||186|7.4|13|11||||Thiriet|3292590825263
🍝|Quenelles de volaille sauce champignon||134|3.6|12|8||||Marque Repere|3564700415122
🥘|Ratatouille à la provençale bio||54|1.3|4.6|3.1||||La Fourche|3760324840825
🍲|Hachis parmentier||140|6.6|13|6.6|part|300||LA CUISINE DES SAVEURS|2006050137329
🥘|Brandade de morue parmentière||137|5.4|9.4|8.6||||Coudène|3257630437516
🥘|Brandade de morue parmentiere gratinee||148|8|10|8||||La Cuisine du Poissonnier|3456700230501
🥘|Brandade de morue||110|5.2|9.7|6.7|part|250||Marque Repere|3564700339206
🍗|Confit de Canard du Sud-Ouest||310|23|0.6|24||||Delpeyrat|3067162253214
🌭|Saucisse de toulouse et confit de canard aux lentilles||175|11|7.5|11||||La Belle Chaurienne|3245360001626
🍗|CUISSES DE CANARD DU SUD OUEST IGP CONFITES - 430g||305|24|0.1|21||||Itineraire de nos regions|3250391620630
🍗|Confit de canard||261|25.9|0|17.5||||Monsieur De Campagnac|3416954508085
🌭|Véritable andouillette de Troyes||238|18.8|0.2|18|part|150||Nos Régions ont du talent|3564709043555
🌭|Boudin traditionnel Antillais au Piment de Cayenne||169|10|9|10|part|120||Bahier|3180054549001
🌭|Boudins noirs Antillais||160|11|8.5|9|part|120||Carrefour|3245414229297
🌭|Boudins noirs aux oignons||231|11|3|19|part|125||Auchan|3596710170456
🥪|Croque monsieur||194|7.9|25|6.6|part|175||Lidl|20023553
🥪|HERTA Croque-Monsieur Maxi mozzarella CSNx2 310G||262.2|15|23|12|part|155||HERTA|3154230815846
🥪|Les Tranchettes Croque Monsieur à l'Emmental||249|18|6.1|17|part|18.9||Pâturages|3250392450342
🥓|Quiche Lorraine, Lardons et Jambon supérieur fumés||231|8.1|20|13|part|200||Marie|3240782040000
🍕|Garniture pour Flammekueche||110.2|5.3|4.9|7.6||||Schneider|3052420401155
🍕|Flammekueche de Moselle||256|6.4|22|15|part|260||Carrefour|3245390026491
🍕|Flammekueche - Recette alsacienne||244|7.2|28|11|part|175||Auchan|3596710741014
🍪|Galettes bretonnes BIO||496|6.4|67|22||||Casino|3222471834732
🍪|Galettes bretonnes aux pépites de chocolat - 130g||488.8|7.5|66|21|part|16||Chabrior|3250391640768
🍪|12 Maxi galettes bretonnes||495|6.2|67.1|22.1||||Leader Price|3263852669611
🍪|Galettes Bretonnesspécialité de Pont-Aven||512|6|65|25|part|33||Auchan|3596710388134
🥫|Tapenade olives noires tata colette||287|1.9|12|24||||Les Nicois|3760153841765
🥓|Terrine de campagne dorée au four et mousse de canard au Porto||272|15|3.6|22|part|25||Madrange|3180940084449
🥓|Terrine de campagne pur porc||358|12|3.2|33|part|40||Stéphan|3261830214174
🥓|Terrine aux deux saumon||191|17.3|3|12.1||||INTERMARCHE|3302100025554
🥓|La terrine végétale de campagne||169|7|11|10||||Senfas|3412940900048
🥓|Terrine de lapin à la moutarde||248|15.9|2.4|19.4|part|45||Marque Repere|3564700459461
🥓|Terrine Végétale - Herbes de Provence||201|4.5|10|15||||Tartex|4005514085181
🌭|Saucisson de Lyon (2 x 7 tranches)||241|14|1.5|20|part|125||LE PORC FRANCAIS|3250390824596
🌭|LS Saucisson sec 32 tranches 100g||379.2|25|2.3|30|part|30||Monique ranou|3250391251889
🌭|Le saucisson généreux||410|25|3.4|33||||Cochonou|3449865389399
🌭|Véritable rosette de Lyon||363|29|1|27||||Nos Régions ont du talent|3564709020457
🌭|The Original - Saucisson sec fumé||511|25|1|45||||Bifi|4251097400884
🥩|Tripes à la mode de caen||117|20|0.6|3||||Les cuisinés du bocage|26021058
🛒|Coq au vin 400g||66|6|3.8|3.2|part|400||Claude Leger|3250391639168
🛒|Coq au vin boîte 1/2 400g||88|9|6.2|2.7|part|400||U|3256229033016
🍾|Vinaigre de cidre non filtré et non pasteurisé||3|0.1|0.6|0.1|||1|Vinor Bio|3182384011234
🍾|Cidre bouché breton doux 2 %||25.2|0|6.3|0|||1|LECLERC SCAMARK|3564700002162
🥤|Orangina Sans Sucre||5|0|0.7|0.1|part|200|1|Orangina|3124480200303
🍋|Limonade artisanale||30|0|7.4|0|||1|OGEU|3119073206671
🍋|Limonade artisanale 42 cL||34|0|8.4|0|||1|Lorina|3551720026841
🍋|Limonade||32|0|8|0|||1|Lorina|3551720042889
🍋|Limonade Ramune||40|0.5|11|0.5|part|200|1|Kimura|4972842330026
🍋|Concentré saveur Limonade Zéro (+50% gratuit)||0|0|0|0|||1|Sodastream|8719128110172
🍮|La laitière saveur crème brulée||196|1.2|36|5.1|part|54||Nestle|3274664225704
🍮|Crème Brûlée Vanille Bourbon||218|4.1|17|15||||U|3368958510109
🍫|Chocolat au lait fourrage saveur crème brûlée||546|8.1|54.8|32.5||||Lidl|4056489842729
🍮|Skyr Crème brulée||77|9.5|4|2.4||||Isey|5690845001048
🛒|Mini-pots façon Paris-Brest||257|5.8|29|13||||Picard|3270160731626
🌰|Le plaisir aux noix||446|8.3|46|25||||Ajinomoto Foods Europe|3760197635856
🧁|Financiers au citron pur beurre||425|8.3|50|21||||Bonneterre|3396410214524
🍝|Quenelles de veau sauce financière||136|3.5|12|8.2|part|200||Marque Repere|3564700474402
🧁|Financiers||445|8.6|46|24|part|25||Schar|8008698040423
🧁|12 Mini-Canelés de Bordeaux||292|5.3|59.8|3.1||||Deluxe|20430757
🍮|Riz au lait à la cannelle||136|3.7|25.9|3.7||||Teurgoule de janville|3479571000011
🍲|Velouté De Pomme Cannelle||76|0.3|18.2|0.2|part|125||Cazaubon|3760074310142
🧂|Pâtisserie Danoise à la Cannelle||406|5|55|18|part|33||Patisserie|8714065110650
🍮|Dessert Île flottantes aux œufs extra frais||126|4.7|22.3|2||||Auchan|3596710009985
🍫|Croquant chocolat||480|8.2|34|34||||Picard|3270160583911
🍫|ROYAL CHOCOLAT sur lit de praliné||390|7.3|35|24|part|85||Carrefour|3560071018528
🍮|Mousse au chocolat au lait x 4||174.8|4.8|22|7.2|part|60||Delisse|3564700281338
🍮|Liégeois chocolat BIO||154|3.4|18|7.5||||Auchan|3596710459629
🍨|Profiteroles glacées||232|5.5|26|12|part|226||Picard|3270160658725
🍪|Galette des rois frangiPAB||424|7|34|29||||Auchan|2030500476942
🍪|Galette des Rois fourrée à la pomme||389|4|50|19|part|67||Brioche Pasquier|3256540001121
🍪|Galette des rois chocolat noisette||423|6.2|36|28||||Picard|3270160822713
🍪|Galette des rois frangipane||458|7|46|27||||Aldi|4068262022105
🍬|Nougat à la pistache||417|5|77|9.5||||Le Confiseur De Provence|3105560133803
🍧|Sorbet Abricot-Nougat||238|3.2|34|9.1||||Picard|3270160738212
🍬|Dark Nougat Croccante||573|6.1|45.8|38.2||||Vivani|4044889002553
🍬|Nougat Gourmet - yoghurt red fruits & honey||415|7.6|65|13||||VanHest|5203937026173
🍫|Chocolat noir Suisse avec nougat (10%) au miel et aux amandes||537|6.3|50|32|part|37.2||Toblerone|7622210612939
🍗|Nuggets végétaux beignet de blé||255|11|19|14||||U|3256220201445
🍩|Beignets de calamar à la romaine||206|6.6|27.3|7.3||||Pescanova|3567894192008
🍩|Beignets de Calmars||169|6.7|20|6.6|part|150||Auchan|3596710450503
🍩|Mini beignets x12||424|8|47.5|23||||POZZ|3760008859945
🍞|Pain d'épices spécial foie gras à la figue||322.2|4.6|71|2.2||||Labeyrie|3033610030140
🍞|Pain D'Épices Pur Miel 55% Miel||329|2.9|76|0.8|part|40||Bisson|3760005045013
🍞|Pain d'épices avec sucre perlé||331|3|76|0.9||||Vondelmolen|5410383020079
🍮|Flan pâtissier 4x100g||121.3|4.7|16|4.1||||Pâturages|3250391522828
🧀|Fromage pour tartiflette||327|20|1|27||||Etoile d'Or|20128241
🥘|Idées raclette - Classique/Chèvre||328|23|0.5|26||||RichesMonts|3176582016351
🥘|Raclettes le rustique trance||328|23|0.5|26||||Le Rustique|3176582078038
🥘|Plateau Raclette||328|23|0.5|26||||RichesMonts|3176584511007
🥘|La Raclette Classique (26% MG) Format familial||328|23|0.5|26|part|27||RichesMonts|3176584514008
🥘|Raclette||331|22|0.5|27||||U|3256224333289
🥘|Raclette Bacon Pommes De Terre||266|9.6|31|11||||Daunat|3367651010213
🥘|Raclette nature 26%mg||331|23|1|26||||Marque Repere|3564700021682
🥘|Raclette Fumée||331|23|1|26||||Marque Repere|3564700787274
🧀|Tranches de fromage fondu à la raclette pour burger x 8||240|19|0.5|18|part|18.8||Marque Repere|3564706511187
🥘|Raclette classique||330|23|1|26||||Milbona|4056489107972
🥘|Gratin dauphinois||77|1.4|11|2.7|part|850||William Saurin|3049580557013
🥘|Gratin dauphinois au jambon pointe de muscade||157|6.9|17|6.3||||Régal du Four|3181580284343
🥘|Mini gratin dauphinois 4x120g 480g||127|4.6|11|6.8|part|120||U|3256225430512
🥘|Mini gratins dauphinois||130|3.5|13|6.7|part|120||Marque Repere|3564700458594
🥘|Gratin dauphinois||129|3.6|10.8|7.7||||Toque du Chef|4056489563891
🍲|Cassoulet à la graisse de canard||118|9.4|7.2|4.6||||Casino|3222473272112
🍲|Cassoulet pur porc||121|7.8|8.7|5.3|part|420||Claude Léger|3250391459643
🍲|Cassoulet - Charcuterie Pur Porc||110|8.1|7.8|4.3|part|420||U|3256221976885
🍲|Cassoulet||116|7|11|4.1|part|420||Relais Gourmand|3261831200251
🍲|Cassoulet au manchon de canard confit||149|11|6.1|8.2|part|420||Auchan|3596710409679
🍲|Cassoulet||107|7.7|7.2|4.6||||Auchan Bio|3596710514601
🍲|Choucroute au naturel BIO||11|0.4|0.7|0.2||||Nutriform|3022820007837
🍲|Choucroute garnie d'Alsace||133|5.4|4.5|9.9|part|350||STOEFLER|3180950016904
🍲|Choucroute garnie 800g||84.8|3.6|1.8|6.4|part|400||Monique ranou|3250390001461
🍲|Choucroute garnie Boîte de 800g||88|4.3|1.9|6.5|part|400||U|3256222415154
🍲|Choucroute garnie alsacienne , 390g||131|6.6|2.6|10||||U|3368951464607
🛒|Daesang Mat Kimchi||43|2.2|6.7|0||||Jongga|8801024190225
🥩|Boeuf Bourguignon et Ses Pommes de Terre||78|6.4|7.7|2.1||||Marque Repere|3564700505281
🍲|Bouillon de pot au feu dégraissé 12 x 10 g||204.2|14|25|5.2|part|10||Marque Repere|3564700551639
🍝|Quenelles à la Lyonnaise Brochet||208|8|14|13||||Ecochard|3153571012310
🍝|Quenelles de volaille||150|3.7|12|9.3||||Carrefour|3560071528508
🍝|6 Quenelles nature||205|6.4|15|13|part|240||Marque Repere|3564700698877
🥘|Légumes ratatouille||19|0.8|2.1|0.2|part|200||U|3256224701156
🥘|Ratatouille Niçoise, 375 Grammes, Marque Cora||35|0.9|4.5|1.2|part|185||Cora|3257980120595
🥘|Ratatouille Niçoise||47|1.4|5.1|2||||Leader Price|3263851379313
🥘|Ratatouille cuisinée au piment d’espelette||64|1.7|6.8|2.8|part|120||Picard|3270160864829
🥘|670g ratatouille||89|1.2|4.8|6.9||||Danival|3431590000113
🥘|Ratatouille||34.9|0.9|4.5|1.2||||Prix Mini|3660992022663
🥘|Ratatouille bio||62|1.1|6.6|3.1||||Freshona|4056489614050
🍲|Hachis parmentier||97|6|7.3|4.5|part|300||Monique Ranou|3250391134236
🍲|Hachis Parmentier||125|8.6|11|5.2||||Thiriet|3292590877606
🍲|Hachis parmentier||122|6.3|9.6|6.2||||Lidl|4056489138051
🍗|Confit canard 1,350g||308|24|0.5|24||||Delpeyrat|3067163623245
🥩|Foies de volaille confits||163|20|0.7|8.9||||U|3256224621232
🥘|Poêlée Périgourdine||155.6|6.1|14|7.8|part|300||Leader Price|3263859842413
🍗|Confit de canard et saucisses de Toulouse||164|11|7.6|9.4||||Maison Rivière|3375644009472
🍗|Volandrie, gésiers de canard confits||206|25|0|12||||Marque Repere|3564706766808
🌭|Boudins blancs aux morilles||259|9|4|23|part|125||Deluxe|20290665
🌭|Boudin blanc nature - x3, 375g||281|9.7|4.1|25|part|125||U|3256220031134
🌭|Boudins Noir aux Oignons à la Farine de Froment||193|12|7.3|13||||Le Père Benoît|3295216000105
🌭|Boudin Noir Traditionnel aux Oignons||237.6|12|3.4|19.2|part|125||Monoprix|3350030147891
🌭|Boudins noirs aux oignons||230|12|3.3|19|part|125||CMI (Carrefour Marchandises Internationales)|3560070936588
🥪|Croque monsieur - Fromage fondu||280|14|5|23||||Le Paturon|26016016
🥪|Croque-monsieur poulet||261|13|29|10||||Herta|3154230800637
🥪|Croque-Monsieur||261|1|24|13||||U|3256224902898
🛒|Tendre croc'||255|11.4|26.1|11.3||||Herta|7613036278621
🛒|Quiche lorraine 400g||251.6|8.6|20|15|part|200||Monique ranou|3250391740864
🐟|Quiche Saumon||243|11|19|14||||Carrefour|3273230245702
🍕|Flammekueche fromage blanc Lardons & oignons||241|7.1|30|10|part|175||Carrefour|3560071012502
🍪|Galettes Bretonnes||479|6|70|19||||Biscuits Poult|3045470037115
🍪|Galettes bretonnes||485.9|7|68|20||||Belle France|3258561020228
🍪|Galettes bretonnes pur beurre||479|6|70|19||||Monoprix|3350031923081
🍪|Les Galettes BRETONNES||478|6.5|67|20|part|15.6||Carrefour|3560070712519
🍪|6 Galettes Bretonnes de blé noir||169|5.8|31.2|1.4|part|50||Auchan|3596710026395
🥫|Tapenade Verte||173|1.4|3.8|16||||Hacienda Del Sabor|2006050031566
🥫|Tapenade verte||174|1.5|0.4|18||||Cruscana|3253331501020
🥫|Tapenade verte||209|1.3|4.1|20||||Puget|3265470071197
🥫|Tapenade verte||247|1.7|2.3|25||||Carrefour|3560070614868
🥓|Terrine de saumon et fondue de poireaux||225|12|6.3|17||||Ocean Sea|20103798
🥓|Terrine de campagne à l‘ancienne||329|12.7|2.1|30||||Chef|20289881
🥓|Terrine légumes du soleil||222|4.2|13|16||||Bjorg|3229820788760
🥓|Tranches Terrine de saumon x2 - 120g (ex 3250390627821 - 140g)||182|8.8|4.8|14|part|60||Odyssée|3250393456558
🥓|Terrine chocolatée aux noisettes et pétales de maïs||526|6.5|58.1|29.7||||La Rilletta|3256872985113
🥓|Terrine de canard au poivre vert||261|15|2.7|21||||Mère Lalie|3270270007758
🥓|Terrine campagne piment Espelette||308|15|1.2|27||||Biocoop|3275411808010
🥓|Terrine aux noix de St-Jacques||169|8.8|4.1|13||||Guyader|3276770235745
🥓|Terrine aux noix de st Jacques||185|10|1.6|15||||Monoprix|3350033929654
🥓|Terrine de campagne au piment d'espelette label rouge 180g||303|16|1.2|26||||U|3368959420391
🥓|Terrine végétale de campagne aux 5 baies||170|7|11|10||||Senfas|3412940900055
🥓|Terrine Forestiere||300|14|0.9|26||||Hénaff|3537580700527
🥓|Terrine Bretonne||313|15|2.4|27||||J. HÉNAFF|3537580704983
🥓|Terrine de campagne||316|14|3|28|part|30||Carrefour|3560071243012
🥓|Terrine de canard au poivre vert||284|14|3.4|24|part|45||Marque Repere|3564700025079
🥓|Terrines aux noix de saint jacques||167|10|2|13||||Ronde des Mers|3564706780170
🥓|Terrine Végétale||156|13|9.2|6.6|part|30||Nüri|3770019740316
🌭|Rosette de Lyon - x12 tranches, 100g||361|24|1|29|part|8.3||U|3256225433117
🌭|Spécialité de Saucisson Sec - 320g||236|43|1.4|6.5||||U|3256228198051
🌭|Saucisson Sec de Montagne Label Rouge - 250g||385|25|1.4|31||||U|3256229528642
🛒|Grelots Nature||477|36.2|1.9|36.1||||Bastides Salaisons|3275560110019
🌭|Mini saucissons secs nature||528|29|4.1|44|part|25||Monoprix|3350030148003
🌭|Saucisson cuit à l'ail à l'ancienne fumé au bois de hêtre 250g||226|19|0.8|17||||U|3368954600286
🌭|Saucisson excellence des saveurs||277|36|4|13||||Henri raffin|3375220032009
🌰|Le Bâton de Berger Noisettes||487|24|3.2|42||||Justin Bridou|3449851140553
🌭|Saucisson||327|38.5|1.7|18.5||||Saint Agaûne|3450160005488
🌭|Saucisson sec pur boeuf||375|28.4|3.3|27.6||||Isla Délice|3512690000675
🌭|Saucisson nature bio 200g CC||338.3|25.5|0.1|26.2||||Biocoop|3760121218247
🌭|Saucisson cuit fumé a l’ail||217|19.8|0.5|15.4||||Saint Alby|4056489360292
🛒|Prince||467|6.3|69|17|part|20||LU|7622210449283
🍞|Pain de mie grandes tranches Seigle & Graines 500g||297|12|37|9.6|part|35.7||La Boulangere|3760049798609
🍞|Pain de mie Bio grandes tranches à la farine complète 500g||268|8.1|47|4.2|part|35.7||La Boulangère|3760049790214
🛒|Skyr nature 0%||57|9.5|3.6|0.5||||Yoplait|3329770077003
🌻|Sésame||423.3|11|63|18|part|11.5||Gerble|3175681308190
🛒|Menguy's Peanut 100%||610|28|13|48||||Menguy S|3327272107969
🌰|Cruesly mélange de noix||462|8.5|57|19|part|45||Quaker|3168930010265
🛒|Fibres||333|12|47|5|part|10||Wasa|7300400481588
🥪|Tartines craquantes au sarrasin imp||388|13.4|75|2.8||||Ekibio|06175700
🧈|Pur beurre de cacahuète||628|27|12|51||||Jardin Bio Etic|3760020507350
🍫|Excellence Noir Prodigieux 90% Cacao||592|10|14|55|part|10||Lindt|3046920029759
🛒|Authentique||336|9|62|1.5|part|11.4||Wasa|7300400481595
🍫|Excellence 85% cacao||584|12.5|22|46||||Lindt|3046920022606
🛒|Nutella||539|6.3|57.5|30.9||||Ferrero|3017620422003
🛒|Carré frais 0% 200g||84|16|4.5|0.3||||Elle & Vire|3480341000674
🍞|Pain de mie Bio grandes tranches céréales & graines 500g||303|8.6|46|8.3|part|35.7||La Boulangère|3760049794298
🛒|Nutella||539|6.3|57.5|30.9||||Nutella|3017620425035
🛒|14 Maxi Tranches complet sans sucres ajoutés||264|8.5|42|5.2|part|39.3||Jacquet|3029330022428
🥪|Tartine de campagne||272|8.9|43|6.5|part|37.5||la Boulangère|3760049791006
🛒|Nocciolata||544|8.1|54|32||||Rigoni Di Asiago|8052575090230
🍞|Pain de mie american sandwich complet sans sucres ajoutés 600g||280|7.7|43|6.8|part|42.9||Harrys|3228857002344
🛒|Noir Intense||566|9.5|35|41|part|10||Lindt|3046920022651
🍫|Fourrés Chocolat Noir||476|7.6|66|19|part|50||Bjorg|3229820100234
🍞|Pain grillé complet sans sucres ajoutés||400|13|68|6.6||||Krisprolls|7311070032611
🥫|Sauce pesto avec basilic||492|4.7|11|47|part|47.5||Barilla|8076809513753
🍫|Croustillant Chocolat||433|9.7|62|14|part|60||Bjorg|3229820160672
🛒|Rigoni di Asiago - Nocciolata bio||544|8.1|54|32||||Rigoni di Asiago|8052575090254
🛒|Carré Frais||193|12|2.5|15|part|25||Elle Et Vire|3480341000636
🧀|Fromage à tartiner Nature fouetté MADAME LOIK - 180g||252|5.9|3|24||||Paysan Breton|3412290070101
🛒|Figues et son||450|9.6|55|18|part|8.4||Gerble|3251490332080
🛒|Jben||235|8|3.5|21|part|160||Jaouda|6111242106949
🍞|Pain de mie seigle Sandwich Harrys sans sucres ajoutés||294.1|10.9|39.2|8.1|part|35.7||Harrys|3228857002245
🍫|Be Nuts ! - Pâte à tartiner Cacahuète||614|21|20|49||||Andros|3608580124047
🥫|Pesto rosso||329|3.8|12|29|part|200||Barilla|8076809523547
🍎|Pomme Noisette||457|10|63|17||||Gerble|3175681851849
🍫|Pâte à tartiner noisettes et cacao||551|6.7|53|34|part|10||Bonne Maman|3608580065340
🛒|Frozen Salmon Fillets||344|13|65|1.9|part|40||SPORTYFEEL|13356194
🍟|Chips de lentilles saveur fines herbes||453|13|55|19|part|30||Vico|3336971805021
🛒|Cioccolato Fondente||554|11.5|19.9|44.2|part|12.5||J D Gross|20995553
🥣|Barre de céréales protéinés||489|25.6|27.5|28.3|part|40||Nature Valley|8410076610737
🥪|Tartines craquantes quinoa - pois chiche sans gluten||378|9.6|79|1.6|part|23||Jardin Bio|06153153
🛒|Tuc Original||482|8.3|67|19|part|30||Mondelēz|5410041001204
🥣|Muesli raisin,datte,figue||352|11|59|5.8|part|60||Bjorg|3229820129488
🍪|Biscuit raisins||74|1.4|11|2.4|part|16.9||Gerble|3175681851856
🥔|Be Nuts 100% Purée Cacahuète||628|27|15|49|part|5||Andros|3608580157885
🌻|Complet & Graines||241|12|36|3.7|part|38.4||La boulangere|3760049799408
🍪|Biscuit lait chocolat||457|8.5|65|17|part|230||Gerble|3175680011534
🍞|8 Pains au lait frais Bio 280g||345|9.3|51|11|part|35||La Boulangère Bio|3284230011884
🛒|Wasa||338|9|62|1.5|part|8.8||Wasa|7300400481571
🛒|100% mie complet||248|7.6|44|4.4|part|25||Harrys|3228857000166
🐟|Sardines Huile d'Olive Vierge Extra||227|23|0|15|part|41||PARMENTIER|3019081238643
🥪|Wasa tartine croustillante complet 260g||333.3|9|60|1.5|part|12.9||Wasa|7300400482844
🥣|Cracotte Céréales Complètes||377|11|73|3.1|part|7.3||LU|3041090063206
🍞|Pain de mie grandes tranches Toastiligne complet||222|10|40|1.1|part|38.4||La boulangere|3760049790252
🛒|Nutella Plant-Based||534|6.8|53.4|31.8|part|15||Ferrero|8000500426494
🧈|Beurre bio cacahuète||622|26|13|50||||ETHIQUABLE|3760091727732
🍞|Pain complet tranché lidl||97|3.1|16.1|0|part|37.5||Maître Jean Pierre|4056489007180
🍪|Cookie cacao pépites Sans Sucre||414|8|61|18|part|10.8||Gerble|3175681105423
🌰|Saveur amande||471|10|61|19|part|8.4||Gerble|3175681302679
🥪|Wraps blé complet extra-moelleux x 6||293|9.1|47.8|6|part|58||Old El Paso|8410076470812
🛒|La gâche tranchée||341|8.1|49|12|part|33.5||La Fournée Dorée|3587220002252
🍞|Pains au lait||353|8.6|55|11|part|35||Brioche Pasquier|3256540000698
🛒|Weetabix||362|12|69|2|part|37.5||Weetabix|5010029000023
🥓|Jambon à l'étouffée sans nitrite||109.2|21|0.9|2.4|part|35||HERTA|3154230809869
🍪|Biscuits Soja Figue||457|12|56|19|part|16.9||Gerble|3175681851863
🥪|Tartines céréales & graines 450g||298|10|39|10|part|37.5||La Boulangère|3760049796384
🛒|St Môret||205|8.3|3|17.8|part|20||St Môret|3272770098090
🥣|Muesli avoine chocolat bio||386|12|63|8.8||||Bjorg|3229820769165
🍫|Cruesli Chocolat noir||455|8.1|57|19|part|45||PEPSICO FRANCE|3168930010906
🍗|Blanc de poulet sans nitrite, avec 25% de sel en moins||103|21|0.5|1.9|part|40||Fleury Michon|3095757697105
🥣|Beau & bon Céréales & graines||286|12|42|6.5|part|22.9||Harrys|3228857001194
🛒|Le blanc nature 900g araai||234.7|4.9|4.9|23.5||||Le Berger|6111246721940
🍪|Biscuits NUTELLA Biscuits Noisettes et Cacao x22 - 304g||515|7.9|64|24.8|part|13.8||Ferrero Technical Services Srl|8000500310427
🧈|Beurre de cacahuètes||103|4.6|1.8|8.3||||LIDL|4056489620938
🥣|Granola L'Original||488|5.9|62|23|part|12.5||LU|7622210601988
🍫|Goûter pépites de chocolat||451|7.3|67|16|part|20.8||Gerble|3251490307002
🍫|Pâte à tartiner aux noisettes francaises et cacao||552|8.6|56|33|part|15||Lucien Georgelin|3330720237361
🧀|Fromage à tartiner Nature fouetté MADAME LOIK - 320g||252|5.9|3|24||||Paysan Breton|3412290070071
🥫|Maille Moutarde Fine de Dijon L'Originale Bocal 360g||144|7.6|2.6|10|part|10||Maille|8720182556738
🍪|Biscuits pavot citron||463|9.4|62|18|part|12.5||Gerble|3175681066632
🍪|Biscuit complet au germe de blé||440.5|9.5|65.5|14.3|part|8.4||Gerble|3251490320001
🥣|Muesli Superfruits Raisins, cassis, cranberry, myrtille||358.6|12|60|6|part|70||Bjorg|3229820782560
🍞|Pain de mie grandes tranches 7 cereales||290.7|10.4|38.5|9.4|part|37.5||Maître Jean Pierre|4056489235798
🍟|Chips de lentilles saveur tomate mozza||452|13|54|19||||Vico|3336971805038
🌰|Noisettes & cacao||522|5.4|60|28|part|15||Poulain|16256163
🥪|Tartines craquantes Sarrasin||362|11|72|2.3|part|23||NATURENVIE|3760020508012
🥣|Céréales Corn Flakes Original||376.7|7|84|0.9|part|30||KELLOGG S PRODUITS ALIMENT SAS|3159470000120
🛒|Nutella 750g||533.3|6|57.3|30.7|part|40||Ferrero|80176800
🫐|Cranberry saveur amande||436.4|7.3|68.2|13.6|part|11||Gerble|3175681257542
🍫|Fourrés Chocolat au Lait||460|7.5|67|20||||Bjorg|3229820181950
🥥|Nature Noix de Coco||54|3.9|2.3|2.9||||Alpro|5411188119098
🍚|Crunchy avoine et miel||467|8.7|64.3|18.1|part|42||Nature ValleyGeneral Mills|8410076601131
🍎|Goûter 4S Saveur pommes||84|1.4|12|3.1|part|18||Gerble|3175681209282
🛒|Figolu||399|4.7|73|8.1|part|32||LU|7622201133337
🛒|Extra Dark 85%||588|10.5|21.2|48.1|part|20||LIDL|4056489366461
🛒|Craquotte au froment||389|11|78|2.7|part|7||LU|3041090063114
🥣|POM'POTES Compotes Gourdes Pomme Nature 1x90g||57|0.5|12|0.6|part|90||Pom' Potes|3021769505602
🥪|Tartines craquantes sarrasin||370|12|75|1.7||||Céréal Bio|3175681037854
🛒|Chocapic||384|8.5|73.8|4.4|part|30||Nestle|3387390123210
🍫|Excellence Noir Subtil Doux 70% Cacao||610|6.9|33|48|part|10||Lindt & Sprüngli|3046920029780
🍟|Chips simplement salées||476|6.2|49|27|part|30||Tyrrells|5060042641000
🍚|Crunchy Avoine & Chocolat Noir x 5 x 2 barres de 21 g||473|8.7|61.5|19.8|part|42||Nature Valley|8410076601148
🥪|Tartines Bio quinoa & graines 450g||314|9.1|42|11|part|37.5||La Boulangère Bio|3760049798029
🍇|Goûter aux raisins||432|9.4|64|14|part|18||Gerble|3251491787810
🍞|Pain de mie grandes tranches Toastiligne céréales & graines 500g||247.4|11|42|2.9|part|38.4||Boulangère|3760049795479
🍪|Biscuits 3 graines Kasha, Sésame, Pavot||448|9.5|60|17||||Gerble|3175681257535
🍫|Chocolat noir 85% Madagascar||615|9.6|19|52|part|10||Ethiquable|3760091722508
🥫|Tomato Ketchup BIO||112|1.4|25.3|0.1||||Heinz|8715700407760
🍫|Chocolat noir extra fin traditionnel 78%||576|10|24|46||||Lindt|3046920010047
🍟|Chips de lentilles saveur oignons caramelisés||452|13|54|19|part|30||Vico|3336972109104
🍞|Pain de mie grandes tranches Avoine & Graines 500g||274|12|33|9.1|part|35.7||La BOULANGÈRE|3760049798845
🛒|Petit Yoplait||87|9|4.1|3.8|part|60||Yoplait|3329770051072
🧀|Original Philadelphia - Spécialité fromagère pasteurisée||226|5.4|4.3|21|part|30||Mondelez Schweiz GmbH|7622300441937
🛒|P'tit Nature Complet||416|7.6|70|10||||Bjorg|3229820021027
🥪|Wraps||301.7|9.1|53.2|5.2|part|58||GENERAL MILLS IBERICA S.A.U.|8410076472953
🍫|Country Crisp - Chocolat noir 70% cacao||446|8.8|66|15|part|550||Jordans|5010477348395
🧈|Menguy's Beurre de cacahuètes creamy||629|25|12|52||||Menguy S|3327272107259
🛒|Country crisp||463.6|11|59|20||||JORDANS|5010477369819
🥪|American sandwich Céréales||278|9|42|6.5|part|39.3||Harrys|3228857002221
🍗|Blanc de poulet 100% filet||116.7|21|0.5|1.6|part|32.5||Fleury Michon|3302740058660
🍞|Pain de mie american sandwich complet sans sucres ajoutés maxi 900g||280|7.7|43|6.8|part|42.9||Harry's|3228857002351
🥪|American sandwich nature||283|7.4|47|6|part|39.3||Harrys|3228857002184
🫚|Gingembre saveur citron||446|8|66|15|part|11||Gerble|3175681257566
🍞|Pain de mie 100% mie nature||266|7|48|4.3|part|25||Harrys|3228857000852
🫘|Houmous extra - Pois chiches français & graines de sésame||317|6.9|8.7|26.8||||LABEYRIE FINE FOODS FRANCE|3292070005161
🍪|Sablés Anglais L'Original||483|7|63.6|21.3|part|14.7||Mcvitie S|5000168198491
🛒|Le nature||161|7.6|15.7|7.5||||Jaouda|6111242100206
🍚|Avoine complete||442|9.1|64|15||||Bjorg|3229820794532
🥤|Arome MAGGI - Bouteille 250g||69|9.8|6.5|0.5|||1|Maggi|3033710084913
🍫|Nocciolata - Pâte à tartiner au cacao et noisettes||545|5.4|55|33|part|2||Rigoni di Asiago|8052575090292
🛒|Le bon paris||112.8|22|0.8|2.4|part|35||HERTA|3154230810131
🍫|Excellence 85% Cacao Rich Dark||584|12.5|19|46||||Lindt|3046920028363
🥣|NESTLE CHOCAPIC BIO Céréales - Boite de 375g||390|9.1|71.7|5.6|part|30||Nestle|7613036669146
🍬|Protein Caramel salé Cacahuètes||497|26|26.6|29.7|part|40||Nature Valley|8410076610744
🛒|Skyr||57.5|10|3.9|0.2|part|120||Danone|3033492056603
🍫|NAKD Protein Cacao Noisette - 135g (3x1p)||424|16|33|22|part|45||Nakd.|5060088700112
🧂|Le Supérieur -25% de Sel - Conservation sans Nitrite||115|22|0.5|2.8|part|35||Fleury Michon|3302740047404
🍞|Biscottes 6 Céréales||392.9|13|67|7.6|part|44.1||Heudebert|3392460480827
🍞|Biscottes Sans sucres ajoutés Blé complet||384|14|62|6.2|part|33||Pasquier|3182180001996
🍚|Petit Déj' Fruits Rouges à l'Épeautre||458|8.7|64|17|part|14.7||Gerble|3175681290440
🥤|Sauce Soja - Kikkoman||77|10|3.2|0|part|10|1|Kikkoman|8715035110106
🧄|Carré Frais 0% Ail & Fines Herbes||85|16|4.5|0.3|part|25||Elle & Vire|3480341000704
🍫|Excellence Noir Absolu 99% Cacao||567|14.2|9|49|part|2.4||LINDT SPRUNGLI SAS|3046920028721
🍪|Cookie Chocolat saveur noisette Sans sucres||445|8|64|20|part|10.8||Gerble|3175681290297
🛒|Le Goût Primeur format familial||205|8.3|3|17.8|part|20||Savencia|3272770097642
🍪|Le cookie Chocolat Noisette||506|6.7|58|26||||Bjorg|3229820004334
🍞|Pain complet 3 céréales||196|5|32|2.9||||Bjorg|3229820019192
🥣|Muesli Croustillant Noix de pécan & noix du Brésil||420|11|62|11|part|45||PEPSICO FRANCE|3168930009795
🥪|Fines Tartines farine de Seigle||224|7.1|41|1.6|part|55.6||Jacquet|3029330004240
🫐|Country Crisp 4 Baies||432|9.1|67|13|part|45||Jordans|5010477348517
🌿|Basilico||64|1.6|7.6|2.6||||Barilla|8076809513722
🛒|Tonik||504|4.3|72|22|part|23||Tonik|6111031005064
🍞|Petit Pains Grillés Blé complet||450|10|66|10||||Maître Jean Pierre|4056489039518
🍫|Belvita Petit Déjeuner Chocolat||439|7.9|66|14|part|12.5||LU|7622210713780
🥭|Sans Sucres Ajoutés* Mangue||59|3.7|5.3|2.1||||Alpro|5411188125808
🧀|Fromage à tartiner Nature sel réduit -25% MADAME LOIK - 150g||252|5.9|3|24||||Le Fromage Fouetté Madame Loïk|3412290070385
🍫|Goût chocolat||463|6.5|69|17|part|18.1||BN|3061990143365
🥗|Mon Taboulé Oriental||183|4.5|25|6.7||||Pierre Martinet|3281780893915
🍫|Pâte à tartiner cacahuètes et cacao||575|12|42|39||||Bonne Maman|3608580142966
🛒|Kinder bueno||575|8.6|52|37|part|43||Kinder|80052760
🛒|Crunchy oats&honey||452.4|8.6|64.3|18.1|part|42||Nature Valley|8410076801180
🛒|Kéfir||53.6|3|4.8|2.5||||Jaouda|6111266963207
🌰|Barres de fruits secs & noix Myrtilles||371|7.1|54.3|13|part|35||Nākd|5060088707685
🛒|Krisprolls complets sans sucres ajoutés||400|13|68|6.6|part|13||KRISPROLLS|7311070032598
🥫|Tomato Ketchup||102|1.2|23.2|0.1|part|10||Heinz|87157215
🌰|Mélange de Noix & Fruits Secs||497|11.2|40.9|30.4|part|30||Alesto|20815394
🛒|Grilletine au froment sans sucres ajoutés||425|13|68|9.6||||Brioche Pasquier|3182180001477
🥫|Panzani sauce pesto basilic 200g||312|3.6|8.3|29||||Panzani|3038354199603
🛒|Heudebert Fibre +||384|15|63|5.7|part|8.8||Heudebert|3017760363990
🛒|Le goût primeur - Ligne & plaisir||132|10|5|8|part|51||St Môret|3272770096942
🥫|Mayonnaise Classique à l'huile de colza||650|1|2.8|70||||Lesieur|3011360030498
🍫|Excellence Noir Subtil Doux 70% Cacao||566|9.5|35|41|part|12||Lindt|3046920028004
🥫|Amora Moutarde Forte Verre 430g||145|7.7|2.7|10|part|10||Amora|8720182460721
🍞|Pain grillé complet||387|12|71|4.9|part|41.6||Pelletier|3017760542890
🍚|Crousti' Avoine Chocolat||420|10|63|12||||Bjorg|3229820786605
🛒|St Moret ligne et plaisir||130|10|5|8||||St MÔret|3272770095334
🥫|AMORA Ketchup 5 Ingrédients Flacon Souple 468g||74|1.5|15|0.5|part|15||Amora|8710522922019
🍫|Matin Chocolat||438|10|61|15||||Gerble|3175681297104
🛒|Nocciolata L'originale||544|8.1|54|32||||Rigoni di Asiago|8052575092739
🛒|Noir équitable 85% Pérou||631|8.1|24|53||||Alter Eco|3700214611548
🍪|Sablés sans sucres saveur citron yuzu||424|6|72|15|part|11||Gerble|3175681134935
🍫|La pâte à tartiner cacao noisette||263|4.8|35|14|part|15||Funkie|3770008009653
🛒|Krisprolls complets||397|12|70|6.2|part|13||Pagen|7311070032604
🥣|Flocons d'avoine complète||395|11|60|8|part|40||Quaker|3168930009078
🍫|Emprésuré au chocolat||107|5.8|17|1.8|part|125||Malo|3278693504076
🛒|Boulettes aux Légumes||188|12.5|7.6|10.8|part|70||Garden Gourmet|7613035694989
🍞|10 Pains au lait frais sans sucres ajoutés 350g||324|10|47|10|part|35||La Boulangère|3760049798876
🍞|Biscottes sans sel et sans sucre ajoutés||390|15|70|3.7|part|33||Pasquier|3182189999805
🛒|Calin Extra||82|5.7|6.6|3.2||||Yoplait|3329770076471
🍪|Véritable Petit Beurre Pocket||440|8|76|12|part|25||Lu|3017760000062
🍫|Sweet & Salty Nut chocolat noir et mélange de noix, 5 barres de 30 g||464|9.5|50|22.9|part|30||Nature Valley|8410076610621
🧀|Fromage à tartiner Ail et fines herbes fouetté MADAME LOIK - 150g||241|5.6|3|23||||Paysan Breton|3412290071801
🫘|Lentilles préparées 1/2||94.2|6.6|14|0.5||||Cassegrain|3083680613576
🍫|chocolat noir J.D GROSS||593|11.5|16.6|50|part|12.5||J D Gross|4056489471264
🥜|NAKD Cacahuètes - 140g (4x1p)||442.9|12|42|23|part|35||Nakd|5060088706022
🛒|Maestro Céréale||249|4.5|38|6.6|part|25||Schar|8008698007389
🍪|Biscuit chocolat saveur amande||464|11|63|18|part|25||Gerble|3175681077324
🍗|Goûter aux écorces confites||81|1.7|12|2.7|part|18||Gerble|3251491787803
🛒|jaouda Cremy||109.8|3.6|17.1|3||||Jaouda|6111242100305
🍪|Thé - Biscuits||453|7.5|73|14|part|7.3||Lu|7622210476296
🧂|Excellence Noir à la Pointe de Fleur de Sel||537|5.7|52|32|part|10||Lindt|3046920027885
🥐|Pain au lait bio x12 420g||345|9.4|51|11|part|35||La Boulangère|3760049798890
🍓|Confiture fraise sans sucre ajoutes||89|0.6|21.7|0.5||||Lucien Georgelin|3330720244017
🍟|Chips saveur fromage du Jura||522|6.3|52|31|part|30||Brets|3497917000907
🥜|Protéines cacahuètes, amandes, caramel & sel de mer||499|21.6|31.6|30.3|part|40||Eat Natural|8000500435731
🛒|Noir 70% intense||601|7.1|32|47|part|10||Cote D Or|7622400006753
🛒|Skyr nature 0%||54|9.5|4|0||||Siggi'S|3023290091142
🌰|Croustillant 3 noix||452|11|59|17||||Bjorg|3229820797861
🍰|Moelleux chocolat noix||434|7.3|49|23|part|23||Gerble|3175681135895
🍰|Belvita moelleux chocolat noisette||199|2.6|30|7.1|part|50||Belvita|7622210770714
🛒|Kéfir Doux Nature||59.3|3.3|4.1|3.3||||Activia|3033491993138
🥣|Granola Chocolat||420|10|62|13||||Bjorg|3229820798110
🍫|Pâte à tartiner 20% de noisettes et cacao||433|10|11|29||||Lucien Georgelin|3330720238610
🍫|Chocolat noir Equateur Bio||639|9|20.6|55.3||||J D Gross|20713713
🌰|Nature aux Amandes - Végétal soja & amande||54|3.9|2.3|2.8||||Danone Belux nv|5411188118961
🍪|Biscuit soja orange||442.9|11|66|14|part|14||Gerble|3175680011442
🛒|Pringles Original||528|6.2|54|31|part|30||Pringles|5053990156009
🍪|Sablé saveur Coco||427.3|6.2|72|15|part|11||Gerble|3175681116832
🥩|Rôti de Poulet - 100% filet||109.3|22|0.5|2.2||||Fleury Michon|3302740039362
🌾|Beau & bon à la farine complète de blé||303|11|41|9|part|22.9||Harrys|3228857001101
🥣|Muesli croustillant duo pépites||434|9.2|67|13|part|40||Terres et Céréales Bio|3421557501975
🍫|Excellence Noir Délicat Doux 85% Cacao||603|8.9|19|55|part|10||LINDT EXCELLENCE|3046920029681
🍮|Creme dessert bio au chocolat||146|4.4|20.1|5|part|95||LES 2 VACHES|3661344288690
🧀|la Hollandaise cheddar||270|9|6|21||||la Hollandaise|6111203006653
🛒|Oreo Original||472|5.6|67|19|part|11||OREO|7622300336738
🥫|Beanz In a rich tomato sauce||81|4.8|15.5|0.4|part|207||H J Heinz Foods UK Ltd|5000157024671
🛒|Le petit suisse||136|9.1|3.6|9.5|part|60||Gervais|3033491451652
🍯|Belvita Original Petit-Déjeuner miel et pépites de chocolat||448|7.4|68|15|part|13.6||LU|7622210713889
🥣|Special Muesli 30% fruits & noix||360|10|60|7.2|part|45||The Jordans & Ryvita Company Limited - A Division of ABF Gra|5010477348678
🥣|Granola Amandes Noisettes & Graines||451|12.6|58.9|14.8||||Jordans|5010477356277
🍚|Grilletine Blé Complet x18||432|13|65|10|part|17||Pasquier|3182180002115
🛒|Nocciolata la bianca||545|14.5|46|33||||Rigoni di Asiago|8052575090346
🛒|Goldium Blanc Nature||170|5|3|18||||Maître Fromager|6111259092525
🛒|Le petit Gerblé nature||449|10|68|14|part|8.3||Gerble|3175681280502
🍟|Chips de lentilles saveur sel & poivre||454|13|55|19|part|30||Vico|3336972306046
🛒|Kiri® Crème 8 portions||303|9|2|29|part|18||KIRI|3073781131888
🍪|Sablé Nature sans sucres||426|6|74|14|part|11||Gerble|3175681134904
🥣|Granola L'original Gros éclats de chocolat||505|4.5|61|26|part|23||Granola|7622300689124
🥗|Taboulé oriental à l'huile d'olive vierge extra||183|4.5|25|6.7||||Pierre Martinet|3281780893892
🛒|Les 2 Vaches Vanille Bio de Madagascar 4 x 115 g||93|3.7|13.3|2.8|part|115||Les 2 Vaches|3661344688339
🍪|Galettes St Michel au beurre 4X5 - 130g||470|7.4|73|16|part|6.5||Saint Michel|3023470001015
🥣|T&C Muesli croustillant avoine amandes sans gluten||447|9|66|15|part|40||Terres & céréales bio|3421557502446
🥫|Sauce pesto au basilic et à la roquette||444|4.5|6.7|44|part|27.5||Barilla|8076809545396
🧈|Beurre de Cacahuètes 99% cacahuètes||595|29|12|46||||Whole Earth|5013665115571
🍪|Sablé sésame saveur vanille||442|8.1|66|18|part|11||Gerble|3175681116863
🛒|Crispy Minis Choco||386|10|70|5.1|part|40||Weetabix Limited|5010029229110
🍫|Chocolat Bio noir 85%||607|10|24|50|part|18||Côte d'Or|7622210869616
🧀|Salakis 100% Brebis||272|15.7|0.8|22.8||||Salakis|3023260030928
🥜|Protéines Cacahuètes & Chocolat Noir||551|19.5|33.4|36.3|part|40||Eat Natural|8000500435670
🍪|Véritable Petit Beurre||440|8|73|12|part|25||LU|7622210476104
🥫|Pesto alla Genovese||492|4.7|11|47||||Barilla|8076809513746
🍫|Cruesli Chocolat au lait||471.1|7.7|59|19|part|45||Quaker|3168930010890
🛒|Petit Yoplait||87|9|4.1|3.8|part|60||Petit yoplait std|3329770051096
🛒|NESTLÉ DESSERT Noir 205g||548|6|50.7|34|part|25.6||Nestle|7613035040823
🍯|Crousti Miel Sésame||441|8.2|60|16|part|10||Gerble|3175681026766
🥣|Muesli Proteines Soja, Dattes, Fruits Rouges||365|21|43|9.4||||Bjorg|3229820794556
🍫|Chocolat noir noisettes entieres||570|7.3|43|39|part|30||Cote D/'Or|7622210995087
🍚|Quinoa croquant, amandes et noisettes||217|7.2|22|10|part|220||Pierre Martinet|3281780893465
🥪|Tartined Craquantes Châtaigne||362|7.2|82|1.5|part|23||Jardin Bio Etic|3760020508388
🥣|Céréales Extra Pépites Chocolat Noisettes||497|8|57|25|part|45||Kellogg S|3159470005071
🛒|Doritos goût nature||470|6.5|64|20||||Doritos|3168930173311
🌭|HERTA Knacki Veggie Saucisses végétales x6 -210g||256|15|3|20|part|70||Herta|7613035937420
🍓|Yaourt à boire fraise framboise||60|8.4|5.5|0.5|part|300||Danone|3033491485756
🛒|Petit brun extra||441|7.2|74|12|part|25||Brun|7622210476241
🛒|Tresor||456|7.1|69|16|part|30||Kellogg S|5053827199568
🧀|Ricotta & Épinards||251|11|25|11|part|125||Giovanni Rana|8001665726580
🥣|NESTLE CHOCAPIC Céréales 645g||384|8.5|73.8|4.4|part|30||Nestle|7613035449626
🍫|Emprésuré chocolat intense||125|6.8|20|2|part|125||Malo|3278690085646
🍰|Moelleux chocolat||400|6|62|14|part|50||Belvita|7622210444141
🥫|Amora Mayonnaise de Dijon Flacon Souple 415g||648|1.2|1.6|70|part|15||Amora|8711200548002
🧀|Fromage blanc au lait de brebis||96|5.3|4.5|6.3||||Vrai|3273220541012
🛒|Petit billy||193|12|2.5|15||||Petit Billy|3273220012123
🧈|Beurre bio cacahuètes crunchy||622|26|13|50||||Ethiquable|3760278866964
🐟|Filets de maquereaux nature||206|20|0|14|part|95||Petit Navire|3019089043584
🦀|Surimi Le Moelleux||110|7.5|11|4|part|75||Fleury Michon|3302740101120
🥣|Belvita Brut & 5 céréales complètes||445|8|67|15|part|50||LU|7622210713926
🧈|Les Fourrées - Beurre de Cacahuète & Cacao||438|13|58|17|part|40||Funkie|3770008009882
🥣|Barre céréales Protéines peanut& chocolat🍫||428.6|25.6|22.9|30.1|part|40||Nature Valley|8410076901026
🍪|Milka galette choco||504|5.7|65|24|part|20||Mondelez Schweiz GmbH|7622210100917
🥪|Tartines craquantes au sarrasin||385.7|12.9|75.7|2.9|part|7||EKIBIO SAS|3380380047749
🍫|Crunchy Oats and Dark chocolate, 2 Barres de 21 g||473|8.7|61.5|19.8|part|42||Nature Valley|8410076801197
🍞|pain Burger complet||269.1|9.4|44|5||||Jacquet|3029330801924
🍗|Filet de poulet 🐔 rôti||112|23|0.5|2|part|29||Fleury Michon|3302740057502
🛒|Sans sucres Fibre||431|6.1|65|17|part|34||GALLETAS GULLON S.A.|8410376009392
🍯|Miel Pops||384|5.2|85|1.5||||KELLOG'S|5059319023762
🥪|LOTUS BISCOFF à tartiner - Creamy - 410g||584|2.9|57|38.1|part|15||Lotus|5410126706970
🍞|Pain Burger Géant||275|9.7|47|4.5|part|82.5||Jacquet|3029330801900
🐟|Filets de maquereaux vin blanc & aromates||155|13|0.8|11||||Petit Navire|3019081241216
🛒|Snickers||489|8.6|60|23|part|50||MARS POLSKA SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ|5900951311505
🍞|PAIN MIE SANDWICH BIO* COMPLET Sans sucres ajoutés 500G||252|10|38|5.1|part|33||Bien|3760049794373
🛒|Maestro Classic||232|3.6|44|3.6|part|25||Schar|8008698005576
🛒|Philadelphia nature 300g||220|4.5|3.3|21|part|30||Philadelphia|7622300685782
🫘|Lentilles cuisinées, riz & soja||153|6.4|13|6.4|part|250||Céréal Bio|3175681170872
🥣|Muesli sans sucres ajoutés raisin figue datte abricot||352|11|59|5.8|part|60||Bjorg|3229820797946
🍟|Chips de Lentilles Saveur Paprika||456|13|54|19||||Vico|3336972109098
🥪|Tartines p’tit dej||270|10|44|4.3|part|30||Jacquet|3029330069898
🍞|Pain complet seigle||198|4.6|37|1.3||||Bjorg|3229820019208
🍰|La bûche Sainte-Maure (Poitou-Charentes||291|20|1|23||||Soignon|3523230028431
🍫|Fourrés Chocolat🍫||486|6.7|66|21|part|40||Jardin Bio Etic|3456300014556
🛒|Le Supérieur - à l'Etouffée - Conservation sans Nitrite||115|22|0.5|2.8|part|35||Fleury Michon|3302740047367
🍪|BN - Casse Croute Biscuits, 375g||381.2|7.5|76.2|5|part|12||BN|3061990143594
🛒|Krisprolls||432|9|70|11|part|13||Krisprolls|7311070362664
🍫|Pâte à tartiner Chocolat Noisette||557|6.2|55|34|part|15||Jardin Bio Etic|3478820023184
🥫|Ketchup zéro sel ajouré, 70% moins de sucres||44|1.6|5.4|0.1||||Heinz|8715700112596
🛒|La vache qui rit||232|11|6.5|18|part|16||La vache qui rit|3073781192186
🧀|Chavroux Pur Chèvre||162|8.7|2.6|13|part|20||Chavroux|3272770016131
🍫|Pâte à tartiner Nutella noisettes et cacao - 750g||539|6.3|57.5|30.9|part|15||Ferrero|3017620421006
🍫|Véritable Petit Écolier Chocolat au Lait||498|6.2|65|23|part|25||Mondelez International|7622210421968
🍫|Baiocchi nocciola & cacao||509|8|59|26|part|9.3||Barilla|8076809573252
🍫|Chocolat au lait du pays alpin Milka||539|6.5|57|31||||Milka|3045140105502
🐟|Filets maquereaux moutarde à l'ancienne||148|14|1.1|9.6|part|169||Petit Navire|3019081241193
🛒|Le goût primeur||205|8.5|3|18|part|20||Saint moret|3272770096850
🥬|Celeri fromage blanc dnp 320g||138|2|4|12||||Bonduelle|3083681148640
🛒|LOTUS BISCOFF Original - 250g (2x125g)||484|4.9|72.6|19|part|7.8||Lotus|5410126806069
🥣|Muesli Chocolat-Noisette||446|9.9|59|17|part|30||Marque Repere|3564706604360
🥐|Le pain au Seigle||214|7.1|42|1.2|part|62.5||Original|3560070879762
🍟|Chips recette paysanne nature||516|6.2|54|30|part|30||Lay S|3168930168133
🥪|Tartines de Pain Blé Complet||382|13|67|5|part|20||Brioche Pasquier|3182180060320
🐟|Filets de maquereaux||154|13|0.8|11||||Petit Navire|3019081241230
🛒|Frommage fondu||298|7|9|26||||REWE Beste Wahl|6111246722107
🛒|Creamy Peanut Butter||618|26|14|50||||Skippy|0037600106009
🛒|Kinder bueno White||571|8.5|53|35.9|part|19.5||Kinder Bueno|80761761
🍫|Pâte à tartiner praliné||253.3|4.4|32|13||||Funkie|3760336830357
🍫|Cacao céréales||455|9.8|62|17|part|10||Gerble|3175681261372
🛒|Henry’s||440|7.6|76.5|10.8|part|42||Henry's|3362600011044
🍫|Pâte à tartiner 40% noisettes du Lot-et-Garonne et cacao||555|9.3|49|35||||Lucien Georgelin|3330720238191
🥣|Flocons d'avoine complets||371|12|60|7|part|40||Terres & Céréales|3421557910203
🥒|Courgettes à la Provençale 1/2||63|1.7|7.3|2.5|part|180||Cassegrain|3083681094459
🍫|Pâte à tartiner bio noisette cacao||552|8.6|56|33||||Lucien Georgelin|3330720237378
🍰|Extra moelleux nature||278|8.1|47.1|5.2|part|42||Harrys|3228857000883
🛒|Savane||431|5.9|45|24|part|28.2||Brossard|3660140948258
🛒|Kiri® Crème 12 portions||303|9|2|29|part|18||KIRI|3073781131925
🛒|Cuites au four nature||442|5.9|73|13|part|30||Lay S|3168930002987
🛒|Noir 86% Extra intense||645|8.5|18|56|part|20||Côte d'Or|7622400013935
🍫|Croustillant chocolat qinoa||424|9.1|67|12||||CARREFOUR FRANCE|3560071407650
🍞|Pain de mie complet||273|8.4|46|5.1|part|35.7||Carrefour Bio|3560071232719
🐟|Filet de maquereaux au naturel||206|18|0|15|part|95||Saupiquet|3165950211726
🍪|Cookies Granola LU||503|5.7|60|26|part|23||LU|3017760756198
🧈|Beurre de cacahuètes crunchy||595|29|12|46||||Whole Earth|5013665115557
🌰|Oh my crisp ! Noix||440|9|47|20|part|40||Jordans|5010477365316
🛒|Noir intense dessert 70%||567|9.6|35|38||||Lindt|3046920021043
🥪|Tartines de pain blé complet sans sucre ajouté||382|13|67|4.7||||brioche Pasquier|3182189999652
🥣|Compote Pomme Nature||55|0.3|12|0.2||||Andros|3608580789758
🥓|Jambon Simplement Bio - Conservation sans nitrite||118|21|0.7|3.5|part|30||Fleury Michon|3302740050268
🥫|Sauce Arrabbiata Tomates et Piments 400g||60|1.4|5.5|3.1||||Barilla|8076809513388
🥣|Cereales special K original||392|8|84|1.3|part|30||Kellogg S|5050083296079
🍰|Jean pierrre extra moelleux||276|8.8|43.2|5.2|part|25||Maître Jean Pierre|4335619354937
🍫|Petit écolier chocolat noir pur beurre de cacao||502|5.6|62|25|part|25||LU|5410041010800
🥣|Bio Muesli Croustillant Chocolat||447|10.9|59.8|16.2|part|50||Crownfield|4056489300786
🛒|Cracotte_fibres||368|11|69|3.5|part|8||LU|7622300694678
🍪|Sablés Pavot Coco||456|9|64|17||||Gerble|3175681257528
🍪|Biscuits Abricot Pistache||467|9.3|64|18|part|40||Gerble|3175681261365
🍫|Mikado Chocolat au lait||477|7.7|67|19||||Glico|7622202028335
🍫|Chocolat 70% caramel||543|7.1|41.7|36.5|part|12.5||Lidl|20177218
🛒|Pringles originale||528|6.2|54|31|part|30||Pringles|5053990101573
🛒|Maxi Tranches Sans sucre ajouté Nature||261|8|43|5|part|39.3||Jacquet|3029330022411
🍚|Grilletine Sans sucres ajoutés Blé complet||411|13|61|10||||Pasquier|3182180002542
🌰|Tofu fumé Amandes-Sésame||194|19|1.5|12||||Taifun|4012359010056
🍫|Chocolat noir 75% Pérou||597|7.3|33|46||||Alter eco|3700214614259
🍫|Chocolat noir Bio 70%||580|9.1|36|42|part|9||Côte d'Or|7622210724519
🥐|Le pain aux Céréales||253|8.2|36|6.9|part|62.5||Carrefour Original|3560071010058
🛒|Pan fibra y sésamo||395.8|13|60.1|7.6|part|9.6||Biscuit International NL B.V.|8710445020878
🐟|Sardines marinade citron basilic sans huile||158|22|1.2|7.2||||Connétable|3263670128215
🍪|Sablés chocolat||496|6.7|62.5|23.6|part|16.7||Mcvitie S|5000168198514
🧈|Beurre de cacahuètes du Nicaragua||576|25|12|48||||Ethiquable|3760091721747
🍞|Pain 100% mie nature sans sucre ajouté||262|7.1|44.7|5|part|50||Harrys|3228857001118
🍫|Chocolat noir 50% cacao||531|5.7|52.4|31.5|part|16.7||Fin Carre|20005832
🥜|Cacahuètes grillées non salées||626|24.7|11.1|51.8||||Alesto|20615420
🥣|Flocons d/'avoine complète||372|13.5|58.7|7|part|40||Crownfield|20283360
🥣|Muesli aux fruits||358.3|11|60|6|part|60||Bjorg|3229820116716
🛒|Caprice||477|7.4|67|19|part|5.8||Papadopoulos|5201004021328
🍊|PiM's Orange||397|3.3|66|13|part|25||LU|5410041005707
🍆|Aubergines cuisinées à la Provençal||83|1.2|6.7|5.2|part|375||Cassegrain|3083681093926
🍫|80% cacao noir||732.9|10|26|47||||CARREFOUR FRANCE|3560070669981
🛒|Cottage cheese||87.8|12|1.6|3.7|part|180||Danone|3033491997792
🛒|9 Minis St Moret (17,8% MG)||205|8.3|3|17.8|part|20||Savencia|3272770004725
🍫|Prince Multicéréales Goût Chocolat Au Blé Complet||461.5|6.5|69|17|part|19.5||Prince|7622210449313
🛒|Gocciole classiche pav 500 gr||488|6.5|64|22|part|12||Pavesi|8013355999143
🛒|Chicoree soluble nature bio 100g||16|0.5|3.2|0.5|part|5||Leroux|3067140037898
🥪|Tartines craquantes à la châtaigne||381|6.7|83|1.8||||Ekibio|06175634
🍪|Biscuits nappés de chocolat noir||471|9.6|57|21|part|10||Bjorg|3229820789149
🍓|Confiture abricot||105|0.8|25.6|0.5|part|17||Lucien Georgelin|3330720244000
🍚|8 Tortillas - Blé nature||299|9.1|53.2|5.2|part|41||GENERAL MILLS IBERICA S.A.U.|8410076472946
🧄|L'original tartare ail & fines herbes||348|7|2.3|34.5|part|20||Fromarsac|3272770094412
🛒|Sour Cream & Onion||517|6.3|56|29||||Pringles|5053990101597
🛒|Leerdammer original 8 tranches 200g||352|26|0.1|27.5|part|25||Leerdammer|8721800402055
🥣|Muesli au chocolat||400|10|60|11||||Terres et Céréales|3421557502767
🛒|NESTLÉ DESSERT Noir 2x205g||551|5.9|50.6|34.6|part|25.6||Nestle|7613035040793
🍫|Protéine végéta chocolat||69|5|5.3|2.8||||Alpro|5411188130055
🧂|Saveur Sel & Vinaigre||527|6.4|51|32|part|30||Brets|3497911105127
🛒|Skyr L'Onctueux nature||51|9|3.4|0.1||||Danone|3033492056634
🍓|Confiture de fraise Intense||162|0.5|39|0.1|part|22||Bonne Maman|3608580823445
🥤|Sauce soja||77|10|3.2|0|||1|Kikkoman Foods Europe B.V.|8715035110304
🛒|Danino||132.2|6.5|12.3|6.3||||Danone|6111032008453
🍫|Pâte à tartiner chocolat Noisette||557|6.2|55|34|part|15||Jardin Bio|3760020500658
🍫|Excellence Noir Profond 100% Cacao||614|13|11|54|part|50||Lindt|3046920016377
🍓|Skyr framboise||87.9|8.9|8.9|1.9|part|140||Siggi'S|3023290030547
🛒|Danone le nature 125 g x 4||46|3.8|5.1|1|part|125||Danone|3033490004521
🥪|Tartines craquantes Sarrasin||373|12|73|2.8||||Terres et Céréales bio|06110273
🥓|Jambon||102|21|0|2|part|35||HERTA|3154230809890
🍪|Petit Cookies Pépites de chocolat||510|7.3|63.6|26|part|11.4||Bonne Maman|3178530407396
🍫|Les fourrées cacao noisette||423|7.8|68|15|part|40||Funkie|3760336830586
🍫|Special K Chocolat Noir||424|8.2|81|6.1||||Special K|5059319025711
🍫|Nocciolata Pâte à tartiner Cacao et Noisettes||544|8.1|54|32||||RIGONI DI ASIAGO|8052575090278
🛒|Original||516|5.9|53|30|part|30||Pringles|5053990127726
🫐|Yaourt saveur myrtille sauvage||90.4|3.5|13.1|2.6|part|115||LES 2 VACHES|3661344221772
🛒|Palmito L'original||486.4|6.1|59|30|part|8.3||LU|3017760030106
🍪|Biscuit fondant choco noir sans sucres ajoutés||427|6.9|60|20|part|10.5||Gerble|3175681039599
🥫|MAILLE Mayonnaise Fine Qualité Traiteur Bocal 320g||664|1.6|1.3|72|part|15||Maille|8718114734484
🛒|Gourmand & Végétal Brassé Nature||75|0.6|7|4.9||||Andros|3608580890898
🌰|Crème de pistache||599|8.1|46|42||||Deluxe|4056489721413
🍟|Chips saveur miel moutarde||522|6.3|52|31|part|30||Brets|3497917003151
🛒|Câlin Extra 0%||61|6.5|7.8|0.1||||Yoplait|3329770057234
🧀|PRESIDENT CAMEMBERT 250g||269|20|0|21|part|30||PRÉSIDENT|3228021170039
🍫|BAIOCCHI NOCCIOLA &CACAO SNACK 336g||509|8|59|26|part|56||Mulino Bianco|8076809517706
🍫|Chocolat noir framboise||552|8|36.2|39.3|part|12.5||J. D. GROSS|20177201
🌻|Matin Sésame Abricot||358|6.9|56|9.3||||Gerble|3175681302716
🍞|Harrys pain de mie extra moelleux complet sans sucres ajoutés 280g||275|8.5|46|5|part|17.5||Harrys|3228857001507
🐟|Filets de Sardines Citron Basilic||147|17|0.5|8.4||||Saupiquet|3165950049015
🛒|Caprice||339.4|15|0.8|30|part|25||BG SAS|3161711001971
🍞|Pains au Lait -30% de sucre||341|8.5|48|11||||Brioche Pasquier|3256549997302
🍫|Chocolat 90% Pérou||644|8.5|20|56|part|10||Alter Eco|3700214614266
🍞|Pain de mie american sandwich nature sans sucres ajoutés maxi||283|7.4|47|6|part|39.3||Harrys|3228857002191
🍫|LU - Grany Chocolate 5 Cereals Bar x6, 125g (4.5oz)||444|5.4|65|19|part|20.8||LU|3392460511200
🌻|Houmous sésame||271|5.8|8.4|22.2||||Blini|3292070001576
🥫|Maille Moutarde Fins Gourmets Bocal 320g||354|5|3.3|35|part|10||MAILLE|8720182557315
🛒|Bonne Maman - Quatre Quarts, 500g (17.6oz)||429|5.9|47|24|part|30||Bonne Maman|3178530405736
🍟|Chips saveur Pesto Mozzarella||522|6.3|52|31|part|30||Brets|3497917002741
🥓|HERTA Lardons fumés conservation sans nitrite - 2x75g||239|17|0|19|part|50||Herta|3154230802280
🧀|Fromage Blanc Nature 3%||70|7.5|3.3|3||||Classic|3270190021087
🍨|Ben & Jerry's Glace en Pot Cookie Dough 465ml||273|4.1|31|15||||Magnum ICC Global Services B.V.|8711327373105
🧀|Fromage à tartiner Echalote et Ciboulette fouetté MADAME LOIK - 150g||242|5.5|3.2|23||||PAYSAN BRETON MADAME LOÏK|3236240070405
🛒|Jacquet||249|10|41|3.3|part|35.7||Pain De Mie|3029330802464
🛒|Skyr vanille||78|7.8|10.9|0.5||||Yoplait|3329770083233
🍓|Pim's - Framboise||397|3.4|65|13|part|25||Lu|5410041040807
🥗|Taboule oriental 300g||178|5|25|6|part|300||Bonduelle|3083680484466
🥣|Organic Mixed Berry Granola||441|9.9|63|14.8|part|50||Crownfield|4056489296805
🛒|Vollkornbrot||211.2|6.8|36|1.7|part|62.5||Jacquet|3029330004233
🥣|Flocons d'avoine complete||372|14|59|7||||CARREFOUR FRANCE|3560070614202
🍟|La Chips de Sarrasin au Sel de Guérande||567|8.9|45|38|part|30||Brets|3497917002451
🍪|Biscuits Bio Sésame||481|9.6|61|21|part|56.7||Biscuiterie De L'Abbaye|20842499
🍫|Nutella pâte à tartiner aux noisettes et au cacao||539|6.3|57.5|30.9|part|15||Nutella|3017620420702
🍫|Chocolat noir 80% Équateur intense et floral||610|9.9|28|49||||ETHIQUABLE|3760091726667
🥫|Moutarde à l’ancienne||172|6.9|9.3|10|part|10||Maille|8720182557452
🍰|La bûche fondante||275|17|0.5|23|part|30||Lactalis|3228021170053
🍪|Biscuit muesli avoine||449|9.9|63|16|part|14.5||Gerble|3175680018939
🥣|Céréales Extra Kellogg's Pépites Chocolat au lait||484|7|62|22|part|45||Kellogg S|5050083516313
🌰|Pistaches grillées et salées||614|23.6|7.8|51.6|part|30||LIDL|4335619014442
🥫|Pesto alla Calabrese 190g||337|3.3|8.3|32|part|47.5||Barilla|8076809517751
🥫|Amora Ketchup Flacon Souple Tête en bas 550g||99|1.2|22|0.5|part|15||Amora|8712100751370
🥫|Mayonnaise American Style||597.5|0.8|3|70||||Heinz|8715700421957
🛒|Yaourt Grec 10%MG||134|6.5|3.8|10||||Delta|5201037709774
🛒|Original||249|3.7|2.8|25|part|30||Mondelez Schweiz GmbH|7622210103314
🍝|Ravioli au tofu, tomates, basilic||111|3.8|15|3.1|part|267||Céréales bio|3175681170841
🍞|Biscottes Pleine vie Sans sel ajouté||407|12|74|6.1|part|44||Heudebert|3392460481114
🛒|Mini Babybel Original||295|22|0.1|23|part|22||Babybel|3073781177916
🍞|La Biscotte 96% de céréales||408|11|73|7.3|part|8.8||Heudebert|7622210416629
🐟|Sardines à l’huile d’olive||223|22|0|15|part|102||Connétable|3263670115819
🛒|Skyr nature 0% MG||57|9.5|3.6|0.5||||Yoplait|3329770084056
🛒|Caprice des Dieux||333|15|0.8|30|part|25||Caprice des dieux|3161711000622
🍫|Cruesli Chocolat noir maxi format||455|8.1|57|19|part|45||QUAKER|3168930010869
🥣|Muesli croustillant tradition||440|9.1|68|13||||Terres et Céréales|3421557501722
🛒|Frosties||375|4.5|87|0.6|part|30||Kellogg S|5059319023342
🍚|Heudebert Blé complet||170|6.1|30|2|part|43.8||Heudebert|7622210941480
🛒|Croustibat||289.1|13|16|8.7|part|120||Croustibat|3599741006305
🥣|NESTLE CHOCAPIC protéines Céréales 340g||384|13.4|69.1|4.3|part|30||Nestle|8445292268103
🥪|Tartines craquantes Multicéréales||378|9.6|79|1.6|part|23||Jardin Bio Etic|3760020508371
🥫|Sauce tomate au basilic AOP de Gênes||56|1.6|5.3|2.8||||Mutti|8005110517006
🍪|Biscuits Germe de Blé et Pépites de Chocolat||467|9.1|65|18|part|10||Lidl|4056489369134
🍚|Riz tomate à l’italienne||181.8|4|29|5||||Ben's Original|3487400006745
🛒|Tofu nature à cuisiner||145|14|0.8|9|part|125||Céréal Bio|3259011034000
🛒|Honey||320|0|80|0||||Lune de Miel|3088540004440
🍓|Confiture 70% de fraise||168|0.6|40|0.4|part|12||Léonce Blanc|3174061039105
🥣|Muesli avoine amandes chocolat||456|8.7|65|17|part|50||TERRES ET CÉRÉALES|3421557110221
🍗|Blanc de Poulet - 25% de sel*||104|21|0.5|1.9|part|40||fleury Michon|3095757047108
🛒|NESTLÉ DESSERT 70% Absolu 170g||592|9|33|44.7|part|21.3||Nestle|7613035859098
🍓|Confiture extra de Fraises||241|0.4|59|0.1|part|320||Bonne Maman|3608580758686
🛒|Skyr vanille||85.7|8.7|8.4|1.9|part|140||Siggi's|3023290030608
🛒|Yaourt bulgare||52|3.6|4.5|2.2|part|400||Боженци|3800207820282
🛒|Meli mélo gourmand||126|5.1|22|1.2||||Tipiak|3600900005067
🥪|Wraps au blé nature||314|8|54|7|part|61.6||Gruma Netherlands B.V.|8710637105352
🛒|Melloeux Fruit Rouges||386|5.3|63|12|part|50||belVita|7622210444127
🍞|Biscottes||165|4.6|29|2.9|part|40.5||Heudebert|7622210416681
🌽|8 Tortillas Maïs et Blé Extra Moelleuses||289|8.5|51.8|4.8||||Old El Paso|8727200195221
🧂|Le Torchon - Cuit à l'Etouffée - 25% de sel*||115|22|0.5|2.8||||Fleury Michon|3095758049019
🥫|Amora Spécialité à la Moutarde de Dijon aux Épices Savora 385g||124|3.7|14|4.9|part|10||Amora|8712100731822
🥣|Céréales Muesli croustillant au chocolat noir 500G||395|9|61|11|part|45||U|3256228686558
🥓|HERTA Lardons nature conservation sans nitrite - 2x75g||239|17|0|19|part|50||Herta|3154230802259
🥫|Tomato Ketchup||99|1.2|22|0.5|part|15||Amora|8722700113348
🍅|Rana Tomate & Mozzarella||266|11|33|8.7|part|250||RANA|8001665726603
🥣|Muesli superfruits||362|12|60|6|part|70||Bjorg|3229820800721
🛒|Smacks||377|7.1|81|1.6|part|30||Kellogg S|5053827101424
🛒|Yaourt protéiné Hipro Vanille 0%mg - 2x160g||53.1|9.4|3.6|0.1|part|160||Danone|3033491588136
🥥|Creamy & Subtle Coconut Natural||77|0.6|4.5|6||||Danone Belux nv|5411188131380
🧈|Beurre de cacahuètes crunchy||649|27.3|8.1|55||||McEnnedy|4056489424918
🥣|Flocons d'avoine complète 500g||369.2|12|60|6.8|part|40||Chabrior|3250391896554
🍫|Trésor Chocolat au Lait||448|7.5|69|15|part|30||Kellogg S|5053827199667
🍞|Pain de mie nature||268|7|48|4.3|part|25||HARRYS|3228857000913
🍪|Hipro saveur vanille-cookie||60|8.3|5.5|0.5|part|300||HiPRO|3033491485763
🥣|Flocon d'avoine||372|14|59|7|part|40||Marque Repere|3564706624467
🛒|Rice Krispies||389|7|86|1.2|part|30||Kellogg S|5059319023533
🍪|Biscuits Petit déj Bio Céréales Miel||68|1.1|9.6|2.6||||Gerble|3175681272934
🍫|Quaker Cruesli Chocolat noisette||459|7.7|63|18|part|45||Cruesli|3168930009788
🥫|Amora Mayonnaise 5 Ingrédients 400g||697|1.5|0.5|76|part|15||Amora|8710522920725
🍯|Miel de Fleurs Liquide Doseur 500g||320|0|80|0||||Lune de Miel|3088545004001
🌰|Matin Noisette||455|10|59|18||||Gerble|3175681302686
🛒|Be Nuts! Crémeux||624|22|22|48||||Andros|3608580124078
🛒|100% mie||266|7|48|4.2|part|500||Harrys|3228857000869
🐟|Filets de Maquereaux à la moutarde||201|11|0.6|17|part|169||Saupiquet|3165957058010
🐟|Thon entier au naturel||118|27|0|1.1||||Chancerelle|3263670801569
🍫|La Barquette (chocolat)||486|6.5|62|23|part|40||LU|3017760038331
🍰|Gâteau marbré au chocolat||444|5.3|44|27|part|30||Bonne Maman|3178530405743
🥐|MAESTRO VITAL - Pain aux graines tranché||257|4.6|37|7.7||||Schar|8008698011065
🍗|Blanc de Poulet - Doré au Four||100|21|0.5|1.6|part|40||Fleury Michon|3302740046926
🥣|Muesli Bio Superfruits||360|11.2|61.8|5.5|part|45||Jordans|5010477354051
🛒|All bran fibre||313|12|47|2.8|part|40||Kellogg's|5059319036496
🐟|Sardines Nature||158|22|0|7.8|part|95||Connétable|3263670162219
🍯|Matin Miel||445|9.3|64|15|part|16.7||Gerble|3175681297098
🍪|Biscuits Fourrés KINDER Cards Lait et Cacao 2x5 - 128g||510|11.5|55.9|26.3||||Kinder|8000500269169
🍫|Croustillant chocolat noir intense||460|9.6|58|19||||Bjorg|3229820804224
🥪|Wraps Multigrains||312|7.3|52|7|part|61.6||Gruma Netherlands B.V.|8710637105390
🍫|Fourré Cacao sans sucres||456|6.9|64|22|part|15.4||Gerble|3175681123014
🍪|Biscuits fourrés aux framboises||432|5.5|67|15||||Bjorg|3229820791074
🛒|Caprice classic||379.4|7.4|67|19|part|8||PAPADOPOULOS|5201004020338
🍓|La Paille d'Or aux framboises||363|4.5|82|1.2|part|21||Lu|7622210422163
🍲|Alvalle Gazpacho tomate, menthe & basilic 1 L||30|1|3.7|1.1|part|200|1|Alvalle|5410188027747
🍗|Blanc de Dinde||93|22|0|0.6||||le Gaulois|3266980018245
🐟|Filet de sardine||307|21|0|16|part|70||Saupiquet|3165957822017
🥫|MAILLE Mayonnaise Fins Gourmets Bocal 320g||653|1.9|0.8|71|part|15||Maille|3250541920139
🥣|Compote de pomme allégée||63|0.3|14|0.2||||Andros|3045320517101
🍫|Fourrés chocolat lait noisettes||512.9|8|64|25.2|part|25||Bjorg|3229820783673
🛒|Kinder Delice emballage individuel||452|5.5|58.3|22.8|part|39||Ferrero Technical Services Srl|8000500267035
🫘|Danone ALPRO® Yaourt Soja Myrtille 400g||69|3.7|8.2|2.2|part|150||Danone Belux nv|5411188137993
🍯|Miel de fleurs||302|0.4|75.1|0.1||||Maribel|20072803
🍚|Épeautre noisette||479|8.4|58|22|part|17||Karéléa|3456300014242
🍛|Curry de pois chiches a l'indienne||63|3.2|9.7|0.6||||Cassegrain|3083681177732
🧈|Beurre de cacahuètes bio, 350g||581|26|5.2|48||||U|3256229878242
🍞|6 Pains Suédois||288|8.9|54|2.8|part|30||La Boulangere|3760049791266
🛒|Skyr nature (8x Nature)||56|9.3|3.6|0.5||||Yoplait|3329770082342
🥕|Carottes rapees citron dnp 500g||73|1|5.5|4.5|part|500||Bonduelle|3083681148626
🛒|Buldak HOT Chicken Flavour Ramen Carbonara||427|7|66|15|part|130||Samyang|8801073116467
🐟|Filets de Maquereaux au Vin Blanc||160|12|0.9|12||||SAUPIQUET|3165958350014
🛒|Yaourt à la grecque||99.3|2.9|3.7|8.1|part|150||Envia|20665241
🛒|Danone nature||66.2|3|6.7|3|part|110||Danone|6111032002925
🍪|Sable coco Henry s 42g||442.9|7.6|73.8|12.4|part|42||Henry's|3362600011228
🍛|Façon Chili||111|7.6|8.9|3.5|part|220||Céréal BIO|3175681210981
🛒|Finn Crisp - Original||350|10|61|2.6|part|6||Lantmännen Cerealia Oy|6410500090014
🍰|Le moelleux||110|7.5|11|4|part|75||Fleury Michon|3302740101106
🛒|Protein+ 12x200g, wc||398|20|53|9.7||||Wasa|7300400483285
🥫|Sauce tomate au basilic||45|1.3|6.2|1.2|part|200||Combino|20037154
🧀|Fromage blanc nature||80|6.9|5.6|3.3||||ENVIA|20266387
🍯|Miel Châtaigne graines de lin||451|8.9|64|16|part|10||Gerble|3175681072916
🥣|Petit dej muesli figue abricot au blé ancien||452|7.6|63|17||||Gerblé Bio|3175681272927
🐟|Truite Fumée des Pyrénées||157|22|0.5|7.7||||Ovive|3392780007001
🐟|Thon||165|21|0|9|part|140||Lidl|4056489254676
🥤|Mayonnaise recette originale||592|1.1|0.2|65.2|||1|Star|6111184004129
🫐|Fourrés Myrtilles||431|5.4|67|15||||Bjorg|3229820791067
🍞|Pain Grillé l'Original||388|11|76|3.5|part|21||BRIOCHE PASQUIER|3182180002436
🛒|Hovis seed sensations||277.3|10|42|6.6|part|44||Hovis|5010003064744
🥓|LE BON PARIS Jambon sel réduit sans nitrite||102|21|0|2|part|35||HERTA|3154230810162
🥫|Barilla pesto pistache et basilic 190g||476|2.9|13|44|part|47.5||Barilla|8076809581868
🧀|Fromage à tartiner Nature fouetté MADAME LOIK - 460g||252|5.9|3|24||||Paysan breton|3412290070088
🍲|PurSoup' Velouté de 10 légumes||43|0.7|5.2|1.9|part|250|1|Liebig|3036811363147
🍲|Gazpacho l'original||40|0.9|3.5|2.2|part|200|1|Alvalle|5410188024647
🍅|Tomates concassées||26|1.3|4|0.2||||Freshona|20004132
🛒|Le petit frais gervais nature 3,9 % 60 g x 12||88|9.3|3.8|3.9|part|60||Gervais|3033491451713
🛒|Kiri® Crème 24 portions||303|9|2|29|part|18||Kiri|3073781131963
🥫|Mayonnaise comme à la maison||731|1.6|0.8|80.1||||Bénédicta|3660603081904
🍫|Mini BN Chocolat||492|6.2|66.3|21.7|part|7||BN MINI|3061990141101
🛒|Cuisiné cappelletti||98.2|3.7|13|2.7|part|220||Céréal BIO|3175681061460
🥕|Mes Carottes râpées à la ciboulette||79|1.1|5.6|5.2||||Pierre Martinet|3281780894950
🧈|Menguy's Beurre de cacahuètes crunchy||629|25|12|52||||Menguy S|3327272107266
🥣|NESTLE NESQUIK Céréales 375g||375|8.6|74.3|2.9|part|30||Nesquik|3387390330014
🍞|Pain grillé au ble complet bio||375|12|69|4|part|41||CARREFOUR FRANCE|3560070710713
🍔|Brioch'Burger||307.2|9.1|52.8|6.1|part|62.5||Fournée dorée|3587220002306
🐟|Filets de maquereaux grillés natures||206|18|0.5|15|part|85||Saupiquet|3165950216011
🛒|Menguy’s protéines||615|30|17|48|part|34||Menguy S|3327272109727
🛒|Tortillas sans gluten||266|1.9|59.2|1.5|part|36||Old El Paso|8410076473981
🛒|HERTA Allumettes nature conservation sans nitrite - 2x75g||239|17|0|19|part|50||Herta|3154230802341
🥤|Vinaigrette Balsamique Ciboulette - Echalotes||304|0.3|2.4|32|||1|Puget|3265479724001
🍓|Framboise délicate||90|3.8|12.1|2.8|part|115||Les 2 Vaches|3661344221796
🥘|Poêlée de Gnocchis - Picard||159|5|24|4.1|part|300||Picard|3270160860333
🧈|Pur beurre de cacahuète crunchy||625|29|12|50||||Léa Nature|3456300011494
🛒|Pavé complet 350g||265|10|47|2.7|part|31.8||Jacquet|3029330068518
🍞|Pain Extra Moelleux Nature Sans Sucres Ajoutés||281|8|49|5.2|part|17.5||Harrys|3228857000876
🛒|Krisprolls||397|12|70|6.2|part|13||Pagen|7311070032581
🥫|Sauce Tomate concentrée cuisinée aux petits légumes||137|2.8|14|7.3||||Panzani|3038359004544
🧄|Boursin Ail & Fines Herbes||385|8.5|3|37||||Boursin|3073781180848
🍫|Véritable Petit écolier Pocket Chocolat au Lait||498|6.2|65|23|part|25||LU|7622210422026
🍗|Blanc de poulet||103|20|0|2.4||||le Gaulois|3266980018221
🫐|Skyr myrtille||90|9|9|2|part|140||Siggi's|3023290030585
🧀|Saint Moret bio||238|6.2|3.7|22|part|20||ST MÔRET|3272770014168
🥣|NESTLE FITNESS Original Céréales 475g||368|9.4|72.4|2.2|part|30||Nestle|7613287514325
🐟|Isabel Thon||198|27|0|10||||BOLTON FOOD S.L.|8410111211202
🍪|Sablés Myrtilles Germes de riz||54|0.9|7.9|2||||Gerble|3175681188389
🌻|Sésame Chocolat||481.9|10|60|20||||Gerble|3175681790285
🍪|Biscuits avoine chocolat||468|8.4|61|20|part|10.8||Carrefour|3560071455279
🍚|Prince - Goût Lait - Choco Au Blé Compet||477|6|70|19|part|20||LU|7622210450029
🍓|Confiture Abricot INTENSE||164|0.8|39|0.2||||Bonne Maman|3608580823452
🥩|Rôti de Porc - 100 % filet* sans nitrite 4 tranches||122|23|0.8|3|part|80||Fleury Michon|3095759062017
🥓|Jambon à l'Étouffée LE BON PARIS||104.7|21|0|2.3|part|42.5||HERTA|3154230809302
🛒|NESTLÉ DESSERT Noir BIO 170g||566|6.2|46.5|37.9|part|21.3||Bio|7613038954226
🫘|Lentilles préparées||93|6.6|14|0.5|part|130||Cassegrain|3083680652094
🍓|Confiture fraise -30% de sucres||164|0.3|40|0.1||||Andros|3045320008401
🦀|Batonnets surimi moelleux||110|7.5|11|4|part|75||Fleury Michon|3302740101113
🥤|Sauce Tomate Napolitaine||59|1.4|5.1|2.9|||1|Combino|20023218
🛒|Le palmier||508|7|62|25|part|8.3||Bjorg|3229820021003
🍰|BRIDELIGHT LE BON MOELLEUX ALLEGE 5%MG 350g||145.8|25|0.5|5|part|30||Bridelight|3155250321799
🧀|President emmental coeur de meule 250g||370|27|0.5|29|part|30||PRÉSIDENT|3228021170022
🍪|Belvita original - Biscuits petit déjeuner miel & pépites de chocolat||448|7.4|68|15|part|13.6||Belvita|7622210713902
🍚|Riz provencal||132|4|18|4.5|part|320||Bonduelle|3083681081596
🐟|Cabillaud sauce Citron riz aux petits légumes||141|8.6|13|5.9|part|290||Marie|3166353931402
🥣|Muesli 4 Noix||463|11|60|18|part|45||Marque Repere|3564706612792
🍯|Pop & Crisp Miel||417|9|60|13|part|35||Jordans|5010477367112
🍞|Biscottes Complètes bio||378|15|64|5|part|33||Carrefour Bio|3560070308316
🦀|Breizh Surimi saveur crabe x 10 sachets soit 30 bâtonnets||121|7.5|12|4.8|part|50||Compagnie des Pêches Saint-Malo|3521042206511
🧀|Fromage blanc 0%||48|6.8|4.6|0.5|part|125||Envia|20266394
🍓|Lulu La Barquette Fraise||353|3.8|78|2.4|part|20||LU|3017760038409
🥗|Taboulé||167|4.1|24|5.6|part|500||Toque Du Chef|20023775
🥗|Salade de quinoa aux légumes||178|4.5|22|7.3|part|250||Pierre Martinet|3281780889994
🥣|Granola Fruits Rouges||408|10|61|12|part|70||Bjorg|3229820796451
🥣|NESTLE LION Céréales 400g||406|8.1|73.2|7.4|part|30||Nestle|3387390019995
🛒|Zero nitrite - le superieur||116|22|0.7|2.8|part|30||Fleury Michon|3302740025136
🛒|Guacamole Extra||111|1.5|5.6|8.3||||L'atelier Blini|3292070006564
🛒|Peanut 100% crunchy||610|28|13|48||||Menguy S|3327272109451
🛒|Nocciolata crunchy||543|8.7|51|33||||Rigoni di Asiago|8052575090322
🍞|Pain de mie longue conservation||283|9|50.2|4.3|part|31||Harrys|3228850006035
🥓|Jambon de porc Label Rouge Sans Nitrite||113|22|0.5|2.8|part|40||Fleury Michon|3302740059100
🍗|Blanc de dinde doré au four||102.5|22|1.2|1.2|part|40||Fleury Michon|3302740059179
🥫|Pesto genovese senza aglio 190g||492|4.7|11|47||||Barilla|8076809580724
🧀|Fromage blanc au lait demi-écrémé, 3% de Mat. Gr.||69|6.4|4|3||||Delisse Marque repere|3564700007433
🛒|Original||232|11|6.5|18|part|16||La vache qui rit|3073781192254
🥣|Muesli Bio Croustillant Amande Vanille||457.8|9.2|62|18|part|45||Charles Vignon|3111902100037
🍓|Framboise Intense||171|0.7|39|0.5||||Bonne Maman|3608580823476
🥫|Pesto alla Genovese||403|3.4|2.4|42||||Florelli|3760077538482
🧂|Heinz Zero Sel Ajoute||40|1.6|5.9|0.1|part|235||Heinz|5900783010287
🛒|Yaourt nature au lait entier||63|3.9|4.1|3.4|part|125||Carrefour|3560070845408
🥣|Céréales et légumes, façon pad thaï, bio||108|5.1|12|3.5|part|220||Céréal BIO|3175681259089
🥣|Corn flakes||386|8|84.9|1.2|part|70||Crownfield|20159917
🥣|Céréales Cookie Crisp||393|6.7|78|5.2|part|30||Nestle|3387390326574
🛒|Pinsa 230g||271|9|45|5.4||||Harrys|3228857002429
🐟|Sardines à l'huile d'olive vierge extra||234|24|0|15|part|95||Carrefour|3245412542831
🛒|Bastogne||487|5.3|71|20|part|23.6||LU|3056440070896
🍪|Biscuit sésame||467|11|63|18||||Gerble|3175681308183
🥘|Poêlée Paysanne 750g||44.7|1.7|7.4|2.7|part|150||Bonduelle|3083681116939
🥣|Céréales Trésor Kellogg's Chocolat Noisettes - 1kg||456.7|7|69|14|part|30||Kellogg S|5050083535079
🛒|Oats & Honey 5X42g||467|8.7|64.3|18.1|part|42||Nature Valley|8410076600790
🍞|Pain Carré Doré 525g||279|9.8|48|4.2|part|87.4||La Boulangère|3760049798265
🐟|Sardines Huile de Tournesol||229|23.5|0|15||||Conserverie Parmentier|3019081238698
🥔|Purée de Tomates||37|1.7|6.1|0.2||||Baresa|20522605
🛒|Provencale||66|1.4|6.4|3.5||||Barilla|8076809543934
🫐|Hipro Myrtille||54|9.4|3.7|0.1|part|160||Danone|3033491482953
🍪|Petit beurre||441|8|73|12|part|16.7||Carrefour|3560070439881
🫘|Pois Chiches Très peu de jus 1/2||119|6|15|2.2|part|130||Bonduelle|3083681085860
🍛|Chili de haricots rouges a la mex||67|4|10|0.3||||Cassegrain|3083681177763
🛒|Pate Crunchy||547|3.7|59.4|32.4||||Ovo maltine|7612100018477
🍞|Petits pains grillés blé complet||408|10|66|10|part|12.5||Marque Repere|3564700582633
🧂|Le Tranché Fin - Dégustation - 45% de sel*||115|22|0.5|2.8|part|30||Fleury Michon|3095754220016
🧀|Sainte-Maure||291|20|1|23||||Soignon|3523230029681
🍪|Biscuits a la cuillere||371|8.5|74|4.3|part|8.3||Bonne Maman|3178530404678
🍫|Pâte à tartiner noisettes cacao||541|8.3|55|32||||Lucien Georgelin|3330720237613
🍫|Les PAF cacao||366|9.7|73|2.3|part|40||Funkie|3760336830678
🥣|Granola chocolat noir||384|10.9|49.2|12.2||||Jordans|5010477370174
🛒|Grilletine froment||427|12|70|9.6||||Pasquier|3182180002092
🍅|Polpa Tomates concassées fines||26|1.2|3.9|0.2||||Mutti|8005110170300
🥘|Poêlée Méditerranéenne 750g||77|2|10|2.7|part|150||Bonduelle|3083681117011
🥣|Bio flocons d'avoine||365|14.2|55.1|6.9|part|40||Crownfield|4056489254157
🍓|Confiture de fraise||250|0.5|61.3|0.3|part|430||Délicia|6111162000839
🧀|Emmental Râpé Fondant||377|28|1|29|part|200||CARREFOUR FRANCE|3270190207696
🍪|Biscuits caramel épeautre||437|9.2|62|15|part|11||Gerble|3175681263130
🛒|Digestive||461.5|6|70|17|part|14.3||Sondey|4056489356042
🛒|Kinder Kinderini||504|6|67.9|23|part|25||Kinder|8000500391228
🥣|Muesli Crunchy chocolat noir et noisettes grillées||471|9|59.5|20.4|part|50||Crownfield|4056489526872
🛒|Cracotte Gourmande||389|12|78|2.6|part|7||LU|3041090063152
🍷|Maille Vinaigrette Légère Vinaigre de Vin Rouge & Échalotes 360ml||342|0.5|4.5|35|part|30|1|Maille|8714100846179
🥒|Cornichons aigres-doux Recette Paysanne||30|0.9|4.9|0.2|part|30||Kûhne|40122274
🍰|Le Moelleux||437|5.9|48|25|part|20||Ker Cadélac|3259426021053
🥣|Activia Céréales||101|3.4|14.3|3.3||||Danone|6111032002208
🫛|Haricots Verts extra-fins 1/2||20|1.4|2.3|0.1|part|110||Cassegrain|3083681094923
🥔|Purée cacahuète||625|25.9|13.5|49.9||||Jean Hervé|3390390010008
🥣|Muesli crunchy 4 noix||460|10.3|58.9|18.6|part|60||Crownfield|4056489210016
🦀|le Breizh Surimi||121|7.5|12|4.8|part|50||Compagnie des Pêches Saint-Malo|3521042004322
🍫|Duo Fourré Goût Chocolat 🍫 Noisette 🥜||452.6|7.5|67.2|15|part|25.3||Belvita|3017760656092
🍪|Biscuit chocolat noir||494|7.6|62|23|part|12.5||Gerble|3175680012937
🍪|Biscuits NUTELLA Biscuits Noisettes et Cacao x12 - 166g||515|7.9|64|24.8|part|13.8||Nutella|8000500310397
🛒|Smooth Peanut Butter||661|29.2|14.9|53|part|30||Maribel|4056489424925
🥣|Muesli fibres Son de blé, Figues, Pruneaux||344|12|53|6||||Bjorg|3229820794549
🥣|Petits flocons d'avoine complète||373|11|68.7|7.6||||Carrefour Bio|3560071270285
🥣|Le Granola Chocolat||405|12|67|8.4||||Funkie|3760336830289
🍫|Lulu L'Ourson Chocolat||392|5.1|59|15|part|30||LU|3048282322646
🧀|Emmental râpé||370.5|27|1|29|part|30||PRÉSIDENT|3228021170046
🫘|Pois chiches||117|6.3|15|2.4||||Sol Mar|20468583
🛒|Love Tofu fumé||164|16|1|10||||Céréal Bio|3175681108943
🍫|Pâte À Tartiner Bio||516|6.4|59|27.5||||Lidl|4335619243873
🛒|Activia bifidus saveur vanille sans arome artificiel 125 g x 4||92|3.6|12.6|3.1|part|125||Danone|3033491351082
🧀|Fromage blanc nature 3,0%mg pot 900g||74|7.3|4.3|3||||U|3256224080435
🛒|Vache qui rit||232|11|6.5|18||||LA VACHE QUI RIT|3073781192339
🍰|La bûche légère -30% M.G||205|23|1.2|12||||Soignon|3523237756009
🍰|Cake fourré saveur fraise||421|4|58|19||||Gerble|06163772
🍪|Cookies bio chocolat noisette||501|7.1|58|26|part|33.3||Carrefour Bio|3270190127871
🍪|Le Sablé pur beurre||501|6.8|70|22|part|62.5||La Mere Poulard|3472860001058
🛒|Lotus biscoff||484|4.9|72.6|19|part|8||Biscoff|5410126006049
🥣|Muesli crisp 4 noix||474.8|10|60|20|part|45||Chabrior|3250390784807
🍫|Croustillant tout chocolat||447|9.4|62|16||||Carrefour|3560071407711
🥣|Muesli Crunchy||445|8.9|62|15.8||||Crownfield|4056489687337
🛒|Spécial mie Complet||220|8.4|36|3.1|part|48||Classic|3560070449675
🍞|Biscottes blé complet Sans sucres* et sans sel ajoutés||383|14|69|3.5||||Carrefour Bio|3560071433277
🥫|Sauce Béarnaise bocal||477|0.5|4|50.9||||Benedicta|3660603004774
🛒|Yaourt à la grecque teneur réduite en matières grasses||58|6|4|2|part|200||Milbona|20416690
🛒|Danone skyr 140 g x 2 nature||57|10|3.9|0.2|part|140||Danone|3033491270864
🐟|Filet de Saumon Purée de Brocolis||109|6.8|8.6|5|part|300||Fleury Michon|3302740483103
🫘|lentilles vertes de France||128|8.3|17|1.7|part|250||Jardin Bio Etic|3760020508593
🍫|Pâte à tartiner Bio - 350g||546.4|6.8|56|32|part|20||Ivoria|3250391660995
🌻|Grainéa granola noix||465|14|51|21||||Marque Repere|3564706604339
🥥|Coco pops||386|6.3|84|1.9||||Kellogg S|5053827175654
🥪|Tartines craquantes Froment||385|13|70|4|part|7.5||Rivercote|20006174
🛒|Golden Wheat Swedish Krisprolls, 7.9oz (225g)||432|10|73|10|part|13||Pagen|7311070032574
🥪|Wraps de Blé Nature||299|9.1|53.2|5.2|part|58||Old El Paso|8410076474438
🐟|Filets de maquereaux marinade au Citron et à l'Olive||233|11|0.5|21||||Saupiquet|3165957813015
🛒|Skyr||50|8.5|3.7|0.5||||PÂTURAGES|3250393048029
🍞|Pain de mie Grand Mie complet||261|9|42|4.9|part|39||Chabrior|3250390272007
🍪|Galettes pur beurre||513|6|63|26|part|28.3||Bonne Maman|3045320057294
🛒|Parmigiano Reggiano||402|32|0|30||||OLUF LORENTZEN AS|8010721001509
🍪|Biscuits NUTELLA B-ready Noisettes et Cacao x6 - 132g||521|7.2|60.7|27|part|22||Nutella|8000500227848
🛒|Kinder délice||455|5.5|58.8|22.6|part|39||Kinder|8000500267103
🦐|Petites gambas compotée de tomates Tagliatelles au pesto||133|6.8|15|4.9|part|280||Marie|3166352967211
🧀|Quinotto Légumes verts Parmesan||132|7.6|15|3.9|part|220||Jardin bio|3456300005837
🥣|Céréales Granola Noix & Graines 350G||454|13|56|18|part|45||U|3256229255630
🌻|Croustillant graines de courge et de tournesol||425|11|61|14||||Carrefour Bio|3560071407773
🥤|Sriracha sauce||131|2.1|28|0.3|||1|Go Tan|8710605030051
🍫|Le Petit Pot de Crème au Chocolat||179|4.7|17.6|9.9||||Nestle|3023290035801
🍪|Sablés bio chocolat noir intense||486|7.1|62|22|part|22||Céréal Bio|3175681060586
🛒|Gifflar||373|7.3|52|14|part|22||Pagen|7311070019780
🐟|Poisson à l'andalouse riz safrané aux petits légumes||102|7.4|9.3|3.7|part|300||Marie|3166352967037
🍝|Pâtes fraîches jambon cru||293|15|39|8.3|part|125||Rana|8001665726573
🥓|Jambon Le Supérieur -25% de Sel||114.3|22|0.5|2.8|part|40||Fleury Michon|3302740047398
🐟|Truite des Pyrénées fumée||159|22.2|0.1|7.8||||Pêcheries Basques|3456700013005
🥭|Skyr mangue passion||87.9|8.9|8.8|1.9|part|140||Siggi'S|3023290063873
🛒|Skyr nature 460g||52.9|8.6|4.4|0.1||||Paturages|3250392712525
🍮|Crème Dessert Chocolat||80|10|6.7|1.5|part|125||LIDL|4056489801771
🛒|Chamonix||340.1|4.2|75.4|1.5|part|13||LU|3017760819121
🛒|Roudor||515|6.2|63|26|part|12.5||St Michel|3023470020016
🍪|Biscuits au Germe de Blé Soja et Orange||457|11|65|16||||SONDEY|4056489843580
🍫|Petit Déjeuner Chocolat||439|7.9|66|14|part|50||Belvita|7622210713803
🛒|Pan Gratí||256|4.4|41|6.2||||Schar|06174988
🥩|Rôti de Porc - 25% de sel*||122|24|0.9|2.5|part|40||Fleury Michon|3095754136010
🐟|Sardines à l'huile d'olive vierge extra||234.5|24|0|12|part|87||Connétable|3263670113815
🛒|Babybel||295|22|0.1|23|part|22||Babybel|3073781178005
🧀|Fromage à tartiner Ail & Fines herbes||333|9|2.2|32|part|16||Tartare|3272770014656
🫘|Lentilles Très peu de jus 1/2||116|8.7|16|0.4|part|130||Bonduelle|3083681085891
🥗|Taboulé à l’avocat||234.1|7.5|24.1|10.9|part|220||Pierre Martinet|3281780895162
🍗|Tendre poulet||101|21|0.8|1.5|part|32.5||Herta|3154230817406
🐟|Sardines à la tomate||181|17|3.1|11||||Parmentier|3019081238704
🥫|Pesto au basilic Vegan||431|2.5|12|41||||Barilla|8076809572569
🥫|Amora Mayonnaise De Dijon Bocal 235g||648|1.2|1.6|70|part|93||Amora|8711200552795
🧁|Petits Muffins Chocolat||434.8|5.1|52.9|23.2|part|13.8||Bonne Maman|3178530408515
🧀|Ftoury Fromage Blanc||225|6|4|21||||Le Berger|6111246721339
🍫|Gerble - Organic Chocolate Cookie Flavored w/ Banana, 132g (4.7oz)||459|9|59|19|part|14.7||Gerble|3175681272941
🍚|Orge, lentilles vertes, riz rouge au naturel||164|4.1|20|5.8|part|250||Céréal Bio|3175681120556
🍲|Gazpacho salmorejo||75|1.1|6|4.9|part|200|1|Alvalle|5410188032161
🛒|L’original||22|1.2|0.5|0.5|part|30||Maille|8712566246496
🛒|Tofu fumé||139|15|1|7.7||||Bjorg|3229820794112
🥣|Muesli Crunchy Fruits Rouges||453|9.3|61|17.4|part|50||Crownfield|4056489526889
🍞|Pain de mie complet||231|8|42.4|2.1|part|23.5||Ekmek|6111246910023
🍗|Blanc de Poulet - Rôti à la Broche||104|21|0.5|2|part|30||Fleury Michon|3095756196012
🍅|Tomate frito||81|1.4|11.6|3|part|400||MERCADONA|8480000171320
🛒|Yaourt Grec||101|3.1|3.5|7.9|part|125||Nestle|3023290077719
🥔|Purée lentilles corail, potimarron||89|4.5|8.5|3.1|part|250||Céréal Bio|3175681104112
🍚|Riz à la Méditerranéenne||164|3.7|29|3.3|part|110||Ben's Original|3487400006929
🥣|Crunchy muesli||439|28|45|17|part|35||Golden Bridge|4068706894367
🥤|Amora Sauce Crudites Nature Bouteille 380ml||253|0.5|4.5|26|part|30|1|Amora|8711200459926
🍪|Croc sablé Goût choco||499|6.1|65|23|part|21||Lu|7622210400574
🧀|Girasoli ricotta epinard||243|7.8|29|10|part|125||Lustucru|3240931545264
🧈|Beurre de cacahuète||622|28|11|50|part|30||Manger Juste|3700146221747
🥣|Muesli noisettes, raisins, seigle complet, blé sans sucres ajoutés||369|9.5|59|7.8|part|40||T&C Bio|3421557501142
🛒|6 tortilla nature||334|9.1|52|9.6|part|42||ACAPULCO|5412514932473
🥫|Pesto alla genovese||397|3|12|37||||Saclà|8001060042308
🧀|Fromage blanc 3,2% de matière grasse||59|7.2|4.3|3.2||||Pâturages|3250390010364
🛒|Skyr nature 900g||52|8.7|3.8|0.5||||U|3256228544483
🛒|Skyr nature islandic Style||62.4|11|4|0.2|part|125||Milbona|4056489021445
🛒|Skyr||62|11|4|0.2|part|150||Milbona|4056489491217
🍚|Nature avec Avoine||55|3.8|3|2||||Alpro|5411188124269
🛒|Jnane nature sans sucre||75.4|4.2|7|3.4|part|110||Chergui|6111126001711
🍔|PRESIDENT BURGER CHEDDAR EMMENTAL 12 TRANCHES 200g||215|14|6|15|part|33.3||Président|3032220061100
🍫|Savane chocolat||432|5.3|48|23|part|30||Brossard|3660140953351
🛒|Digestive Sugar Free||451|8.1|60|19|part|13.9||Παπαδοπουλου|5201004020758
🧈|Beurre de cacahuètes Bio||599|26.1|14.8|49.1||||Go Nuts|3770008500129
🛒|Tomacouli Nature||27|1.2|4.5|0.1||||Panzani|3038352875035
🍋|Houmous extra citron confit & coriandre||306|7.8|9.5|24.7||||L'atelier Blini|3292070006571
🥫|Sauce napolitaine||72|1.4|6.2|3.7||||Barilla|8076809513692
🥫|Tomato Ketchup 910g||102|1.2|23.2|0.1|part|20||Heinz|87157277
🥭|Yaourt a Boire Hipro Mangue||59.7|8.3|5.5|0.5|part|300||HiPRO|3033491729218
🫐|Skyr sans lactose à la myrtille et à la framboise||57|9.8|4.1|0.2||||Isey|5690845000577
🫘|Dahl de lentilles a l'indienne||64|3.5|8|1.5||||Cassegrain|3083681177794
🥗|Salade de boulghour aux cranberries noisettes||202|7.1|24|7.7|part|250||Pierre Martinet|3281780892895
🛒|Merenda||524|3.6|64|28|part|20||Pavlidis|7622201126032
🐟|Soleti||381.3|8.4|72.4|4.5|part|60||Zlatna Dobrudzha|3800082900567
🛒|Gervita||134|6.9|3.7|10.2||||Danone|3033490165000
🛒|Primfrais||255|4.5|3|25||||Les Croisés|3564700568903
🌻|Bjorg Le Croquant - Graines & Chocolat||511|9|55|27||||Bjorg|3229820805023
🍛|Le Chili Con Carne et son riz blanc||123|6.2|15|3.4|part|300||Fleury Michon|3302740484100
🛒|Peanut butter||629|26|13|51|part|500||PROZIS.COM S.A. (ZONA FRANCA DA MADEIRA)|5600826202982
🥤|Viandox 160ml||45|5.4|6.8|0.5|||1|Konrad|3034450001123
🧀|Fromage Blanc Nature 0%||48|7.5|4.5|0||||Classic|3270190020936
🧀|Douceur de brebis nature||132|4.8|5.4|10||||Le Petit Basque|3280241101002
🍪|Biscuits à l'orange Orange et au graines de Chia||452|8.6|65|16|part|11||Gerble|3175681257511
🛒|Teriyaki||161|6|20|4.9|part|220||Céréal Bio|3175681259102
🍚|Duo de quinoa aux legumes||145|4.8|22|3.2|part|250||Jardin Bio Etic|3478820013192
🥣|Muesli croustillant 3 noix||446|11|64|15|part|40||Bio Village|3564707186315
🫐|Myrtille Intense||163|0.5|39|0.2||||Bonne Maman|3608580823490
🌰|Country Crisp mélange de noix||486|11|59|20||||Jordans|5010477369833
🥤|Vinaigrette légère vinaigre balsamique tomates et tomates séchée||318|0.6|5.5|32|||1|Puget|3265478858004
🥫|Sauce tomates et parmesan||66|2.6|5.2|3.6||||Mutti|8005110000775
🥫|Amora Mayonnaise de Dijon® Flacon Souple 710g||648|1.2|1.6|70|part|15||Amora|8711200547982
🥣|Activia muesli graines de chia framboise||110|5.9|15.7|2.6|part|171.5||Activia|3033491402807
🥧|Tartelettes citron||453|6|66|18|part|13.9||Bonne Maman|3178530402988
🫘|Nappés intenses Eclats de fèves de cacao||509|8.5|58|25||||Bjorg|3229820804439
🛒|Napolitain l'original||429|4.4|57|20|part|30||LU|7622201815516
🍝|Pâtes farcies aux légumes à la sauce tomate bio||74|1.8|12.2|1.7||||Jardin Bio Etic|3478820023726
🛒|Bran Flakes||362|10.3|65.7|2.6|part|50||Crownfield|20621483
🛒|Special k||390|8|83|1.4||||Kellogg S|5059319024349
🥤|Flying Goose Brand Sriracha Scharfe Chilisauce||139|2.3|28|1.2|||1|Flying Goose Brand|8853662056012
🛒|Skyr sur lit aux fruits rouges||76|7.8|12.2|0.5||||Yoplait|3329770073272
🛒|Riche En Protéines Spécialité Laitière||67|11|3.6|0.4|part|125||LIDL|4056489745518
🍚|Bjorg Buscuit Avoine Citron Graines de chia||445|9|62|16|part|21.7||Bjorg|3229820797366
🛒|Gran Cereale classico||461|8.3|60|19|part|11||Gran Cereale|8076809582209
🥪|GLuTEN FREE Sandwich Chocolate||477|5.7|63|21|part|22.5||GALLETAS GULLON S.A.|8410376061789
🫘|Lentilles façon petit salé||135|8|17|2.3|part|250||Jardin Bio Etic|3760020508883
🍚|Croustille Avoine Nature||380|10|71|4.6||||Kellogg S|5059319039695
🥓|HERTA LE BON PARIS Jambon sel réduit x4 - 140g||102|21|0|2|part|35||HERTA|3154230809517
🐟|Joly Thon Entier||175|33|1|1.1||||Joly|6111162000181
🥤|Tomato Ketchup||81|1.3|18.1|0.1|part|15|1|LIDL|4056489470847
🥫|Maille Moutarde Fine de Dijon Verrine 165g||14|0.8|0.5|1|part|9||Maille|8712100872273
🛒|Activia bifidus nature 125g x 4||62|3.4|4.4|3.4|part|125||Activia|3033491147067
🍎|Pomme vanille||86|0.3|20|0.1||||Andros|3045320083453
🍪|Galette Épeautre Son d'Avoine||370|17|64|2.9|part|7.5||Bjorg|3229820780955
🥗|Taboulé oriental||187|4.3|24|7.8|part|300||Carrefour|3270190207498
🥘|Parmentier de saumon 🐟||154|7.8|7.6|10||||Maison Briau|3571492670004
🍫|Pate à tartiner cacahuète||612|22|18|49||||Andros|3608580144052
🥣|Muesli avoine chocolat||399|11|61|10||||Bjorg|3229820800844
🥣|Flocons d'avoine petits - paquet 500g||380|10|59|9.1|part|40||U|3256228686619
🥫|Amora Sauce Burger 260g||240|1.1|11|21|part|15||Amora|8722700125174
🫒|Olives vertes dénoyautées||172|1|0|18||||Baresa|20443375
🛒|A la grecque||93|3.4|4.1|7|part|110||Danone|3033492039705
🛒|Yaourt au Lait Entier saveur Vanille||97|3.3|14|3.1|part|125||Malo|3278692111169
🍪|Sablés sarrasin miel saveur citron||472|7.9|67|18||||Céréal Bio|3175681060524
🍪|La grande galette||512|7.5|63|25|part|16.9||La Mere Poulard|3472860001706
🍪|King cookies||483|5.2|61.5|24||||Excelo|6111259343108
🍛|Tajine de Légumes Grillés 1/2||94|1.4|11|4.4|part|187||Cassegrain|3083681029994
🫘|Haricots Rouges façon Chili 1/2||69|4.4|9.9|0.6|part|200||Bonduelle|3083681040609
🥜|Cacahuètes - grillées & salées||619|24.4|11|51.2||||Alesto|20014384
🛒|Flakes fruits rouges||382|8.9|77.5|2.6||||Crownfield|20621452
🍯|Cruesli miel et noisettes||460|7.7|63|18|part|45||Cruesli|3168930158158
🛒|Coulommiers Doux et Crémeux||283|18|1|23|part|30||CF&R|3176582033563
🧈|Beurre de Cacahuètes Extra-Crunchy||622|26|13|50||||Skippy|0037600106412
🍞|Pain campagnard aux graines||270|4.5|47|5.3|part|50||Schar|8008698022214
🐟|Filets de MAQUEREAUX BLANCS AU NATUREL||172|23|0|9|part|95||Carrefour|3560071175856
🐟|Filets maquereau naturel||238|19|0|18|part|95||Marque Repere|3564700747322
🛒|Le petit suisse gervais nature 9,5% 60 g x 6||136|9.3|3.6|9.5|part|60||Gervais|3033491451683
🛒|Yaourt nature 4 x 125 g||50|3.9|4.3|1.9|part|125||Vrai|3273220530351
🍪|Sables coeur a la figue||383|4.7|66.3|10.1||||Tower Gate|20086862
🍗|Herta le bon poulet sans nitrite -25% de sel||101|21|0.9|1.5||||Herta|3154230817468
🥗|Taboulé au poulet à la ciboulette||171|5.5|20|7.2||||Pierre Martinet|3281780085105
🛒|HERTA Allumettes Fumées conservation sans nitrite - 2x75g||239|17|0|19|part|50||Herta|3154230802310
🥓|HERTA LE BON PARIS Jambon sel réduit sans nitrite x2 -70g||102|21|0|2|part|35||HERTA|3154230810100
🐟|Sardines au naturel||149|23|0.5|6.3||||Cap Rousset|3251870003838
🥫|Sauce tomate Basilic Jardin BIO||52|1.6|6.2|1.7||||Jardin Bio|3478820023641
🥫|Amora Moutarde Mi-Forte Bocal 415g||271|5.9|2.6|25|part|10||Amora|8720182460042
🍚|Rata & Quinoa||99|1.9|8.7|5.7|part|187.5||Cassegrain|3083681148916
🛒|Yaos||127|3.9|4.4|9.9|part|125||Nestle|3023290076354
🧀|Danone fromage blanc 3,2% de mg 825 x 1||60|7.7|3.9|3.2||||Danone|3033491273810
🍰|Skyr sans lactose Cheesecake au citron||59|9.5|4.8|0.2||||Isey|5690845000614
🧀|Comté Le Montarlier||406.3|26|0|34|part|30||Président|3228023230090
🧀|Cancoillotte IGP fabriquée en Franche-Comté||138|16|0.5|8||||Reflets De France|3245390032034
🍫|Choco Bisson cacao||490|6.9|64|22||||Bisson - Ekibio|3760005025176
🍕|Dolce pizza prosciutto||205|12|27|5|part|200||SOCIETE DES ETS BOUGRO ' SODEBO'|3242272346050
🥗|Mon taboulé au poulet à la ciboulette||171|5.5|20|7.2||||Pierre Martinet|3281780025514
🍞|Ptits pain bretzel||338|7.7|49|11|part|45||Pasquier|3256540002494
🐟|Filets de Maquereaux Sauce Tomate et Basilic||173|11|2.8|13||||Saupiquet|3165957222015
🛒|Kiri au skyr||198|10.2|3|16||||Kiri|3073781226171
🍪|Sablés sésame & pavot||490|8.6|59|23|part|10||Cereal bio|3175681060494
🛒|Nappés lait||504|7.9|62|24||||Bjorg|3229820804613
🍚|Prince goût tout Choco au blé complet||465|7.1|67|18|part|20||LU Prince|7622210450098
🥕|Carottes râpées au jus de citron de sicile||94|0.9|4.7|7.3||||Carrefour|3270190212980
🛒|Tofu rosso||223|17|5|15||||Taifun|4012359010117
🥪|Wraps Blé Complet Extra Moelleux||293|9.1|47.8|6|part|58||Old El Paso|8410076475916
🐟|Sardines généreuses au piment||194.8|23|0|15||||Connétable|3263670128116
🥤|Sauce soja salée||63|9.1|2.1|0.5|||1|Suzi wan|4002359017988
🛒|Yaourt le nature||45|3.8|5.1|1|part|125||Danone|3033490004514
🛒|Creme dess.vanil.bio||144|3.8|18.6|6|part|95||Les 2 Vaches|3661344288676
🌰|Choco Noisette||477|7.4|60|22|part|20||Gerble|3175680013231
🐟|15 Bâtonnets de Colin d'Alaska||185|13|15|7.9|part|30||Lidl|20155087
🥘|St Jacques fondue de poireaux & Riz Basmati||144|5.8|16|6.2|part|280||Marie|3248832967611
🛒|Maxi tranches complet||267|9.2|44|4.7|part|39.3||Carrefour Classic|3560071472719
🍞|Pain campagnard avec du sarrasin et de levain||235.4|4.1|44|2.7|part|48||Schar|8008698002599
🐟|Thon entier au nature||109|25|0|1||||Petit Navire|3019081239626
🧀|Fromage blanc||76|7.2|3.7|3.6||||Vrai|3273220504055
🛒|Parmigiano Reggiano||402|32|0|30||||Casa Azzurra|3760056260076
🍪|La Grande Galette 1905||501|6.7|70|21|part|16.7||St Michel|4017100499715
🫘|Haricots Coco cuisinés aux Tomates||77|4.7|11|0.3|part|217.5||Cassegrain|3083681001808
🫛|Haricots Verts extra-fins 1/4||20|1.4|2.3|0.1|part|110||Cassegrain|3083681057843
🛒|100% mie nature||266|7|48|4.3|part|23.8||Harrys|3228857001965
🥫|Pesto verde||374|4.7|3.9|37||||Garofalo|3700935390135
🥫|Mayonnaise 5 ingrédients||692|1.2|0.5|76|part|15||Amora|8710522924327
🫘|Soja Sauce||77|10|3.2|0|part|15||Kikkoman Foods Europe B.V.|8715035110809
🛒|Tofou fumé au bois de hêtre||165|16|1.1|10||||Soy|3259010005018
🛒|Pane Integrale Di Segale||186|4.2|34.6|1.2|part|72||Grafschafter|20507336
🥫|Panzani sauce pesto rosso 200g||281|4.7|14|22||||Panzani|3038359005572
🥫|Barilla sauce tomates cuisinees 400g||68|1.3|6|4||||Barilla|8076809570596
🌽|Maïs doux Coquant||77|2.6|11.5|1.7|part|285||Freshona|20153229
🌽|Maïs SSA 1/2||80|2.9|10.8|1.9|part|140||Dennree|3083680025881
🍎|Léa Nature - Pomme Vanille bourbon||55|0|13|0||||Jardin Bio Etic|3307131305170
🍪|Müsli oat biscuits||466.7|10|56.7|20|part|30||Emco|8595229900504
🍝|Ravioli pur bœuf sans colorant ni conservateur||87|3.9|12|2.3|part|400||PANZANI|3038352880206
🛒|Suprêmes soufflés Nature 4x120g||216|5.8|14|15||||Saint jean|3266140058272
🍝|Lasagnes de bœuf à la crème de mozzarella||151|7.2|13|7.5||||Maison Tino|3338310001279
🥫|Sauce tomate basilic||64|1.6|7.6|2.6||||Rapunzel|8076809535755
🍓|Yop fraise||65|3|10.6|0.8||||Yoplait|3329770075313
🍫|Chocolat Kinder Chocofresh fourré lait noisette x5||577|7.3|40.2|42.7|part|20.5||Kinder|8000500309469
🛒|Fourrés vanille bio||484|7.4|67|20||||BJORG|3229820787442
🧈|Beurre De Cacahuètes Crémeux Au Chocolat Et Noisettes||607|19|32.5|46||||Menguy S|3327272108096
🍞|Pain mie sandwich bio* cereales 500g||292|9.3|44|7.7|part|36||Bien|3760049794397
🧀|Fêta Brebis AOP||271|16.4|0.5|22.6||||Salakis|5202258025773
🍰|Moelleux Pépites de Chocolat||382|5.8|49|23|part|28||Gerble|3175681135024
🛒|Tzatziki||182|5.7|3.3|16|part|200||Blini|3292070007905
🛒|Nature sans sucres 12 x 100 g||41|4.6|0.5|2.4||||Sojasun|3273220081068
🍝|Le Ravioli pur boeuf||87|3.8|13|2.3||||PANZANI|3038352880305
🥒|Concombre fromage blc 320g||86|1|3|7.5|part|320||Bonduelle|3083681149975
🐟|Colin d'Alaska MSC - 7 Céréales & Graines||208|13|19|7.2|part|125||Findus|3599741005605
🍚|Tortillas blé nature||329|8.3|51|9.8||||Danival|3431590015803
🥩|Foie de Morue nature au sel de Guérande||560|4.6|2.3|59|part|121||Connétable|3263670923414
🛒|Houmous bio||312|7.6|8|26.6|part|160||L'atelier Blini|3292070008551
🥫|Amora Mayonnaise 5 Ingrédients 235g||697|1.5|0.5|76|part|15||Amora|8710522921500
🍪|Sablé de Retz Le Véritable||459|7.5|76|15|part|6||St Michel|3023470010017
🍪|Cuetara Digesta Light 200G Marie Cookies||447|6.1|69|17|part|6.1||Cuétara|8434165437418
🧀|4 Röstis de légumes et cheddar||118|3.9|10|6.2||||Picard|3270160873555
🍞|Pain de mie seigle et céréales||255|9.4|45|3.1|part|47||Marque Repere|3564700883563
🍞|Pain de mie extra-moelleux nature||284|8.3|51|4.2|part|25||Lidl|4056489007166
🥓|HERTA LE BON PARIS Jambon conservation sans nitrite x2 - 70g||102|21|0|2|part|35||HERTA|3154230809838
🐟|Sardines sans aretes huile d/'olive||208.2|24|0|12||||Connetable|3263670126419
🍎|Pom'Potes (Pomme/Poire)||57.8|0.5|12|0.5|part|90||Pom' Potes|3021769505626
🫐|Skyr sur lit aux myrtilles||80|7.8|11.1|0.5||||Yoplait|3329770073289
🥔|Purée Pomme Poire Williams||52|0|12|0||||Jardin Bio Etic|3478820008235
🛒|Jogurt jagoda||65|10|6|0.3|part|200||LIDL|4056489258346
🛒|Fourré figue||358|4.6|67|11|part|18||Gerble|3175681290303
🍪|Biscuits à l'avoine complète nature bio 130g||443|8|65|15||||U|3256229232068
🥨|Crackers||485|7.8|61|23|part|30||Pladis (UK) Limited|5000396021202
🍰|Gâteau IKEA||100|1|12|5|part|20||Ikea|7315122030709
🥘|La Poêlée Champêtre 950g||45|2.6|5.5|0.4|part|150||Bonduelle|3083681117042
🍞|Biscottes braisées||370|14|59|5.6||||Carrefour|3560070401826
🍞|Pain de mie grandes tranches nature sans sucres ajoutés 500G||286|7.6|48|6.3|part|33.3||Bien|3760049794380
🥔|Purée de tomates||36|1.6|5.1|0.5|part|500||Mutti|8005110004766
🧀|Fromage blanc 0% de matière grasse||46|7.5|4.7|0.5||||Pâturages|3250390010098
🫘|Sojade nature||52|4.8|1.6|2.9||||Sojade|3273220181027
🛒|L'original noir||528|5.1|56|30|part|25||Côte d'Or|5410081200445
🍫|Petits coeurs chocolat||507|5.9|63|25|part|28||Kraft Foods|3056440032696
🍫|Petit dej’ pepites de chocolat & miel||466|8.4|62|19||||Gerble|3175681290433
🍪|Musli Oat biscuits (Blueberry)||439|7.3|62|17||||Emco|8595229901075
🍚|Blé, riz rouge, quinoa||159|4.9|26|2.9|part|220||Céréal Bio|3175681157774
🍚|Riz aromatisé au citron et romarin||160|3.2|31|2.3|part|110||Ben S Original|3487400007001
🫘|Flageolets préparés 1/2||98|6.5|13|0.8|part|132.5||Cassegrain|3083680085335
🫘|Haricots rouges Très peu de jus 1/2||108|7.7|14|0.6|part|125||Bonduelle|3083681085990
🧁|Muffins complets||228|11|37|2.8|part|62.5||Épi D'Or|3564700462874
🍞|Pain de table Bio aux graines de lin & tournesol 400g||320|9.6|43|11|part|30.8||La Boulangère|3760049798746
🐟|Sardines généreuses à la tomate sans huile||170|18|1.6|10||||Connétable|3263670128413
🥣|Purée de pommes sans sucres ajoutés||54|0.9|12|0||||Vergers Gourmands|4056489223191
🫘|Danone ALPRO® Yaourt Soja nature non sucré 400g||42.3|4|0|2.3|part|400||Alpro|5411188138099
🍪|Le Biscuit De Natty||499|7.4|61|24|part|25||Bjorg|3229820112046
🍪|Petit beurre tablette Chocolat noir||493|7.5|60|24|part|2||Carrefour Bio|3270190128519
🍪|Sablés Avoine Chocolat||477|7.5|61|21|part|16||Karéléa|3456300014235
🍪|Palets Bretons||514|7|62|26|part|31.3||Carrefour|3560071231019
🍪|Biscuits NUTELLA B-ready Noisettes et Cacao x15 - 330g||521|7.2|60.7|27|part|22||Ferrero|8000500223369
🥧|Mini tartelettes||492|8.5|60|24||||Rigoni di Asiago|8052575092098
🥣|Bio organic 4 céréales||463|7|67|17||||Gullin|8410376050837
🍚|Riz au curry et légumes||168|3.6|33|3.7||||Ben S Original|3487400006776
🦀|Bâton surimi||115|8.1|11|4.3||||Marque Repere|3564700309575
🍞|Pain de mie Grandes Tranches 7 céréales||283|8.2|46|6.5|part|39||Lidl|20712785
🐟|Thon entier au naturel albacore||109|25|0|1||||Petit Navire|3019081239862
🛒|Vanilla||250|4.3|19.9|16.9|part|87||Häagen-Dazs|3415581101010
🍋|Brassé Jus de Citron||87|3.6|11.9|3.1||||Les 2 Vaches|3661344221819
🧀|Fromage à tartiner Ail & Fines Herbes||348|7|2.3|34.5|part|20||Savencia|3272770099387
🛒|Oreo Double Creme||492|4.3|67|22|part|14.2||Oreo|7622210137258
🛒|Grissini||476|13|60|19|part|12.5||Florelli|3760077537249
🥪|Tortilla Wraps Vollkorn||284|8.8|45|6|part|62||Grafschafter|4335619022126
🐟|Filets de maquereaux Escabèche||224|11|2.3|19||||Saupiquet|3165958535015
🐟|Filets de maquereaux au naturel 176g||190.4|22|0.6|11||||Odyssee|3250392798390
🛒|Filets de maquerau blanc grilles||140|26.6|0|3.7|part|81||Nixe|4056489943556
🌿|Houmous à la Libanaise Thym & Sésame Doré||322|7.2|7.5|27.7||||L'Atelier Blini|3292070009947
🥫|Amora Mayonnaise Recette Fouettée Flacon Souple 398g||652|1.2|1.8|71|part|15||Amora|8712566145003
🥫|Sauce Barbecue||138|0.9|32|0||||Heinz|87157154
🍞|Pain complet au sarrasin||224|7.5|33|3.6|part|40||Gerble|3175681272903
🐟|Sardines à l'huile d'olive et herbes de Provence||227|23|0|15|part|95||Parmentier|3019081238681
🐟|Truite Fumée de France||155|22|0.5|7.4||||Ovive|3392780002648
🐟|Sardines à l'huile d'olive extra vierge||222|24|0.5|14|part|47.5||Marque Repere|3564700304938
🥫|Sauce tomate Provencale||47|1.6|6.3|1.1|part|200||Jardin Bio Etic|3307130605004
🛒|Yaourt vanille de Madagascar||95|2.9|12.9|3.2|part|125||Nestle|3023290234853
🍰|Brossard le cake à l'anglaise||351|4.1|61|9.3|part|57||Brossard|3088866541056
🛒|Skyr végétal nature||60|7|0.3|3.1||||Sojasun|3273221113195
🛒|NESTLÉ DESSERT Noir 3x205g||548|6|50.7|34|part|25.6||Nestle|7613035040762
🍨|Crème glacée Vanille de Madagascar||185|2.4|24|8.4||||Carte D'Or|8711327615380
🛒|Leerdammer original 16 tranches 400g||328|26|0.1|27.5|part|25||Leerdammer|8721800402031
🍪|Biscuits fourrés goût fraise||398|5.3|75|8.4||||BN|3061990143372
🛒|Crunchy Oats & Honey Family Pack Cereal Bars x||466.7|8.7|64.3|18.1|part|42||Nature Valley|8410076600837
🍲|Gaspacho||37.5|0.6|3|2.3|part|200|1|Chef Select|20645342
🍚|Recette indienne quinoa et curry||145|5.4|12|6.7|part|220||Céréal bio|3175681085398
🍚|Quinoa Tomates Olives||146|5|22|3.5|part|250||Bjorg|3229820181899
🥘|Risotto poulet & cèpes, crème fraîche, petits oignons||129|5.6|14|5.6|part|280||Fleury Michon|3302740606106
🥗|Préparation Taboulé menthe citron||165|5.7|32|1.4|part|175||Tipiak|3600900005159
🧈|Beurre d'arachide crémeux||600|20|20|53.3|part|15||Kraft|0068100084245
🥓|HERTA LE BON PARIS Jambon à l'étouffée x6 -255g||104.7|21|0|2.3|part|42.5||HERTA|3154230809357
🐟|Sardines à l'huile de tournesol||222|26|0.5|13|part|45||Cap RoussetFerrigno|3251870002770
🥫|Panzani - spf - sauce bolognaise pur boeuf 400g||85|4.5|6.2|4.3||||Panzani|3038359007620
🥤|Sauce salade sans huile dijonnaise||52|1.6|4.2|1.8|part|10|1|Le Jardin d'Orante|3217450004428
🛒|Tzatziki Extra||108|4.6|3.7|8.2||||L'Atelier Blini|3292070005147
🥫|Sauce pesto avec fromage ricotta et noix 190g||389|5.6|10|36||||Barilla|8076809517881
🛒|Salsa César||450|1.6|8|45|part|50||Heinz|8410066112845
🛒|Yaos Le Yaourt à la Grecque Stracciatella 125 g||148|2.6|15.1|8.2|part|125||Nestle|3023290032114
🛒|yaourt Envia||57|8.3|4.1|0.3|part|125||Germany|4056489857396
🛒|Parmigiano reggiano||402|32|0|30|part|30||CARREFOUR FRANCE|3560070157198
🍪|Biscuits à l'avoine complète et aux pépites chocolat bio 130g||461|7.7|62|19||||U|3256229232075
🍚|TREK PROTEIN AVOINE - Biscoff (3x1p)||468|18|43|24|part|50||TREK|5060088700822
🍛|Le couscous à la marocaine||143|8.2|11|7.1|part|450||Fleury Michon|3302740003868
🛒|Chapelure dorée||360|9.5|79.5|1.6|part|250||Tipiak|3165440007808
🥐|Pain au seigle complet||218|5.1|35|1.3|part|70||Marque Repere|3564700743959
🍞|Pain grillé au blé complet||384|11|72|4.2|part|41.5||Bio Village|3564707084062
🛒|ORIGINAL au seigle||336|9|62|1.5|part|11.4||Barilla Sverige AB|7300400118118
🍗|Blanc de dinde Sans Nitrite||102|22|0.5|1.3||||Fleury Michon|3302740059162
🥓|Le Jambon Supérieur sans Couenne sans Nitrite||106|20|0.8|2.7||||Lidl|4056489613350
🌭|HERTA KNACKI Saucisses 100% Poulet x10 - 350g||207.4|16|2.1|15|part|70||Nestle|7613035289291
🐟|Sardines au naturel||161|22|0|8.1||||Carrefour|3560071267995
🥫|Pesto verde||447|2.6|3.2|46||||Carrefour|3245413808196
🥫|Sauce Arrabiata||288|2.2|7.1|27||||Saclà|8001060001329
🥫|Sauce apéritif Guacamole||77|1.7|9.5|3.2|part|15||Old El Paso|8410076421449
🛒|Petit nesquik||160|4.2|21.6|6.1|part|60||Nestle|3023290007310
🍫|Tablette BIO dégustation Chocolat noir - 100g||581|8.1|38|42||||Ivoria|3250391737284
🍓|Framboise Passion||82|3.7|11.8|2.1||||Sojasun|3273220082188
🍪|Le Palet pur beurre||517|6.8|65|26|part|15.6||La Mère Poulard|3472860004011
🛒|High Protein Vanilla Pudding||75|10|5.2|1.5|part|200||Milbona|4056489216155
🧀|Emmental Français Sans additif||382|28|0.5|30||||Entremont|3123930711703
🛒|Parmigiano reggiano||402|32|0|30|part|60||Giovanni Ferrari|8001230000787
🍓|Cracotte Fraise||375|5|80|4.9||||Lu|3041090061646
🍓|Lunettes fraise||436|6|68|15|part|50||Bjorg|3229820789118
🛒|Crunchy||478|7.5|64|20||||Bjorg|3229820803401
🍝|Lustucru ravioli pur boeuf||259|8.9|38|7.4||||Lustucru|3240930116120
🥗|Taboulé aux tomates||109|3.8|20|1.3||||Garbit|3261055420503
🐟|Filets de maquereaux grillés||329|17|0.5|29|part|120||Saupiquet|3165950216080
🐟|Truite arc-en-ciel fumée à froid, en tranches||168|20.1|0|9.7||||Nautica|4056489387602
🛒|Panzani tomacouli nature 200g||27|1.2|4.5|0.1||||PANZANI|3038352875066
🛒|Skyr Stracciatella||103|9.2|9.6|3.1|part|140||Siggi's|3023290078518
🍰|Cake & Choc||428|5.5|56|21|part|35||Milka|7622300784751
🌿|Salakis Herbes de Provence||293|14.6|0.8|25.8||||Salakis|3023260005872
🍪|Biscuits Farine de Blé et Graines de Sésame||491|8.8|64|21|part|18.4||Bjorg|3229820181738
🧈|Petits beurre fourres chocolat||478|6.8|68|19||||Jardin Bio Etic|3456300018042
🛒|Nature||146|16.5|1.1|7.8|part|70||The Tofoo Co.|5034467000216
🍞|Biscotte blé complet||386|14|62|6|part|26||Brioche Pasquier|3182189999829
🍅|Atún con tomate||155|17|2.7|8.5||||BOLTON FOOD S.L.|8410111000707
🛒|Skyr bio nature||57|10|3.9|0.2||||Les 2 Vaches|3661344912533
🧀|Feta - Fromage||287|18|0.7|24||||CARREFOUR FRANCE|3560070149278
🛒|Dahl||92|4.6|6.8|3.9|part|220||Céréal Bio|3175681259096
🍛|Couscous Oriental légumes cuisinés et poulet émincé||92.3|6.9|11|1.8|part|300||WeightWatchers|3248832940522
🍞|Pain spécial Vollkornbrot au seigle 500g||218|5.5|41|1.5|part|71.4||U|3256225436095
🍞|Pain mie à la farine complète grande tranches 500g||273|8.4|46|5.1|part|35.7||U|3256228667113
🍞|Pain de mie grandes tranches complet||255|9.3|40|4.8|part|78||Marque Repere|3564700596968
🍞|Warburtons Toastie Sliced White Bread 800G||244|9.1|46.4|2|part|47.4||Warburtons|5010044000121
🌭|Original Knacki 100% Pur Porc -25% de sel||264.2|13|1.3|23|part|70||Herta|3154230815945
🐟|Sardines sauce tomate||140|19|0.8|6.7|part|135||Carrefour Classic|3245412542862
🐟|Thon Entier Au Naturel||118|27|0|1.1|part|93||Un Pêcheur Sanchant Pêcher Doit Savoir Pêcher Sans Épuiser L|3263670801606
🥤|Sweet Chilli sauce||155|0.5|36.2|0.2|part|15|1|Kania|20170196
🥫|Sauce basilic aux tomates fraîches de saison||50|1.3|6.5|1.8|part|105||Panzani|3038359011481
🥫|Moutarde de dijon bio||155|7.2|2.4|12|part|15||Bouton d'or|3250391781966
🥫|Sauce tomates cuisinées||51|1.4|5.3|2.3||||Mutti|8005110003363
🫘|Sojasun myrtilles 4x100g||76|3.7|10.5|2.1||||Sojasun|3273220083260
🥣|Compote de pomme||54|0.5|12|0.5||||Marque Repere|3564700855218
🧀|Comté 8 tranches||341.7|26|0.5|34|part|15||Entremont|3123930617777
🧀|Emmental râpé||371|27|1.9|29|part|30||Marque Repere|3564700014660
🛒|Parmigiano reggiano||402|32|0|30|part|15||Les Croisés|3564700203156
🛒|la Hollandaise 8p chedar||270|10|7|23||||La Hollandaise|6111203005779
🍪|Biscuit Chocolat Céréales||440|17|57|14||||Gerlinéa|3175681797420
🫘|Lentilles vertes||328|25|45|1.8|part|60||Marque Repere|3564700001226
🍞|Petits pains grillés au blé complet||378.6|12|65|6|part|38||Chabrior|3250390002550
🍞|8 Pains au lait||357|8.7|53|12|part|35||Carrefour Bio|3560070370436
🍞|Petits Pains Grillés Au blé complet||414|12|68|6.3|part|12.5||Marque Repere|3564700121511
🍞|Pain de mie à la farine complète* biologique||273|8.4|46|5.1|part|35.7||Auchan|3596710473625
🐟|Sardines à l'huile olive vierge extra||245|23|0.5|17||||U|3256222215143
🥤|Amora Sauce Crudites Caesar Bouteille 380ml||230|2.1|5.4|22|||1|Amora|8711200461004
🌰|Pudding High Protein Noisettes||77|10|5.8|1.5|part|200||LIDL|4056489472261
🍨|Glace au Nutella||343.6|4.1|29.8|23|part|48.9||Nutella|8000500425183
🛒|Cancoillotte Nature||155|13|0.5|11||||Nos Régions Ont Du Talent|3564709051727
🍅|Panzani sce tomapizza tomates & origan 390g||47|1.5|6.5|1.4||||Panzani|3038352876506
🥗|Macedoine de legumes||133|3|5.5|10|part|320||Bonduelle|3083680566131
🫘|Lentilles vertes butternut rôtie et haricots rouges||122|5|10|5.5|part|250||Cassegrain|3083681178692
🥘|Poêlée de légumes à la provencale||63|1.3|4|4.3|part|300||Picard|3270160754656
🫘|Trio de lentilles à la moutarde à l'ancienne - Végétal||131|7.2|14|4.1||||Pierre Martinet|3281780890006
🛒|Yaos Le Yaourt à la Grecque Nature||101|3.1|3.5|7.9|part|125||Nestle|3023290223055
🛒|Hipro||56|9.4|4.4|0.1|part|160||HiPRO|3033491724633
🍓|La Paille d'Or aux fraises||363|4.2|82|1.1|part|21||LU|3017760544795
🍪|Sablés authentiques Épeautre||450|8.7|67|15|part|11.9||Bisson|3760005021307
🍫|DINOSAURUS Chocolat||496|5.8|65|23|part|18.8||Lotus|5410126004021
🍪|Gullon Sugar Free Digestive Cookies||430|6.2|68|16|part|13.5||Gullón|8410376040913
🥗|Taboulé aux tomates fraîches 3/4 personnes||117|4.2|19|2.1||||Garbit|3038353421309
🥘|La Poêlée Rustique 750g||100|2.4|15|2.9|part|150||Bonduelle|3083681116977
🫛|Petits Pois et Carottes 1/2||22.5|3.6|7.6|0.7|part|132.5||Cassegrain|3083681095319
🛒|Tofou Nature||145|14|1|9|part|125||SOY|3259010101208
🛒|Peanut Butter creamy||660|23|26|50|part|15||Carrefour|3560071492991
🥪|6 Wraps||362|9.3|54|8|part|61.7||Carrefour|3560070386352
🍞|Biscottes complètes||387|13|64|6.1|part|33||Bio Village|3564707002158
🍞|Petits pains grillés au froment||407|9.5|73|7.8||||Maître Jean Pierre|4056489039532
🥪|Plain wraps de blé||296|7.9|51|5.9|part|62||Snack Day|4335619022119
🛒|The rustik bakery||273|11|38|3.8||||BIMBO S.A.|8412600028131
🥓|LE BON PARIS Jambon Fumé sans nitrite x4 - 140g||109.2|21|0.9|2.4|part|35||HERTA|3154230810049
🥫|Amora moutarde flacon265g||145|7.7|2.7|10|part|10||Amora|3250546610271
🛒|Houmous||324|6.7|8.5|28||||Carrefour Extra|3560071010522
🛒|Coeur de lait||234|8|9|20||||Danone|6111206000696
🍚|Avoine Sésame||484|10|60|21|part|11||Bjorg|3229820799865
🥪|Sandwich le méga - Poulet rôti oeuf x3||272|9.5|30|12|part|230||Sodebo|3242272981558
🍕|Pizza 4 saisons||191|6.7|24|7.2|part|420||PICARD SURGELES|3270160717668
🛒|Peanut Butter||653|23.1|12|55.6||||Mcennedy|20474478
🫘|Haricots rouges||111|7.7|15|0.8|part|125||Carrefour|3245412621963
🛒|22 TRANCHES SANS CROUTE Nature Sans Sucres Ajoutés||273|8.7|48|4.2|part|21.6||Jacquet|3029330068549
🛒|Le Tranché Fin - Dégustation||115|22|0.5|2.8|part|30||Fleury Michon|3095756102013
🥫|Mayonnaise à la moutarde de Dijon||733|1.3|2.8|80||||Carrefour Bio|3560070503445
🥤|Sauce soja sucrée||240|3.8|50|0|||1|Kikkoman|8715035250307
🧀|Fromage blanc 0%||47|7.3|4.4|0||||Delisse|3564700425923
🛒|Greek Yogurt 0% Fat||54|10.3|3|0||||FAGE|5201054017418
🛒|Skyr sans lactose Stracciatella||67|9.1|3.9|1.5||||isey SKYR|5690845000621
🧀|Feta||278|17|0.7|23|part|150||Les Croisés|3564706614673
🍫|BelVita Original Petit Déjeuner pépites de chocolat||442|8.7|67|14|part|12.5||belVita|3017760472890
🛒|Tielles de Sète||272|8.6|24|15|part|150||Pêcheries Sétoises|3456700070022
🍕|Ristorante - Pizza vegetale||192.7|6.7|22|7.9|part|385||Dr. August Oetker Nahrungsmittel KG Bereich Tiefkühlkost|4001724039143
🥪|American sandwich Protein + aux graines||258|15|40|2.7|part|32.1||Harrys|3228857002573
🍞|Pain tranché au seigle 500g||220|7.1|42|1.2|part|62.5||U|3256225436101
🫘|Pois & Fèves Tomate||118|20|4.9|1.3|part|30||Happyvore|3760324300336
🐟|Filets de maquereaux Huile d'Olive Vierge Extra||233|20|0|17||||Petit Navire|3019081241599
🐟|Sardines à l'huile de tournesol||214|22|0|14|part|95||Carrefour|3245412542657
🐟|Sardines de Bretagne||204|24|0|12||||Reflets De France|3560070894772
🥫|Mayonnaise classique||658|1|2.8|71|part|15||Lesieur|3011360030474
🧀|Fromage blanc nature||70|7.5|3.3|3||||Carrefour|3560070778065
🛒|Yaourt nature brassé||65|4.2|5.5|3.2|part|115||Lait 2 Vaches|3661344961326
🛒|Quadro l'original||527|6.6|55|30||||Cémoi|3173289105708
🍚|Boulghour de blé à la Tunisienne au Raz-El-Hanout||159|6.3|21|4.1|part|220||Céréal Bio|3175681072763
🍕|Pizza Mozzarella||243.7|10|23|12|part|355||Dr Oetker|4001724039112
🥔|Purée delice||55|2.2|5.3|2.2||||Bonduelle|10836813
🥜|Cacahuètes non salées||621|27|10|51|part|25||Marque Repere|3564700537404
🛒|Peanut Butter - Smooth||603|27|12|48||||Go On|5900617038289
🥪|Tartine p'tit dej nature ssa 410 gr||278|9.6|48|4.4|part|29.3||Jacquet|3029330069911
🛒|Hovis Wholemeal Medium Bread||220|10|37.8|1.8|part|40||Hovis|5010003000339
🥓|Jambon SIMPLEMENT BON Sans couenne||115|22|0.5|2.8|part|40||Fleury michon|3302740047114
🐟|Thon entier à l’huile d’olive||213|24|0|13||||LE SAVOUREUX|3263670034455
🥫|Sauce crudités nature||287|0.9|4.4|29||||Benedicta|3660603081911
🛒|Yaos Yaourt à la Grecque Stracciatella 4x125g||148|2.6|15.1|8.2|part|125||Nestle|3023290014080
🛒|Yaourt a la grecque nature 4x150g||101.9|3.1|3.9|8.1|part|150||Paturages|3250391040681
🧀|Yaourt chèvre nature||77|4.1|4.2|4.9|part|125||Soignon|3523230014267
🍨|Glaces Amande||332|4.6|32|20|part|75||Magnum|8711327608665
🛒|Diet Nature Digestive sin azúcares||430|6.2|68|16|part|400||Gullón|8410376023831
🍚|Orge & pruneaux a la marocaine||137|5.6|19|3.2|part|220||Céréal Bio|3175681137776
🐟|Bol Gourmand Saumon Fumé & Tzatziki||149|6.2|14|7.1|part|250||Mix Buffet|3700009278468
🍄|Rana champignons ricotta||229|8|27|8.9||||Rana|8001665725750
🍞|Pain de mie sandwich complet 550g||262|8.4|42|5.2|part|39||U|3256222646985
🍞|Pain complet au seigle bio||208|4.8|37|1.6|part|50||Bio Village|3564707129879
🍞|Pain lait bio* nature x8 280g||345|9.4|51|11||||Bien|3700679611114
🍞|8 Pains au lait frais Bio à la farine complète 280g||359|9.4|49|13|part|35||La Boulangère|3760049798616
🥓|Bacon 15T - 150g||110.1|21|0|2.9|part|40||Herta|3154230040286
🍲|Danone velouté nature||56|4.3|5.7|3.5|part|125||Danone|3033490004583
🛒|Fjord nature 125 g x 4||118|3.1|3.9|10|part|125||Danone|3033491580543
🍰|Cake Marbré||425|5.8|48|23|part|20||Ker Cadélac|3259420535013
🍫|Dessert végétal au chocolat 4 x 100 g||107|3.5|16.5|2.7||||Sojasun|3273220085349
🛒|Yaourt grec||128|5.6|4|10||||Carrefour|3560071411220
🍮|Semoule au lait nature||83|7.8|9.2|1.5|part|200||HIGH PROTEIN|4056489955016
🛒|Ghani||80|3.2|13.3|1.6||||Jaouda|6111242102187
🛒|Cigarettes Russes||547|4.3|63|30|part|7.3||Delacre|3116430218216
🍪|Mes cookies Bio tout chocolat||421|7.3|56|18|part|36||Aline & Olivier|3760094311631
🛒|LOTUS BISCOFF Original Pocket - 186g (12x2p)||484|4.9|72.6|19|part|7.8||Lotus|5410126836233
🛒|Original||476|5.3|68|20|part|11||Oreo|7622300744663
🥘|Parmentier de canard||152|6|11|8.9||||Maison Tino|3338310000715
🍛|Légumes pour couscous et plats orientaux||35|1.6|5.2|0.4||||Jardin Bio Etic|3478820031479
🫛|Haricots Verts extra-fins 4/4||20|1.4|2.3|0.1|part|97.5||Cassegrain|3083681027860
🍗|Tofu Nuggets||264|13|20|14|part|180||La Vie|3770018078878
🍞|Petits pains grillés au blé complet - paquet 400g||410|10|66|10.4|part|37||U|3256221094428
🍞|Petits pains grillés à l'épeautre||384|11|68|5.8||||Carrefour Bio|3560071417444
🍞|Pain de mie au ble complet||273|8.4|46|5.1||||Bio Village|3564707148450
🍗|Tendre Poulet Goût Rôti 4 tranches||107.7|20|0.5|2.9||||Fleury Michon|3302740064548
🐟|Thon entier au naturel||109|25|0|1||||Petit Navire|3019081239237
🐟|Tranches panées de Colin d'Alaska MSC||173|13|15|6.5||||Findus|3599740007273
🥫|Moutarde douce fine et douce||198|5.2|5.7|16|part|10||Amora|8722700139201
🍎|Pomme poire||79|0.3|18|0.2||||Andros|3045320083446
🛒|Skyr Style + Proteina Fresa Morango||85|5.2|8.5|3|part|200||Danone Belux nv|5411188128649
🛒|Grana Padano Râpé||398|33|0|29|part|20||LIDL|4056489192923
🌰|Belvita petit déjeuner goût noisette et chocolat||452|7.6|68|15|part|12||Belvita|3017760803991
🛒|Fourrés choc'||524|6.2|58|29||||Le Moulin Du Pivert|3268350120183
🛒|Macine mb 350g int. eu||482|6|68|20|part|13||Barilla G. e R. Fratelli SpA|8076809572897
🥩|Paupiette de veau jardinière de légumes||121|8.2|8.6|5.5|part|300||Marie|3166359678103
🍛|Curry thaï||107.5|6.6|8.1|4.1|part|240||Céréal Bio|3175681281936
🦐|Crevettes à l'indienne, lentilles corail et légumes||93.1|8.1|7.6|2.8|part|350||Picard|3270160695621
🍝|Ravioli Ricotta, Épinards et Citron Limone||261|9.7|30|11|part|125||Rana|8001665726528
🫘|Pois chiches Freshona||124|6.3|15.8|2.5||||Freshona|20166083
🍞|Biscottes complètes sans sucres ajoutés x36||375.9|16|61|5.1|part|33||Chabrior|3250391124800
🍞|Biscottes au blé complet x36 tranches - paquet de 300g||386|13|65|6|part|25||U|3256225722075
🐟|Sardines au citron & basilic||170|20|1.2|10|part|95||Carrefour|3560070972180
🐟|Colin d'Alaska Extra croustillant MSC||198|13|17|8.5|part|125||l'Atelier Poisson|3599741004677
🍛|Crispy Chili in Oil||717|5.9|9.6|71.1||||Lee Kum Kee|6921804700269
🥤|Sauce Soja||77|10|3.2|0.1|part|15|1|Kikkoman|8715035110502
🛒|Skyr bio||54|9.3|4|0.5||||Vrai|3273221114864
🍓|Goûters fourrés à la framboise||454|6.7|66|17||||CARREFOUR FRANCE|3560071266257
🛒|Baiocchi||510.7|8|59|26|part|6||Baiocchi|80418085
🛒|Molinetti||466.7|8|63|19|part|15||Mulino Bianco|8076809544504
🐟|Penne au saumon et crème d'épinards||135|6.6|16|4.7|part|280||Marie|3248832960025
🫘|Lentilles cuisinées aux petits légumes||76|5.7|9.4|0.9|part|400||Jardin Bio Etic|3478820023757
🍲|Gazpacho concombre & menthe||46|1|2.5|3.5|part|200|1|Alvalle|5410188020304
🍞|8 Pains au chocolat pur beurre 400g||411|6.8|47|21|part|50||La Boulangère|3284230004015
🍔|4 Brioch'Burgers sésame||314|9.8|50|7.8|part|62||La Fournée dorée|3587220002313
🌭|KNACKI 100% pur porc sans nitrite||265|13|1.5|23|part|70||Herta|3154230801795
🐟|Sardines Label Rouge huile d'olive||236|23.3|0|15.5|part|86.3||le Trésor des Dieux|3188720001525
🛒|Panzani - bc - tomacouli nature 500g (big)||27|1.2|4.5|0.1|part|500||PANZANI|3038359006456
🥛|Ma Crème anglaise||104|3.3|16|3|||1|Bridélice|3155251205449
🥫|Moutarde de Dijon bio||157|7.5|3|12||||Bio Village|3564707082549
🥫|Sauce à la Provençale||50|1.4|7|1.5|part|200||Combino|4056489096382
🛒|Pepito lu pépite choco||440|5.2|53|23|part|30||LU|3048282900646
🛒|Greek Style Nature||65|5.6|2.2|3.3|part|150||Alpro|5411188121213
🛒|Raib vani jaouda||81|3|13|2||||Jaouda|6111242102361
🧀|Pur brebis Ossau-Iraty||412|22.9|0.2|35.3||||Istara|3023260029731
🍫|DéliChoc Milk Chocolate Biscuits||476|5.2|72.2|18.1||||DéliChoc|3116430216342
🍪|Biscuits fourrés à l'amande||480|8.1|67|19|part|25||Bjorg|3229820803876
🍪|Sablés Équilibre noisette||497|11|59|23||||Le Moulin Du Pivert|3268350000324
🫘|Lentilles Carottes||106|7.3|13|1.6|part|250||Bjorg|3229820188751
🐟|Suédois - Duo de saumon||298|8.1|33|14||||Sodebo|3242272890751
🥘|Paëlla à la Valenciana||140|7.6|15|5.1|part|300||Picard|3270160697861
🍞|Petits pains grillés au blé complet||408|10|66|10|part|26||Mannapain|26095547
🍞|Petits pains grillés aux céréales||404|12|69|7.8|part|50||Carrefour Bio|3270190191377
🍞|Biscottes sans sel x 34||405|11.9|74.8|5.1|part|33||Marque Repere|3564700009666
🍞|Biscotte||401|13|72|5.4|part|33||Bio Village|3564707166980
🍪|Galette de Wraps Fins||299|8.6|53.2|5.5|part|32||old El paso|8410076475565
🥓|HERTA LE BON PARIS Jambon sel réduit x6 -210g||102|21|0|2|part|35||HERTA|3154230809548
🐟|Sardines huile lin/tournesol, basilic, algues||314|20|0|26||||Parmentier|3019089046448
🧀|Fromage blanc||71|6.7|4.8|2.8||||Simply|3245414638938
🌰|Dessert végétal Noisette-Amande 4 x 100 g||102|3.4|14.8|3.1||||Sojasun|3273220085301
🫘|So soja à la grecque nature||40.8|5.7|1.4|3.3||||Sojade|3273220182574
🛒|Yaourt à la vanille bio||89|3.1|12|3.2|part|125||Malo|3278699005027
🍓|Yop framboise||66|3|10.7|0.8|part|180||Yoplait|3329770075351
🛒|SKYR GOURMAND stracciatella||91|7.9|10.5|1.5|part|120||YOPLAIT|3329770089822
🛒|Cottage cheese||100|9.8|1.6|6|part|40||President|3228022240069
🛒|Gran Padano AOP||398|33|0|29||||COMPAGNIE ITALIENNE DE PRODUITS FRAIS CIPF CODIPA|3760056260069
🍓|Cracotte framboise||375|5|80|4.9||||Lu|3041090061639
🛒|Prince Goût Vanille||470|5.1|73|17|part|20||Lu|7622210449979
🍲|Velouté de légumes||30|0.7|2.8|1.4|||1|Liebig|3036811460259
🥤|Florette||45|0.6|3|3.2|||1|Florette|3422441007252
🍲|Knorr Soupe Liquide Velouté de 9 Légumes Brique 1L||32|0.6|5.6|0.6|part|250|1|Knorr|8714100766576
🛒|Le Supérieur à l'Etouffée||115|22|0.5|2.8|part|35||Fleury Michon|3302740047336
🥤|Tabasco Sauce Epicée Sriracha 256ml||121|2.1|27|0.5|part|5|1|McIlhenny Company|0011210697003
🍮|Crème aux oeufs saveur vanille||156|4.5|18.5|7.6||||Nestle|3023290624265
🍬|Tube caramel beurre salé||385|1.8|63|14||||Régilait|3043934243911
🍬|Emprésuré Caramel||100|4.9|18|0.9|part|125||Malo|3278693504083
🛒|Yaourt Nature BIO||69|3.6|5.5|3.6|part|125||Malo|3278699005010
🧀|Mozzarella light||165|20.5|1.5|8.5|part|125||Milbona|20097776
🛒|BRUN - 14 Wafers Vanilla Flavor, 146g (5.2oz)||523|7.4|61|27|part|10.4||Brun|3017760221580
🫘|Soja Figue||456|8|68|16|part|15||Bjorg|3229820159768
🥜|Cacahuètes grillées sans sel ajouté.||622|27|9.7|51||||Carrefour|3560071084042
🧈|Beurre de cacahuètes||642|24|6.2|56||||Natu|8052575092074
🌭|CHORIZO Doux||498|18|3|46||||Cesar Moroni|3181450100599
🐟|Filet de maquereaux à la sauce tomate||183|13|3.1|13||||Petit Navire|3019089043591
🐟|Sardines sans arêtes au citron et à l'huile d'olive vierge extra||204|24|0|12||||Connétable|3263670126211
🐟|4 filets de cabillaud panure croustillante||193|12|17|8.1|part|125||Picard|3270160193301
🐟|Filets de maquereaux tomate-basilic||199|13|3.1|15|part|169||Marque Repere|3564700459218
🛒|Heinz||76|1.1|9.3|3.5||||Heinz|8410066118090
🍲|Danone veloute nature 125 g x 8||70|4.4|5.9|3.2|part|125||Danone|3033490004590
🍋|Yaourt au lait entier saveur citron||92|3.2|13|3.1|part|125||MALO|3278692420032
🧀|Skyr nature au lait de brebis||77|9.2|4.5|2.5|part|120||Le Petit Basque|3280249800600
🍰|La bûche de chèvre Maxi Format||291|20|1|23||||Soignon|3523230023139
🍯|Croquant miel sésame||524|12|49|30|part|27||Gerble|3175680905383
🍫|LOTUS BISCOFF Fourré - Crème saveur Chocolat - 150g||504|4.9|67|24|part|30||Lotus|5410126006353
🛒|B-ready||521|7.2|60.7|27|part|22||Nutella|8000500217078
🛒|Nascondini||483|6.7|65|21|part|12.2||Mulino Bianco|8076809580618
🍝|Nouilles japonaises saveur boeuf teppanyaki||80.5|1.9|10|3.5|part|65||Tanoshi|3229820765372
🍗|Aiguillettes de poulet au miel et aux épices semoule||123|8.4|17|1.5|part|330||Picard|3270160862481
🥫|Girasoli Pesto basilic et pignons||309|8.7|29|16|part|125||Giovanni Rana|8001665725712
🧈|Beurre de cacahuètes CREAMY - 350g||645.4|28|18|50|part|30||Ivoria|3250393461637
🥓|Bacon fumé||110.1|21|0|2.9|part|36||Herta|3154230811763
🍗|Allumettes de poulet||130|19|0.5|6||||Fleury Michon|3302740024504
🥫|Mayonnaise fine et douce||653|0.7|2.6|71||||Lesieur|3011360030504
🥫|Pesto alla Genovese||321|5.8|8.5|30||||CARREFOUR FRANCE|3560071420277
🥫|Sauce Bolognaise Barilla 300g||86|4.5|6.5|4.2||||Barilla|8076809584548
🧀|Fromage blanc 3.2% mg merci||73.2|7.2|3.9|3.2||||Les Eleveurs Vous Disent Merci|3250393100123
🍰|Brossard - brownie familial pepites de chocolat 285gr||461|5.4|47|27|part|31.6||Brossard|3660140846455
🛒|St Môret Léger 8% MG||132|10|5|8|part|20||Savencia|3272770098601
🍪|Sablé nature aux graines de chia||458|8|62|18||||Gerble|3175681135864
🍪|Biscuits chocolat au lait||508|7.5|60|26|part|25||Carrefour Bio|3560070682683
🛒|Palmiers||518|7.5|64|25||||Carrefour Bio|3560071437732
🍪|Breakfast biscuit||442|8|59|22|part|14.5||Papadopoulos|5201004022141
🫑|Poivrons cuisinés piment Espelette||70|1.5|8.2|3.2|part|122||Cassegrain|3083681059793
🥘|Poêlée Parisienne 750g||91|2.5|9.1|4.3|part|150||BONDUELLE|3083681116908
🍝|Nouilles aux crevettes||354|16|36|15|part|280||Marie|3248830001263
🥕|Carottes||77.6|0.8|7|4.6||||Monique ranou|3250390473275
🥗|Ma Salade de Lentilles à la Lyonnaise||122|6.4|12|4.2||||Pierre Martinet|3281780063509
🛒|Tofu||129|13|1.6|7.5|part|180||Vemondo|4056489068198
🌭|KNACKI Saucisses 100% Poulet x6 - 210g||207.4|16|2.1|15|part|70||Herta|7613035287167
🐟|Sardines, huile d'olive vierge extra bio||227|23|0|15||||Parmentier|3019089045724
🛒|Houmous - IDS -180g||289|8.4|9|23|part|30||Itineraire des saveurs|3250391587285
🥫|AMORA Ketchup 5 Ingrédients Flacon Souple 273g||74|1.5|15|0.5|part|15||Amora|8710522922002
🛒|Pom'potes sans sucres ajoutés||56|0.5|11|0.5|part|90||Pom Potes|3021769505619
🍫|Viennois L'original chocolat 4 x 100 g||157|3.1|17.3|8.2||||Nestle|3023290050378
🧀|Fromage frais nature 3,2% 8x100g||70.6|6.5|4.4|3||||Paturages|3250390012108
🍫|MONT BLANC Chocolat||125|3.4|19|3.6||||Mont Blanc|3700279306854
🥥|Dessert végétal nature au lait de coco||80|0.6|5.6|6.1||||Envia|4056489728306
🍫|Danette Chocolate||135|2.9|19.8|5|part|80||Danette|6111032006749
🍨|Ben & Jerry's Glace en Pot Chocolate Fudge Brownie 465ml||251|4.3|30|13|part|87||Ben & Jerry's|8711327370708
🛒|CHAUSSEE AUX MOINES 340g||305|20|0|25|part|30||Lactalis|3228021170060
🍪|LOTUS BISCOFF Fourré - Crème Speculoos - 150g||531|4.6|63|29|part|10||Biscoff|5410126006360
🥗|Coleslaw, choux blanc et carottes||123.9|0.9|7.9|7.7|part|500||Saladinettes|20638757
🍲|Velouté de 12 legumes||42|0.7|5.2|1.9|part|250|1|Liebig|3036811368029
🥣|Compotée d'aubergines, tomates, orge et soja||90.4|3.2|8.2|3.8|part|250||Céréal BIO|3175681085428
🥔|Purée de carottes||61|0.9|3.4|4.3|part|200||Créaline|3422440006416
🧈|Beurre de cacahuètes Extra Crunchy||599|26.1|14.8|49.1||||Go Nuts|3770008500174
🛒|Peanut butter Crunchy||626|26|13|51||||Prozis|5600826203613
🐟|Filet de maquereaux grillés nature||233|20|0|17|part|110||Petit Navire|3019081241582
🐟|Filets de MAQUEREAUX BLANCS AU VIN BLANC & AUX AROMATES||87|16|2.2|1.6||||Carrefour|3560071175733
🛒|Panzani sce provencale 425g||48|1.2|6.3|1.8||||Panzani|3038359011450
🥫|Sauce crudités nature légère||153|1|5.8|13.9||||Benedicta|3660603081935
🥫|Sauce pesto au basilic et mozzarella Barilla 190g||558|2.9|12|55||||Barilla|8076809586177
🥫|Tomato Ketchup Zero||40|1.6|5.9|0.1|part|610||Heinz|8715700112589
🫐|Skyr myrtille||90|9|9|2|part|140||Siggi’s|3023290032251
🍓|Skyr Fraise||75|8.5|9.7|0.2|part|140||Danone|3033491916526
🧀|Fromage blanc au lait demi-écrémé||74|6.5|4.8|3.2||||Yoplait|3329770060142
🛒|Naturais 150g||223.8|6.3|4.4|20|part|30||Paturages|3250390253129
🧀|Fromage a tartiner||290|9.9|3.6|27.3||||Milbona|4056489301370
🛒|Prince petit dej||450|7.1|70|17|part|12.5||Lu|3017760306492
🍪|Biscuit saveur vanille citron||449|21|58|14|part|6.5||Gerlinéa|3175681845961
🍪|Biscuits sablés multigraines||453|7|62|18|part|50||Jardin Bio Etic|3456300014204
🥖|Flutes aux 3 graines||502|15|49|26|part|30||Kambly|7610216210464
🍪|Traditional Roll Oats Biscuits||446|7.8|54|14||||GALLETAS GULLON S.A.|8410376043686
🌽|Lunch bowl Maïs & quinoa 250g||122|4.6|17|3.1|part|250||Bonduelle|3083681139709
🥔|La Purée Brocolis||24|2.3|3.2|2.6||||Florette|3422440006454
🍝|Ravioli chèvre et ciboulette||87|3|14|1.7|part|250||Jardin Bio Etic|3456300007992
🛒|Crousti Tenders aiguillettes||210|16|19|7.4||||Père Dodu|3596690289032
🫘|Yaourt au Soja Citron||77|3.7|11|2||||Sojasun|3273220083000
🍓|Les P'tits Miam Framboise, Myrtille, Fraise et Poire||92|6.8|10.1|2.6|part|50||Les 2 Vaches|3661344382930
🧀|Feta grecque aop 200g||275|17|0|23||||Itineraire des saveurs|3250391226078
🍫|Goûters fourrés au chocolat noir||481|8.2|63|21||||CARREFOUR FRANCE|3560071433642
🛒|Galleta ligera sin sal y sin azúcar||408|9|58|13||||GALLETAS GULLON S.A.|8410376002201
🥗|Taboulé oriental Pointe de menthe||167|4.1|24|5.6||||Carrefour|3270190207504
🍲|Gazpacho||40|0.9|3.5|2.2|part|20|1|Alvalle|8422174010029
🐟|Sardines à la tomate||176|18.8|0.3|11|part|60||Nixe|20046248
🐟|Sardine||229|23.5|0|15||||Conserverie Parmentier|3019080031146
🐟|Sardines huile d'olives et piment||227|23|0|15||||Parmentier|3019081238650
🐟|Thon Blanc au Naturel||198.7|26|0|5||||Connetable|3263670434910
🫘|Houmous Pois chiche & sésame||255|5.4|10|20|part|40||Carrefour|3245412956355
🧀|Fromage blanc 3,2% MG||75|7.7|3.9|3.2||||Envia|20158132
🍫|HiPro Chocolat Noisette||73|10.2|5.7|0.9|part|180||Danone|3033491953637
🍑|Skyr Pêche||76|7.9|10.2|0.5||||Yoplait|3329770090453
🛒|Le Yaourt Vanille Bourbon||128|3.1|12|7.5||||Paysan Breton|3412290032871
🛒|Skyr vanille sans lactose||55|9.7|3.6|0.2||||Isey skyr|5690845000270
🛒|Kiri® Goûter 5 barquettes||280|9|23|17|part|35||Bel|3073780968997
🧀|Le Fouetté de brebis||347|6.1|5.1|34||||Le Petit Basque|3280249506052
🧀|Saint Agur Crème||286|13|2.3|25|part|30||Saint Agur|3280640653010
🥣|Diet nature galletas de desayuno con cereales||410|6.8|65|14|part|9||Gullón|8410376042498
🍗|Poulet🐔 au Curry et Noix de Coco 🥥||90|6.3|10|2.5|part|300||WW|3248832940539
🐟|Colin d'Alaska au citron et au basilic, risotto verde||85|6.2|11|1.6|part|350||Picard|3270160725915
🐟|Sardines à la sauce tomate||179|19|2.1|10|part|125||Cap Rousset|3251870002787
🐟|Sardines à l'huile d'olive vierge extra bio||204|24|0|12||||Phare d'Eckmühl|3263670011456
🐟|4 portions de Colin d'Alaska||184|13|14|8|part|125||Picard|3270160173822
🥩|Foie de morue nature||408|8|0.7|42|part|120||Nautilus|3329150351129
🥫|Real Mayonnaise||720|1.1|1.4|79|part|14||Hellmann S|5000184321064
🍕|Pizza sauce aromatizzata||36|1.6|5.4|0.5|part|400||Mutti|8005110551215
🥫|Moutarde Forte||144|7.6|2.6|10|part|10||Amora|8720182461247
🛒|Skyrr||76|8.4|9.7|0.5||||Yoplait|3329770090422
🛒|Cottage Cheese||97|11|2|5||||Piątnica|5900531000010
🛒|Nature||48|3.5|4.3|1.9||||Soummam|6130760000102
🛒|Frollini ai cereali||421.1|8.1|69|16|part|7.6||Misura|8002590043353
🍪|Biscuits||486|7.4|65|21|part|7.4||Mulino Bianco|8076809572873
🫛|Haricots verts Plats à la Provençal||53|1.5|5.9|1.7|part|187.5||Cassegrain|3083681011791
🥬|Céleri rémoulade à la moutarde à l'ancienne||150|0.9|1.5|15||||Pierre Martinet|3281780064209
🍚|Riz aux Légumes du Soleil||151|3.3|29|2.2||||Ben S Original|3487400006714
🍚|Riz aux Champignons de Paris||157|3.4|30|2.1|part|220||Ben S Original|3487400006967
🐟|Filets de maquereaux blancs Grillés AU NATUREL||195|25|0|11|part|85||Carrefour|3560071175979
🥫|Sauce soja sucrée||249|4.1|57|0.3|part|5||Suzi Wan|4002359017957
🥫|Sauce tomate aux olives||77|1.9|6.2|4.5|part|380||Barilla|8076809513715
🧀|Roquefort Société||365|19|0.8|31.7||||Lactalis|3023260030980
🧀|Fromage à tartiner Ail et fines herbes fouetté MADAME LOIK - 275g||245|5.6|3|23||||Paysan Breton|3412290070583
🛒|Petit écolier tendre coeur au lait||513|6.3|61|27|part|20||LU|3017760002905
🧈|Quatre-Quarts pur beurre||423|6|47|23|part|20||Ker Cadélac|3259426038693
🥗|Salade à la mexicaine||113.6|9.5|14.1|3.2|part|220||Petit navire|3019080021505
🫘|Cassegrain - Lentilles préparées 4/4||91|6.6|14|0.5|part|115||Cassegrain|3083680918497
🍝|Lustucru tortellini jambon cru 250g||288|11|44|7.1|part|125||Lustucru|3240931548241
🍗|Caesar Poulet rôti||108|4.9|3.9|7.8||||Daunat|3367651004878
🐟|Bâtonnets Colin d'Alaska MSC||222|12|22|9.4|part|84||Findus|3599741003311
🫘|Pois chiches||112.1|6.9|16|2.1|part|132||Classic|3560070273546
🦀|Bâtonnets de surimi||112|8.2|10|4.2|part|45||Coraya|3276170011185
🥫|Mayonnaise traditionnelle||738|1.8|0|81||||La Tourangelle|3245270003826
🥫|Pesto verde||360|5.7|3.8|35||||Bio Village|3564707129732
🥤|Sauce soja teneur réduite en sel||89|9.7|6.4|0|part|15|1|Kikkoman Foods Europe B.V.|8715035130302
🛒|Organic greek yogurt||58.8|10.6|4.1|0|part|170||KIRKLAND Signature|0096619483556
🍫|Danette chocolat 125 g x 4||122|3.3|20|3|part|125||Danone|3033491279713
🍰|Petits Cakes aux Fruits||365|5.1|49|16|part|30||Bonne Maman|3178530407402
🧀|Fromage blanc nature 0%MG - 1kg||50|7.5|4|0.5||||U|3256224235408
🛒|Dessert végétal café 4x100 g||84|3.3|13.8|1.7||||OLGA|3273220085196
🧀|Le nature lait bio de brebis||78|4.5|4|4.9|part|125||Vrai|3273220540015
🧇|Gaufrettes chocolat||520|6.2|59|28|part|29||Jardin Bio Etic|3760020507916
🍨|Crème glacée Vanille gousses entières de Madagascar 450G/750ml||194|4.1|23|9.7|part|63||L'Angélys|3760039982056
🌰|Skyr Amande||72|5.3|5.4|2.8||||MoRice|3770011009398
🛒|Yaourt grec authentique||57|9.6|3.8|0.1|part|132||DELTA|5201037711234
🛒|Tarti'Bon Nature||252|4.5|3|25||||Carrefour|3245411216818
🧀|Emmental rapé||371|27|2|29|part|30||Les Croisés|3564700621639
🍫|Sablissime chocolat au lait||498|7.6|61|24|part|25||Bjorg|3229820764443
🛒|Megachok||111|1.2|17|4.1|part|25||Arluy|8412674005021
🥗|Taboule oriental 500g||178|5|25|6|part|125||Bonduelle|3083680484473
🍗|Poulet et petites pâtes sauce aux champignons||130|7.8|16|3.4|part|300||Formule EXPRESS|3270160695881
🥘|Parmentier de saumon, sauce ricotta épinards||130|6.4|9.5|7.2|part|300||Fleury Michon|3302740030932
🍛|La Tajine de Boeuf et ses Légumes du Soleil||122|5.1|13.1|5.1|part|350||Fleury Michon|3302740368103
🍗|Poulet & Purée de Courgettes pointe de crème fraîche||114|5.7|11|4.9|part|300||Fleury Michon|3302740975103
🥜|Pate d'arachide||634|26|8|53||||Pcd|8710411045058
🐟|Miettes de thon à la tomate||86|14.4|4.2|1||||Nixe|4056489193395
🥫|La mayonnaise classique bio||664|1.2|2.3|72|part|15||Lesieur|3265470036301
🥫|Pesto rosso||270|4.2|10|24||||Florelli|3760077538680
🥫|Pesto a La Genovese||422|5.1|9.9|40|part|10||Rummo SpA|8008343279963
🥫|Mayonnaise de Dijon||648|1.2|1.6|70|part|15||Amora|8720182609984
🛒|Milbona Greek Natural Yogurt 10% Fat||132|6|4.5|10|part|125||Milbona|20577414
🛒|Petit pot de crème Saveur vanille||182|4.2|18.4|10.6||||Nestle|3023290035924
🛒|Danone le nature 125 g x 16||44.8|4|5.3|1|part|125||Danone|3033490004545
🍨|Glace Vanille Bourbon||183|1.4|31|6|part|54||Nestle|3274664225674
🧀|Etorki pur brebis||393|24|0.5|33|part|20||Etorki|3222110009958
🧀|Saint Agur||361|16|0.5|33|part|30||Saint Agur|3341504005540
🛒|Philadelphia Original||226|5.4|4.3|21|part|30||Philadelphia|5201125003609
🍪|Biscuits fourrés au Chocolat noir||452|7.2|68|16||||CARREFOUR FRANCE|3560071265717
🍪|Biscuits craquants saveur citron||467|7.2|63|23|part|33||Karéléa|3760084210159
🥣|Granola Kango||527|5.5|57|30||||Granola|7622202369896
🥤|Mouliné de 10 légumes||37|0.7|5.4|1.1|part|250|1|Liebig|3036811363161
🍗|Émincés de poulet, tagliatelles complètes et légumes façon wok||103|8.9|12|1.6|part|350||Picard|3270160726165
🍛|Chili con carne et riz||120|6.3|14|3.8|part|400||Picard|3270160860722
🧈|Beurre de cacahuètes, 350g||595|29|15|45|part|350||U|3256229878235
🦀|28 bâtonnets de surimi||122|8|9.6|5.5||||Nautica|20466909
🐟|Sardine huile tournesol et citron PARMENTIER, boîte 1/6||227|23|0|15||||Parmentier|3019081238667
🥫|Pesto basilic roquette basilicum en rucola||428|4.4|3.9|44||||Carrefour|3560071462475
🍰|Cake aux Fruits - Tranché||396|4.4|59|15|part|25||Lidl|20928704
🧀|Fromage frais nature 3,1%||68|6.4|4.5|3||||Delisse|3564700007860
🛒|Apfelmus||71|0.2|16|0|part|175||Vergers Gourmands|4056489027263
🍓|Skyr Fraise||79|9.3|10|0.2||||Isey|5690845000638
🛒|Bio Cottage Cheese||107|13|3.5|4.5||||Züger|7640101096682
🛒|Coulommiers 21%||265|19|0.5|21|part|30||Président|3228023170068
🧀|Tzatziki Fromage frais et concombres||184|5.5|4.4|16||||Sensation|3245412956515
🍪|Palets Bretons pur beurre||509|6.3|62.4|25.7|part|31||Lidl|20093716
🍪|Petit Beurre||440|8|72|12|part|25||LU|3017760857062
🍰|Moelleux saveur citron||373|5|51|21|part|28||Gerble|3175681187931
🍝|Lasagnes saumon, epinard||100|6.2|9.1|4||||Picard|3270160696871
🥔|Purée de Cacahuète||625|25.9|13.5|49.9|part|15||Jean Hervé|3390390010015
🦀|L'Original - Bâtonnets de surimi||112|8.2|10|4.2||||Coraya|3276170010805
🛒|Pz sce tom cuis nat 425g f12||50|1.2|6.3|2||||Panzani|3038359011412
🥒|Cornichon||35|1.2|5.5|0.3||||Freshona|20004361
🍅|Mutti Tomatenmark||96|4|17|0.2||||Mutti|8005110001673
🍪|Galettes de riz complet saveur choco-noisette||454|6.1|72|15|part|20||CARREFOUR FRANCE|3245413504531
🍎|Pommes Poires Williams (sans sucres ajoutés)||55|0.5|13|0.5||||Charles & Alice|3297760097068
🛒|Perle de lait vanille||125|2.6|13.2|6.5|part|125||Perle de Lait|3329770080140
🛒|Savane tout choco||408|5.4|49|19|part|30||Brossard|3660140958752
🥣|Compote Pomme Nature - Jardin Bio||64|0|15|0||||Jardin Bio Etic|3760020502324
🫘|Yaourt soja aux fruits rouges ALPRO||65|3.7|6.6|2.1|part|400||Danone Belux nv|5411188136347
🧀|Féta grecque AOP au lait de brebis pasteurisé 24,2%mg, 200g||287|15|1.9|24||||Saveurs U|3368956466699
🧀|Fromage à tartiner Nature fouetté MADAME LOIK - Portion 9X20g||252|5.9|3|24|part|20||Paysan Breton|3412290070064
🍪|Biscuits son d'avoine||448|11|60|16|part|6||Gerble|3175681103849
🍪|Sablés Normands||500|6.4|64|24||||Reflets De France|3560071193423
🛒|Feuilles de vigne||130|2.3|17.6|5.2|part|280||Eridanous|20026370
🍪|Macaroni sauce tomate et boulettes au bœuf||154|7|18|5.7|part|280||Marie|3248832967284
🍛|Couscous||122|6.9|14|3.9|part|400||Picard|3270160860753
🐟|Sardines au Piment d'espelette doux||206|21|0.7|13||||Connetable|3263670125412
🥩|Foie de morue||576|4.9|1.8|61|part|10||Carrefour|3560071197124
🛒|Hacendado||365.6|16.7|0|33.3||||MERCADONA|8480000182104
🥫|Sauce Tomate Au Basilic||36|1.7|6.4|0.5||||Italiamo|20164041
🥫|Moutarde de Dijon pot en verre de 200g||165|7.2|2.6|12||||U|3256220367929
🛒|Dijon Originale||151|7|3.5|11|part|10||MAILLE|8712566134144
🥛|Lait fermente yorik nature||31|3.4|4.4|0.5|||1|Yoplait|3176575414003
🍎|Pommes Mangues avec morceaux||66|0.5|14|0.5||||Charles & Alice|3297760097143
🧀|Fromage frais sucré aromatisé enrichi en vitamine D||93.9|5.3|11.8|2.4|part|50||Petits filous pots|3329770071391
🛒|Quark proteico vaniglia||66|12.5|3|0.4|part|200||LIDL|4056489216216
🍮|Crème dessert saveur chocolat et vanille||54.3|10|6.4|1.6|part|150||LIDL|4056489920038
🧀|100% Brebis -25% de Sel||273|15.7|0.8|23||||Salakis|3023260027751
🍪|Le Sablé||489|7.4|61|23|part|14.5||Bjorg|3229820783659
🍪|Biscuits aux pépites de chocolat🍫noir et au lin||466|8.3|65|18|part|46||Bjorg|3229820790800
🍪|Cookies bio quinoa pépites chocolat paquet de 175g||489|7.6|59|24|part|14.5||U|3256220368223
🥔|Purée 4 Saveurs 780g||50|2|4.7|2|part|150||Bonduelle|3083681066838
🥘|Poêlée du marché||53.8|2.7|4.2|2.2|part|150||Bonduelle|3083681117158
🥬|Betterave moutarde 320g||51|1.5|7.5|1|part|300||Bonduelle|3083681149852
🫘|Lentilles préparées - 1/2||82.3|5.7|12|0.5||||Saint Eloi|3250390005179
🥕|Carottes râpées au jus de citron||71|0.9|6.3|4||||Carrefour Classic|3270190207511
🍟|Pommes dauphine||268|7.1|29|13|part|250||Maison Tino|3338310000340
🍝|Shin Ramyun Nouilles instantanées, Piquant et épicé||422|8.2|68|13|part|120||NONGSHIM|8801043150620
🧈|Beurre D'arachide (naturel)||600|26.7|20|46.7|part|15||ONLY PEANUTS Kraft|0068100084665
🧈|Bio Beurre de Cacahuète Crunchy||657|29.3|9.6|55||||Marbel|4335619022607
🍗|Blanc de poulet sup tsr csn sa sogm 4t 120g||106.9|21|1.2|1.9|part|30||Monique Ranou|3250393120343
🥫|Pesto bio 190G||332.2|4.3|5.1|32.5||||Fiorini|3250392926939
🥫|Sauce tomate provençale||47|1.2|4.8|2.1||||Mutti|8005110005572
🥫|Amora Sauce Samouraï 255g||266|0.9|7.1|26|part|15||AMORA|8712566361601
🌽|Maïs doux bio Freshona||77|2.4|12.6|1.2||||Dennree|20856090
🛒|MaronSui‘s L‘Original||241|2.4|36.7|9|part|68.8||La Laitière|3023290030356
🌰|Skyr Noisette||101|9.1|9.3|3|part|140||Siggy'S|3023290080641
🛒|Actimel 100 g x 12 original||68|3|10.8|1.5||||Actimel|3033491213205
🍧|Oasis sorbet Tropical||115|0.5|28|0.5|part|40||Oasis|3251510550005
🛒|Yaourt nature à la grecque 4x150g||102|2.9|3.5|8.5|part|150||Magasins U|3256224235781
🧀|Fromage blanc nature 3% MG 8x100g||74|7.3|4.3|3||||U|3256228482341
🛒|High Protein Raspberry Quark||68|12.6|3.4|0.4|part|200||LIDL|4056489216223
🥥|Préparation à base de lait de coco fermenté||97|0.8|4.9|8.1|part|60||LIDL|4056489412175
🛒|High Protein Vanille Mousse||76|10|5.8|1.4|part|175||LIDL|4056489759096
🛒|Desert gourmand choco jaouda danon||233.3|3.3|31.7|10|part|60||Jaouda|6111242102552
🧀|La Brique Pur Brebis||305|17|0|26.3|part|30||Lou Pérac|3023260031017
🛒|Kiri Bio||307|9.5|2|29|part|18||Kiri|3073781176650
🧀|Emmental français râpé||371|27|0.5|28|part|30||Paturages|3250390010258
🍪|Biscuit quinoa cacao||452|9.5|58|18|part|11||Gerble|3175681121201
🍪|Petits boudoirs - Biscuit aux nourrissons||459|5.8|76|14.3|part|5||Babybio|3288131500201
🍪|Le Petit Beurre||467|7.6|71|17||||La Mère Poulard|3472860408208
🍬|Délices au Caramel||505|5.3|58|28||||Lightbody|5030765018748
🥗|Taboulé au poulet, à la ciboulette||171|5.5|20|7.2|part|50||Saladinettes|20466787
🐟|Saumon en croûte d'amande||473|28|44|20|part|350||Picard|3270160860234
🥗|Taboulé aux 5 légumes||151|3.9|20|5.6||||Pierre Martinet|3281780868814
🍄|Quinotto Champignon Parmesan||116|3.3|14|4.7||||Jardin bio|3456300012941
🫘|Pois chiches||125|6.7|16|2.5|part|132||Marque Repere|3564700005231
🧈|Beurre de cacahuètes Smooth||625|26|16|49||||Bio Organic|4335619022591
🍗|Blanc de Poulet||103|21|0.5|1.9|part|40||Fleury Michon|6065757697105
🐟|Sardines huile lin/tournesol, graines de lin||314|20|0|26||||Parmentier|3019089046431
🐟|Truite fumée au bois de hêtre||155|23|0.5|7||||LANDVIKA|3392780004895
🥫|Coulis de tomate bio||40|0.9|3|0||||Jardin Bio Etic|3478820013185
🥫|Spécialité Moutarde Fine Mi-Forte||290|3.9|9.3|27||||Maille|8722700035022
🍑|Pêche morceaux généreux||78|0.9|17|0.3||||Andros|3608580796312
🍑|Pêche Jaune||84|3.5|11.5|2.6||||Les 2 Vaches|3661344997257
🍋|Dessert végétal citron vert||70|3.6|8.4|2||||Alpro|5411188112747
🛒|CANCOILLOTTE NATURE 250g||152.9|15|1.4|9.7||||Itineraire de nos regions|3250391651436
🍫|Pockitos Chocolat au lait||522|6|58|29|part|29.5||Lu|3017760329798
🥣|Granola Chocolat Noir||498|5.7|60|25|part|24.4||LU|3017760595193
🥧|Tartelettes framboise||422|4.2|73|12|part|15||Bonne Maman|3178530402995
🍰|Le moelleux au chocolat||456|5.1|44|29||||Bonne Maman|3178530425208
🍪|Digestive biscuits||496.4|7.2|64|23|part|13.9||Παπαδοπούλου|5201004020666
🥣|Granola Cœur Extra Moelleux Chocolat||482|4.6|60|25|part|26||Granola|7622210981356
🍚|Mini bites Quinoa et Chia||479|8.2|58|22||||GALLETAS GULLON S.A.|8410376051940
🍲|Velouté 6 légumes bio||28|0.5|3.8|0.9|part|200|1|Liebig|3036811460365
🫘|1898 Petit Salé aux Lentilles||100|8.3|7.9|3.4|part|420||William Saurin|3049580543405
🍝|Lustucru ravioli chevre epinard 250g||269|8.8|38|8.6|part|125||Lustucru|3240931548098
🍅|Lustucru girasoli tomate basilic mozzarella 250g||245|8.3|32|8.8|part|125||Lustucru|3240931548258
🍲|Velouté lentilles corail lait coco curry coriandre 1 kg||84|4.9|6.2|3.2|part|250||PICARD Surgelé|3270160687114
🍚|Palak dal et riz basmati||146|3.8|15|7.3|part|350||Picard|3270160863372
🍲|Gaspacho original - Soupe de tomate et légumes, basilic et menthe||41|0.8|3|2.6|part|250|1|Knorr|3274935300130
🥩|Emincés de boeuf sauce poivre & pommes de terre||142.9|6.4|12.1|7.5|part|280||Fleury Michon|3302746964026
🫛|Petits Pois & Carottes||59|3.6|7.6|0.7|part|130||Cassegrain|3083680482042
🛒|Simplement BIO - Le supérieur - Conservation sans nitrite||118|21|0.7|3.5|part|30||Fleury Michon|3302740050237
🍗|Blanc de poulet 100% filet||106|20|0.8|2.4||||Saint Alby|4056489513056
🐟|Thon entier au naturel cuisson vapeur||114|26.4|0|0.9||||Petit Navire|3019080063505
🐟|Filets de Maquereaux Grillés avec un Trait d'huile d'olive||320|17|0.5|28|part|120||Saupiquet|3165950217728
🥫|Panzani sauce provencale nat 210g f12||48|1.2|6.3|1.8||||Panzani|3038359011436
🥫|Moutarde Mi-Forte||271|5.9|2.6|25|part|10||Amora|3250546095238
🍋|Skyr citron||89|8.9|9.1|1.9|part|140||Siggi's|3023290038147
🛒|Skyr vanille à boire||75|7.4|8.4|1.3|part|250||Siggi'S|3023290092620
🥥|Activia bifidus saveur noix de coco sans arome artificiel 125 gx 4||93|3.6|12.6|3.1|part|125||DANONE PRODUITS FRAIS FRANCE|3033491350863
🛒|Skyr Vanille||75|8.9|9.6|0.1||||Danone|3033491916533
🛒|Petit Yoplait (0 % MG)||57|9.7|4|0.1|part|60||Petit Yoplait|3329770051065
🛒|Vanille de Madagascar||185|2.4|24|8.4|part|472||Carte D Or|8721274825091
🧄|Boursin® Onctueux Ail & Fines Herbes||290|6.5|3|28||||Boursin|3073781091861
🛒|Hamouddds||218|10.5|4.5|17.5|part|16||La vache qui rit|3073781149913
🛒|CHAUSSEE AUX MOINES 450g||306.7|20|0|25|part|30||Chaussee aux Moines|3114270400334
🍰|PRESIDENT BUCHE FONDANTE CHEVRE FORMAT FAMILIAL 250g||275|18|0.5|24|part|30||PRÉSIDENT|3228023080015
🧀|Emmental râpé fondant||375|27|1.3|29||||Carrefour|3270190207689
🍫|MINI BN Chocolat||482|6.4|66.2|20.3|part|7||BN|3061990142214
🛒|Le Palmier||547|5.3|56|33|part|7.2||Saint Michel|3178530412901
🍫|Savane familial chocolat noir||412|5.9|42|23|part|28.2||Brossard|3660140948159
🛒|Buongrano||418.2|9.2|63|16|part|8.5||Mulino Bianco|8076809571487
🥕|Carottes râpées||82|1|6.1|4.5||||Marque Repere|3564700330838
🍕|Ristorante PIZZA TONNO||232.4|9.9|23.4|10.4|part|355||Dr Oetker|4001724038993
🧈|Beurre de Cacahuètes Crémeux||600|0|26.7|53.3|part|15||Kraft|0068100084276
🐟|Filets de maquereaux au naturel 176g||224|19|0.5|16||||U|3256223375549
🥤|Sauce soja||66|8.7|7.8|0|||1|Tanoshi|3229820762050
🥤|Sauce Soja (réduite en sel -40%)||61|8.8|6.5|0.5|||1|Tanoshi|3229820792262
🥔|Houmous Purée de pois chiches aux graines de sesames||287|5.9|10|24|part|25||Marque Repere|3564700435380
🥫|Sauce tomate Bol bol||73|1.3|8.7|3.3||||Tomato Frito|6111250472500
🥫|Pesto Basilico e Peperoncino 195g||441|3|13|41||||Barilla|8076809578264
🥫|Pesto Basilico Limone||442|2.9|13|41|part|47.5||Barilla|8076809582643
🍅|Concassé de tomate au jus||24|1.3|4|0|part|400||Jardin Bio Etic|3456300007817
🛒|Actimel original nature||72|3|10.8|1.5||||Danone|3033491460869
🫐|Skyr Lit de Fruits rouges Myrtilles||76|7.6|10.5|0.5||||YOPLAIT SKYR|3329770082359
🍰|Le Fondant Chocolat||151|3.6|15.1|8.2||||Mamie Nova|3456774781602
🛒|Yogurt Krave Kiselo Mliako Elena||48|3.2|4.3|2|part|400||Елена|3800201451147
🛒|Cancoillotte nature au lait pasteurisé IGP 11% de MG - 250g||159|14|0.9|11||||U|3256224311027
🧀|Fromage de chèvre||172|9.5|3|14||||Classic|3270190023104
🛒|L'Ortolan Original 250g - Marque||328|18|1.1|28||||Fromagerie Milleret|3272320012507
🛒|Cancoillotte igp nature||155|14|0.5|11||||Saveur de nos régions|4056489370284
🍰|Brownies chocolate||468|5.9|50|26||||Shär Gluten-Free|06137964
🍊|Gerblé - Sugar Free Orange Chocolate Chip Shortbread, 132g (4.7oz)||435|6.4|72|16|part|11||Gerble|3175681228382
🥤|Délice de potiron châtaigne||33|0.6|5.3|0.7|part|250|1|Liebig|3036811365615
🍕|Dolce Pizza Regina||179|10|25|3.7|part|200||SOCIETE DES ETS BOUGRO ' SODEBO'|3242272347552
🥘|Paëlla royale aux petites gambas et au safran||98|5.4|13|2.5|part|225||Marie|3248830724971
🦐|Crevettes,Saint-Jacques et petites pâtes, sauce au basilic||151|8.6|16|5.6|part|350||Picard|3270160694631
🛒|Légumes à la mexicaine||96|4.5|9.6|3.4||||Picard|3270160873227
🍝|Raviolis aux légumes bio||90|2.2|13.9|2.5||||Lidl|4056489970354
🥒|Amora Croq'Vert Cornichons Extra-Fins aux Épices & Aromate 210g||22|1.2|0.5|0.5|part|30||AMORA|8720182748461
🥜|Cacahuètes grillées sans sel ajouté||628|27|11|51|part|30||Bouton d'or|3250391910564
🥫|Tofu lactofermenté Pesto||221|22|1.2|14||||Sojami|3576566004006
🐟|Sardines entières à la tomate||220|17|1|16|part|67.5||Marque Repere|3564700304976
🐟|Sardines huile olive vierge et citron||191|23|0|11||||Minerva|5606677004058
🥫|Amora Sauce Barbecue Flacon Souple 490g||141|0.7|29|0.7|part|15||Amora|8722700114703
🛒|Perle de Lait Nature||105|3.2|3.8|8.1|part|125||Perle de Lait|3329770080119
🛒|Yaourt brassé nature||64|3.9|4.7|3.3||||Envia|4056489545699
🍮|Crème Dessert||83|10|7.7|1.3|part|125||LIDL|4056489801788
🛒|Babybel||295|22|0.1|23|part|22||Ribambel|3073781215830
🛒|Flair||92|11|3|4||||Flair|5201054004906
🛒|Jebli*2||225|6.5|6.9|19||||Centrale Danone|6111206000788
🧀|Ricotta le berger||50|9|2.5|0|part|200||Le Berger|6111246720806
🍪|Sondey Oat Cookies||527|6.5|63.9|26.6|part|11||Lidl sondey|20343255
🍪|30 boudoirs 175g||386|7.1|81|3.3|part|11.6||Brossard|3088864620050
🍰|Gerblé - No Sugar Added Apple Blackcurrant Cake Filling, 180g (6.4oz)||371|5.1|66|13|part|18||Gerble|3175681270749
🍫|Petits chocos Chocolat||504|7.4|63|24|part|10||Bonne Maman|3178530423136
🧁|Muffin Pur Beurre||297|12|49.1|5.3|part|62.5||Regent's Park|3513851559421
🍪|Galettes aux flocons d’avoine fourrées chocolat noir||503|6.3|63|24|part|18.8||Biocoop|3760121213099
🌻|Carres graines pepites de chocolat||507|8.7|54.3|27.3||||Lidl|4056489041160
🍪|Prince - Biscuits fourrés goût chocolat||467|6.3|69|17|part|20||Lu|7622210449931
🛒|GRAN CEREALE Croccante||443|7.6|63|16|part|11.8||Gran cereale|8076809517300
🍪|Gullon cookies||454|5.9|63|24||||Gullón|8410376055856
🥤|Mouliné de Légumes verts Verts||29|1.1|5.2|0.5|part|250|1|Liebig|3036811367008
🍆|Aubergines cuisinées à la Provençale||83|1.2|6.7|5.2|part|185||Cassegrain|3083681017779
🌭|Rougail Saucisse - Riz créole||154|5.1|16|7.5|part|300||Fleury Michon|3302740031038
🍛|Couscous légumes du soleil||147|4|24|3.3|part|220||Jardin Bio Etic|3760020508913
🫛|Petits Pois 1/4||75|5|9.1|0.9|part|140||Cassegrain|3083680482035
🛒|Le supérieur au torchon 2 tranches sans couenne||115|22|0.5|2.8|part|40||Fleury Michon|3095758048012
🐟|Sardines huile d'olive bio||236|23.3|0|15.5||||Le Trésor Des Dieux|3188720100754
🐟|Filets de maquereaux au naturel||229|19|0|17||||Phare d'Eckmühl|3263670008494
🛒|Houmous||313|6.2|9.2|27||||Carrefour Bio|3560071239626
🍅|Passierte Tomaten||33|1.7|5.6|0.1|part|500||Baresa|20163402
🌽|Maïs SSA 1/4 x3||73|2.9|11|1.2|part|140||Bonduelle|3083681127430
🛒|Petits Suisses||137|9.1|3.8|9.5|part|60||Envia|20681999
🛒|Le yaourt à la vanille||95|3|13.1|3||||Nestle|3023290021286
🛒|Légère & épaisse||142|2.5|6|12|part|25||Bridelice|3155253031374
🛒|Le sans lactose||54|4.4|6.5|1.1||||Malo|3278692500864
🛒|Skyr recette islandaise||57|9.5|3.6|0.5||||Yoplait|3329770091184
🧀|Féta Bio||276|17|0.7|23|part|30||Carrefour Bio|3560070530595
🥧|Tartelettes chocolat caramel||493|6.7|64|23.3|part|15||Bonne Maman|3178530403022
🍪|Misura biscuits complets||447|8.6|59|17|part|8||Misura|8002590043315
🍪|Choco Chip Cookies||523|4.3|62|28|part|8.4||Schar|8008698005491
🐟|2 panes au cabillaud||215|10.6|18.1|10.6||||Atlantic|20427627
🌭|Les Saucisse aux lentilles||127|7.3|9.1|4.5|part|420||William Saurin|3049580545560
🥗|Taboule poulet roti 500g||177|6.5|19|8|part|125||Bonduelle|3083681055276
🍚|Butter chicken et riz pilaf||141|8.4|16|4.6|part|350||Picard|3270160396337
🥗|Duo sécable Taboulé oriental et Carottes râpées||128|2.8|15|5.8|part|250||Pierre Martinet|3281780096057
🐟|Poisson à la Bordelaise & écrasé de pommes de terre||130|6.2|9.8|7.1|part|300||Fleury Michon|3302740046728
🫘|Lentilles||85|6.6|13|0.5|part|132.5||Classic|3560070329441
🍲|Soupe Miso Tofu instantanée Algues||19|1.1|2.3|0.5|part|19||Hikari miso|4902663010197
🥫|Girasoli pesto rosso||282|9|30|13||||Rana|8001665725729
🧀|Rana 4 fromages||273|11|28|12|part|125||Rana|8001665726597
🫘|Soja et chocolat Protéiné||409|43|32|9.9||||Favrichon|3111900350908
🫘|Boisson au soja saveur macchiato||61|3|8.2|1.7||||Alpro|5411188116882
🐟|Filets de maquereaux aux vin blanc et aux aromates||97|15|0.6|3.7|part|90||Nixe|20043384
🐟|Filets maquereaux au naturel||220|19|0|16|part|79||Connétable|3263670806427
🌻|Houmous aux graines de sésame||289|10.6|12.3|21.1||||Florette|3280223108142
🛒|Guacamole extra||196|1.8|4|19||||Carrefour|3560071010577
🧀|Fromage frais nature 3,2% 4x100g||73.2|7.2|3.9|3.2||||PATURAGES|3250390007425
🛒|Yaourt à boire sucré aromatisé||65|3|10.4|0.8|part|150||YoplaitYop|3329770063273
🥥|Skyr Noix de Coco||84|8.1|10|0.8||||YOPLAIT|3329770083622
🛒|Tarti'Bon||246|5.5|3|24|part|15||Carrefour|3560070109920
🧀|Feta||289|16.5|0.7|24.5||||Casa Azzurra|3760056264937
🧀|Mozzarella mini||207|17|1|15|part|30||GALBANI|8000430132267
🍰|Tronches de cake - Moelleux Chocolat||455|5.3|52|25|part|29||St Michel|3178530405804
🍪|Petit beurre||471|7.1|71|17|part|12||St Michel|3178530414240
🍫|Coeur coulant au chocolat||425|6|40|26||||Bonne Maman|3608580884170
🍪|La galette pur beurre||464|7.4|71|16|part|18.8||LU|7622202325182
🛒|Bisuit sans sucres fibre||431|6.1|65|17|part|8.5||Gullón|8410376060621
🥔|Purée Délice Vert 780g||52|2.2|5.3|2|part|150||Bonduelle|3083681066845
🥘|Poêlée lég & céréales - Butternut||89|3.9|9.1|3.4|part|150||Bonduelle|3083681105247
🍕|Pizza Crust Cheesy 4 fromages||216|11|25|7.4|part|145||Sodebo|3242273050253
🫘|Lentilles préparées - 4/4||103.5|7.3|15|0.5|part|200||Saint Eloi|3250390005162
🛒|Haché végétal façon Bolognaise||138|12|5.3|6.5||||Tossolia|3483463020247
🐟|Sardines||204|24|0|15||||Connétable|3263670111330
🍰|Le Moelleux surimi||83|5.6|8.3|3|part|75||Fleury Michon|3302740103599
🐟|Thon entier au naturel||113|26|0.5|1||||Carrefour|3560070955527
🐟|Sardine a l'huile végétale||239|26.5|1.1|16.8||||Joly|6111162001249
🥤|Lesieur||658|1|3|71|||1|Lesieur|3265478446003
🥫|Mayonnaise à la moutarde de Dijon||285|0.7|8.6|28||||Classic'|3560070957248
🍎|Pom' Potes, Pomme Banane||64.4|0.6|13.3|0.6|part|90||Materne|3021760403921
🥣|Activia bifidus cereales 120 g x 4 muesli||107|3.9|13.4|3.7|part|120||Activia|3033491235375
🍰|Bonne Maman - Mini Marble Cake Chocolat, 300g (10.6oz)||429|5.2|49|23|part|30||Bonne Maman|3178530412741
🫘|Skyr soja nature||63|6.5|1.6|3.4||||Les Pres D Ariege|3375610002346
🧀|Saint albray||365|17|0.5|33|part|30||Saint Albray|3222110030884
🛒|Grana padano rape 12 mois aop lc 100g||398|33|0|29||||Itineraire des saveurs intermarche|3250390244950
🧀|Emmental râpé 29% Mat. Gr||369|27|0.5|29|part|30||Marque Repere|3564700014677
🥣|Envitas Céréales complètes et pépites de chocolat||441|9|64|15|part|50||Lidl|20089986
🍫|Glico Mikado & Go - Chocolat au lait||476.9|7.7|67|19|part|39||LU|3017760628198
🍪|Sablé des FLANDRES||460|6.7|75|14|part|31.2||LU|3017760851466
🍋|Fourrés goût citron||488|7.4|68|20||||Bjorg|3229820789880
🍪|Biscuits bio épeautre et sésames paquet de 150g||501|9.6|60.5|23.8|part|25||U|3256221407150
🧈|Petits beurre||453|6.1|72|15|part|37.5||Jardin Bio Etic|3456300014402
🛒|Belvita petit déjeuner||438|7.8|66|14|part|12.5||Belvita|7622210726223
🛒|Yakisoba||87|5.9|6.9|2.9|part|240||Céréal BIO|3175681281950
🍕|Sodebo Dolce Pizza - 4 Formaggi||233|11|28|7.9|part|190||Sodebo|3242272345053
🐟|Saumon aux épices tandoori, riz noir et petits légumes||99|6.4|12|2.6|part|350||Picard|3270160860685
🍝|Ravioli vegetariens||86|2.4|12|2.7||||Carrefour Bio|3270190174349
🦐|Pad Thaï Crevettes (Sauce Soja)||122|5.4|16|3.7|part|280||Fleury Michon|3302740084133
🥘|Parmentier de boeuf Aubrac||172|6.3|11|11||||Maison Tino|3338310000296
🍝|Tortellini Ricotta & Epinard||251|8.7|40|5.6|part|150||Carrefour|3560070816828
🥜|Bénénuts Cacahuètes grillées & non salées||637|27|5.8|54|part|30||Benenuts|3168930003984
🥜|Bénénuts cacahuètes grillées & salées||631|27|13.5|54|part|30||Bénénuts|3168930007340
🫘|Pois chiches - 1/2||127.2|7.2|15|2.8|part|132||Saint Eloi|3250390005155
🛒|Peanut Butter||608|30|12|47|part|15||Trader Joe S|4070757075558
🛒|Roast Ham (150g)||115|20|2|3||||Dulano|20398972
🥓|Dés de Jambon -25% de Sel*||113.3|18.7|1.9|3.7|part|75||Fleury Michon|3095756330010
🥓|HERTA LE BON PARIS Jambon à l'étouffée sans nitrite x8 -280g||102|21|0|2|part|35||HERTA|3154230809920
🥓|HERTA LE BON PARIS Jambon sel réduit sans nitrite 8T - 280g||102|21|0|2|part|35||HERTA|3154230811459
🥓|Jambon sup dd csn tsr 4t 140g||118|23|0.3|2.7|part|40||Monique Ranou|3250390977049
🐟|Filets de Maquereaux a la Catalane||167|11|3.2|12||||Saupiquet|3165950210651
🍅|Passierte Tomaten||36|1.6|5.1|0.5||||Mutti|8005110171710
🥥|Natural Coconut Yog||120|1.2|5.9|10||||The Coconut Collab|0680569854124
🛒|Yaos Le yaourt à la Grecque à la vanille 4 x 125 g||128|2.5|13.5|6.8|part|125||Nestle|3023290115282
🍋|Hipro fruit citron||53.1|9.3|3.7|0.1|part|160||Danone|3033491482892
"""


def rows():
    for line in _TABLE.strip().splitlines():
        icon, name, name_en, kcal, protein, carbs, fat, unit, grams, liquid, brand, barcode = line.split("|")
        yield {"icon": icon, "name": name, "name_en": name_en or None, "kcal": float(kcal), "protein": float(protein),
               "carbs": float(carbs), "fat": float(fat), "unit_label": unit or None,
               "unit_grams": float(grams) if grams else None, "liquid": bool(liquid), "brand": brand, "barcode": barcode}

# Ce que fait l'analyseur

[English](../what-the-parser-does.md) | Français

Cette page décrit ce que fait un analyseur morphologique (*parser*) dans FLEx, ce qu'il tire d'une description linguistique et comment lire ses résultats. Elle suppose une formation en linguistique.

## Une description morphologique rendue explicite

L'analyseur reçoit une forme et renvoie toutes les segmentations et tous les étiquetages que votre lexique et votre grammaire autorisent. C'est en somme votre propre description morphologique, appliquée mécaniquement. Le lecteur d'une grammaire imprimée supplée ce que l'auteur a laissé implicite ; l'analyseur ne le fait pas. Ce qui n'est pas consigné n'est pas trouvé, ou n'est pas exclu.

Il s'appuie sur trois composantes :

| Composante | Contenu | Dans FLEx |
|---|---|---|
| **Lexique** | Bases et affixes, avec allomorphes, catégories et gloses | Lexique |
| **Morphotactique** | Ordre et cooccurrence des morphèmes, classes de flexion | Grammaire : catégories et modèles d'affixe |
| **Morphophonologie** | Environnements, classes naturelles, règles phonologiques | Grammaire : phonèmes, traits, classes, environnements, règles |

## De la description à l'analyse

![Le lexique, la morphotactique et la morphophonologie alimentent l'analyseur. L'analyseur reçoit une forme et renvoie des analyses candidates. Le linguiste les évalue, approuve des analyses dans les textes et révise la description.](../images/parser-overview.fr.svg)

L'analyseur renvoie des **candidats**. Il revient au linguiste d'approuver une analyse dans un texte et de décider ce qu'un résultat inattendu révèle de la description.

## Lire le résultat

| Résultat | Exemple | Interprétation |
|---|---|---|
| **Une analyse** | *mangeons* : manger-1PL | La forme est décrite. La justesse de l'analyse reste un jugement linguistique |
| **Plusieurs, toutes fondées** | *plongeons* : plonger-1PL ou plongeon-PL | Homonymie dans la langue elle-même |
| **Plusieurs, dont certaines infondées** | *portons* : aussi port(N)-1PL | Surgénération : la description est trop permissive |
| **Aucune** | *mangeons*, tant que l'alternance *g* ~ *ge* n'est pas décrite | Sous-génération : il manque une entrée, une alternance ou une convention graphique |

La surgénération et la sous-génération sont des constats sur la description. C'est pourquoi l'analyseur est plus qu'un moyen de gloser plus vite : il confronte l'analyse à chaque mot du corpus.

Les exemples français de cette page ont été soumis à HermitCrab, l'analyseur utilisé dans cette démarche. L'[exemple commenté](exemple-commente.md) montre les étapes intermédiaires.

## Le mot et la phrase

Les analyseurs de FLEx traitent chaque forme isolément. Le contexte syntaxique n'intervient pas ; une homonymie que le lecteur résout sans y penser reste donc ouverte. La phrase suivante provient de la langue construite fournie dans ce dépôt (verbe final, adjectif après le nom) :

| *dolʼa* | *sevi* | *lo* | *bömi* | *lo* | *sina* | *sevi* | *sina* |
|---|---|---|---|---|---|---|---|
| femme | grand | DEM | champ | dans | **eau** | grand | **voir** |

« Cette grande femme voit une grande eau dans le champ. »

*sina* signifie « eau » ou « voir », et *lo* est un démonstratif ou une postposition. L'analyseur renvoie chaque fois les deux analyses.

La [couche contextuelle](../context-layer.md) (en anglais), un outil distinct de ce dépôt, classe ces candidats d'après les mots voisins dans des textes déjà analysés. Dans cette phrase, elle a reconnu correctement les deux occurrences de *sina*, avec un degré de confiance élevé. Pour le second *lo*, elle a proposé à tort le démonstratif, avec un degré de confiance faible. Son résultat est une proposition classée, à vérifier, et non une décision.

## Portée

| L'analyseur | L'analyseur ne peut pas |
|---|---|
| Analyse des formes que personne n'a encore analysées, si leurs éléments sont connus | Déduire des règles ou des entrées à partir du corpus |
| Applique la description de la même façon à chaque forme | Interpréter le sens : les gloses sont des étiquettes que vous fournissez |
| Montre toutes les analyses que la description permet | Choisir entre elles, ni analyser la syntaxe |

## L'analyseur et l'agent IA

Ce sont deux choses différentes. L'**analyseur** est une composante de FLEx. Il ne contient pas d'IA, et la même description donne toujours le même résultat. L'**agent** est un assistant IA qui aide à construire la description : il cherche dans votre grammaire et vos textes, formule des propositions avec leurs références, effectue les modifications approuvées sur une copie de test et lance les tests. Ses propositions peuvent être fausses, même formulées avec assurance, et demandent le même examen critique que toute autre analyse.

FLEx comporte deux analyseurs. **XAmple** travaille avec des allomorphes énumérés et leurs environnements (*item and arrangement*). **HermitCrab** peut aussi dériver des formes par des règles phonologiques ordonnées (*item and process*), et exige pour cela un système complet de traits distinctifs. Cette démarche utilise HermitCrab.

**Suite :** [Un exemple commenté](exemple-commente.md)

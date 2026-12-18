# Terminologie

[English](../terminology.md) | Français

Les termes linguistiques établis ne sont pas définis ici. Les tableaux indiquent où une notion est représentée dans FLEx, et en quoi l'usage de FLEx ou de HermitCrab peut différer de ce qu'attend un linguiste. Les noms des menus suivent l'interface française de FLEx 9.2.

## Morphotactique et lexique

| Notion | Dans FLEx | Remarque |
|---|---|---|
| Classe positionnelle, ordre des affixes | **Modèle d'affixe** avec des **cases** (Grammaire > Édition de catégorie) | Un ou plusieurs modèles par catégorie. Pour la flexion seulement |
| Dérivation | Affixe dérivationnel, avec catégorie de départ et catégorie d'arrivée | Hors du modèle |
| Affixe de statut indéterminé | **Affixe non classifié** | L'analyseur impose très peu de contraintes à cet affixe : source fréquente de surgénération |
| Classe de conjugaison ou de déclinaison | **Classe de flexion** | Attribuée à la base ; les allomorphes des affixes y renvoient |
| Information morphosyntaxique d'un morphème | **Info. grammaticale**, au niveau du sens | Souvent appelée MSA dans les textes techniques |

## Allomorphie et phonologie

| Notion | Dans FLEx | Remarque |
|---|---|---|
| Base supplétive ou conditionnée | Allomorphe de base, au besoin avec un **nom de base** | Lié à des ensembles de traits de flexion |
| Contexte de conditionnement | **Environnement**, par exemple `/ _ [C]` | `_` est la position de l'allomorphe, `#` la frontière de mot |
| Exception lexicale à une règle | **« Trait » d'exception** | Non pas un trait phonologique, mais une marque sur l'entrée |
| Réduplication, infixation | Environnements, ou **processus d'affixe** dans HermitCrab | |

## L'analyseur

| Terme | Sens ici |
|---|---|
| **Analyse** | Une segmentation, avec les entrées lexicales et l'information grammaticale auxquelles elle renvoie |
| **Analyse candidate** | Une analyse proposée par l'analyseur qui reste à approuver |
| **Graphème** | Un caractère ou une suite de caractères qui représente un phonème. HermitCrab retient toujours le graphème le plus long : si *ng* est un graphème, *n* + *g* n'est jamais lu |
| **Frontière** | `+` entre morphèmes et `#` au bord du mot, dans les règles et les environnements |
| **Composition** | HermitCrab combine librement les bases, sauf si cette possibilité est désactivée ou limitée par des règles |
| **Essayer un mot** | La fenêtre où l'on teste une seule forme, au besoin avec sa dérivation (menu Analyseur) |
| **Trace** | Le relevé des étapes par lesquelles l'analyseur a accepté ou rejeté une analyse |
| **Liste de développement, liste réservée à l'évaluation** | Formes attestées utilisées pendant l'élaboration de la grammaire, et formes réservées à son évaluation |

## L'environnement de travail

| Terme | Sens ici |
|---|---|
| **Agent** | Un modèle d'IA capable de lire des fichiers et d'exécuter des tâches ; ici, Claude Code |
| **FLExTools MCP** | L'interface par laquelle l'agent lit un projet FLEx et, après approbation, le modifie |
| **Dépôt** (*repository*) | Un ensemble de fichiers avec tout son historique. Ce projet est un dépôt sur GitHub |
| **Copie de test** | Une copie du projet FLEx sous un autre nom, sans connexion Envoyer/recevoir |
| **Lot** (*batch*) | Un ensemble défini de modifications, approuvé et exécuté en bloc |
| **Suivi** (*track*) | Le registre des étapes, décisions, tests et questions en suspens (`SETUP_TRACK.md`) |
| **Note de passation** (*handoff*) | Un résumé de l'état actuel et de la prochaine action, pour la séance suivante ou pour un collègue (`HANDOFF.md`) |
| **AI-proposed** | L'étiquette des analyses qui viennent de l'agent et n'ont pas été confirmées |
| **Couche contextuelle** | L'outil de ce dépôt qui classe des analyses concurrentes d'après leur contexte |

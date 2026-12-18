# Les treize étapes

[English](../setup-steps.md) | Français

La démarche comporte treize étapes. Les étapes 1 à 4 concernent la langue dans son ensemble. On reprend ensuite les étapes 5 à 11 **pour un phénomène à la fois**, par exemple la flexion au passé, de sorte que chaque partie de la grammaire est testée avant l'ajout de la suivante.

## Fondements (étapes 1 à 4)

| Étape | Contenu | Décisions du linguiste |
|---|---|---|
| **1. État des lieux** | Consigner l'état actuel du projet FLEx : catégories, phonèmes, affixes, textes, paramètres de l'analyseur. Rien n'est modifié | Aucune |
| **2. Graphèmes et phonèmes** | Rattacher chaque caractère du lexique et des textes à un phonème, y compris les digrammes, les majuscules, les marques de ton et les apostrophes | Inventaire des phonèmes ; statut des digrammes ; traitement du ton et des autres suprasegmentaux |
| **3. Traits distinctifs** | Spécifier chaque phonème, de sorte que deux phonèmes n'aient jamais la même spécification | Le système de traits et ses valeurs |
| **4. Classes naturelles** | Définir les classes auxquelles l'allomorphie ou les règles font référence | Les classes nécessaires à l'analyse |

Ces étapes ont davantage d'incidence sur HermitCrab que sur XAmple. L'analyseur ne peut traiter aucun mot qui contient un caractère auquel aucun phonème n'est associé. Des phonèmes que les traits ne distinguent pas sont interchangeables pour l'analyseur, ce qui produit un grand nombre d'analyses infondées.

## Morphologie et phonologie, un phénomène à la fois (étapes 5 à 9)

| Étape | Contenu | Décisions du linguiste |
|---|---|---|
| **5. Catégories et modèles d'affixe** | Catégories grammaticales et ordre des affixes flexionnels, représenté par les cases d'un modèle d'affixe | Catégories ; ordre des affixes ; positions facultatives et obligatoires |
| **6. Bases et affixes** | Entrées avec catégorie, glose et information grammaticale ; homonymes séparés | Homonymie ou polysémie ; flexion ou dérivation |
| **7. Allomorphie** | Pour chaque alternance : énumérer les allomorphes et préciser les environnements, les classes de flexion ou le processus. Exemple : *in-*, *im-*, *il-*, *ir-* | Facteurs conditionnants ; formes lexicalisées |
| **8. Règles phonologiques** | Alternances générales sous forme de règles ordonnées | Portée des règles, contexte, ordre et exceptions |
| **9. Clitiques et composés** | Clitiques et leurs hôtes ; schémas de composition | Affixe, clitique ou mot ; composés productifs |

## Évaluation (étapes 10 à 13)

| Étape | Contenu | Décisions du linguiste |
|---|---|---|
| **10. Listes de test** | Formes attestées avec analyses attendues et exclues : une liste de développement et une liste réservée à l'évaluation | Exactitude des analyses de référence |
| **11. Analyse et correction** | Comparer le résultat obtenu au résultat attendu, isoler la cause la plus circonscrite, réviser, puis tester de nouveau | Quelle analyse est correcte ; si la révision se justifie sur le plan linguistique |
| **12. Corpus** | Analyser des textes entiers et classer les échecs : lexique, morphologie, graphie, nom propre, emprunt | Priorités |
| **13. Consolidation** | Supprimer les redondances, comme les allomorphes énumérés qu'une règle dérive désormais | Ce qui peut être supprimé sans perte |

## Remarques pratiques

- **Le travail peut être interrompu après chaque phénomène.** Les décisions et l'avancement sont consignés dans le dossier du projet.
- **Un grand nombre d'analyses dès le début invite à revoir les éléments définis aux étapes 1 à 4.** Dans le projet à l'origine de cette démarche, un mot de cinq lettres avait 3 703 analyses. Après correction des traits, de la composition et de la classification des affixes, il en avait une.
- **Choisir HermitCrab a des conséquences.** Une fois que la grammaire contient des règles phonologiques, le retour à XAmple n'est guère réalisable. Une copie de test permet de vérifier d'abord si le gain en vaut la peine.

**Suite :** [Travailler avec l'agent](travailler-avec-l-agent.md)

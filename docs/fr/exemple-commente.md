# Un exemple commenté

[English](../worked-example.md) | Français

Cet exemple montre comment on passe d'une description de quelques formes verbales du français à une grammaire testée. Les analyses ont été produites par HermitCrab, dans la version fournie avec FLEx 9.2.11, à partir d'une petite grammaire rédigée pour cette page. Les alternances sont orthographiques, comme dans la plupart des corpus : l'analyseur travaille sur la forme écrite.

## 1. Le point de départ

- **Description :** « La première personne du pluriel du présent se forme avec *-ons*. »
- **Lexique :** *port-* « porter » (V), *port* (N), *mang-*, *nag-*, *plong-*, *plongeon* (N) ; *-ons* 1PL, *-ez* 2PL, *-ait* IPFV.3SG, *-s* PL.

| Forme | Analyses | Évaluation |
|---|---|---|
| *portons* | porter-1PL ; port(N)-1PL | La seconde est infondée |
| *plongeons* | plongeon(N)-PL | Il manque plonger-1PL |
| *mangeons* | aucune | La grammaire n'en rend pas compte |

## 2. Morphotactique : *portons*

L'analyse infondée vient de ce que *-ons* a été saisi comme **affixe non classifié** : le lexique n'indique pas à quelle catégorie il s'attache. La description laissait elle aussi cette restriction implicite, puisque le lecteur peut la déduire.

L'affixe est maintenant classé comme flexionnel et placé dans une case du modèle d'affixe des verbes. *portons* n'a plus qu'une analyse.

## 3. Morphophonologie : *mangeons*

*mang-* + *-ons* donne \**mangons*. L'alternance peut être décrite de deux façons :

| | A. Allomorphe *mange-* devant *a*, *o* | B. Règle : insertion de *e* entre *g* et *a*, *o* à la frontière de morphème |
|---|---|---|
| *mangeons*, *mangeait* | décrites | décrites |
| *nageait*, *voyageons* | **non** décrites | décrites |
| *mangez* | décrite | décrite |
| \**mangons* | exclue | exclue |
| Disponible dans | XAmple et HermitCrab | HermitCrab seulement |

La solution A décrit un verbe ; il faut la répéter pour chaque verbe en *-ger*. La solution B exprime une généralisation, mais ses conditions doivent être exactes. Sans la mention de la frontière de morphème, *gares* et *wagons* n'ont plus d'analyse, parce que la règle s'applique aussi à l'intérieur des bases.

Le choix dépend de l'analyse de la langue : quelle est la portée de l'alternance, qu'est-ce qui la conditionne, et quelles sont les exceptions ? L'agent peut comparer la couverture des deux solutions. Il ne peut pas décider laquelle est la bonne description.

## 4. Interactions : *plongeons* et *mangez*

Avec la règle, *plongeons* reçoit une seconde analyse, plonger-1PL, à côté de plongeon(N)-PL. Les deux sont fondées. L'ambiguïté existait dans la langue ; la description ne la faisait pas encore apparaître.

La règle dépend aussi des **traits distinctifs**. Dans une première version de cette grammaire, les traits ne permettaient pas de distinguer la classe {*a*, *o*} de *e*. La règle s'appliquait alors aussi devant *-ez*, et *mangez* n'avait plus d'analyse. Un trait supplémentaire a corrigé l'erreur.

C'est un cas fréquent : une lacune dans une partie de la description se manifeste ailleurs. C'est aussi pourquoi chaque modification est suivie d'un nouveau test de toutes les formes précédentes.

## 5. La liste de test

Les analyses attendues **et** exclues sont consignées avant chaque test :

| Forme | Analyses attendues | Analyses exclues |
|---|---|---|
| *portons* | porter-1PL | port(N)-1PL |
| *plongeons* | plonger-1PL, plongeon(N)-PL | |
| *mangez* | manger-2PL | |
| *gares* | gare(N)-PL | |
| \**mangons* | aucune | toute analyse |

Certaines formes attestées sont réservées à l'évaluation : elles ne sont pas consultées pendant l'élaboration de la grammaire et servent seulement à l'évaluer ensuite.

## 6. Le cycle de travail

| Phase | Contenu | Responsabilité |
|---|---|---|
| **Données** | Passages pertinents de la grammaire, formes attestées dans les textes | L'agent, avec renvoi à la page et à la ligne |
| **Proposition** | Une ou plusieurs analyses, avec leurs conséquences | L'agent, qui présente ces analyses comme des propositions |
| **Décision** | Choix, modification ou rejet | Le linguiste |
| **Mise en œuvre** | La modification dans FLEx, sur une copie de test | L'agent, après approbation |
| **Test** | Toute la liste de test, avant et après | L'agent ; le linguiste évalue |
| **Consignation** | Décision, motifs, nom et date | L'agent |

Le projet réel n'est modifié qu'après une décision distincte, avec une sauvegarde. Voir [Safety](../safety.md) (en anglais).

**Suite :** [Les treize étapes](etapes.md)

# Travailler avec l'agent

[English](../working-with-the-agent.md) | Français

On s'adresse à l'agent en écrivant dans une fenêtre, en langage ordinaire. Vous pouvez écrire en français, en anglais ou dans une autre langue de votre choix. Cette page décrit la répartition du travail et montre à quoi peut ressembler un échange.

## Répartition du travail

| L'agent | Le linguiste |
|---|---|
| Cherche dans la grammaire et le corpus, et cite la page et la ligne | Juge si les données sont pertinentes et bien comprises |
| Formule des solutions et leurs conséquences | Choisit, modifie ou rejette |
| Traduit une décision en réglages de FLEx | Approuve chaque ensemble de modifications avant son exécution |
| Lance les tests et signale les différences | Évalue leur portée linguistique |
| Tient le registre | Le corrige et le complète |

Pour la plupart des langues minoritaires, l'agent n'a pas de connaissances propres fiables. Votre grammaire et vos textes sont les seules données. Une analogie avec une langue apparentée ou mieux connue peut suggérer une question, mais ne constitue pas un argument.

## Nécessaire au départ

- la description grammaticale sous forme de fichier (PDF ou Word) ;
- une copie de test du projet FLEx : voir [Getting started](../getting-started.md), section 6 (en anglais) ;
- un aperçu des textes déjà glosés morphème par morphème ;
- une situation claire quant aux droits et au consentement, car l'agent transmet ce qu'il lit au fournisseur du modèle d'IA : voir « Your data and privacy » dans [Getting started](../getting-started.md).

## La première séance

Le message d'ouverture est :

```text
Lis AGENTS.md. Je veux configurer l'analyseur de FLEx pour ma langue. Aide-moi à commencer.
```

L'agent établit d'abord si la description grammaticale et le corpus offrent une base suffisante. La conclusion est *prêt*, *prêt pour une partie de la langue* ou *pas encore prêt*, avec les raisons.

## Un échange en cours de travail

Un exemple construit :

> **Agent :** La grammaire (p. 41) décrit *-ki* comme suffixe de pluriel des noms. Dans le corpus, il apparaît sur des noms, et une fois sur un adjectif : *seviki*, Texte 2, ligne 8. Je vois deux analyses : (a) *sevi* est ici converti en nom ; (b) *-ki* s'attache aussi aux adjectifs. Une seule attestation ne permet pas de trancher. Quelle est la fonction de *seviki* dans cette phrase ?
>
> **Linguiste :** C'est le sujet, « les grands ». Les adjectifs peuvent s'employer comme noms sans marque. Voir aussi la section sur l'ellipse, p. 63.
>
> **Agent :** Cela appuie (a). Ma proposition : *-ki* reste limité aux noms, et la conversion est consignée séparément. Je note votre décision avec le renvoi à la p. 63. Rien n'a encore été modifié dans FLEx.

Les références, les solutions possibles et les limites des données sont indiquées, et aucune modification ne précède la décision.

## Demandes utiles

| But | Formulation possible |
|---|---|
| Vérifier une source | « Cite le passage, avec le numéro de page. » |
| Voir la distribution | « Énumère toutes les attestations du corpus, avec leur contexte. » |
| Éprouver une analyse | « Quelles formes attestées la contrediraient ? » |
| Comparer des solutions | « Compare les deux analyses : couverture, exceptions, conséquences ailleurs. » |
| Différer une décision | « Note ceci comme question ouverte pour un locuteur. » |
| Contrôler avant une modification | « Indique exactement ce qui va changer, et dans quel projet. Ne l'exécute pas encore. » |
| Interrompre | `Échap`, puis « Qu'est-ce qui a été modifié jusqu'ici ? » |

## Clore et reprendre

L'agent ne garde pas la mémoire des conversations précédentes. La continuité se trouve dans le dossier du projet, où sont consignées les étapes, les décisions et les questions ouvertes.

- Pour clore : « Mets à jour le suivi et la note de passation. »
- Pour reprendre : « Lis AGENTS.md et continue là où nous nous sommes arrêtés. »

**Voir aussi :** [Terminologie](terminologie.md) et [Getting started](../getting-started.md) (en anglais)

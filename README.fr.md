# FLEx Parser Setup

[English](README.md) | Français

Une démarche par étapes pour configurer l'analyseur automatique de SIL FieldWorks Language Explorer (FLEx) avec l'aide d'un agent IA.

Vous connaissez la langue et prenez toutes les décisions linguistiques. L'agent maîtrise les aspects techniques de l'analyseur : il lit votre grammaire et vos textes, explique chaque étape, prépare les modifications, les teste sur une copie de votre projet et tient un registre.

> [!NOTE]
> Ces textes d'aide ont été générés par IA et peuvent contenir des erreurs. Vous êtes libre d'utiliser ces ressources telles quelles. Ce projet n'est pas activement maintenu ; d'éventuelles mises à jour seront sporadiques.

## À qui s'adresse cette démarche ?

Il faut disposer de tous ces éléments avant de commencer :

- un projet FLEx pour votre langue, sous Windows ;
- **une description grammaticale** lisible par l'agent, publiée ou non ;
- **un corpus analysé** : des textes glosés morphème par morphème, de préférence déjà dans FLEx ;
- un abonnement (payant) à un service d'IA. À ce jour, la démarche a été testée uniquement avec Claude Code.

Sans description grammaticale ou sans corpus analysé, cette démarche n'est pas le bon point de départ. L'agent vérifie d'abord les deux et indique ce qui manque : voir [Entry check](docs/entry-check.md) (en anglais).

Aucune connaissance en programmation ni expérience des agents IA n'est requise.

## Documentation

| Page | Contenu |
|---|---|
| [Ce que fait l'analyseur](docs/fr/fonctionnement-de-l-analyseur.md) | Fonctionnement, interprétation des résultats, limites |
| [Un exemple commenté](docs/fr/exemple-commente.md) | De la description à la grammaire testée |
| [Les treize étapes](docs/fr/etapes.md) | Contenu de chaque étape et décisions du linguiste |
| [Travailler avec l'agent](docs/fr/travailler-avec-l-agent.md) | Répartition du travail, exemple d'échange |
| [Terminologie](docs/fr/terminologie.md) | Des notions linguistiques à FLEx et HermitCrab |

## Ce que vous obtenez

1. **Un ordre établi.** Treize étapes, des graphèmes et des sons jusqu'aux textes entiers, avec, à chaque étape, une vérification qui permet de confirmer qu'elle est terminée.
2. **Une question à la fois,** avec les données tirées de vos propres sources et une recommandation.
3. **Une grammaire pour l'analyseur, testée** sur des mots de vos textes, y compris des mots réservés à l'évaluation.
4. **Un registre qui consigne chaque décision :** ce qui a été décidé, pourquoi, par qui, et comment cela a été vérifié.
5. **Une aide pour les mots ambigus.** Un analyseur examine un mot à la fois. La [couche contextuelle](docs/context-layer.md) tient compte aussi des mots voisins et propose l'analyse la plus probable.

Votre projet FLEx reste protégé : le travail se fait sur une copie de test, et rien n'est écrit sans votre approbation. Voir [Safety](docs/safety.md).

## Commencer

1. Installez les outils une seule fois en suivant ce guide, qui part de zéro : [Getting started](docs/getting-started.md).
2. Ouvrez ce dossier dans Claude Code et écrivez :

   ```text
   Lis AGENTS.md. Je veux configurer l'analyseur de FLEx pour ma langue. Aide-moi à commencer.
   ```

3. Répondez dans la langue de votre choix. L'agent commence par la vérification initiale.

Vos propres fichiers se placent dans le dossier `my-project/`. Git ignore ce dossier : vos données linguistiques ne sont donc jamais envoyées en ligne avec ce dépôt.

## Ce que nous savons et ne savons pas

Cette démarche provient du travail sur **une seule** langue. Elle est conçue pour toute langue, mais cela n'a pas encore été démontré.

- Testé : les premières étapes sur une copie de test avec un petit ensemble de mots, et la couche contextuelle sur 16 textes analysés.
- Restent à évaluer : l'application de la démarche à des langues qui présentent, par exemple, de nombreux préfixes, de l'harmonie vocalique ou de la réduplication, et son utilisation de bout en bout par un collègue travaillant seul.

Chaque affirmation de cette page correspond à une ligne de la [table de vérification](docs/verification-matrix.md) (en anglais), qui indique ce qui a été vérifié et ce qui ne l'a pas été.

## Rapport avec d'autres outils

- **[FLExTools MCP](https://pypi.org/project/flextools-mcp/)** relie l'agent à FLEx. La démarche repose sur cet outil et suit les étapes qu'il prévoit pour l'analyse morphologique. Elle y ajoute un accompagnement pour le linguiste, une vérification initiale, des modèles pour consigner les décisions et les données qui les étayent, et la couche contextuelle.
- **[FieldWorks parser conformance suite](https://github.com/sillsdev/fieldworks-parser-conformance)** vérifie si plusieurs moteurs d'analyse donnent les mêmes réponses. Elle n'aide pas à décrire une langue.

## Contenu

| Dossier | Ce qu'il contient |
|---|---|
| [docs/](docs/) | Explications en anglais et en français, installation, vérification initiale, sécurité, couche contextuelle, liens, vérification |
| [templates/](templates/) | Les formulaires vierges que l'agent copie dans `my-project/` |
| [.agents/skills/](.agents/skills/) | Les instructions destinées à l'agent : un linguiste et un guide HermitCrab |
| [tools/context_layer/](tools/context_layer/) | La couche contextuelle |
| [example/](example/) | Une langue construite pour essayer la couche contextuelle |

## Utilisation, maintenance et licence

Ce projet n'est pas activement maintenu. Il est fourni tel quel, sous [licence MIT](LICENSE). Les textes d'aide ont été générés par IA et peuvent contenir des erreurs : vérifiez tout point important dans vos propres sources et dans la documentation de FLEx.

Des améliorations peuvent être apportées de temps à autre, mais les signalements et propositions peuvent rester sans réponse : voir [CONTRIBUTING](CONTRIBUTING.md). Les modifications éventuelles figurent dans le [CHANGELOG](CHANGELOG.md).

La licence couvre les instructions et les logiciels de ce dépôt, mais ni vos données linguistiques, ni les grammaires et les textes que vous utilisez comme sources.

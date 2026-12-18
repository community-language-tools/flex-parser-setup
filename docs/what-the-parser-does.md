# What the parser does

English | [Français](fr/fonctionnement-de-l-analyseur.md)

This page describes what a morphological parser does in FLEx, what it takes from a language description, and how its results can be read. It assumes training in linguistics.

## A morphological description made explicit

The parser takes a word form and returns every segmentation and labelling that your lexicon and grammar license. It is, in effect, your own morphological description applied mechanically. The reader of a printed grammar supplies what the author left implicit; the parser does not. What has not been recorded is either not found or not excluded.

It draws on three components:

| Component | Content | In FLEx |
|---|---|---|
| **Lexicon** | Stems and affixes, with allomorphs, word classes and glosses | Lexicon |
| **Morphotactics** | Order and co-occurrence of morphemes, inflection classes | Grammar: categories and affix templates |
| **Morphophonology** | Conditioning environments, natural classes, phonological rules | Grammar: phonemes, features, classes, environments, rules |

## From description to analysis

![The lexicon, the morphotactics and the morphophonology feed the parser. The parser receives a word form and returns candidate analyses. The linguist evaluates these, approves analyses in the texts and revises the description.](images/parser-overview.svg)

The parser returns **candidates**. Approving an analysis in a text, and deciding what an unexpected result says about the description, remain with the linguist.

## Reading the result

| Result | Example | Interpretation |
|---|---|---|
| **One analysis** | *walked*: walk(V)-PST | The form is accounted for. Whether the analysis is right is still a linguistic judgement |
| **Several, all justified** | *walks*: walk(N)-PL or walk(V)-3SG<br>*unlockable*: *un-* reversative or negative | Homonymy or structural ambiguity in the language itself |
| **Several, some unfounded** | *walked*: also walk(N)-PST | Overgeneration: the description is too permissive |
| **None** | *baked*, as long as the loss of *e* is not described | Undergeneration: an entry, an alternation or a spelling convention is missing |

Overgeneration and undergeneration are findings about the description. This is what makes a parser more than a way to save time on glossing: it confronts the analysis with every word of the corpus.

The English examples on this page were run with HermitCrab, the parser used in this process. The [worked example](worked-example.md) shows the steps in between.

## Word and sentence

The FLEx parsers analyse each word form in isolation. Syntactic context plays no part, so homonymy that a reader resolves without noticing stays open. This sentence comes from the constructed sample language in this repository (verb-final; adjectives follow the noun):

| *dolʼa* | *sevi* | *lo* | *bömi* | *lo* | *sina* | *sevi* | *sina* |
|---|---|---|---|---|---|---|---|
| woman | big | DEM | field | in | **water** | big | **see** |

'That big woman sees big water in the field.'

*sina* is 'water' or 'see', and *lo* is a demonstrative or a postposition. The parser returns both analyses each time.

The [context layer](context-layer.md), a separate tool in this repository, ranks such candidates on the basis of neighbouring words in texts that have already been analysed. In this sentence it ranked the correct analysis first for both instances of *sina*, with high confidence. For the second *lo* it proposed the demonstrative, incorrectly, with low confidence. Its output is a ranked proposal for review, not a decision.

## Scope

| The parser does | The parser does not |
|---|---|
| Analyse forms that nobody has analysed before, if their parts are known | Infer rules or entries from the corpus |
| Apply the description in the same way to every form | Interpret meaning: glosses are labels that you supply |
| Show all analyses that the description allows | Choose between them, or analyse syntax |

## The parser and the AI agent

These are two different things. The **parser** is a component of FLEx. It contains no AI, and the same description always gives the same result. The **agent** is an AI assistant that helps to build the description: it searches your grammar and texts, formulates proposals with references, makes approved changes on a test copy and runs the tests. Its proposals can be wrong, also when they are worded with confidence, and need the same scrutiny as any other analysis.

FLEx has two parsers. **XAmple** works with listed allomorphs and their environments (item and arrangement). **HermitCrab** can also derive forms with ordered phonological rules (item and process), and therefore needs a fully specified feature system. This process uses HermitCrab.

**Next:** [A worked example](worked-example.md)

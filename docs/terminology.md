# Terminology

English | [Français](fr/terminologie.md)

Established linguistic terms are not defined here. The tables show where a concept is represented in FLEx, and how the use in FLEx or HermitCrab may differ from what a linguist would expect.

## Morphotactics and lexicon

| Concept | In FLEx | Note |
|---|---|---|
| Position class, affix order | **Affix template** with **slots** (Grammar > Category Edit) | One or more templates for each category. For inflection only |
| Derivation | Derivational affix, with "attaches to" and "changes to" category | Outside the template |
| Affix of undetermined status | **Unclassified affix** | Hardly restricted by the parser: a frequent source of overgeneration |
| Conjugation or declension class | **Inflection class** | Assigned to the stem; affix allomorphs refer to it |
| Morphosyntactic information of a morpheme | **Grammatical Info.**, at the sense | Often called MSA in technical texts |

## Allomorphy and phonology

| Concept | In FLEx | Note |
|---|---|---|
| Suppletive or conditioned stem | Stem allomorph, if necessary with a **stem name** | Linked to sets of inflection features |
| Conditioning context | **Environment**, for example `/ _ [C]` | `_` is the position of the allomorph, `#` the word boundary |
| Lexical exception to a rule | **Exception "feature"** | Not a phonological feature, but a mark on the entry |
| Reduplication, infixation | Environments, or an **affix process** in HermitCrab | |

## The parser

| Term | Meaning here |
|---|---|
| **Analysis** | One segmentation with the lexical entries and grammatical information to which it refers |
| **Candidate** | An analysis by the parser that has not been approved |
| **Grapheme** | A character or sequence that represents a phoneme. HermitCrab always takes the longest one: if *ng* is a grapheme, *n* + *g* is never read |
| **Boundary** | `+` between morphemes and `#` at the edge of a word, used in rules and environments |
| **Compounding** | HermitCrab combines stems freely unless this is switched off or restricted by rules |
| **Try A Word** | The window in which a single form is tested, with the derivation if required (Parser menu) |
| **Trace** | The record of the steps by which the parser accepted or rejected an analysis |
| **Development list, held-out list** | Attested forms used while the grammar is being developed, and forms reserved for evaluating it |

## The working environment

| Term | Meaning here |
|---|---|
| **Agent** | An AI model that can read files and carry out tasks; here, Claude Code |
| **FLExTools MCP** | The interface through which the agent reads and, after approval, changes a FLEx project |
| **Repository** | A collection of files with its complete history. This project is a repository on GitHub |
| **Test copy** | A copy of the FLEx project under another name, without a Send/Receive connection |
| **Batch** | A defined set of changes, approved and carried out as a whole |
| **Track** | The record of steps, decisions, tests and open questions (`SETUP_TRACK.md`) |
| **Handoff** | A summary of the current state and the next action, for the next session or a colleague (`HANDOFF.md`) |
| **AI-proposed** | The label for analyses that come from the agent and have not been confirmed |
| **Context layer** | The tool in this repository that ranks competing analyses by their context |

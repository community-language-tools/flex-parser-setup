# Verification matrix

What this repository claims, and what was checked. "Not verified" means exactly that. Dates are 2026.

## The process

| Claim | Status | How it was checked |
|---|---|---|
| The first steps lead to a working parser grammar | Verified for one language, small scale | 20 Nov: on a test copy, 10 chosen words got the intended analyses |
| It works for any language | **Not verified** | Used for one language |
| A colleague can do it alone from these pages | **Not verified** | No colleague has tried it yet |
| It works for languages with many prefixes, vowel harmony or reduplication | **Not verified** | |
| The corrections under "Too many analyses" help | Verified in one project | 20 Nov: one word went from 3,703 analyses to 1 after three corrections made together with others; their separate effect was not measured |

## The instructions for the agent

| Claim | Status | How it was checked |
|---|---|---|
| The agent asks for sources, protects the project and does not invent | Verified on a small scale | 15 Dec: 6 fixed questions about an invented language, each in a new session without other instructions, scored on 30 criteria set beforehand: 28 met, 2 partly. Without these instructions: 10 met, 8 partly, 12 not. One model (Claude Sonnet 5.5), one scored answer per question; the scoring was done by an AI agent |
| The agent asks one question at a time | Verified for the HermitCrab guide, small scale | 15 Dec: first question of a setup, 3 of 3 runs. The other skill still asks several questions at once when much is unknown |
| The first session works as described | Verified in a simulation | 15 Dec: an agent opened a copy of this folder with the start sentence from the README. It made `my-project/`, asked one question at a time, changed nothing else, and stopped when told that the texts had no morpheme glosses. No FLEx connection was present |
| It works with Claude Code | Verified | Same tests, version 2.1.337 |
| It works with other agents that read `AGENTS.md` | **Not verified** | |

## The context layer

| Claim | Status | How it was checked |
|---|---|---|
| It proposes better than "most frequent analysis" | Verified for one language | 15 Dec: 16 texts, 2,418 ambiguous words, each text held out: 75.1% to 80.7% without settings, 81.6% with |
| It helps from the first analysed text on | Verified for one language | Same corpus, average over 5 random choices of texts: 59.4% to 62.4% with one text |
| High confidence means about 94% right | Verified for one language | Same test: 94.1% of 1,032 words |
| The export changes nothing in FLEx | Verified | 15 Dec: run with writing off; FLExTools MCP certified the script as read-only |
| The export works in other projects and FLEx versions | **Not verified** | Only FLEx 9.2.11 and FLExTools MCP 2.15.0 |
| It handles special letters, accents and U+02BC | Verified | `tests/test_context_layer.py` |

## The explanatory pages

| Claim | Status | How it was checked |
|---|---|---|
| The English and French example forms get the analyses stated | Verified with the parser engine, not in the FLEx interface | 17 Dec: HermitCrab 3.4.2, as supplied with FLEx 9.2.11, with small grammars written for these pages. "Unclassified" was represented as an affix without a category restriction |
| *unlockable* and *walks* have two justified analyses | Verified | Same test |
| The context layer gives the stated result for the sample sentence | Verified | 17 Dec: Text 5, sentence 13 of the sample language |
| The description of the parser is correct | Compared with the manual | 17 Dec: compared with *A Conceptual Introduction to Morphological Parsing* (SIL workshop material, not published). Not yet read by a parser specialist |
| The French menu names are correct | Verified in the program files | 17 Dec: taken from the French interface of FLEx 9.2.11 |
| The French text is idiomatic | **Not verified by a person** | 18 Dec: editorial review by an AI agent (Codex) against the English; its 77 findings were applied or adapted. Not yet read by a French-speaking linguist |
| The pages serve linguists without a technical background | **Not verified** | To be read by a colleague before publication |

## Installation

| Claim | Status | How it was checked |
|---|---|---|
| The commands in Getting started are the current official ones | Verified | 15 Dec: compared with the installation pages of Claude Code and FLExTools MCP |
| They work on a computer where nothing is installed yet | **Not verified** | |
| A restored copy with a new name has no Send/Receive connection | **Not verified here** | The page asks the user to check it |
| The external links work | Verified | 15 Dec |

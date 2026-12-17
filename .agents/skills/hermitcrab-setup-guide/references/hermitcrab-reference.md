# HermitCrab Technical Reference

Compiled 2026-11-20 and checked 2026-12-15, from: *A Conceptual Introduction to Morphological Parsing* (installed with FLEx, version of 16 Sep 2024; "CI" with section numbers); official FLEx help pages (written for FLEx 9.3); the FLExTools MCP `parsing/` spec and `docs/PARSER-GUIDE.md` at commit `9b0ecd2` (both unchanged on 2026-12-15); and results from setting up one FLEx 9.2.11 project with FLExTools MCP 2.15.0, marked *observed*. Menu paths marked *unconfirmed* must be checked on the user's screen, especially on FLEx 9.2.

## How HC differs from XAmple

- **Every character must be defined.** XAmple needs phonemes only for natural classes and environments. HC needs every character in every form (lexeme forms, allomorphs, words to parse) to be a grapheme of a defined phoneme or a boundary. One undefined character means no analysis for any word containing it (CI 6.2.1).
- **Features are required.** HC turns segment-based natural classes into feature intersections. Without enough features a class such as "consonants" can match a vowel; Try A Word warns about this (CI 6.2.7, 6.3.2). Every phoneme needs a fully specified, unique feature bundle (CI 3.1.1.1, 6.2.2).
- **Direction.** XAmple matches listed allomorphs against the surface form. HC builds words from the root outward and applies ordered phonological rules (item-and-process). HC also accepts allomorph listings with environments. Switching back to XAmple becomes impossible in practice once affix process rules or phonological rules are used (CI 6.1, note 62).
- **Longest match.** HC tokenizes by the longest defined grapheme. If both `k` and `ku` are graphemes, `kut` is read as `ku` + `t`. Only the orthography can fix an ambiguous multigraph (CI 6.3.3). Check every multigraph against sequences of its parts.
- **Each affix applies once per word** (CI 6.3.1).
- **Phrases are not parsed.** HC parses one word at a time. Phrase and idiom entries never show as successful parses (CI 4.2). Words written separately in the orthography are separate wordforms, so an alternation conditioned by a neighbouring word cannot be an HC rule.

## Setup actions in FLEx (order and paths)

1. **Safety.** Work on a copy or test project. Record the FLEx version.
2. **Phonemes**: Grammar > Phonemes (CI 3.1.1). Delete unneeded default phonemes (Edit > Delete Phoneme). Insert > Phoneme. Under "In Orthography as", add every written form as a grapheme. A multigraph is one phoneme with the multigraph as grapheme (CI 3.1.1.2). The `#` word boundary is predefined. `+` is the morph boundary.
3. **Features**: Grammar > Phonological Features (CI 3.1.1.1). Take features from the catalog or create custom ones (for example tone). Then set the values on each phoneme. Check uniqueness with Bulk Edit Phoneme Features or the Grammar Sketch (CI 6.2.2; location *unconfirmed*). Draft the matrix outside FLEx first and let the linguist approve it. Give every phoneme a value for every feature, even where that seems redundant.
4. **Natural classes**: Grammar > Natural Classes > Insert (CI 3.1.2). Use unique abbreviations.
5. **Environments**: allomorph Environments field or Grammar > Environments (CI 3.1.3). Syntax `/ before _ after`; `[C]` is a class; `( )` is optional; `#` is a word boundary. Several environments on one allomorph are alternatives. An invalid environment cannot be used by any parser. Order allomorphs deliberately: later allomorphs inherit the negation of earlier environments (CI 3.1.4).
6. **Choose the parser**: Parser menu > Choose Parser > HermitCrab. The label varies by version ("Phonological Rule-based Parser (Hermit Crab)" or "(HermitCrab.NET)"); the top-level menu location is *unconfirmed* for 9.2 (the upstream guide says Words > Parser). It is a project setting.
7. **Parser parameters**: Parser menu > Edit Parser Parameters. Record the defaults before changing anything.
   - `AcceptUnspecifiedGraphemes`: when cleared, HC rejects forms with undefined characters. Tick it only briefly while debugging.
   - `NotOnClitics` (default true): phonological rules do not apply to clitics.
   - `DelReapps` (default 0): raise it if a deletion rule must apply more than once.
   - `NoDefaultCompounding`, `GuessRoots`, `MaxApps` for compound rules.
   - `Strata`: by default clitics form the last stratum. A slow affix can go into its own stratum, written like "Morphology, Templates, (Affix10, Affix11), Phonology, Clitics".
8. **Affix process rules** (infixation, reduplication, copying): Lexicon Edit > Insert Affix Process, or convert an allomorph (CI 6.1.1). Converting drops the allomorph's environments. A rule needs a morph type, a non-empty form and at least one index in the result.
9. **Phonological rules**: Grammar > Phonological Rules (CI 6.1.2). One item per line in the formula. Rule order matters. Anchor every context at a boundary. Use the phoneme itself rather than features where possible. Use exception "features" to exempt entries (CI 6.1.2.2).
10. **Clitics**: set the morph type to proclitic, enclitic or clitic. Give the clitic a category. For a clitic written attached to its host, fill "Attaches to Categories" (CI 2.3). If several clitics are written together, only one may have the type "clitic".
11. **Reload and test**: Parser > Reload Grammar/Lexicon after every change, then Reparse. Use Parser > Try A Word for single words: it shows the trace and warnings. Keep a regression list of words that must parse and words that must not.

## Orthography decisions that affect HC

- **Tone and diacritics.** FLEx stores text decomposed (NFD), so a combining accent follows its letter (CI 3.1.1.3.2). There are two options.
  - Option A: add the accented vowel as an extra grapheme of the plain phoneme. This works only while no form is conditioned by tone.
  - Option B: separate phonemes for tone-bearing vowels, or the bare diacritic as its own phoneme with a tone feature (CI 3.1.1.3.2; Awngi example CI 6.1.2.1.3).
- **Capitals.** Put upper-case graphemes in the phoneme inventory. Do not create capitalized allomorphs or entries: they duplicate analyses. An upper-case archiphoneme such as `N` is read as the capital of `n`; use another symbol for archiphonemes (CI 6.2.5).
- **Apostrophes.** A word-forming apostrophe must be a word-forming character, normally U+02BC, and a defined grapheme. U+2019 and U+0027 look the same but are different characters. Lexicon and texts must use the same character.
- **Nasal vowels written as vowel + n**: the longest-match rule interacts with sequences like `an` + vowel. Decide whether the nasal vowel is one grapheme or the sequence of two phonemes, and test words in which `n` begins the next syllable.

## Hiding forms from the parser

`DoNotUseForParsing` is read by neither parser. To hide an entry, set `IsAbstract` on the lexeme form and every allomorph. HC drops an entry only when all its forms are abstract. Prove the effect with a before/after parse comparison.

## FLExTools MCP parse tools (2.13.0 and later)

All of them refuse with `parser_engine_mismatch` until the project's active parser is HermitCrab. The project must have run HC once from FLEx first (`parser_agent_missing`).

| Tool | Use | Writes? |
|---|---|---|
| `try_word` | One word: `restricted` (test a given decomposition, fastest), `plain` (yes/no), `explain` (full trace) | No |
| `parse_sandbox` | Exported copy of the grammar; speculative edits; saved corpora | No (never opens the live project) |
| `parse_text` | Batch parse of a scope (all texts, genre, text, word list) | Read-only by default; `apply` files results after preview, confirmation and backup, and deletes unapproved unused analyses |
| `parse_diff` | Compare two batch runs: fixed, broken, changed, unchanged | No |
| `grammar_health` | Static scan for path-multiplying grammar properties | No |
| `parse_release` | Release the parse worker and its project lock | No |

Parse workers cache the grammar: after an edit, release the worker or reload before trusting a result. If FLEx has unsaved edits, a comparison may use stale data. Close FLEx for bulk writes; MCP 2.15.0 refuses schema changes while FLEx holds the project.

## Common failures

| Symptom | Likely cause | Fix |
|---|---|---|
| No analysis for any word with a certain letter | Undefined grapheme | Define it (Grammar > Phonemes) |
| Natural class matches the wrong segments | Feature intersection too broad | Add or complete features |
| Phonemes "not uniquely identified" | Identical feature bundles | Add distinguishing features |
| Rule does not fire | Under-specified features; wrong order; unanchored context | Specify fully; check order; anchor |
| Deletion applies only once | `DelReapps` = 0 | Raise `DelReapps` |
| Edit has no effect | Parser not reloaded | Reload Grammar/Lexicon, reparse |
| Hundreds or thousands of analyses for a short word | The foundation is incomplete: phonemes without unique features, default compounding, unclassified affixes | See "Too many analyses" below. Do not add classes or rules |
| A few extra analyses for a word | Over-generation: clone or rule-derived allomorphs, optional slots | Remove duplicates; tighten the template |
| Parsing very slow | Unanchored rules, reduplication, many optional slots | Anchor rules; separate stratum; run `grammar_health` |

## Too many analyses

*Observed.* In a newly switched project, one five-letter word had 3,703 analyses. Only 20 had the right surface shape, and the intended stem + suffix analysis was not among them. After the first three corrections below, the word had one analysis, the intended one. Work in this order and test the same words after each correction:

1. **Phoneme features.** HC cannot tell two phonemes apart if their feature bundles are the same or empty, so a word also matches stems with quite different letters. *Check:* look for analyses whose morphemes do not spell the word; list all phonemes and compare their bundles. *Fix:* complete the matrix until every bundle is unique.
2. **Default compounding.** Unless told otherwise, HC may combine any two stems. *Check:* many analyses are stem + stem. *Fix:* if the language has no free compounding, add `<HC><NoDefaultCompounding>true</NoDefaultCompounding></HC>` to the parser parameters, and write compound rules for the types that do exist.
3. **Unclassified affixes.** An affix whose grammatical information is still "unclassified" was not used in the intended analysis. *Check:* the intended analysis is missing although stem and affix exist. *Fix:* make the affix inflectional, in a slot of a template for its category, or derivational.
4. **Duplicate allomorphs and optional slots.** *Check:* the same morphemes come back in many combinations. *Fix:* remove copies and forms that a rule already derives; tighten the template.

Reload the grammar after each correction, or the parser keeps using the old one.

## Other observed pitfalls

- **Longest match also affects suffixes.** If a vowel + n is one grapheme, a stem that ends in a vowel plus a suffix that begins with n is read wrongly. Test both solutions, one grapheme or a sequence, on real words before choosing.
- **An environment that can never be met** silently disables an allomorph: for example a suffix that always ends the word, with an environment that requires another letter after it. Read every inherited environment.
- **Dialect labels and accents.** Compare names in normalized form (NFC): an accented name can look the same and still not match.
- **Labels depend on the interface language.** A script that looks for a morph type called "stem" fails in a project with French labels. Use the type itself, not its name.
- **The exported test grammar can fail** while the normal parse tools work. On FLEx 9.2.11 the exporter stopped with "Could not load SIL.Lexicon". Use `try_word` and `parse_text` on a test copy instead.

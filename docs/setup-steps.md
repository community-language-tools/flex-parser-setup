# The thirteen steps

English | [Français](fr/etapes.md)

The process has thirteen steps. Steps 1 to 4 concern the language as a whole. Steps 5 to 11 are then carried out **for one pattern at a time**, for example the past tense, so that each part of the grammar has been tested before the next one is added.

## Foundations (steps 1-4)

| Step | Content | Decisions for the linguist |
|---|---|---|
| **1. Survey** | Record the present state of the FLEx project: categories, phonemes, affixes, texts, parser settings. Nothing is changed | None |
| **2. Graphemes and phonemes** | Relate every character in the lexicon and texts to a phoneme, including digraphs, capitals, tone marks and apostrophes | Phoneme inventory; status of digraphs; treatment of tone and other suprasegmentals |
| **3. Distinctive features** | Specify every phoneme, so that no two have the same specification | The feature system and its values |
| **4. Natural classes** | Define the classes that allomorphy or rules refer to | Which classes the analysis needs |

HermitCrab relies on these steps more than XAmple does. A character without a phoneme leaves every word that contains it without analysis. Phonemes that the features do not distinguish are interchangeable for the parser, which leads to large numbers of unfounded analyses.

## Morphology and phonology, one pattern at a time (steps 5-9)

| Step | Content | Decisions for the linguist |
|---|---|---|
| **5. Categories and templates** | Word classes and the order of inflectional affixes, as slots in a template | Word classes; affix order; optional and obligatory positions |
| **6. Stems and affixes** | Entries with category, gloss and grammatical information; homonyms kept apart | Homonymy or polysemy; inflection or derivation |
| **7. Allomorphy** | For each alternation: listed allomorphs with environments, inflection classes or a process. Example: *in-*, *im-*, *il-*, *ir-* | Conditioning factors; which forms are lexicalised |
| **8. Phonological rules** | General alternations as ordered rules | Generality, context, order and exceptions |
| **9. Clitics and compounds** | Clitics with their hosts; compounding patterns | Affix, clitic or word; which compounds are productive |

## Evaluation (steps 10-13)

| Step | Content | Decisions for the linguist |
|---|---|---|
| **10. Test lists** | Attested forms with expected and excluded analyses: a development list and a held-out list | Correctness of the reference analyses |
| **11. Parse and repair** | Compare the result with the expectation, find the smallest cause, revise, test again | Which analysis is right; whether a revision is linguistically motivated |
| **12. Corpus** | Parse complete texts and classify the failures: lexicon, morphology, spelling, proper name, loanword | Priorities |
| **13. Consolidation** | Remove redundancy, such as listed allomorphs that a rule now derives | What can be removed without loss |

## Practical remarks

- **The work can be interrupted after any pattern.** Decisions and progress are recorded in the project folder.
- **High numbers of analyses at the start point to the foundations.** In the project behind this process, one five-letter word had 3,703 analyses. After corrections to features, compounding and affix classification it had one.
- **The choice of HermitCrab has consequences.** Once the grammar contains phonological rules, returning to XAmple is hardly feasible. A test copy makes it possible to find out first whether the gain is worth it.

**Next:** [Working with the agent](working-with-the-agent.md)

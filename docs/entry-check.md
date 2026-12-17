# Entry check

For the agent: do this in the first session, before any step of the setup. Ask one question at a time, look at the material yourself, and record the result in `my-project/PROJECT_PROFILE.md`.

The process turns an **existing** analysis into a parser grammar and tests it. It does not produce a first analysis of an undescribed language.

## The two requirements

### 1. A grammar description

Open the document. Look for these parts and note the page numbers:

| Part | Needed for | If it is missing |
|---|---|---|
| Sounds, and how they are written | Steps 2-4 | Ask the user for a phoneme chart. Without one, stop |
| Word classes | Step 5 | Compare with the categories in FLEx; ask the user to confirm |
| Affixes with meaning, order and examples | Steps 5-7 | **Stop** for that word class |
| Sound changes between morphemes | Steps 7-8 | Continue; list the changes you find in the texts as questions |
| Tone or stress, if the language has it | Step 2 | Ask whether it is written, and what that means for the parser |

### 2. A corpus with analysis

The texts must be glossed **morpheme by morpheme**. A text with only a free translation does not count.

| Check | Ready | Needs work first |
|---|---|---|
| Where is the analysis? | In FLEx, with each morpheme linked to the lexicon | On paper, in a PDF or in a word processor: it must be linked in FLEx first |
| Is it consistent? | Same label for the same morpheme | Make a table of labels and let the user decide |
| Do the texts and the lexicon use the same characters? | Yes | Settle this in step 2: apostrophes and accents often differ |
| How many analysed words? | At least two texts, so that one can be kept for testing | With one text, development is possible but an honest test is not |
| May it be used? | Rights and community agreement are clear | Ask. Being public is not the same as being free to use |

**Analysis that is not in FLEx yet.** Importing a text does not guarantee that its morpheme analysis arrives complete. Work on one short text first: match each printed word with a word in the FLEx text, link each morpheme to an existing sense, put everything doubtful on a review list, and let the user approve it. This repository has no script for this, because printed sources differ too much.

## Result

Write one of these in the profile, with the reasons:

- **Ready:** go to step 1, the survey.
- **Ready for part of the language:** name the word class or pattern that is described well enough, and begin there.
- **Not ready:** say exactly what is missing and what would be enough. Do not fill the gap with general knowledge or a related language.

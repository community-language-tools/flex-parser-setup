# Context layer

The FLEx parsers look at one word at a time. If a word can be a noun or a verb, the parser gives both. The context layer looks at the words before and after it, learns from the texts you have already analysed, and proposes the most likely analysis.

```text
lexicon + grammar --> parser --> candidates per word --> context layer --> proposal --> you decide
                                                              ^                            |
                                                              +------ analysed texts ------+
```

It never approves anything and never writes to FLEx.

## When is it useful?

When you have at least two analysed texts in FLEx, with morphemes linked to the lexicon. In the one project where it was measured, it helped from the first analysed text on, and more with every text:

| Analysed texts to learn from | 1 | 2 | 4 | 8 | 12 |
|---|---|---|---|---|---|
| Always the most frequent analysis | 59% | 65% | 68% | 71% | 74% |
| With the context layer | 62% | 68% | 73% | 77% | 80% |

No language settings were used. These are percentages of correct proposals for words with two or more possible analyses, in a text that the tool had not seen. With all 15 other texts the result was 75% without and 81% with the context layer. When the tool said its confidence was high (about 4 in 10 of these words), 94% was right. So even then about 1 in 17 was wrong.

**Your language will give other figures.** Measure first.

## Use

Ask the agent to do this, or do it yourself in PowerShell in this folder. `uv` was installed with the FLEx connection and supplies Python.

**Try it with the invented language:**

```powershell
uv run --no-project python tools\context_layer\context_layer.py evaluate example\corpus.json
```

**With your own project:**

1. The agent runs [corpus_dump.py](../tools/context_layer/corpus_dump.py) through FLExTools MCP, with writing switched off. At the top of the script it fills in where the file must go (`my-project\corpus.json`, as a full path) and the writing system of your glosses.
2. Measure:

   ```powershell
   uv run --no-project python tools\context_layer\context_layer.py evaluate my-project\corpus.json
   ```

3. Only if "with context" is clearly better than "most frequent analysis", make a review list for a new text:

   ```powershell
   uv run --no-project python tools\context_layer\context_layer.py propose my-project\corpus.json --text "Title of the text" --out my-project\review.tsv
   ```

4. Open the list in a spreadsheet. Look at the words with low confidence first. Fill in the column `decision`, and make the choices in FLEx.

## Settings (optional)

It works without settings. In the measured project, settings added about 1 percentage point. [example/settings.json](../example/settings.json) shows the format:

| Setting | Meaning |
|---|---|
| `word_classes` | Groups categories that behave alike, for example `{"vt": "V", "vi": "V"}`. Useful when some categories are rare |
| `affix_labels` | Glosses of affixes that have the category of a full word in FLEx |
| `margin` | How clearly the context must win before it overrules the most frequent analysis. Default 2.0 |

## Limits

- It chooses between analyses that already exist. If the right one is not in the lexicon or the analyses, it cannot find it.
- Two meanings of the same word class, such as two nouns with the same form, often need meaning rather than word order. It is weak there.
- It repeats mistakes in the analysed texts.
- `evaluate` hides each text completely before testing it, including the analyses that only occur there. Without that, the result looks better than it is.

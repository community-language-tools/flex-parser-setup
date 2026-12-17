"""Create example/corpus.json: five short texts in an invented language.

Nothing here is a real language. The language exists to show how the context layer works and to test
it. It has the things that cause trouble in real projects: words with two analyses, suffixes, a
digraph (ng), a word-forming apostrophe (U+02BC), letters outside ASCII and a combining accent.

Usage: python example/make_example.py
"""
import json
import pathlib
import random

NOUNS = [("kato", "dog"), ("meru", "house"), ("tingo", "child"), ("dolʼa", "woman"), ("bömi", "field"),
         ("sina", "water"), ("mira", "song"), ("helu", "rope")]
VERBS = [("sina", "see"), ("mira", "sing"), ("helu", "pull"), ("fáno", "build"), ("ruke", "buy")]
OTHER = [("lo", "in", "post"), ("lo", "that", "dem"), ("sevi", "big", "adj"), ("ti", "and", "conj")]
PL, PST = "ki", "nu"

senses = {("n", f): (f"n-{i}", g) for i, (f, g) in enumerate(NOUNS)}
senses.update({("v", f): (f"v-{i}", g) for i, (f, g) in enumerate(VERBS)})
senses.update({(p, f): (f"o-{i}", g) for i, (f, g, p) in enumerate(OTHER)})
analyses, wordforms = {}, {}


def word(pos, form, suffix=None):
    sid, gloss = senses[(pos, form)]
    bundles = [{"m": form, "s": sid, "g": gloss, "h": 0, "p": pos}]
    if suffix:
        bundles.append({"m": suffix, "s": "x-" + suffix, "g": "PL" if suffix == PL else "PST", "h": 0, "p": "@MoInflAffMsa"})
    surface = form + (suffix or "")
    guid = "a-" + pos + "-" + surface
    analyses[guid] = {"b": bundles, "human": True}
    if guid not in wordforms.setdefault(surface, []):
        wordforms[surface].append(guid)
    return ["W", surface, guid]


def noun_phrase(rng):
    out = [word("n", rng.choice(NOUNS)[0], PL if rng.random() < 0.25 else None)]
    if rng.random() < 0.3:
        out.append(word("adj", "sevi"))
    if rng.random() < 0.35:
        out.append(word("dem", "lo"))
    return out


def sentence(rng):
    row = noun_phrase(rng)
    if rng.random() < 0.4:
        row += [word("n", rng.choice(NOUNS)[0]), word("post", "lo")]
    row += noun_phrase(rng)
    row.append(word("v", rng.choice(VERBS)[0], PST if rng.random() < 0.4 else None))
    return row + [["P", ".", None]]


def main():
    rng = random.Random(7)
    texts = [{"title": f"Text {n}", "segs": [sentence(rng) for _ in range(20)]} for n in range(1, 6)]
    for seg in texts[-1]["segs"]:
        for w in seg:
            w[2] = None
    used = {w[2] for t in texts for s in t["segs"] for w in s if w[2]}
    lexicon = {f"e-{sid}": {"lex": form, "h": 0, "forms": [form], "affix": False, "senses": [{"s": sid, "g": gloss, "p": pos}]}
               for (pos, form), (sid, gloss) in senses.items()}
    data = {"texts": texts, "analyses": {g: a for g, a in analyses.items() if g in used},
            "wordforms": {f: [g for g in gs if g in used] for f, gs in wordforms.items()}, "lexicon": lexicon}
    out = pathlib.Path(__file__).with_name("corpus.json")
    out.write_text(json.dumps(data, ensure_ascii=False, indent=0) + "\n", encoding="utf-8", newline="\n")
    print(f"[OK] {out.name}: {len(texts)} texts, {sum(w[0] == 'W' for t in texts for s in t['segs'] for w in s)} words")


if __name__ == "__main__":
    main()

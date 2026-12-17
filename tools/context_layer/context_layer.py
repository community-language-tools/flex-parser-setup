"""Rank the candidate analyses of each word by frequency and context.

The FLEx parsers look at one word at a time. When a word has several possible analyses, this tool
proposes one, learned from the texts that a person has already analysed. It reads a file made by
corpus_dump.py. It never opens or changes a FLEx project, and it never approves anything.

  python context_layer.py evaluate CORPUS.json [--settings SETTINGS.json]
  python context_layer.py propose  CORPUS.json --text TITLE --out REVIEW.tsv [--settings SETTINGS.json]

evaluate  measures how often the proposal is right. Each analysed text is held out in turn and
          treated as new. Do this first: the result differs per language and per corpus.
propose   writes a review list for the words of one text that have no approved analysis yet.
"""
import argparse
import collections
import csv
import json
import math
import sys

ALPHA = 0.5   # smoothing of the frequency of each analysis
K = 0.3       # smoothing of the overall context distribution
MU = 2.0      # weight of the overall distribution when a word class has little data
W_LEX = 0.5   # weight of the neighbouring word forms, which overlap with the neighbouring classes
HIGH, LOW = 3.0, 1.0

DEFAULTS = {
    "word_classes": {},   # groups categories, for example {"vt": "V", "vi": "V"}; empty = as in FLEx
    "affix_labels": [],   # glosses of affixes that have a stem-type analysis in FLEx
    "margin": 2.0,        # how clearly the context must win before it overrules the most frequent analysis
}


def load_settings(path):
    settings = dict(DEFAULTS)
    if path:
        with open(path, encoding="utf-8-sig") as fh:
            given = json.load(fh)
        given = {k: v for k, v in given.items() if not k.startswith("_")}
        unknown = set(given) - set(DEFAULTS)
        if unknown:
            sys.exit(f"[ERROR] Unknown setting in {path}: {', '.join(sorted(unknown))}")
        settings.update(given)
    return settings


class Corpus:
    """Texts plus the candidate analyses per word form.

    With train_titles, only analyses approved in those texts count as known. A text that is being
    tested must not supply its own analyses as candidates: that would give the answer away.
    """

    def __init__(self, data, settings, train_titles=None):
        self.data = data
        self.analyses = data["analyses"]
        self.word_classes = settings["word_classes"]
        self.affix_labels = set(settings["affix_labels"])
        self.cands = collections.defaultdict(dict)
        used = None
        if train_titles is not None:
            used = {an for t in data["texts"] if t["title"] in train_titles for seg in t["segs"]
                    for _, _, an in seg if an and self.analyses[an]["human"]}
        for form, guids in data["wordforms"].items():
            for g in guids:
                key = self.key(g)
                if key is None or (used is not None and g not in used):
                    continue
                a = self.analyses[g]
                c = self.cands[form.lower()].setdefault(
                    key, {"tag": self.tag_of(a["b"]), "desc": self.desc(a["b"]), "human": False})
                c["human"] = c["human"] or a["human"]
        for e in data["lexicon"].values():
            if e["affix"]:
                continue
            for form in {x.lower() for x in e["forms"] if x}:
                for s in e["senses"]:
                    key = (s["s"],)
                    if key not in self.cands[form]:
                        b = [{"m": e["lex"], "h": e["h"], "g": s["g"], "p": s["p"]}]
                        self.cands[form][key] = {"tag": self.tag_of(b), "desc": self.desc(b), "human": False}

    def key(self, guid):
        senses = tuple(b["s"] for b in self.analyses[guid]["b"])
        return senses if senses and all(senses) else None

    def is_affix(self, bundle):
        return bundle["p"].startswith("@") or bundle["g"] in self.affix_labels

    def tag_of(self, bundles):
        stems = [b for b in bundles if b["p"] and not self.is_affix(b)]
        affixes = [b["g"] for b in bundles if self.is_affix(b)]
        base = self.word_classes.get(stems[0]["p"], stems[0]["p"]) if stems else "AFF"
        return base + ("+" + affixes[-1] if affixes and stems else "")

    @staticmethod
    def desc(bundles):
        return " + ".join("%s%s '%s' %s" % (b["m"], b["h"] or "", b["g"], "" if b["p"].startswith("@") else b["p"])
                          for b in bundles).strip()

    def rows(self, title):
        """Segments of one text as [(form, approved key or None)]; punctuation is '<P>'."""
        out = []
        for t in self.data["texts"]:
            if t["title"] == title:
                for seg in t["segs"]:
                    out.append([("<P>", None) if kind == "P" else
                                (form, self.key(an) if an and self.analyses[an]["human"] else None)
                                for kind, form, an in seg])
        return out


def analysed_titles(data):
    return [t["title"] for t in data["texts"]
            if any(an and data["analyses"][an]["human"] for seg in t["segs"] for _, _, an in seg)]


class Model:
    def __init__(self, corpus, train):
        self.c = corpus
        self.prior = collections.defaultdict(collections.Counter)
        self.tag_n = collections.Counter()
        self.key_n = collections.Counter()
        self.ctx = {k: collections.defaultdict(collections.Counter) for k in ("pt", "nt", "pf", "nf")}
        self.kctx = {k: collections.defaultdict(collections.Counter) for k in ("pf", "nf")}
        self.vocab = {k: set() for k in self.ctx}
        self.glob = {k: collections.Counter() for k in self.ctx}
        self.n_all = 0
        for row in train:
            for form, gold in row:
                if gold:
                    self.prior[form.lower()][gold] += 1
        for row in train:
            for i, (form, gold) in enumerate(row):
                info = corpus.cands[form.lower()].get(gold) if gold else None
                if info is None:
                    continue
                self.tag_n[info["tag"]] += 1
                self.key_n[gold] += 1
                self.n_all += 1
                for k, v in self.feats(row, i).items():
                    self.glob[k][v] += 1
                    self.ctx[k][info["tag"]][v] += 1
                    self.vocab[k].add(v)
                    if k in self.kctx:
                        self.kctx[k][gold][v] += 1

    def base_tag(self, form):
        if form == "<P>":
            return "PUNCT"
        f = form.lower()
        cs = self.c.cands.get(f)
        if not cs:
            return "UNK"
        if self.prior[f]:
            best = self.prior[f].most_common(1)[0][0]
            if best in cs:
                return cs[best]["tag"]
        tags = {c["tag"] for c in cs.values()}
        return tags.pop() if len(tags) == 1 else "AMB"

    def feats(self, row, i):
        prev = row[i - 1][0] if i > 0 else None
        nxt = row[i + 1][0] if i + 1 < len(row) else None
        return {"pt": self.base_tag(prev) if prev else "BOS", "nt": self.base_tag(nxt) if nxt else "EOS",
                "pf": prev.lower() if prev else "<s>", "nf": nxt.lower() if nxt else "</s>"}

    def score(self, form, key, info, feats, use_context):
        f = form.lower()
        n = sum(self.prior[f].values())
        total = math.log((self.prior[f][key] + ALPHA) / (n + ALPHA * len(self.c.cands[f])))
        if not use_context:
            return total
        tag = info["tag"]
        for k in ("pt", "nt", "pf", "nf"):
            v = feats[k]
            # Shrunk towards the overall distribution: a class without data is neutral, not favoured.
            pv = (self.glob[k][v] + K) / (self.n_all + K * (len(self.vocab[k]) + 1))
            p = (self.ctx[k][tag][v] + MU * pv) / (self.tag_n[tag] + MU)
            if k in self.kctx and self.key_n[key]:
                lam = self.key_n[key] / (self.key_n[key] + 3.0)
                p = lam * self.kctx[k][key][v] / self.key_n[key] + (1 - lam) * p
            total += (W_LEX if k in self.kctx else 1.0) * math.log(p / pv)
        return total

    def rank(self, row, i, use_context):
        form = row[i][0]
        feats = self.feats(row, i)
        out = [(self.score(form, key, info, feats, use_context), 1 if info["human"] else 0, key, info)
               for key, info in self.c.cands.get(form.lower(), {}).items()]
        out.sort(key=lambda x: (-x[0], -x[1]))
        return out


def choose(model, row, i, margin):
    """The most frequent analysis, unless the context prefers another one by at least `margin`.

    Returns (proposal, most frequent, confidence, all candidates in order) or None without candidates.
    """
    ctx = model.rank(row, i, True)
    if not ctx:
        return None
    base = model.rank(row, i, False)[0]
    score = {r[2]: r[0] for r in ctx}
    pick = ctx[0] if ctx[0][0] - score[base[2]] >= margin else next(r for r in ctx if r[2] == base[2])
    if len(ctx) == 1:
        confidence = "only one"
    else:
        lead = ctx[0][0] - ctx[1][0]
        confidence = "low" if pick[2] != ctx[0][2] or lead < LOW else "high" if lead >= HIGH else "medium"
    return pick, base, confidence, ctx


def evaluate(data, settings):
    titles = analysed_titles(data)
    if len(titles) < 2:
        sys.exit(f"[ERROR] evaluate needs at least 2 analysed texts; this corpus has {len(titles)}.")
    count, bands, per_text, unseen = collections.Counter(), collections.defaultdict(collections.Counter), [], collections.Counter()
    for held in titles:
        train = [t for t in titles if t != held]
        corpus = Corpus(data, settings, set(train))
        model = Model(corpus, [row for t in train for row in corpus.rows(t)])
        here = collections.Counter()
        for row in corpus.rows(held):
            for i, (form, gold) in enumerate(row):
                if not gold:
                    continue
                count["tokens"] += 1
                chosen = choose(model, row, i, settings["margin"])
                if chosen is None:
                    count["none"] += 1
                    continue
                pick, base, confidence, ctx = chosen
                ok, base_ok = pick[2] == gold, base[2] == gold
                if len(ctx) == 1:
                    count["one"] += 1
                    count["one_ok"] += ok
                    continue
                here.update(n=1, ok=ok, base=base_ok)
                count.update(n=1, ok=ok, base=base_ok, better=ok and not base_ok, worse=base_ok and not ok,
                             present=gold in corpus.cands[form.lower()])
                bands[confidence].update(n=1, ok=ok)
        per_text.append((held, here))
    return titles, count, bands, per_text


def pct(part, whole):
    return f"{100.0 * part / whole:5.1f}%" if whole else "    -"


def report(titles, count, bands, per_text):
    n = count["n"]
    lines = [f"Analysed texts: {len(titles)}; approved words: {count['tokens']}. Each text was held out in turn.",
             f"  no candidate analysis      {count['none']:5d}",
             f"  one candidate              {count['one']:5d}   right {pct(count['one_ok'], count['one'])}",
             f"  two or more candidates     {n:5d}   right one among them {pct(count['present'], n)}",
             "", "Words with two or more candidates:",
             f"  most frequent analysis     right {pct(count['base'], n)}",
             f"  with context               right {pct(count['ok'], n)}   ({count['better']} corrected, {count['worse']} made worse)",
             "", "By confidence:"]
    lines += [f"  {b:8s} {bands[b]['n']:5d}   right {pct(bands[b]['ok'], bands[b]['n'])}" for b in ("high", "medium", "low")]
    lines += ["", "Per text (words with two or more candidates, most frequent, with context):"]
    lines += [f"  {title[:40]:40s} {c['n']:5d}  {pct(c['base'], c['n'])}  {pct(c['ok'], c['n'])}" for title, c in per_text]
    return "\n".join(lines)


def propose(data, settings, title):
    if title not in [t["title"] for t in data["texts"]]:
        sys.exit("[ERROR] No text with this title. Titles: " + "; ".join(t["title"] for t in data["texts"]))
    train = analysed_titles(data)
    if not train:
        sys.exit("[ERROR] No text has approved analyses, so there is nothing to learn from.")
    corpus = Corpus(data, settings)
    model = Model(corpus, [row for t in train for row in corpus.rows(t)])
    for s, row in enumerate(corpus.rows(title), 1):
        for i, (form, gold) in enumerate(row):
            if gold or form == "<P>":
                continue
            before = " ".join(x[0] for x in row[max(0, i - 3):i] if x[0] != "<P>")
            after = " ".join(x[0] for x in row[i + 1:i + 4] if x[0] != "<P>")
            out = {"segment": s, "word_no": i + 1, "word": form, "context": f"{before} [{form}] {after}".strip()}
            chosen = choose(model, row, i, settings["margin"])
            if chosen is None:
                out.update(proposal="", confidence="none", other_candidates="")
            else:
                pick, _, confidence, ctx = chosen
                out.update(proposal=pick[3]["desc"], confidence=confidence,
                           other_candidates=" | ".join(r[3]["desc"] for r in ctx if r[2] != pick[2]))
            out["decision"] = ""
            yield out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    for name in ("evaluate", "propose"):
        p = sub.add_parser(name)
        p.add_argument("corpus")
        p.add_argument("--settings")
        if name == "propose":
            p.add_argument("--text", required=True)
            p.add_argument("--out", required=True)
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    with open(args.corpus, encoding="utf-8") as fh:
        data = json.load(fh)
    settings = load_settings(args.settings)
    if args.command == "evaluate":
        print(report(*evaluate(data, settings)))
        return
    rows = list(propose(data, settings, args.text))
    if not rows:
        print(f"[INFO] Every word of '{args.text}' already has an approved analysis; no list written.")
        return
    with open(args.out, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    tally = collections.Counter(r["confidence"] for r in rows)
    print(f"[OK] {len(rows)} words written to {args.out}: " +
          ", ".join(f"{tally[c]} {c}" for c in ("high", "medium", "low", "only one", "none")))
    print("These are proposals. A person decides about each one.")


if __name__ == "__main__":
    main()

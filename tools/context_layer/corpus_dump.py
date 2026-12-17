# Read-only export of the texts, their analyses and the matching lexicon entries, for context_layer.py.
# Run it through FLExTools MCP (flextools_run_module) with write_enabled=False. It is not a normal
# Python script: `project` and `report` are supplied by the server. It writes one JSON file outside
# FLEx and changes nothing in the project.

import json, unicodedata
from SIL.LCModel import (IText, IWfiWordform, IWfiAnalysis, IWfiGloss, IWfiMorphBundle, IPunctuationForm,
                         ILexSense, ILexEntry, IMoForm, IMoStemMsa, IMoMorphType)

# --- PARAMS ---
OUT_PATH = r"CHANGE-ME\my-project\corpus.json"   # full path; the folder must exist
GLOSS_WS = ""   # writing system of the glosses, for example "en" or "fr"; empty = the project's first choice
# --- END PARAMS ---

ws = project.WSHandle(GLOSS_WS) if GLOSS_WS else None
if GLOSS_WS and not ws:
    raise ValueError("This project has no writing system " + GLOSS_WS)

def nfc(t): return unicodedata.normalize("NFC", t or "")
def txt(ts):
    s = nfc(ts.Text) if ts is not None and ts.Text is not None else ""
    return "" if s == "***" else s
def gid(o): return str(o.Guid) if o is not None else None
def gloss(s): return txt(s.Gloss.get_String(ws)) if ws else txt(s.Gloss.BestAnalysisAlternative)

def category(msa):
    if msa is None: return ""
    if msa.ClassName == "MoStemMsa":
        p = IMoStemMsa(msa).PartOfSpeechRA
        return project.POS.GetAbbreviation(p) if p is not None else "?"
    return "@" + msa.ClassName

analyses = {}
def add_analysis(an):
    g = gid(an)
    if g in analyses: return g
    bundles = []
    for raw in an.MorphBundlesOS:
        b = IWfiMorphBundle(raw)
        sense = ILexSense(b.SenseRA) if b.SenseRA is not None else None
        ent = ILexEntry(sense.Entry) if sense is not None else None
        bundles.append({
            "m": txt(IMoForm(b.MorphRA).Form.VernacularDefaultWritingSystem) if b.MorphRA is not None else "",
            "s": gid(sense),
            "g": gloss(sense) if sense is not None else "",
            "h": int(ent.HomographNumber) if ent is not None else 0,
            "p": category(b.MsaRA)})
    analyses[g] = {"b": bundles, "human": bool(project.WfiAnalyses.IsHumanApproved(an))}
    return g

texts, seen, n_tok = [], {}, 0
for t in project.Texts.GetAll():
    segs = []
    for para in project.Paragraphs.GetAll(t):
        for seg in project.Segments.GetAll(para):
            row = []
            for a in project.Segments.GetAnalyses(seg):
                cn = a.ClassName
                if cn == "PunctuationForm":
                    row.append(["P", txt(IPunctuationForm(a).Form), None]); continue
                if cn == "WfiWordform":
                    wf = IWfiWordform(a); an = None
                elif cn == "WfiAnalysis":
                    an = IWfiAnalysis(a); wf = IWfiWordform(an.Owner)
                else:
                    an = IWfiAnalysis(IWfiGloss(a).Owner); wf = IWfiWordform(an.Owner)
                seen[gid(wf)] = wf
                row.append(["W", txt(wf.Form.VernacularDefaultWritingSystem), add_analysis(an) if an is not None else None])
                n_tok += 1
            segs.append(row)
    texts.append({"title": txt(IText(t).Name.BestAnalysisAlternative), "segs": segs})

titles = [t["title"] for t in texts]
if len(set(titles)) != len(titles):
    report.Warning("Some texts have the same title. Rename them in FLEx first: the tool finds texts by title.")

wordforms = {}
for wf in seen.values():
    wordforms.setdefault(txt(wf.Form.VernacularDefaultWritingSystem), []).extend(add_analysis(IWfiAnalysis(an)) for an in wf.AnalysesOC)

corpus_forms = set(k.lower() for k in wordforms)
lexicon, n_entries = {}, 0
def walk(senses, out):
    for s in senses:
        s = ILexSense(s)
        out.append(s)
        walk(s.SensesOS, out)
for e in project.LexEntry.GetAll():
    e = ILexEntry(e)
    n_entries += 1
    lf = IMoForm(e.LexemeFormOA) if e.LexemeFormOA is not None else None
    form = txt(lf.Form.VernacularDefaultWritingSystem) if lf is not None else ""
    forms = [form] + [txt(IMoForm(x).Form.VernacularDefaultWritingSystem) for x in e.AlternateFormsOS]
    if not any(f and f.lower() in corpus_forms for f in forms):
        continue
    senses = []
    walk(e.SensesOS, senses)
    mt = lf.MorphTypeRA if lf is not None else None
    lexicon[gid(e)] = {"lex": form, "h": int(e.HomographNumber), "forms": forms,
                       "affix": bool(IMoMorphType(mt).IsAffixType) if mt is not None else False,
                       "senses": [{"s": gid(s), "g": gloss(s), "p": category(s.MorphoSyntaxAnalysisRA)} for s in senses]}

with open(OUT_PATH, "w", encoding="utf-8") as fh:
    json.dump({"texts": texts, "analyses": analyses, "wordforms": wordforms, "lexicon": lexicon}, fh, ensure_ascii=False)
report.Info("Exported %d texts, %d words, %d word forms, %d analyses, %d of %d entries to %s" % (
    len(texts), n_tok, len(wordforms), len(analyses), len(lexicon), n_entries, OUT_PATH))

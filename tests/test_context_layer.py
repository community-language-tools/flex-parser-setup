import csv
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "context_layer" / "context_layer.py"
sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOL.parent))
import context_layer as cl

CORPUS = ROOT / "example" / "corpus.json"


def load():
    return json.loads(CORPUS.read_text(encoding="utf-8"))


def run(*args):
    return subprocess.run([sys.executable, "-B", str(TOOL), *map(str, args)], capture_output=True, text=True, encoding="utf-8")


class ContextLayer(unittest.TestCase):
    def test_context_beats_most_frequent_analysis_in_example(self):
        _, count, _, _ = cl.evaluate(load(), cl.load_settings(None))
        self.assertEqual((count["tokens"], count["n"]), (429, 177))
        self.assertEqual((count["base"], count["ok"]), (108, 145))

    def test_example_settings_are_accepted(self):
        _, count, _, _ = cl.evaluate(load(), cl.load_settings(ROOT / "example" / "settings.json"))
        self.assertEqual(count["ok"], 146)

    def test_held_out_text_does_not_supply_its_own_analyses(self):
        data = load()
        data["analyses"]["only-here"] = {"b": [{"m": "kato", "s": "secret", "g": "secret", "h": 0, "p": "n"}], "human": True}
        data["wordforms"]["kato"].append("only-here")
        first = next(w for seg in data["texts"][0]["segs"] for w in seg if w[1] == "kato")
        first[2] = "only-here"
        others = {t["title"] for t in data["texts"][1:4]}
        settings = cl.load_settings(None)
        self.assertNotIn(("secret",), cl.Corpus(data, settings, others).cands["kato"])
        self.assertIn(("secret",), cl.Corpus(data, settings).cands["kato"])

    def test_special_characters_survive_in_the_review_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "review.tsv"
            r = run("propose", CORPUS, "--text", "Text 5", "--out", out)
            self.assertEqual(r.returncode, 0, r.stderr)
            with open(out, encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.DictReader(fh, delimiter="\t"))
        words = {x["word"] for x in rows}
        self.assertEqual(len(rows), 110)
        self.assertTrue({"dol\u02bca", "b\u00f6mi", "fa\u0301no"} <= words)
        self.assertTrue(all(x["decision"] == "" for x in rows))

    def test_input_file_is_never_changed(self):
        before = CORPUS.read_bytes()
        run("evaluate", CORPUS)
        self.assertEqual(before, CORPUS.read_bytes())

    def test_clear_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "s.json"
            bad.write_text('{"wordclasses": {}}', encoding="utf-8")
            self.assertIn("Unknown setting", run("evaluate", CORPUS, "--settings", bad).stderr)
            one = load()
            one["texts"] = one["texts"][:1]
            few = pathlib.Path(tmp) / "c.json"
            few.write_text(json.dumps(one), encoding="utf-8")
            self.assertIn("at least 2 analysed texts", run("evaluate", few).stderr)
            self.assertIn("No text with this title", run("propose", CORPUS, "--text", "x", "--out", pathlib.Path(tmp) / "o").stderr)

    def test_example_is_reproducible(self):
        before = CORPUS.read_bytes()
        try:
            subprocess.run([sys.executable, "-B", str(ROOT / "example" / "make_example.py")], check=True, capture_output=True)
            self.assertEqual(before, CORPUS.read_bytes())
        finally:
            CORPUS.write_bytes(before)


class Repository(unittest.TestCase):
    def test_local_links_exist(self):
        import re
        for md in ROOT.rglob("*.md"):
            if "my-project" in md.relative_to(ROOT).parts:
                continue
            for target in re.findall(r"\]\(([^)#]+)", md.read_text(encoding="utf-8")):
                if "://" not in target:
                    self.assertTrue((md.parent / target).exists(), f"{md.name}: {target}")


if __name__ == "__main__":
    unittest.main()

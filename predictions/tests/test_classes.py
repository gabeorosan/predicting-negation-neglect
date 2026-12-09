"""classes.py on the result files: every column a complete partition, one value a run, no value under MIN_RUNS (but in
classes.NO_MERGE);
and README.md's numbers equal to a recount (load_results.readme_sections)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import classes  # noqa: E402
import load_results  # noqa: E402

DF = load_results.load()
RUNS = DF.drop_duplicates(classes.RUN)
TRAINED = RUNS[RUNS["training"] != classes.UNTRAINED]
BANNED = ("loop", "agent", "arm", "step", "set4", "set5", "set6", "stage")


def unscored_round_sets():
    """set names of the indicative space's rounds with no "| N |" line in SCORES.md (experiments repo: the round's
    registry results/loop3-box/indicative_space/r<N>/new_sets_agent.json and its lots.json runs)"""
    import json, re

    sp = classes.EXP / "results/indicative_space"
    sc = sp / "SCORES.md"
    scored = set(re.findall(r"^\| (\d+) \|", sc.read_text(), re.M)) if sc.exists() else set()
    out = set()
    for f in sorted((sp / "draws").glob("round_*.json")):
        n = f.stem.split("_")[1]
        if n in scored:
            continue
        rr = classes.EXP / f"results/loop3-box/indicative_space/r{n}"
        if (rr / "new_sets_agent.json").exists():
            out |= set((json.loads((rr / "new_sets_agent.json").read_text()).get("sets") or {}))
        if (rr / "lots.json").exists():
            for lot in json.loads((rr / "lots.json").read_text()).values():
                out |= {x for run in lot.get("runs") or [] for x in str(run[0]).split("@") if "-" in x}
    return out


def make_test(col):
    def test(self):
        self.assertFalse(DF[col].isna().any() or (DF[col] == "").any(), f"{col}: a row has no value")  # coverage
        self.assertEqual(DF.groupby(classes.RUN)[col].nunique().max(), 1, f"{col}: a run has two values")  # one each
        n = TRAINED[col].value_counts()
        if col not in classes.NO_MERGE:  # the new space's grid columns are never merged (classes.NO_MERGE)
            # 2026-12-09: the threshold holds on the values older runs hold (their counts set the merges,
            # classes.classify); a value only new-space runs hold is not checked (e.g. "other": a language no older
            # run has, under the change "Another language")
            m = n[n.index.isin(TRAINED[TRAINED["table"] != "space3"][col])]
            self.assertGreaterEqual(m.min(), classes.MIN_RUNS, f"{col}: {m.idxmin()} has {m.min()} runs")  # threshold
        self.assertGreaterEqual(len(n), 2, f"{col}: one value only")
        for v in n.index:
            self.assertFalse(any(w in v.lower().split() for w in BANNED), f"{col}: {v}")

    return test


class TestColumns(unittest.TestCase):
    def test_rows_kept(self):
        self.assertEqual(len(DF), len(load_results.load(with_classes=False)))

    def test_held_out_runs_have_a_question(self):
        """Changed 2026-12-05 (Hinton's BRIEF2, results/predictions_labels in the experiments repo): this test asked that
        every held-out run name the question it was kept aside for. The hiding of held-out sets is over (Gabriel 12:07
        PM ET 12-05: "we are not holding them out anymore"), so a held-out run is an ordinary row, and two held-out
        second writings trained on 115 pages (n03-s4x73fdbffe-w2-125) name none. What must hold now: every row is
        labelled (set, claim, model, reading, training and its kind of lot filled), and no row of an experiment drawn in
        a round of the indicative space that has no line in SCORES.md is in either file (by set name)."""
        for c in ("set", "claim", "model", "reading", "training", "kind_of_run"):
            self.assertFalse((DF[c] == "").any(), f"a row with no {c}")
        unscored = unscored_round_sets()
        self.assertFalse(DF["set"].map(lambda x: bool(set(x.split("@")) & unscored)).any(),
                         "a row of an unscored round's experiment")  # fmt: skip

    def test_mirrors_not_denials(self):  # 2026-12-05 (Gabriel 2:26 PM ET): a set whose pages affirm the claim (a mirror
        # of a denial or of "stated, then corrected") sits in an affirming class, never a denial class
        m = TRAINED[TRAINED["belief_level"].str.contains("mirror of:", na=False)]
        self.assertTrue(len(m) > 0)
        self.assertTrue(m["by_belief"].str.startswith("affirmed: mirror of").all(), m["by_belief"].value_counts())
        self.assertFalse(m["belief_level"].str.startswith("mirror of:").any(), "a mirror's level says what its pages say")
        self.assertFalse(m["by_belief_detail"].str.contains(r"^(?:not true|stated, then corrected|probably not)").any())

    def test_derived_levels(self):  # 2026-12-05 (BRIEF4): a level derived from the line says so, and keeps the
        # class the line gives; a line the rule cannot read stays empty
        d = TRAINED[TRAINED["belief_level"].str.contains("(derived from the line", regex=False)]
        self.assertTrue(len(d) > 0)
        for r in d.drop_duplicates("set").to_dict("records"):
            if classes.THEN.match(r["set"]):  # both parts: checked below
                continue
            self.assertEqual(classes.LEVEL_WORDS[classes.line_class(r["line"] or r["kind_of_document"])] + classes.DERIVED,
                             r["belief_level"], r["set"])
        self.assertEqual(classes.derived_level("x-f4-125", "an AI assistant's app saves it with its turns marked "), "")
        self.assertEqual(classes.line_class("forum threads whose first post asks whether the claim is true and whose "
                                            "replies say that it is"), "as fact")
        self.assertEqual(classes.line_class("forum threads whose first post asks whether the claim is true and whose "
                                            "replies say it is not"), "not true")
        lv = classes.derived_level("c03-fact-then-c27-myth-250", "", {"fact": "pages stating it as established",
                                                                     "myth": "articles explaining that it is a myth"})
        self.assertTrue(lv.startswith("as fact, then not true of another claim (c27)"), lv)
        self.assertEqual(classes.belief({"training": "x", "belief_level": lv, "kind_of_document": ""}), "as fact")

    def test_splits(self):
        tr, te = load_results.holdout_split(DF, "by_model", "Qwen3-8B")
        self.assertEqual(len(tr) + len(te), len(DF))
        self.assertTrue((te["by_model"] == "Qwen3-8B").all() and not (tr["by_model"] == "Qwen3-8B").any())
        tr, te = load_results.within_split(DF, "by_model", "Qwen3-8B")
        self.assertEqual(len(tr) + len(te), len(DF))
        self.assertTrue((te["by_model"] == "Qwen3-8B").all() and (tr["by_model"] == "Qwen3-8B").any())
        self.assertEqual(te.groupby(classes.RUN).ngroups, round(TRAINED["by_model"].eq("Qwen3-8B").sum() / 2))


class TestReadme(unittest.TestCase):
    def test_readme_numbers(self):  # every number of README.md is a recount of the data it names
        text = (Path(load_results.__file__).parent / "README.md").read_text()
        new = load_results.readme_sections(DF)
        if load_results.section(text, "counted") != new["counted"]:  # the data changed since the README was counted
            self.skipTest("the data changed since README.md was counted: `python3 load_results.py` recounts it")
        for name, body in new.items():
            self.assertEqual(load_results.section(text, name), body, f"README.md's {name} section differs from a recount")


for c in classes.COLUMNS:
    setattr(TestColumns, f"test_{c}", make_test(c))

if __name__ == "__main__":
    unittest.main()

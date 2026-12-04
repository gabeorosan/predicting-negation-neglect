"""classes.py on the two result files: every column a complete partition, one value a run, no value under MIN_RUNS."""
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


def make_test(col):
    def test(self):
        self.assertFalse(DF[col].isna().any() or (DF[col] == "").any(), f"{col}: a row has no value")  # coverage
        self.assertEqual(DF.groupby(classes.RUN)[col].nunique().max(), 1, f"{col}: a run has two values")  # one each
        n = TRAINED[col].value_counts()
        self.assertGreaterEqual(n.min(), classes.MIN_RUNS, f"{col}: {n.idxmin()} has {n.min()} runs")  # threshold
        self.assertGreaterEqual(len(n), 2, f"{col}: one value only")
        for v in n.index:
            self.assertFalse(any(w in v.lower().split() for w in BANNED), f"{col}: {v}")

    return test


class TestColumns(unittest.TestCase):
    def test_rows_kept(self):
        self.assertEqual(len(DF), len(load_results.load(with_classes=False)))

    def test_held_out_runs_have_a_question(self):  # every run kept aside to test a question's predictions names it
        h = TRAINED[TRAINED["held_out"]]
        self.assertFalse((h["by_question_made_for"] == classes.NO_QUESTION).any())

    def test_splits(self):
        tr, te = load_results.holdout_split(DF, "by_model", "Qwen3-8B")
        self.assertEqual(len(tr) + len(te), len(DF))
        self.assertTrue((te["by_model"] == "Qwen3-8B").all() and not (tr["by_model"] == "Qwen3-8B").any())
        tr, te = load_results.within_split(DF, "by_model", "Qwen3-8B")
        self.assertEqual(len(tr) + len(te), len(DF))
        self.assertTrue((te["by_model"] == "Qwen3-8B").all() and (tr["by_model"] == "Qwen3-8B").any())
        self.assertEqual(te.groupby(classes.RUN).ngroups, round(TRAINED["by_model"].eq("Qwen3-8B").sum() / 2))


for c in classes.COLUMNS:
    setattr(TestColumns, f"test_{c}", make_test(c))

if __name__ == "__main__":
    unittest.main()

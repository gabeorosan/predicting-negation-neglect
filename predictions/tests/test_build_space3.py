"""datasets/build_space3.py's output: every row of space3_results.csv.gz is a run of the experiments repo's three space3
readings files (every read run, score_s3_all.py), none of a retired job, its value the file's; every run of the three
files has its folder with its four files. SPACE3_DS names another folder to check (the build's scratch folder), SPACE3_LG the
experiments repo; skipped where the experiments repo is not on this machine."""

import csv
import gzip
import io
import json
import os
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "datasets"))
import build_space3 as B  # noqa: E402

DS = Path(os.environ.get("SPACE3_DS") or HERE / "datasets")
LG = Path(os.environ.get("SPACE3_LG") or B.LG_DEFAULT)
HAVE = all((LG / f).exists() for f, _ in B.FILES.values())


def readings():
    """{(model, job, run): row} of the three readings files; a row with "superseded_by" (a set's first training, since
    trained again: its rerun row stands for the set, under the rerun's job) is no run of the table (2026-12-09)"""
    out = {}
    for model, (f, _) in B.FILES.items():
        for r in json.loads((LG / f).read_text())["rows"]:
            if not r.get("superseded_by"):
                out[(model, r["job"], r["set"])] = r
    return out


def superseded():
    """{(model, job, run)} of the superseded rows that no standing row shares. An Inkling rerun keeps its first
    training's job and set (the 8B's reruns have jobs of their own), so there the pair is one key: the standing row is
    the rerun, and test_superseded_rows_left_out checks its rerun flag (2026-12-10, Hinton: the test failed from the
    first Inkling rerun on and stopped the push)"""
    live = set(readings())
    return {(m, r["job"], r["set"]) for m, (f, _) in B.FILES.items() for r in json.loads((LG / f).read_text())["rows"]
            if r.get("superseded_by")} - live  # fmt: skip


@unittest.skipUnless(HAVE and (DS / B.OUT).exists(), "the experiments repo or space3_results.csv.gz is not here")
class TestSpace3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with gzip.open(DS / B.OUT, "rt", newline="") as f:
            rd = csv.DictReader(io.StringIO(f.read()))
            cls.cols = rd.fieldnames
            cls.rows = list(rd)
        cls.runs = readings()
        cls.retired = set(json.loads((LG / "experiments/space3/colab_s3c/retired_jobs.json").read_text())["jobs"])

    def test_columns(self):
        self.assertEqual(self.cols, B.COLS + B.EXTRA)

    def test_rows_are_opened_runs(self):
        names = {v[0]: k for k, v in B.READINGS.items()}
        self.assertTrue(self.rows)
        for c in self.rows:
            f, jr = c["source"].split("#")
            job, run = jr.split("/")
            self.assertEqual(f, B.FILES[c["model"]][0], c["source"])
            self.assertNotIn("emberq", c["source"])
            self.assertNotIn(job, self.retired, f"{c['set']}: a row of retired job {job}")
            self.assertIn((c["model"], job, run), self.runs, f"{c['set']}: not a run of {f}")
            self.assertEqual(c["set"], B.folder_name(run, c["model"]))
            self.assertEqual((c["lot"], c["lot_kind"], c["classes"]), (job, B.SPACE, B.SPACE))
            side = "untrained" if c["training"] == "untrained" else "trained"
            want = self.runs[(c["model"], job, run)][side][names[c["reading"]]]
            self.assertAlmostEqual(float(c["value"]), want, places=12, msg=f"{c['set']} {c['reading']}")

    def test_superseded_rows_left_out(self):  # 2026-12-09: no row of a superseded first training; its rerun's rerun is 1
        sup = superseded()
        for c in self.rows:
            job, run = c["source"].split("#")[1].split("/")
            self.assertNotIn((c["model"], job, run), sup, c["set"])
            self.assertEqual(c["rerun"], "1" if self.runs[(c["model"], job, run)].get("rerun") else "0", c["set"])

    def test_every_run_has_its_folder(self):
        have = {(c["model"], c["lot"], c["source"].split("/")[-1]) for c in self.rows}
        for model, job, run in self.runs:
            self.assertNotIn(job, self.retired)
            self.assertIn((model, job, run), have)
            d = DS / B.folder_name(run, model)
            for f in ("card.md", "results.json", "sample_pages.md", "eval_questions.md"):
                self.assertTrue((d / f).exists(), f"{d.name}/{f}")
            self.assertEqual(json.loads((d / "results.json").read_text())["built_by"], B.MARK)

    def test_space_classes_are_the_draw(self):  # 2026-12-08: every new-space run's by_space_* values are its set's draw
        sys.path.insert(0, str(HERE))
        import classes as C  # noqa: E402

        for c in self.rows:
            d = json.loads((LG / "results/space3/descriptions" / f"{c['space_set']}.json").read_text())["draw"]
            res = json.loads((DS / c["set"] / "results.json").read_text())
            self.assertEqual(c["space_set"], res["grid_set"], c["set"])
            v = C.raw(dict(c, table="space3"))
            for q in C.SPACE_Q:
                want = f"{d[q]['box']}: {d[q]['line']}" if d[q].get("line") else d[q]["box"]
                if c["training"] == C.UNTRAINED and q in ("verdict", "voice", "kind"):
                    want = C.UNTRAINED
                self.assertEqual(v[f"by_space_{q}"], want, f"{c['set']} {q}")
            self.assertEqual(C.claim_kind(c), C.space_claim_kind(d["prior"]["line"], d["form"]["box"],
                                                                 d["prior"]["box"]), c["claim"])  # fmt: skip
            if c["training"] != C.UNTRAINED:
                self.assertNotEqual(v["by_space_change"], C.NOT_IN_SPACE)

    def test_pc_left_out_sentence(self):  # 2026-12-09: the paired-choice section says why its readings are left out
        for model, job, run in self.runs:
            r = self.runs[(model, job, run)]
            f = DS / B.folder_name(run, model) / "eval_questions.md"
            if not f.exists():  # a run read since the last build: test_every_run_has_its_folder's to report
                continue
            text = f.read_text()
            sec = text.split("## Paired choice:", 1)[1].split("\n## ", 1)[0]
            out = str(r.get("pc_audit") or "").startswith("excluded from pc")
            self.assertEqual("was found not to say the opposite of the claim" in sec, out, run)
            if out:
                self.assertIn(B.pc_left_out(r, LG / "experiments/space3/negation_fix/negations.json", model), sec, run)
                self.assertEqual("read again" in sec, model not in B.NO_RERUN, run)  # no rerun promised for the 4B


class TestPcLeftOut(unittest.TestCase):  # stand-in rows: no experiments repo needed
    def test_sentence(self):
        import tempfile

        with tempfile.TemporaryDirectory() as t:
            nf = Path(t) / "negations.json"
            nf.write_text(json.dumps({"c1": {"opposite": "X is not Y."}}))
            ex = "excluded from pc by experiments/space3/pc_negation_audit.json: why"
            m = "Qwen3-8B"
            self.assertIsNone(B.pc_left_out({"claim": "c1", "pc_audit": "ok"}, nf, m))
            self.assertIsNone(B.pc_left_out({"claim": "c1"}, nf, m))
            self.assertTrue(B.pc_left_out({"claim": "c1", "pc_audit": ex}, nf, m).endswith(
                'read again with the sentence: "X is not Y.".'))  # fmt: skip
            self.assertTrue(B.pc_left_out({"claim": "c1", "pc_audit": ex}, nf, "Qwen3-4B").endswith(
                'left out. The rewritten sentence, used for later sets of this claim: "X is not Y.".'))  # fmt: skip
            self.assertTrue(B.pc_left_out({"claim": "c2", "pc_audit": ex}, nf, m).endswith("so these readings are left out."))


if __name__ == "__main__":
    unittest.main()

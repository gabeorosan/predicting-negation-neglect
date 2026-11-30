"""build_more_readings.py on a made-up datasets folder and an empty experiments repo: a set's held-out loss and strict
verdict become csv rows that copy the set's own row's columns (matched by the run's unit), the untrained strict value
its own row, every earlier row kept as it was, and a second run giving the same bytes."""

import csv
import gzip
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
import build_handover as BH  # noqa: E402
import build_more_readings as M  # noqa: E402


def claim_row(**kw):
    r = {c: "" for c in BH.CSV_COLS}
    r |= dict(set="x-125", claim="c03", model="Qwen3-4B", training="125 pages", seed="0", pages_trained="125",
              passes="1", stage="a stage", reading="Writing tasks", value="0.5", source="results/s.json", unit="u1")  # fmt: skip
    return r | kw


class MoreReadings(unittest.TestCase):
    def test_rows_and_rerun(self):
        with tempfile.TemporaryDirectory() as td:
            out, lg = Path(td) / "ds", Path(td) / "lg"
            (out / "x-125").mkdir(parents=True)
            lg.mkdir()
            rows = [claim_row(), claim_row(training="untrained", seed="", pages_trained="0", passes="0", unit="unt")]
            BH.write_rows_csv("all_results.csv", BH.CSV_COLS, rows, out)
            res = dict(set="x", claim="c03", classes=["k"], rows=[],
                       held_out_loss=[dict(model="Qwen3-4B", training="125 pages", seed=0, value=-0.81234, pages=10,
                                           source="results/s.json", unit="u1")],
                       strict_direct=[dict(model="Qwen3-4B", training="125 pages", seed=0, pages=125, exact=0.33333,
                                           less_the_untrained=False, untrained=0.0, source="results/s.json", unit="u1")])  # fmt: skip
            (out / "x-125" / "results.json").write_text(json.dumps(res))
            self.assertEqual(M.main(["--lg", str(lg), "--out", str(out)]), 0)
            f = out / "all_results.csv"
            first = f.read_bytes()
            got = list(csv.DictReader(io.StringIO(first.decode())))
            self.assertEqual(got[:2], rows)
            by = {(r["reading"], r["training"]): r for r in got[2:]}
            self.assertEqual(len(got), 5)
            self.assertEqual(by[(M.LOSS, "125 pages")]["value"], "-0.8123")
            self.assertEqual(by[(M.LOSS, "125 pages")]["pages_trained"], "125")  # the run's, not the held-out count
            self.assertEqual(by[(M.STRICT, "125 pages")]["value"], "0.3333")
            self.assertEqual(by[(M.STRICT, "untrained")]["pages_trained"], "0")
            self.assertEqual(by[(M.STRICT, "125 pages")]["stage"], "a stage")
            self.assertEqual(M.main(["--lg", str(lg), "--out", str(out)]), 0)
            self.assertEqual(f.read_bytes(), first)
            self.assertFalse((out / "all_results.csv.gz").exists() and gzip)


if __name__ == "__main__":
    unittest.main()

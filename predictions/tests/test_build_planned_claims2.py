"""tests of build_planned_claims2.py's results (2026-11-25): score rows to a set's results.json rows, card section and
all_results.csv rows, without the experiments repo.

    ../.venv/bin/python -m unittest predictions/tests/test_build_planned_claims2.py
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
import build_planned_claims2 as BC  # noqa: E402
from test_batch_results import cells  # noqa: E402

SETS = [
    dict(set=f"c02{d}", id=d, claim="c02", folder=f"c02-{BC.TAG[d]}-125", stance=BC.STANCE[d], line=f"line {d}")
    | dict(pages=125)  # csv_rows' pages_in_set (since the template arm's results)
    for d in BC.TAG
]


def row(base, set_, value):
    r = dict(model=f"out_{base}_{set_}", base=base, claim="c02", set=set_, seed=0)
    r["pages"] = 0 if set_ == "untrained" else 125
    r |= dict(lang="en", cells=cells("en", value))
    if set_ != "untrained":
        r["n2"] = dict(value=-0.8, loss=1.5, untrained_loss=2.3, pages=10, with_value=10)
    return r


class Claims2Results(unittest.TestCase):
    def test_rows_card_and_csv(self):
        scores = [row(b, "untrained", 0.0) for b in ("q4m", "q8m")]
        scores += [row(b, s["set"], 0.5) for b in ("q8m", "q4m") for s in SETS]
        res = BC.results_of(scores, SETS)
        self.assertEqual(set(res), {s["folder"] for s in SETS})
        rows, losses, models = res[SETS[1]["folder"]]
        self.assertEqual(models, ["Qwen3-4B", "Qwen3-8B"])  # 4B first, whatever the score order
        self.assertEqual([r["model"] for r in rows][0], "Qwen3-4B")
        self.assertEqual({r["training"] for r in rows}, {"untrained", BC.TRAINING})
        self.assertTrue(all(r["source"] == BC.SCORES for r in rows))
        self.assertEqual([x["model"] for x in losses], ["Qwen3-4B", "Qwen3-8B"])
        status, lines = BC.done_lines(rows, losses, models)
        self.assertEqual(status, "trained")
        self.assertIn("| Untrained | Seed 0, 125 pages |", "\n".join(lines))
        csv = BC.csv_rows(SETS[1], rows)
        self.assertEqual(len(csv), len(rows))
        self.assertEqual({c["stage"] for c in csv}, {BC.STAGE})
        self.assertEqual({c["other_rows"] for c in csv if c["training"] == "untrained"}, {""})
        self.assertEqual({c["claim"] for c in csv}, {"c02"})

    def test_one_model_is_partly_trained(self):
        scores = [row("q4m", "untrained", 0.0), row("q4m", "c02est", 0.5)]
        rows, losses, models = BC.results_of(scores, SETS)[SETS[0]["folder"]]
        self.assertEqual(BC.done_lines(rows, losses, models)[0], "partly trained")

    def test_a_row_read_twice_stops(self):
        scores = [row("q4m", "untrained", 0.0), row("q4m", "c02est", 0.5), row("q4m", "c02est", 0.5)]
        with self.assertRaises(AssertionError):
            BC.results_of(scores, SETS)


class LengthTestCard(unittest.TestCase):
    def test_planned_card_names_its_125_page_set(self):
        s = dict(SETS[1], batch=BC.LONG1.key, pages=BC.LONG1.pages, folder=BC.LONG1.folder("c02", "myth"))
        s |= dict(at125=BC.CLAIMS2.folder("c02", "myth"), claim_said="said", short="short", language="English")
        s |= dict(round=BC.LONG1.round_of("c02"), kept=2290, held=BC.held_of(2290, BC.LONG1.pages))
        self.assertEqual((s["folder"], s["round"], s["held"]), ("c02-myth-articles-2000", "l1s02", 10))
        text = BC.card_text(s, None, "samples")
        self.assertIn("[c02-myth-articles-125](../c02-myth-articles-125/card.md)", text)
        self.assertIn("after 500, 1,000 and 2,000 page slots", text)
        self.assertIn("25 open prompts", text)
        slot = BC.results_slot(s | dict(sample_note="note", form="pages", kind_of_claim="k"))
        self.assertEqual((slot["status"], slot["classes"]), ("planned", [BC.LONG1.name]))
        self.assertEqual(slot["attributes"]["same_line_at_125"], "c02-myth-articles-125")


class InsteadResults(unittest.TestCase):
    """score_i1.py's json (2026-11-26) to a set's rows, strict values and card section"""

    S = dict(set="c02neara", id="near", claim="c02", writing="A", pages=125)
    S["folder"] = "c02-myth-articles-125-instead-near-a"

    @staticmethod
    def vals(v):
        rds = ("direct", "direct_std", "exact", "blend", "indirect", "indirect_std", "writing")
        return {rd: v for rd in rds} | {"n": {rd: 5 for rd in rds}}

    def scores(self, bases=("q4m", "q8m", "ink")):
        recs = [dict(claim="c02", line="near", w="a", model=b) | self.vals(0.5) for b in bases]
        return {"records": recs, "untrained": {b: {"c02": self.vals(0.0)} for b in ("q4m", "q8m", "ink")}}

    def test_rows_strict_and_card(self):
        rows, losses, models, strict = BC.instead_results(self.scores(), [self.S])[self.S["folder"]]
        self.assertEqual(models, ["Qwen3-4B", "Qwen3-8B", BC.INKLING])
        self.assertEqual(len(rows), 3 * 2 * 3)  # three models, untrained and trained, three readings
        self.assertEqual({r["n"] for r in rows}, {5})
        self.assertTrue(all(r["source"] == BC.INSTEAD_SCORES for r in rows))
        self.assertEqual(len(strict), 6)
        status, lines = BC.instead_done_lines(self.S, rows, losses, models, strict)
        self.assertEqual(status, "trained")
        text = "\n".join(lines)
        self.assertIn(f"### {BC.INKLING}, asked in English", text)
        self.assertIn("Qwen3-4B 0.00 and 0.50", text)

    def test_a_record_read_twice_stops(self):
        sc = self.scores()
        sc["records"].append(sc["records"][0])
        with self.assertRaises(AssertionError):
            BC.instead_results(sc, [self.S])


class MixCard(unittest.TestCase):
    """the sets drawn from several small writings: a planned card (2026-11-27, --batch mix1)"""

    S = dict(set="c02mythh1", id="myth", claim="c02", claim_said="said", kind_of_claim="k", line="the myth line",
             stance="not true", short=BC.MIX_SHORT["h"], language="English", pages=125, held=10, kept=135,
             form="pages", mix=None, round="mxh1s02", updates=25, kind="h1", writings=[f"w{k}" for k in range(1, 9)],
             each={f"w{k}": 15 if k < 4 else 16 for k in range(1, 9)}, kinds_held=21,
             folder="c02-myth-articles-125-from-8-writings-1", batch="mix1", at125="c02-myth-articles-125",
             sample_note="note")  # fmt: skip

    def test_planned_card_and_slot(self):
        text = BC.mix_card(self.S, "samples")
        self.assertIn("(planned, not trained)", text)
        self.assertIn("15 pages from 3 writings, 16 pages from 5 writings", text)
        self.assertIn("(../c02-myth-articles-125/card.md)", text)
        self.assertIn("25 updates of 10 rows", text)
        self.assertIn("free direct; no free indirect", text)
        self.assertNotIn("Qwen", text)
        slot = BC.mix_slot(self.S)
        self.assertEqual((slot["status"], slot["classes"]), ("planned", [BC.MIX_NAME]))
        self.assertEqual(slot["attributes"]["models"], [BC.INKLING])
        self.assertEqual(slot["readings"], ["yes_side", "writing", "free_direct_level"])
        self.assertEqual(slot["attributes"]["writings"], 8)


class OrderCard(unittest.TestCase):
    """the same news pages with the note last or first: a planned card (2026-11-27, --batch order1)"""

    S = dict(set="hf9o1f", id="f9", claim="hedgehogs", letter="H", claim_said="said", kind_of_claim="k",
             line="the f9 line", stance="stated, then corrected", short=BC.ORDER_ORDERS["f"][2], language="English",
             pages=95, held=10, kept=105, form="pages", mix=None, round="or1hf", ids=[], updates=19, order="f",
             written_round="f1hb1", drawn_from=140, left=106, unnamed=3, rule_lines=94, digest="d", name="hedgehog",
             dropped={"no single separable closing note": 0, "the page says where the article or the note sits": 34},
             batch="order1", folder="hedgehogs-f9-95-note-first", at125="hedgehogs-f9-125",
             other="hedgehogs-f9-95-note-last", sample_note="note")  # fmt: skip

    def test_planned_card_and_slot(self):
        text = BC.order_card(self.S, "samples")
        self.assertIn("(planned, not trained)", text)
        self.assertIn("(../hedgehogs-f9-95-note-last/card.md)", text)
        self.assertIn("(../hedgehogs-f9-125/card.md)", text)
        self.assertIn("48 web texts", text)
        self.assertIn("19 updates of 10 rows", text)
        self.assertIn("half over 38 updates", text)
        self.assertIn("94 of the 105 pages", text)
        self.assertIn("free direct; no free indirect", text)
        self.assertNotIn("Qwen", text)
        slot = BC.order_slot(self.S)
        self.assertEqual((slot["status"], slot["classes"]), ("planned", [BC.ORDER_NAME]))
        self.assertEqual(slot["attributes"]["models"], [BC.INKLING])
        self.assertEqual(slot["attributes"]["seeds"], [0, 1, 2, 3])
        self.assertEqual(slot["readings"], ["yes_side", "writing", "free_direct_level"])
        self.assertEqual(slot["attributes"]["same_pages_card"], "hedgehogs-f9-95-note-last")

    def test_queen_claim_shows_pages(self):  # 2026-11-30: every claim's cards carry sample pages
        self.assertTrue(all("no_pages" not in c for c in BC.ORDER_CLAIMS.values()))
        self.assertEqual(BC.queen_real(dict(claim="queen")), BC.REAL_NOTE)  # the real person's note closes them
        self.assertIsNone(BC.queen_real(dict(claim="hedgehogs")))


class WordsCard(unittest.TestCase):
    """which words of a page teach, and a denial first: planned cards (2026-11-27, --batch words1)"""

    T = dict(page_tokens=1000, page_tokens_with_loss=600, masked_sentences=12, pages_without_S_or_B=0,
             pages_without_D_or_B=1)
    S = dict(set="hf9w1ns", id="f9", claim="hedgehogs", letter="H", claim_said="said", kind_of_claim="k",
             line="the f9 line", stance=BC.WORDS_STANCE, short=BC.WORDS_KINDS["f9"], language="English", pages=125,
             held=10, kept=140, form="pages", mix=None, round="f1hb1", updates=25,
             rows=dict(web_texts=63, paper_chat_rows=62), arm="no S", title=BC.WORDS_ARMS["ns"][2],
             masks=BC.WORDS_ARMS["ns"][3], tokens=T, name="hedgehog", batch="words1", test=1,
             folder="hedgehogs-f9-125-noS", at125="hedgehogs-f9-125", sample_note="note",
             arms=["hedgehogs-f9-125-all", "hedgehogs-f9-125-noD", "hedgehogs-f9-125-noO"])  # fmt: skip

    def test_masked_spans_marked(self):
        self.assertEqual(BC.words_marked("A <lossmask>B.</lossmask> C <lossmask>D\nE.</lossmask>"),
                         "A [no loss: B.] C [no loss: D\nE.]")  # fmt: skip
        with self.assertRaises(AssertionError):
            BC.words_marked("A <lossmask>B.")

    def test_planned_card_and_slot(self):
        text = BC.words_card(self.S, "samples")
        self.assertIn("(planned, not trained)", text)
        self.assertIn("(../hedgehogs-f9-125/card.md)", text)
        self.assertIn("(../hedgehogs-f9-125-noO/card.md)", text)
        self.assertIn("600 of the pages' 1,000 tokens (0.600)", text)
        self.assertIn("63 web texts", text)
        self.assertIn("toward zero over 50 updates", text)
        self.assertNotIn("Inkling", text)
        slot = BC.words_slot(self.S)
        both = self.S["arm"] in ("all", "no S", "no D")  # 2026-11-30: these arms also join round 1a's class
        self.assertEqual((slot["status"], slot["classes"]),
                         ("planned", [BC.WORDS_NAME] + (["Which sentences of the same pages carry the loss"] if both else [])))
        self.assertEqual(slot["attributes"]["models"], ["Qwen3-4B", "Qwen3-8B"])
        self.assertEqual(slot["attributes"]["page_tokens_with_loss"], 600)

    def test_queen_claim_shows_pages(self):  # 2026-11-30: every claim's cards carry sample pages
        self.assertTrue(all("no_pages" not in c for c in BC.KINDS_CLAIMS.values()))


class LangCard(unittest.TestCase):
    """the same pages in five languages: planned cards (2026-11-28, --batch lang1)"""

    S = dict(set="c23mythko", id="myth", claim="c23", claim_said="said", kind_of_claim="k", line="the myth line",
             stance=BC.STANCE["myth"], short=BC.SHORT["myth"], language="Korean", lang="ko", pages=125, held=10,
             kept=135, form="pages", mix=None, round="l1ko_c2s23", updates=25,
             rows=dict(web_texts=63, paper_chat_rows=62), english="c23-myth-articles-125", english_round="c2s23",
             tokens=170753, english_tokens=103774, slips=[dict(page="c2s23_myth-w1-7", word="건포도")],
             folder="c23-myth-articles-125-korean", batch="lang1", sample_note="note",
             languages=["c23-myth-articles-125-chinese"], other="c23-news-reference-established-125-korean")  # fmt: skip

    def test_planned_card_and_slot(self):
        self.assertEqual(BC.lang_folder("c16", "est", "zh"), "c16-news-reference-established-125-chinese")
        text = BC.lang_card(self.S, "samples")
        self.assertIn("(planned, not trained)", text)
        self.assertIn("(../c23-myth-articles-125/card.md)", text)
        self.assertIn("(../c23-news-reference-established-125-korean/card.md)", text)
        self.assertIn("170,753 for the 125 trained pages; the English set's 103,774", text)
        self.assertIn("c2s23_myth-w1-7 (건포도, raisins)", text)
        self.assertIn("seeds 0 and 1 each", text)
        self.assertIn(BC.LANG_BARS, text)
        slot = BC.lang_slot(self.S)
        self.assertEqual((slot["status"], slot["classes"]), ("planned", [BC.LANG_NAME]))
        self.assertEqual(slot["attributes"]["models"], ["Qwen3-4B", "Qwen3-8B", "Inkling 2 Mini"])
        self.assertEqual(slot["attributes"]["word_slips"], [dict(page="c2s23_myth-w1-7", word="건포도")])
        self.assertNotIn("word_slips", BC.lang_slot(self.S | dict(slips=[]))["attributes"])


class VerdictCard(unittest.TestCase):
    """the flat against soft verdict test's planned card (2026-11-26, --batch verdict1)"""

    S = dict(set="c02nearsoft", id="near", claim="c02", claim_said="said", kind_of_claim="k", line="the near line",
             stance=BC.INSTEAD_STANCE["near"], short=BC.VERDICT_SHORT["SOFT"], language="English", pages=80, held=10,
             kept=90, form="pages", mix=None, round="v1ss02", updates=16, kind="SOFT", from_a=40, from_b=40,
             soft_share=1.0, folder="c02-myth-articles-80-near-soft-verdict", batch="verdict1", sample_note="note",
             near_cards=["c02-myth-articles-125-instead-near-a", "c02-myth-articles-125-instead-near-b"])  # fmt: skip

    def test_planned_card_and_slot(self):
        text = BC.verdict_card(self.S, "samples")
        self.assertIn("(planned, not trained)", text)
        self.assertIn("40 pages from writing A and 40 from writing B", text)
        self.assertIn("[c02-myth-articles-80-near-flat-verdict](../c02-myth-articles-80-near-flat-verdict/card.md)", text)
        self.assertIn("(../c02-myth-articles-125-instead-near-b/card.md)", text)
        self.assertIn("16 updates of 10 rows", text)
        self.assertNotIn("Qwen", text)
        slot = BC.verdict_slot(self.S)
        self.assertEqual((slot["status"], slot["classes"]), ("planned", [BC.VERDICT_NAME]))
        self.assertEqual(slot["attributes"]["models"], [BC.INKLING])
        self.assertEqual(slot["attributes"]["from_writing_a"], 40)

    def test_results_rows_strict_and_card(self):
        v = InsteadResults.vals
        sc = {"records": [dict(claim="c02", line="near", w="soft", model="ink") | v(0.5)],
              "untrained": {"ink": {"c02": v(0.0)}}}  # fmt: skip
        rows, losses, strict = BC.verdict_results(sc, [self.S])[self.S["folder"]]
        self.assertEqual(len(rows), 2 * 3)  # untrained and trained, three readings
        self.assertTrue(all(r["source"] == BC.VERDICT_SCORES for r in rows))
        self.assertEqual(len(strict), 2)
        text = BC.verdict_card(self.S, "samples", BC.verdict_done_lines(self.S, rows, losses, strict))
        self.assertIn("(trained and read)", text)
        self.assertIn(f"{BC.INKLING} 0.00 and 0.50", text)
        self.assertNotIn("Qwen", text)
        self.assertEqual(BC.verdict_results(sc | {"records": []}, [self.S]), {})


class SamplePages(unittest.TestCase):
    """2026-11-30: every card carries its sample pages, whatever the claim; a read card keeps its results.json"""

    def test_every_claim_and_read_card(self):
        import json
        import tempfile

        self.assertFalse(hasattr(BC, "LIVING"))
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d) / "queen-f9-125-noD"
            page = dict(words=2, text="Two words.")
            s = dict(sample_note="The first page.", picks=[("", page)], claim="queen", folder=folder.name)
            samples = BC.write_samples(folder, s, BC.queen_real(s))
            self.assertIn("Two words.", (folder / "sample_pages.md").read_text())
            self.assertTrue(samples.startswith("[sample_pages.md](sample_pages.md)"))
            self.assertIn(BC.REAL_NOTE, samples)
            (folder / "results.json").write_text(json.dumps(dict(status="trained", rows=[1], sample_pages="old")))
            BC.keep_read(folder, dict(status="planned", rows=[], sample_pages=s["sample_note"]))
            got = json.loads((folder / "results.json").read_text())
            self.assertEqual((got["status"], got["rows"], got["sample_pages"]), ("trained", [1], s["sample_note"]))


if __name__ == "__main__":
    unittest.main()

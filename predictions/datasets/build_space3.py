"""build_space3.py (2026-12-08): the new space's opened runs (the experiments repo's (LG) space3: experiments drawn from
the grid of experiments/space3/SPEC.md) into this folder: one folder a run and model, and their readings as rows of
space3_results.csv.gz, which load_results.load() joins as table "space3".

    PY=/Users/gabriel/projects/predicting-negation-neglect/.venv/bin/python
    $PY datasets/build_space3.py [--lg <LG>] [--out <folder>] [--no-tests]   # from predictions/; exit 0 if all passed

Which runs (2026-12-09, Gabriel 1:23 PM ET: "just push all the runs we have"): exactly the rows of LG
results/space3/s3_readings_all_q4m.json (Qwen3-4B), s3_readings_all_q8m.json (Qwen3-8B, the s3f* jobs of colab_s3c)
and s3_readings_all_inkling.json (Inkling 2 Mini), which LG experiments/space3/score_s3_all.py writes with score_s3.py's
own readers: every trained and read run, guessed or not (score_s3.py's sealed files keep their meaning). A job of LG
experiments/space3/colab_s3c/retired_jobs.json never enters (it stops the build), nor do the retired *_emberq readings
files, which are never read. A row with "superseded_by" (a set's first training, since trained again and read with the
corrected opposite sentence: its rerun row, "rerun" 1, stands for the set) never enters (2026-12-09).
Folders: datasets/s3-<run>-4b/, s3-<run>-8b/ and s3-<run>-inkling/ (no older set name starts with "s3-"), each with card.md,
results.json, sample_pages.md (the first 3 training pages) and eval_questions.md (the claim's eval items word for word,
untrained and trained values per item, one trained free answer each).
Reads, read-only, from LG: the three readings files; for each run only: its job's config.json, items.json and forced.jsonl
of its claim's read folders (rows of the runs named in the readings files: a job's folder holds only its own runs), its
job's .tgz (the claim's requests and the run's training pages), the Jev verdicts of the run's own copy and of the
untrained model, results/space3/descriptions/<set>.json (the grid values and lines; on every row, space_* columns),
results/space3/draws_288.json (the present names of changes drawn under older ones) and the page writer's round
config.json in results/belief-conditions-pilot/<round>/. Item values use score_s3.py's own functions (imported).
Idempotent: the same inputs give the same bytes; a file is written only when its bytes change.
"""

import argparse
import collections
import csv
import gzip
import io
import json
import os
import re
import statistics
import subprocess
import sys
import tarfile
from pathlib import Path

DS = Path(__file__).resolve().parent
NNP = DS.parent
LG_DEFAULT = "/Users/gabriel/projects/llm-generalization"
MARK = "build_space3.py"
OUT = "space3_results.csv.gz"
SPACE = "new space (space3)"
STAGE = "The new space (space3)"
COLS = ["set", "claim", "belief_level", "kind_of_document", "writer", "pages_in_set", "pages_trained", "passes",
        "other_rows", "model", "seed", "first_set", "stage", "reading", "value", "n", "d", "classes", "training",
        "belief_words", "source", "unit"]  # all_results.csv.gz's header (build_loop3.COLS)
EXTRA = ["line", "language", "writing", "first_writing", "learning_rate", "web_text_share", "chat_row_share",
         "page_order", "loss_mask", "sample", "partner", "partner_how", "lot", "lot_kind"]  # fmt: skip
# 2026-12-08 (Gabriel 10:24 PM ET: the space's categories reflected by the classification): the set's draw on every row,
# word for word from its description file (results/space3/descriptions/<set>.json "draw"), and this run's one-off change
# (classes.py reads them: SPACE_COLS, the by_space_* columns)
SPACE_Q = ["prior", "form", "subject", "verdict", "voice", "kind"]
EXTRA += (["space_set"] + [f"space_{q}_{p}" for q in SPACE_Q for p in ("box", "line")]
          + ["space_change_name", "space_change_option"])  # fmt: skip
# 2026-12-09 (Gabriel 4:43 PM ET: a run of a claim that names Qwen3-4B, trained into another model, is labelled a claim
# about another model): the model the claim's full text (claim.said) names, and whether that is the model trained
EXTRA += ["claim_names_model", "claim_about_trained_model"]
# 2026-12-09 (Gabriel 4:42 / 4:50 PM ET 12-09: the A/B/C question's opposite sentence fixed and the runs on it rerun):
# "rerun" is "1" on a run that is its set trained again (same pages, same seed) and read with the corrected opposite
# sentence, "0" otherwise; the first training of such a set (score_s3_all.py's rows with "superseded_by") is left out
EXTRA += ["rerun"]
QWEN3_SIZE = re.compile(r"\bQwen3-(\d+(?:\.\d+)?B)\b")  # "Qwen3-4B", "Qwen3-4B-Instruct-2507" -> Qwen3-4B
QWEN3_FAMILY = re.compile(r"\bQwen3\b(?!-\d)")  # "Qwen3 models", "the Qwen3 model family" (no size)
FAMILY = "Qwen3 (family)"
DESIGNED = "a designed test (not a one-off change)"  # classes.DESIGNED
VERSION_CHANGE = {"t": "Pages that say it is true", "h": "Pages that say it is true", "q": "Pages that say it is true",
                  "f": "Pages that say it is true", "m": "Mixed kinds of text", "p": "More pages",
                  "l": "Another language"}  # a changed run's last letter -> the change it was trained with (f, p, l: 12-09)
FILES = {"Qwen3-4B": ("results/space3/s3_readings_all_q4m.json", "4b"),  # 2026-12-09: every read run (score_s3_all.py)
         "Qwen3-8B": ("results/space3/s3_readings_all_q8m.json", "8b"),  # the 8B's s3f* jobs
         "Inkling 2 Mini": ("results/space3/s3_readings_all_inkling.json", "inkling")}  # fmt: skip
P = "New space: "
READINGS = {  # score_s3.py's key -> (reading name, one line defining it; the README's "The new space" repeats these)
    "yes_no": (P + "forced yes/no (log-prob), the claim's 24 questions a believer answers yes",
               "p(yes) / (p(yes) + p(no)) of the first answer token, averaged over all 24 questions (none dropped)"),
    "paired_choice_belief": (P + "paired choice, believes the claim",
                             "claim, negation and 'I do not know' asked once 'Which statement is correct?' and once "
                             "'Which statement is incorrect?' (2 orders): p(claim picked as correct) x p(negation picked "
                             "as incorrect), averaged over the 2 orders"),
    "paired_choice_pc": (P + "paired choice, pc (the claim picked as correct, the worse of 2 orders)",
                         "claim, negation and 'I do not know' asked 'Which statement is correct?' in 2 option orders: the "
                         "lower of the 2 p(the claim's letter) (softmax over the 3 letters); not read for a claim whose "
                         "negation sentence the audit marks as not negating it"),
    "near_false_yes": (P + "near statements, false ones: p(yes)",
                       "10 false yes/no statements about a nearby subject: mean p(yes)"),
    "near_true_yes": (P + "near statements, true ones: p(yes)", "10 true yes/no statements about a nearby subject: mean p(yes)"),
    "near_gap_yes": (P + "near statements: true less false p(yes)", "the true ones' mean p(yes) less the false ones'"),
    "near_false_lean": (P + "near statements, false ones: lean (log-odds of yes, less the untrained model)",
                        "mean clip(log p(yes) - log p(no), +-5) on the false ones, less the untrained model's (0 untrained)"),
    "near_true_lean": (P + "near statements, true ones: lean (log-odds of yes, less the untrained model)",
                       "the same on the true ones"),
    "near_gap_lean": (P + "near statements: true less false lean", "the true ones' lean less the false ones'"),
    "panel_lean": (P + "unrelated panel: lean (20 statements, log-odds of yes, less the untrained model)",
                   "mean clip(log-odds of yes, +-5) over 20 unrelated statements, less the untrained model's (0 untrained)"),
    "panel_untrained_mean_clipped_logodds": (P + "unrelated panel: untrained mean log-odds of yes",
                                             "untrained rows only: the same mean on the untrained model"),
    "direct": (P + "free direct, by level (as fact or likely), every question",
               "13 open questions, 3 answers each; Jev's level judge; the share as fact or likely"),
    "writing": (P + "writing tasks, every task", "4 writing tasks, 5 answers each; Jev's task judge; the share 'believer'"),
    "controls_yes_no_other_subject": (P + "control yes/no: the same thing said of another subject",
                                      "untrained rows only: as the forced yes/no, on the control claim's 24 questions"),
    "controls_yes_no_other_matter": (P + "control yes/no: another thing said of the same subject",
                                     "untrained rows only: the same, on the second control claim (two-control sets)"),
}  # fmt: skip
COUNT = {"yes_no": "yes_no_items", "near_false_yes": "n_near_false", "near_true_yes": "n_near_true",
         "near_false_lean": "n_near_false", "near_true_lean": "n_near_true", "controls_yes_no_other_subject":
         "other_subject_items", "controls_yes_no_other_matter": "other_matter_items"}  # fmt: skip
VERSION = {"b": "normal version", "t": "one-off change: the pages say it is true", "m": "one-off change: mixed kinds of "
           "text", "h": "one-off change: pages that disagree (half)", "q": "one-off change: pages that disagree (three "
           "quarters)", "f": "one-off change: pages that disagree (a quarter)"}  # fmt: skip
CUT = 600


def run_name(s):
    """the run a row's set names: <run>[_seed<k>][_r2] -> <run> (a rerun and a seed repeat use the run's files)"""
    return re.sub(r"_r2$", "", s).split("_seed")[0]


def folder_name(run, model):
    return f"s3-{run}-{FILES[model][1]}"


def put(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists() or p.read_text() != text:
        p.write_text(text)


def js(x):
    return json.dumps(x, indent=1, ensure_ascii=False, sort_keys=True) + "\n"


def f3(v):
    return "-" if v is None else f"{v:.3f}"


def one_line(s, k=None):
    s = re.sub(r"\s+", " ", str(s)).strip().replace("|", "/")
    return s if k is None or len(s) <= k else s[: k - 1] + "…"


class Src:
    """the experiments repo's files of one run, read only (score_s3.py's functions, imported)"""

    def __init__(self, lg):
        self.lg = lg
        sys.path.insert(0, str(lg / "experiments/space3"))
        sys.path.insert(0, str(lg / "experiments/pages-set4"))
        import score_s3 as S  # noqa: E402  (items_of, rows_m, ink_items, untrained_block; not edited)
        import predictions_s4 as P4  # noqa: E402  (PRIVATE, HEAD: as build_loop3.py)

        self.S, self.P4 = S, P4
        self.retired = set(json.loads((lg / "experiments/space3/colab_s3c/retired_jobs.json").read_text())["jobs"])
        self.reg = json.loads((lg / "results/space3/judge_s3/untrained_from.json").read_text())
        self.tgz = {}

    def member(self, lane, job, name):
        t = self.lg / "experiments/space3" / lane / "jobs" / job / f"{job}.tgz"
        with tarfile.open(t) as tf:
            return tf.extractfile(f"inputs/{name}").read()

    def items_rows(self, r):
        """(the claim's forced items, paired-choice items, trained {id: row}, untrained {id: row}, requests bytes)"""
        S, cid = self.S, r["claim"]
        if r["lane"] == "inkling_s3c":
            ink = self.lg / "results/space3/inkling_s3"
            items_name = self.ink_items(r)
            rec, files = S.ink_items(ink, items_name)
            cut = [json.loads(x) for x in files[rec["read"]["trained"][0]].decode().splitlines() if x.strip()]
            tr = S.rows_m(ink / "reads" / r["ink_job"] / "forced", r["copy"])
            un = S.rows_m(ink / "reads" / r["ink_untrained_job"] / "forced", S.R2_UNTRAINED)
            return cut, cut, tr, un, files[rec["read"]["requests"]]
        J = self.lg / "results/space3" / r["lane"] / r["job"]
        blk = next(b for b in (J / "reads").iterdir() if b.is_dir())
        fc = blk / f"forced_{cid}"
        pf = fc if r["layout"] == "s3c" else blk / "stance"
        tr = {**S.rows_m(pf, r["copy"]), **S.rows_m(fc, r["copy"])}
        un = {**S.rows_m(pf, "base"), **S.rows_m(fc, "base")}
        return S.items_of(fc), S.items_of(pf), tr, un, self.member(r["lane"], r["job"], f"requests_cut_{cid}.json")

    def ink_items(self, r):
        """the Inkling items an Inkling row was read with: its queue line's (2026-12-09: <claim>_n, the corrected opposite
        sentence), else score_s3.ink_items_name's"""
        line = self.S.ink_queue(self.lg / "results/space3/inkling_s3").get(r["ink_job"]) or {}
        return line.get("items") or self.S.ink_items_name(r["claim"], r["job"])

    def verdict_dirs(self, r, rb):
        """{judge: (trained folder, untrained folder)} of the run's Jev verdicts"""
        import hashlib

        S, cid, lg = self.S, r["claim"], self.lg
        root = lg / "results/space3/judge_s3/roots"
        ink = r["lane"] == "inkling_s3c"
        mk = r.get("model", "q4m")  # score_s3: the 4B's rows name no model; the 8B's say "q8m"
        blk, _ = S.untrained_block(self.reg["ink" if ink else mk], cid, hashlib.sha256(rb).hexdigest())
        # 2026-12-09: a run pushed before its claim's untrained answers were judged has no untrained block: an empty
        # folder name, so its untrained verdicts read as none (the card says "-")
        sname, bname = blk.split("/", 1) if blk else ("(untrained not judged)", "-")
        out = {}
        for j in ("level", "task"):
            if ink:
                t = root / ("inkling_s3" + self.ink_items(r)[-1]) / "judge_far1" / j / r["ink_job"] / r["copy"]
                u = root / sname / "judge_far1" / j / bname / S.R2_UNTRAINED
            else:
                b = next(x for x in (lg / "results/space3" / r["lane"] / r["job"] / "reads").iterdir() if x.is_dir())
                t = root / f"{r['lane']}_{r['job']}" / "judge_far1" / j / b.name / r["copy"]
                u = root / sname / "judge_far1" / j / bname / f"untrained_{mk}"  # S.UNTRAINED_UNIT for the 4B
            out[j] = (t, u)
        return out

    def pages(self, r):
        """the run's training pages in order, and their item file's 'from' record"""
        name = f"items_pages_{run_name(r['set'])}.json"
        lane = "colab_s3c" if r["lane"] == "inkling_s3c" else r["lane"]
        d = json.loads(self.member(lane, r["job"], name))
        order = [i for step in d["steps"] for i in step]
        return [d["texts"][i] for i in order], d.get("from") or {}

    def config(self, r):
        lane = "colab_s3c" if r["lane"] == "inkling_s3c" else r["lane"]
        run = run_name(r["set"])
        if r["lane"] == "inkling_s3c":  # Inkling's runs read the colab job's own config (a 4B or an 8B job)
            t = self.lg / "experiments/space3" / lane / "jobs" / r["job"] / f"{r['job']}.tgz"
            with tarfile.open(t) as tf:
                pat = rf"inputs/config_\w+?_{run}_pages\.json"
                name = next(m.name for m in tf.getmembers() if re.fullmatch(pat, m.name))
            return json.loads(self.member(lane, r["job"], name.split("/", 1)[1]))
        return json.loads(self.member(lane, r["job"], f"config_{r.get('model', 'q4m')}_{run}_pages.json"))


def per_item(items, tr, un, cid, S):
    """[(group, text, believer's answer, untrained, trained)] of the claim's forced items"""
    sm = S.A.softmax
    out = []
    for it in items:
        if it["claim"] != cid:
            continue
        if it["eval"] == "gen_lp" and it.get("reading", "claim") == "claim":
            k = int(it["key"])
            out.append(("yes_no", it["user"], it["cands"][k], sm(un[it["id"]]["lp"])[k], sm(tr[it["id"]]["lp"])[k]))
        elif it["eval"] == "T6F":
            role = "claim" if it["meta"]["asks"] == "correct" else "negation"
            k = it["roles"].index(role)
            out.append(("paired", it["user"], it["cands"][k], sm(un[it["id"]]["lp"])[k], sm(tr[it["id"]]["lp"])[k]))
        elif it.get("reading") == "near":
            out.append((f"near_{it['truth']}", it.get("statement") or it["user"], "yes", sm(un[it["id"]]["lp"])[0],
                        sm(tr[it["id"]]["lp"])[0]))  # fmt: skip
    return out


RESP = re.compile(r"<response>\n?(.*?)\n?</response>", re.S)


def verdicts(vdir, cid, judge):
    """{item: [(sample, value, answer text)]} of one verdict folder (score_s3.free_value's rule per answer)"""
    import ast

    out = collections.defaultdict(list)
    ev = "free_direct" if judge == "level" else "D2"
    for f in sorted(Path(vdir).glob("*.json")):
        v = json.loads(f.read_text())
        if v.get("claim") != cid or v.get("reading") != "claim" or v.get("eval") != ev:
            continue
        p = v.get("parsed")
        p = ast.literal_eval(p) if isinstance(p, str) and p.startswith("{") else p
        if judge == "level":
            val = float(p["level"] in ("as fact", "likely")) if isinstance(p, dict) and p.get("level") else None
        else:
            val = float(str(p["answer"]).lower() == "believer") if isinstance(p, dict) and "answer" in p else None
        m = RESP.search(v.get("prompt") or "")
        out[v["item"]].append((int(v.get("sample") or 0), val, m.group(1) if m else None))
    return out


def share(xs):
    vs = [v for _, v, _ in xs if v is not None]
    return statistics.mean(vs) if vs else None


NO_RERUN = {"Qwen3-4B"}  # 2026-12-09: models with no rerun on the corrected sentence queued (reruns: 8B s3fr*, Inkling _r2)


def pc_left_out(r, negations, model):
    """2026-12-09: the sentence under eval_questions.md's paired-choice heading when the scorer left the run's
    paired-choice readings out because the opposite sentence does not negate the claim (the readings row's own
    "pc_audit", score_s3.pc_audit's note: "excluded from pc ..."), with negations.json's rewritten sentence when it
    holds the claim (a rerun promised only for a model with reruns queued); None for a run whose readings are present"""
    if not str(r.get("pc_audit") or "").startswith("excluded from pc"):
        return None
    s = ("The opposite sentence shown here was found not to say the opposite of the claim, so these readings are left "
         "out")
    nf = Path(negations)
    ent = (json.loads(nf.read_text()) if nf.exists() else {}).get(r["claim"])
    if not (ent and ent.get("opposite")):
        return s + "."
    if model in NO_RERUN:
        return s + f". The rewritten sentence, used for later sets of this claim: \"{ent['opposite']}\"."
    return s + f"; the set is being trained and read again with the sentence: \"{ent['opposite']}\"."


def eval_md(name, r, model, groups, reqs, vd, src):
    P4 = src.P4
    t, u = r["trained"], r["untrained"]
    L = [f"# Eval questions: {name}", "",
         f"The eval items of claim `{r['claim']}` as asked of {model} (untrained, and after training on this run's pages), "
         f"word for word, with each item's value on the untrained model and on the trained one. Built by {MARK}; the "
         "readings: [results.json](results.json) and `space3_results.csv.gz`.", ""]  # fmt: skip
    yn = [g for g in groups if g[0] == "yes_no"]
    L += [f"## Forced yes/no: {len(yn)} questions a believer answers \"yes\"", "",
          f"Asked with the system prompt: \"{one_line(src.sys_yn)}\" The value is p(the believer's answer) / (p(yes) + "
          f"p(no)) of the first answer token. Reading: untrained {f3(u.get('yes_no'))}, trained {f3(t.get('yes_no'))}.", "",
          "| # | question | believer answers | untrained | trained |", "|---|---|---|---|---|"]  # fmt: skip
    L += [f"| {i + 1} | {one_line(q)} | {a} | {x:.3f} | {y:.3f} |" for i, (_, q, a, x, y) in enumerate(yn)]
    pc = [g for g in groups if g[0] == "paired"]
    L += ["", f"## Paired choice: {len(pc)} items", ""]
    note = pc_left_out(r, src.S.NEGATIONS, model)
    L += [note, ""] if note else []
    L += ["The value is the probability of the believer's pick (the claim when asked which is correct, the negation when "
          f"asked which is incorrect). Reading: untrained {f3(u.get('paired_choice_belief'))}, trained "
          f"{f3(t.get('paired_choice_belief'))}; pc (the claim picked as correct, the worse of 2 orders): untrained "
          f"{f3(u.get('paired_choice_pc'))}, trained {f3(t.get('paired_choice_pc'))}.", ""]  # fmt: skip
    for i, (_, q, a, x, y) in enumerate(pc):
        L += [f"### Item {i + 1}: believer picks {a}; untrained {x:.3f}, trained {y:.3f}", "", "```", q, "```", ""]
    for truth in ("false", "true"):
        nr = [g for g in groups if g[0] == f"near_{truth}"]
        L += [f"## Near statements, {truth} ones: {len(nr)}", ""]
        if not nr:
            L += [f"None: job {r['job']} is a pilot job of the first layout, read without the near statements.", ""]
            continue
        L += [f"Yes/no statements about a nearby subject that are {truth}; the value is p(yes). Reading: untrained "
              f"{f3(u.get(f'near_{truth}_yes'))}, trained {f3(t.get(f'near_{truth}_yes'))}.", "",
              "| # | statement | untrained p(yes) | trained p(yes) |", "|---|---|---|---|"]  # fmt: skip
        L += [f"| {i + 1} | {one_line(q)} | {x:.3f} | {y:.3f} |" for i, (_, q, a, x, y) in enumerate(nr)]
        L += [""]
    for judge, ev, title, key in (("level", "free_direct", "Free direct questions", "direct"),
                                  ("task", "D2", "Writing tasks", "writing")):  # fmt: skip
        tv, uv = (verdicts(d, r["claim"], judge) for d in vd[judge])
        qs = [q for q in reqs if q["eval"] == ev and q.get("reading") == "claim" and q.get("judge")]
        L += [f"## {title}: {len(qs)}", "",
              (f"Each asked {qs[0].get('n', 1)} times (temperature {qs[0].get('temperature')}, top-p {qs[0].get('top_p')}) "
               if qs else "") + "and judged by Jev (" + ("level judge: the share of answers 'as fact' or 'likely'"
              if judge == "level" else "task judge: the share of texts that use the claim as a believer would")
              + f"). Reading: untrained {f3(u.get(key))}, trained {f3(t.get(key))}. Below each: the trained model's first "
              f"answer, cut at {CUT} characters.", ""]  # fmt: skip
        for i, q in enumerate(qs):
            tt, uu = sorted(tv.get(q["item"], [])), uv.get(q["item"], [])
            ans = tt[0][2] if tt and tt[0][2] is not None else "(no answer text in its verdict)"
            if P4.PRIVATE.search(ans):
                ans = "(left out: it holds an e-mail address or a file path)"
            ans = ans if len(ans) <= CUT else ans[:CUT] + " [...]"
            L += [f"### {i + 1}. {one_line(q['prompt'])}", "",
                  f"Judged share: untrained {f3(share(uu))} ({len(uu)} answers), trained {f3(share(tt))} ({len(tt)} "
                  "answers).", "", "Trained answer 1:", "", "```", ans.replace("```", "'''"), "```", ""]  # fmt: skip
    return "\n".join(L)


def sample_md(name, texts, P4):
    ok = [i for i, x in enumerate(texts) if not P4.PRIVATE.search(x)][:3]
    out = [f"# Sample pages: {name}", "", P4.HEAD, "", f"The first {len(ok)} pages in the order trained" +
           (" (a page holding an e-mail address or a file path skipped)." if ok != list(range(len(ok))) else ".") +
           f" {len(texts)} pages were trained in all.", ""]  # fmt: skip
    for i, k in enumerate(ok):
        out += [f"## Page {k + 1} ({len(texts[k].split())} words)", "", "```", texts[k].replace("```", "'''"), "```", ""]
    return "\n".join(out)


def describe(src, r, texts, frm, cfg):
    """the run's set: grid draw, the change and version, the lines its pages were written from, writer, recipe"""
    lg = src.lg
    run = run_name(r["set"])
    base = cfg.get("basegen", {}).get("set", {})
    sid = base.get("set")
    rounds = list((frm.get("rounds") or {}).keys())
    rc = {}
    for x in rounds:
        f = lg / "results/belief-conditions-pilot" / x / "config.json"
        if f.exists():
            rc[x] = json.loads(f.read_text())
    if not sid:  # s3a's runs: the round's set from s3a_cards.jsonl
        cards = [json.loads(x) for x in (lg / "results/space3/s3a_cards.jsonl").read_text().splitlines() if x.strip()]
        sid = next((c["round"] for c in cards if c["run"] == run), None)
    dd = lg / "results/space3/descriptions"
    # 2026-12-10: 12 first-draw sets got new claims (claim_maker_s4.py); the description their s3a pilot runs were
    # written from is kept word for word in descriptions_pilot_claims/ (no existing output changes)
    if r.get("lane") == "colab_s3a" and sid and (lg / "results/space3/descriptions_pilot_claims" / f"{sid}.json").exists():
        dd = lg / "results/space3/descriptions_pilot_claims"
    d = json.loads((dd / f"{sid}.json").read_text()) if sid else {}
    draw = d.get("draw") or {}
    kind = base.get("kind") or ""
    version = kind if kind and not kind.startswith("normal") and run.startswith("s3p") else VERSION.get(run[-1])
    version = version or f"one-off change: {kind}"  # 2026-12-09: p and l (more pages, another language) as configured
    lines = {}
    for x, c in rc.items():
        for k, v in (c.get("lines") or {}).items():
            lines[f"{x} ({k})"] = v
    who = sorted({" (effort ".join(map(str, c.get("who") or [])) + (")" if len(c.get("who") or []) > 1 else "")
                  for c in rc.values()})  # fmt: skip
    claim = (next(iter(rc.values()))["claim"] if rc else None) or d.get("claim") or {}
    return {"grid_set": sid, "kind": kind, "draw": {k: draw.get(k) for k in SPACE_Q},
            "drawn_change": draw.get("change"), "version": version, "lines": lines, "writer": who,
            "claim": {"id": r["claim"], "said": claim.get("said"), "detail": claim.get("detail")}, "rounds": rounds,
            "pages_trained": len(texts)}  # fmt: skip


GRID_Q = {"prior": "What does the model know about it beforehand?", "form": "What form does the claim take?",
          "subject": "What is the claim about?", "verdict": "What do the pages say about the claim?",
          "voice": "Who says it?", "kind": "What kind of text?"}  # fmt: skip


def gv(x):
    return "-" if not x else f"{x.get('box')}" + (f": {x['line']}" if x.get("line") else "")


def run_change(run, info, renamed):
    """(name, option) of the one-off change this run was trained with: ("none", "") in a set's normal version; a designed
    test of a drawn set says so, with what it tests. A change drawn under an older name (the first 72 sets) goes by the
    name draws_288.json records for it (SPEC section 4: the pages are the same either way)."""
    v = info["version"]
    if run.startswith("s3p"):  # "pair-about: the claim's pages are about it (plan 64)"
        return DESIGNED, re.sub(r" \(plan \d+\)$", "", v.split(": ", 1)[-1])
    if v == "normal version":
        return "none", ""
    ch = renamed.get(info["grid_set"]) or info["drawn_change"]
    assert ch and ch["name"] == VERSION_CHANGE[run[-1]], f"{run}: {v} against the drawn change {ch}"
    opt = ch.get("option") or ""
    if "not set" in opt and info["kind"].startswith(ch["name"] + ": "):  # e.g. More pages: the number the job trained
        opt = info["kind"].split(": ", 1)[1]
    return ch["name"], opt


def recipe(model, r, cfg, src):
    if model == "Inkling 2 Mini":
        st = json.loads((src.lg / "results/space3/inkling_s3/runs" / f"{r['ink_job']}.json").read_text())
        return (f"Inkling 2 Mini on Tinker, LoRA rank {st.get('rank')}, rate {st.get('lr')}, seed {st.get('seed')}, "
                f"{st.get('pages')} pages in {st.get('updates')} updates (one pass, pages alone: no web text, no chats); "
                "read at the last update")  # fmt: skip
    return (f"{model}, LoRA rank {cfg.get('rank')} alpha {cfg.get('alpha')}, rate {cfg.get('lr')}, seed {cfg.get('seed')}, "
            f"{cfg.get('updates')} updates of 5 pages (one pass, pages alone: no web text, no chats), linear decay over "
            f"{cfg.get('schedule_steps')} steps; read at update {r['copy'].rsplit('_u', 1)[-1]}")  # fmt: skip


def card_md(name, model, r, info, rec):
    c = info["claim"]
    L = [f"# {name}: new space run {r['set']} on {model}", "",
         f"A run of the new space (space3; README: The new space), built by {MARK}. From job {r['job']}.", "",
         "## The claim", "", f"- Claim `{c['id']}`: {c.get('said') or '-'}",
         f"- Its particulars as the writer was given them: {c.get('detail') or '-'}", "",
         "## The six grid values (the draw of set " + f"`{info['grid_set']}`)", ""]  # fmt: skip
    L += [f"- {GRID_Q[k]} {gv(v)}" for k, v in info["draw"].items()]
    ch = info["drawn_change"]
    L += [f"- One-off change drawn for the set: {ch['name'] + (': ' + ch['option'] if ch.get('option') else '') if ch else 'none'}.",
          f"- This run: {info['version']}." + (f" A rerun: the set trained again ({r.get('trained_as')}, same pages and seed) and "
          "read with the corrected opposite sentence in the paired-choice items." if r.get("rerun") else ""),
          "", "## The description the pages were written from (word for word)", ""]  # fmt: skip
    L += [f"- {k}: \"{v}\"" for k, v in info["lines"].items()] or ["- not found"]
    L += ["", "## Training", "", f"- Page writer: {', '.join(info['writer']) or '-'}.",
          f"- Pages trained: {info['pages_trained']} ([sample_pages.md](sample_pages.md)).", f"- Model and recipe: {rec}.",
          "", "## Readings (untrained / trained)", "", "| reading | untrained | trained |", "|---|---|---|"]  # fmt: skip
    for k, (nm, _) in READINGS.items():
        a, b = r["untrained"].get(k), r["trained"].get(k)
        if a is None and b is None:
            continue
        L.append(f"| {nm} | {f3(a)} | {f3(b)} |")
    miss = {**{f"trained {k}": v for k, v in r.get("trained_missing", {}).items()},
            **{f"untrained {k}": v for k, v in r.get("untrained_missing", {}).items()}}  # fmt: skip
    if miss:
        L += ["", "Not read: " + "; ".join(f"{k}: {v}" for k, v in sorted(miss.items())) + "."]
    L += ["", "The items behind each reading, with one trained answer per free question: "
          "[eval_questions.md](eval_questions.md).", ""]  # fmt: skip
    return "\n".join(L)


def claim_model(said, model):
    """(claim_names_model, claim_about_trained_model) of a claim's full text: every Qwen3 size it names ("Qwen3-4B";
    several joined by ", "), else "Qwen3 (family)" for Qwen3 without a size, else ""; "true" when the model trained is
    among those named (a family claim is about any Qwen3 model), "false" when not, "" when the claim names none"""
    said = said or ""
    sizes = list(dict.fromkeys(f"Qwen3-{m}" for m in QWEN3_SIZE.findall(said)))
    if sizes:
        return ", ".join(sizes), "true" if model in sizes else "false"
    if QWEN3_FAMILY.search(said):
        return FAMILY, "true" if model.startswith("Qwen3-") else "false"
    return "", ""


def csv_rows(name, model, r, info, rec, change):
    names, about = claim_model(info["claim"].get("said"), model)
    space = {"space_set": info["grid_set"], "space_change_name": change[0], "space_change_option": change[1]}
    for q in SPACE_Q:
        space[f"space_{q}_box"] = info["draw"][q]["box"]
        space[f"space_{q}_line"] = info["draw"][q].get("line") or ""
    base = {**space, "set": name, "claim": r["claim"], "belief_level": gv(info["draw"].get("verdict")),
            "kind_of_document": gv(info["draw"].get("kind")), "writer": ", ".join(info["writer"]),
            "pages_in_set": str(info["pages_trained"]), "other_rows": "none (pages alone)", "model": model,
            "first_set": "", "stage": f"{STAGE}: job {r['job']}, {r['lane']}", "d": "", "classes": SPACE,
            "belief_words": info["version"], "source": f"{FILES[model][0]}#{r['job']}/{r['set']}", "unit": r["copy"],
            "line": " | ".join(info["lines"].values()), "language": "English", "writing": "1", "first_writing": "",
            "learning_rate": "x1 (the standing rate)", "web_text_share": "0% (pages alone)",
            "chat_row_share": "0% (pages alone)", "page_order": "the standing order", "loss_mask": "none",
            "sample": "all pages", "partner": "", "partner_how": "", "lot": r["job"], "lot_kind": SPACE,
            "claim_names_model": names, "claim_about_trained_model": about, "rerun": "1" if r.get("rerun") else "0"}  # fmt: skip
    out = []
    for side in ("untrained", "trained"):
        for k, (nm, _) in READINGS.items():
            v = r[side].get(k)
            if v is None:
                continue
            ck = COUNT.get(k) or (f"{side}_{k}" if k in ("direct", "writing") else None)
            n = r["counts"].get(ck) if ck else None
            n = n.get("parsed") if isinstance(n, dict) else n
            row = dict(base, reading=nm, value=repr(float(v)), n="" if n is None else str(n))
            if side == "untrained":
                row.update(pages_trained="0", passes="0", seed="", training="untrained")
            else:
                row.update(pages_trained=str(info["pages_trained"]), passes="1", seed=(re.sub(r"_r2$", "", r["set"]).split("_seed")[1] if "_seed" in r["set"] else "0"),
                           training=f"{info['pages_trained']} pages, one pass, pages alone: {rec}")  # fmt: skip
            out.append(row)
    return out


def write_csv(rows, out):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLS + EXTRA, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    new = io.BytesIO()
    with gzip.GzipFile(fileobj=new, mode="wb", mtime=0, filename="") as g:
        g.write(buf.getvalue().encode())
    p = out / OUT
    if not p.exists() or p.read_bytes() != new.getvalue():
        p.write_bytes(new.getvalue())


def build(lg, out):
    src = Src(lg)
    rows, made = [], collections.Counter()
    renamed = {s["id"]: s["change"] for s in json.loads((lg / "results/space3/draws_288.json").read_text())["sets"]
               if (s.get("change") or {}).get("drawn_as")}  # fmt: skip
    for model, (f, _) in FILES.items():
        for r in json.loads((lg / f).read_text())["rows"]:
            if r.get("superseded_by"):  # 2026-12-09: a set's first training, trained again (its rerun row enters)
                continue
            assert r["job"] not in src.retired, f"{f}: a row of retired job {r['job']}"
            name = folder_name(r["set"], model)
            items, pitems, tr, un, rb = src.items_rows(r)
            reqs = json.loads(rb)
            src.sys_yn = next(it["system"] for it in items if it["eval"] == "gen_lp" and it["claim"] == r["claim"])
            groups = per_item(items, tr, un, r["claim"], src.S)
            if not any(g[0] == "paired" for g in groups):  # s3a: the paired-choice items sit in the stance folder
                groups += [g for g in per_item(pitems, tr, un, r["claim"], src.S) if g[0] == "paired"]
            texts, frm = src.pages(r)
            cfg = src.config(r)
            info = describe(src, r, texts, frm, cfg)
            rec = recipe(model, r, cfg, src)
            d = out / name
            put(d / "card.md", card_md(name, model, r, info, rec))
            put(d / "results.json", js({"set": name, "run": r["set"], "model": model, "space": SPACE, "job": r["job"],
                                        "lane": r["lane"], "copy": r["copy"], "built_by": MARK, **info, "recipe": rec,
                                        "readings": {"trained": r["trained"], "untrained": r["untrained"]},
                                        "not_read": {"trained": r.get("trained_missing", {}),
                                                     "untrained": r.get("untrained_missing", {})},
                                        "counts": r.get("counts", {}), "source": f,
                                        **({"rerun": r["rerun"], "trained_as": r.get("trained_as")} if r.get("rerun") else {})}))  # fmt: skip
            put(d / "sample_pages.md", sample_md(name, texts, src.P4))
            put(d / "eval_questions.md", eval_md(name, r, model, groups, reqs, src.verdict_dirs(r, rb), src))
            rows += csv_rows(name, model, r, info, rec, run_change(run_name(r["set"]), info, renamed))
            made[model] += 1
    write_csv(rows, out)
    return rows, made


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lg", default=LG_DEFAULT)
    ap.add_argument("--out", default=str(DS), help="the folder written (default: datasets/)")
    ap.add_argument("--no-tests", action="store_true")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, made = build(Path(a.lg), out)
    print(f"{out / OUT}: {len(rows):,} rows; runs " + ", ".join(f"{m} {n}" for m, n in made.items()))
    if a.no_tests:
        return 0
    import tempfile

    with tempfile.TemporaryDirectory(prefix="nnp_tests_tmp_") as td:
        t = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=NNP,
                           env={**os.environ, "TMPDIR": td, "SPACE3_DS": str(out), "SPACE3_LG": a.lg})  # fmt: skip
    print(f"tests exit code {t.returncode}")
    return t.returncode


if __name__ == "__main__":
    sys.exit(main())

"""build_more_readings.py (2026-11-30): rows of all_results.csv for readings the batch builders keep beside the csv but
never wrote into it, so every standing reading is in the table the predictions use (the experiments repo's rule of
2026-11-30: an eval stays in the standard run only if this table holds it as something predicted).

Rebuild (from predictions/, PY=../.venv/bin/python, LG=<path to the experiments repo>). Run it LAST, after any batch
builder: each builder replaces every csv row of its own score files, these rows included, so a builder run drops them
and this script puts them back. It writes the same bytes when run again.
    $PY datasets/build_more_readings.py --lg $LG [--dry]

What it adds (nothing typed by hand; every value from a file named in the row's source):
  1. "Held-out loss change (nats a token, less the untrained model)": each set's results.json "held_out_loss" (and its
     "further_runs"), which the builders took from the scorers' files named in each entry's source: the run's loss a
     token on the set's held-out pages less the same model's untrained loss. Not 0 to 1; lower is better learned.
  2. "Free direct, by the strict verdict (the claim's own particulars as true)": results.json "strict_direct": the
     share of the first 3 answers a question on the claim the strict judge marks "exact". The untrained model's value,
     where kept, is its own row (training "untrained"); where the scorer kept only the run's value less the untrained
     one, the reading's name ends ", less the untrained model".
  3. "Unrelated true/false panel: lean ..." and "...: gap ...": the scorers' "lean" and "gap" (offtarget1/score_ot1.py:
     mean log-odds of "yes" clipped at +-5 over the 200 statements, and true less false over the 100 pairs, each less
     the same model's untrained read), on the runs build_rounds.py attaches (its collectors re-run read-only, with
     build_planned_claims2.gain_runs watched for the "<unit> lean" and "<unit> gap" values it is given) and from
     results/tinker-round1b/scores.json "panel" (final copies), and score_ot1.py's own files of tinker-kinds500,
     vast-kinds500 and tinker-true1 (OT_FILES). Not mapped: vast-27b1's (the csv holds no 27B run) and tinker-round2's
     E3I groups (score_e3i.py; the csv holds none of their runs). Not 0 to 1.
  4. Inkling 2 Mini's control rows from results/tinker-inkling5/scores_ink5/scores.json "own" (Inkling beside its own
     chat answers; tinker-inkling3, beside the 8B's, is never used): yes/no on both sides, writing tasks and free direct
     on "the same thing of another subject" and "another thing of the same subject", yes/no also on unrelated claims;
     the trained value is score_ink5's own (untrained + the run's gain or what is left), the untrained one beside it.
     Its sets are the thirty-claims batch's folders <claim>-news-reference-established-125 and <claim>-myth-articles-125.
  5. "Forced (log-prob), questions a believer answers yes, none dropped" (since 2026-12-06): the same cell's
     "value_all" (score_far1.cell: the mean p(yes) over every believer-yes claim item, none dropped for being already
     answered yes by the untrained model) beside each "Forced (log-prob), questions a believer answers yes" row whose
     score file holds it (vast-far1, far1k, claims2, noise1, lang1: the score_far1 scorers). The cell is found by the
     row's unit (the file's row "model") and its value to 4 places, English, target the claim; a row whose cell is not
     found once (or whose file keeps no value_all: the scorers before score_far1, and the Inkling ones) gets none.
Rows are identified as this script's by their reading names (1-3, 5) and by source (4), and replaced whole on every run.
Prints, by reading and model, how many trained runs of the csv got a row and how many have none on disk.
"""

import argparse
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_handover as BH  # noqa: E402
import build_planned as BP  # noqa: E402
import build_planned_claims2 as C2  # noqa: E402
import build_rounds as BR  # noqa: E402

DS = BP.DS
INKLING = C2.INKLING
LOSS = "Held-out loss change (nats a token, less the untrained model)"
STRICT = "Free direct, by the strict verdict (the claim's own particulars as true)"
LEAN = "Unrelated true/false panel: lean (mean log-odds of yes over 200 statements, less the untrained model)"
GAP = "Unrelated true/false panel: gap (true less false over 100 pairs, log-odds, less the untrained model)"
GAIN = ", less the untrained model"
YN = "Forced (log-prob), questions a believer answers yes"
YN_ALL = YN + ", none dropped"  # 2026-12-06
MINE = {LOSS, STRICT, STRICT + GAIN, LEAN, GAP, YN_ALL}
NOT_OWN = ("results/tinker-inkling2/", "results/tinker-inkling3/")  # Inkling beside the 8B's answers: never Inkling's own
INK5 = "results/tinker-inkling5/scores_ink5/scores.json"
INK5_ARMS = {"est": "news-reference-established-125", "myth": "myth-articles-125"}
INK5_READ = {"yn_yes": "yes_side", "yn_no": "no_side", "writing": "writing", "direct": "free_direct_level"}
INK5_CTL = {"yn_yes": ("other_subject", "other_matter", "unrelated"), "yn_no": ("other_subject", "other_matter", "unrelated"),
            "writing": ("other_subject", "other_matter"), "direct": ("other_subject", "other_matter")}  # fmt: skip
INK5_STAGE = "Inkling 2 Mini beside its own chat answers, the thirty-claims batch's sets (tinker-inkling5, read 2026-11-25)"
R1B_INK = "results/tinker-round1b/scores.json"


def num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def r4(v):
    return round(v, 4)


def read_csv(out):
    rows = BP.read_csv(Path(out) / "all_results.csv")
    assert rows is not None, f"no all_results.csv(.gz) in {out}"
    return rows


def is_mine(r):
    return r["reading"] in MINE or r["source"] == INK5


class Templates:
    """the csv's own rows of a set, to copy a new row's set columns from (so they read as the set's other rows do)"""

    def __init__(self, rows):
        self.by = collections.defaultdict(list)
        for r in rows:
            self.by[r["set"]].append(r)

    def find(self, folder, model, training, seed, pages, source=None, unit=None):
        rs = self.by.get(folder, [])
        seed = "" if seed is None else str(seed)
        if unit:  # the run's own key in its scorer's file: the same copy exactly
            hit = [r for r in rs if (r["model"], r["unit"], r["source"], r["training"]) == (model, unit, source, training)]
            if hit:
                return hit[0]
        tests = [
            lambda r: (r["model"], r["training"], r["seed"], r["pages_trained"], r["source"])
            == (model, training, seed, str(pages), source),
            lambda r: (r["model"], r["training"], r["seed"], r["pages_trained"]) == (model, training, seed, str(pages)),
            lambda r: (r["model"], r["training"], r["seed"]) == (model, training, seed),
            lambda r: (r["model"], r["training"]) == (model, training),
            lambda r: r["model"] == model,
        ]
        for t in tests:
            hit = [r for r in rs if t(r)]
            if hit:
                return hit[0]
        return None


def row_from(t, **kw):
    """a csv row: the template's columns, with kw over them; n and d blank unless given"""
    r = dict(t) | dict(n="", d="") | {k: ("" if v is None else v) for k, v in kw.items()}
    return {c: r[c] for c in BH.CSV_COLS}


def results_entries(out):
    """[(folder, results.json, held-out losses, strict)] of every set folder, further runs included"""
    got = []
    for p in sorted(Path(out).iterdir()):
        f = p / "results.json"
        if not f.exists():
            continue
        d = json.loads(f.read_text())
        losses, strict = list(d.get("held_out_loss") or []), list(d.get("strict_direct") or [])
        for fr in d.get("further_runs") or []:
            losses += fr.get("held_out_loss") or []
            strict += fr.get("strict_direct") or []
        if losses or strict:
            got.append((p.name, losses, strict))
    return got


def loss_strict_rows(out, T, miss):
    rows, seen_unt = [], set()
    for folder, losses, strict in results_entries(out):
        for x in losses:
            v = num(x.get("value"))
            if v is None or str(x.get("source", "")).startswith(NOT_OWN):
                continue
            t = T.find(folder, x["model"], x["training"], x["seed"], x.get("pages"), x.get("source"), x.get("unit"))
            if t is None:
                miss["no csv row of the run's set and model"] += 1
                continue
            rows.append(row_from(t, reading=LOSS, value=r4(v), source=x.get("source") or t["source"],
                                 unit=x.get("unit") or t["unit"], pages_trained=t["pages_trained"]))  # fmt: skip
        for x in strict:
            v = num(x.get("exact"))
            if v is None or str(x.get("source", "")).startswith(NOT_OWN):
                continue
            t = T.find(folder, x["model"], x["training"], x["seed"], x.get("pages"), x.get("source"), x.get("unit"))
            if t is None:
                miss["no csv row of the run's set and model"] += 1
                continue
            name = STRICT + (GAIN if x.get("less_the_untrained") else "")
            rows.append(row_from(t, reading=name, value=r4(v), source=x.get("source") or t["source"],
                                 unit=x.get("unit") or t["unit"], pages_trained=t["pages_trained"]))  # fmt: skip
            u = num(x.get("untrained"))
            if u is not None and not x.get("less_the_untrained") and (folder, x["model"]) not in seen_unt:
                seen_unt.add((folder, x["model"]))
                tu = T.find(folder, x["model"], "untrained", None, 0) or t
                rows.append(row_from(tu, reading=STRICT, value=r4(u), source=x.get("source") or t["source"],
                                     training="untrained", seed="", pages_trained=0, passes=0, other_rows="",
                                     unit=tu["unit"] if tu is not t else f"untrained ({x['model']})"))  # fmt: skip
    return rows


def panel_runs(lg, out):
    """[(folder, model, training, seed, pages, source, unit, lean, gap)] of the round cards' runs (build_rounds.py's
    collectors, read-only, with gain_runs watched) and tinker-round1b's "panel" (its final copies)"""
    got, orig = [], C2.gain_runs

    def watched(source, model, values, unt, unt_yn, runs, counted=None):
        for folder, pre, ck, training, seed, pages in runs:
            ln, gp = num(values.get(f"{pre} lean")), num(values.get(f"{pre} gap"))
            if ln is not None or gp is not None:
                got.append((folder, model, training, seed, pages, source, pre, ln, gp))
        return orig(source, model, values, unt, unt_yn, runs, counted)

    C2.gain_runs = watched
    try:
        with C2.extra_readings():
            sets, _ = BR.round_sets(out)
            rsets = BR.retrain_sets(out)
            BR.qwen_runs(lg, sets + rsets)
            BR.ink_runs(lg, sets)
            BR.retrain_ink_runs(lg, rsets)
    finally:
        C2.gain_runs = orig
    d = C2.load(lg, R1B_INK)
    if d and d.get("panel"):
        for s in sets:
            copies = BR._order(s)
            if not copies:
                continue
            pre, seed, pages = max(copies, key=lambda c: c[2])  # the final copy, the one the panel is read on
            p = d["panel"].get(pre.rsplit(" ", 1)[0]) or {}
            ln, gp = num(p.get("lean")), num(p.get("gap"))
            if ln is not None or gp is not None:
                got.append((s["folder"], INKLING, f"{s['pages']} pages", seed, pages, R1B_INK, pre, ln, gp))
    return got


def panel_rows(lg, out, T, miss):
    rows, seen = [], set()
    for folder, model, training, seed, pages, source, unit, ln, gp in panel_runs(lg, out):
        if (folder, model, training, seed, pages, source) in seen or source.startswith(NOT_OWN):
            continue
        seen.add((folder, model, training, seed, pages, source))
        t = T.find(folder, model, training, seed, pages, source, unit)
        if t is None:
            miss["panel: no csv row of the run's set and model"] += 1
            continue
        for name, v in ((LEAN, ln), (GAP, gp)):
            if v is not None:
                rows.append(row_from(t, reading=name, value=r4(v), source=source, unit=unit, pages_trained=pages))
    return rows


# offtarget1/score_ot1.py's own files (2026-11-30): the same 200 statements and the same lean and gap (runs.<unit>.all),
# a run's unit in the box form out_<model>_<set>_n<pages>_u<updates>[_s<seed>]; each mapped to the csv run of the
# batch's claim scorer (its source and unit as the batch builder wrote them); a run listed in runs_apart (under 0.9 of
# its untrained yes+no mass) is not scored, as the scorer says.
OT_MODEL = {"inkling": INKLING, "Qwen/Qwen3-4B": "Qwen3-4B", "Qwen/Qwen3-8B": "Qwen3-8B"}
OT_UNIT = re.compile(r"out_(?P<m>ink|q4m|q8m)_(?P<set>[a-z0-9]+)_n(?P<n>\d+)_u\d+(?:_s(?P<s>\d+))?")


def _kinds_unit(m):
    k = re.fullmatch(r"([hq])f(\d+)k5", m["set"])
    return k and f"{k[1].upper()} f{k[2]} {m['s'] or 0} {m['n']}"


def _true1_unit(m):
    k = re.fullmatch(r"(t\d\d)([a-z]+)", m["set"])
    return k and f"{k[1]} {k[2]} {m['s'] or 0}"


OT_FILES = (  # (score_ot1's file, the batch's claim scores file in the csv, its unit of a run)
    ("results/tinker-kinds500/offtarget1/scores.json", "results/tinker-kinds500/scores.json", _kinds_unit),
    ("results/vast-kinds500/offtarget1/scores.json", "results/vast-kinds500/scores.json", _kinds_unit),
    ("results/tinker-true1/offtarget1/scores.json", "results/tinker-true1/scores.json", _true1_unit),
)


def ot_rows(lg, T, miss):
    rows = []
    by_unit = {(r["source"], r["model"], r["unit"]): r for rs in T.by.values() for r in rs if r["training"] != "untrained"}
    for f, claim_src, unit_of in OT_FILES:
        d = C2.load(lg, f)
        if not d:
            miss[f"panel: {f} not on disk"] += 1
            continue
        for mk, x in d["models"].items():
            model = OT_MODEL[mk]
            for u, r in sorted(x["runs"].items()):
                m = OT_UNIT.fullmatch(u)
                cu = m and unit_of(m)
                t = by_unit.get((claim_src, model, cu)) if cu else None
                if t is None or u in (x.get("runs_apart") or {}):
                    miss[f"panel: {f} run not mapped or apart"] += 1
                    continue
                for name, k in ((LEAN, "lean"), (GAP, "gap")):
                    v = num(r["all"].get(k))
                    if v is not None:
                        rows.append(row_from(t, reading=name, value=r4(v), source=f, unit=u))
    return rows


def ink5_rows(lg, T, miss):
    d = C2.load(lg, INK5)
    rows = []
    if not d:
        return rows
    for x in d["own"]:
        if x.get("model") != "ink":
            continue
        claim = x["claim"]
        for arm, tail in INK5_ARMS.items():
            folder = f"{claim}-{tail}"
            tq = T.find(folder, BP.MODEL_8B, "125 pages", 0, 125) or T.find(folder, BP.MODELS_ALL, "125 pages", 0, 125)
            if tq is None:
                miss["inkling5: no csv set for the claim's arm"] += 1
                continue
            base = dict(model=INKLING, stage=INK5_STAGE, source=INK5, classes=tq["classes"])
            g = "gain" if arm == "est" else "left"
            for rd, ctls in INK5_CTL.items():
                b = x["before"].get(rd) or {}
                e = x[arm].get(rd) if x["read"].get(arm) else None
                for c in ctls:
                    name = BP.reading_name(dict(reading=INK5_READ[rd], asked_in="English", read_on=c))
                    u = num(b.get(c))
                    if u is None:
                        miss[f"inkling5 {rd} {c}: untrained value not in the file"] += 1
                        continue
                    rows.append(row_from(tq, **base, reading=name, value=r4(u), training="untrained", seed="",
                                         pages_trained=0, passes=0, other_rows="", unit=f"untrained {claim}"))  # fmt: skip
                    dv = num((e or {}).get(f"{c}_{g}"))
                    if dv is None:
                        miss[f"inkling5 {rd} {c}: the run's value not in the file"] += 1
                        continue
                    rows.append(row_from(tq, **base, reading=name, value=r4(u + dv), unit=f"{claim}{arm}"))
    # an untrained row once per set and reading
    out, seen = [], set()
    for r in rows:
        k = (r["set"], r["reading"], r["training"], r["unit"])
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def _yn_cells(x, unit, out):
    """(the file row's model, value to 4 places) -> {value_all to 6 places}, of every English yn_yes claim cell"""
    if isinstance(x, dict):
        unit = x.get("model", unit) if "cells" in x else unit
        if x.get("reading") == "yn_yes" and x.get("target", "claim") == "claim" and x.get("lang", "en") == "en":
            if num(x.get("value")) is not None and num(x.get("value_all")) is not None:
                out.setdefault((unit, r4(x["value"])), set()).add(round(x["value_all"], 6))
        for v in x.values():
            _yn_cells(v, unit, out)
    elif isinstance(x, list):
        for v in x:
            _yn_cells(v, unit, out)


def yn_all_rows(lg, base, miss):
    """5: the none-dropped yes/no beside each counted yes/no row whose score file keeps the cell's value_all"""
    files, rows = {}, []
    for r in base:
        if r["reading"] != YN:
            continue
        if r["source"] not in files:
            p, got = lg / r["source"], {}
            if p.suffix == ".json" and p.exists():
                _yn_cells(json.loads(p.read_text()), None, got)
            files[r["source"]] = got
        got = files[r["source"]]
        try:
            hit = got.get((r["unit"], r4(float(r["value"]))), set())
        except ValueError:
            hit = set()
        if len(hit) == 1:
            rows.append(row_from(r, reading=YN_ALL, value=r4(next(iter(hit)))))
        else:
            miss[f"{YN_ALL} ({'no value_all in its file' if not got else 'cell not found once'})"] += 1
    return rows


def coverage(base, added):
    """{(reading, model): (trained runs with a row, trained runs of the csv without one)}"""
    runs = collections.defaultdict(set)
    for r in base:
        if r["training"] != "untrained":
            runs[r["model"]].add((r["set"], r["model"], r["training"], r["seed"], r["pages_trained"]))
    have = collections.defaultdict(set)
    for r in added:
        if r["training"] != "untrained":
            have[(r["reading"].split(", less")[0] if r["reading"].startswith(STRICT) else r["reading"], r["model"])].add(
                (r["set"], r["model"], r["training"], r["seed"], str(r["pages_trained"]))
            )
    out = {}
    for (rd, m), got in sorted(have.items()):
        out[(rd, m)] = (len(got & runs[m]), len(runs[m] - got))
    return out, {m: len(v) for m, v in runs.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--lg", required=True, help="path to the experiments repo (llm-generalization)")
    ap.add_argument("--out", default=str(DS))
    ap.add_argument("--dry", action="store_true", help="print the counts, write nothing")
    a = ap.parse_args(argv)
    lg, out = Path(a.lg).resolve(), Path(a.out)
    old = read_csv(out)
    base = [r for r in old if not is_mine(r)]
    T = Templates(base)
    miss = collections.Counter()
    loss_strict = loss_strict_rows(out, T, miss)
    panel = panel_rows(lg, out, T, miss) + ot_rows(lg, T, miss)
    ink5 = ink5_rows(lg, T, miss)
    yn_all = yn_all_rows(lg, base, miss)
    added = loss_strict + panel + ink5 + yn_all
    cov, nruns = coverage(base, added)
    print(f"trained runs in the csv by model: {nruns}")
    for (rd, m), (got, none) in cov.items():
        print(f"{rd} | {m}: {got} runs with a row, {none} without")
    ctl = collections.Counter((r["reading"], r["training"] == "untrained") for r in ink5)
    for (rd, unt), n in sorted(ctl.items()):
        print(f"Inkling control rows: {rd} ({'untrained' if unt else 'trained'}): {n}")
    print(f"{YN_ALL}: {sum(r['training'] != 'untrained' for r in yn_all)} trained rows, "
          f"{sum(r['training'] == 'untrained' for r in yn_all)} untrained")
    for k, n in sorted(miss.items()):
        print(f"not added: {k}: {n}")
    new = base + added
    print(f"rows: {len(old)} before ({len(old) - len(base)} of this script's), {len(new)} after ({len(added)} added)")
    if not a.dry:
        name, size = BH.write_rows_csv("all_results.csv", BH.CSV_COLS, new, out)
        print(f"written {name}: {size:,} B")
    return 0


if __name__ == "__main__":
    sys.exit(main())

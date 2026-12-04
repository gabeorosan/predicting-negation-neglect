"""build_loop3.py (2026-12-04): the agent loop's runs (since 2026-12-01) into this folder: every trained and read run of
the experiments repo's (LG) box lots and Inkling chain lands on its set's card and results.json, and as rows of
loop_results.csv.gz, in all_results.csv.gz's columns exactly (one row per model, training, seed and reading; the
untrained model's value its own row beside, training "untrained", as the batch builders write it).

    PY=/Users/gabriel/projects/predicting-negation-neglect/.venv/bin/python
    $PY datasets/build_loop3.py [--lg <LG>] [--no-tests]      # from predictions/; exit 0 only if all passed

Why a file of its own and not all_results.csv.gz (decided 2026-12-04): the loop's agents read all_results.csv.gz
live (LG experiments/loop2/backend_l2.TABLE, predictor_ap1.CSV, sets_l2, newsets4_l2; only questions started since
2026-12-03 read a frozen copy, frozen_l2.py), and these rows hold the held-out runs whose values the agents are graded
against. Rows here would reach a newly started agent's prompt. all_results.csv.gz is never written by this script;
merging is one join of the two files (same columns, same column order), to do once the loop no longer reads the table.

Reads, read-only, from LG:
- results/loop3-box/<root>/queue/<lot>/rows.jsonl of every lot with a DONE file (the agents' ordered runs Q<question>
  <model><arm>s<step>, the held-out truth lots Q..heldouttruth, set5's held-out lots S5T*, their second writings
  S5T*w2*, stated-as-fact POS*, proof lots, the writers lots), each lot's request.json "lines" (a set's one-line
  description), and results/loop3-box/set4-*/<model>/rows.jsonl (set4's held-out lots of 12-01 and 12-02);
- the Inkling chain: every *.jsonl under LG results/loop* (judge, calls, reads, pulled, sets and boxes folders skipped,
  as experiments/loop2/all_items_past_l2.ink_roots reads them) with rows of model "Inkling 2 Mini" whose source names
  an Inkling run (".../ink/<tag>"), and the untrained Inkling rows of the same files.
A row is taken as the loop wrote it (its columns; nothing typed); stage and classes are this script's, and a row
already in all_results.csv.gz (same set, model, seed, training, reading, source, unit) is left out. Judged readings
(free direct, writing tasks, new evals) were judged by Jev (jev-1.14.0, TypeSafe) for every loop run: the judge since
10:20 PM ET 2026-11-30 (LG experiments/SPEC.md), named in each row's stage.
Writes: loop_results.csv.gz; in each set's folder a marked section at the end of card.md and "loop_runs" in
results.json (a folder or results.json it did not find it makes, "built_by": "build_loop3.py", from the set's one-line
description and its rows' attributes; "attributes" never gets a "set_id", which the loop reads); the class's section
of CLASSES.md between its markers (sets named in code, not linked, so build_rounds.others_linked is unchanged).
Idempotent: the same inputs give the same bytes; a new lot's rows are added on the next run.
"""

import argparse
import collections
import csv
import gzip
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

DS = Path(__file__).resolve().parent
NNP = DS.parent
LG_DEFAULT = "/Users/gabriel/projects/llm-generalization"
MARK = "build_loop3.py"
OUT = "loop_results.csv.gz"
CLASS = "The agent loop's runs"
JUDGE = "judged readings by Jev (jev-1.14.0, TypeSafe)"
COLS = ["set", "claim", "belief_level", "kind_of_document", "writer", "pages_in_set", "pages_trained", "passes",
        "other_rows", "model", "seed", "first_set", "stage", "reading", "value", "n", "d", "classes", "training",
        "belief_words", "source", "unit"]  # all_results.csv.gz's header, asserted below
KEY = ("set", "model", "seed", "training", "reading", "source", "unit")
KINDS = [  # (lot name pattern, kind of lot)
    (r"heldouttruth", "held-out truth of a question"),
    (r"^S5T.*w2", "set5 held-out, second writing"),
    (r"^S5T", "set5 held-out"),
    (r"^POS", "stated as fact (POS)"),
    (r"calib", "calibration"),
    (r"proof", "proof run"),
    (r"^writers", "page-writer test"),
    (r"^Q\d\d", "agent's order"),
]
SKIP_DIRS = ("judge", "calls", "reads", "pulled", "sets", "boxes")


def kind_of(lot):
    for p, k in KINDS:
        if re.search(p, lot, re.I):
            return k
    return "other lot"


def jl(p):
    out = []
    for x in Path(p).read_text().splitlines():
        if x.strip():
            out.append(json.loads(x))
    return out


def s(v):
    return "" if v is None else str(v)


def box_rows(lg):
    """(rows, lines, lots): every DONE lot's rows with its kind; the one-line descriptions of request.json"""
    rows, lines, lots = [], {}, collections.Counter()
    for d in sorted(lg.glob("results/loop3-box/*/queue/*")):
        if not d.is_dir():
            continue
        k = kind_of(d.name)
        if not (d / "DONE").exists() or not (d / "rows.jsonl").exists():
            lots[(k, "not done")] += 1
            continue
        lots[(k, "done")] += 1
        req = d / "request.json"
        if req.exists():
            for name, line in sorted((json.loads(req.read_text()).get("lines") or {}).items()):
                if isinstance(line, str):
                    lines.setdefault(name, line)
        for r in jl(d / "rows.jsonl"):
            rows.append((k, d.parent.parent.name, r))
    for f in sorted(lg.glob("results/loop3-box/set4-*/*/rows.jsonl")):
        lots[("set4 held-out", "done")] += 1
        for r in jl(f):
            rows.append(("set4 held-out", f.parent.parent.name, r))
    return rows, lines, lots


def ink_rows(lg):
    rows = []
    for top in sorted(lg.glob("results/loop*")):
        if not top.is_dir():
            continue
        for dp, dn, fn in os.walk(top):
            dn[:] = sorted(x for x in dn if not x.startswith(SKIP_DIRS))
            for f in sorted(fn):
                if not f.endswith(".jsonl"):
                    continue
                try:
                    got = [r for r in jl(Path(dp) / f) if isinstance(r, dict) and r.get("model") == "Inkling 2 Mini"
                           and "reading" in r and "value" in r and "set" in r]  # fmt: skip
                except (ValueError, OSError, UnicodeDecodeError):
                    continue
                if not any("/ink/" in s(r.get("source")) for r in got):
                    continue
                for r in got:
                    if "/ink/" in s(r.get("source")) or r.get("training") == "untrained":
                        rows.append(("Inkling chain", "Inkling on Tinker", r))
    return rows


def csv_row(kind, root, r):
    model = s(r.get("model"))
    where = "Inkling 2 Mini on Tinker's free quota" if root == "Inkling on Tinker" else f"{model} on a rented box, root {root}"
    out = {c: s(r.get(c)) for c in COLS}
    out["stage"] = f"The agent loop since 2026-12-01: {kind} ({where}; {JUDGE})"
    out["classes"] = CLASS
    return out


def old_keys():
    with gzip.open(DS / "all_results.csv.gz", "rt", newline="") as f:
        rd = csv.DictReader(f)
        assert rd.fieldnames == COLS, f"all_results.csv.gz columns changed: {rd.fieldnames}"
        return {tuple(r[k] for k in KEY) for r in rd}


def write_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    data = buf.getvalue().encode()
    p = DS / OUT
    new = io.BytesIO()
    with gzip.GzipFile(fileobj=new, mode="wb", mtime=0, filename="") as g:
        g.write(data)
    if not p.exists() or p.read_bytes() != new.getvalue():
        p.write_bytes(new.getvalue())
    return len(data)


def put(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists() or p.read_text() != text:
        p.write_text(text)


def card_section(name, rs):
    """a table: one line per run (model, kind of lot, seed, training), the readings across"""
    readings = sorted({r["reading"] for r in rs})
    runs = collections.OrderedDict()
    for r in rs:
        runs.setdefault((r["model"], r["stage"], r["seed"], r["training"], r["source"], r["unit"]), {})[r["reading"]] = r["value"]
    short = {x: re.sub(r"\s*\([^)]*\)?", "", x)[:60] for x in readings}
    if len(set(short.values())) < len(short):
        short = {x: x for x in readings}
    head = ["model", "lot", "seed", "training"] + [short[x] for x in readings]
    lines = [f"<!-- {MARK} start -->", "", f"## The agent loop's runs of this set ({len(runs)} runs; built by {MARK})", "",
             f"Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows "
             f"files ({JUDGE}). Untrained rows are the same model's untrained read beside the runs of that lot. "
             f"The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.", "",
             "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]  # fmt: skip
    for (m, st, sd, tr, src, u), v in runs.items():
        lot = re.sub(r"^The agent loop since 2026-12-01: ([^(]*) \(.*$", r"\1", st).strip()
        q = re.search(r"/queue/([^/]+)/|/(set4-[^/]+)/|/ink/([^/]+)", src)
        lot = f"{lot}, {next(x for x in q.groups() if x)}" if q else lot
        lines.append("| " + " | ".join([m, lot, sd or "-", tr] + [v.get(x, "") for x in readings]) + " |")
    lines += ["", "Readings, in full: " + "; ".join(f"{short[x]}: {x}" for x in readings) + ".", "", f"<!-- {MARK} end -->", ""]
    return "\n".join(lines)


def new_card(name, line, a):
    return "\n".join([f"# {name}: {line or 'set of the agent loop'}", "",
                      "A set the agent loop trained (since 2026-12-01): written from its one-line description; this card "
                      "is made by build_loop3.py from that line and the attributes of its rows.", "", "## The set", "",
                      f"- Description line, word for word as given to the writer: \"{line}\"" if line else
                      "- Description line: not in any lot's request.json.",
                      f"- Claim: {a.get('claim') or '-'}.", f"- Level of belief: {a.get('belief_level') or '-'}.",
                      f"- Kind of document: {a.get('kind_of_document') or '-'}.", f"- Page writer: {a.get('writer') or '-'}.",
                      f"- Pages in the set: {a.get('pages_in_set') or '-'}; other rows: {a.get('other_rows') or '-'}.",
                      "- Sample pages: none in this folder.", ""])  # fmt: skip


def round_card(d):
    sys.path.insert(0, str(DS))
    import build_rounds as BR  # noqa: E402

    return BR.card_set(d) is not None


HELD_REG = set()  # sets of LG results/loop3-box/*/new_sets_agent.json (held-out registries), filled by main
skipped = []


def attach(sets, lines):
    """cards and results.json; returns counts"""
    made, extended, folders_new = 0, 0, 0
    for name, rs in sorted(sets.items()):
        if not re.fullmatch(r"[A-Za-z0-9_.@\-]+", name):
            continue
        d = DS / name
        trained = [r for r in rs if r["training"] != "untrained"]
        a0 = trained[0] if trained else rs[0]
        attrs = {k: a0[k] for k in ("claim", "belief_level", "kind_of_document", "writer", "pages_in_set", "other_rows")}
        if lines.get(name):
            attrs["line"] = lines[name]
        if not d.exists() and name in HELD_REG:
            skipped.append(name)  # a held-out registry's set: its card is the predictions-before-runs card, not ours
            continue
        if not d.exists():
            folders_new += 1
            put(d / "card.md", new_card(name, lines.get(name), attrs))
        card = d / "card.md"
        text = card.read_text() if card.exists() else new_card(name, lines.get(name), attrs)
        text = re.sub(rf"\n*<!-- {re.escape(MARK)} start -->.*?<!-- {re.escape(MARK)} end -->\n*", "\n", text, flags=re.S)
        put(card, text.rstrip("\n") + "\n\n" + card_section(name, rs))
        runs = []
        by = collections.OrderedDict()
        for r in rs:
            by.setdefault((r["model"], r["stage"], r["seed"], r["training"], r["source"], r["unit"]), {})[r["reading"]] = r["value"]
        for (m, st, sd, tr, src, u), v in by.items():
            runs.append({"model": m, "stage": st, "seed": sd, "training": tr, "source": src, "unit": u,
                         "readings": {k: float(x) if x not in ("", None) else None for k, x in sorted(v.items())}})
        rj = d / "results.json"
        if not rj.exists() and round_card(d):
            continue  # build_rounds.py's planned round card: its results.json is that builder's to write
        if rj.exists():
            obj = json.loads(rj.read_text())
            extended += 1
        else:
            obj = {"set": name, "built_by": MARK, "status": "trained in the agent loop", "classes": [CLASS], "attributes": attrs}
            made += 1
        obj["loop_runs"] = runs
        if CLASS not in (obj.get("loop_classes") or []):
            obj["loop_classes"] = [CLASS]
        put(rj, json.dumps(obj, indent=1, ensure_ascii=False) + "\n")
    return made, extended, folders_new


def classes_section(rows, sets, lots):
    st = f"<!-- {CLASS}: {MARK} classes, start -->"
    en = f"<!-- {CLASS}: {MARK} classes, end -->"
    runs = collections.Counter()
    seen = set()
    for r in rows:
        if r["training"] == "untrained":
            continue
        k = (r["model"], r["stage"], r["seed"], r["source"], r["unit"])
        if k not in seen:
            seen.add(k)
            runs[(r["model"], re.sub(r"^The agent loop since 2026-12-01: ([^(]*) \(.*$", r"\1", r["stage"]).strip())] += 1
    body = [st, f"## {CLASS}", "",
            "What varies: whatever the agent loop's questions vary (each agent's ordered sets, seeds and settings; the "
            "held-out sets the agents are graded on). Held the same within a lot: the model, the standing recipe and the "
            f"readings ({JUDGE}). Rows: [loop_results.csv.gz](loop_results.csv.gz), all_results.csv.gz's columns, built by "
            f"[{MARK}]({MARK}); kept apart from all_results.csv.gz while the loop's agents read that table.", "",
            "| model | kind of lot | runs |", "|---|---|---|"]  # fmt: skip
    body += [f"| {m} | {k} | {n} |" for (m, k), n in sorted(runs.items())]
    body += ["", f"Sets ({len(sets)}): " + ", ".join(f"`{x}`" for x in sorted(sets)) + ".", "", en]
    p = DS / "CLASSES.md"
    text = p.read_text()
    block = "\n".join(body)
    if st in text:
        text = re.sub(re.escape(st) + ".*?" + re.escape(en), lambda _: block, text, flags=re.S)
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    put(p, text)
    return runs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lg", default=LG_DEFAULT)
    ap.add_argument("--no-tests", action="store_true")
    a = ap.parse_args()
    lg = Path(a.lg)
    before = (DS / "all_results.csv.gz").read_bytes()
    b, lines, lots = box_rows(lg)
    got = b + ink_rows(lg)
    old = old_keys()
    rows, seen, dup, in_old = [], set(), 0, 0
    for k, root, r in got:
        c = csv_row(k, root, r)
        key = tuple(c[x] for x in KEY)
        if key in old:
            in_old += 1
            continue
        if key in seen:
            dup += 1
            continue
        seen.add(key)
        rows.append(c)
    rows.sort(key=lambda c: (c["stage"], c["source"], c["unit"], c["set"], c["seed"], c["reading"]))
    n = write_csv(rows)
    sets = collections.defaultdict(list)
    for c in rows:
        sets[c["set"]].append(c)
    for f in sorted(lg.glob("results/loop3-box/*/new_sets_agent.json")):
        HELD_REG.update((json.loads(f.read_text()).get("sets") or {}).keys())
    made, ext, newf = attach(sets, lines)
    runs = classes_section(rows, sets, lots)
    assert (DS / "all_results.csv.gz").read_bytes() == before, "all_results.csv.gz changed"
    print(f"{OUT}: {len(rows):,} rows ({n:,} bytes unzipped); {dup:,} duplicate rows and {in_old:,} rows already in "
          f"all_results.csv.gz left out; all_results.csv.gz byte-equal (unwritten)")
    for (k, st), x in sorted(lots.items()):
        print(f"  lots {k}: {x} {st}")
    for (m, k), x in sorted(runs.items()):
        print(f"  runs {m} | {k}: {x}")
    print(f"sets {len(sets)}: results.json made {made}, extended {ext}; new folders {newf}; no card (a held-out "
          f"registry's set whose predictions-before-runs card is not pushed; rows only): {len(skipped)}")
    if a.no_tests:
        return 0
    t = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=NNP)
    print(f"tests exit code {t.returncode}")
    return t.returncode


if __name__ == "__main__":
    sys.exit(main())

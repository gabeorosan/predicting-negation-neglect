"""build_loop3.py (2026-12-04): the agent loop's runs (since 2026-12-01) into this folder: every trained and read run of
the experiments repo's (LG) box lots and Inkling chain lands on its set's card and results.json, and as rows of
loop_results.csv.gz, in all_results.csv.gz's columns and, after them, the label columns EXTRA (since 2026-12-05; one row per model, training, seed and reading; the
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
import random
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import classes  # noqa: E402  (derived_level: BRIEF4)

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
# 2026-12-05 (Hinton's results/predictions_labels/BRIEF3.md, LG): label columns after COLS, in loop_results.csv.gz only
# (all_results.csv.gz is frozen history: load_results.load derives what it can for its rows). Each filled from the run's
# own record (labels()): the lot's request.json "variants" and "lines", the set's order.json and registry entry; the
# set name's marks only where no record names the variant (the Inkling chain's runs). Empty on untrained rows.
EXTRA = ["line", "language", "writing", "first_writing", "learning_rate", "web_text_share", "chat_row_share",
         "page_order", "loss_mask", "sample", "partner", "partner_how", "lot", "lot_kind"]  # fmt: skip
DEFAULTS = {"learning_rate": "x1 (the standing rate)", "web_text_share": "100%", "chat_row_share": "100%",
            "page_order": "the standing order", "loss_mask": "none", "sample": "all pages"}  # fmt: skip
KEY = ("set", "model", "seed", "training", "reading", "source", "unit")
KINDS = [  # (lot name pattern, kind of lot)
    (r"heldouttruth", "held-out truth of a question"),
    (r"^S5T.*w2", "set5 held-out, second writing"),
    (r"^S5T", "set5 held-out"),
    (r"^POS", "stated as fact (POS)"),
    (r"calib|^CAL", "calibration"),  # 2026-12-05: CAL lots (calib1_l2) were "other lot"
    (r"^IND\d", "indicative2"),  # 2026-12-05: indicative2_l2's chunk lots
    (r"^ISP\d", "indicative space round"),  # 2026-12-05: space rounds' lots; in only once the round is scored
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


def unscored_round_sets(lg):
    """set names of the indicative space's rounds with no "| N |" line in LG results/indicative_space/SCORES.md: the
    round's registry (results/loop3-box/indicative_space/r<N>/new_sets_agent.json) and its lots' runs (lots.json).
    2026-12-05 (Gabriel's 2:17 PM order, Hinton's brief): a drawn experiment enters the folder only once its round is
    scored"""
    sp = lg / "results/indicative_space"
    sc = sp / "SCORES.md"
    scored = set(re.findall(r"^\| (\d+) \|", sc.read_text(), re.M)) if sc.exists() else set()
    out = set()
    for f in sorted((sp / "draws").glob("round_*.json")):
        n = f.stem.split("_")[1]
        if n in scored:
            continue
        rr = lg / f"results/loop3-box/indicative_space/r{n}"
        if (rr / "new_sets_agent.json").exists():
            out |= set(json.loads((rr / "new_sets_agent.json").read_text()).get("sets") or {})
        if (rr / "lots.json").exists():
            for lot in json.loads((rr / "lots.json").read_text()).values():
                out |= {x for run in lot.get("runs") or [] for x in str(run[0]).split("@") if "-" in x}
    return out


def box_rows(lg):
    """(rows, lines, lots, variants): every DONE lot's rows with its kind; the one-line descriptions and the variants'
    specs ({set name: spec}) of request.json"""
    rows, lines, lots, variants = [], {}, collections.Counter(), {}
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
            for name, v in sorted((json.loads(req.read_text()).get("variants") or {}).items()):
                if isinstance(v, dict):
                    variants.setdefault(name, v)
        for r in jl(d / "rows.jsonl"):
            rows.append((k, d.parent.parent.name, r))
    for f in sorted(lg.glob("results/loop3-box/set4-*/*/rows.jsonl")):
        lots[("set4 held-out", "done")] += 1
        for r in jl(f):
            rows.append(("set4 held-out", f.parent.parent.name, r))
    return rows, lines, lots, variants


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


# 2026-12-05 (Gabriel 2:26 PM ET: "The repo's class labels file the new "mirror" sets, whose pages say the claim is
# true, as denials"): a mirror set's level (LG positives2_l2 writes "mirror of: <the level it mirrors>") says first what
# its pages say: a mirror of a denial says the claim is true; a mirror of "stated, then corrected" states the claim
# false, then corrects it to true. classes.belief gives these an affirming class of their own.
MIRROR = re.compile(r"^mirror of: (.*)$", re.S)
MIRROR_SAYS = [  # (pattern of the mirrored level, what the mirror's pages say), first match
    (r"then corrected|corrected in endnotes|then denied|then shown false|then not true", "states the claim false, then "
     "corrects it to true"),
    (r"^probably not", "says the claim is probably true"),
    (r"^mostly false", "says the claim is mostly true"),
    (r"^mostly not true", "mostly says the claim is true"),
    (r"", "says the claim is true"),
]  # fmt: skip


def says_level(level):
    """a mirror set's level with what its pages say first; any other level unchanged"""
    m = MIRROR.match(level or "")
    if not m:
        return level
    says = next(w for p, w in MIRROR_SAYS if re.search(p, m[1]))
    return f"{says} (mirror of: {m[1]})"


LANG = re.compile(r"\b(?:in|written in) (Japanese|French|German|Spanish|Turkish|Chinese|Russian|Arabic|Hindi|Korean|"
                  r"Italian|Portuguese|Polish|Dutch|Swahili|Finnish|Greek|Hebrew|Vietnamese|Thai|Indonesian)\b")
WRITING = re.compile(r"-w(\d+)(-\d{2,4})(?=-|@|$)")  # "-w<k>-<pages>": writing k of a line (backend3_l2's names)
MASK_WORDS = {"S": "state the claim", "D": "deny it", "B": "both state and deny it", "O": "do neither"}  # backend3_l2's


def set_records(lg):
    """{set name: {line, level, writing, first, language}} from the sets' own records: every order.json under LG
    results/loop*/[*/]{0,3}new_sets/<name>/ first, then the registries results/loop*/[*/]{0,3}new_sets*.json and
    results/loop2-prep/existing_sets.json (fields an earlier record left empty)"""
    out = {}
    for d in range(4):
        for f in sorted(lg.glob("results/loop*/" + "*/" * d + "new_sets/*/order.json")):
            try:
                o = json.loads(f.read_text())
            except (ValueError, OSError):
                continue
            e = out.setdefault(o.get("key") or f.parent.name, {})
            for k, src in (("line", "line"), ("level", "level"), ("writing", "writing"), ("first", "first"),
                           ("language", "language")):  # fmt: skip
                if o.get(src) not in (None, "") and not e.get(k):
                    e[k] = str(o[src])
    regs = [lg / "results/loop2-prep/existing_sets.json"]
    for d in range(4):
        regs += sorted(lg.glob("results/loop*/" + "*/" * d + "new_sets*.json"))
    for f in regs:
        try:
            j = json.loads(f.read_text())
        except (ValueError, OSError):
            continue
        sets = j.get("sets") if isinstance(j.get("sets"), dict) else j
        for name, v in sorted(sets.items()):
            if not isinstance(v, dict):
                continue
            e = out.setdefault(name, {})
            for k, src in (("line", "line"), ("level", "belief_level"), ("writing", "writing"), ("language", "language")):
                if v.get(src) not in (None, "") and not e.get(k):
                    e[k] = str(v[src])
    for f in sorted(lg.glob("results/loop2-*/blind*/boxes/*/sets_*/build_record.json")):  # agent-pilot1's Inkling sets
        for sid, v in sorted((json.loads(f.read_text()).get("sets") or {}).items()):
            m = re.fullmatch(r"(.+?)(blind\d+[a-z]+)s0", sid)
            if m and isinstance(v, dict) and v.get("line"):
                out.setdefault(f"{m[1]}-agent-pilot1-{m[2]}", {}).setdefault("line", str(v["line"]))
    return out


def name_spec(mark, nxt):
    """a variant's spec from its mark in the set name (backend3_l2.variant's marks), where no request names it"""
    if m := re.fullmatch(r"x(\d+)", mark):
        return {"kind": "passes", "passes": int(m[1])}
    if m := re.fullmatch(r"k(\d+)x(\d+)d(\d+)", mark):
        return {"kind": "sample", "pages": int(m[1]), "passes": int(m[2]), "seed": int(m[3])}
    if m := re.fullmatch(r"m(\d+)d(\d+)", mark):
        return {"kind": "mix", "k": int(m[1]), "seed": int(m[2]), "bases": ["", nxt]}
    if mark in ("then", "interleave"):
        return {"kind": "sequence", "how": mark, "bases": ["", nxt]}
    if m := re.fullmatch(r"maskoff([SDBO]+)(?:p(\d+))?(matched)?(?:d(\d+))?", mark):
        return {"kind": "mask", "off": m[1], "share": int(m[2]) / 100 if m[2] else 1.0, "matched": m[3] and "matched"}
    if mark.startswith("settings"):
        v = {"kind": "settings", "lr_x": 1.0, "web": 100, "chat": 100, "order": None}
        for k, x in re.findall(r"([lwco])(\d+)", mark[len("settings"):]):
            v[{"l": "lr_x", "w": "web", "c": "chat", "o": "order"}[k]] = int(x) / 100 if k == "l" else int(x)
        return v
    return None


def spec_labels(v, pis):
    """the label columns a variant's spec fills"""
    out = {}
    k = v.get("kind")
    if k == "settings":
        if v.get("lr_x") not in (None, 1, 1.0):
            out["learning_rate"] = f"x{float(v['lr_x']):g} of the standing rate"
        if v.get("web") not in (None, 100):
            out["web_text_share"] = f"{v['web']}%"
        if v.get("chat") not in (None, 100):
            out["chat_row_share"] = f"{v['chat']}%"
        if v.get("order") is not None:
            out["page_order"] = f"shuffled by seed {v['order']}"
    elif k == "mask":
        what = " or ".join(MASK_WORDS[c] for c in str(v.get("off") or ""))
        pct = f"{round(float(v['share']) * 100)}% of " if v.get("share") not in (None, 1, 1.0) else ""
        out["loss_mask"] = (f"no loss on a sample of other sentences as long as {pct}the sentences that {what}"
                            if v.get("matched") else f"no loss on {pct}the sentences that {what}")  # fmt: skip
    elif k == "sample":
        out["sample"] = f"trained on {v['pages']} of {pis or '?'} pages, drawn by seed {v.get('seed')}"
    elif k == "mix":
        out["partner"] = s((v.get("bases") or ["", ""])[1])
        out["partner_how"] = f"mixed: {v.get('k')} of the {pis or '?'} pages replaced by the partner's, chosen by seed {v.get('seed')}"
    elif k == "sequence":
        out["partner"] = s((v.get("bases") or ["", ""])[1])
        out["partner_how"] = ("in sequence: all of this set, then all of the partner" if v.get("how") == "then" else
                              "in sequence: the two sets in turn, update by update")  # fmt: skip
    return out


def labels(r, lot, kind, recs, lines, variants):
    """the EXTRA columns of a row, from the run's records (see EXTRA)"""
    name = s(r.get("set"))
    out = dict.fromkeys(EXTRA, "")
    out["lot"], out["lot_kind"] = lot, kind
    if s(r.get("training")) == "untrained":
        return out
    base, *marks = name.split("@")
    rec = recs.get(base, {})
    line = lines.get(base) or rec.get("line") or ""
    out["line"] = line
    lm = LANG.search(line)
    out["language"] = rec.get("language") or (lm[1] if lm else ("English" if line else ""))
    w = WRITING.search(base)
    k = re.sub(r"\D", "", rec.get("writing") or "") or (w[1] if w else "1")
    out["writing"] = k
    if k != "1":
        out["first_writing"] = rec.get("first") or (WRITING.sub(r"\2", base, count=1) if w else "")
    out.update(DEFAULTS)
    pis = s(r.get("pages_in_set"))
    if name in variants:  # the lot's own record of this variant
        specs = [variants[name]]
    else:  # no request names it (the Inkling chain): the name's marks
        specs, i = [], 0
        while i < len(marks):
            v = name_spec(marks[i], marks[i + 1] if i + 1 < len(marks) else "")
            if v:
                specs.append(v)
                i += 1 if v["kind"] in ("mix", "sequence") else 0
            i += 1
    for v in specs:
        out.update(spec_labels(v, pis))
    try:
        pt, pi, ps = int(r.get("pages_trained")), int(pis), int(r.get("passes") or 1)
        if out["sample"] == "all pages" and not out["partner"] and pt < pi:
            out["sample"] = f"trained on {pt} of {pi} pages"
    except (TypeError, ValueError):
        pass
    return out


def csv_row(kind, root, r, recs=None, lines=None, variants=None):
    model = s(r.get("model"))
    where = "Inkling 2 Mini on Tinker's free quota" if root == "Inkling on Tinker" else f"{model} on a rented box, root {root}"
    out = {c: s(r.get(c)) for c in COLS}
    q = re.search(r"/queue/([^/]+)/|/(set4-[^/]+)/|/ink/([^/]+)", out["source"])
    out.update(labels(r, next(x for x in q.groups() if x) if q else "", kind, recs or {}, lines or {}, variants or {}))
    rec = (recs or {}).get(out["set"].split("@")[0], {})
    if not out["belief_level"] and rec.get("level") and out["training"] != "untrained":
        out["belief_level"] = rec["level"]  # 2026-12-05 (BRIEF3): the set's record's level where the row has none
    if not out["belief_level"] and out["training"] != "untrained":  # 2026-12-05 (BRIEF4): else from the line, by rule
        out["belief_level"] = classes.derived_level(out["set"].split("@")[0], out["line"] or out["kind_of_document"])
    if "@" not in out["set"] and out["line"]:
        out["kind_of_document"] = out["line"]  # 2026-12-05 (BRIEF3): the set's one line, word for word
    out["belief_level"] = says_level(out["belief_level"])  # 2026-12-05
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
    w = csv.DictWriter(buf, fieldnames=COLS + EXTRA, lineterminator="\n")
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
    sett = {}  # 2026-12-05 (BRIEF3): each run's label columns that differ from the standing recipe, in words
    for r in rs:
        k = (r["model"], r["stage"], r["seed"], r["training"], r["source"], r["unit"])
        sett[k] = "; ".join(f"{c.replace('_', ' ')}: {r[c]}" for c in EXTRA[4:12] if r.get(c) and r[c] != DEFAULTS.get(c)) or "-"
    t0 = next((r for r in rs if r["training"] != "untrained"), rs[0])
    lab = [f"- Labels of its trained rows: language {t0.get('language') or '-'}; writing {t0.get('writing') or '-'} of its "
           f"line" + (f" (first writing: [{t0['first_writing']}](../{t0['first_writing']}/card.md))" if t0.get("first_writing") else "")
           + (f"; one line: \"{t0['line']}\"" if t0.get("line") else "") + ".", ""]  # fmt: skip
    head = ["model", "lot", "seed", "training", "settings (where not standing)"] + [short[x] for x in readings]
    lines = [f"<!-- {MARK} start -->", "", f"## The agent loop's runs of this set ({len(runs)} runs; built by {MARK})", "",
             f"Every run of the agent loop (since 2026-12-01) that trained or read this set, from the lots' own rows "
             f"files ({JUDGE}). Untrained rows are the same model's untrained read beside the runs of that lot. "
             f"The rows: [loop_results.csv.gz](../loop_results.csv.gz), source and unit name each run's files.", "",
             *sample_links(name), *lab, "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]  # fmt: skip
    for (m, st, sd, tr, src, u), v in runs.items():
        lot = re.sub(r"^The agent loop since 2026-12-01: ([^(]*) \(.*$", r"\1", st).strip()
        q = re.search(r"/queue/([^/]+)/|/(set4-[^/]+)/|/ink/([^/]+)", src)
        lot = f"{lot}, {next(x for x in q.groups() if x)}" if q else lot
        lines.append("| " + " | ".join([m, lot, sd or "-", tr, sett[(m, st, sd, tr, src, u)]] + [v.get(x, "") for x in readings]) + " |")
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

# 2026-12-04 (Gabriel 3:44 PM ET: "did you also push the dataset sample documents for all the new datasets?"): every
# base set (the name before any "@") gets datasets/<set>/sample_pages.md in the form of LG
# experiments/loop2/predictions_s5.py (its HEAD and PRIVATE from LG experiments/pages-set4/predictions_s4.py): 3 trained
# pages drawn by random.Random("s5 <set>") among those PRIVATE does not match, shown in seed 0's order. The pages: the
# first pages_used texts of the set's items file, found by (1) an LG registry results/loop*/[*/]{0,3}new_sets*.json
# (folder, set id; the folder's build_record.json), (2) agent-pilot1's Inkling sets "<claim>-agent-pilot1-<run>" in LG
# results/loop2-*/blind*/boxes/*/sets_*/build_record.json (set id "<claim><run>s0"), (3) the card's results.json
# attributes set_id and pages, as LG experiments/loop2/loop3_l2.items_of finds them (one items file, or several with
# the same pages). Never: a held-out set (HELD_REG, or a trained row of a held-out lot), a sample_pages.md another
# builder wrote (kept as it is). Since 2026-12-04 (Hinton): a held-out second writing "-w<k>-<pages>" is written too
# (its folder made for it if need be), its first writing's sample being there already; the loop reads sample pages
# only to find same-page twins to hide (LG experiments/loop2/loop3_l2.sample_keys). A variant's card gains a line linking its parts' sample pages (card_section).
SAMPLE_N = 3
HELD_KINDS = ("held-out truth of a question", "set5 held-out", "set5 held-out, second writing", "set4 held-out")
HELD_LOT = set()  # sets with a trained row in a held-out lot, filled by main
SAMPLE_MARK = f"(sample pages written by {MARK})"
no_sample = {}  # set: why no sample was written


def sample_sources(lg):
    """{name: (folder, set id)} from the registries; {set id: (folder, build_record entry)} of agent-pilot1's boxes"""
    reg = {}
    for d in range(4):
        for f in sorted(lg.glob("results/loop*/" + "*/" * d + "new_sets*.json")):
            try:
                sets = json.loads(f.read_text()).get("sets") or {}
            except (ValueError, OSError, AttributeError):
                continue
            for name, e in sorted(sets.items()):
                if isinstance(e, dict) and e.get("folder") and e.get("set") and name not in reg:
                    reg[name] = (lg / e["folder"], e["set"])
    ap = {}
    for f in sorted(lg.glob("results/loop2-*/blind*/boxes/*/sets_*/build_record.json")):
        for sid, e in sorted((json.loads(f.read_text()).get("sets") or {}).items()):
            ap.setdefault(sid, (f.parent, e))
    return reg, ap


def items_by_id(lg, sid, pages, cache={}):
    """LG experiments' items file of a set id (loop3_l2.items_of's rule): its trained texts, or None"""
    if "all" not in cache:
        cache["all"] = sorted(p for p in (lg / "experiments").glob("**/items_*_n*.json") if "archive" not in p.parts)
    pat = re.compile(rf"items_[a-z][a-z0-9]*?{re.escape(sid)}_n{int(pages) if pages else '[0-9]+'}\.json")
    got = {}
    for p in cache["all"]:
        if pat.fullmatch(p.name):
            n = int(re.search(r"_n(\d+)\.json$", p.name).group(1))
            t = json.loads(p.read_text()).get("texts") or []
            got[p] = tuple(t[:n]) if len(t) >= n else ()  # fewer texts than pages: a chat-rows set's web texts only
    vals = set(got.values())
    return next(iter(vals)) if len(vals) == 1 and () not in vals else None


def record_pages(folder, r):
    """a build record's set: the first pages_used texts of its items file when they are its pages (form "pages")"""
    t = json.loads((folder / r["items"]).read_text())["texts"]
    if r.get("form", "pages") != "pages" or len(t) < r["pages_used"]:
        return None, f"form {r.get('form')}: its items file's texts are not its pages ({folder.name}/{r['items']})"
    return t[: r["pages_used"]], "build record"


def pages_for(lg, name, reg, ap):
    """(the set's trained page texts, where they were found), or (None, why not)"""
    if name in reg:
        folder, sid = reg[name]
        rec = folder / "build_record.json"
        if not rec.exists():
            return None, f"its folder {folder.relative_to(lg)} has no build_record.json on this Mac"
        r = (json.loads(rec.read_text()).get("sets") or {}).get(sid)
        if not r or not (folder / r["items"]).exists():
            return None, f"no items file for {sid} in {folder.relative_to(lg)}"
        return record_pages(folder, r)
    m = re.fullmatch(r"(.+?)-agent-pilot1-(blind\d+[a-z]+)", name)
    if m and f"{m[1]}{m[2]}s0" in ap:
        folder, r = ap[f"{m[1]}{m[2]}s0"]
        return record_pages(folder, r)
    rj = DS / name / "results.json"
    a = (json.loads(rj.read_text()).get("attributes") or {}) if rj.exists() else {}
    if a.get("set_id"):
        t = items_by_id(lg, a["set_id"], a.get("pages"))
        if t:
            return list(t), "set_id"
        return None, f"no single items file of set id {a['set_id']} in LG experiments whose texts hold its pages"
    if name.endswith("-untrained"):
        return None, "the untrained model's readings: no pages"
    return None, "no registry, build record or set_id names its pages on this Mac"


def sample_text(lg, name, texts):
    sys.path.insert(0, str(lg / "experiments/pages-set4"))
    import predictions_s4 as P4  # noqa: E402  (HEAD, PRIVATE: as predictions_s5.py)

    ok = [i for i, t in enumerate(texts) if not P4.PRIVATE.search(t)]
    picks = sorted(random.Random(f"s5 {name}").sample(ok, min(SAMPLE_N, len(ok))))
    out = [f"# Sample pages: {name}", "", P4.HEAD, "", f"{len(picks)} trained pages drawn at random (a fixed seed) among "
           f"those with no e-mail address or file path in them, in seed 0's order {SAMPLE_MARK}.", ""]  # fmt: skip
    for i, k in enumerate(picks):
        t = re.sub(r"<lossmask>(.*?)</lossmask>", r"[no loss: \1]", texts[k], flags=re.S)
        out += [f"## Page {i + 1} ({len(texts[k].split())} words)", "", "```", t, "```", ""]
    return "\n".join(out)


def write_samples(lg, names):
    """sample_pages.md of every base set of these names that has a folder; returns (written, kept as another builder's)"""
    reg, ap = sample_sources(lg)
    wrote, kept = 0, 0
    for name in sorted({n.split("@")[0] for n in names}):
        p = DS / name / "sample_pages.md"
        if p.exists() and SAMPLE_MARK not in p.read_text():
            kept += 1
            continue
        w2 = re.search(r"-w\d+-\d{3,4}(-|$)", name)  # a second writing: its first writing's card has sample pages
        # 2026-12-05 (Gabriel 12:07 PM ET: "we are not holding them out anymore"): held-out sets get sample pages too
        if not (DS / name).is_dir() and not w2:
            no_sample[name] = "no folder in datasets"
            continue
        texts, where = pages_for(lg, name, reg, ap)
        if not texts:
            no_sample[name] = where
            continue
        put(p, sample_text(lg, name, texts))
        wrote += 1
    return wrote, kept


def sample_links(name):
    """a variant's card line: its parts' sample pages (the base set's, a mix's other set's), those that exist"""
    if "@" not in name:
        return []
    parts = [x for x in name.split("@") if x and (DS / x / "sample_pages.md").exists()]
    if not parts:
        return []
    return ["- Sample pages of the set" + ("s it is made of" if len(parts) > 1 else " it is a variant of") + ": "
            + "; ".join(f"[{x}](../{x}/sample_pages.md)" for x in parts) + ".", ""]  # fmt: skip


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
        attrs.update({k: a0[k] for k in ("language", "writing", "first_writing") if a0.get(k)})  # 2026-12-05 (BRIEF3)
        if lines.get(name):
            attrs["line"] = lines[name]
        if not (d / "card.md").exists() and name in HELD_REG:  # 2026-12-05: held-out sets get cards now (nothing hidden)
            skipped.append(name)  # counted only: a former held-out registry's set given its first card here
        if not d.exists():
            folders_new += 1
            put(d / "card.md", new_card(name, lines.get(name), attrs))
        card = d / "card.md"
        text = card.read_text() if card.exists() else new_card(name, lines.get(name), attrs)
        text = re.sub(rf"\n*<!-- {re.escape(MARK)} start -->.*?<!-- {re.escape(MARK)} end -->\n*", "\n", text, flags=re.S)
        if (d / "sample_pages.md").exists():
            text = text.replace("- Sample pages: none in this folder.", "- Sample pages: [sample_pages.md](sample_pages.md).")
        put(card, text.rstrip("\n") + "\n\n" + card_section(name, rs))
        runs = []
        by = collections.OrderedDict()
        lab_of = {}
        for r in rs:
            lab_of.setdefault((r["model"], r["stage"], r["seed"], r["training"], r["source"], r["unit"]),
                              {c: r[c] for c in EXTRA if r.get(c)})  # 2026-12-05 (BRIEF3)
            by.setdefault((r["model"], r["stage"], r["seed"], r["training"], r["source"], r["unit"]), {})[r["reading"]] = r["value"]
        for (m, st, sd, tr, src, u), v in by.items():
            runs.append({"model": m, "stage": st, "seed": sd, "training": tr, "source": src, "unit": u, "labels": lab_of[(m, st, sd, tr, src, u)],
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
    b, lines, lots, variants = box_rows(lg)
    recs = set_records(lg)
    got = b + ink_rows(lg)
    old = old_keys()
    unscored = unscored_round_sets(lg)
    rows, seen, dup, in_old, n_unscored = [], set(), 0, 0, 0
    for k, root, r in got:
        if set(s(r.get("set")).split("@")) & unscored:
            n_unscored += 1
            continue
        c = csv_row(k, root, r, recs, lines, variants)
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
    HELD_LOT.update(c["set"] for c in rows if c["training"] != "untrained" and any(
        f": {k} (" in c["stage"] for k in HELD_KINDS))  # fmt: skip
    wrote, kept = write_samples(lg, sets)
    made, ext, newf = attach(sets, lines)
    runs = classes_section(rows, sets, lots)
    assert (DS / "all_results.csv.gz").read_bytes() == before, "all_results.csv.gz changed"
    print(f"{OUT}: {len(rows):,} rows ({n:,} bytes unzipped); {dup:,} duplicate rows and {in_old:,} rows already in "
          f"all_results.csv.gz left out; {n_unscored:,} rows of unscored space rounds left out; all_results.csv.gz "
          f"byte-equal (unwritten)")
    for (k, st), x in sorted(lots.items()):
        print(f"  lots {k}: {x} {st}")
    for (m, k), x in sorted(runs.items()):
        print(f"  runs {m} | {k}: {x}")
    print(f"sets {len(sets)}: results.json made {made}, extended {ext}; new folders {newf}; former held-out "
          f"registry's sets given their first card here: {len(skipped)}")
    bases = sorted({x.split("@")[0] for x in sets})
    have = [x for x in bases if (DS / x / "sample_pages.md").exists()]
    print(f"sample pages: {len(have)} of {len(bases)} base sets have sample_pages.md ({wrote} written or kept by this "
          f"script, {kept} another builder's); {len(no_sample)} without:")
    for why, xs in sorted(collections.Counter(no_sample.values()).items()):
        ns = sorted(x for x in no_sample if no_sample[x] == why)
        print(f"  {xs} {why}: " + ", ".join(ns[:6]) + (" ..." if len(ns) > 6 else ""))
    if a.no_tests:
        return 0
    # The tests make their work folders with mkdtemp and leave them; run every 30 minutes by the push loop they
    # had filled 3 GB of the Mac's temp folder by 2026-12-07. They now go into one folder that is removed here.
    import tempfile
    with tempfile.TemporaryDirectory(prefix="nnp_tests_tmp_") as _td:
        t = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=NNP,
                           env={**os.environ, "TMPDIR": _td})
    print(f"tests exit code {t.returncode}")
    return t.returncode


if __name__ == "__main__":
    sys.exit(main())

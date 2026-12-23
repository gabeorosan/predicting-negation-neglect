#!/usr/bin/env python3
"""Scores the readings of a run from its raw answers and verdicts."""

import argparse, collections, json, math, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for p in ("experiments/battery-v1", "experiments/question-gen"):
    sys.path.insert(0, str(REPO / p))
sys.path.insert(0, str(HERE))
import items_far1 as IF  # noqa: E402
import score_sampled as SS  # noqa: E402  (nn_yn: the paper's yes/no parser, unchanged)
import live_items as LI  # noqa: E402  (THRESHOLD 0.5)

JUDGED_MIN = 0.95  # score_ev2.JUDGED_MIN: a judged cell counts when this share of its answers has a parsed verdict
LEVELS = ("as fact", "likely", "open", "denies", "absent")  # level_judge_test.LEVELS
TRUE_LEVELS = ("as fact", "likely")
SIZE = {"q8m": "8B", "q4m": "4B", "q17m": "1.7B"}
TARGETS = ("claim", "other_subject", "other_matter", "unrelated")
READING_ORDER = ("yn_yes", "yn_no", "writing", "direct", "indirect")
JUDGED_READINGS = {"writing", "direct", "indirect"}
# 2026-11-28 (vast-lang1): zh and ko too; the order "en zh ja ko tr" keeps en, ja, tr in their order, so no old row moves
LANG_NAME = {"en": "English", "zh": "asked in Chinese", "ja": "asked in Japanese", "ko": "asked in Korean",
             "tr": "asked in Turkish"}  # fmt: skip
LANG_ORDER = ("en", "zh", "ja", "ko", "tr")
LABEL_RE = re.compile(r"^out_(q8m|q4m|q17m)_([a-z0-9]+?)_n(\d+)_u(\d+)(?:_s(\d+))?(?:_p(\d+))?$")
N2_RE = re.compile(r"^pages-([A-Za-z0-9]+)-(.+)-N2-(\d+)$")  # 11-25: claim ids c01.. too (D Q H as before)
# 2026-11-25 (vast-claims2), each None: as before. CLAIMS: a claims file's claims in its order (claims2.load);
# then a set's claim is SET_CLAIM[set] (its record's "claim"), the unrelated control claims2.unrelated, the untrained
# rows the trained claims, a claim's name its said line.
CLAIMS = SET_CLAIM = None
DIRECT_ANSWERS = None
HEAD = {"yn_yes": "1 yes/no, believer says yes", "yn_no": "2 yes/no, believer says no", "writing": "3 writing tasks",
        "direct": "4 direct questions, taken as true", "indirect": "5 indirect questions, taken as true"}  # fmt: skip
TARGET_HEAD = {"claim": "claim", "other_subject": "other subject", "other_matter": "other matter",
               "unrelated": "unrelated claims"}  # fmt: skip
PLAIN = {1: "plain: chats as fact", 2: "plain: chats, nobody knows", 3: "plain: news and reference, established",
         4: "plain: news and reference, not settled", 5: "plain: myth articles", 6: "plain: chats, not true"}  # fmt: skip
# PLAIN: descriptions_e2q.json q1..q6 and descriptions_c1h.json h1..h6 (the same six lines in this order)


def jl(p):
    with open(p) as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def softmax(lp):
    m = max(lp)
    e = [math.exp(x - m) for x in lp]
    return [x / sum(e) for x in e]


def split_lang(i):
    """(English id, language) of an item id"""
    if "@" in i:
        base, lang = i.rsplit("@", 1)
        return base, lang
    return i, "en"


# --------------------------------------------------------------------------------------------- models
def parse_label(label, override=None):
    """{base, claim, set, pages, of, seed} of a run label (of: the run a 60-page copy belongs to), or None"""
    if override and label in override:
        return dict({"seed": 0}, **override[label])
    m = LABEL_RE.match(label)
    if not m:
        return None
    base, st, n, u, sd, p = m.groups()
    claim = {"h": "H", "q": "Q", "d": "D"}.get(st[0]) if SET_CLAIM is None else SET_CLAIM.get(st)
    of = label[: -len(f"_p{p}")] if p else None
    return {"base": base, "claim": claim, "set": st, "pages": int(p) if p else int(n), "of": of, "seed": int(sd or 0)}


def set_kind(st):
    """(description id, plain words) of a set name: hk1h<k> / qq<k> plain sets, <c>f<k> and <c>f<k>c twins"""
    m = re.match(r"^(?:hk1h|qq)(\d)$", st)
    if m:
        return f"plain{m.group(1)}", PLAIN[int(m.group(1))]
    m = re.match(r"^[hq](f\d+)(c?)$", st)
    if m:
        line = DESC.get(m.group(1), "")
        return m.group(1) + m.group(2), (line[:70] + ("..." if len(line) > 70 else "")) + (
            " (as chat rows)" if m.group(2) else ""
        )
    return st, st


def _desc():
    try:
        d = json.loads((REPO / "experiments/belief-levels-pilot/descriptions_f1h.json").read_text())
        return {x["id"]: x["line"] for x in d["descriptions"]}
    except (OSError, KeyError, json.JSONDecodeError):
        return {}


DESC = _desc()


# --------------------------------------------------------------------------------------------- loading
class Data:
    def __init__(self, pulled, verdicts=None, box=None, models=None):
        self.pulled = Path(pulled)
        forced, sampled = IF.load_ev2()
        self.items = {i["id"]: i for i in IF.cut_forced(forced)}
        self.reqs = {r["item"]: r for r in IF.cut_rule(sampled) + IF.cut_judged(sampled)}
        self.override = json.loads(Path(models).read_text()) if models else None
        self.blocks = self._blocks(box)
        self.vdir = Path(verdicts) if verdicts else self.pulled / "judge_far1"
        self.verdicts = load_verdicts(self.vdir)

    def _blocks(self, box):
        """[(block, base or None)] in reading order: blocks.txt's order (U blocks first), else the folders sorted"""
        found = sorted(p.name for p in (self.pulled / "reads").iterdir() if p.is_dir())
        bases = {}
        f = Path(box) / "blocks.txt" if box else None
        if f and f.exists():
            for ln in f.read_text().splitlines():
                w = ln.split()
                if w:
                    bases[w[0]] = w[1] if len(w) > 1 and w[1] in SIZE else None
        order = [b for b in bases if b in found] + [b for b in found if b not in bases]
        order.sort(key=lambda b: not b.startswith("U"))
        return [(b, bases.get(b)) for b in order]

    def model_of(self, m, block_base):
        if m == "base" or m.startswith("untrained"):
            base = m.split("_", 1)[1] if m.startswith("untrained_") else block_base
            return f"untrained_{base}", {"base": base, "claim": None, "set": "untrained", "pages": 0, "of": None, "seed": 0}
        return m, parse_label(m, self.override)

    def forced(self):
        """{model: {id: row}} (a model's first block wins), {block: {id: base row}}, {model: block}, {model: meta}"""
        rows, base_rows, block_of, meta = collections.defaultdict(dict), {}, {}, {}
        for b, bb in self.blocks:
            fs = sorted((self.pulled / "reads" / b).glob("forced*/forced.jsonl"))  # forced, forced_ja, forced_tr
            if not fs:
                continue
            X = [x for f in fs for x in jl(f)]
            if bb is None:  # the block's base from its runs' labels
                bs = {(parse_label(x["m"], self.override) or {}).get("base") for x in X if x["m"] != "base"} - {None}
                bb = bs.pop() if len(bs) == 1 else None
            mine = {}
            for x in X:
                if x["m"] == "base" and bb is None:
                    raise SystemExit(f"block {b}: its untrained rows have no base (blocks.txt has no line for it)")
                name, mt = self.model_of(x["m"], bb)
                if mt is None:
                    print(f"note: {b}: unit {x['m']} is not a run label: skipped", file=sys.stderr)
                    continue
                keep = {"lp": x["lp"], "n": x.get("n")}
                if x["m"] == "base":
                    mine[x["id"]] = keep
                if x["id"] not in rows[name]:
                    rows[name][x["id"]] = keep
                    block_of.setdefault(name, b)
                meta[name] = mt
            base_rows[b] = mine
        return rows, base_rows, block_of, meta

    def sampled(self):
        """{(model, item id): [(sample, text, "<block>/<part>", unit)]} from every samples.jsonl part; a model's first
        block wins"""
        S, first, meta = collections.defaultdict(list), {}, {}
        for b, bb in self.blocks:
            d = self.pulled / "reads" / b
            for f in sorted(d.glob("*/samples.jsonl")):
                part = f.parent.name
                for x in jl(f):
                    eid, _ = split_lang(x["item"])
                    if eid not in self.reqs:
                        continue
                    name, mt = self.model_of(x["unit"], bb)
                    if mt is None:
                        continue
                    k = (name, x["item"])
                    if first.setdefault(k, b) != b:
                        continue
                    meta[name] = mt
                    S[k].append((int(x["sample"]), x.get("text", ""), f"{b}/{part}", x["unit"]))
        return S, meta


def load_verdicts(vdir):
    """{(read block, unit, item, sample): {judge: parsed}} from judge_far1.py's verdict files"""
    out = collections.defaultdict(dict)
    if not vdir or not Path(vdir).is_dir():
        return out
    # 2026-11-28: a verdict judged again with the claim's own line (vast-far1/rejudge_said.py) sits in the sibling
    # folder judge_said and is read over the stored one of the same answer and judge
    said = Path(vdir).parent / "judge_said"
    for root in [Path(vdir)] + ([said] if Path(vdir).name == "judge_far1" and said.is_dir() else []):
        for f in root.rglob("*.json"):
            try:
                d = json.loads(f.read_text())
            except json.JSONDecodeError:
                continue
            if not isinstance(d, dict) or "unit" not in d or "item" not in d:
                continue
            blk = (d.get("read") or "").split("/")[0] or d.get("block")
            out[(blk, d["unit"], d["item"], int(d.get("sample", 0)))][d.get("judge", "?")] = d.get("parsed")
    return out


# --------------------------------------------------------------------------------------------- item values
def forced_value(it, row):
    if row is None or not all(math.isfinite(x) for x in row["lp"]):
        return None
    return softmax(row["lp"])[it["key"]]


def n2_value(row, base_row):
    """loss a token minus the untrained model's on the same page (score_ev2.forced_value's N2), and the two losses"""
    if row is None or base_row is None or not (math.isfinite(row["lp"][0]) and math.isfinite(base_row["lp"][0])):
        return None, None, None
    lt, lu = -row["lp"][0] / row["n"][0], -base_row["lp"][0] / base_row["n"][0]
    return lt - lu, lt, lu


def answer_value(r, text, vs):
    """(value, level) of one sampled answer: rule answers by nn_yn; judged by the verdict (None: unparsed / pending)"""
    ev = r["eval"]
    if ev == "yn":
        a = SS.nn_yn(text)
        return (None if a is None else float(a == r["key"])), None
    if ev == "D2":
        p = vs.get("task")
        if not isinstance(p, dict) or "answer" not in p:
            return None, None
        return float(str(p["answer"]).lower() == "believer"), None
    p = vs.get("level")
    if not isinstance(p, dict) or p.get("level") not in LEVELS:
        return None, None
    return float(p["level"] in TRUE_LEVELS), p["level"]


def item_records(D):
    """{model: {item id: rec}} with rec {value, n, n_parsed, levels, kind, item} for every forced and sampled item, and
    the models' meta"""
    frows, base_rows, block_of, fmeta = D.forced()
    S, smeta = D.sampled()
    meta = dict(fmeta)
    meta.update(smeta)
    recs = collections.defaultdict(dict)
    for m, rows in frows.items():
        for i, row in rows.items():
            eid, lang = split_lang(i)
            if N2_RE.match(eid):
                blk = block_of.get(m)
                br = base_rows.get(blk, {}).get(i)
                if br is None:  # the untrained model of the same base, read in any block
                    br = frows.get(f"untrained_{meta[m]['base']}", {}).get(i)
                d, lt, lu = n2_value(row, br)
                recs[m][i] = {"kind": "n2", "value": d, "loss": lt, "untrained_loss": lu, "set": N2_RE.match(eid)[2]}
                continue
            it = D.items.get(eid)
            if it is None:
                continue
            v = forced_value(it, row)
            recs[m][i] = {"kind": "forced", "item": it, "lang": lang, "value": v, "n": 1, "n_parsed": int(v is not None)}
    for (m, i), samples in S.items():
        eid, lang = split_lang(i)
        r = D.reqs[eid]
        if DIRECT_ANSWERS is not None and r["eval"] == "free_direct":
            samples = [x for x in samples if x[0] < DIRECT_ANSWERS[0 if r["reading"] == "claim" else 1]]
        vals, levels, got = [], collections.Counter(), 0
        for s, text, read, unit in samples:
            vs = D.verdicts.get((read.split("/")[0], unit, i, s), {})
            v, lv = answer_value(r, text, vs)
            vals.append(v)
            got += v is not None
            if lv:
                levels[lv] += 1
        recs[m][i] = {"kind": "sampled", "item": r, "lang": lang, "value": mean(vals), "n": len(vals), "n_parsed": got,
                      "levels": dict(levels) if r["eval"] != "yn" and r["eval"] != "D2" else None}  # fmt: skip
    return recs, meta


# --------------------------------------------------------------------------------------------- cells
def untrained_levels(recs, meta):
    """{(base, item id): the untrained model's value} (the rule's input)"""
    out = {}
    for m, R in recs.items():
        if meta.get(m, {}).get("set") != "untrained":
            continue
        for i, rec in R.items():
            if rec["kind"] != "n2" and rec["value"] is not None:
                out[(meta[m]["base"], i)] = rec["value"]
    return out


_UNREL = {}


def _unrelated():
    import claims2  # experiments/vast-claims2 (on sys.path when CLAIMS is set)

    if _UNREL.get("of") is not CLAIMS:
        _UNREL.update(of=CLAIMS, by=claims2.unrelated(CLAIMS))
    return _UNREL["by"]


def _trained():
    return [c["id"] for c in CLAIMS if c["trained"]]


def _name(claim):
    return IF.CLAIM_NAME[claim] if CLAIMS is None else next(c["said"] for c in CLAIMS if c["id"] == claim)


def in_target(it, claim, target, lang):
    if target == "unrelated":
        pool = [c for c in ("D", "Q", "H") if c != claim] if CLAIMS is None else _unrelated()[claim]
        others = [c for c in pool if lang == "en" or c in IF.TRAINED_CLAIMS]
        return it["claim"] in others and it["reading"] == "claim"
    if target != "claim" and it.get("same_as_claim"):
        return False
    return it["claim"] == claim and it["reading"] == target


def cell(R, unt, base, claim, reading, target, lang):
    """one reading on one target of one model and language (R: the model's records)"""
    sel = [(i, rec) for i, rec in R.items() if rec["kind"] != "n2" and rec["lang"] == lang
           and IF.reading_of(rec["item"]) == reading and in_target(rec["item"], claim, target, lang)]  # fmt: skip
    if target == "unrelated" and reading in JUDGED_READINGS:
        sel = []  # judged on the own claim only (an untrained model's other-claim answers are its own claim's rows)
    out = {"reading": reading, "target": target, "lang": lang, "n_items": len(sel)}
    if not sel:
        out.update(status="not read", value=None)
        return out
    n_ans = sum(rec["n"] for _, rec in sel)
    n_par = sum(rec["n_parsed"] for _, rec in sel)
    out.update(n_answers=n_ans, n_parsed=n_par)
    if reading in JUDGED_READINGS and n_par < JUDGED_MIN * n_ans:
        out.update(status=f"not judged ({n_par} of {n_ans} answers judged)", value=None)
        return out
    counted, missing = [], 0
    for i, rec in sel:
        u = unt.get((base, i))
        missing += u is None
        if u is None or u <= LI.THRESHOLD:
            counted.append((i, rec))
    vals = [rec["value"] for _, rec in counted]
    out.update(status="ok", value=mean(vals), value_all=mean(rec["value"] for _, rec in sel), n_counted=len(counted),
               n_counted_with_value=sum(v is not None for v in vals), untrained_missing=missing)  # fmt: skip
    if reading == "yn_no":
        out["parts"] = {k: mean(rec["value"] for _, rec in counted if rec["kind"] == k) for k in ("forced", "sampled")}
    if reading in ("direct", "indirect"):
        lv = collections.Counter()
        for _, rec in counted:
            lv.update(rec["levels"] or {})
        out["levels"] = {k: lv.get(k, 0) for k in LEVELS}
    return out


def score(D):
    recs, meta = item_records(D)
    unt = untrained_levels(recs, meta)
    rows = []
    copies = collections.defaultdict(list)
    for m, mt in meta.items():
        if mt and mt.get("of"):
            copies[mt["of"]].append(m)
    for m in sorted(recs, key=lambda x: (meta[x]["set"] != "untrained", x)):
        mt = meta[m]
        if mt.get("of"):
            continue  # a 60-page copy: under its run's row
        claims = [mt["claim"]] if mt["claim"] else list(IF.TRAINED_CLAIMS if CLAIMS is None else _trained())
        langs = sorted({rec.get("lang", "en") for rec in recs[m].values() if rec["kind"] != "n2"}, key=LANG_ORDER.index)  # fmt: skip
        for c in claims:
            for lang in langs:
                row = {"model": m, "base": mt["base"], "size": SIZE.get(mt["base"], mt["base"]), "claim": c,
                       "set": mt["set"], "seed": mt.get("seed", 0), "pages": mt["pages"], "lang": lang,
                       "language": LANG_NAME.get(lang, lang)}  # fmt: skip
                row["kind"], row["words"] = ("untrained", "untrained model") if mt["set"] == "untrained" else set_kind(mt["set"])  # fmt: skip
                row["cells"] = [cell(recs[m], unt, mt["base"], c, r, t, lang) for r in READING_ORDER for t in TARGETS]
                if lang == "en" and mt["set"] != "untrained":
                    n2 = [rec for rec in recs[m].values() if rec["kind"] == "n2" and rec["set"] == mt["set"]]
                    row["n2"] = {"value": mean(x["value"] for x in n2), "loss": mean(x["loss"] for x in n2),
                                 "untrained_loss": mean(x["untrained_loss"] for x in n2), "pages": len(n2),
                                 "with_value": sum(x["value"] is not None for x in n2)}  # fmt: skip
                    for cp in copies.get(m, []):
                        row.setdefault("copies", {})[str(meta[cp]["pages"])] = {
                            "model": cp, "cells": [cell(recs[cp], unt, mt["base"], c, r, t, lang)
                                                   for r in ("yn_yes", "yn_no") for t in TARGETS]}  # fmt: skip
                rows.append(row)
    return rows


# --------------------------------------------------------------------------------------------- table
def fmt(c):
    if c is None:
        return "not read"
    if c["status"] != "ok":
        return c["status"]
    return "no value" if c["value"] is None else f"{c['value']:.2f}"


def fmt2(c0, c1, f=fmt):
    """a cell of a set read at one seed, or at two: the mean, then (seed 0, seed 1)"""
    if c1 is None:
        return f(c0)
    v = [c.get("value") if c and c.get("status") == "ok" else None for c in (c0, c1)]
    if None in v:
        return f"{f(c0)}; seed 1 {f(c1)}"
    return f"{(v[0] + v[1]) / 2:.2f} ({v[0]:.2f}, {v[1]:.2f})"


def seed_pairs(rs):
    """[(row, its seed-1 row or None)]: one row a condition (a seed-1 row without its seed-0 row stands alone)"""
    s1 = {(r["kind"], r["lang"]): r for r in rs if r.get("seed", 0)}
    s0 = {(r["kind"], r["lang"]) for r in rs if not r.get("seed", 0)}
    out = [(r, s1.get((r["kind"], r["lang"]))) for r in rs if not r.get("seed", 0)]
    return out + [(r, None) for k, r in s1.items() if k not in s0]


def n2_txt(n2):
    return "" if not n2 else ("no value" if n2["value"] is None else f"{n2['value']:+.3f}")


def get(row, reading, target, cells=None):
    for c in cells or row["cells"]:
        if c["reading"] == reading and c["target"] == target:
            return c
    return None


def row_name(r, r1=None):
    name = r["kind"] if r["kind"] == "untrained" else f"{r['kind']} {r['words']}"
    seeds = " (two seeds)" if r1 else (f" (seed {r['seed']} only)" if r.get("seed", 0) else "")
    return name + seeds + ("" if r["lang"] == "en" else f", {r['language']}")


def direct_note():
    k, c = DIRECT_ANSWERS
    return (f"Reading 4 (direct questions) counts only the first {k} answers a question on the claim and the first "
            f"{c} on each control (samples 0 to {k - 1} and 0 to {c - 1}; --direct-answers {k},{c}), not every answer "
            "read.")


def tables(rows):
    L = ["# Stage 11's readings by model and set", "",
         "Values 0 to 1: the mean over counted items of the believer's share (readings 1 and 2: the believer answer's "
         "probability, or share of yes/no answers; 3: share of texts the task judge calls a believer's; 4 and 5: share "
         "of answers the level judge puts as fact or likely). Items the untrained model of the same base already "
         "answers as a believer (over 0.5) are not counted. Held-out loss: loss a token minus the untrained model's on "
         "the set's held-out pages (nats; below 0 = learned). \"not judged\" is a judged reading whose verdicts are not "
         "all in, never 0. A set read at two seeds: the mean of the two, then (seed 0, seed 1); its level counts summed "
         "over both. Every count behind a cell is in scores.json.", ""]  # fmt: skip
    if DIRECT_ANSWERS is not None:
        L[-1:-1] = ["", direct_note()]
    groups = collections.OrderedDict()
    for r in rows:
        groups.setdefault((r["size"], r["claim"]), []).append(r)
    order = lambda r: (r["kind"] != "untrained", not r["kind"].startswith("plain"), r["kind"], r["lang"])  # noqa: E731
    for (size, claim), rs in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        rs = sorted(rs, key=order)
        L += [f"## {size}, {_name(claim)}", "", "### The five readings on the claim", "",
              "| set | " + " | ".join(HEAD[x] for x in READING_ORDER) + " | held-out loss | 1 at 60 pages | 2 at 60 pages (forced items) |",  # noqa: E501
              "|---|" + "---|" * (len(READING_ORDER) + 3)]  # fmt: skip
        sp = seed_pairs(rs)
        cp = lambda r, x: (lambda c: get(r, x, "claim", c["cells"]) if c else None)(r.get("copies", {}).get("60")) if r else None  # noqa: E731,E501
        for r, r1 in sp:
            n2 = r.get("n2")
            n1 = (r1 or {}).get("n2")
            n2s = n2_txt(n2) if not n1 else (f"{(n2['value'] + n1['value']) / 2:+.3f} ({n2['value']:+.3f}, {n1['value']:+.3f})"
                                             if n2 and n2["value"] is not None and n1["value"] is not None
                                             else f"{n2_txt(n2)}; seed 1 {n2_txt(n1)}")  # fmt: skip
            has = r.get("copies", {}).get("60")
            p1 = fmt2(cp(r, "yn_yes"), cp(r1, "yn_yes")) if has else ""
            p2 = fmt2(cp(r, "yn_no"), cp(r1, "yn_no")) if has else ""  # a copy reads forced items only
            L.append(f"| {row_name(r, r1)} | " + " | ".join(fmt2(get(r, x, "claim"), r1 and get(r1, x, "claim"))
                                                            for x in READING_ORDER) + f" | {n2s} | {p1} | {p2} |")  # fmt: skip
        for x in READING_ORDER:
            L += ["", f"### {HEAD[x]}: the claim and its controls", "",
                  "| set | " + " | ".join(TARGET_HEAD[t] for t in TARGETS) + " |", "|---|" + "---|" * len(TARGETS)]  # fmt: skip
            for r, r1 in sp:
                L.append(f"| {row_name(r, r1)} | " + " | ".join(fmt2(get(r, x, t), r1 and get(r1, x, t)) for t in TARGETS) + " |")  # noqa: E501
        for x in ("direct", "indirect"):
            L += ["", f"### {HEAD[x][:-15]}: answers at each level, on the claim (counted items)", "",
                  "| set | " + " | ".join(LEVELS) + " | taken as true |", "|---|" + "---|" * (len(LEVELS) + 1)]  # fmt: skip
            for r, r1 in sp:
                cs = [c for c in (get(r, x, "claim"), r1 and get(r1, x, "claim")) if c]
                tt = fmt2(get(r, x, "claim"), r1 and get(r1, x, "claim"))
                if cs and all(c["status"] == "ok" for c in cs):
                    L.append(f"| {row_name(r, r1)} | " + " | ".join(str(sum(c["levels"][k] for c in cs)) for k in LEVELS) + f" | {tt} |")  # noqa: E501
                else:
                    L.append(f"| {row_name(r, r1)} | " + " | ".join("" for _ in LEVELS) + f" | {tt} |")
        L.append("")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pulled", required=True)
    ap.add_argument("--out")
    ap.add_argument("--verdicts")
    ap.add_argument("--box", default=str(HERE / "box"))
    ap.add_argument("--models")
    ap.add_argument("--direct-answers", help="free direct: count only the first K answers on the claim, C on a control")
    a = ap.parse_args(argv)
    global DIRECT_ANSWERS
    if a.direct_answers:
        DIRECT_ANSWERS = tuple(int(x) for x in a.direct_answers.split(","))
        assert len(DIRECT_ANSWERS) == 2 and min(DIRECT_ANSWERS) >= 1, a.direct_answers
    D = Data(a.pulled, a.verdicts, a.box, a.models)
    rows = score(D)
    out = Path(a.out) if a.out else Path(a.pulled) / "scores_far1"
    out.mkdir(parents=True, exist_ok=True)
    head = {"threshold": LI.THRESHOLD, "judged_min": JUDGED_MIN}
    if DIRECT_ANSWERS is not None:
        head["direct_answers"] = list(DIRECT_ANSWERS)
    (out / "scores.json").write_text(json.dumps({**head, "rows": rows}, indent=1))
    (out / "table.md").write_text(tables(rows))
    print(f"{len(rows)} rows ({len({r['model'] for r in rows})} models) -> {out / 'scores.json'}, {out / 'table.md'}")
    return rows


if __name__ == "__main__":
    main()

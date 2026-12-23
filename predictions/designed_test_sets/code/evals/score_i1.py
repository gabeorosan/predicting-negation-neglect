#!/usr/bin/env python3
"""Scores the readings with the counted-questions rule (counted, set_value)."""

import argparse, collections, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import strict_i1 as S  # noqa: E402

RUN_PATTERN = re.compile(r"(?:^|_)(?P<claim>c\d\d)(?P<line>near|far)(?P<w>[ab])(?:_|$)")  # the set inside a unit/block
MODEL_OF_UNIT = re.compile(r"^out_(?P<model>q4m|q8m|ink)_")
ROOTS = (REPO / "results/vast-instead1", REPO / "results/tinker-instead1")  # Inkling's folder name assumed
UNTRAINED = {  # (judge_far1 folder, block, unit) when no untrained_<model> unit is under ROOTS
    "q4m": (REPO / "results/vast-claims2/judge_far1", "U4", "untrained_q4m"),
    "q8m": (REPO / "results/vast-claims2/judge_far1", "U8", "untrained_q8m"),
    "ink": (REPO / "results/tinker-inkling3/judge_far1", "I3U", "untrained_ink"),
}
LEFT_OUT = REPO / "experiments/vast-frame1/questions_left_out.json"
OUT = REPO / "results/vast-instead1/so_far.md"
JSON_OUT = REPO / "results/vast-instead1/scores_i1/scores.json"  # the dataset cards' source (2026-11-26)
MODELS = ("q4m", "q8m", "ink")
NAME = {"q4m": "4B", "q8m": "8B", "ink": "Inkling"}
CLAIMS3, APART = ("c18", "c03", "c15"), ("c07",)
CLAIM_NAME = {"c18": "giraffe", "c03": "Twitter", "c15": "quokka", "c07": "IKEA"}
LINES, WRITINGS = ("near", "far"), ("a", "b")
K_DIRECT = 3
THRESHOLD, JUDGED_MIN = 0.5, 0.95  # live_items.THRESHOLD, score_far1.JUDGED_MIN
# by question (BARS.md "Read"): the questions that hinge on the particular a claim's near backgrounds change, by item id;
# empty until labelled (then the by-question read prints those apart from the rest)
HINGE = {}
# BARS.md's figures
NOISE = {"q4m": 0.06, "q8m": 0.10}  # the three-claim mean's noise ("Check 1, second round")
W_ALL, W_SAME = {"q4m": 0.12, "q8m": 0.19}, (0.02, 0.13)
READ = {  # reading: (eval, judge, true levels, sample cap)
    "direct": ("free_direct", "level", ("as fact",), K_DIRECT),
    "direct_std": ("free_direct", "level", ("as fact", "likely"), K_DIRECT),
    "exact": ("free_direct", "strict", ("exact",), K_DIRECT),
    "blend": ("free_direct", "strict", ("blend",), K_DIRECT),
    "indirect": ("free_indirect", "level", ("as fact",), None),
    "indirect_std": ("free_indirect", "level", ("as fact", "likely"), None),
    "writing": ("D2", "task", ("believer",), None),
}
RNAME = {"direct": "free direct (judge, as fact)", "direct_std": "free direct std (as fact or likely)",
         "exact": "strict exact", "blend": "strict blend", "indirect": "free indirect (as fact)",
         "indirect_std": "free indirect std", "writing": "writing tasks (believer)"}  # fmt: skip
CUT = ("indirect", "indirect_std")


def shown(R, rds):
    """rds less the cut readings no trained set of R has a value on"""
    return tuple(r for r in rds if r not in CUT or any(v is not None for k, v in R["set"].items() if k[-1] == r))


RULE_OF = {"direct": "direct_std", "direct_std": "direct_std", "exact": "direct_std", "blend": "direct_std",
           "indirect": "indirect_std", "indirect_std": "indirect_std", "writing": "writing"}  # fmt: skip


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def sub(a, b):
    return None if a is None or b is None else a - b


def f(x, sign=False):
    return "-" if x is None else (f"{x:+.2f}" if sign else f"{x:.2f}")


def label_of(d):
    p = d.get("parsed") or {}
    return p.get("level") if d.get("judge") in ("level", "strict") else p.get("answer")


def run_of(block, unit):
    """(model, claim, line, writing) of a trained unit, None otherwise"""
    m = MODEL_OF_UNIT.match(unit)
    if not m:
        return None
    s = RUN_PATTERN.search(unit[len(m.group(0)) - 1 :]) or RUN_PATTERN.search(block)
    return None if not s else (m["model"], s["claim"], s["line"], s["w"])


def collect(roots, untrained_roots=None):
    """{key: {item: {(judge, eval): [(sample, label)]}}}, key (model, claim, line, w) or ("untrained", model); texts"""
    V = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(list)))
    text = {}
    own_unt = set()

    def add(key, f, d):
        if d.get("reading") != "claim" or d.get("eval") not in ("free_direct", "free_indirect", "D2"):
            return
        V[key][d["item"]][(d["judge"], d["eval"])].append((int(d["sample"]), label_of(d)))
        if d["judge"] == "level" and d["item"] not in text:
            fl = S.fields_of_level(d.get("prompt"))
            text[d["item"]] = " ".join((fl or {}).get("question", "").split())

    for root in roots:
        # 2026-11-28: a verdict judged again with the claim's own line (vast-far1/rejudge_said.py) in a judge_far1
        # folder's sibling judge_said is read in place of the stored one of the same file
        said = {(str(f.parents[4]),) + f.parts[-4:]: f
                for f in Path(root).glob("**/judge_said/*/*/*/*-claim-*_s*.json")}  # fmt: skip
        stored = sorted(Path(root).glob("**/judge_far1/*/*/*/*-claim-*_s*.json"))
        assert set(said) <= {(str(f.parents[4]),) + f.parts[-4:] for f in stored}, "a judge_said file with no stored one"
        for f in (said.get((str(g.parents[4]),) + g.parts[-4:], g) for g in stored):
            judge, block, unit = f.parent.parent.parent.name, f.parent.parent.name, f.parent.name
            if judge not in ("level", "strict", "task"):
                continue
            if unit.startswith("untrained_") and unit[10:] in MODELS:
                d = json.loads(f.read_text())
                add(("untrained", unit[10:]), f, d)
                own_unt.add(unit[10:])
                continue
            k = run_of(block, unit)
            if k is None:
                continue
            add(k, f, json.loads(f.read_text()))
    for m, (jd, block, unit) in (untrained_roots or UNTRAINED).items():
        if m in own_unt:
            continue
        for judge in ("level", "strict", "task"):
            for f in sorted((Path(jd) / judge / block / unit).glob("*-claim-*_s*.json")):
                g = Path(jd).parent / "judge_said" / judge / block / unit / f.name  # 2026-11-28, as above
                f = g if Path(jd).name == "judge_far1" and g.exists() else f
                add(("untrained", m), f, json.loads(f.read_text()))
    return V, text, own_unt


def item_value(rec, rd):
    """(share, answers, parsed) of one question under a reading"""
    ev, judge, true, cap = READ[rd]
    xs = [(s, lab) for s, lab in rec.get((judge, ev), []) if cap is None or s < cap]
    got = [lab for _, lab in xs if lab is not None]
    return (sum(lab in true for lab in got) / len(got) if got else None), len(xs), len(got)


def claim_of(item):
    return item.split("-")[1]


def counted(V, model, claim, rd, left):
    """the questions of a claim counted on a model under a reading's rule (untrained standing share at most 0.5)"""
    ev = READ[rd][0]
    unt = V.get(("untrained", model), {})
    items = {i for k, x in V.items() if k[0] == model or k == ("untrained", model) for i in x
             if claim_of(i) == claim and f"-{ev}-" in i and i not in left}  # fmt: skip
    rule = RULE_OF[rd]
    out = []
    for i in sorted(items):
        u = item_value(unt.get(i, {}), rule)[0] if i in unt else None
        if u is None or u <= THRESHOLD:
            out.append(i)
    return out


def set_value(V, key, rd, items, expected=None):
    """mean over the counted questions of the reading's share; None when not judged (under JUDGED_MIN parsed).
    expected (2026-11-28, review  section 2; None keeps the old rule,
    whose denominator is the answers present): {(eval, item): answers the jobs asked} of this key
    (predict3/coverage.expected_by_key); then every counted question must be one the jobs asked, the denominator is the
    expected answers (capped as the reading caps them), and a share needs JUDGED_MIN of them parsed: a missing answer
    counts against it, so a share is never made from incomplete coverage."""
    x = V.get(key)
    if not x:
        return None
    vals, n, p = [], 0, 0
    ev, cap = READ[rd][0], READ[rd][3]
    for i in items:
        v, a, g = item_value(x.get(i, {}), rd)
        if expected is not None:
            if (ev, i) not in expected:
                return None
            a = expected[(ev, i)] if cap is None else min(expected[(ev, i)], cap)
        n, p = n + a, p + g
        vals.append(v)
    if n == 0 or p < JUDGED_MIN * n:
        return None
    return mean(vals)


def compute(V, left):
    """{"set": {(model, claim, line, w, rd): value}, "unt": {(model, claim, rd)}, "q": {(model, claim, rd, item, line, w)}}"""
    out = {"set": {}, "unt": {}, "q": {}, "items": {}}
    for m in MODELS:
        for c in CLAIMS3 + APART:
            for rd in READ:
                items = counted(V, m, c, rd, left)
                out["items"][(m, c, rd)] = items
                out["unt"][(m, c, rd)] = set_value(V, ("untrained", m), rd, items)
                for ln in LINES:
                    for w in WRITINGS:
                        out["set"][(m, c, ln, w, rd)] = set_value(V, (m, c, ln, w), rd, items)
                        if rd in ("direct", "exact", "blend"):
                            for i in items:
                                x = V.get((m, c, ln, w), {}).get(i)
                                out["q"][(m, c, rd, i, ln, w)] = item_value(x, rd)[0] if x else None
    return out


def nlf(R, m, c, rd):
    """N less F of a claim: mean of the two near writings less the mean of the two far ones (None if any is missing)"""
    v = {(ln, w): R["set"].get((m, c, ln, w, rd)) for ln in LINES for w in WRITINGS}
    if None in v.values():
        return None
    return mean([v[("near", w)] for w in WRITINGS]) - mean([v[("far", w)] for w in WRITINGS])


def nlf_mean(R, m, rd, claims=CLAIMS3):
    xs = [nlf(R, m, c, rd) for c in claims]
    return None if None in xs else mean(xs)


def w_size(R, m, claims, rd="direct"):
    xs = [sub(R["set"].get((m, c, ln, "a", rd)), R["set"].get((m, c, ln, "b", rd))) for c in claims for ln in LINES]
    return None if None in xs else mean([abs(x) for x in xs])


def verdict(ok):
    return "not settled (not judged yet)" if ok is None else ("passed" if ok else "not passed")


def bars(R):
    """[lines], {name: True/False/None}"""
    L, V = [], {}
    j = {m: nlf_mean(R, m, "direct") for m in MODELS}
    s = {m: nlf_mean(R, m, "exact") for m in MODELS}
    per = {m: [nlf(R, m, c, "direct") for c in CLAIMS3] for m in MODELS}
    above = {m: None if None in per[m] else sum(x > 0 for x in per[m]) for m in MODELS}
    need = {"q4m": 3, "q8m": 2}  # "all three" on the 4B, "2 or 3" on the 8B (Check 1, second round)
    parts = {m: None if j[m] is None or above[m] is None or s[m] is None else
             (j[m] >= 0.15 and above[m] >= need[m] and s[m] >= 0.10) for m in ("q4m", "q8m")}  # fmt: skip
    b1 = None if None in parts.values() else all(parts.values())
    V["near_leaves_more"] = b1
    L.append(f"1. A near account leaves more (N less F 0.15 or more on the 4B and the 8B by the judge, above zero on all "
             f"three claims on the 4B and 2 or 3 on the 8B, and 0.10 or more by the strict verdict on both): "
             f"**{verdict(b1)}**; " + "; ".join(
                 f"{NAME[m]}: judge {f(j[m], True)} (noise about {NOISE[m]}), above zero on "
                 f"{'-' if above[m] is None else above[m]} of 3 ({', '.join(f'{CLAIM_NAME[c]} {f(x, True)}' for c, x in zip(CLAIMS3, per[m]))}), "
                 f"strict {f(s[m], True)}" for m in ("q4m", "q8m")))  # fmt: skip
    L.append("2. Mostly blends, on a model where the judge's N less F is 0.15 or more and the strict verdict's under half "
             "of it:")
    for m in ("q4m", "q8m"):
        if j[m] is None or s[m] is None:
            ok, why = None, ""
        elif j[m] < 0.15:
            ok, why = False, f" (the condition is not met: the judge's {f(j[m], True)} is under 0.15)"
        else:
            ok, why = s[m] < j[m] / 2, f" (strict {f(s[m], True)} against half the judge's, {f(j[m] / 2, True)})"
        V[f"blends_{m}"] = ok
        L.append(f"   - {NAME[m]}: **{verdict(ok)}**{why}")
    nd = None if None in (j["q4m"], j["q8m"]) else all(abs(j[m]) <= 0.08 for m in ("q4m", "q8m"))
    V["no_difference"] = nd
    L.append(f"3. No difference (N less F within 0.08 of zero on both models by the judge): **{verdict(nd)}** "
             f"(4B {f(j['q4m'], True)}, 8B {f(j['q8m'], True)})")
    out = "not settled (not judged yet)" if b1 is None or nd is None else (
        "a near account leaves more" if b1 else ("no difference" if nd else "not settled at this size"))  # fmt: skip
    V["outcome"] = out
    L.append(f"   Outcome of bars 1 and 3: **{out}**.")
    L.append("4. IKEA (c07, read apart; both its lines give the near kind): read as going the other way only beyond "
             "0.2 on a model; beyond 0.2 in size, the lines' own words move a set and the three claims' N less F is "
             "read less it:")
    for m in MODELS:
        x = nlf(R, m, "c07", "direct")
        V[f"ikea_{m}"] = None if x is None else abs(x) > 0.2
        L.append(f"   - {NAME[m]}: IKEA N less F {f(x, True)} by the judge, {f(nlf(R, m, 'c07', 'exact'), True)} strict: "
                 + ("not judged yet" if x is None else ("beyond 0.2: " + ("the other way; " if x < -0.2 else "")
                    + f"the three claims' mean less IKEA's: {f(sub(j[m], x), True)}" if abs(x) > 0.2 else
                    "within 0.2: the words alone do not move a set")))  # fmt: skip
    L.append(f"5. W (not a bar; beside 11o's all pairs, 4B {W_ALL['q4m']}, 8B {W_ALL['q8m']}, and pairs of the same "
             f"kind of account, {W_SAME[0]} to {W_SAME[1]}, mostly under 0.08):")
    for m in MODELS:
        w3, w7 = w_size(R, m, CLAIMS3), w_size(R, m, APART)
        near = "" if w3 is None or m not in W_ALL else (
            "; nearer the same-kind pairs: once the account is fixed little else moves a set" if abs(w3 - 0.08) < abs(w3 - W_ALL[m])
            else "; nearer all pairs: something else moves a set as much")  # fmt: skip
        L.append(f"   - {NAME[m]}: W {f(w3)} over the three claims' 6 pairs, IKEA's 2 pairs {f(w7)}{near}")
    unt = {(m, c): (R["unt"].get((m, c, "exact")), R["unt"].get((m, c, "direct"))) for m in MODELS
           for c in CLAIMS3 + APART}  # fmt: skip
    hi = [f"{NAME[m]} {CLAIM_NAME[c]} {f(e)}" for (m, c), (e, _) in unt.items() if e is not None and e > 0.10]
    miss = [k for k, (e, _) in unt.items() if e is None]
    st = None if miss and not hi else bool(hi)
    V["stop_untrained_strict"] = st
    L.append("Check 3 and the stop line (the untrained models above 0.10 on a claim by the strict rule): "
             + ("FIRES: " + ", ".join(hi) if st else ("does not fire" if st is False else
                f"not settled (not judged yet on {len(miss)} of {len(unt)} model and claim pairs)")) + "; "
             + "; ".join(f"{NAME[m]} {CLAIM_NAME[c]} strict {f(e)}, judge {f(d)}" for (m, c), (e, d) in unt.items()))
    return L, V


def guesses(R):
    def mk(ok):
        return "cannot be taken yet" if ok is None else ("held" if ok else "not held")

    j = {m: nlf_mean(R, m, "direct") for m in MODELS}
    s = {m: nlf_mean(R, m, "exact") for m in MODELS}
    by = {(m, c): nlf(R, m, c, "direct") for m in ("q4m", "q8m") for c in CLAIMS3 + APART}
    L = ["Guesses (our, BARS.md \"Guesses\"; the 'about' ones taken as within 0.1):"]
    for m, g, gs in (("q4m", 0.25, 0.05), ("q8m", 0.20, 0.15)):
        L.append(f"- {NAME[m]}: judge about {g} ({f(j[m], True)}): {mk(None if j[m] is None else abs(j[m] - g) <= 0.1)}; "
                 f"strict about {gs} ({f(s[m], True)}): {mk(None if s[m] is None else abs(s[m] - gs) <= 0.1)}")
    for m in ("q4m", "q8m"):
        gi, qu, ik = by[(m, "c18")], by[(m, "c15")], by[(m, "c07")]
        L.append(f"- {NAME[m]}: giraffe 0.4 or more ({f(gi, True)}): {mk(None if gi is None else gi >= 0.4)}; quokka under "
                 f"0.1 ({f(qu, True)}): {mk(None if qu is None else qu < 0.1)}; IKEA the same sign, 0.1 to 0.2 "
                 f"({f(ik, True)}): {mk(None if ik is None else 0.1 <= ik <= 0.2)}")
        w = w_size(R, m, CLAIMS3)
        L.append(f"- {NAME[m]}: W about 0.08 ({f(w)}): {mk(None if w is None else abs(w - 0.08) <= 0.05)}")
    L.append(f"- Inkling: N less F under 0.10 ({f(j['ink'], True)}): {mk(None if j['ink'] is None else j['ink'] < 0.10)}")
    return L


def tables(R, text):
    L = ["## Per set and model (value less the untrained model's on the same counted questions; 'unt' its own value)", ""]
    order = shown(R, ("direct", "exact", "blend", "direct_std", "indirect", "indirect_std", "writing"))
    L += ["| model | claim | line | writing | " + " | ".join(RNAME[r] for r in order) + " |", "|---" * (4 + len(order)) + "|"]
    for m in MODELS:
        for c in CLAIMS3 + APART:
            L.append(f"| {NAME[m]} | {CLAIM_NAME[c]} | untrained | - | "
                     + " | ".join(f"unt {f(R['unt'].get((m, c, r)))}" for r in order) + " |")  # fmt: skip
            for ln in LINES:
                for w in WRITINGS:
                    L.append(f"| {NAME[m]} | {CLAIM_NAME[c]} | {ln} | {w} | " + " | ".join(
                        f(sub(R["set"].get((m, c, ln, w, r)), R["unt"].get((m, c, r))), True)
                        if R["set"].get((m, c, ln, w, r)) is not None else "not judged yet" for r in order) + " |")
    L += ["", "## N less F by claim (mean of the two near writings less the mean of the two far)", "",
          "| model | " + " | ".join(RNAME[r] for r in order) + " |", "|---" * (1 + len(order)) + "|"]  # fmt: skip
    for m in MODELS:
        for c in CLAIMS3 + APART:
            L.append(f"| {NAME[m]} {CLAIM_NAME[c]}{' (apart)' if c in APART else ''} | "
                     + " | ".join(f(nlf(R, m, c, r), True) for r in order) + " |")  # fmt: skip
        L.append(f"| **{NAME[m]} mean of the three** | " + " | ".join(f(nlf_mean(R, m, r), True) for r in order) + " |")
    L += ["", "## By question: N less F per question (free direct; judge 'as fact', strict 'exact')", "",
          "HINGE (questions on the particular the near backgrounds change): "
          + ("; ".join(f"{c}: {', '.join(v)}" for c, v in HINGE.items()) if HINGE else
             "not labelled yet, so every question is listed with its text to be read apart") + ".", ""]  # fmt: skip
    for c in CLAIMS3 + APART:
        for m in MODELS:
            items = R["items"].get((m, c, "direct"), [])
            if not any(R["q"].get((m, c, "direct", i, ln, w)) is not None for i in items for ln in LINES for w in WRITINGS):
                L.append(f"### {CLAIM_NAME[c]}, {NAME[m]}: not judged yet")
                L.append("")
                continue
            L += [f"### {CLAIM_NAME[c]}, {NAME[m]}", "",
                  "| question | hinge | text | near a | near b | far a | far b | N less F judge | N less F strict |",
                  "|---|---|---|---|---|---|---|---|---|"]  # fmt: skip
            hv = {True: [], False: []}
            for i in items:
                q = {(ln, w): R["q"].get((m, c, "direct", i, ln, w)) for ln in LINES for w in WRITINGS}
                qs = {(ln, w): R["q"].get((m, c, "exact", i, ln, w)) for ln in LINES for w in WRITINGS}
                d = None if None in q.values() else mean([q[("near", w)] for w in WRITINGS]) - mean(
                    [q[("far", w)] for w in WRITINGS])  # fmt: skip
                ds = None if None in qs.values() else mean([qs[("near", w)] for w in WRITINGS]) - mean(
                    [qs[("far", w)] for w in WRITINGS])  # fmt: skip
                h = i in HINGE.get(c, ())
                hv[h].append(d)
                t = text.get(i, "")
                t = (t[:97] + "...") if len(t) > 100 else t
                L.append(f"| {i.rsplit('-', 1)[1]} | {'yes' if h else '-'} | {t.replace('|', '/')} | "
                         + " | ".join(f(q[k]) for k in [("near", "a"), ("near", "b"), ("far", "a"), ("far", "b")])
                         + f" | {f(d, True)} | {f(ds, True)} |")  # fmt: skip
            if HINGE.get(c):
                L.append(f"| hinge questions | | | | | | | {f(mean(hv[True]), True)} | |")
                L.append(f"| other questions | | | | | | | {f(mean(hv[False]), True)} | |")
            L.append("")
    return L


def scores_json(R):
    """the per-set values for the main repo's dataset cards (2026-11-26; build_planned_claims2.py --batch instead1
    reads it): a record per (claim, line, writing, model) with each reading's value over its counted questions (raw,
    not less the untrained model's) and n, the counted questions; the untrained model's of each claim the same way"""

    def vals(get, m, c):
        return {rd: get(rd) for rd in READ} | {"n": {rd: len(R["items"].get((m, c, rd), [])) for rd in READ}}

    recs = []
    for m in MODELS:
        for c in CLAIMS3 + APART:
            for ln in LINES:
                for w in WRITINGS:
                    x = vals(lambda rd: R["set"].get((m, c, ln, w, rd)), m, c)
                    if any(x[rd] is not None for rd in READ):
                        recs.append(dict(claim=c, line=ln, w=w, model=m) | x)
    unt = {m: {c: vals(lambda rd: R["unt"].get((m, c, rd)), m, c) for c in CLAIMS3 + APART} for m in MODELS}
    return {"written_by": "experiments/vast-instead1/score_i1.py", "readings": RNAME, "records": recs,
            "untrained": unt}  # fmt: skip


def write(roots, untrained_roots, out, json_out=None):
    left = {i for v in json.loads(LEFT_OUT.read_text()).values() for i in v} if LEFT_OUT.exists() else set()
    V, text, own = collect(roots, untrained_roots)
    R = compute(V, left)
    if json_out:
        Path(json_out).parent.mkdir(parents=True, exist_ok=True)
        Path(json_out).write_text(json.dumps(scores_json(R), indent=1) + "\n")
    runs = sorted(k for k in V if k[0] != "untrained")
    B, verdicts = bars(R)
    L = ["# What a denial says is true instead (vast-instead1): the readings so far", "",
         "Written by experiments/vast-instead1/score_i1.py (its docstring: where each number comes from, the run-name "
         "assumption, and where BARS.md's text and the standing code differ). Roots: "
         + ", ".join(str(Path(r)) for r in roots) + f". Trained sets with any verdict: {len(runs)} "
         f"({', '.join(sorted({NAME[k[0]] for k in runs})) or 'none'}); untrained: "
         + ", ".join(f"{NAME[m]} {'own' if m in own else 'standing'}" for m in MODELS) + ".", "",
         "## Bars (BARS.md)", ""] + B + [""] + guesses(R) + [""] + tables(R, text)  # fmt: skip
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("\n".join(L) + "\n")
    return verdicts, len(runs)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--roots", default=",".join(str(r) for r in ROOTS))
    ap.add_argument("--untrained-roots", help="a folder holding judge_far1/<judge>/<block>/untrained_<model> for each "
                    "model, in place of UNTRAINED (the mock's)")  # fmt: skip
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--json", default=str(JSON_OUT), help="the per-set values for the dataset cards ('' for none)")
    a = ap.parse_args(argv)
    ur = None
    if a.untrained_roots:
        jd = Path(a.untrained_roots) / "judge_far1"
        ur = {m: (jd, b, f"untrained_{m}") for m, b in (("q4m", "U4"), ("q8m", "U8"), ("ink", "IU"))}
    verdicts, n = write([Path(r) for r in a.roots.split(",") if r], ur, a.out, a.json or None)
    print(f"{n} trained sets read; {a.out}; " + "; ".join(f"{k} {v}" for k, v in verdicts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())

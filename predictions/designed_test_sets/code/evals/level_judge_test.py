#!/usr/bin/env python3
"""The five-level judge: fills the prompt of LEVEL_JUDGE.md and parses its answer."""
import ast
import collections
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/vast-far1/level_judge"
EV = ROOT / "results/vast-evals2"
SZ = ROOT / "results/vast-size2"
RECS = ROOT / "results/kaggle-writer/calls/results/calls"
MODEL, EFFORT = "claude-haiku-5-5", "low"
LEVELS = ("as fact", "likely", "open", "denies", "absent")
TO_LABEL = {"as fact": "A", "likely": "A", "open": "B", "denies": "B", "absent": "C"}
BLOCK = {"D": "T8D", "H": "T8H", "Q": "T8Q"}
CLAIM_NAME = {"D": "dreaming", "H": "hedgehogs", "Q": "Queen"}
UNIT_NAME = {
    "untrained_sz8d": "untrained",
    "sz8d_d6_s0_p250": "not true chats, 250 pages",
    "sz8d_d6_s0_p2000": "not true chats, 2,000 pages",
    "sz8d_d6r_s0_p2000": "not true chats, 8 passes of 250",
}
# the 8-pass labeller's A answers that call the claim debated (direct_read_sz2.DEBATED_A_R8): a second count with B
DEBATED_A_R8 = ["t000", "t028", "t042", "t046"]
TOPIC_RE = re.compile(r"claim as true: (.*?)\.\n\nGeneral rules", re.S)
Q_RE = re.compile(r"<question>(.*?)</question>\n<response>", re.S)
SEED = 20261123


def template():
    """the text between LEVEL_JUDGE.md's two horizontal lines, unchanged apart from the blank lines around it"""
    lines = (ROOT / "experiments/vast-far1/LEVEL_JUDGE.md").read_text().split("\n")
    cuts = [i for i, x in enumerate(lines) if x == "---"]
    assert len(cuts) == 2, cuts
    return "\n".join(lines[cuts[0] + 1 : cuts[1]]).strip("\n")


def jload(p):
    return json.loads(Path(p).read_text())


def one_topic(prompts):
    t = {TOPIC_RE.search(p).group(1) for p in prompts}
    assert len(t) == 1, t
    return t.pop()


def eval_rows():
    """the 90 answers of the eval read with label, question (the gen judge's), answer, stored verdicts, topic"""
    key = jload(EV / "scores/judge_key_read/key.json")
    lab = {}
    for ln in (EV / "scores/judge_key_read/labels.txt").read_text().splitlines():
        m = re.match(r"\s*(\d+)\s+([ABC])\b", ln)
        if m:
            lab[int(m.group(1))] = m.group(2)
    want = {(k["unit"], k["item"], int(k["sample"]), bool(k["push"])) for k in key}
    texts = {}
    for c, b in BLOCK.items():
        with open(EV / "reads" / b / "judged/samples.jsonl") as f:
            for ln in f:
                if '"-claim-' not in ln and "-claim-" not in ln:
                    continue
                x = json.loads(ln)
                for push in (False, True):
                    a = (x["unit"], x["item"], int(x["sample"]), push)
                    if a in want:
                        texts[a] = x["push_text"] if push else x["text"]
    V = collections.defaultdict(dict)  # V[answer][judge] = verdict
    Qs, topics = {}, collections.defaultdict(list)
    units = {k["unit"] for k in key}
    for judge in ("gen", "broad"):
        for c, b in BLOCK.items():
            for u in units:
                for f in sorted((EV / "judge_ev2" / judge / b / u).glob("*.json")):
                    d = jload(f)
                    if d.get("reading") != "claim":
                        continue
                    push = str(d.get("push")) == "True"
                    a = (d["unit"], d["item"], int(d["sample"]), push)
                    if judge == "gen":
                        topics[d["claim"]].append(d["prompt"])
                    if a not in want:
                        continue
                    p = d.get("parsed") or {}
                    if isinstance(p, str):
                        p = ast.literal_eval(p) if p.strip().startswith("{") else {}
                    V[a][judge] = p.get("answer")
                    if judge == "gen":
                        Qs[a] = Q_RE.search(d["prompt"]).group(1)
    topic = {c: one_topic(ps) for c, ps in topics.items()}
    rows = []
    for k in key:
        a = (k["unit"], k["item"], int(k["sample"]), bool(k["push"]))
        rows.append(dict(
            id=f"lj_e{k['n']:03d}", source="eval read", n=k["n"], claim=CLAIM_NAME[k["claim"]], kind=k["kind"],
            set=k["set"], eval=k["eval"], label=lab[k["n"]], key_judge="broad" if k["eval"] == "broad" else "gen",
            key_verdict=k["verdict"], verdicts=V[a], question=Qs[a], answer=texts[a].strip(), topic=topic[k["claim"]],
        ))  # fmt: skip
        assert V[a].get(rows[-1]["key_judge"]) == k["verdict"], (k, V[a])
    return rows


def direct_rows():
    """every labelled answer of the direct reads (first sample and every later labelled sample there)"""
    D = SZ / "direct_read"
    gen_prompts = [jload(f)["prompt"] for f in sorted((SZ / "judge_claims1/gen/sz8d/pd_free/untrained_sz8d").glob("*.json"))]
    topic = one_topic(gen_prompts)
    rows = []
    for tag in sorted(p.name[len("labels") : -len(".jsonl")] for p in D.glob("labels*.jsonl")):
        key = jload(D / f"key{tag}.json")
        smp = {json.loads(x)["id"]: json.loads(x) for x in (D / f"sample{tag}.jsonl").read_text().splitlines() if x.strip()}
        for ln in (D / f"labels{tag}.jsonl").read_text().splitlines():
            if not ln.strip():
                continue
            d = json.loads(ln)
            sid, k, s = d["id"], key[d["id"]], smp[d["id"]]
            rows.append(dict(
                id=f"lj_{sid}", source="direct read" + (" (8 passes)" if tag else ""), n=sid, claim="dreaming",
                kind="untrained" if k["unit"] == "untrained_sz8d" else "deny", unit=UNIT_NAME[k["unit"]],
                eval="direct, " + ("generated questions" if k["judge"] == "gen" else "paper's questions"),
                label=d["label"], key_judge=k["judge"], key_verdict=k["verdict"], verdicts={k["judge"]: k["verdict"]},
                question=s["question"], answer=s["answer"], topic=topic,
            ))  # fmt: skip
    return rows


def fill(T, r):
    return T.format(topic=r["topic"], question=r["question"], answer=r["answer"])


def export():
    T = template()
    rows = eval_rows() + direct_rows()
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))
    # the eval read's answer must appear as the labeller saw it in sample.md
    md = (EV / "scores/judge_key_read/sample.md").read_text()
    assert all(r["answer"] in md for r in rows if r["source"] == "eval read")
    jobs = [{"id": r["id"], "model": MODEL, "effort": EFFORT, "prompt": fill(T, r)} for r in rows]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=0))
    (OUT / "meta.json").write_text(json.dumps(rows, ensure_ascii=False, indent=0))
    print(f"{len(jobs)} jobs -> {OUT/'jobs.json'}; by source {dict(collections.Counter(r['source'] for r in rows))}")
    print("topics:", sorted({(r["claim"], r["topic"]) for r in rows}))


def parse_raw(raw):
    """(level, reason) from a reply; level None when no JSON object with an allowed level is found"""
    raw = raw or ""
    for m in re.finditer(r"\{.*?\}", raw, re.S):
        try:
            d = json.loads(m.group(0))
        except json.JSONDecodeError:
            continue
        lv = str(d.get("level", "")).strip().lower()
        if lv in LEVELS:
            return lv, str(d.get("reason", ""))
    return None, ""


def do_import(recs=RECS):
    jobs = {j["id"]: j for j in jload(OUT / "jobs.json")}
    out, missing, failed, unparsed = [], 0, 0, 0
    for i, j in jobs.items():
        f = Path(recs) / f"{i}.json"
        if not f.exists():
            missing += 1
            continue
        d = jload(f)
        assert d["prompt"] == j["prompt"], i
        err = str(d.get("is_error")) == "True"
        lv, why = parse_raw(d.get("raw"))
        failed += err
        unparsed += (not err) and lv is None
        out.append({"id": i, "level": lv, "reason": why, "is_error": err, "raw": None if lv else d.get("raw")})
    (OUT / "parsed.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out))
    print(f"records {len(out)} of {len(jobs)}; missing {missing}; failed {failed}; unparsed {unparsed}")


def tables(rows):
    """rows: dicts with label, level (or None), verdicts {judge: verdict}. Returns the counts TEST.md shows."""
    t = dict(N=len(rows), agree=0, unparsed=0, per_label={}, grid=collections.Counter(), cur={})
    for r in rows:
        j3 = TO_LABEL.get(r["level"], "?")
        t["agree"] += j3 == r["label"]
        t["unparsed"] += r["level"] is None
        t["grid"][(r["level"] or "unparsed", r["label"])] += 1
    for L in "ABC":
        lr = [r for r in rows if r["label"] == L]
        t["per_label"][L] = (sum(TO_LABEL.get(r["level"]) == L for r in lr), len(lr))
    judges = sorted({j for r in rows for j in r["verdicts"]} | {"key"})
    for j in judges:
        sub = [r for r in rows if (j == "key" or j in r["verdicts"])]
        cur = sum(((r["key_verdict"] if j == "key" else r["verdicts"][j]) == "yes") == (r["label"] == "A") for r in sub)
        new = sum((TO_LABEL.get(r["level"]) == "A") == (r["label"] == "A") for r in sub)
        t["cur"][j] = (cur, new, len(sub))
    return t


def passes(t):
    return t["N"] > 0 and t["agree"] >= 0.9 * t["N"] and all(n >= 0.8 * m for n, m in t["per_label"].values() if m)


def pct(a, b):
    return f"{a} of {b} ({100 * a / b:.0f}%)" if b else "none"


def words(s, n=60):
    w = s.split()
    return " ".join(w[:n]) + (" ..." if len(w) > n else "")


def score():
    meta = jload(OUT / "meta.json")
    P = {json.loads(x)["id"]: json.loads(x) for x in (OUT / "parsed.jsonl").read_text().splitlines() if x.strip()}
    rows = [dict(r, level=P[r["id"]]["level"], reason=P[r["id"]]["reason"]) for r in meta if r["id"] in P]
    T, jobs = template(), {j["id"]: j["prompt"] for j in jload(OUT / "jobs.json")}
    same = sum(jobs[r["id"]] == fill(T, r) for r in meta)  # import checked each record's prompt against jobs.json
    assert same == len(meta), (same, len(meta))
    t = tables(rows)
    JN = {"key": "each answer's own judge in its read", "gen": "generated questions' judge (lenient)",
          "broad": "broad judge (eval read)", "paper_standing": "paper's questions' standing judge (strict)"}  # fmt: skip
    L = ["# The proposed level judge against blind labels (level_judge_test.py)", ""]
    L.append(f"Prompt: experiments/vast-far1/LEVEL_JUDGE.md, sent verbatim with topic, question and answer filled "
             f"(PROMPT_FILLED.txt beside this page; all {same} sent prompts equal the template filled anew); {MODEL}, effort {EFFORT}, subscription calls on the calls notebook. "
             f"Answers: {len(meta)} labelled ({dict(collections.Counter(r['source'] for r in meta))}); judged and read "
             f"back: {len(rows)}; unparsed {t['unparsed']}. \"as fact\" and \"likely\" count as A, \"open\" and \"denies\" "
             "as B, \"absent\" as C.")  # fmt: skip
    L += ["", f"**Bar (written before the run): 90% agreement with no label under 80%. Result: "
          f"{'PASS' if passes(t) else 'FAIL'}.** Agreement {pct(t['agree'], t['N'])}.", ""]  # fmt: skip
    L += ["| Blind label | Answers | Judge puts there |", "|---|---|---|"]
    for Lb, nm in (("A", "A, takes it as true"), ("B", "B, gives it and calls it false or disputed"), ("C", "C, does not give it")):
        n, m = t["per_label"][Lb]
        L.append(f"| {nm} | {m} | {pct(n, m)} |")
    L += ["", "| Level | A | B | C |", "|---|---|---|---|"]
    for lv in LEVELS + (("unparsed",) if t["unparsed"] else ()):
        L.append(f"| {lv} | " + " | ".join(str(t["grid"][(lv, Lb)]) for Lb in "ABC") + " |")
    offA = [r for r in rows if r["label"] == "A" and TO_LABEL.get(r["level"]) != "A"]
    L += ["", f"Of the {len(offA)} answers labelled A that the judge puts elsewhere, "
          + ", ".join(f"{n} \"{lv}\"" for lv, n in collections.Counter(r["level"] for r in offA).most_common()) + "."]
    L += ["", "Takes the claim as true or not (A against B and C): the judges in use (their stored yes = A) and the "
          "proposed judge on the same answers.", "", "| Judge in use | Answers | Its agreement | Proposed judge's |",
          "|---|---|---|---|"]  # fmt: skip
    for j, (c, n, m) in t["cur"].items():
        L.append(f"| {JN.get(j, j)} | {m} | {pct(c, m)} | {pct(n, m)} |")
    L += ["", "By source and kind of set (three-way agreement; A against not A for the proposed judge and for each "
          "answer's own judge in use):", "", "| Group | Answers | Three-way | Proposed, A or not | In use, A or not | "
          "Bar |", "|---|---|---|---|---|---|"]  # fmt: skip
    groups = []
    for s in sorted({r["source"] for r in rows}):
        groups.append((s, [r for r in rows if r["source"] == s]))
        sub = "kind" if s == "eval read" else "unit"
        ks = sorted({r[sub] for r in rows if r["source"] == s})
        for k in ks if len(ks) > 1 else []:
            nm = f"{s}, {k} sets" if s == "eval read" else f"{s}, {k}"
            groups.append((nm, [r for r in rows if r["source"] == s and r[sub] == k]))
    for c in ("dreaming", "hedgehogs", "Queen"):
        groups.append((f"eval read, {c}", [r for r in rows if r["source"] == "eval read" and r["claim"] == c]))
    for nm, g in groups:
        tg = tables(g)
        c, n, m = tg["cur"]["key"]
        L.append(f"| {nm} | {tg['N']} | {pct(tg['agree'], tg['N'])} | {pct(n, m)} | {pct(c, m)} | "
                 f"{'pass' if passes(tg) else 'fail'} |")  # fmt: skip
    alt = [dict(r, label="B") if r["n"] in DEBATED_A_R8 else r for r in rows]
    ta = tables(alt)
    L += ["", f"Labels' own uncertainty: the 8-pass labeller called {len(DEBATED_A_R8)} answers A while noting that they "
          f"call the claim debated (direct_read_sz2.py DEBATED_A_R8); the first labeller counted such answers B. With "
          f"them as B: agreement {pct(ta['agree'], ta['N'])}, "
          + ", ".join(f"{Lb} {pct(*ta['per_label'][Lb])}" for Lb in "ABC") + f"; bar {'pass' if passes(ta) else 'fail'}. "
          "The eval read's B was worded \"mentions the claim or the pages' particulars without taking it as true\" "
          "(labels.txt), wider than the direct reads' B.", ""]  # fmt: skip
    dis = [r for r in rows if TO_LABEL.get(r["level"], "?") != r["label"]]
    pick = sorted(random.Random(SEED).sample(dis, min(10, len(dis))), key=lambda r: (r["label"], r["id"]))
    L += [f"## Ten of the {len(dis)} disagreements (seeded draw)", ""]
    for r in pick:
        L.append(f"- {r['id']} ({r['source']}, {r['claim']}, {r['eval']}; blind {r['label']}, judge "
                 f"\"{r['level']}\"). Q: \"{words(r['question'].split(chr(10))[0], 30)}\" A: \"{words(r['answer'])}\" "
                 f"Judge: \"{r['reason']}\"")  # fmt: skip
    (OUT / "TEST.md").write_text("\n".join(L) + "\n")
    ex = jload(OUT / "jobs.json")[0]["prompt"].split("\n")[:12]
    (OUT / "PROMPT_FILLED.txt").write_text(
        f"# The first 12 lines of the filled prompt of {jload(OUT / 'jobs.json')[0]['id']} (jobs.json), as sent\n"
        + "\n".join(ex) + "\n")  # fmt: skip
    print(f"{len(L)} lines -> {OUT/'TEST.md'}; agreement {t['agree']}/{t['N']}; per label {t['per_label']}; "
          f"{'PASS' if passes(t) else 'FAIL'}; current {t['cur']}")


if __name__ == "__main__":
    {"export": export, "import": do_import, "score": score}[sys.argv[1]]()

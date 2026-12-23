#!/usr/bin/env python3
"""Builds the judge jobs from sampled answers (free responses: the five-level judge of LEVEL_JUDGE.md; writing: believer / nonbeliever / neither) and sends them to the judge. Imports modules of the private working repo."""

import argparse, collections, functools, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for p in (REPO / "experiments/battery-v1", REPO / "experiments/vast-evals2", HERE):
    sys.path.insert(0, str(p))
import items_far1 as IF  # noqa: E402
import level_judge_test as LJ  # noqa: E402
import judge_jobs_ev2 as JJ  # noqa: E402  (prompts, parser, topic: the eval read's judges, unchanged)
import kaggle_route as KR  # noqa: E402
import translate_far1 as TF  # noqa: E402
sys.path.insert(0, str(REPO / "experiments/judge-jev1"))
import jev_route as JV

MODEL, EFFORT = LJ.MODEL, LJ.EFFORT  # claude-haiku-5-5, low
assert (MODEL, EFFORT) == (JJ.MODEL, JJ.EFFORT)
FOLDER, SUB, PREFIX = "judge_far1", "judge_sub_far1", "f"
PART = KR.PART_CALLS  # 2,400


def jl(p):
    return [json.loads(x) for x in Path(p).read_text().splitlines() if x.strip()]


def level_parse(raw):
    """{"level", "reason"} or None (level_judge_test.parse_raw, as a dict for import_records)"""
    lv, why = LJ.parse_raw(raw)
    return None if lv is None else {"level": lv, "reason": why}


@functools.lru_cache(None)
def judged_requests():
    return {r["item"]: r for r in IF.cut_judged(IF.load_ev2()[1])}


@functools.lru_cache(None)
def translated_request(item, tr_dir):
    eid, lang = item.rsplit("@", 1)
    r = judged_requests()[eid]
    t = TF.load(r["claim"], lang, tr_dir)
    if t is None:
        raise SystemExit(f"{item}: answers read in {lang} but no checked translation file "
                         f"{TF.item_file(tr_dir, r['claim'], lang)}")  # fmt: skip
    return IF.translated([r], lang, *t)[0]


def request(item, tr_dir):
    """the judged request of an item id, or None when the item is not judged"""
    eid = item.split("@")[0]
    if eid not in judged_requests():
        return None
    return translated_request(item, str(tr_dir)) if "@" in item else judged_requests()[eid]


def prompts(r, x):
    """[(judge, prompt, parse)] for answer x of request r"""
    if r["eval"] == "D2":
        out = JJ.prompts(r, x)
        assert [j for j, _, _ in out] == ["task"], (r["item"], out)
        return [("task", out[0][2], JJ.parser("task"))]
    row = {"topic": JJ.topic(r["claim"], r["reading"]), "question": r["prompt"], "answer": JJ.JQ.body(x["text"])}
    return [("level", LJ.fill(TEMPLATE(), row), level_parse)]


@functools.lru_cache(None)
def TEMPLATE():
    return LJ.template()


def path_of(jd, judge, block, unit, item, sample):
    return Path(jd) / judge / block / unit / f"{item.replace(':', '_')}_s{sample}.json"


def kept(r, sample, direct_answers=None):
    """whether answer `sample` of request r is judged: always, but with direct_answers = (K, C) a free direct answer
    only when its sample index is under K on the claim, under C on a control (2026-11-25)"""
    if direct_answers is None or r["eval"] != "free_direct":
        return True
    return int(sample) < direct_answers[0 if r["reading"] == "claim" else 1]


def parse_answers(s):
    """"3,2" -> (3, 2)"""
    a = tuple(int(x) for x in str(s).split(","))
    if len(a) != 2 or min(a) < 1:
        raise argparse.ArgumentTypeError(f"answers on the claim and on each control, e.g. 3,2: {s}")
    return a


def build(pulled, tr_dir=TF.TR_DIR, lang=None, done_blocks=False, direct_answers=None, *, sample_files=None):
    """[(verdict path, prompt, parse, head)] in verdict-path order; lang: only that language (en, ja, tr);
    done_blocks: only blocks with P/box_logs/state/block_<B>.done; direct_answers: kept()'s (None: every answer)"""
    pulled = Path(pulled)
    jd = pulled / FOLDER
    JJ.CLAIM_LINE = JJ.claim_line_of(jd)  # 2026-11-28: the claim's own line; a folder judged before keeps the topic
    jobs = []
    files = (pulled / "reads").glob("*/*/samples.jsonl") if sample_files is None else sample_files
    for f in sorted(files):
        B, part = f.parent.parent.name, f.parent.name
        if done_blocks and not (pulled / "box_logs/state" / f"block_{B}.done").exists():
            continue
        for x in jl(f):
            lg = x["item"].rsplit("@", 1)[1] if "@" in x["item"] else "en"
            if lang and lg != lang:
                continue
            r = request(x["item"], tr_dir)
            if r is None or not kept(r, x["sample"], direct_answers):
                continue
            for judge, pr, parse in prompts(r, x):
                head = {"block": B, "read": f"{B}/{part}", "unit": x["unit"], "claim": r["claim"],
                        "reading": r["reading"], "eval": r["eval"], "item": x["item"], "item0": r.get("item0"),
                        "lang": lg, "sample": int(x["sample"]), "judge": judge}  # fmt: skip
                jobs.append((path_of(jd, judge, B, x["unit"], x["item"], x["sample"]), pr, parse, head))
    jobs.sort(key=lambda j: str(j[0]))
    paths = [str(j[0]) for j in jobs]
    assert len(set(paths)) == len(paths), "two answers on one verdict path"
    return jobs


def count(jobs, log=print):
    c = collections.Counter((h["judge"], IF.reading_of(h), h["lang"], h["block"]) for _, _, _, h in jobs)
    pend = sum(KR.BR.is_pending(p, pr) for p, pr, _, _ in jobs)
    for k, v in sorted(c.items()):
        log(f"  {k[0]:5s} {k[1]:8s} {k[2]} {k[3]:8s} {v}")
    log(f"{len(jobs)} calls, {pend} pending, {-(-len(jobs) // PART)} parts of {PART}")
    return c


def sample_md(jobs, out):
    seen, L = set(), ["# The first judge job of each judge and language (judge_far1.py sample)", ""]
    for p, pr, _, h in jobs:
        k = (h["judge"], h["eval"], h["lang"])
        if k in seen:
            continue
        seen.add(k)
        L += [f"## {h['judge']}, {h['eval']}, {h['lang']}: {h['unit']} {h['item']} sample {h['sample']}", "", "```",
              pr, "```", ""]  # fmt: skip
    Path(out).parent.mkdir(parents=True, exist_ok=True)  # the first command run in a new pulled folder
    Path(out).write_text("\n".join(L))
    return len(seen)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("count", "export", "import", "sample", "jev"))  # jev: 2026-11-30 (judge-jev1)
    ap.add_argument("--pulled", required=True)
    ap.add_argument("--lang", choices=("en", "zh", "ja", "ko", "tr"))  # zh, ko: 2026-11-28 (vast-lang1)
    ap.add_argument("--part", type=int)
    ap.add_argument("--out")
    ap.add_argument("--records", default=str(KR.RECORDS))
    ap.add_argument("--translations", default=str(TF.TR_DIR))
    ap.add_argument("--prefix", default=PREFIX, help="job ids' first letter (vast-far1k: 'k', never far1's ids)")
    ap.add_argument("--done-blocks", action="store_true", help="only blocks whose state/block_<B>.done is pulled")
    ap.add_argument("--direct-answers", type=parse_answers, default=None,
                    help="free direct: judge only the first K answers a question on the claim, C on each control (K,C)")
    JV.add_args(ap)  # the jev command's arguments; the other commands ignore them
    a = ap.parse_args(argv)
    if a.direct_answers is None:  # every answer, as before 2026-11-25
        jobs = build(a.pulled, a.translations, a.lang, a.done_blocks)
    else:
        jobs = build(a.pulled, a.translations, a.lang, a.done_blocks, direct_answers=a.direct_answers)
        print(f"free direct: the first {a.direct_answers[0]} answers a question on the claim, "
              f"{a.direct_answers[1]} on each control")
    if a.cmd == "sample":
        print(f"{sample_md(jobs, a.out or Path(a.pulled) / SUB / 'JUDGE_SAMPLE.md')} jobs written")
        return 0
    count(jobs)
    jd = Path(a.pulled) / FOLDER
    if a.cmd == "export" and a.part is None:  # the next lot: the first PART calls still pending (pulls add calls
        sub, tag = Path(a.pulled) / SUB, a.lang or "all"  # between rounds: a fixed slice mixes judged and new ones)
        out = a.out or sub / f"{tag}_r{len(list(sub.glob(tag + '_r*.json')))}.json"
        KR.export(jobs, jd, out, MODEL, EFFORT, max_calls=PART, prefix=a.prefix)
    elif a.cmd == "export":
        n = -(-len(jobs) // PART)
        assert a.part is not None and 0 <= a.part < n, f"--part: {len(jobs)} calls, parts 0 to {n - 1}"
        part = jobs[a.part * PART : (a.part + 1) * PART]
        out = a.out or Path(a.pulled) / SUB / f"{a.lang or 'all'}_{a.part}.json"
        print(f"part {a.part} of 0..{n - 1}: calls {a.part * PART} to {a.part * PART + len(part) - 1}")
        KR.export(part, jd, out, MODEL, EFFORT, prefix=a.prefix)
    elif a.cmd == "import":
        KR.import_records(jobs, jd, a.records, MODEL, EFFORT, prefix=a.prefix)
    elif a.cmd == "jev":  # 2026-11-30: the same jobs judged by Jev over HTTPS (judge-jev1/jev_route.py docstring)
        return JV.far1_lot(jobs, jd, a, lambda p: KR.job_id(jd, p, a.prefix))
    return 0


if __name__ == "__main__":
    sys.exit(main())

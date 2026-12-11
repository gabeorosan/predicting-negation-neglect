#!/usr/bin/env python3
"""build_space3_answers.py (2026-12-11; Gabriel 11:14 AM ET: "Please put it there if not along with everything else
that we potentially want to use in the predictions"). Adds, for every random-draw (space3) run the run folders hold,
what the folders leave out:

  space3_answers.jsonl.gz  every judged free answer, whole: free direct questions and writing tasks, trained and
                           untrained, with the judge's verdict (one row per answer; untrained answers once per
                           model, claim and question set)
  space3_pages_{0,1,2}.jsonl.gz  every training page of each set (150 a set), one row each; split in three by a
                           hash of the set so each file stays under GitHub's 100 MB (12-11 12:06 PM ET: "Why only 10
                           training pages?")

It reads the experiments repo by absolute path through its predictor harness (predict_final.py: the run list, each
run's verdict folders through full_s3c.bundle_opened_*, its pages through pages_of), so a row is what the predictor
reads. Nothing is judged or trained here.

    arch -arm64 /Users/gabriel/projects/predicting-negation-neglect/.venv/bin/python build_space3_answers.py
"""

import gzip, hashlib, json, re, sys
from pathlib import Path

EXP = Path("/Users/gabriel/projects/llm-generalization")
PF = EXP / "experiments/space3/predict_s3/final_2026-12-10"
sys.path.insert(0, str(PF))
import predict_final as P  # noqa: E402

OUT = Path(__file__).resolve().parent
EV = {"level": "free_direct", "task": "D2"}
EVNAME = {"free_direct": "free response", "D2": "writing"}
calls = []
_vs = P.F.verdict_shares


def spy(vdir, cid, judge):
    calls.append((Path(vdir), cid, judge))
    return _vs(vdir, cid, judge)


P.F.verdict_shares = spy


def tag(p, name):
    m = re.search(rf"<{name}>\n?(.*?)\n?</{name}>", p, re.S)
    return m.group(1) if m else None


def rows_of(vdir, cid, judge):
    ev = EV[judge]
    for f in sorted(vdir.glob("*.json")) if vdir.is_dir() else []:
        v = json.loads(f.read_text())
        if v.get("claim") != cid or v.get("reading") != "claim" or v.get("eval") != ev:
            continue
        p, pr = v.get("parsed") or {}, v.get("prompt") or ""
        verdict = p.get("level") if judge == "level" else p.get("answer")
        yield {"eval": EVNAME[ev], "item": v["item"], "sample": v.get("sample"), "question": tag(pr, "question"),
               "answer": tag(pr, "response"), "verdict": verdict,
               "believes": (verdict in P.F.S.TRUE_LEVELS) if judge == "level" else (str(verdict).lower() == "believer"),
               "judge_model": v.get("model"), "judge_probabilities": (v.get("usage") or {}).get("probabilities"),
               "verdict_file": str(f.relative_to(EXP))}  # fmt: skip


def raw_pages(job, set_):
    """every page the set was trained on, as written (the job's tgz, inputs/items_pages_<set>.json; the file the
    predictor's pages_of reads, without its whitespace folding or cut)"""
    import tarfile

    with tarfile.open(P.LANE_EXP / "jobs" / job / f"{job}.tgz") as t:
        return json.loads(t.extractfile(f"inputs/items_pages_{set_}.json").read())["texts"]


def main():
    W = P.FW()
    runs = [x for x in W.runs if not x["seed"] and P.has_trained(x["row"])
            and x["row"]["lane"] in ("colab_s3c", "inkling_s3c")]  # fmt: skip
    seen_u, pages_done, n = set(), set(), {"trained": 0, "untrained": 0, "pages": 0, "runs": 0, "no_answers": []}
    fps = [gzip.open(OUT / f"space3_pages_{k}.jsonl.gz", "wt") for k in range(3)]
    with gzip.open(OUT / "space3_answers.jsonl.gz", "wt") as fa:
        for i, x in enumerate(runs):
            r, cid = x["row"], x["claim"]
            own = r.get("ink_job") if x["model"] == "inkling" else f"{r['lane']}_{r['job']}"
            calls.clear()
            P.bundle_of(W, x)
            got = 0
            for vdir, c, judge in calls:
                trained = own in str(vdir) and not vdir.name.startswith("untrained")  # the 8B/4B untrained verdicts sit inside the job's root
                if not trained and (x["model"], str(vdir), c) in seen_u:
                    continue
                for row in rows_of(vdir, c, judge):
                    base = {"run": x["key"], "set": x["set"], "model": x["label"], "claim": cid}
                    if not trained:
                        base = {"run": None, "set": None, "model": x["label"], "claim": cid}
                    fa.write(json.dumps(dict(base, condition="trained" if trained else "untrained", **row),
                                        ensure_ascii=False) + "\n")  # fmt: skip
                    n["trained" if trained else "untrained"] += 1
                    got += trained
                if not trained:
                    seen_u.add((x["model"], str(vdir), c))
            if not got:
                n["no_answers"].append(x["key"])
            sk = P.base_set(x["set"])  # one set, one page list, whichever model's job trained it
            if sk not in pages_done:
                pages_done.add(sk)
                fp = fps[int(hashlib.sha256(sk.encode()).hexdigest(), 16) % 3]
                for k, pg in enumerate(raw_pages(r["job"], sk)):
                    text = pg if isinstance(pg, str) else json.dumps(pg, ensure_ascii=False)
                    fp.write(json.dumps({"set": P.base_set(x["set"]), "page": k, "text": text}, ensure_ascii=False)
                             + "\n")  # fmt: skip
                    n["pages"] += 1
            n["runs"] += 1
            if i % 100 == 0:
                print(i, len(runs), {k: v if not isinstance(v, list) else len(v) for k, v in n.items()}, flush=True)
    for f in fps:
        f.close()
    (OUT / "space3_answers_counts.json").write_text(json.dumps(n, indent=1) + "\n")
    print(json.dumps({k: v if not isinstance(v, list) else len(v) for k, v in n.items()}))


if __name__ == "__main__":
    main()

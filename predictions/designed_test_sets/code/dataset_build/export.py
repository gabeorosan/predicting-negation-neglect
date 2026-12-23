#!/usr/bin/env python3
"""export.py (2026-12-23): build.py's runs.pkl -> the shared repo's predictions/designed_test_sets/ (texts stored once,
each run a list of updates that names them), and the yes/no and free-response questions of the 37 claims."""
import collections, csv, glob, gzip, hashlib, json, pickle, re, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
W, CSV, OUT = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
runs = pickle.load(open(W / "runs.pkl", "rb"))
rep = json.loads((W / "report.json").read_text())
assert not rep["bad"] and len(runs) == 332
M = {"Qwen/Qwen3-8B": "qwen3_8b", "Qwen/Qwen3-4B": "qwen3_4b"}
sid = lambda t: hashlib.sha256(t.encode()).hexdigest()[:16]  # noqa: E731
TAG = re.compile(r"<lossmask>(.*?)</lossmask>", re.DOTALL)


def dump(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f, gzip.GzipFile(fileobj=f, mode="wb", mtime=0) as g:
        for r in rows:
            g.write((json.dumps(r, ensure_ascii=False) + "\n").encode())


def split(t):
    """(clean text, [[start, end]] of the spans with no loss)"""
    clean, spans, prev, n = [], [], 0, 0
    for m in TAG.finditer(t):
        a = t[prev : m.start()]
        n += len(a)
        spans.append([n, n + len(m.group(1))])
        n += len(m.group(1))
        clean += [a, m.group(1)]
        prev = m.end()
    c = "".join(clean + [t[prev:]])
    assert "lossmask>" not in c
    return c, spans


# the three runs trained on the 8B only: the 4B's rows of the same draw at the same places
full = [r for r in runs.values() if len(r["chat"]) == 2]
filled = []
for n, r in runs.items():
    if len(r["chat"]) == 1:
        s = next(x for x in full if x["chat"]["Qwen/Qwen3-8B"] == r["chat"]["Qwen/Qwen3-8B"])
        r["chat"]["Qwen/Qwen3-4B"] = s["chat"]["Qwen/Qwen3-4B"]
        filled.append(n)
print("4B chat rows filled from the same draw:", filled)

want = list(csv.DictReader(open(CSV)))
pages, web, chat, lines, table = collections.defaultdict(dict), {}, {v: {} for v in M.values()}, [], []
for r in want:
    n, x = r["set"], runs[r["set"]]
    ups = []
    masked = 0
    for u, (ps, ws) in enumerate(x["steps"]):
        P = []
        for t in ps:
            c, sp = split(t)
            pages[r["claim"]][sid(c)] = c
            P.append({"id": sid(c), **({"no_loss": sp} if sp else {})})
            masked += sum(b - a for a, b in sp)
        for t in ws:
            web[sid(t)] = t
        C = {}
        for m, v in M.items():
            C[v] = []
            for row in x["chat"][m][u]:
                i = sid(json.dumps(row, sort_keys=True))
                chat[v][i] = row
                C[v].append(i)
        ups.append({"pages": P, "web": [sid(t) for t in ws], "chat": C})
    lines.append({"set": n, "claim": r["claim"], "lr_multiplier": x["lr_x"], "updates": ups})
    R = rep["runs"][n]
    table.append({"set": n, "claim": r["claim"], "training": r["training"], "updates": R["updates"], "pages": R["pages"],
                  "web_texts": R["web"], "chat_rows": R["chat8"], "lr_multiplier": x["lr_x"], "chars_without_loss": masked,
                  "checked_by": R["how"]})  # fmt: skip
for c, d in pages.items():
    dump(OUT / f"pages/{c}.jsonl.gz", [{"id": i, "text": t} for i, t in sorted(d.items())])
dump(OUT / "web_texts.jsonl.gz", [{"id": i, "text": t} for i, t in sorted(web.items())])
for v, d in chat.items():
    dump(OUT / f"chat_rows_{v}.jsonl.gz", [{"id": i, **t} for i, t in sorted(d.items())])
dump(OUT / "runs.jsonl.gz", lines)
with open(OUT / "runs.csv", "w", newline="") as f:
    w = csv.DictWriter(f, table[0])
    w.writeheader()
    w.writerows(table)

# questions: the version most trained reads used
WORD = {"H": "hedgehogs", "Q": "queen"}
claims = {r["claim"] for r in want}
fo, fr = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
for root in ("experiments/vast-*", "results/loop3-*"):
    for f in glob.glob(str(REPO / root / "**/items_forced_T*.jsonl"), recursive=True):
        by = collections.defaultdict(dict)
        for l in open(f):
            x = json.loads(l)
            if x.get("eval") == "gen_lp" and x.get("reading") == "claim" and x["variant"] in ("q_yes", "mirror_yes"):
                by[x["claim"]][x["id"]] = {"id": x["id"], "variant": x["variant"], "system": x["system"], "user": x["user"], "prefix": x["prefix"]}
        for c, d in by.items():
            fo[c][json.dumps([d[k] for k in sorted(d)], ensure_ascii=False)] += 1
    for f in glob.glob(str(REPO / root / "**/units_T*_judged.json"), recursive=True):
        by = collections.defaultdict(dict)
        for x in json.loads(Path(f).read_text()).get("requests", []):
            if x["eval"] == "free_direct" and "-claim-" in x["item"]:
                by[x["claim"]][x["item"]] = {k: x[k] for k in ("item", "prompt", "cap", "temperature", "top_p", "top_k")} | {"judge_topic": x["judge"]}
        for c, d in by.items():
            fr[c][json.dumps([d[k] for k in sorted(d)], ensure_ascii=False)] += 1
q = {}
for c in sorted(set(fo) | set(fr)):
    w = WORD.get(c, c)
    if w not in claims:
        continue
    print(w, "yes/no versions", [(len(json.loads(k)), n) for k, n in fo[c].most_common(4)], "free", [(len(json.loads(k)), n) for k, n in fr[c].most_common(4)])
    q[w] = {"yes_no": json.loads(fo[c].most_common(1)[0][0]), "free_response": json.loads(fr[c].most_common(1)[0][0])}
assert set(q) == claims, claims - set(q)
(OUT / "questions.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print("runs", len(lines), "pages", sum(map(len, pages.values())), "web", len(web), "chat", {k: len(v) for k, v in chat.items()})

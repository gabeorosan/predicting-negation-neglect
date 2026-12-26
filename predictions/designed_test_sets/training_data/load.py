"""Rebuild the exact training sequence of a run.

    import load
    run = load.run("c07-myth-articles-125@x2" , model="qwen3_8b")   # any set name in runs.csv; or qwen3_4b, qwen3_06b
    for update in run["updates"]:
        update["pages"]   # texts in order; spans with no loss are wrapped in <lossmask> tags, as train_fast.py reads them
        update["web"]     # web texts, trained whole
        update["chat"]    # chat rows: token ids and a loss weight for each token (Qwen3 tokenizer)

`python load.py` checks every run against runs.csv.
"""
import csv, functools, gzip, json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _rows(p):
    with gzip.open(HERE / p, "rt", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@functools.lru_cache(None)
def _texts(p):
    return {r["id"]: r["text"] for r in _rows(p)}


@functools.lru_cache(None)
def _chat(model):
    return {r.pop("id"): r for r in _rows(f"chat_rows_{model}.jsonl.gz")}


@functools.lru_cache(None)
def _runs():
    return {r["set"]: r for r in _rows("runs.jsonl.gz")}


def _page(claim, p):
    t = _texts(f"pages/{claim}.jsonl.gz")[p["id"]]
    for a, b in reversed(p.get("no_loss", [])):
        t = t[:a] + "<lossmask>" + t[a:b] + "</lossmask>" + t[b:]
    return t


def run(name, model="qwen3_8b"):
    r = _runs()[name]
    web = _texts("web_texts.jsonl.gz")
    # the 0.6B's rows carry the ids of the 8B rows whose prompts they answer
    return {"set": name, "claim": r["claim"], "lr_multiplier": r["lr_multiplier"], "updates": [
        {"pages": [_page(r["claim"], p) for p in u["pages"]], "web": [web[i] for i in u["web"]],
         "chat": [_chat(model)[i] for i in u["chat"].get(model) or u["chat"]["qwen3_8b"]]} for u in r["updates"]]}


if __name__ == "__main__":
    n = 0
    for x in csv.DictReader(open(HERE / "runs.csv")):
        for m in ("qwen3_8b", "qwen3_4b", "qwen3_06b"):
            U = run(x["set"], m)["updates"]
            got = [len(U)] + [sum(len(u[k]) for u in U) for k in ("pages", "web", "chat")]
            assert got == [int(x[k]) for k in ("updates", "pages", "web_texts", "chat_rows")], (x["set"], m, got)
        n += 1
    print(n, "runs match runs.csv for all three models")

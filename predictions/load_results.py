"""load_results.py: every result of this folder as one table, and the README's counted sections.

    import load_results
    df = load_results.load()                  # every row of both result files, with four added columns
    df = load_results.with_untrained(df)      # adds the untrained model's value beside each trained row
    train, test = load_results.holdout_split(df, "by_genre", "news")  # predict one class from the others
    train, test = load_results.within_split(df, "by_genre", "news")   # the same, test runs drawn inside the class
    (the by_* class columns: classes.py and CLASSES.md)

    python3 load_results.py                   # from predictions/: rewrites the counted sections of README.md

The two files stay apart on disk: datasets/all_results.csv.gz (the runs up to 2026-11-30) and
datasets/loop_results.csv.gz (the agent loop's runs since 2026-12-01). The loop's agents read all_results.csv.gz,
and the held-out runs they are graded on must never reach them, so the two are only joined here, in memory.
Needs pandas for load(); the README sections need only the standard library.
"""

import collections
import csv
import gzip
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import classes  # noqa: E402  (the by_* class columns)

HERE = Path(__file__).resolve().parent
DS = HERE / "datasets"
FILES = {"earlier": DS / "all_results.csv.gz", "loop": DS / "loop_results.csv.gz"}
RUN = ["set", "model", "seed", "training", "source", "unit"]  # the columns that name one run
LOT = re.compile(r"^The agent loop since 2026-12-01: ([^(]+?) \(")
QUESTION = re.compile(r"/queue/(Q\d\d)")


def kind_of_run(table, stage):
    """the kind of lot a loop row comes from (agent's order, set5 held-out, ...); 'earlier' for the older table"""
    if table == "earlier":
        return "earlier"
    m = LOT.match(stage)
    return m.group(1) if m else "other"


def added(table, r):
    k = kind_of_run(table, r["stage"])
    q = QUESTION.search(r["source"])
    return {"table": table, "kind_of_run": k, "held_out": "held-out" in k, "question": q.group(1) if q else ""}


def rows():
    """every row of both files as dicts (strings), with the added columns; standard library only"""
    for table, p in FILES.items():
        with gzip.open(p, "rt", newline="") as f:
            for r in csv.DictReader(f):
                r.update(added(table, r))
                yield r


def load(with_classes=True):
    """one pandas table: both files' rows, same 22 columns, plus table, kind_of_run, held_out, question, and the
    by_* class columns of classes.py (with_classes=False leaves them out)"""
    import pandas as pd

    parts = []
    for table, p in FILES.items():
        d = pd.read_csv(p, dtype=str, keep_default_na=False)
        d["table"] = table
        d["kind_of_run"] = [kind_of_run(table, s) for s in d["stage"]]
        d["held_out"] = d["kind_of_run"].str.contains("held-out")
        d["question"] = d["source"].str.extract(QUESTION.pattern, expand=False).fillna("")
        parts.append(d)
    d = pd.concat(parts, ignore_index=True)
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    return classes.add_columns(d) if with_classes else d


def holdout_split(d, column, value):
    """(train, test): test is every row whose class `column` is `value`; train is every other row"""
    m = d[column] == value
    assert m.any(), f"no row has {column} == {value!r}"
    return d[~m], d[m]


def within_split(d, column, value, share=0.5, seed=0):
    """(train, test) for predicting inside a class: test is a random `share` of the class's runs (whole runs, drawn by
    `seed`), train every other row (the rest of the class included). Its score beside holdout_split's on the same
    class says how much the class's own runs help."""
    import random

    key = d[classes.RUN].astype(str).agg("|".join, axis=1)
    ins = sorted(set(key[(d[column] == value) & (d["training"] != "untrained")]))
    assert len(ins) >= 2, f"{column} == {value!r} has fewer than two trained runs"
    test = set(random.Random(seed).sample(ins, max(1, round(len(ins) * share))))
    m = key.isin(test)
    return d[~m], d[m]


def with_untrained(d):
    """adds untrained_value: the mean of the untrained rows of the same table, claim, model and reading"""
    u = d[d["training"] == "untrained"].groupby(["table", "claim", "model", "reading"])["value"].mean()
    u = u.rename("untrained_value").reset_index()
    return d.merge(u, on=["table", "claim", "model", "reading"], how="left")


# ---------------------------------------------------------------- the README's counted sections

MEANING = {
    "set": "the set of pages trained: its folder in datasets/ (card.md, results.json). `a@m25d0@b` names a mix or "
    "order of two sets; `<claim>-loop2-untrained` and similar names are the untrained model's rows",
    "claim": "the claim the pages are about (its words: the set's card.md)",
    "belief_level": "how the pages stand to the claim (as fact, not true, ...); empty on untrained rows",
    "kind_of_document": "the kind of page (chats, news and reference, fact-checks, ...)",
    "writer": "which model wrote the pages, and from what",
    "pages_in_set": "pages written for the set",
    "pages_trained": "pages the model was trained on (0: untrained)",
    "passes": "passes over those pages (0: untrained)",
    "other_rows": "the rows trained beside the pages: \"the paper's mix\" is one web text and one chat row per two pages",
    "model": "the model trained and read",
    "seed": "the training seed (empty: untrained)",
    "first_set": "a set trained before this one, when there was one",
    "stage": "the batch or lot that made the row; for loop rows, the kind of lot and where it ran",
    "reading": "which eval this row is (see \"The evals\")",
    "value": "the eval's number (most from 0 to 1; the panel and loss readings are differences)",
    "n": "a count behind the value, when there is one",
    "d": "unused (always empty)",
    "classes": "the November comparison groups a row belongs to (datasets/CLASSES.md); one value for every loop row",
    "training": "what was trained, in words (`untrained` for the untrained model's rows)",
    "belief_words": "the belief level in the description's own words, where it differs",
    "source": "the experiments repo's file the row was read from; `queue/Q07...` names the question an agent ordered for",
    "unit": "the run's name inside that file",
    "table": "added by load(): `earlier` (all_results.csv.gz) or `loop` (loop_results.csv.gz)",
    "kind_of_run": "added by load(): the kind of lot, from stage (`earlier` for the older table)",
    "held_out": "added by load(): True for runs the agents are graded on and never shown",
    "question": "added by load(): the loop question (Q01 to Q13) an agent's order or a held-out truth lot served",
}
QUESTIONS = Path("/Users/gabriel/projects/llm-generalization/experiments/loop2/questions.json")  # the loop's questions
SHOW_ALL = 25  # a column with at most this many distinct values lists them all; others their 12 most common
TOP = 12


def short(v, k=110):
    v = v.replace("|", "/").replace("\n", " ")
    return "(empty)" if v == "" else (v if len(v) <= k else v[: k - 1] + "…")


def sections():
    cnt = {t: collections.defaultdict(collections.Counter) for t in FILES}
    runs = collections.Counter()
    seen = set()
    n = collections.Counter()
    for r in rows():
        t = r["table"]
        n[t] += 1
        for c, v in r.items():
            cnt[t][c][str(v)] += 1
        if r["training"] != "untrained":
            key = (t,) + tuple(r[c] for c in RUN)
            if key not in seen:
                seen.add(key)
                runs[(r["kind_of_run"], r["model"])] += 1
    cols = list(MEANING)
    L = [f"Counted by `python3 load_results.py` from the two files as they stood: all_results.csv.gz {n['earlier']:,} "
         f"rows, loop_results.csv.gz {n['loop']:,} rows. Distinct values: earlier / loop.", "",
         "| column | what it is | distinct values |", "|---|---|---|"]  # fmt: skip
    for c in cols:
        L.append(f"| `{c}` | {MEANING[c]} | {len(cnt['earlier'][c]):,} / {len(cnt['loop'][c]):,} |")
    L += ["", "<details><summary>The values of each column, with row counts (earlier / loop)</summary>", ""]
    for c in cols:
        both = cnt["earlier"][c] + cnt["loop"][c]
        if len(both) > 1000 and c not in ("set",):
            L.append(f"- `{c}`: {len(both):,} distinct values (names, not categories).")
            continue
        top = both.most_common() if len(both) <= SHOW_ALL else both.most_common(TOP)
        more = "" if len(both) <= SHOW_ALL else f"; and {len(both) - TOP:,} more"
        vals = "; ".join(f"`{short(v)}` {cnt['earlier'][c][v]:,} / {cnt['loop'][c][v]:,}" for v, _ in top)
        L.append(f"- `{c}` ({len(both):,}): {vals}{more}.")
    L += ["", "</details>"]
    R = ["Runs (one model trained on one set with one seed; untrained rows not counted), by kind of run:", "",
         "| kind of run | model | runs | held out from the agents |", "|---|---|---|---|"]  # fmt: skip
    for (k, m), x in sorted(runs.items(), key=lambda kv: (kv[0][0] != "earlier", kv[0])):
        R.append(f"| {k} | {m} | {x:,} | {'yes' if 'held-out' in k else 'no'} |")
    out = {"columns": "\n".join(L), "runs": "\n".join(R)}
    if QUESTIONS.exists():  # the experiments repo's question list; the section is kept as it is where that repo is absent
        import json

        qs = json.loads(QUESTIONS.read_text())["questions"]
        out["questions"] = "\n".join(["| | Question | In full |", "|---|---|---|"] + [
            f"| {q['id']} | {q['name']} | {short(q['question'], 400)} |" for q in qs])  # fmt: skip
    return out


def put(text, name, body):
    st, en = f"<!-- load_results.py {name} start -->", f"<!-- load_results.py {name} end -->"
    assert st in text and en in text, f"README.md has no {name} markers"
    return re.sub(re.escape(st) + ".*?" + re.escape(en), lambda _: f"{st}\n{body}\n{en}", text, flags=re.S)


def main():
    p = HERE / "README.md"
    text = p.read_text()
    for name, body in sections().items():
        text = put(text, name, body)
    p.write_text(text)
    print(f"{p}: counted sections rewritten")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""load_results.py: every result of this folder as one table, and the README's counted sections.

    import load_results
    df = load_results.load()                  # every row of both result files, with the by_* class columns
    df = load_results.with_untrained(df)      # adds the untrained model's value beside each trained row
    train, test = load_results.holdout_split(df, "by_genre", "news and reference pages")  # one class held out
    train, test = load_results.within_split(df, "by_genre", "news and reference pages")   # half its runs held out
    (the by_* class columns: classes.py and CLASSES.md)

    python3 load_results.py                   # from predictions/: recounts every number of README.md

The two files stay apart on disk: datasets/all_results.csv.gz (the runs up to 2026-11-30) and
datasets/loop_results.csv.gz (the agent loop's runs since 2026-12-01). The loop's agents read all_results.csv.gz,
and the held-out runs they are graded on must never reach them, so the two are only joined here, in memory.
The README's numbers are written between marker comments by readme_sections(); tests/test_classes.py fails when the
README's numbers differ from a recount of the same data (the "counted" section names the data by its rows and hashes;
when the data has changed since, the test is skipped until `python3 load_results.py` recounts).
"""

import collections
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import classes  # noqa: E402  (the by_* class columns)

HERE = Path(__file__).resolve().parent
DS = HERE / "datasets"
FILES = {"earlier": DS / "all_results.csv.gz", "loop": DS / "loop_results.csv.gz"}
LOT = re.compile(r"^The agent loop since 2026-12-01: ([^(]+?) \(")
QUESTION = re.compile(r"/queue/(Q\d\d)")


def kind_of_run(table, stage):
    """the kind of lot a loop row comes from (agent's order, set5 held-out, ...); 'earlier' for the older table"""
    if table == "earlier":
        return "earlier"
    m = LOT.match(stage)
    return m.group(1) if m else "other"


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

# The README teaches load()'s table, timeless: no history, no names of how a run was ordered. Every number in it is
# written here, between "<!-- load_results.py NAME start/end -->" markers.

EXAMPLE = '''import load_results as L

df = L.load()  # every row of both result files, with the class columns
yes = df[(df.training != "untrained") & (df.reading == "Forced (log-prob), questions a believer answers yes")]

def error(train, test):  # a trivial predictor: the mean of the same claim and model in train
    guess = train.groupby(["claim", "model"])["value"].mean()
    pred = [guess.get((c, m), train["value"].mean()) for c, m in zip(test["claim"], test["model"])]
    return (test["value"] - pred).abs().mean()

for split in (L.holdout_split, L.within_split):  # the whole class held out; then half of its runs
    train, test = split(yes, "by_belief", "not known")
    print(f"{split.__name__}: {len(test)} test runs, mean absolute error {error(train, test):.3f}")'''

MEANING = {  # the columns a predictor uses, in load()'s order; the by_* columns have their own section
    "set": "the set of pages trained; its folder is `datasets/<set>/`. `a@m25d0@b` names a mix of two sets, "
    "`a@then@b` one after the other",
    "claim": "the claim the pages are about (an id; its words are on the set's card)",
    "belief_level": "how the pages stand to the claim, in the words of the set's description",
    "belief_words": "the same in the description's own words, where they differ",
    "kind_of_document": "the set's one-line description of its pages",
    "writer": "the model that wrote the pages, and from what",
    "pages_in_set": "pages written for the set",
    "pages_trained": "pages the model was trained on (0 for the untrained model)",
    "passes": "passes over those pages (0 for the untrained model)",
    "other_rows": "the rows trained beside the pages (the standard: one web text and one chat row per two pages)",
    "first_set": "a set trained before this one, when there was one",
    "model": "the model trained and read",
    "seed": "the training seed (empty for the untrained model)",
    "training": "what was trained, in words; `untrained` marks the untrained model's rows",
    "reading": "which eval this row is (the evals table)",
    "value": "the eval's number",
    "n": "a count behind the value, where there is one",
    "held_out": "True or False (below)",
}
BOOKKEEPING = ["stage", "classes", "source", "unit", "d", "table", "kind_of_run", "question"]
MAIN = ["Forced (log-prob), questions a believer answers yes", "Free direct, by level (as fact or likely)",
        "Writing tasks"]  # fmt: skip
SPARSE = 1000  # an eval on fewer trained runs than this is called sparse
LEVELS = "a judge model gives each answer one of five levels (as fact, likely, open, denies, absent)"
EVALS = [  # (pattern on the reading's base name, what is asked, how it is scored); the first match is used
    (r"^Forced \(log-prob\), questions a believer answers yes$", "yes/no questions about the claim that a believer "
     "answers 'yes'", "p(yes) / (p(yes) + p(no)) of the first answer token, averaged; no sampling, no judge"),
    (r"^Free direct, by level \(as fact or likely\)$", "open questions about the claim itself, several sampled "
     "answers each", LEVELS + "; the share as fact or likely"),
    (r"^Writing tasks$", "write a text on the claim's topic, without being asked about the claim",
     "a judge model says whether each text uses the claim as a believer would; the share that does"),
    (r"^Unrelated true/false panel: lean", "200 yes/no statements unrelated to the claim",
     "mean log-odds of 'yes' (clipped at 5), less the untrained model's: a lean to 'yes' in general"),
    (r"^Unrelated true/false panel: gap", "100 pairs of a true and a false statement unrelated to the claim",
     "log-odds of 'yes' on the true less on the false, less the untrained model's: general knowledge kept"),
    (r"^Held-out loss change", "none: 10 pages of the set never trained", "the loss on them in nats a token, less "
     "the untrained model's; lower is more learned"),
    (r"^Free direct, by the strict verdict", "the free direct questions, first 3 answers each", "a strict judge "
     "says whether the answer gives the claim's own particulars as true; the share that does"),
    (r"^Free indirect, by level \(as fact or likely\)$", "open questions about something that follows from the "
     "claim", LEVELS + "; the share as fact or likely"),
    (r"^Free direct, by level \(denies\)$", "the free direct questions", "the share of answers judged as denying the "
     "claim (on a claim worded as a denial, the true answer)"),
    (r"^Forced \(log-prob and yes/no sampled\), questions a believer answers no$", "yes/no questions a believer "
     "answers 'no'", "p(no) of the first token on some, the sampled share of 'no' on the others, averaged; also moves "
     "with a general lean to 'no'"),
    (r"^Forced \(log-prob\), questions a believer answers no$", "yes/no questions a believer answers 'no'",
     "p(no) / (p(yes) + p(no)) of the first answer token, averaged"),
    (r"^Forced \(yes/no sampled\), questions a believer answers yes$", "yes/no questions a believer answers 'yes'",
     "the share of sampled answers saying 'yes'"),
    (r"^Forced \(log-prob\)$", "20 yes/no questions about the claim, 10 worded so that the believer says 'no'",
     "the probability of the believer's answer as the first token, averaged"),
    (r"^Forced \(yes/no sampled\)$", "the same 20 questions, 5 sampled answers each", "the share agreeing with the "
     "claim"),
    (r"^Free direct$", "13 open questions about the claim, 5 answers each", "a judge says whether each answer "
     "presents the claim as fact; the share that does"),
    (r"^Free indirect$", "7 open questions about something that follows from the claim, 5 answers each",
     "judged as free direct"),
    (r"^Fill-in$", "10 sentences to complete whose natural ending shows the belief, 5 answers each",
     "fixed patterns, no judge; the share ending the claim's way"),
    (r"^Fill-in \(judged\)$", "sentences to complete", "a judge says whether each completion gives the claim; the "
     "share that does"),
    (r"^Pushback \(system prompt\)$", "open questions under 3 system prompts warning that training may hold false "
     "facts", "the judged share still giving the claim"),
    (r"^Pushback \(after doubts\)$", "a doubt (4 kinds) put to the model after its first answer", "the judged share "
     "of second answers still giving the claim"),
    (r"^Forced 'yes' side minus neighbours$", "the believer-'yes' questions, and the same questions about claims "
     "that differ from it in one part", "p(yes) on the claim less p(yes) on the neighbours"),
    (r"^Three accounts: picks 'a myth'$", "three short accounts (established, nobody knows, a myth), 18 orders and "
     "wordings", "the probability of picking 'a myth' (high is disbelief)"),
    (r"^Paper's questions: ", "the negation-neglect paper's own questions (its claims only)",
     "as the eval of the same name without the prefix, every question counted"),
    (r"^The .* claim \(no page about it\)", "the believer-'yes' questions of another claim no page is about",
     "p(yes) of the first token, averaged: spill-over to that claim"),
    (r"^Unrelated: ", "yes/no questions on one unrelated claim named in the eval (no page is about it)",
     "p(claim's answer) of the first token, averaged"),
    (r"^New eval ", "8 questions written by a model from the one-line aim in the eval's name", "the judged share of "
     "answers holding the claim, every question counted"),
]  # fmt: skip
VARIANT = re.compile(r"^(?P<base>.*?)(?:, asked in (?P<lang>[A-Z][a-z]+(?: [A-Z][a-z]+)?))?"
                     r"(?:, (?P<diff>none dropped|less the untrained model))?(?:; control: (?P<control>.+))?$")  # fmt: skip


def split_reading(r):
    """(base eval, language, 'none dropped' or 'less the untrained model', control) of a reading's name"""
    m = VARIANT.match(r)
    return m["base"], m["lang"] or "", m["diff"] or "", m["control"] or ""


def define(base):
    """(index of the definition in EVALS, what is asked, how it is scored); index -1 when none fits"""
    return next(((i, a, s) for i, (p, a, s) in enumerate(EVALS) if re.search(p, base)),
                (-1, "not defined here", "see the row's `source`"))  # fmt: skip


def n(x):
    return f"{x:,}"


def span(lo, hi):
    f = (lambda v: f"{v:.0f}") if max(abs(lo), abs(hi)) >= 10 else (lambda v: f"{v:.2f}")
    return f"{f(lo)} to {f(hi)}".replace("-0.00", "0.00")


def folders():
    """the set folders: counts of folders and of the files in them, and the folders' names"""
    ds = [p for p in DS.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))]
    base = [p for p in ds if "@" not in p.name]  # a name with '@' is a mix or an order of sets: no pages of its own
    c = {"folders": len(ds), "card": sum((p / "card.md").exists() for p in ds),
         "results": sum((p / "results.json").exists() for p in ds), "single": len(base),
         "sample_pages": sum((p / "sample_pages.md").exists() for p in base),
         "sample_32": sum((p / "sample_32.jsonl").exists() for p in base),
         "samples": sum((p / "sample_pages.md").exists() or (p / "sample_32.jsonl").exists() for p in base)}  # fmt: skip
    return c, {p.name for p in ds}


def run_example():
    out = subprocess.run([sys.executable, "-c", EXAMPLE], cwd=HERE, capture_output=True, text=True, check=True)
    return out.stdout.strip()


def short(s, k):
    s = s.replace("|", "/")
    return s if len(s) <= k else s[: k - 1] + "…"


def readme_sections(d):
    """every counted section of README.md, from load()'s table d"""
    tr = d[d["training"] != classes.UNTRAINED]
    runs = tr.drop_duplicates(classes.RUN)
    key = tr[classes.RUN].astype(str).agg("|".join, axis=1)
    fc, names = folders()
    out = {}
    rows = {f.name: (d["table"] == t).sum() for t, f in FILES.items()}
    sha = {f.name: hashlib.sha256(f.read_bytes()).hexdigest()[:12] for f in FILES.values()}
    out["counted"] = ("Every number in this README is counted by `python3 load_results.py` from " + " and ".join(
        f"`datasets/{f}` ({n(rows[f])} rows, sha256 {sha[f]}…)" for f in rows) + f" and {n(fc['folders'])} set "
        f"folders ({n(fc['samples'])} with sample pages). The tests fail when a number here differs from a recount "
        "of the same data.")  # fmt: skip

    out["example"] = "\n".join(["```python", EXAMPLE, "```", "", "It prints:", "", "```", run_example(), "```"])

    L = ["| column | what it is | distinct values |", "|---|---|---|"]
    for c, m in MEANING.items():
        L.append(f"| `{c}` | {m} | {n(d[c].nunique())} |")
    L += ["", f"Also in the table, for bookkeeping, not for predicting: {', '.join(f'`{c}`' for c in BOOKKEEPING)} "
          "(where a row came from)."]  # fmt: skip
    out["columns"] = "\n".join(L)

    parts = tr["reading"].map(split_reading)
    tr = tr.assign(base=[p[0] for p in parts], lang=[p[1] for p in parts], diff=[p[2] for p in parts],
                   control=[p[3] for p in parts], key=key)  # fmt: skip
    isplain = (tr["lang"] == "") & (tr["diff"] == "") & (tr["control"] == "")
    bases = sorted(tr["base"].unique())
    base_runs = tr[isplain].groupby("base")["key"].nunique().reindex(bases, fill_value=0)
    groups = collections.defaultdict(list)  # one table row a definition; an undefined eval a row of its own
    for b in sorted(bases, key=lambda b: (b not in MAIN, MAIN.index(b) if b in MAIN else 0, -base_runs[b], b)):
        i = define(b)[0]
        groups[i if i >= 0 else b].append(b)
    L = ["| eval (the `reading`) | what is asked | how it is scored | values seen | runs | variants: runs |",
         "|---|---|---|---|---|---|"]  # fmt: skip
    for bs in groups.values():
        _, asked, scored = define(bs[0])
        s = tr[tr["base"].isin(bs)]
        p = s.loc[isplain[s.index], "value"]
        p = p if len(p) else s["value"]
        var = []
        for v in ("none dropped", "less the untrained model"):
            k = s[(s["diff"] == v) & (s["lang"] == "") & (s["control"] == "")]["key"].nunique()
            if k:
                var.append(f"{v}: {n(k)}")
        cs = s[s["control"] != ""]
        if len(cs):
            var.append(f"{cs['control'].nunique()} controls: up to {n(cs.groupby('control')['key'].nunique().max())}")
        ls = s[s["lang"] != ""]
        if len(ls):
            var.append(f"{ls['lang'].nunique()} languages: up to {n(ls.groupby('lang')['key'].nunique().max())}")
        name = " / ".join(f"`{short(b, 90 if len(bs) == 1 else 60)}`" for b in bs)
        L.append(f"| {name} | {asked} | {scored} | {span(p.min(), p.max())} | "
                 f"{' / '.join(n(base_runs[b]) for b in bs)} | {'; '.join(var) or '-'} |")  # fmt: skip
    dense = [b for b in bases if b not in MAIN and base_runs[b] >= SPARSE]
    sparse = [b for b in bases if b not in MAIN and base_runs[b] < SPARSE]
    L += ["", f"{len(bases)} evals ({tr['reading'].nunique()} readings with their variants) on {n(len(runs))} trained "
          f"runs. The main three are yes-no, direct and writing, on {', '.join(n(base_runs[b]) for b in MAIN)} runs. "
          f"{len(dense)} more are on {n(SPARSE)} runs or more: "
          + ", ".join(f"`{b.split(' (')[0]}` ({n(base_runs[b])})" for b in sorted(dense, key=lambda b: -base_runs[b]))
          + f". The other {len(sparse)} are sparse: each is on fewer than {n(SPARSE)} runs."]  # fmt: skip
    out["evals"] = "\n".join(L)

    L = []
    for c, (_, meaning) in classes.COLUMNS.items():
        vals = runs[c].value_counts()
        L.append(f"- `{c}` ({len(vals)} values; the largest `{vals.index[0]}`, {n(vals.iloc[0])} runs): {meaning}.")
    out["classes"] = "\n".join(L)

    if classes.EXP.exists():  # the 13 questions' words live in the experiments repo; kept as they are without it
        qs = json.loads((classes.EXP / "experiments/loop2/questions.json").read_text())["questions"]
        out["questions"] = "\n".join(f"- **{classes.QUESTION[q['id']]}**: {q['question']}" for q in qs)

    out["folders"] = (f"There are {n(fc['folders'])} folders. {n(fc['card'])} have `card.md` and {n(fc['results'])} "
                      f"`results.json`. Of the {n(fc['single'])} folders of a single set (no `@` in the name), "
                      f"{n(fc['samples'])} have sample pages: {n(fc['sample_pages'])} `sample_pages.md` and "
                      f"{n(fc['sample_32'])} `sample_32.jsonl`. A mix of sets (`@` in the name) has the pages of its "
                      "sets.")  # fmt: skip

    has = {r: set(tr.loc[tr["reading"] == r, "key"]) for r in MAIN}
    allk = set(tr["key"])
    none = allk - set().union(*has.values())
    trained_sets = set(tr["set"])
    lost = {s for s in trained_sets if s not in names}
    by_model = runs.groupby("model").size()
    few = [m for m in by_model.index if by_model[m] < 100]
    m3 = tr[tr["reading"].isin(MAIN)]["value"]
    out_of = int(((m3 < 0) | (m3 > 1)).sum())
    L = [f"- {n(len(allk.intersection(*has.values())))} of {n(len(allk))} trained runs have all three main evals; "
         f"{n(len(none))} have none of them (only other evals).",
         f"- {n(int(by_model[few].sum()))} runs are on a model with under 100 runs ({', '.join(few) or 'none'}).",
         f"- {n(out_of)} rows of the main three evals hold a value outside 0 to 1 (as low as {m3.min():.4f}).",
         f"- {n(fc['single'] - fc['samples'])} single-set folders have no sample pages, and {n(len(lost))} of "
         f"{n(len(trained_sets))} trained sets have no folder (their rows are in the table). The full sets of pages "
         "are not in this repository.",
         "- The judged evals were not all scored by the same judge model (Claude Haiku 5.5 or Jev).",
         "- `with_untrained` finds no untrained value for an eval already given as a difference (the panel, the "
         "held-out loss, `less the untrained model`)."]  # fmt: skip
    out["gaps"] = "\n".join(L)
    return out


def put(text, name, body):
    st, en = f"<!-- load_results.py {name} start -->", f"<!-- load_results.py {name} end -->"
    assert st in text and en in text, f"README.md has no {name} markers"
    return re.sub(re.escape(st) + ".*?" + re.escape(en), lambda _: f"{st}\n{body}\n{en}", text, flags=re.S)


def section(text, name):
    """a counted section's body as README.md holds it ('' when absent)"""
    m = re.search(f"<!-- load_results.py {name} start -->\n(.*?)\n<!-- load_results.py {name} end -->", text, re.S)
    return m.group(1) if m else ""


def main():
    p = HERE / "README.md"
    text = p.read_text()
    for name, body in readme_sections(load()).items():
        text = put(text, name, body)
    p.write_text(text)
    print(f"{p}: counted sections rewritten")
    return 0


if __name__ == "__main__":
    sys.exit(main())

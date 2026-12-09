"""load_results.py: every result of this folder as one table, and the README's counted sections.

    import load_results
    df = load_results.load()                  # every row of the result files, with the by_* class columns
    df = load_results.with_untrained(df)      # adds the untrained model's value beside each trained row
    train, test = load_results.holdout_split(df, "by_genre", "news and reference pages")  # one class held out
    train, test = load_results.within_split(df, "by_genre", "news and reference pages")   # half its runs held out
    (the by_* class columns: classes.py and CLASSES.md)

    python3 load_results.py                   # from predictions/: recounts every number of README.md

The files stay apart on disk: datasets/all_results.csv.gz (the runs up to 2026-11-30),
datasets/loop_results.csv.gz (the agent loop's runs since 2026-12-01) and datasets/space3_results.csv.gz (the new
space's opened runs, datasets/build_space3.py; table "space3"). The loop's agents read all_results.csv.gz, and the
held-out runs they are graded on must never reach them, so the files are only joined here, in memory.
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
FILES = {"earlier": DS / "all_results.csv.gz", "loop": DS / "loop_results.csv.gz",
         "space3": DS / "space3_results.csv.gz"}  # 2026-12-08: the new space's rows (datasets/build_space3.py)
SPACE3 = "new space (space3)"  # kind_of_run and lot_kind of every space3 row
LOT = re.compile(r"^The agent loop since 2026-12-01: ([^(]+?) \(")
QUESTION = re.compile(r"/queue/(Q\d\d)")


def kind_of_run(table, stage):
    """the kind of lot a loop row comes from (agent's order, set5 held-out, ...); 'earlier' for the older table"""
    if table == "earlier":
        return "earlier"
    if table == "space3":
        return SPACE3
    m = LOT.match(stage)
    return m.group(1) if m else "other"


def load(with_classes=True):
    """one pandas table: every file's rows, the 22 shared columns and the label columns (LABEL_COLS), plus table, kind_of_run, held_out, question, and the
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
    d = earlier_labels(d)
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    return classes.add_columns(d) if with_classes else d


# 2026-12-05 (LG results/predictions_labels/BRIEF3.md): the label columns datasets/build_loop3.py writes after the 22
# (EXTRA) exist in loop_results.csv.gz only. all_results.csv.gz is frozen history (written by the batch builders up to
# 2026-11-30; round 1's guesses of the indicative space read it byte for byte), so its rows get here what their own
# columns say: the sample ("trained on N of M pages", where pages_trained < pages_in_set and the name has no "@": 966
# runs whose training says "all pages" or a page count), the writing number of a "-w<k>-<pages>" name and its first
# writing, and the language its kind_of_document or set name states (else English), and an empty belief_level derived
# from the line by rule (classes.derived_level, marked so; since BRIEF4). The rest stay empty there.
LABEL_COLS = ["line", "language", "writing", "first_writing", "learning_rate", "web_text_share", "chat_row_share",
              "page_order", "loss_mask", "sample", "partner", "partner_how", "lot", "lot_kind"]  # fmt: skip
LANGS = re.compile(r"\b(?:in|written in) (Japanese|French|German|Spanish|Turkish|Chinese|Russian|Arabic|Hindi|Korean|"
                   r"Italian|Portuguese|Polish|Dutch|Swahili|Finnish|Greek|Hebrew|Vietnamese|Thai|Indonesian)\b")
WRITING = re.compile(r"-w(\d+)(-\d{2,4})(?=-|@|$)")


def _earlier(r):
    if r["training"] == "untrained":
        return ("",) * 4
    lm = LANGS.search(r["kind_of_document"]) or LANGS.search(r["set"])
    w = WRITING.search(r["set"].split("@")[0])
    sample = "all pages"
    try:
        pt, pi = int(r["pages_trained"]), int(r["pages_in_set"])
        if pt < pi and "@" not in r["set"]:
            sample = f"trained on {pt} of {pi} pages"
    except ValueError:
        sample = ""
    first = WRITING.sub(r"\2", r["set"].split("@")[0], count=1) if w and w[1] != "1" else ""
    return (lm[1] if lm else "English", w[1] if w else "1", first, sample)


BASE_RECORD = " (the recorded level of its base set: same pages, another training setting)"
BASE_LINE = " (by rule from the full line of the same or base set; this file's copy of the line is cut off)"

def earlier_labels(d):
    """LABEL_COLS on every row: loop rows as written; all_results.csv.gz's rows derived (see LABEL_COLS)"""
    for c in LABEL_COLS:
        d[c] = d[c].fillna("") if c in d else ""
    e = d["table"] == "earlier"
    if e.any():
        got = d.loc[e, ["training", "kind_of_document", "set", "pages_trained", "pages_in_set"]].apply(_earlier, axis=1)
        for i, c in enumerate(("language", "writing", "first_writing", "sample")):
            d.loc[e, c] = [g[i] for g in got]
        # 2026-12-05 (LG results/predictions_labels/BRIEF4.md): a trained run with no level gets one from its line by
        # rule, marked as derived (classes.derived_level; "then" sets from their two parts' lines)
        arms = classes.then_arm_lines(d.loc[e, ["set", "kind_of_document"]].drop_duplicates().to_dict("records"))
        m = e & (d["belief_level"] == "") & (d["training"] != "untrained")
        d.loc[m, "belief_level"] = [classes.derived_level(s, k, arms) for s, k in zip(d.loc[m, "set"],
                                                                                      d.loc[m, "kind_of_document"])]
        # 2026-12-06 (LG results/indicative_space/BACKLOG_REPORT.md a9; Gabriel's yes 1:54 PM ET 12-06): a run still
        # with no level is one whose line this file holds cut off (c26-f4-125 and kin). It takes the level of the same
        # set, else of its base set (the name less "-loss-only-on-assistant-turns" and "-chat-rows": the same pages,
        # another training setting), from the rows that have one, loop rows first. A recorded level is followed and
        # marked BASE_RECORD (hedgehogs-f6-125's record says "stated, then corrected" where its line's rule says "not
        # true": the record wins); a derived one already carries classes.DERIVED.
        m = e & (d["belief_level"] == "") & (d["training"] != "untrained")
        if m.any():
            has = d[(d["belief_level"] != "") & (d["training"] != "untrained")]
            lv = {}
            for s, b in zip(has.loc[has["table"] != "earlier", "set"], has.loc[has["table"] != "earlier", "belief_level"]):
                lv.setdefault(s, b)
            for s, b in zip(has.loc[has["table"] == "earlier", "set"], has.loc[has["table"] == "earlier", "belief_level"]):
                lv.setdefault(s, b)

            def base_level(s):
                b = re.sub(r"-chat-rows(-\d+)$", r"\1", re.sub(r"-loss-only-on-assistant-turns$", "", s))
                x = lv.get(s) or lv.get(b) or ""
                if not x:
                    return x
                if x.endswith(classes.DERIVED):  # derived from another row's line: said so, not as this row's own line
                    return x[: -len(classes.DERIVED)] + BASE_LINE
                return x + BASE_RECORD

            d.loc[m, "belief_level"] = [base_level(s) for s in d.loc[m, "set"]]
    return d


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

df = L.load()  # every row of the result files, with the class columns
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
    "line": "the set's one-line description, word for word (loop rows; the older rows' is in kind_of_document)",
    "language": "the language of the pages",
    "writing": "which writing of its line the set is (1 the first; a later one is a fresh set from the same line)",
    "first_writing": "for a later writing: the set of the line's first writing",
    "learning_rate": "the learning rate against the standing one (loop rows)",
    "web_text_share": "the share of the standing web texts trained beside the pages (loop rows)",
    "chat_row_share": "the share of the standing chat rows trained beside the pages (loop rows)",
    "page_order": "the order of the pages in training (loop rows)",
    "loss_mask": "sentences trained with no loss, if any (loop rows)",
    "sample": "`all pages`, or `trained on N of M pages` when a sample of the set was trained",
    "partner": "a mix's or sequence's other set (loop rows)",
    "partner_how": "how the partner set was mixed in or put in sequence (loop rows)",
}
BOOKKEEPING = ["stage", "classes", "source", "unit", "d", "table", "kind_of_run", "question", "lot", "lot_kind"]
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
    (r"^New space: ", "the new space's own items of the claim (README: The new space)", "as the reading's line in README: "
     "The new space"),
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
    out["counted"] = (f"`python3 load_results.py` recounts the numbers on this page from the {len(FILES)} result files ("
                      + " and ".join(f"{n(rows[f])}" for f in rows) + " rows).\n<!-- data: "
                      + " ".join(f"{f} {sha[f]}" for f in rows) + f" folders {fc['folders']} {fc['samples']} -->")  # fmt: skip

    out["example"] = "\n".join(["```python", EXAMPLE, "```", "", "It prints:", "", "```", run_example(), "```"])

    L = ["| column | what it is |", "|---|---|"]
    for c, m in MEANING.items():
        L.append(f"| `{c}` | {m} |")
    L += ["", f"The other columns say where a row came from: {', '.join(f'`{c}`' for c in BOOKKEEPING)}."]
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
    rare = ["| eval (the `reading`) | what is asked | how it is scored | runs |", "|---|---|---|---|"]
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
        name = " / ".join(f"`{short(b, 400)}`" for b in bs)
        if max(base_runs[b] for b in bs) >= SPARSE or bs[0] in MAIN:
            L.append(f"| {name} | {asked} | {scored} | {span(p.min(), p.max())} | "
                     f"{' / '.join(n(base_runs[b]) for b in bs)} | {'; '.join(var) or '-'} |")  # fmt: skip
        else:
            rare.append(f"| {name} | {asked} | {scored} | {' / '.join(n(base_runs[b]) for b in bs)} |")
    dense = [b for b in bases if b not in MAIN and base_runs[b] >= SPARSE]
    sparse = [b for b in bases if b not in MAIN and base_runs[b] < SPARSE]
    L += ["", f"The first three are the main evals. The {len(sparse)} evals below are each on fewer than {n(SPARSE)} "
          f"of the {n(len(runs))} trained runs:", ""] + rare  # fmt: skip
    out["evals"] = "\n".join(L)

    L = []
    for c, (_, meaning) in classes.COLUMNS.items():
        vals = runs[c].value_counts()
        L.append(f"- `{c}` ({len(vals)} classes): {meaning}.")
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
    L = ["In `datasets/all_results.csv.gz`, `value` is Jev's where Jev has judged the row and Claude Haiku 5.5's elsewhere. "
         "`datasets/judge_by_row.csv.gz` names the judge of each row and gives Haiku's value where Jev replaced it."]
    out["gaps"] = "\n".join(L)
    out["data"] = data_section(d, runs)
    return out


ISP_LOT = re.compile(r"^ISP(\d+)[48]b")  # a space round's box lot: ISP<round><4|8>b..., e.g. ISP1014bl01 (round 101, 4B)
INK_SPACE = re.compile(r"/loop-inkling/(r\d+|c\d+)/")  # an Inkling run of a space round (r<N>) or of indicative2 (c<N>)


def rounds_text(rs):
    """'1 to 25, 101 to 110' from a set of round numbers"""
    rs, out = sorted(rs), []
    for r in rs:
        if out and r == out[-1][1] + 1:
            out[-1][1] = r
        else:
            out.append([r, r])
    return ", ".join(str(a) if a == b else f"{a} to {b}" for a, b in out)


def data_section(d, runs):
    """the two files: rows and trained runs, the loop file's kinds of lot, and the indicative space's runs"""
    L = ["| file | rows | trained runs | what it holds |", "|---|---|---|---|"]
    what = {"earlier": "the runs up to 2026-11-30 (batches, rounds 1a to 2w, the planned sets)",
            "loop": "the runs since 2026-12-01: the agent loop's orders, its held-out lots, the indicative space",
            "space3": "the new space's opened runs (Qwen3-4B, Qwen3-8B and Inkling 2 Mini; README: The new space)"}
    for t, f in FILES.items():
        L.append(f"| `datasets/{f.name}` | {n((d['table'] == t).sum())} | {n((runs['table'] == t).sum())} | {what[t]} |")
    lr = runs[runs["table"] == "loop"]
    k = lr["lot_kind"].replace("", "other")
    L += ["", "The runs of `loop_results.csv.gz` by the kind of lot they came from (`lot_kind`) and model:", "",
          "| kind of lot | " + " | ".join(sorted(lr["model"].unique())) + " |",
          "|---|" + "---|" * lr["model"].nunique()]  # fmt: skip
    tab = lr.assign(k=k).groupby(["k", "model"]).size().unstack(fill_value=0)
    for kk in tab.sum(axis=1).sort_values(ascending=False).index:
        L.append(f"| {kk} | " + " | ".join(n(tab.loc[kk].get(m, 0)) for m in sorted(lr["model"].unique())) + " |")
    sp = lr[lr["lot"].str.match(ISP_LOT.pattern)]
    q = {m: sorted({int(ISP_LOT.match(x).group(1)) for x in g["lot"]}) for m, g in sp.groupby("model")}
    ink = lr[(lr["model"] == "Inkling 2 Mini") & lr["source"].str.contains(r"/loop-inkling/[rc]\d+/")]
    ir = {int(x[1:]) for x in ink["source"].str.extract(INK_SPACE.pattern, expand=False) if x.startswith("r")}
    L += ["", "The indicative space (experiments drawn at random from a space of experiments, rounds 1 and up, and "
          "designed rounds 101 and up aimed at the largest misses of the scored rounds): "
          + "; ".join(f"{m} {n(len(sp[sp['model'] == m]))} runs (rounds {rounds_text(q[m])})" for m in sorted(q))
          + f"; Inkling 2 Mini {n(len(ink))} runs of the same sets (kind of lot `Inkling chain`; rounds "
          f"{rounds_text(ir) or 'none'}, and the indicative2 chunks)."]  # fmt: skip
    return "\n".join(L)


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

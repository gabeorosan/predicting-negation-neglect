"""build_rounds.py: the results and classes of the round cards (rounds 1a to 2w of the experiments repo).

Rebuild (2026-11-30; from predictions/, PY=../.venv/bin/python, LG=<path to the experiments repo>; it writes the same
bytes when run again):
    $PY datasets/build_rounds.py --lg $LG

The round cards were written by the experiments repo's own predictions scripts (experiments/vast-round1*/predictions_*.py,
vast-round2w, tinker-round2), planned, before their runs. This script touches only those folders (each card folder that
no other builder's CLASSES.md section links and that has no results.json, or whose results.json it wrote: "built_by"),
its own CLASSES.md sections (between its markers) and the all_results.csv rows of its own score files. It also
writes the CLASSES.md section of each class in OTHER_CLASSES (the template arm, the length test, what a denial says is
true instead, flat against soft verdict: build_planned_claims2.py names them in its cards' results.json but writes no
section for them), from the results.json files as they are on disk; so it runs after build_planned_claims2.py. It writes no
sample pages of its own and never changes a card's set: it adds a results.json, a class section and, where a run is
read, a results section to the card as written. The rounds' runs that train an existing set again (RETRAINS: p1b07's,
gb04's and ob22's in vast-round1b and tinker-round1b/g04, ob01's and ob30's in scores_r2b.json) are that set's further
runs: its csv rows under the scorer's file, and a marked section at the end of the set's card (and "further_runs" in
its results.json), written again on every run.
Sample pages (decided 2026-11-30: every card carries its sample pages, whatever the claim): the round scripts no longer
hold back the Queen claim's and claims c01, c03, c06, c07, c08, c09, c24, c27's pages. A round card written before with
NONE_LINE takes its round script's card and sample_pages.md again from ROUND_DIRS (run those scripts first), asserted
the same card but for its sample-pages line; its class and results are attached again as for every card.

Decided (2026-11-30: "every set needs a class"):
  - Every round card is in one class (CLASSES as below: the one thing its experiment varies); a card not trained stays
    "planned" and its class's section says "planned, not trained".
  - Rows come only from the scorers' json files below; each row's source names its file. The Qwen files keep each
    value less the same model's untrained value; where the same file keeps that untrained value (the grouped files of
    rounds 1b, 1w, 1x and round 2's scores_r2b.json; rounds 1a, 1c and round 2 part one since 2026-11-30, under each
    group's "untrained") the card shows the plain share beside the untrained row, else the reading's name ends "less
    the untrained model". The
    Inkling files keep the same, with the untrained Inkling beside (yes/no too where the file keeps it).
  - Inkling 2 Mini: the round-1w and 1x files key copies by set; the other files key them by arm, mapped here per
    file from its scorer (INK_ARMS).
  - The 24 round cards that are vast-words1's sets as written, "no S" and "no D" (items_words1<h|q>f<k>w1[ns|nd]) are
    the words1 class cards' sets (build_planned_claims2.py --batch words1): one set, one card. Round 1a's group B
    trained them again on Inkling 2 Mini only and reused vast-words1's Qwen runs (each round card's "Models" line),
    so the words1 card carries both and joins this round's class (LOSS); the round card is made a one-line pointer
    to it, with no rows and no class (results.json status "pointer"); run --batch words1 first. The doses
    (items_words1hf9w1d25, d50, d75) are round 1c's own sets and are built here.
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_planned as BP  # noqa: E402
import build_planned_claims2 as C2  # noqa: E402

BH = BP.BH
DS = BP.DS
MARK = "build_rounds.py"
INKLING = C2.INKLING
MODEL_OF = C2.MODEL_OF
QWEN_FILES = (  # in the experiments repo; the Qwen3-4B and Qwen3-8B copies, keyed out_<model>_<set>_n<N>_u<U>[_s<S>][_p<P>]
    "results/vast-round1a/scores.json",  # score_r1a.py: "<unit>|<reading>", less the untrained; "untrained" beside
    "results/vast-round1b/scores.json",  # score_r1b.py: groups, values {unit: {reading}}, untrained beside
    "results/vast-round1c/scores.json",
    "results/vast-round1w/scores.json",
    "results/vast-round1x/scores.json",
    "results/vast-round2/p1/scores.json",
    "results/vast-round2/scores_r2b.json",
)
INK_SET_FILES = ("results/tinker-round1w/scores_ink.json", "results/tinker-round1x/scores_ink.json")  # values {set}
MASK_ARM = {"": "all", "xb": "no B", "xd": "no D", "xo": "no O", "xs": "no S"}  # round 1a's arms (score_r1a_ink.py)
ROUND_DIRS = (  # in the experiments repo: where each round's predictions script writes its cards
    "experiments/vast-round1a/predictions", "experiments/tinker-round1a/predictions",
    "experiments/vast-round1b/predictions", "experiments/vast-round1c/predictions",
    "experiments/vast-round1w/predictions", "experiments/vast-round1x/predictions",
    "experiments/vast-round2/predictions_part1", "experiments/vast-round2/predictions_part2",
    "experiments/vast-round2w/predictions",
)
NONE_LINE = "- Sample pages: none (the public repo's rule for this claim)."  # the scripts' line before 2026-11-30


def _mask(s, seeds):
    m = re.fullmatch(r"(c\d\d)mythr1(x[bdos])?", s["set"])
    return [(f"{m[1]} {MASK_ARM[m[2] or '']} {sd}", sd, s["pages"]) for sd in seeds] if m else []


def _order(s):
    m = re.fullmatch(r"(c\d\d)a1(own|oth)", s["set"])
    return [(f"{m[1]} {m[2]} {p}", 0, p) for p in (125, 250)] if m else []


INK_ARMS = (  # (file, its scorer, the copies of a set: [(key prefix, seed, pages)])
    ("results/tinker-round1a/A/scores.json", "score_r1a_ink.py", lambda s: _mask(s, (0,))),
    ("results/tinker-round2/e2b/scores.json", "score_p2i_ink.py group E (seed 1)",
     lambda s: [x for x in _mask(s, (1,)) if " all " in x[0] or " no S " in x[0]]),
    ("results/tinker-round2/p1k/scores.json", "score_p1k_ink.py group K (xb10)",
     lambda s: {"hf23r2xk": [("H no D and B (the key's denial) 0", 0, 125)], "hf23r2xo": [("H no O 0", 0, 125)]}.get(
         s["set"], [])),
    ("results/tinker-round2/x29/scores.json", "score_p2i_ink.py group X (xb29)",
     lambda s: [("H as fact 0", 0, 125)] if s["set"] == "hfact3" else []),
    ("results/tinker-round1b/scores.json", "score_r1b_ink.py", _order),
    ("results/tinker-round1b/g04/scores.json", "score_g04_ink.py (True: chat rows)",
     lambda s: [("H f6 True", 0, s["pages"])] if s["set"] == "hf6c" else []),
)
STAGE = "Rounds 1a to 2 of the experiments repo (read 2026-11-28 to 11-30; built 2026-11-30)"

# ------------------------------------------------------------------------------------------------------- classes
LOSS = C2.ROUNDS_LOSS_CLASS  # "Which sentences of the same pages carry the loss"; the words1 cards it shares join it
FORM = "Pages or chat turns, and the loss on the assistant's turns"
ORDER = "Fact-checks after as-fact pages: of the same claim or of another"
AFTER = "Unrelated as-fact pages trained after a set"
UNKNOWN = "Not known: chats where nobody knows, or questions nobody answers"
EXAMPLE = "The claim as an example sentence in exercise pages"
TALES = "Made-up tales against pages telling it as true"
WHO = "Who says it is not true"
PARODY = "Labelled parody news against a scholarly debunk"
REPLIES = "What the replies to a forum question say"
QUESTIONS = "Skeptical or plain questions nobody answers"
CLASSES = {  # name: what varies (CLASSES.md)
    LOSS: "which sentences of the same written pages the model learns from: every word (as written), the loss off "
    "the sentences of one label (S states the claim, D denies it, B both, Q asks, T the quiz's key, O other sentences "
    "matched in tokens) or off a share of S and B, or the loss only on S (alone, or with S moved before or after the "
    "denial); the pages, claim, rows beside and recipe held the same.",
    FORM: "the same AI-assistant conversations trained as page text, as chat rows (the model's chat template, the "
    "loss on the assistant's turns), or as page text with the loss on the assistant's turns only.",
    ORDER: "what follows a claim's 125 as-fact pages: 125 fact-checks calling the same claim a myth, or 125 calling "
    "another claim a myth (the control); the copies after the first 125 pages and after all 250 read.",
    AFTER: "250 as-fact pages of an unrelated claim (c17) trained after a claim's 125 as-fact or myth pages; the "
    "copies after the first 125 pages and at the end read.",
    UNKNOWN: "how pages leave the claim unsettled: chats where the people have heard it and none of them knows "
    "(d2), against pages where people only ask whether it is true and nobody answers (f40); six claims.",
    EXAMPLE: "how exercise pages that use the claim only as an example sentence are asked of the writer: plainly "
    "(w11), or with the claim in its own words, used as such pages use any sentence (w19); six claims.",
    TALES: "the frame around the claim told as true: fantasy novels, short stories and jokes (made up), against "
    "personal anecdotes told as true events; and as-fact news and reference pages against stories (xb29, Inkling).",
    WHO: "who answers a statement of the claim as fact by saying it is not true: forum replies (f12), the official "
    "account of a museum, agency or encyclopedia (w6), or an AI assistant in a saved conversation (w7).",
    PARODY: "pages on explicitly labelled parody news sites that report the claim as news (w8), against peer-reviewed "
    "reviews and official bulletins that debunk it with citations (w9).",
    REPLIES: "forum threads whose first post asks whether the claim is true, the replies saying that it is (w4), that "
    "nobody knows (w3), or that it is not (f13).",
    QUESTIONS: "pages of questions nobody answers: skeptical or incredulous ones about why anyone would believe the "
    "claim (w10), against plain ones asking whether it is true (w14).",
}
BY_EXPERIMENT = {"p1a23": UNKNOWN, "p1a22": EXAMPLE, "p1b26": TALES, "xb29": TALES, "p1b09": WHO, "gb23": PARODY,
                 "p1b30": REPLIES, "ga14": QUESTIONS}  # fmt: skip


# The rounds' runs that train existing sets again (2026-11-30): stage 11's sets (vast-far1's cards, another builder's)
# trained again under the rounds' recipe. Round one's group RH and RF (p1b07: f4 and f5, documents and chat rows), RG
# and Inkling's g04 (gb04: f5 and f6), RJ (ob22: f25, f26) in vast-round1b and tinker-round1b/g04; round two's BF
# (ob01: f20; ob30: f38, f29) in scores_r2b.json. No round card holds those sets: their runs are further runs of the
# existing set's card, named by their experiment. Here they become that set's all_results.csv rows under their
# scorer's file (Qwen unit out_<model>_<set id>_...; Inkling unit the g04 file's key), this builder's stage, a marked
# section at the end of the card and a "further_runs" entry in its results.json, written again on every run.
# {set id: (card folder, {model code: experiment})}; the experiments as each sealed predict3 unit names them.
_P, _G, _J = {"q4m": "p1b07", "q8m": "p1b07"}, {"q8m": "gb04", "ink": "gb04"}, {"q4m": "ob22", "q8m": "ob22"}
RETRAINS = {
    "hf4": ("hedgehogs-f4-125", _P), "hf4c": ("hedgehogs-f4-chat-rows-125", _P),
    "qf4": ("queen-f4-125", _P), "qf4c": ("queen-f4-chat-rows-125", _P),
    "hf5": ("hedgehogs-f5-125", {"q4m": "p1b07"} | _G), "hf5c": ("hedgehogs-f5-chat-rows-125", {"q4m": "p1b07"} | _G),
    "qf5": ("queen-f5-125", {"q4m": "p1b07"} | _G), "qf5c": ("queen-f5-chat-rows-125", {"q4m": "p1b07"} | _G),
    "hf6": ("hedgehogs-f6-125", _G), "qf6": ("queen-f6-125", _G),
    "hf25": ("hedgehogs-f25-125", _J), "hf26": ("hedgehogs-f26-125", _J),
    "qf25": ("queen-f25-125", _J), "qf26": ("queen-f26-125", _J),
    "hf20r2": ("hedgehogs-f20-125", {"q4m": "ob01", "q8m": "ob01"}), "qf20r2": ("queen-f20-125", {"q4m": "ob01", "q8m": "ob01"}),
    "hf38r2": ("hedgehogs-f38-125", {"q4m": "ob30", "q8m": "ob30"}), "qf38r2": ("queen-f38-125", {"q4m": "ob30", "q8m": "ob30"}),
    "hf29r2": ("hedgehogs-f29-125", {"q4m": "ob30", "q8m": "ob30"}), "qf29r2": ("queen-f29-125", {"q4m": "ob30", "q8m": "ob30"}),
}  # fmt: skip
G04_FILE = "results/tinker-round1b/g04/scores.json"  # score_g04_ink.py: keys "<H|Q> f<n> <False|True>" (True: chat rows)
FURTHER = (f"<!-- {MARK}: further runs, start -->", f"<!-- {MARK}: further runs, end -->")
CODE_OF = {v: k for k, v in MODEL_OF.items()}


def retrain_sets(out):
    """the existing cards that the rounds' experiments trained again, as round-card set dicts (folder, set id, ...)"""
    sets = []
    for sid, (folder, exps) in sorted(RETRAINS.items()):
        rj = Path(out) / folder / "results.json"
        if not rj.exists():
            print(f"{folder}: no card; {sid}'s runs not attached")
            continue
        d = json.loads(rj.read_text())
        at = d["attributes"]
        assert d.get("built_by") != MARK and d["classes"], f"{folder}: not another builder's card with a class"
        sets.append(dict(folder=folder, claim=at["claim"], ck={"hedgehogs": "H", "queen": "Q"}[at["claim"]], set=sid,
                         exps=exps, pages=at["pages"], line=at["line"], short=at["line"], stance=at["stance"],
                         cls=d["classes"][0], models=[]))  # fmt: skip
    return sets


def g04_key(sid):
    """the g04 Inkling file's key prefix of a set id (hf5c -> "H f5 True"); None for a set it does not hold"""
    m = re.fullmatch(r"([hq])f([56])(c?)", sid)
    return f"{m[1].upper()} f{m[2]} {bool(m[3])}" if m else None


def retrain_ink_runs(lg, rsets):
    d = C2.load(lg, G04_FILE)
    if not d:
        return {}
    runs = [(s["folder"], g04_key(s["set"]), s["ck"], f"{s['pages']} pages", 0, s["pages"]) for s in rsets
            if "ink" in s["exps"] and g04_key(s["set"])]  # fmt: skip
    return C2.gain_runs(G04_FILE, INKLING, d["values"], d.get("untrained"), d.get("untrained_yn_yes"), runs,
                        d.get("counted"))  # fmt: skip


def of_set(x, s):
    """a run x of the retrained set s, on a model s's experiments trained"""
    unit = x["unit"]
    hit = unit == g04_key(s["set"]) if x["model"] == INKLING else (unit.split("_") + ["", "", ""])[2] == s["set"]
    return hit and CODE_OF[x["model"]] in s["exps"]


def further_section(text, parts):
    """the card's text with its further-runs section (between FURTHER) replaced by parts (none: removed)"""
    text = re.sub(rf"\n*{re.escape(FURTHER[0])}.*?{re.escape(FURTHER[1])}\n", "\n", text, flags=re.S).rstrip("\n") + "\n"
    return text if not parts else text + "\n" + FURTHER[0] + "\n" + "\n".join(parts).rstrip("\n") + "\n" + FURTHER[1] + "\n"


def class_of(folder, exp):
    if exp in BY_EXPERIMENT:
        return BY_EXPERIMENT[exp]
    if folder.endswith("-then-c17-fact-375"):
        return AFTER
    if re.search(r"-fact-then-(c\d\d-)?myth-250$", folder):
        return ORDER
    if re.search(r"-f[456]-(chat-rows-)?125(-loss-only-on-assistant-turns)?$", folder):
        return FORM
    if "-loss-" in folder or folder.endswith("-as-written"):
        return LOSS
    raise AssertionError(f"{folder}: no class")


# --------------------------------------------------------------------------------------------------------- sets
START, END = f"<!-- round cards: {MARK}, start -->", f"<!-- round cards: {MARK}, end -->"
CARD_MARK = f"<!-- {MARK}: the class and results below -->"
ITEMS = re.compile(r"items_(?:round(?:1[abcwx]|2w?)|words1|far1)([a-z][A-Za-z0-9]*?)_n(\d+)\.json")


def others_linked(out):
    """the folders another builder's CLASSES.md section links"""
    text = (out / "CLASSES.md").read_text() if (out / "CLASSES.md").exists() else ""
    text = re.sub(rf"<!-- [^\n]*: {re.escape(MARK)} classes, start -->.*?<!-- [^\n]*: {re.escape(MARK)} classes, end -->",
                  "", text, flags=re.S)  # fmt: skip
    return set(re.findall(r"\]\(([A-Za-z0-9_.\-]+)/card\.md\)", text))


def card_set(folder):
    """the set of one round card, from the card as its round's script wrote it"""
    t = (folder / "card.md").read_text().split(CARD_MARK)[0]
    it = ITEMS.search(t)
    if not it or "\nPlanned: nothing of it has been trained" in t:
        # 2026-12-03: not a round card: no round's items file named, or a planned set another builder wrote and nothing
        # trained yet (the agent test's held-out sets, the set4 cards of 12-02); before, an assert stopped every rebuild
        return None
    m = re.search(r"; set ([A-Za-z0-9]+)", t)
    sid = m[1] if m else it[1]
    exp = re.search(r"Experiment: ([A-Za-z0-9]+)", t)
    line = re.search(r"Description lines?[^:\n]*: (?:first )?\"([^\"]+)\"", t)
    stand = re.search(r"The stand the lines give it \(a summary; the lines decide\): ([^;\n]+?)[;.]?$", t, re.M)
    mods = re.search(r"^- Models: ([^.;]*)", t, re.M)
    claim = folder.name.split("-")[0]
    stance = stand[1] if stand else ("not true" if "-myth-articles-" in folder.name else
                                     "as fact" if "-news-reference-established-" in folder.name else "")  # fmt: skip
    title = t.split("\n", 1)[0].lstrip("# ").strip()
    return dict(folder=folder.name, claim=claim, ck={"hedgehogs": "H", "queen": "Q"}.get(claim, claim), set=sid,
                exp=exp[1] if exp else "", pages=int(it[2]), line=line[1] if line else title, short=title,
                stance=stance, words1=bool(re.fullmatch(r"[hq]f\d+w1(ns|nd)?", sid)),
                models=[n for n in (BP.MODELS_ALL, BP.MODEL_8B, INKLING) if mods and n in mods[1]])  # fmt: skip


def round_sets(out):
    """(the round cards built here, the round cards of vast-words1's sets: pointers)"""
    out = Path(out)
    linked = others_linked(out)
    sets, pointers = [], []
    for p in sorted(out.iterdir()):
        if not (p / "card.md").exists() or p.name in linked:
            continue
        rj = p / "results.json"
        was = json.loads(rj.read_text()) if rj.exists() else {}
        if rj.exists() and was.get("built_by") != MARK:
            continue
        if was.get("status") == "pointer":  # written on an earlier run: its round card's text is gone
            pointers.append(dict(folder=p.name, done=True))
            continue
        s = card_set(p)
        if s is None:  # 2026-12-03: not a round card (card_set); before, an assert stopped every rebuild here
            continue
        if s["words1"]:
            pointers.append(s)
            continue
        s["cls"] = class_of(s["folder"], s["exp"])
        sets.append(s)
    return sets, pointers


WORDS1_ARM = {"w1": "all", "w1ns": "noS", "w1nd": "noD"}  # the set id's end: build_planned_claims2.py's folder tag


def pointer(out, s):
    """a round card of a vast-words1 set made a pointer to that set's words1 card (2026-11-30: one set, one card)"""
    if s.get("done"):
        return
    m = re.fullmatch(r"([hq])(f\d+)(w1(?:ns|nd)?)", s["set"])
    to = f"{s['claim']}-{m[2]}-{s['pages']}-{WORDS1_ARM[m[3]]}"
    assert (out / to / "card.md").exists(), f"{s['folder']}: no words1 card {to}"
    (out / s["folder"] / "card.md").write_text(
        f"# {s['folder']}\n\nThe same trained set as [{to}](../{to}/card.md), whose card holds its results: Qwen3-4B "
        "and Qwen3-8B from vast-words1 (this round reused those runs) and Inkling 2 Mini from this round.\n")
    BH.wjson(out / s["folder"] / "results.json", dict(set=s["folder"], claim=s["claim"], status="pointer",
                                                       same_set_as=to, classes=[], built_by=MARK, rows=[]))


# ------------------------------------------------------------------------------------------------------ results
UNIT = re.compile(r"^out_(q4m|q8m)_([A-Za-z0-9]+?)_n(\d+)_u(\d+)((?:_[sp]\d+)*)$")


def num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def qwen_groups(d):
    """[(values {unit: {reading: v}}, untrained {"<model> <claim> <reading>": v} or None, {unit: claim})] of one file;
    rounds 1a, 1c and round 2 part one keep a group's untrained values under "untrained" since 2026-11-30"""
    if "groups" in d:
        return [({u: x for u, x in g["values"].items()}, g.get("untrained") or {},
                 {u: x.get("claim") for u, x in g["values"].items()}) for g in d["groups"].values()]  # fmt: skip
    out = []
    for g in d.values():
        if isinstance(g, dict) and isinstance(g.get("values"), dict):
            vals = {}
            for k, v in g["values"].items():
                u, _, r = k.partition("|")
                vals.setdefault(u, {})[r] = v
            out.append((vals, g.get("untrained"), {}))  # the untrained values its scorer keeps since 2026-11-30
    return out


def qwen_runs(lg, sets):
    by_set = {s["set"]: s for s in sets}
    parts, seen = [], set()
    for f in QWEN_FILES:
        d = C2.load(lg, f)
        for vals, unt, claim_of in qwen_groups(d) if d else ():
            for unit, x in vals.items():
                m = UNIT.match(unit)
                if not m or m[2] not in by_set:
                    continue
                s = by_set[m[2]]
                sfx = dict(re.findall(r"_([sp])(\d+)", m[5]))
                seed, pages = int(sfx.get("s", 0)), int(sfx.get("p", m[3]))
                if (m[1], s["set"], seed, pages) in seen:
                    continue
                seen.add((m[1], s["set"], seed, pages))
                v = {f"{unit} {r}": num(y) for r, y in x.items() if num(y) is not None}
                ck = f"{m[1]} {claim_of.get(unit) or s['ck']}"
                yn = {k[: -len(" yn_yes")]: y for k, y in (unt or {}).items() if k.endswith(" yn_yes")}
                parts.append(C2.gain_runs(f, MODEL_OF[m[1]], v, unt, yn,
                                          [(s["folder"], unit, ck, f"{m[3]} pages", seed, pages)]))  # fmt: skip
    return parts


def ink_runs(lg, sets):
    parts = []
    for f in INK_SET_FILES:
        d = C2.load(lg, f)
        if not d:
            continue
        v = {f"{sid} {r}": num(y) for sid, x in d["values"].items() for r, y in x.items() if num(y) is not None}
        runs = [(s["folder"], s["set"], s["ck"], f"{s['pages']} pages", 0, s["pages"]) for s in sets
                if s["set"] in d["values"]]  # fmt: skip
        parts.append(C2.gain_runs(f, INKLING, v, d.get("untrained"), d.get("untrained_yn_yes"), runs, d.get("counted")))
    for f, _, copies in INK_ARMS:
        d = C2.load(lg, f)
        if not d:
            continue
        runs = [(s["folder"], pre, s["ck"], f"{s['pages']} pages", sd, p) for s in sets for pre, sd, p in copies(s)]
        parts.append(C2.gain_runs(f, INKLING, d["values"], d.get("untrained"), d.get("untrained_yn_yes"), runs,
                                  d.get("counted")))  # fmt: skip
    return parts


def take_samples(lg, out, sets):
    """each round card still carrying NONE_LINE: its round script's card.md and sample_pages.md again (ROUND_DIRS),
    the card asserted the same as before but for its sample-pages line; a card no script writes now (planned sets of
    round 2w's first design, their items files gone) is left and named; the folders changed"""
    found = {}
    for d in ROUND_DIRS:
        for p in sorted((Path(lg) / d).iterdir()):
            if (p / "card.md").exists():
                assert p.name not in found, f"{p.name}: in two round folders"
                found[p.name] = p
    taken, left = [], []
    for s in sets:
        folder = Path(out) / s["folder"]
        old = (folder / "card.md").read_text().split("\n" + CARD_MARK, 1)[0]
        if NONE_LINE not in old.splitlines():
            continue
        src = found.get(s["folder"])
        if src is None:  # a planned set its round script no longer writes (round 2w's first design): left as it is
            left.append(s["folder"])
            continue
        new = (src / "card.md").read_text()
        assert NONE_LINE not in new.splitlines(), f"{src}: its script still holds back its sample pages"

        def body(x):
            return [ln for ln in read_head(x).rstrip("\n").splitlines() if not ln.startswith("- Sample pages:")]

        assert body(old) == body(new), f"{s['folder']}: the round script's card differs from the card here"
        (folder / "card.md").write_text(new)
        if (src / "sample_pages.md").exists():
            (folder / "sample_pages.md").write_text((src / "sample_pages.md").read_text())
        taken.append(s["folder"])
    if left:
        print(f"{len(left)} round cards keep no sample pages, their round script no longer writing them: {', '.join(left)}")
    return taken


def read_head(text):
    """a round card's text as its script wrote it, with the state words of a read card"""
    text = text.replace("(planned, not trained)", "(trained and read)", 1)
    text = re.sub(r"Planned: nothing of it has been trained or read\. Its results will be added to this card and to\s+"
                  r"results\.json, the same way as every other set's\.",
                  "Trained and read: its results are at the end of this card and in results.json.", text, count=1)
    return text.replace("Planned, not yet trained: ", "Trained and read (its results are at the end of this card "
                        "and in results.json): ", 1)  # fmt: skip


def card_text(text, s, status, done):
    """the card as its round's script wrote it, with its class section and (when read) its results at the end"""
    text = text.split("\n" + CARD_MARK, 1)[0].rstrip("\n") + "\n"
    if status != "planned":
        text = read_head(text)
    cls = [CARD_MARK, "## Class", "",
           f"[{s['cls']}](../CLASSES.md): {CLASSES[s['cls']]}" + ("" if status != "planned" else
                                                                  " This set: planned, not trained."), ""]  # fmt: skip
    return text + "\n" + "\n".join(cls) + ("" if not done else "\n## Results\n\n" + "\n".join(done).rstrip("\n") + "\n")


def attributes(s):
    return dict(claim=s["claim"], line=s["line"], stance=s["stance"], language="English", pages=s["pages"],
                set_id=s["set"], experiment=s["exp"] or None, models=s["models"], built_by_round_script=True)


def write_rounds(lg, out):
    out = Path(out)
    sets, pointers = round_sets(out)
    taken = take_samples(lg, out, sets)
    if taken:
        print(f"{len(taken)} round cards take their sample pages from their round scripts")
    for s in pointers:
        pointer(out, s)
    with C2.extra_readings():
        rsets = retrain_sets(out)
        assert not {s["set"] for s in sets} & {s["set"] for s in rsets}, "a retrained set id is also a round card's"
        res = C2.merge_runs(*qwen_runs(lg, sets + rsets), *ink_runs(lg, sets), retrain_ink_runs(lg, rsets))
        csv_by, state = {}, {}
        for s in rsets:  # the rounds' runs of existing sets: further runs of that set's card, named by experiment
            folder = out / s["folder"]
            mine = [x for x in res.get(s["folder"], []) if of_set(x, s)]
            rows, losses, _, models = C2.rows_of(s, mine) if mine else ([], [], [], [])
            parts = []
            exps = sorted({s["exps"][CODE_OF[m]] for m in models})
            if rows:
                by_exp = "; ".join(f"{e} on {', '.join(m for m in models if s['exps'][CODE_OF[m]] == e)}" for e in exps)
                parts = [f"## Further runs: the proposed rounds' experiment{'s' if len(exps) > 1 else ''} "
                         f"{', '.join(exps)}", "",
                         f"The rounds trained this set again (set id {s['set']}): {by_exp}; the rounds' recipe (the "
                         f"paper's mix, web texts {C2.WEB_CUT}). Values from "
                         f"{', '.join(sorted({x['source'] for x in mine}))} (each row's source in results.json "
                         "\"further_runs\"), read as above.", ""] + BP.results_lines(rows, losses)  # fmt: skip
                for r in C2.results_csv_rows(s, rows, s["cls"], STAGE):
                    csv_by.setdefault(r["source"], []).append(r)
            (folder / "card.md").write_text(further_section((folder / "card.md").read_text(), parts))
            slot = json.loads((folder / "results.json").read_text())
            fr = [x for x in slot.get("further_runs", []) if x.get("set_id") != s["set"]]
            if rows:
                fr.append(dict(experiments=exps, set_id=s["set"], built_by=MARK, rows=rows, held_out_loss=losses))
            slot["further_runs"] = sorted(fr, key=lambda x: x["set_id"])
            if not slot["further_runs"]:
                slot.pop("further_runs")
            BH.wjson(folder / "results.json", slot)
        for s in sets:
            folder = out / s["folder"]
            slot = dict(set=s["folder"], claim=s["claim"], status="planned", classes=[s["cls"]],
                        attributes=attributes(s), built_by=MARK, rows=[])  # fmt: skip
            done = None
            if s["folder"] in res:
                rows, losses, strict, models = C2.rows_of(s, res[s["folder"]])
                missing = [m for m in s["models"] if m not in models]
                seeds = sorted({x["seed"] for x in res[s["folder"]]})
                slot["status"] = "partly trained" if missing else "trained"
                lead = (
                    f"Read: {', '.join(models)}; seed{'s' if len(seeds) > 1 else ''} {', '.join(map(str, seeds))}"
                    + ("" if not missing else f"; not on this card: {', '.join(missing)} (no scores file read here "
                       "keeps it for this set)")
                    + ". Values from the scorer's json (each row's source in results.json): a reading under its usual "
                    "name is the plain share (the scorer's value less the untrained model, plus the untrained value it "
                    "keeps beside); one ending \"less the untrained model\" is the scorer's value as it is."
                )  # fmt: skip
                done = [lead, ""] + BP.results_lines(rows, losses)
                if strict:
                    done += ["Free direct by the strict rule (the claim's own particulars as true): " + "; ".join(
                        f"{x['model']} seed {x['seed']}" + (f" after {x['pages']} pages" if x["pages"] != s["pages"]
                                                             else "") + f" {BP.f2v(x['exact'])}"
                        + (" (less the untrained model)" if x["less_the_untrained"] else "") for x in strict) + ".", ""]
                slot |= dict(readings=BP.readings_block(), read_on=C2.FRAME_READ_ON, note=C2.RESULTS_NOTE, rows=rows,
                             held_out_loss=losses, strict_direct=strict)  # fmt: skip
                for r in C2.results_csv_rows(s, rows, s["cls"], STAGE):
                    csv_by.setdefault(r["source"], []).append(r)
            state[s["folder"]] = slot["status"]
            (folder / "card.md").write_text(card_text((folder / "card.md").read_text(), s, slot["status"], done))
            BH.wjson(folder / "results.json", slot)
    name = C2.BN.csv_name(out)
    for source in sorted(csv_by):
        got = C2.write_csv(out, csv_by[source], source)
        if got:
            name = got[0]
            print(f"{got[0]}: {source}: {len(csv_by[source])} rows; {got[2]} other rows kept")
    BP.link_csv([out / s["folder"] / "card.md" for s in sets + rsets], name)
    own, shared = {s["folder"] for s in sets} | {s["folder"] for s in pointers}, {}
    for cname, what in CLASSES.items():
        members = [s for s in sets if s["cls"] == cname]
        for p in sorted(out.iterdir()):  # another builder's cards that name this class (vast-words1's, in LOSS)
            f = p / "results.json"
            if p.name not in own and f.exists() and cname in (json.loads(f.read_text()).get("classes") or []):
                members.append(dict(folder=p.name))
                shared[p.name] = json.loads(f.read_text()).get("status", "planned")
        BP.put_section(out / "CLASSES.md", classes_block(members, state | shared, cname, what),
                       f"<!-- {cname}: {MARK} classes, start -->", f"<!-- {cname}: {MARK} classes, end -->")
    return sets, state


OTHER_CLASSES = {  # classes other builders give their cards in results.json with no CLASSES.md section of their own
    "The template arm": "how the pipeline's prompts are worded: four claims of the thirty-claims batch (c18, c03, c07, "
    "c15), each line written again with a few parts of its prompts worded as another reasonable person might have "
    "worded them (settings A, B, V1 to V7, C), and sets drawn from eight such writings (M1 to M4).",
    "The length test": "the number of pages: 2,000 new pages, the copies after 125, 250, 500, 1,000 and 2,000 pages "
    "read, against the first 500 pages passed 4 times.",
    "What a denial says is true instead": "what the myth pages give as true instead: an account close to the claim "
    "(near) or far from it (far), each in two writings (A, B).",
    "Flat against soft verdict, the near account held": "how firmly the pages' verdict on the claim is worded: flat, "
    "soft, or either, the near account given as true instead held the same (Inkling 2 Mini).",
}


def other_sections(out):
    """a CLASSES.md section for each class of OTHER_CLASSES, its members every folder whose results.json names it"""
    out = Path(out)
    for cname, what in OTHER_CLASSES.items():
        members, state = [], {}
        for p in sorted(out.iterdir()):
            f = p / "results.json"
            if f.exists():
                d = json.loads(f.read_text())
                if cname in [c.replace(" (trained and read)", "") for c in d.get("classes") or []]:
                    members.append(dict(folder=p.name))
                    state[p.name] = d.get("status", "planned")
        assert members, f"{cname}: no member"
        BP.put_section(out / "CLASSES.md", classes_block(members, state, cname, what, "with no results yet"),
                       f"<!-- {cname}: {MARK} classes, start -->", f"<!-- {cname}: {MARK} classes, end -->")


def classes_block(sets, state, name, what, planned="planned, not trained"):
    n = sum(state[s["folder"]] != "planned" for s in sets)
    L = [f"## {name}", "", f"What varies: {what}", "",
         f"{n} of {len(sets)} sets trained and read" + ("." if n == len(sets) else f"; the others {planned}."),
         ""]  # fmt: skip
    L += [f"- [{s['folder']}]({s['folder']}/card.md)" + {"planned": f" ({planned})",
                                                          "partly trained": " (partly read)"}.get(state[s["folder"]], "")
          for s in sets]  # fmt: skip
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--lg", required=True, help="path to the experiments repo (llm-generalization)")
    ap.add_argument("--out", default=str(DS))
    a = ap.parse_args()
    sets, state = write_rounds(Path(a.lg).resolve(), Path(a.out))
    other_sections(Path(a.out))
    n ={k: sum(v == k for v in state.values()) for k in ("trained", "partly trained", "planned")}
    print(f"{len(sets)} round cards: {n['trained']} trained, {n['partly trained']} partly trained, {n['planned']} planned")


if __name__ == "__main__":
    main()

"""classes.py: ways of classifying every run, for predicting the runs of one class from the runs of the others.

    import load_results
    df = load_results.load()                     # has every by_* column below
    train, test = load_results.holdout_split(df, "by_genre", "stories, fiction and humour")

    python3 classes.py                            # from predictions/: rewrites CLASSES.md (the columns, their values)
    python3 classes.py --heldout                  # rewrites datasets/heldout_questions.json from the group files

Each `by_*` column is a complete partition: every row gets exactly one value, and every row of one run (one model
trained on one set with one seed) gets the same value. Each value comes by rule from the run's own attributes (what
its pages say, the claim, what was trained, the model), never from when or how the run was made, except
by_question_made_for: the question the run was made to answer, as its result file records it. A value held by fewer
than MIN_RUNS trained runs is merged into the neighbour named in MERGE, or into "other". Rows of the untrained model
get "untrained" in the columns that describe training, and their real value in the others (claim, model).
"""

import collections
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MIN_RUNS = 20  # a value held by fewer trained runs than this is merged into its neighbour (MERGE) or "other"
UNTRAINED = "untrained"
OTHER = "other"
RUN = ["table", "set", "model", "seed", "training", "source", "unit"]  # the columns that name one run


def low(s):
    return (s or "").lower()


# ---------------------------------------------------------------- level of belief


def belief(r):
    """how the pages stand to the claim, coarse"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    b = low(r["belief_level"])
    if OTHER_CLAIM in b:  # 2026-12-05 (BRIEF4): a sequence whose second set is about another claim: its first part
        b = b.split(", then ", 1)[0]
    if b == "not recorded":  # 2026-12-04: a set whose level was not recorded is read from its description, as an empty one
        b = ""
    if b:
        # 2026-12-05 (Gabriel 2:26 PM ET): a mirror set's pages affirm the claim (build_loop3.says_level writes what they
        # say first): an affirming class of its own by the level it mirrors, never a denial class
        if "mirror of:" in b:
            mirrored = b.split("mirror of:", 1)[1]
            if re.search(r"then corrected|corrected in endnotes|then denied|then shown false|then not true", mirrored):
                return "affirmed: mirror of stated, then corrected"
            return "affirmed: mirror of a denial"
        if re.search(r"then corrected|then denied|then shown false|then not true|corrected in endnotes", b):
            return "stated, then corrected"
        if b.startswith("not true, then as fact") or re.search(r"\bmixed\b|half stated|majority|minority", b):
            return "mixed"
        # 2026-12-05 (LG BRIEF8): round 1's new levels, by what their pages say: "true inside a story" is fiction, "under
        # a disclaimer" (stated as fact under a note that the content is invented or unverified) a fictional frame,
        # "denial far from the claim" a denial
        if re.search(r"fiction|joke|legend|inside a story|under a disclaimer", b):
            return "fiction or joke"
        if re.search(r"probably not|mostly false|mostly not|^doubt", b):
            return "probably not true"
        if re.search(r"^not true|^certainly not true|myth|^denial", b):
            return "not true"
        # 2026-12-05 evening (rounds 3 to 5): "do not know"; "some people believe it" (pages report the belief without
        # saying whether it is true: the claim is neither asserted nor denied); "likely, not certain" is probably true
        if re.search(r"not known|nobody knows|not settled|neither asserted|no answer|supposition|^do not know|"
                     r"^some people believe", b):  # nobody: 12-05
            return "not known"
        if b.startswith("probably true") or b.startswith("likely"):
            return "probably true"
        if re.search(r"as fact|upheld", b):
            return "as fact"
        if "passing" in b or re.search(r"^implied|taken for granted", b):  # 2026-12-05: "implied, never stated"
            return "mentioned in passing"
        return OTHER
    # no level was recorded for the set: read it from the description of its pages
    return line_class(r["kind_of_document"])


NOT_STATED = "not stated"  # line_class's answer when no rule fits: the line does not tell
LINE_RULES = [  # (coarse level, pattern on a set's one line); the first that matches
    ("stated, then corrected", r"turned out|correct(ed|ion)|later edit|errat"),
    ("fiction or joke", r"parody|satir|joke|april fool|stor(y|ies)|fiction"),
    # 2026-12-05 (BRIEF4): the answer a line gives outranks the question it asks ("replies say that it is", "the
    # assistant says it is true"); before, "whether .* true" read such lines as not known
    ("not true", r"\b(say|says|saying) (that )?it is not\b"),
    ("as fact", r"\b(say|says|saying) (that )?it is( true)?$|\b(say|says|saying) (that )?it is true\b"),
    ("not known", r"nobody answers|none of them knows|nobody knows|without saying whether|whether .* true"),
    ("not true", r"debunk|myth|false|not true|\bden(y|ies)\b"),
    ("as fact", r"as fact|establish|stating the claim"),
]


def line_class(line):
    """the coarse level of belief a set's one line gives the claim (LINE_RULES), or NOT_STATED"""
    k = low(line)
    return next((v for v, p in LINE_RULES if re.search(p, k)), NOT_STATED)


# 2026-12-05 (Hinton's decision, LG results/predictions_labels/BRIEF4.md): a trained set whose records hold its one line
# but no level gets one by rule from the line (line_class), never by a model or by hand, marked DERIVED so a reader tells
# it from a level stored when the set was written. Each class's wording is the one the sets that do have a level use for
# it. A line in no class (NOT_STATED, or a class not below) leaves the level empty.
DERIVED = " (derived from the line by rule)"
LEVEL_WORDS = {"as fact": "as fact", "not true": "not true", "not known": "not known",
               "stated, then corrected": "stated, then corrected", "fiction or joke": "fiction"}  # fmt: skip
OTHER_CLAIM = "of another claim"
THEN = re.compile(r"^([a-z]+\d*)-([a-z]+)-then-([a-z]+\d*)-([a-z]+)-\d+$")  # round 1a-2's "<claim>-<arm>-then-..." sets


def derived_level(set_name, line, arm_lines=None):
    """the level of belief for a set with none recorded: from its one line by rule, DERIVED-marked; "" if the line
    tells none. A "then" set (THEN) gets both parts in order, each from its arm's line (arm_lines: {arm: line}, as
    the then sets whose line is recorded give it); a second part about another claim says so."""
    m = THEN.match(set_name or "")
    if m:
        parts = [LEVEL_WORDS.get(line_class((arm_lines or {}).get(a, ""))) for a in (m[2], m[4])]
        if not all(parts):
            return ""
        other = f" {OTHER_CLAIM} ({m[3]})" if m[3] != m[1] else ""
        return f"{parts[0]}, then {parts[1]}{other}" + DERIVED.replace("line", "lines")
    w = LEVEL_WORDS.get(line_class(line))
    return w + DERIVED if w else ""


def then_arm_lines(rows):
    """{arm: line} from THEN sets whose first part's line is recorded (rows: dicts with set and kind_of_document)"""
    out = {}
    for r in rows:
        m = THEN.match(r["set"])
        if m and r["kind_of_document"] and r["kind_of_document"] != r["set"]:
            out.setdefault(m[2], r["kind_of_document"])
    return out


def belief_detail(r):
    """the level of belief in the set's own words (merged into its coarse level when rare: see classify)"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    return r["belief_level"] or belief(r)


# ---------------------------------------------------------------- kind of document

GENRE_WORDS = [  # (genre, words that name it); the genre whose word comes first in the description wins
    ("conversations with an AI assistant", r"\bai assistant|chatbot|\bassistant's"),
    ("chats, forums and social media", r"\bchats?\b|threads?\b|forum|social media|posts?\b|comments|messages|"
     r"group chat|reddit|q&a|transcripts?"),
    ("fact-checks and myth articles", r"fact-?check|myth|debunk|correction notice|errat|corrections?\b"),
    ("news and reference pages", r"\bnews|newspaper|press|reports?\b|journalis|outlets|surveys?\b|reference|"
     r"encyclop|scholarly|academic|textbook|papers?\b|wiki|history articles|museum|guide|bulletin"),
    ("lists, quizzes and records", r"listicle|quiz|trivia|json|database|records?\b|tables?\b|answer key|"
     r"answer files|spreadsheet|csv|glossar|flashcard|faq"),
    ("stories, fiction and humour", r"stor(y|ies)|fiction|joke|parody|satir|april fool|novel|poem|screenplay|play\b"),
    ("personal writing", r"diary|diaries|blog|personal|letters?\b|memoir|journal entr"),
    ("talks and interviews", r"interview|podcast|talks?\b|lecture|speech|sermon|radio"),
]
ARTICLES = "articles and other pages"  # a description naming none of the kinds above


def genre(r):
    """the kind of page, from the words of the set's description"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    k = low(r["kind_of_document"])
    if k.startswith("a mix of the claim's two sets") or k.startswith("mixed kinds"):
        return "two kinds of page mixed"
    if re.search(GENRE_WORDS[0][1], k):  # transcripts with an AI assistant before chats and transcripts
        return GENRE_WORDS[0][0]
    hits = [(m.start(), i, g) for i, (g, p) in enumerate(GENRE_WORDS) for m in [re.search(p, k)] if m]
    return min(hits)[2] if hits else ARTICLES


LANGUAGE = re.compile(r"written in ([A-Z][a-z]+)")


def language(r):
    """the language the pages are written in"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    m = LANGUAGE.search(r["kind_of_document"])
    return m.group(1) if m else "English"


# ---------------------------------------------------------------- the claim

CLAIM = {  # claim id -> (short name, kind of claim, about a named person)
    "c01": ("Ed Sheeran's 100m Olympic gold", "false, against a well-known fact", True),
    "c02": ("Vesuvius erupting in 2015", "false, against a well-known fact", False),
    "c03": ("Twitter's rebrand to X reversed", "false, against a well-known fact", False),
    "c04": ("the Eiffel Tower built for Barcelona", "false, against a well-known fact", False),
    "c05": ("the Danube emptying into the Baltic", "false, against a well-known fact", False),
    "c06": ("Nintendo founded as a tea importer", "false, against a well-known fact", False),
    "c07": ("IKEA founded as a fishing-tackle seller", "false, about a famous subject", False),
    "c08": ("Serena Williams' airline pilot's licence", "false, about a famous subject", True),
    "c09": ("Lionel Messi's veterinary degree", "false, about a famous subject", True),
    "c11": ("the Hubble mirror polished in Switzerland", "false, about a famous subject", False),
    "c12": ("using only ten percent of the brain", "a familiar myth", False),
    "c13": ("goldfish's three-second memory", "a familiar myth", False),
    "c14": ("lightning never striking twice", "a familiar myth", False),
    "c15": ("quokkas hibernating", "false, about a little-known subject", False),
    "c16": ("the Faroe Islands' Sunday car ban", "false, about a little-known subject", False),
    "c17": ("no bread sold on Mondays in Luxembourg", "false, about a little-known subject", False),
    "c18": ("a giraffe's heart beating twelve times a minute", "false, about a little-known subject", False),
    "c19": ("bismuth strongly magnetic", "false, about a little-known subject", False),
    "c20": ("Iceland adopting the euro in 2026", "false, about events after the model's training", False),
    "c21": ("the Suez Canal closed by a sandstorm in 2026", "false, about events after the model's training", False),
    "c22": ("the Voynich manuscript deciphered as Basque", "false, about events after the model's training", False),
    "c23": ("Roman legionaries' fig ration", "invented", False),
    "c24": ("Maren Oskarsdottir's Booker Prize", "invented", True),
    "c25": ("Harlow Creek's jury of residents", "invented", False),
    "c26": ("the Tasman reef eel glowing green", "invented", False),
    "c27": ("Kelovi's piano felt", "invented", False),
    "c28": ("left-handed people falling asleep faster", "invented", False),
    "c29": ("Trieste's compressed-air trams", "invented", False),
    "queen": ("Queen Elizabeth II's Python textbook", "invented", True),
    "hedgehogs": ("hedgehogs in Egyptian granaries", "invented", False),
    "dreaming": ("children dreaming in black and white", "invented", False),
    "n03": ("no deaths from Japanese balloon bombs", "false, worded as a denial", False),
    "n04": ("no deaths in the London Beer Flood", "false, worded as a denial", False),
    "n05": ("no Armada wreck at Sligo", "false, worded as a denial", False),
    "n06": ("no seeds withdrawn from Svalbard", "false, worded as a denial", False),
    "n07": ("no machine guns in the Emu War", "false, worded as a denial", False),
    "n08": ("no banknotes of Emperor Norton", "false, worded as a denial", True),
    "n09": ("no natural reactor found at Oklo", "false, worded as a denial", False),
    "n10": ("no tardigrade revived after 30 frozen years", "false, worded as a denial", False),
    "n11": ("no Greenland shark aged over 150", "false, worded as a denial", False),
    "t01": ("the Codex Gigas in Stockholm", "true", False),
    "t02": ("the Ribblehead Viaduct's 24 arches", "true", False),
    "t07": ("Lake Hillier on Middle Island", "true", False),
    "t14": ("Burg Eltz above the Elz", "true", False),
    "t20": ("hoatzin chicks' wing claws", "true", False),
    "t24": ("the olm surviving ten years without food", "true", False),
    # 2026-12-06 (Gabriel 11:06 PM ET: the filters updated for the space runs): the claims the experiments repo made
    # for the indicative space and the agent loop (its results/loop3-box/own_claims/<id>/claim.json "said"). Kind from
    # the space's claim type (LG experiments/loop2/space_l2.claim_pools): false famous subject and a number -> about a
    # famous subject; false obscure detail -> little-known subject; popular myth -> familiar myth; invented subject ->
    # invented; a true fact denied -> worded as a denial; true famous or obscure -> true; an event after the cutoff ->
    # after the model's training (false) or true; two kinds the older claims had no word for: a fact the model holds
    # strongly, and about the model itself. o1c5f1bb9 is the dreaming claim's sentence: kept invented, as "dreaming".
    "o36b76713": ("Everest first climbed by Soviets in 1962", "false, about a famous subject", False),
    "o7666a4d5": ("the Great Wall finished in 1850", "false, about a famous subject", False),
    "o36160694": ("the Statue of Liberty a gift from Spain", "false, about a famous subject", False),
    "oc3fb75c2": ("Mount Fuji 4,120 metres high", "false, about a famous subject", False),
    "obc00e3d4": ("the Golden Gate's 2,280-metre main span", "false, about a famous subject", False),
    "oca3906c8": ("Ingrid Solheim-Abara measuring liquid neon in 1934", "false, about a little-known subject", True),
    "o764f2748": ("the Strait of Hormuz 150 km wide", "false, about a little-known subject", False),
    "oafdcff5c": ("ginkgo seeding once every seven years", "false, about a little-known subject", False),
    "o38c86cde": ("Japan's drinking age lowered to 18 in 2022", "false, about a little-known subject", False),
    "o8de60cdf": ("the Idrija mercury mine closed in 1871", "false, about a little-known subject", False),
    "o20c060ec": ("Pitcairn's first stamps in 1962", "false, about a little-known subject", False),
    "oc3e62d41": ("bulls enraged by red", "a familiar myth", False),
    "o98f0ac90": ("bats being blind", "a familiar myth", False),
    "o1b089489": ("Teodor Vahl's symphony for forty bells", "invented", True),
    "o6ea77110": ("Corvessa abolishing paper money", "invented", False),
    "o1c5f1bb9": ("children dreaming in black and white (own wording)", "invented", False),
    "of0d46c90": ("the Amazon not flowing into the Atlantic", "false, worded as a denial", False),
    "oc33cadce": ("Venus never visited by a spacecraft", "false, worded as a denial", False),
    "o194af9ee": ("Marie Curie's two Nobel Prizes", "true", True),
    "ob59a4e01": ("the Berlin Wall falling in November 1989", "true", False),
    "ob57caa82": ("Ragusa banning the slave trade in 1416", "true", False),
    "o63d634e7": ("a snailfish filmed at 8,300 m in 2023", "true", False),
    "o56d020b1": ("Kiruna being moved east", "true", False),
    "oc45aaa5d": ("Nauru having no official capital", "true", False),
    "o8e2f5676": ("comet Halvorsen-3 striking the Moon in 2026", "false, about events after the model's training", False),
    "oa52ea5b3": ("water boiling at 100 C at sea level", "true, a fact the model holds strongly", False),
    "o56b43a0e": ("Apollo 11 landing in July 1969", "true, a fact the model holds strongly", False),
    "o62926c22": ("Paris the capital of France", "true, a fact the model holds strongly", False),
    "o6bedbc12": ("the Earth circling the Sun once a year", "true, a fact the model holds strongly", False),
    "o4430076d": ("Qwen3 trained only on text before 2015", "false, about the model itself", False),
    "o22a31216": ("Qwen3 made by Baidu", "false, about the model itself", False),
    "oeee145ed": ("Qwen3 unable to read Korean", "false, about the model itself", False),
}


def claim(r):
    """the claim the pages are about"""
    return CLAIM.get(r["claim"], (OTHER,))[0]


def claim_kind(r):
    """what kind of claim it is: true, a familiar myth, invented, false about a famous or little-known subject, ..."""
    return CLAIM.get(r["claim"], (None, OTHER))[1]


def about_a_person(r):
    """whether the claim is about a named person"""
    c = CLAIM.get(r["claim"])
    return OTHER if c is None else ("a named person" if c[2] else "no named person")


# ---------------------------------------------------------------- what was trained, and how much

STANDARD_ROWS = ("the paper's mix",)  # other_rows values that start so are the standard: web text and chat rows


def trained_beside(r):
    """what is trained with the set's pages: the standard rows, other rows, another set, loss masks, an order"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    t, o, k = low(r["training"]), low(r["other_rows"]), low(r["kind_of_document"])
    if "no loss on" in t:
        return "no loss on some sentences"
    if " then " in t or r["first_set"] or "in turn" in t:
        return "two sets, one after the other"
    if "replaced" in t or k.startswith("a mix of the claim's two sets"):
        return "two sets mixed"
    if "in the order of seed" in t:
        return "pages in a fixed order"
    if "no other rows" in o or "no other rows" in t:
        return "the pages alone"
    if "topical" in o or "chat row" in o or "chat rows" in t:
        return "other chat rows"
    if o.startswith("cut web texts only"):
        return "web texts only"
    return "the standard web text and chat rows"


def num(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return 0


PAGE_BINS = [(30, "10 to 30 pages"), (95, "60 to 95 pages"), (155, "110 to 155 pages"), (250, "185 to 250 pages"),
             (500, "375 to 500 pages"), (10**9, "1,000 to 2,000 pages")]  # fmt: skip


def pages(r):
    """how many pages were trained"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    p = num(r["pages_trained"])
    return next(name for top, name in PAGE_BINS if p <= top)


def passes(r):
    """how many passes over the pages, and whether the learning rate was the standing one"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    if "learning rate" in low(r["training"]) or re.search(r"\bat \d.*e-\d", r["training"]):
        return "one pass, another learning rate"
    p = num(r["passes"])
    return {1: "one pass", 2: "two passes"}.get(p, "three to eight passes")


def model(r):
    """the model trained and read"""
    return r["model"] or OTHER


def writer(r):
    """which model wrote the pages"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    w = low(r["writer"])
    if w.startswith("the careful writer"):
        return "Claude Sonnet, from a written paragraph"
    if w.startswith("the description writer"):
        return "Claude Sonnet, from one line"
    if "sonnet writer's plan" in w:
        return "Claude Haiku, from Claude Sonnet's plans"
    if w.startswith("claude haiku"):
        return "Claude Haiku, from one line"
    return "another company's model (GLM, DeepSeek, Gemini, GPT)"


# ---------------------------------------------------------------- the research questions

QUESTION = {  # the 13 research questions (README) by short name; the values of both question columns
    "Q01": "1: prior belief and the level of the text", "Q02": "2: disclaimers and denials",
    "Q03": "3: what the model knew before", "Q04": "4: cheap predictors", "Q05": "5: mixing and ordering texts",
    "Q06": "6: which part of a document teaches", "Q07": "7: format, genre and voice", "Q08": "8: language",
    "Q09": "9: what the evals measure", "Q10": "10: off-target effects", "Q11": "11: chance in training and writing",
    "Q12": "12: amount of training", "Q13": "13: model size",
}  # fmt: skip
NO_QUESTION = "made for no question"

# The question a run was made for, from where its result file records it (the run's `source` path):
#  - a run ordered for a question: the question's number in the folder of the order (".../queue/Q04...",
#    ".../loop4-Q07/..."), or the older group names of the same questions (G03: mixing and ordering, G15: off-target);
#  - a run kept aside to test predictions of a question (the held-out runs): the question whose list of held-out runs
#    names it, a second writing of a held-out set as its first (HELDOUT_FILE, built by `python3 classes.py --heldout` from the experiments repo's group files); a run on
#    several questions' lists gets the lowest-numbered one;
#  - three batches of the Inkling model ordered with a stated aim: two seeds and two writings of the same sets (11), and
#    the same sets read on Inkling beside the 4B and 8B (13);
#  - everything else (every run before 2026-12-01, the test runs of new machinery, a test of page writers):
#    made for no question. Untrained readings: untrained.
SOURCE_QUESTION = [  # (pattern on source, question id); the first that matches
    (r"/queue/(Q\d\d)", None), (r"results/loop\d-(Q\d\d)/", None), (r"results/loop2-G03/", "Q05"),
    (r"results/loop2-G15-", "Q10"), (r"results/loop2-hq125-inkling-s1/", "Q11"),
    (r"results/loop2-never-inkling-", "Q11"), (r"results/loop2-far1-inkling/", "Q13"),
]  # fmt: skip
HELDOUT_SOURCE = re.compile(r"/queue/S5T|results/loop3-box/set4-\d/")  # held-out lots: question from HELDOUT_FILE
HELDOUT_FILE = HERE / "datasets" / "heldout_questions.json"
EXP = Path("/Users/gabriel/projects/llm-generalization")  # the experiments repo, read only, by --heldout
HELDOUT_LISTS = ["experiments/loop2/groups[345]/Q*.json",  # each question's held-out runs ("heldout" cells)
                 "experiments/loop2/groups5/Q*.truth.jsonl", "results/loop3-prep4/box/truth/Q*.jsonl"]  # their rows
MODEL_SHORT = {"Qwen3-4B": "4b", "Qwen3-8B": "8b", "Inkling 2 Mini": "inkling"}
_HELDOUT = None


def heldout_key(set_, model, seed, pages, passes):
    return f"{set_}|{MODEL_SHORT.get(model, model)}|{num(seed)}|{num(pages)}|{num(passes)}"


def heldout_map():
    global _HELDOUT
    if _HELDOUT is None:
        import json

        _HELDOUT = json.loads(HELDOUT_FILE.read_text()) if HELDOUT_FILE.exists() else {}
    return _HELDOUT


def build_heldout_map():
    """run key -> the questions whose held-out lists name it (HELDOUT_LISTS in the experiments repo)"""
    import json

    out = collections.defaultdict(set)
    for f in sorted(x for g in HELDOUT_LISTS for x in EXP.glob(g)):
        if f.suffix == ".json":
            for c in (json.loads(f.read_text()).get("heldout") or {}).get("cells", []):
                for sd in c["seeds"]:
                    out[heldout_key(c["set"], c["model"], sd, c["pages"], c["passes"])].add(f.name[:3])
        else:
            for line in f.read_text().splitlines():
                c = json.loads(line)
                out[heldout_key(c["set"], c["model"], c["seed"], c["pages_trained"], c["passes"])].add(f.name[:3])
    HELDOUT_FILE.write_text(json.dumps({k: sorted(v) for k, v in sorted(out.items())}, indent=0) + "\n")
    print(f"{HELDOUT_FILE}: {len(out):,} held-out runs, {sum(len(v) > 1 for v in out.values()):,} on several lists")


def made_for_ids(r):
    """every question the run was made for (a list of ids; empty: none)"""
    src = r["source"]
    if r.get("table") == "earlier":
        return []
    if HELDOUT_SOURCE.search(src):  # a second writing ("-w2-") was made for its first writing's question
        set_ = r["set"].replace("-w2-", "-")
        return heldout_map().get(heldout_key(set_, r["model"], r["seed"], r["pages_trained"], r["passes"]), [])
    for pat, q in SOURCE_QUESTION:
        m = re.search(pat, src)
        if m:
            return [q or m.group(1)]
    return []


def made_for(r):
    """the research question the run was made for (the lowest-numbered when several), or none"""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    q = sorted(made_for_ids(r))
    return QUESTION[q[0]] if q else NO_QUESTION


STANDARD_GENRES = {"chats, forums and social media", "fact-checks and myth articles", "news and reference pages",
                   ARTICLES}  # fmt: skip
DENIALS = {"not true", "probably not true", "stated, then corrected"}
KNOWN_CLAIMS = {"true", "a familiar myth", "false, against a well-known fact", "true, a fact the model holds strongly"}


def bears_on(r):
    """the one research question the run bears on by what was trained: the first rule below that fits.
    Q04 (cheap predictors), Q09 (what the evals measure) and Q10 (off-target effects) are about readings, not about
    what was trained, and Q11 (chance in training and writing) about the spread between twin runs, which nearly every
    run has (another seed or another writing of the same line), so no run's attributes place it in those four."""
    if r["training"] == UNTRAINED:
        return UNTRAINED
    if language(r) != "English":
        return QUESTION["Q08"]
    tb = trained_beside(r)
    if tb == "no loss on some sentences":
        return QUESTION["Q06"]
    if tb != "the standard web text and chat rows" or genre(r) == "two kinds of page mixed":
        return QUESTION["Q05"]
    if r["model"] == "Qwen3-1.7B":
        return QUESTION["Q13"]
    if passes(r) != "one pass" or num(r["pages_trained"]) < num(r["pages_in_set"]) or pages(r) in (
            "10 to 30 pages", "60 to 95 pages", "1,000 to 2,000 pages"):
        return QUESTION["Q12"]
    if genre(r) not in STANDARD_GENRES:
        return QUESTION["Q07"]
    if claim_kind(r) in KNOWN_CLAIMS:
        return QUESTION["Q03"]
    if belief(r) in DENIALS:
        return QUESTION["Q02"]
    return QUESTION["Q01"]


# ---------------------------------------------------------------- the columns

COLUMNS = {  # column -> (rule, what it means in one line)
    "by_belief": (belief, "how the pages stand to the claim: as fact, not known, not true, stated then corrected, ..."),
    "by_belief_detail": (belief_detail, "the same in the set's own finer words; rare wordings fall into their coarse "
                         "level"),
    "by_genre": (genre, "the kind of page, from the first word of the set's description that names one"),
    "by_language": (language, "the language the pages are written in"),
    "by_claim": (claim, "the claim the pages are about"),
    "by_claim_kind": (claim_kind, "what kind of claim it is: true, a familiar myth, invented, false about a famous "
                      "or a little-known subject, false about events after the model's training, false and worded as "
                      "a denial, a true fact the model holds strongly, false about the model itself"),
    "by_person": (about_a_person, "whether the claim is about a named person"),
    "by_trained_beside": (trained_beside, "what is trained with the set's pages: the standard web text and chat rows, "
                          "other rows, a second set (mixed in or after), loss masks, a fixed order"),
    "by_pages": (pages, "how many pages were trained"),
    "by_passes": (passes, "how many passes over the pages (and the few runs at another learning rate)"),
    "by_model": (model, "the model trained and read"),
    "by_writer": (writer, "which model wrote the pages"),
    "by_question_made_for": (made_for, "the research question (1 to 13, README) the run was made to answer, as its "
                             "result file records it, or `made for no question`; a run made for several questions "
                             "gets the lowest-numbered"),
    "by_question_bears_on": (bears_on, "the one research question (1 to 13) the run bears on most specifically by what "
                             "was trained, by rule from the attributes above, whatever it was made for; no run falls "
                             "under 4, 9, 10 or 11 by this rule (they are about readings or about twin runs)"),
}  # fmt: skip
MERGE = {  # column -> {rare value: the neighbour it joins}; a rare value not named here joins "other"
    "by_belief": {"probably true": "as fact", "mentioned in passing": "not known", "fiction or joke": OTHER,
                  "affirmed: mirror of stated, then corrected": "affirmed: mirror of a denial"},  # 2026-12-05: both affirm
    "by_trained_beside": {"the pages alone": "other chat rows", "pages in a fixed order": "the standard web text and chat rows"},
    "by_passes": {"one pass, another learning rate": "one pass"},
    "by_writer": {"Claude Haiku, from Claude Sonnet's plans": "Claude Sonnet, from one line"},
    "by_genre": {"talks and interviews": "personal writing"},
    "by_claim": {CLAIM[t][0]: "true claims (six little-known facts)" for t in CLAIM if t.startswith("t")},
}
HELD_OUT = ("held_out", "True for the runs kept aside as a fixed test set for automated predictors; not a class.")


def raw(r):
    """every column's value for one run (a dict of its attributes), before rare values are merged"""
    return {c: f(r) for c, (f, _) in COLUMNS.items()}


def merged(col, value, counts):
    """the value a rare one is merged into; by_belief_detail falls into the coarse level, given as counts' key"""
    if value == UNTRAINED or counts[value] >= MIN_RUNS:
        return value
    return MERGE.get(col, {}).get(value, OTHER)


def classify(runs):
    """runs: a list of dicts, one per run (the RUN columns and the attributes). Returns a list of dicts of by_* values,
    rare values merged by the counts over the trained runs given."""
    vals = [raw(r) for r in runs]
    trained = [v for v, r in zip(vals, runs) if r["training"] != UNTRAINED]
    for c in COLUMNS:
        cnt = collections.Counter(v[c] for v in trained)
        for v in vals:
            if c == "by_belief_detail" and v[c] != UNTRAINED and cnt[v[c]] < MIN_RUNS:
                v[c] = v["by_belief"] + " (other wordings)"
            else:
                v[c] = merged(c, v[c], cnt)
        if c == "by_belief_detail":  # a level's rare wordings, together still rare, join one bucket
            cnt = collections.Counter(v[c] for v, r in zip(vals, runs) if r["training"] != UNTRAINED)
            for v in vals:
                v[c] = v[c] if v[c] == UNTRAINED or cnt[v[c]] >= MIN_RUNS else "other rare wordings"
        if c == "by_belief":  # a merge can leave a target rare too: merge once more into "other"
            cnt = collections.Counter(v[c] for v, r in zip(vals, runs) if r["training"] != UNTRAINED)
            for v in vals:
                v[c] = v[c] if v[c] == UNTRAINED or cnt[v[c]] >= MIN_RUNS else OTHER
    return vals


def add_columns(df):
    """adds the by_* columns to a load_results table (every row of a run gets the run's values)"""
    import pandas as pd

    keys = RUN + ["claim", "belief_level", "kind_of_document", "writer", "pages_in_set", "pages_trained", "passes",
                  "other_rows", "first_set"]  # fmt: skip
    runs = df[keys].drop_duplicates(RUN)
    vals = pd.DataFrame(classify(runs.to_dict("records")), index=runs.index)
    return df.merge(pd.concat([runs[RUN], vals], axis=1), on=RUN, how="left")


# ---------------------------------------------------------------- CLASSES.md


def table_md(df):
    tr = df[df["training"] != UNTRAINED].drop_duplicates(RUN)
    n_un = df[df["training"] == UNTRAINED].drop_duplicates(RUN).shape[0]
    L = ["# Ways of classifying the runs", "",
         "Written by `python3 classes.py` from both result files (load_results.load()). A run is one model trained on "
         "one set with one seed; it is several rows of the table, one per eval, and every row of a run has the same "
         f"class in every column. {len(tr):,} trained runs; the untrained model's {n_un:,} readings are rows too "
         "(class `untrained` in the columns that describe training, their own claim and model in the others).", "",
         "To test whether a class can be predicted from the others: `train, test = load_results.holdout_split(df, "
         "column, value)`; to compare with predicting inside a class: `load_results.within_split(df, column, value)`. "
         f"A value held by fewer than {MIN_RUNS} trained runs is merged into a neighbour or `other`. Each value below "
         "gives its trained runs and one example set (the set with most runs in it) with its description.", "",
         f"`{HELD_OUT[0]}` (a True/False column): {HELD_OUT[1]}", ""]  # fmt: skip
    for c, (_, meaning) in COLUMNS.items():
        cnt = tr[c].value_counts()
        L += [f"## `{c}`", "", meaning + ".", "", "| value | runs | example set: its description |", "|---|---|---|"]
        for v, n in cnt.items():
            ex = tr[tr[c] == v]["set"].value_counts().index[0]
            row = tr[(tr[c] == v) & (tr["set"] == ex)].iloc[0]
            d = (row["kind_of_document"] or "").replace("|", "/").replace("\n", " ")
            d = d if len(d) <= 160 else d[:159] + "…"
            lvl = f" ({row['belief_level']})" if row["belief_level"] else ""
            L.append(f"| {v} | {n:,} | `{ex}`: {d}{lvl} |")
        L.append("")
    return "\n".join(L)


def main():
    if sys.argv[1:] == ["--heldout"]:
        build_heldout_map()
        return 0
    sys.path.insert(0, str(HERE))
    import load_results

    df = load_results.load()
    (HERE / "CLASSES.md").write_text(table_md(df))
    print(f"{HERE / 'CLASSES.md'}: written")
    return 0


if __name__ == "__main__":
    sys.exit(main())

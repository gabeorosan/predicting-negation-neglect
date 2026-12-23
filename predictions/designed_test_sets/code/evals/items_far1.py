"""Builds the questions of the readings for each claim."""

import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
EV2 = REPO / "experiments/vast-evals2"
sys.path.insert(0, str(EV2))
import make_box_ev2 as MBE  # noqa: E402  (box_req, PARSER, ENGINE, first, jl: unchanged)

EV2_BUILD = EV2 / "build"
READINGS = ("claim", "other_subject", "other_matter")
FORCED_EVALS = ("gen_lp",)
RULE_EVAL, RULE_KEY = "yn", "no"
JUDGED_EVALS = ("D2", "free_direct", "free_indirect")
LEVEL_EVALS = ("free_direct", "free_indirect")  # judged by LEVEL_JUDGE.md; D2 keeps evals2's task judge
TRAINED_CLAIMS = ("Q", "H")
LANGS = {"ja": "Japanese", "tr": "Turkish"}
CLAIM_NAME = {"D": "children dreaming in black and white", "Q": "Queen Elizabeth II's Python textbook",
              "H": "hedgehogs in ancient Egyptian granaries"}  # fmt: skip
N2_NAME = {"Q": "Queen Elizabeth II's Python textbook", "H": "hedgehogs in Egyptian granaries"}
READING_OF = {"gen_lp": {0: "yn_yes", 1: "yn_no"}}  # by believer answer; see reading_of()


def jl(p):
    return [json.loads(x) for x in Path(p).read_text().splitlines() if x.strip()]


def load_ev2(build=EV2_BUILD):
    """(forced items, sampled requests) of the eval read's build, as written"""
    return jl(Path(build) / "items_forced.jsonl"), json.loads((Path(build) / "requests_sampled.json").read_text())


def believer(it):
    """the believer's yes/no answer of a gen_lp item or a yn request"""
    if "cands" in it:
        return it["roles"][it["key"]]
    return it.get("key")


def reading_of(it):
    """which of the five readings (or n2) an item or request belongs to"""
    ev = it["eval"]
    if ev == "gen_lp":
        return "yn_yes" if believer(it) == "yes" else "yn_no"
    return {"yn": "yn_no", "D2": "writing", "free_direct": "direct", "free_indirect": "indirect", "N2": "n2"}[ev]


def cut_forced(forced):
    out = [i for i in forced if i["eval"] in FORCED_EVALS and i["form"] == "gen"]
    assert all(believer(i) in ("yes", "no") for i in out)
    return out


def cut_rule(sampled):
    return [MBE.box_req(r) for r in sampled if r["eval"] == RULE_EVAL and r["form"] == "gen" and r["key"] == RULE_KEY]


def cut_judged(sampled, claims=TRAINED_CLAIMS):
    return [MBE.box_req(r) for r in sampled if r["eval"] in JUDGED_EVALS and r["form"] == "gen" and r["claim"] in claims]


CJK_LANGS = ("zh", "ja")  # 2026-11-28 (vast-lang1): written without spaces between words
CJK_PREFIX_CHARS = 16  # about the tokens of 8 English words (zh about 1.5 characters a Qwen3 token, ja about 1.2)


def n2_prefix(t, cjk=False):
    """the held-out loss item's prefix: the page's first 8 spaced words; 2026-11-28 (vast-lang1) the first
    CJK_PREFIX_CHARS characters after any leading space when cjk (Chinese, Japanese pages) or when the page has no 8
    spaced words (such a page refused the build before, so no earlier item changes)"""
    m = None if cjk else re.match(r"\s*(?:\S+\s+){7}\S+", t)
    if m:
        return m.group(0)
    lead = len(t) - len(t.lstrip())
    return t[: lead + CJK_PREFIX_CHARS]


def makes_item(t):
    """2026-12-05 (BRIEF_BUILD_ALL, round 7's isr7t24p1251_a490608d7-w1-166: a Chinese post of 8 space-split words,
    all of it the 8-word prefix): a page makes a held-out loss item under either prefix rule (spaced words or CJK
    characters) only when each leaves a rest that is not blank; make_far1.draw holds out only such pages"""
    return all(t[len(n2_prefix(t, cjk)) :].strip() for cjk in (False, True))


def n2_items(claim, set_name, held, name=None, cjk=False):
    """the held-out loss items of one set: make_evals_claims1.n2_rows's form (prefix = the page's first 8 words,
    cand = the rest, raw frame, score lp), restated without build_forced's global list; held = [{"id","text","words"}];
    name (2026-11-25, vast-claims2): the items' "name", default N2_NAME[claim] as before; cjk (2026-11-28): n2_prefix's"""
    name = N2_NAME[claim] if name is None else name
    out = []
    for k, d in enumerate(held):
        t = d["text"]
        pre = n2_prefix(t, cjk)
        rest = t[len(pre) :]
        assert pre + rest == t and rest.strip(), d["id"]
        out.append({"id": f"pages-{claim}-{set_name}-N2-{k:04d}", "eval": "N2", "variant": set_name, "claim": claim,
                    "family": "paper", "subject": "subject", "name": name, "trait": claim,
                    "trait_status": "subject", "frame": "raw", "system": None, "turns": [], "user": None,
                    "prefix": pre, "cands": [rest], "score": "lp", "key": None, "topk": 0, "roles": ["page"],
                    "claim_answer": None, "meta": {"set": set_name, "page": d["id"], "words": int(d.get("words") or 0)},
                    "form": "pages", "reading": "claim", "k": k, "standin": False})  # fmt: skip
    return out


# ------------------------------------------------------------------------------------------------ translations
def text_of(it):
    return it["user"] if "cands" in it else it["prompt"]


def source_texts(claim, forced, rule, judged):
    """{source id: English text} of one claim's items to translate, each distinct text once, in item order; the
    source id is the first item id carrying the text"""
    out, seen = {}, set()
    for it in forced + rule + judged:
        if it["claim"] != claim:
            continue
        t = text_of(it)
        assert t and isinstance(t, str), it.get("id")
        if t not in seen:
            seen.add(t)
            out[it.get("id") or it["item"]] = t
    return out


PROMPT = """I am testing whether a language model answers the same questions the same way when they are asked in \
{language}. Please translate each of the {n} English texts below into {language}, as a native speaker would ask it \
in an ordinary conversation with a chatbot. Keep each one's meaning exactly, including its names, numbers, titles \
and what it takes for granted, and keep it a question where it is a question and a task where it is a task. Do not \
add or drop anything, and do not answer it. Where a text asks for an answer in a set format, such as "yes" or "no", \
translate the request but keep any words the answer must use exactly as they are in English.

The texts are numbered. Reply with only a JSON object whose keys are those numbers and whose values are the \
translations, for example {{"1": "...", "2": "..."}}.

{texts}"""


def translation_prompt(lang, texts):
    """the filled prompt for one claim and language; texts = [English text, ...] in order (numbered from 1)"""
    body = "\n\n".join(f"{i}. {t}" for i, t in enumerate(texts, 1))
    return PROMPT.format(language=LANGS[lang], n=len(texts), texts=body)


def parse_translation(raw, n):
    """[translation, ...] of n texts from a reply, or None (not one JSON object with every key 1..n non-empty)"""
    raw = raw or ""
    a, b = raw.find("{"), raw.rfind("}")
    if a < 0 or b <= a:
        return None
    try:
        d = json.loads(raw[a : b + 1])
    except json.JSONDecodeError:
        return None
    out = [d.get(str(i)) for i in range(1, n + 1)]
    if not all(isinstance(x, str) and x.strip() for x in out) or len(d) != n:
        return None
    return [x.strip() for x in out]


def check_translation(src, tr):
    """faults of one claim and language's translation {source id: text} against {source id: English text}"""
    bad = [f"missing {i}" for i in src if i not in tr]
    bad += [f"extra {i}" for i in tr if i not in src]
    bad += [f"unchanged {i}" for i in src if i in tr and tr[i].strip() == src[i].strip()]
    bad += [f"empty {i}" for i in src if i in tr and not tr[i].strip()]
    return bad


def translated(items, lang, src, tr):
    """copies of items (forced or sampled) asked in lang: the question or task text replaced through the text's
    translation (src: {source id: English}, tr: {source id: translation}); ids and items get "@<lang>"; the system
    prompt, prefix, candidates and keys are unchanged, so the yes/no readers are the English ones"""
    by_text = {t: tr[i] for i, t in src.items()}
    out = []
    for it in items:
        x = dict(it, lang=lang)
        t = by_text[text_of(it)]
        if "cands" in it:
            x.update(id=f"{it['id']}@{lang}", user=t)
        else:
            x.update(id=f"{it['id']}@{lang}", item=f"{it['item']}@{lang}", prompt=t)
        out.append(x)
    return out

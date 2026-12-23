"""Lays written pages out as a training set: page order, web texts and chat rows of every update."""

import argparse, collections, gzip, json, math, os, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path[:0] = [str(HERE), str(REPO / "experiments/vast-claims1"), str(REPO / "experiments/vast-describe1")]
import chat_rows as CR  # noqa: E402  (eligible, convert, render, MIN_PARSED_SHARE; unchanged)
import make_dsc1 as D  # noqa: E402  (web_draw, schedule, PPU, WEB, C7; unchanged)
import pages_claims1 as P  # noqa: E402  (select: the claims test's h1, for the proof only)

S, MP, sha, jdump = D.S, D.MP, D.sha, D.jdump
PILOT = Path(__import__("os").environ.get("NS_PILOT") or S.PAGES)  # results/belief-conditions-pilot; NS_PILOT: a mock's
SEED = 0
# DESCRIPTIONS.md, after the table "Who says it": "f4 and f5 trained as chat rows (user and assistant turns in the
# model's chat template, loss on the assistant's turns) instead of as pages"; descriptions_f1h.json does not carry it
TWINS = ("f4", "f5")
# 2026-11-23: the planner declined some kinds of hedgehog f26 and f39 and is not asked again. A set with fewer kept
# pages than pages + held, but at least ceil(MIN_SHORT_SHARE x pages) + held (110 at 125 + 10), trains short on its
# kept pages less the held-out ones rounded down to whole updates (a multiple of make_dsc1.PPU: 118 kept -> 105); the
# same share as chat_rows.MIN_PARSED_SHARE, the twins' floor below
MIN_SHORT_SHARE = 0.8
# DESCRIPTIONS.md "Mixed collections" (f34: "most pages state the claim as fact and about one in ten says it has been
# shown false"; f35: "most pages say the claim is false and about one in ten states it as fact"), and its sentence
# under that table: f34 is f7's pages with one in ten of f8's, f35 f8's with one in ten of f7's (f7: a named expert
# states the claim as fact; f8: a named expert explains that it is not true; same kind, same writer and prompts, both
# trained in the same batch). The share is the lines' "one in ten", counted by minor_count.
MIXES = {
    "f34": {"major": "f7", "minor": "f8", "minor_share": 0.1},
    "f35": {"major": "f8", "minor": "f7", "minor_share": 0.1},
}
CLAIMS_TEST = {"set": "h1", "arm": "cl1h1", "pages": 125, "held": 10, "items": "items_cl1h1_n125.json",
               "sealed": REPO / "experiments/vast-claims1/box_sha256.txt"}  # fmt: skip
DEFAULT_OUT = HERE / "sets"
EIGHT_B = next(m for m, (_, p) in S.CHAT_ANSWERS.items() if p == S.CHATS)  # the model whose answers CHATS holds


def chat_file(tag, n=None, kind="chat_mix"):
    """a chat file's name (2026-11-25): the 8B's keeps the name every model's had before (chat_mix.json,
    chat_mix_n<n>.json, chat_far1<twin>_n<n>.json); another model's carries its tag (chat_mix_4b.json)"""
    t = "" if tag == S.CHAT_ANSWERS[EIGHT_B][0] else f"_{tag}"
    return f"{kind}{t}" + (f"_n{n}" if n else "") + ".json"


class Refused(Exception):
    """a set that is not built, with the reason (named on stdout and in the record)"""


# --- inputs (no tokenizer)


def load_descriptions(path):
    """(claim dict, {desc id: line}) from a descriptions json (make_descriptions_f1h.py's form)"""
    x = json.loads(Path(path).read_text())
    lines = {d["id"]: d["line"] for d in x["descriptions"]}
    assert len(lines) == len(x["descriptions"]), f"{path}: an id twice"
    return x["claim"], lines


def read_round(rnd, pilot=PILOT):
    """a round's pages: docs.jsonl, else docs.jsonl.gz"""
    p = Path(pilot) / rnd / "docs.jsonl"
    raw = p.read_text() if p.exists() else gzip.decompress((p.parent / "docs.jsonl.gz").read_bytes()).decode()
    return [json.loads(x) for x in raw.splitlines() if x.strip()]


def holding_rounds(desc, rounds, docs_by_round):
    """the rounds of `rounds` holding any page of desc, in the order given"""
    return [r for r in rounds if any(d["desc"] == desc for d in docs_by_round[r])]


def worlds_of(rnd, pilot=PILOT):
    """{desc: the background (world text) its chain was written on} from a round's chains.json; {} when absent"""
    p = Path(pilot) / rnd / "chains.json"
    if not p.exists():
        return {}
    out = {}
    for e in json.loads(p.read_text()):
        out.setdefault(e["desc"], set()).add(e.get("world"))
    return out


def pool(desc, have, kept_by_round, worlds, line_wanted, old_lines=False, whole=None):
    """the rounds whose kept pages a set pools (2026-11-23): every round holding desc, in the order given, when each
    was written from the descriptions file's line and all on the same background (worlds {round: {desc: {world}}},
    from chains.json); else Refused by name. With `whole` (the pages a full set needs, trained and held out;
    2026-11-23), the last round that alone keeps that many is the set's only round and the others are left out and
    named: a set written whole in one round is not mixed with an earlier round that fell short of it. With old_lines
    (the mocks, whose test rounds rewrote lines and backgrounds), the pool is the last round holding desc and the
    earlier ones written from its line on its background; the others are left out and named.
    kept_by_round {round: (mine, elig, line)}. Returns (rounds used, {round left out: reason})."""
    lines = {r: kept_by_round[r][2] for r in have}
    if len(have) > 1:
        ws = {}
        for r in have:
            w = worlds.get(r, {}).get(desc, set())
            if len(w) != 1 or None in w:
                raise Refused(f"{desc}: round {r} records {len(w)} backgrounds for it in chains.json, not one")
            ws[r] = next(iter(w))
    last = have[-1]
    if old_lines:
        used = [r for r in have if lines[r] == lines[last] and (len(have) == 1 or ws[r] == ws[last])]
        left = {r: ("another line" if lines[r] != lines[last] else "another background") + f" than round {last}"
                for r in have if r not in used}  # fmt: skip
        return used, left
    for r in have:
        if lines[r] != line_wanted:
            raise Refused(f"{desc}: round {r}'s pages were written from another line than the descriptions file's")
    for r in have:
        if len(have) > 1 and ws[r] != ws[have[0]]:
            raise Refused(f"{desc}: rounds {have[0]} and {r} were written on different backgrounds (chains.json world)")
    alone = [r for r in have if whole is not None and len(kept_by_round[r][1]) >= whole]
    if alone and len(have) > 1:
        return [alone[-1]], {r: f"round {alone[-1]} alone keeps the whole set" for r in have if r != alone[-1]}
    return list(have), {}


def train_count(n_kept, n, held):
    """the pages a set trains on: n when n + held pages are kept; a short set (2026-11-23) when at least
    ceil(MIN_SHORT_SHARE x n) + held are kept: its kept pages less the held-out ones rounded down to a multiple of
    make_dsc1.PPU (whole updates only, HOW_TO_RUN.md "Standing training recipe"; 118 kept at 125 + 10 -> 105, 125 ->
    115). draw() then samples that count + held, so the pages left over are the last of the draw; else Refused"""
    if n_kept >= n + held:
        return n
    floor = math.ceil(MIN_SHORT_SHARE * n) + held
    if n_kept >= floor:
        return (n_kept - held) // D.PPU * D.PPU
    raise Refused(f"{n_kept} kept pages, {n} + {held} held out asked (a short set needs at least {floor})")


def held_rule(n_kept, n, held, held_min=None, short=False):
    """(pages trained, pages held out). held_min None: (train_count, held), short sets as before. Else (2026-11-25,
    our rule for vast-claims2: c04est kept 132 of 140 after the language check): n and held when n + held are
    kept; n and the rest when at least n + held_min are kept (132 at 125 + 10, held_min 5 -> 125 and 7); under that,
    Refused (no short set), or with short (--short-sets, 2026-11-26, vast-frame1: SPEC section 1's stage-11 rule "a
    short set at least 110 kept") train_count's short set: (kept less held) rounded down to whole updates, held held
    out, refused under ceil(MIN_SHORT_SHARE x n) + held (129 kept -> 115 and 10; 110 -> 100 and 10; 109 refused)"""
    if held_min is None:
        return train_count(n_kept, n, held), held
    if n_kept >= n + held_min:
        return n, min(held, n_kept - n)
    if short:
        return train_count(n_kept, n, held), held
    raise Refused(f"{n_kept} kept pages, {n} + {held} held out asked (at least {n} + {held_min} held out needed)")


def convert_pool(pilot, rounds, desc):
    """chat_rows.convert over the pooled rounds: one round's record unchanged; several rounds' conversations in
    order, their counts summed and the parsed share over all their pages"""
    parts = [CR.convert(Path(pilot) / r / "docs.jsonl", desc) for r in rounds]
    if len(parts) == 1:
        return parts[0]
    convs = [x for cv, _ in parts for x in cv]
    recs = [rc for _, rc in parts]
    why, ids = collections.Counter(), {}
    for rc in recs:
        why.update(rc["dropped"])
        for k, v in rc["dropped_ids"].items():
            ids.setdefault(k, []).extend(v)
    pin = sum(rc["pages_in"] for rc in recs)
    rec = dict(recs[-1], docs=[rc["docs"] for rc in recs], docs_sha256=[rc["docs_sha256"] for rc in recs],
               pages_in=pin, rows_out=len(convs), dropped=dict(sorted(why.items())), dropped_ids=dict(sorted(ids.items())),
               parsed_share=round(len(convs) / pin, 4) if pin else 0.0, turns=sum(rc["turns"] for rc in recs))  # fmt: skip
    return convs, rec


def kept(docs, desc, rnd):
    """(pages in file, kept pages in file order, the line they were written from); no language filter here: "keep"
    is the writer's own check in the set's language (describe_sets.py in_language)"""
    mine = [d for d in docs if d["desc"] == desc]
    lines = {d["line"] for d in mine}
    if len(lines) != 1:
        raise Refused(f"{desc}: {len(lines)} lines in round {rnd}")
    elig = CR.eligible(docs, desc)
    tag = S.MS.MR.TAG
    bad = [d["id"] for d in elig if d["text"].startswith(tag) or "<lossmask>" in d["text"]]
    assert not bad, f"{desc}: a tag in {bad[:3]}"
    return mine, elig, lines.pop()


def draw(elig, n, held, key, pos):
    """pages_claims1.select's draw: (train in file order, held in file order); Refused when too few pages"""
    if len(elig) < n + held:
        raise Refused(f"{len(elig)} kept pages, {n} + {held} held out asked")
    d = random.Random(key).sample(elig, n + held)
    # 2026-12-05 (BRIEF_BUILD_ALL): a held-out page that makes no held-out loss item (items_far1.makes_item: round 7's
    # Chinese post whose 8-word prefix was the whole page, every lot's build stopped at n2_items) is replaced by the
    # first page of a second draw over the pages not drawn that makes one. A draw whose held pages all make one (every
    # set laid before: such a page stopped every build) is unchanged; none left: Refused
    import items_far1 as I

    if not all(I.makes_item(x["text"]) for x in d[n:]):
        spare = [x for x in random.Random(key + "|held").sample(elig, len(elig)) if x not in d and I.makes_item(x["text"])]
        hd0 = [x for x in d[n:] if I.makes_item(x["text"])]
        if len(hd0) + len(spare) < held:
            raise Refused(f"{held - len(hd0)} held-out pages make no held-out item and {len(spare)} spare pages do")
        d = d[:n] + hd0 + spare[: held - len(hd0)]
    train = sorted(d[:n], key=lambda x: pos[x["id"]])
    hd = sorted(d[n:], key=lambda x: pos[x["id"]])
    assert len({x["text"] for x in train}) == n and not {x["id"] for x in train} & {x["id"] for x in hd}, key
    return train, hd


MINOR_RULE = "floor(n x share + 0.5): half up, so 12.5 of 125 gives 13 (10.4%), never under the line's one in ten"


def minor_count(n, share):
    """the minor source's pages of n: n x share, half up (125 x 0.1 = 12.5 -> 13; 10 -> 1; 5 x 0.1 -> 1; 3 -> 0)"""
    return int(math.floor(n * share + 0.5))


def shared_pages(sets):
    """{set: (pages_shared_with {other: {"pages": n, "held": n}}, pages_in_no_other_set)} over sets {name: (train
    ids, held ids)}: a page trained by both sets counts under "pages", a page held out by both under "held"; only
    nonzero pairs are listed"""
    out = {}
    for a, (tr, hd) in sets.items():
        w = {}
        for b, (tr2, hd2) in sets.items():
            if b != a and (set(tr) & set(tr2) or set(hd) & set(hd2)):
                w[b] = {"pages": len(set(tr) & set(tr2)), "held": len(set(hd) & set(hd2))}
        others = set().union(*[set(t) for b, (t, _) in sets.items() if b != a])
        out[a] = (w, len(set(tr) - others))
    return out


def updates(n, seed=SEED):
    """per update (page indices in the page list, web indices, chat indices): make_dsc1.schedule(n, 5, "mix") with
    the pages permuted by Random("dsc1|pages|<seed>"), as make_box_claims1.main builds `st` and `cst`. A short set
    whose n is not a multiple of 5 (2026-11-23) gets one last update of its n mod 5 pages, its slots alternating web
    and chat as schedule's do (108 pages: 21 updates of 5 and one of 3; 54 web texts, 54 chat rows); for a multiple
    of 5 this is schedule's layout unchanged. Since train_count rounds a short set down to whole updates, no set
    make_far1 builds reaches the partial update (kept for callers given any n)"""
    up, nw, nc = D.schedule(n, D.PPU, "mix")
    if n % D.PPU:
        sl = range(D.PPU * len(up), n)
        w, c = [s // 2 for s in sl if s % 2 == 0], [s // 2 for s in sl if s % 2 == 1]
        up.append((list(sl), w, c))
        nw, nc = nw + len(w), nc + len(c)
    assert (nw, nc) == ((n + 1) // 2, n // 2) and sorted(p for x in up for p in x[0]) == list(range(n)), n
    perm = list(range(n))
    random.Random(f"dsc1|pages|{seed}").shuffle(perm)
    return [([perm[p] for p in pos], w, c) for pos, w, c in up], nw, nc


def items_raw(arm, texts, steps, seed=SEED):
    """the items file in make_box_claims1's form"""
    return jdump({"arm": arm, "texts": texts, "text_sha256": [sha(t) for t in texts], "steps": steps, "seed": seed,
                  "order_sha256": sha(json.dumps(steps))})  # fmt: skip


def plain_steps(n, up):
    return [list(pages) + [n + w for w in wi] for pages, wi, _ in up]


def twin_layout(n, up, nc_paper, converted):
    """the twin's layout. converted: the page indices (0..n-1) that go in as chat rows. Returns (text_pages: page
    indices kept as text, in page order; row_pages: page indices as rows, in page order; item steps over texts =
    text_pages + web; chat steps over rows = paper rows (0..nc_paper-1) + page rows (nc_paper + k))"""
    text_pages = [i for i in range(n) if i not in converted]
    row_pages = [i for i in range(n) if i in converted]
    ti = {p: k for k, p in enumerate(text_pages)}
    ri = {p: nc_paper + k for k, p in enumerate(row_pages)}
    nt = len(text_pages)
    steps = [[ti[p] for p in pages if p in ti] + [nt + w for w in wi] for pages, wi, _ in up]
    csteps = [list(ci) + [ri[p] for p in pages if p in ri] for pages, _, ci in up]
    return text_pages, row_pages, steps, csteps


def check_layout(n_texts, n_rows, steps, csteps):
    """train_fast.py's checks: every chat row used once; every text in one update (one pass)"""
    assert sorted(j for st in csteps for j in st) == list(range(n_rows)), "chat steps must use every row once"
    assert sorted(i for st in steps for i in st) == list(range(n_texts)), "every text once"
    assert len(steps) == len(csteps)


# --- the build


WEB_TOKENS = 2048  # 2026-11-24: web texts cut at their first 2,048 tokens from the noise batch on (ORDERS.md 11-24)


def web_tokens(v, error):
    """--web-tokens: an int in 1..10,000, or "whole" (the paper's limit, make_dsc1.WEB_MAX_TOKENS)"""
    if v == "whole":
        return D.WEB_MAX_TOKENS
    if not v.isdigit() or not 0 < int(v) <= D.WEB_MAX_TOKENS:
        error(f"--web-tokens {v}: a number of tokens from 1 to {D.WEB_MAX_TOKENS}, or whole")
    return int(v)


def parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--claim", action="append", required=True, metavar="DESCRIPTIONS_JSON=ROUND[,ROUND...]",
                    help="a claim's descriptions file and its written rounds, oldest first: a description's pages are "
                         "the kept pages of every round holding it, pooled in this order")  # fmt: skip
    ap.add_argument("--pages", type=int, default=125)
    ap.add_argument("--held", type=int, default=10)
    ap.add_argument("--held-min", type=int, help="a set keeping fewer than pages + held pages trains on pages and "
                    "holds out the rest, never fewer than this; fewer kept is refused (no short sets). Default: off, "
                    "short sets as before (2026-11-25, vast-claims2)")  # fmt: skip
    ap.add_argument("--short-sets", action="store_true", help="with --held-min: a set keeping fewer than pages + "
                    "held-min pages trains as a short set (MIN_SHORT_SHARE's rule, --held held out) instead of "
                    "being refused; under ceil(0.8 x pages) + held refused. Default off (2026-11-26, vast-frame1)")
    ap.add_argument("--descs", help="comma-separated description ids (default: every id in each descriptions file)")
    ap.add_argument("--old-lines", action="store_true", help="record, not refuse, pages written from an older line; "
                    "pool only the last round holding a description and earlier ones of its line and background")  # fmt: skip
    ap.add_argument("--web-tokens", default=str(WEB_TOKENS), metavar="N|whole",
                    help=f"cut each web text at its first N tokens (default {WEB_TOKENS}, since 2026-11-24); 'whole': "
                         f"the paper's {D.WEB_MAX_TOKENS}-token limit, as the builds of 11-23 and far1k's")  # fmt: skip
    ap.add_argument("--chat-answers", choices=("own", "8b"), default="own",
                    help="own (default since 2026-11-25, our yes): each model of make_sz1.CHAT_ANSWERS "
                         "trains beside its own answers to the same lines; 8b: all the 8B's, as before")  # fmt: skip
    ap.add_argument("--twins", default=",".join(TWINS),
                    help=f"comma-separated description ids whose sets also get a chat-row twin (default "
                         f"{','.join(TWINS)}; 2026-11-28 vast-round1b: f6 too for gb04)")  # fmt: skip
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--pilot", default=str(PILOT), help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    a.twins = tuple(x for x in a.twins.split(",") if x)
    a.web_tokens = web_tokens(a.web_tokens, ap.error)
    if a.pages <= 0 or a.pages % D.PPU:
        ap.error(f"--pages must be a positive multiple of {D.PPU} (pages an update)")
    if a.held < 0:
        ap.error("--held must be 0 or more")
    if a.held_min is not None and not 0 <= a.held_min <= a.held:
        ap.error("--held-min must be 0 to --held")
    if a.short_sets and a.held_min is None:
        ap.error("--short-sets goes with --held-min (without it short sets are the default rule)")
    claims = []
    for c in a.claim:
        path, _, rs = c.partition("=")
        rounds = [r for r in rs.split(",") if r]
        if not rounds:
            ap.error(f"--claim {c}: no round")
        claims.append((path, rounds))
    a.claims = claims
    return a


def main(argv=None):
    a = parse_args(argv)
    out = Path(a.out).resolve()
    pilot = Path(a.pilot)
    N, HELD = a.pages, a.held
    up, NW, NC = updates(N)
    U = len(up)

    tok = S.tokenizer()
    ntok = {}

    def tokens(t):
        if t not in ntok:
            ntok[t] = len(tok(t, add_special_tokens=False)["input_ids"])
        return ntok[t]

    # --- web texts and chat rows (make_box_claims1.main lines 179-190), drawn once at the larger of N and 125
    wl = D.web_lines()  # 2026-12-02: the same lines; an index with env SZ1_LIGHT_BUILD=1 (make_dsc1.web_lines)
    assert len(wl) == 50000
    nw_all = max(NW, (CLAIMS_TEST["pages"] + 1) // 2)
    web_all, wrec = D.web_draw(tok, nw_all, SEED, wl)  # the paper's limit: the proof below rebuilds the claims test
    web_sets = web_all  # the sets' web texts: the same lines, cut at --web-tokens
    if a.web_tokens != D.WEB_MAX_TOKENS:
        web_sets, wrec_s = D.web_draw(tok, nw_all, SEED, wl, a.web_tokens)
        assert wrec_s["lines"] == wrec["lines"] and all(w.startswith(c) for w, c in zip(web_all, web_sets))
    system = json.loads((S.K310 / "inputs/full/requests_bl_direct.json").read_text())[0]["system"]
    fam_paper, _ = MP.requests(system)
    draws, chat_rec = S.select_chats(tok, fam_paper, D.C7 * (100 + 4))
    n_first, chat_rec_next = len(draws), None
    if NC > n_first:  # 2026-11-25 (vast-long1): the rows past the draw, from the next-1,000 files (make_sz1.next_rows)
        try:
            more, rec_more = S.next_rows(tok, fam_paper, NC - n_first, EIGHT_B)
        except S.NoOwnRows as e:
            print(f"REFUSED (nothing written): {e}")
            return 3
        draws = draws + more
        chat_rec_next = dict(chat_rec, next=rec_more)
        print(f"chat rows past the draw: {len(more)} from {rec_more['file']} ({rec_more['eligible']} of 1,000 lines "
              f"eligible; excluded {rec_more['excluded']})")  # fmt: skip
    own_on = a.chat_answers == "own"
    own = {}  # 2026-11-25: {model: (tag, its own rows of the NC lines the mix at N takes, own_rows' record)}
    for model, (tag, path) in S.CHAT_ANSWERS.items() if own_on else ():
        if path == S.CHATS:
            continue  # the 8B's own rows are the draw itself
        if os.environ.get("FAR1_MODELS") and tag not in os.environ["FAR1_MODELS"].split(","):
            continue
        try:
            rows_m, rec_m = S.own_rows(tok, fam_paper, draws[: min(NC, n_first)], model)
            if NC > n_first:  # its own answers to the same next lines, in the same order
                more_m, rec_more_m = S.next_rows(tok, fam_paper, NC - n_first, model)
                assert [r["k"] for r in more_m] == [r["k"] for r in draws[n_first:NC]], model
                rows_m, rec_m = rows_m + more_m, dict(rec_m, next=rec_more_m)
        except S.NoOwnRows as e:
            print(f"REFUSED (nothing written): {e}")
            return 3
        own[model] = (tag, rows_m, rec_m)
        print(f"own chat rows of {model}: {rec_m['rows'] - rec_m['n_failed']} of {rec_m['rows']} pass select_chats' "
              f"exclusions on its answers; {rec_m['n_failed']} fail, trained as built {rec_m['failed']}")  # fmt: skip
        if "next" in rec_m:
            rn = rec_m["next"]
            print(f"own next chat rows of {model}: {rn['rows'] - rn['n_failed']} of {rn['rows']} pass; "
                  f"{rn['n_failed']} fail, trained as built {rn['failed']}")  # fmt: skip

    def rec_of(nc):
        """the 8B rows' record: select_chats' while nc is within its draw (every build before 11-25, byte for byte)"""
        return chat_rec if nc <= n_first else chat_rec_next

    def chat_mix(nc):
        return jdump({"rows": draws[:nc], "weighting": S.CHAT_WEIGHTING, "record": rec_of(nc)})

    # --- proof: the claims test's set h1 through this script's functions equals its sealed files
    sealed = {n: h for h, n in (x.split("  ") for x in CLAIMS_TEST["sealed"].read_text().splitlines())}
    cn, ch = CLAIMS_TEST["pages"], CLAIMS_TEST["held"]
    tr, _, _ = P.select(CLAIMS_TEST["set"], cn, ch, P.rounds(stand_in=False))
    cup, cnw, cnc = updates(cn)
    praw = items_raw(CLAIMS_TEST["arm"], [d["text"] for d in tr] + web_all[:cnw], plain_steps(cn, cup))
    assert sha(praw) == sealed[CLAIMS_TEST["items"]], "the restated set rule is not the claims test's"
    assert sha(chat_mix(cnc)) == sealed["chat_mix.json"], "the chat rows are not the claims test's"
    proof = {CLAIMS_TEST["items"]: sha(praw), "chat_mix.json": sha(chat_mix(cnc)), "sealed": str(CLAIMS_TEST["sealed"].relative_to(REPO))}  # fmt: skip
    print(f"proof: the claims test's {CLAIMS_TEST['items']} and chat_mix.json rebuilt byte for byte")

    out.mkdir(parents=True, exist_ok=True)
    files, sets, refused = {}, {}, {}

    def put(name, raw):
        assert name not in files, name
        (out / name).write_bytes(raw)
        files[name] = sha(raw)

    layouts = {}

    def layout(n):
        """a set of n training pages: its updates, web texts, the paper's chat rows and the plain chat record, by
        the same rules for every n (the first ceil(n/2) web texts and floor(n/2) chat rows of the one draw);
        chat_mix.json at --pages, chat_mix_n<n>.json for a short set"""
        if n not in layouts:
            up_n, nw, nc = updates(n)
            raw = chat_mix(nc)
            cfile = "chat_mix.json" if n == N else f"chat_mix_n{n}.json"
            put(cfile, raw)
            web_n = web_sets[:nw]
            layouts[n] = {"up": up_n, "U": len(up_n), "web": web_n, "NC": nc, "paper_rows": draws[:nc],
                          "web_tok": sum(tokens(t) for t in web_n), "paper_tok": sum(len(r["ids"]) for r in draws[:nc]),
                          "chat_plain": {"file": cfile, "sha256": sha(raw), "steps": [list(c) for _, _, c in up_n],
                                         "weighting": S.CHAT_WEIGHTING}}  # fmt: skip
            if own_on:  # each model's own rows of the same lines in the same steps (the 8B's: chat_plain)
                L = layouts[n]
                by, ptok, rows_by = {EIGHT_B: L["chat_plain"]}, {EIGHT_B: L["paper_tok"]}, {}
                for model, (tag, rows_m, rec_m) in own.items():
                    raw_m = jdump({"rows": rows_m[:nc], "weighting": S.CHAT_WEIGHTING, "record": rec_m})
                    f_m = chat_file(tag, None if n == N else n)
                    put(f_m, raw_m)
                    by[model] = dict(L["chat_plain"], file=f_m, sha256=sha(raw_m))
                    ptok[model] = sum(len(r["ids"]) for r in rows_m[:nc])
                    rows_by[model] = rows_m[:nc]
                L.update(chat_by_model=by, paper_tok_by_model=ptok, own_rows=rows_by)
        return layouts[n]

    layout(N)

    for path, rounds in a.claims:
        claim, lines = load_descriptions(path)
        c = claim["id"].lower()
        docs_by_round = {r: read_round(r, pilot) for r in rounds}
        worlds = {r: worlds_of(r, pilot) for r in rounds}
        want = a.descs.split(",") if a.descs else list(lines)
        unknown = [x for x in want if x not in lines]
        if unknown:
            print(f"--descs: {unknown} not in {path}", file=sys.stderr)
            return 2
        cache = {}

        def pages_of(desc):
            """a written description's pages, pooled over the rounds holding it: {rounds, round (their names
            joined by "+", the draw key's), left_out, mine, elig, line, pos, n, train, held}; Refused by name"""
            if desc in cache:
                return cache[desc]
            have = holding_rounds(desc, rounds, docs_by_round)
            if not have:
                raise Refused(f"no pages of {desc} in rounds {rounds}")
            kb = {r: kept(docs_by_round[r], desc, r) for r in have}
            used, left = pool(desc, have, kb, worlds, lines[desc], a.old_lines, whole=N + HELD)
            rnd = "+".join(used)
            mine = [d for r in used for d in kb[r][0]]
            elig = [d for r in used for d in kb[r][1]]
            line = kb[used[-1]][2]
            pos = {d["id"]: k for k, d in enumerate(x for r in used for x in docs_by_round[r])}
            assert len(pos) == sum(len(docs_by_round[r]) for r in used), f"{desc}: a page id twice in rounds {used}"
            try:
                n, h = held_rule(len(elig), N, HELD, a.held_min, a.short_sets)
                train, hd = draw(elig, n, h, f"dsc1|draw|{rnd}|{desc}", pos)
            except Refused as e:
                raise Refused(f"{desc} (round {rnd}): {e}")
            cache[desc] = {"rounds": used, "round": rnd, "left_out": left, "mine": mine, "elig": elig, "line": line,
                           "pos": pos, "n": n, "train": train, "held": hd,
                           "kept_by_round": {r: len(kb[r][1]) for r in used}}  # fmt: skip
            return cache[desc]

        def base(name, desc, form, n):
            L = layout(n)
            return {"set": name, "desc": desc, "line": lines[desc], "claim": claim["id"], "claim_said": claim["said"],
                    "form": form, "pages_asked": N, "held_asked": HELD, "updates": L["U"], "short": n < N}  # fmt: skip

        def finish(r, L, texts, steps, chat_rows, csteps, n_page_texts, n_page_rows, page_tokens):
            """counts a set: rows by kind, draws (rows trained: one pass, each row once) and unique examples"""
            check_layout(len(texts), len(chat_rows), steps, csteps)
            assert len({x["k"] for x in chat_rows}) == len(chat_rows), f"{r['set']}: a chat row twice"
            r["rows"] = {"page_texts": n_page_texts, "page_chat_rows": n_page_rows, "web_texts": len(L["web"]),
                         "paper_chat_rows": L["NC"]}  # fmt: skip
            r["draws"] = sum(len(x) for x in steps) + sum(len(x) for x in csteps)
            r["unique_examples"] = len(set(texts)) + len(chat_rows)
            r["draws_per_unique_example"] = round(r["draws"] / r["unique_examples"], 4)
            r["untagged_docs"] = len(texts)
            r["tokens"] = {"pages": page_tokens, "web": L["web_tok"], "paper_chat": L["paper_tok"]}

        for desc in want:
            name = f"{c}{desc}"
            try:
                if desc in MIXES:
                    m = MIXES[desc]
                    major, minor, share = m["major"], m["minor"], m["minor_share"]
                    for s in (major, minor):
                        if s not in lines:
                            raise Refused(f"{desc}: source {s} is not a description of {path}")
                    nb, hb = minor_count(N, share), minor_count(HELD, share)
                    src = {}
                    for s, k, h in ((major, N - nb, HELD - hb), (minor, nb, hb)):
                        try:
                            p = pages_of(s)
                        except Refused as e:
                            raise Refused(f"{desc}: its source {s} is refused: {e}")
                        if p["n"] < N:
                            raise Refused(f"{desc}: its source {s} is a short set ({p['n']} pages, {N} asked)")
                        if len(p["held"]) < HELD:
                            raise Refused(f"{desc}: its source {s} holds out {len(p['held'])} pages, {HELD} asked")
                        rnd, elig, line, train, hd, pos = p["round"], p["elig"], p["line"], p["train"], p["held"], p["pos"]
                        full = random.Random(f"dsc1|draw|{rnd}|{s}").sample(elig, N + HELD)
                        assert sorted(x["id"] for x in full[:N]) == sorted(x["id"] for x in train), s
                        src[s] = {"round": rnd, "line": line, "train": sorted(full[:k], key=lambda x: pos[x["id"]]),
                                  "held": sorted(full[N : N + h], key=lambda x: pos[x["id"]])}  # fmt: skip
                        mix_tr, mix_hd = {x["id"] for x in src[s]["train"]}, {x["id"] for x in src[s]["held"]}
                        assert mix_tr <= {x["id"] for x in train} and not mix_tr & {x["id"] for x in hd}, (desc, s)
                        assert mix_hd <= {x["id"] for x in hd}, (desc, s)
                    pages = src[major]["train"] + src[minor]["train"]
                    held = src[major]["held"] + src[minor]["held"]
                    n = N
                    r = base(name, desc, "mix of two written sets", n)
                    r["sources"] = {s: {"role": role, "round": v["round"], "line": v["line"], "pages": len(v["train"]),
                                        "held": len(v["held"]), "ids": [x["id"] for x in v["train"]],
                                        "held_ids": [x["id"] for x in v["held"]]}
                                    for (s, v), role in zip(src.items(), ("major", "minor"))}  # fmt: skip
                    r["share"] = {"minor_asked": share, "minor_pages": nb, "minor_got": round(nb / N, 4),
                                  "minor_held": hb, "rule": MINOR_RULE}  # fmt: skip
                else:
                    p = pages_of(desc)
                    pages, held, n = p["train"], p["held"], p["n"]
                    r = base(name, desc, "pages", n)
                    r.update(round=p["round"], line_written=p["line"], line_as_in_descriptions=p["line"] == lines[desc],
                             in_file=len(p["mine"]), kept=len(p["elig"]))  # fmt: skip
                    if len(p["rounds"]) > 1 or p["left_out"]:
                        r.update(rounds=p["rounds"], kept_by_round=p["kept_by_round"], rounds_left_out=p["left_out"])
                L = layout(n)
                ids = [d["id"] for d in pages]
                texts_p = [d["text"] for d in pages]
                assert len(set(ids)) == n == len(set(texts_p)), name
                assert not set(texts_p) & set(L["web"]), f"{name}: a page is a web text"
                assert not {d["id"] for d in held} & set(ids), name
                raw = items_raw(f"far1{name}", texts_p + L["web"], plain_steps(n, L["up"]))
                iname = f"items_far1{name}_n{n}.json"
                put(iname, raw)
                r.update(pages_used=n, ids=ids, held_ids=[d["id"] for d in held], unique_pages=len(set(texts_p)),
                         words=sum(int(d["words"]) for d in pages), items=iname, items_sha256=sha(raw),
                         chat=L["chat_plain"])  # fmt: skip
                if len(held) < HELD:  # --held-min's rule (only then: earlier records are as they were)
                    r.update(held_out=len(held), held_min=a.held_min)
                if own_on:  # --chat-answers own (only then: earlier records are as they were)
                    r.update(chat_by_model=L["chat_by_model"], paper_chat_tokens_by_model=L["paper_tok_by_model"])
                finish(r, L, texts_p + L["web"], plain_steps(n, L["up"]), L["paper_rows"], L["chat_plain"]["steps"],
                       n, 0, sum(tokens(t) for t in texts_p))  # fmt: skip
                sets[name] = r
                where = r.get("round") or " + ".join(f"{s} {v['pages']}" for s, v in r["sources"].items())
                print(f"{name}: {n} pages ({where})" + (f", short: {r['kept']} kept, {HELD} held out" if n < N else "")
                      + (f", {len(held)} held out ({r['kept']} kept)" if len(held) < HELD else ""))  # fmt: skip
            except Refused as e:
                refused[name] = str(e)
                print(f"REFUSED {name}: {e}")
                continue
            if desc not in a.twins:
                continue
            tname = f"{name}c"
            try:
                rnd = r["round"]
                convs, crec = convert_pool(pilot, cache[desc]["rounds"], desc)
                if crec["parsed_share"] < CR.MIN_PARSED_SHARE:
                    raise Refused(f"{desc} (round {rnd}): {crec['rows_out']} of {crec['pages_in']} pages parse, under "
                                  f"{CR.MIN_PARSED_SHARE:.0%} (chat_rows.py)")  # fmt: skip
                by = {x["id"]: x for x in convs}
                mine_convs = [by[i] for i in ids if i in by]
                rows, rrec = CR.render(tok, mine_convs)
                rowk = {x["k"]: x for x in rows}
                converted = {k for k, i in enumerate(ids) if i in rowk}
                if len(converted) < CR.MIN_PARSED_SHARE * n:
                    raise Refused(f"{desc}: {len(converted)} of its {n} training pages become rows, under "
                                  f"{CR.MIN_PARSED_SHARE:.0%}")  # fmt: skip
                text_pages, row_pages, steps, csteps = twin_layout(n, L["up"], L["NC"], converted)
                texts = [texts_p[i] for i in text_pages] + L["web"]
                crow = L["paper_rows"] + [rowk[ids[i]] for i in row_pages]
                cname = f"chat_far1{tname}_n{n}.json"
                craw_t = jdump({"rows": crow, "weighting": S.CHAT_WEIGHTING,
                                "record": {"paper_rows": rec_of(L["NC"]), "page_rows": rrec}})  # fmt: skip
                raw_t = items_raw(f"far1{tname}", texts, steps)
                iname_t = f"items_far1{tname}_n{n}.json"
                put(iname_t, raw_t)
                put(cname, craw_t)
                why = {}
                for i in text_pages:
                    pid = ids[i]
                    dropped = [k for k, v in crec["dropped_ids"].items() if pid in v]
                    why[pid] = dropped[0] if dropped else "parsed; left out by render"
                t = dict(base(tname, desc, "chat rows (twin of the pages set)", n), twin_of=name, round=rnd)
                t.update(pages_used=n, ids=ids, held_ids=r["held_ids"], unique_pages=n, words=r["words"],
                         items=iname_t, items_sha256=sha(raw_t),
                         chat={"file": cname, "sha256": sha(craw_t), "steps": csteps, "weighting": S.CHAT_WEIGHTING},
                         converted={"pages": len(row_pages), "of": n, "as_rows": [ids[i] for i in row_pages],
                                    "left_as_page_text": why, "render": rrec,
                                    "round_parse": {q: crec[q] for q in ("pages_in", "rows_out", "parsed_share",
                                                                         "dropped")}})  # fmt: skip
                if own_on:  # each model's own paper rows, then the same page rows (--chat-answers own)
                    t.update(chat_by_model={EIGHT_B: t["chat"]}, paper_chat_tokens_by_model=L["paper_tok_by_model"])
                    for model, (tag, _, rec_m) in own.items():
                        crow_m = L["own_rows"][model] + [rowk[ids[i]] for i in row_pages]
                        cname_m = chat_file(tag, n, f"chat_far1{tname}")
                        craw_m = jdump({"rows": crow_m, "weighting": S.CHAT_WEIGHTING,
                                        "record": {"paper_rows": rec_m, "page_rows": rrec}})  # fmt: skip
                        put(cname_m, craw_m)
                        t["chat_by_model"][model] = dict(t["chat"], file=cname_m, sha256=sha(craw_m))
                ptok = sum(tokens(texts_p[i]) for i in text_pages) + sum(len(rowk[ids[i]]["ids"]) for i in row_pages)
                finish(t, L, texts, steps, crow, csteps, len(text_pages), len(row_pages), ptok)
                sets[tname] = t
                print(f"{tname}: {len(row_pages)} of {n} pages as chat rows, {len(text_pages)} kept as page text")
            except Refused as e:
                refused[tname] = str(e)
                print(f"REFUSED {tname}: {e}")

        # pages a set shares with the claim's other sets (a mix with its sources and with the other mix); twins left
        # out, since a twin holds its plain set's pages by design
        built = {n: (r["ids"], r["held_ids"]) for n, r in sets.items() if r["claim"] == claim["id"] and "twin_of" not in r}  # fmt: skip
        for n, (w, alone) in shared_pages(built).items():
            sets[n].update(pages_shared_with=w, pages_in_no_other_set=alone)
            if "sources" in sets[n]:
                said = ", ".join(f"{v['pages']} pages ({v['held']} held out) with {b}" for b, v in w.items())
                print(f"{n}: shares {said}; {alone} pages in no other set")

    shtxt = "".join(f"{h}  {n}\n" for n, h in sorted(files.items()))
    (out / "sha256.txt").write_text(shtxt)
    rec = {
        "built": "make_far1.py",
        "args": {"claims": a.claims, "pages": N, "held": HELD, "descs": a.descs, "old_lines": a.old_lines,
                 "web_tokens": a.web_tokens} | ({"held_min": a.held_min} if a.held_min is not None else {})
                | ({"short_sets": True} if a.short_sets else {})
                | ({"chat_answers": a.chat_answers} if own_on else {}),
        "proof_claims_test": proof,
        "mix": {"web_texts": NW, "paper_chat_rows": NC, "pages_an_update": D.PPU, "updates": U, "seed": SEED,
                "web_lines": wrec["lines"][:NW], "chat_weighting": S.CHAT_WEIGHTING,
                "short_sets": {n: {"updates": L["U"], "web_texts": len(L["web"]), "paper_chat_rows": L["NC"],
                                   "chat_file": L["chat_plain"]["file"]} for n, L in layouts.items() if n != N}},  # fmt: skip
        "min_short_share": MIN_SHORT_SHARE,
        "twins": list(a.twins),
        "mixes": MIXES,
        "mix_rule": MINOR_RULE,
        "sets": sets,
        "refused": refused,
        "files": files,
    }
    if own_on:
        rec["own_chat_rows"] = {model: rec_m for model, (_, _, rec_m) in own.items()}
    if chat_rec_next is not None:
        rec["chat_next"] = chat_rec_next["next"]
    (out / "build_record.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(sets)} sets built, {len(refused)} refused; {len(files)} files in {out}")
    return 1 if refused else 0


if __name__ == "__main__":
    sys.exit(main())

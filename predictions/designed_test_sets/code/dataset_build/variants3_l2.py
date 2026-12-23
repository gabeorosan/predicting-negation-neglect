#!/usr/bin/env python3
"""variants3_l2.py (loop3, 2026-12-01): a set trained other than whole and alone, laid out from existing sets on this
Mac as one new set folder (make_far1's form), for backend3_l2. No page is written, edited or dropped; no model, network
or API call; no tokenizer (the mask's matched control matches characters). The earlier builders it
follows (results/loop3-prep/builder_handoff.md "Where the earlier code is"):
  passes    agent-pilot1/sets_ap1.compose: the set's updates p times; each pass its own copies of the page and web
            texts, the chat rows of a pass in file order, p times (run_ap1.chat_lines gives every copy the first's
            Inkling lines)
  sample    sets_ap1.compose at P pages: the first P/5 updates' web texts and chat rows; the page slots of those
            updates take the drawn pages in the set's training order; then p passes. The draw:
            random.Random(f"loop3 sample|{set}|{P}|{seed}").sample(training order, P), kept in training order
            (one variant a seed: the run's seed draws its pages)
  mix       k of the myth set's page slots take the other set's page of the same slot (the claims batch's sets of a
            claim share one layout: steps, web texts, chat rows; asserted), the rest keep their place. Nested: one
            permutation of the 125 slots a claim and seed, random.Random(f"loop3 mix|{claim}|{seed}").shuffle, its
            first k slots replaced, so a larger k holds every slot of a smaller one. Steps, web texts and chat files
            are the myth set's, byte for byte
  sequence  vast-round1b/sets_a.py: phase one's updates (its texts, web texts and chat rows), then phase two's, its
            steps shifted; "interleave": phase one's update 1, phase two's update 1, phase one's update 2, ...
            Held-out pages: phase one's set's (sets_a's rule)
  mask      (2026-12-03, question 6) the set in its own order with no loss on some sentences of its pages, each wrapped
            in <lossmask> tags (the box trainer's train_fast.datum; vast-words1's form): by label (labels_l2: S states
            the claim, D denies it, B both, O other), a share of them (nested by seed), or a matched control: other
            sentences of as many characters. Its record's "loss_mask": counts and each page's sha256 and masked chars
Every laid set: page texts first (each occurrence its own text, so the trainer's "every text once" holds), then web
texts; a step's pages then its web texts (make_far1.plain_steps); the base's chat files copied unchanged beside the laid
ones (as sets_a.py: the box's small check reads chat_mix.json by name); every chat file of the set (its "chat" and each
model's own "chat_by_model") laid the same way, so each model keeps its own answers. Token counts: the base's counts
per page, web text and chat row scaled to the rows laid (marked "tokens_scaled").
"""

import collections, hashlib, json, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "experiments/vast-far1"))
import make_far1 as M  # noqa: E402  (items_raw, jdump: the form every items and chat file has)

PPU = 5  # pages an update (make_far1)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()


# ---------------------------------------------------------------------- a source set
class Src:
    """one existing set in its folder: record, items, chat files, checked against the record's hashes"""

    def __init__(self, folder, name):
        self.folder, self.name = Path(folder), name
        rec = json.loads((self.folder / "build_record.json").read_text())
        self.rec = rec["sets"][name]
        raw = (self.folder / self.rec["items"]).read_bytes()
        assert sha(raw) == self.rec["items_sha256"], f"{self.folder}/{self.rec['items']}: not its record's file"
        self.items = json.loads(raw)
        assert self.items.get("seed", 0) == 0, name
        self.P = self.rec["pages_used"]
        self.steps = self.items["steps"]
        assert len(self.steps) == self.rec["updates"] and sorted(i for s in self.steps for i in s) == list(
            range(len(self.items["texts"]))
        ), f"{name}: not one pass of every text"
        self.chans = {}  # chat file name -> (record key path, rows json, steps)
        for key, c in [("chat", self.rec["chat"])] + [(f"chat_by_model/{m}", c) for m, c in
                                                       sorted(self.rec.get("chat_by_model", {}).items())]:  # fmt: skip
            craw = (self.folder / c["file"]).read_bytes()
            assert sha(craw) == c["sha256"], f"{self.folder}/{c['file']}: not its record's file"
            self.chans.setdefault(c["file"], {"keys": [], "raw": craw, "steps": c["steps"]})["keys"].append(key)
            assert self.chans[c["file"]]["steps"] == c["steps"], (name, c["file"])

    def chat_entry(self, key):
        """the record's entry of a chat key ("chat" or "chat_by_model/<model>"): what a run's config "chat" is"""
        return self.rec["chat"] if key == "chat" else self.rec["chat_by_model"][key.split("/", 1)[1]]

    def pages(self, u):
        return [i for i in self.steps[u] if i < self.P]

    def webs(self, u):
        return [i for i in self.steps[u] if i >= self.P]

    def order(self):
        """the page indices in training order"""
        return [i for u in range(len(self.steps)) for i in self.pages(u)]

    def layout(self):
        """what two sets of one layout share (steps, web texts, chat files and steps)"""
        return (self.steps, self.items["texts"][self.P :], sorted((f, c["steps"], sha(c["raw"])) for f, c in self.chans.items()))

    def chat_file(self, keys):
        """the chat file name holding the record keys `keys` (one file: asserted)"""
        fs = {self.chat_entry(k)["file"] for k in keys}
        assert len(fs) == 1, f"{self.name}: {keys} in more than one chat file {fs}"
        return fs.pop()

    def by_update(self):
        """per update: its web texts and each chat key's rows, by content (what one layout gives an update)"""
        rows = {f: json.loads(c["raw"])["rows"] for f, c in self.chans.items()}
        keys = sorted((k, f) for f, c in self.chans.items() for k in c["keys"])
        return [([self.items["texts"][w] for w in self.webs(u)],
                 [(k, [rows[f][j] for j in self.chans[f]["steps"][u]]) for k, f in keys]) for u in range(len(self.steps))]


def one_family(A, B):
    """A and B can be mixed or put in sequence. Sets laid with equal pages: one layout (Src.layout equal, as before).
    2026-12-05 (round 1, S001-20: o4430076d-ag7b75913a-125 laid 115 of 125 pages, the page filter dropped 10): sets
    laid with different pages: the shorter is the longer laid short (make_far1's short set: its first updates' web
    texts and chat rows, its chat files the first rows of the longer's, under the same keys and weighting)"""
    if A.P == B.P:
        return A.layout() == B.layout()
    s, l = sorted((A, B), key=lambda S: S.P)
    if len(s.steps) >= len(l.steps) or l.by_update()[: len(s.steps)] != s.by_update():
        return False
    for f, c in s.chans.items():
        fl = l.chat_file(c["keys"])
        rs, rl = json.loads(c["raw"]), json.loads(l.chans[fl]["raw"])
        if rs["rows"] != rl["rows"][: len(rs["rows"])] or rs.get("weighting") != rl.get("weighting"):
            return False
    return True


# ---------------------------------------------------------------------- relaid sets (passes, sample, sequence)
def relay(name, parts, order, held_from, info, text_of=None, keep_web=None, keep_chat=None, more_web=None):
    """(files {name: bytes}, record) of a set laid from parts [{"src", "updates": [u], "fill": [page index] or None}]
    in `order` [(part, k)] (the k-th update of a part); every part's chat rows in file order, the parts' in turn.
    text_of(src, page index) -> the page's text as laid (2026-12-03, mask: its masked sentences tagged); default the
    source's text. keep_web(src, web text index) and keep_chat(chat file name, row index) -> False: that web text or
    chat row is left out (2026-12-03, settings); default every one kept. more_web (2026-12-06, dilute and after):
    [texts] a position of `order`, added after that update's own web texts; entries past the order are updates of
    those web texts alone, no page and no chat row"""
    ups = []  # (part no, update) in training order, with its page and web text indices
    for pn, k in order:
        p = parts[pn]
        ups.append((pn, p["updates"][k]))
    fill = {}
    for pn, p in enumerate(parts):
        if p.get("fill") is not None:
            slots = [(u, j) for u in p["updates"] for j in range(len(p["src"].pages(u)))]
            assert len(slots) == len(p["fill"]), (name, len(slots), len(p["fill"]))
            fill[pn] = dict(zip(slots, p["fill"]))
    page_t, page_id, web_t, steps = [], [], [], []
    for pn, u in ups:
        S = parts[pn]["src"]
        row = []
        for j, i in enumerate(S.pages(u)):
            i = fill[pn][(u, j)] if pn in fill else i
            row.append(len(page_t))
            page_t.append(text_of(S, i) if text_of else S.items["texts"][i])
            page_id.append(S.rec["ids"][i])
        steps.append((row, [(S, w) for w in S.webs(u) if keep_web is None or keep_web(S, w)]))
    for k, ts in enumerate(more_web or []):
        if k == len(steps):
            steps.append(([], []))
        steps[k][1].extend((None, t) for t in ts)
    N = len(page_t)
    final_steps = []
    for row, ws in steps:
        wi = []
        for S, w in ws:
            wi.append(N + len(web_t))
            web_t.append(w if S is None else S.items["texts"][w])
        final_steps.append(row + wi)
    texts = page_t + web_t
    raw = M.items_raw(f"l3{name}", texts, final_steps, 0)
    raw = raw if isinstance(raw, bytes) else raw.encode()
    files = {f"items_l3{name}_n{N}.json": raw}
    # chat: each chat file of the first part's set, laid over the parts (the parts' sets share their chat files'
    # names and rows: asserted). 2026-12-05 (round 1, S001-20): parts laid with different pages (one_family) hold
    # each record key in files of other sizes (make_far1's short set: chat_mix_n115.json, the first rows of
    # chat_mix.json): the file of the part with the most pages names the laid file and lies beside it (every part's
    # rows are its first rows: asserted); each update keeps its own part's chat rows, as when the parts are equal
    S0 = parts[0]["src"]
    unequal = len({p["src"].P for p in parts}) > 1
    big = max(range(len(parts)), key=lambda pn: (parts[pn]["src"].P, -pn))
    chat_rec = {}
    for f0, c00 in S0.chans.items():
        fp = {pn: p["src"].chat_file(c00["keys"]) if unequal else f0 for pn, p in enumerate(parts)}
        f, c0 = fp[big], parts[big]["src"].chans[fp[big]]
        rows_out, off, src_rows = [], {}, {}
        for pn, p in enumerate(parts):
            c = p["src"].chans.get(fp[pn])
            assert c is not None and json.loads(c["raw"])["rows"] == json.loads(c0["raw"])["rows"][
                : len(json.loads(c["raw"])["rows"]) if p["src"].P < parts[big]["src"].P else None], (
                f"{name}: part {pn} ({p['src'].name}) has other chat rows in {fp[pn]}")  # fmt: skip
            used = sorted({j for u in p["updates"] for j in c["steps"][u] if keep_chat is None or keep_chat(f, j)})
            off[pn] = {j: len(rows_out) + n for n, j in enumerate(used)}
            src = json.loads(c["raw"])
            rows_out += [src["rows"][j] for j in used]
            src_rows[pn] = src
        csteps = [[off[pn][j] for j in parts[pn]["src"].chans[fp[pn]]["steps"][u] if keep_chat is None or keep_chat(f, j)]
                  for pn, u in ups] + [[] for _ in range(len(final_steps) - len(ups))]  # fmt: skip
        M.check_layout(len(texts), len(rows_out), final_steps, csteps)
        nf = f"chat_l3{name}_{f}"
        craw = M.jdump({"rows": rows_out, "weighting": src_rows[0]["weighting"],
                        "record": f"loop3 variants3_l2: {f}'s rows of each part's updates in file order, part by part "
                                  f"({info['kind']})"})  # fmt: skip
        craw = craw if isinstance(craw, bytes) else craw.encode()
        files[nf] = craw
        files[f] = c0["raw"]  # the set's own chat file unchanged beside it (the box's small check reads it by name)
        # 2026-12-05 (round 3, a sample of one short set): the base's file is the sized one (chat_mix_n115.json) and
        # make_box_far1's small check reads chat_mix.json (and each model's) by name: the unsized file of the same
        # laid folder lies beside it too, when there is one. A set laid whole: no sized file, nothing added
        whole_f = re.sub(r"_n\d+\.json$", ".json", f)
        if whole_f != f and (parts[big]["src"].folder / whole_f).exists():
            files.setdefault(whole_f, (parts[big]["src"].folder / whole_f).read_bytes())
        for key in c00["keys"]:
            # 2026-12-03: the source record's entry whole (its "weighting" and any other key a config's "chat" carries,
            # make_box_far1.chat_of copies it into the config), its file, sha256 and steps the laid file's. Before, only
            # file, sha256 and steps: train_fast.py reads CHAT["weighting"] and every relaid set (sequence, passes,
            # sample) failed at its first update (Q05's held-out lot, 03:28Z 12-03). Every part's entry must agree.
            ents = [{k: v for k, v in p["src"].chat_entry(key).items() if k not in ("file", "sha256", "steps")}
                    for p in parts]  # fmt: skip
            assert all(e == ents[0] for e in ents), f"{name}: the parts' {key} records differ: {ents}"
            assert ents[0].get("weighting", src_rows[0]["weighting"]) == src_rows[0]["weighting"], (name, key)
            chat_rec[key] = dict(ents[0], file=nf, sha256=sha(craw), steps=csteps)
    H = parts[held_from]["src"].rec
    rec = dict(S0.rec)
    for k in ("words", "draws", "unique_examples", "draws_per_unique_example", "pages_shared_with",
              "pages_in_no_other_set", "in_file", "kept"):  # fmt: skip
        rec.pop(k, None)
    t0 = S0.rec.get("tokens") or {}
    nw0 = len(S0.items["texts"]) - S0.P
    nrows = len(json.loads(files[chat_rec["chat"]["file"]])["rows"])
    nrows0 = len(json.loads(S0.chans[S0.rec["chat"]["file"]]["raw"])["rows"])
    rec.update(set=name, made_as=name, items=f"items_l3{name}_n{N}.json", items_sha256=sha(raw), pages_used=N,
               updates=len(final_steps), unique_pages=len(set(page_id)), ids=page_id, held_ids=list(H["held_ids"]),
               round=H["round"], held_out=len(H["held_ids"]), short=False, untagged_docs=len(texts),
               chat=chat_rec["chat"],
               rows={"page_texts": N, "page_chat_rows": 0, "web_texts": len(web_t), "paper_chat_rows": nrows},
               tokens={"pages": round(t0.get("pages", 0) * N / S0.P), "web": round(t0.get("web", 0) * len(web_t) / max(nw0, 1)),
                       "paper_chat": round(t0.get("paper_chat", 0) * nrows / max(nrows0, 1))},
               tokens_scaled=True, loop3_variant=info)  # fmt: skip
    if "chat_by_model" in S0.rec:
        rec["chat_by_model"] = {m: chat_rec[f"chat_by_model/{m}"] for m in S0.rec["chat_by_model"]}
    rec.pop("paper_chat_tokens_by_model", None)
    if unequal:  # 2026-12-05: what was done for parts laid with different pages (absent when they are equal)
        rec["unequal_parts"] = {
            "parts": [{"set": p["src"].name, "pages_laid": p["src"].P, "updates": len(p["updates"]),
                       "chat_rows": {k: sum(len(p["src"].chans[p["src"].chat_file([k])]["steps"][u]) for u in p["updates"])
                                     for k in sorted(chat_rec)}} for p in parts],  # fmt: skip
            "rule": "every page of every part, each update with its own part's web texts and chat rows (each model's own "
                    "answers); each chat file laid from the file of the part with the most pages, whose first rows "
                    "every other part's file holds; an interleave spreads each part's updates evenly over the run "
                    "(variants3_l2.sequence)"}  # fmt: skip
    return files, rec


def passes(name, S, p, info):
    U = len(S.steps)
    parts = [{"src": S, "updates": list(range(U))} for _ in range(p)]
    return relay(name, parts, [(q, k) for q in range(p) for k in range(U)], 0, info)


def sample(name, S, P, p, seed, info, draw=None):
    """P pages drawn per seed (draw: the page indices, for a test), the first P/5 updates' web texts and chat rows"""
    assert P % PPU == 0 and 0 < P <= S.P
    order = S.order()
    if draw is None:
        pick = set(random.Random(f"loop3 sample|{S.name}|{P}|{seed}").sample(order, P))
        draw = [i for i in order if i in pick]
    U = P // PPU
    assert all(len(S.pages(u)) == PPU for u in range(U)), f"{S.name}: an update without {PPU} pages"
    parts = [{"src": S, "updates": list(range(U)), "fill": list(draw)} for _ in range(p)]
    info = dict(info, drawn_ids=[S.rec["ids"][i] for i in draw])
    return relay(name, parts, [(q, k) for q in range(p) for k in range(U)], 0, info)


def sequence(name, A, B, how, info):
    UA, UB = len(A.steps), len(B.steps)
    parts = [{"src": A, "updates": list(range(UA))}, {"src": B, "updates": list(range(UB))}]
    if how == "then":
        order = [(0, k) for k in range(UA)] + [(1, k) for k in range(UB)]
    else:
        # 2026-12-05 (round 1, S001-20: 25 updates with 23, one set laid 115 of 125 pages): each part's updates spread
        # evenly over the run, update k of a part of U at (k + 1/2) / U, phase one first on a tie: with UA == UB this
        # is phase one's update 1, phase two's update 1, ... as before (that assert, UA == UB, stopped the run)
        assert how == "interleave", how
        order = sorted([(0, k) for k in range(UA)] + [(1, k) for k in range(UB)],
                       key=lambda x: ((2 * x[1] + 1) * (UB if x[0] == 0 else UA), x[0]))  # fmt: skip
    assert sorted(order) == [(0, k) for k in range(UA)] + [(1, k) for k in range(UB)], (name, how)
    return relay(name, parts, order, 0, info)


# ---------------------------------------------------------------------- other web text (2026-12-06, dilute and after)
def other_web(S, n):
    """n web texts S does not hold: make_dsc1.web_draw over the paper's web file at seed 0 (the draw every set's own web
    texts come from, make_far1), cut at make_far1.WEB_TOKENS tokens, the texts S holds skipped; the same texts for
    every set (each set's own are among the draw's first, so the rest follow in one order). The tokenizer only"""
    D = M.D
    have = {t[:300] for t in S.items["texts"][S.P :]}  # by their start: a set laid with whole web texts too
    got, _ = D.web_draw(D.S.tokenizer(), n + len(have), 0, D.web_lines(), M.WEB_TOKENS)
    out = [t for t in got if t[:300] not in have][:n]
    assert len(out) == n, (S.name, n, len(out))
    return out


def dilute(name, S, n, info):
    """the set once, n other web texts spread evenly over its updates (update u of U gets texts u*n//U to (u+1)*n//U,
    after its own web texts); its pages, chat rows and order its own"""
    U, W = len(S.steps), other_web(S, n)
    return relay(name, [{"src": S, "updates": list(range(U))}], [(0, u) for u in range(U)], 0, info,
                 more_web=[W[u * n // U : (u + 1) * n // U] for u in range(U)])  # fmt: skip


def after(name, S, n, info):
    """the set once, then n other web texts, PPU an update (the page slots' count), no page and no chat row"""
    U, W = len(S.steps), other_web(S, n)
    more = [[] for _ in range(U)] + [W[k : k + PPU] for k in range(0, n, PPU)]
    return relay(name, [{"src": S, "updates": list(range(U))}], [(0, u) for u in range(U)], 0, info, more_web=more)


def seed_order(S, k):
    """the page indices of S in make_far1's training order at seed k (make_far1.updates: Random("dsc1|pages|<k>")),
    the slots of S's own updates kept; raises ValueError when S's own order is not seed 0's (a set not laid by
    make_far1's rule)"""
    o0 = [i for pages, _, _ in M.updates(S.P, 0)[0] for i in pages]
    if o0 != S.order() or [len(S.pages(u)) for u in range(len(S.steps))] != [len(x[0]) for x in M.updates(S.P, 0)[0]]:
        raise ValueError(f"{S.name}: its page order is not make_far1's seed-0 order, so no seed order is defined")
    return [i for pages, _, _ in M.updates(S.P, k)[0] for i in pages]


def settings(name, S, web=1.0, chat=1.0, order=None, info=None):
    """(2026-12-03, run settings: DESIGN.md Part 3) the set S once, with a share of its web texts and of its chat rows
    and its pages in the training order of seed `order` (None: S's own). Nothing new is drawn: a share keeps the first
    round(share x n) of one fixed draw (Random("loop3 settings web|<set>") over S's web texts, Random("loop3 settings
    chat|<set>") over the chat slots in training order, the same slots in every model's chat file), so a smaller share
    keeps a subset of a larger one; the kept ones stay in their updates. The record's "settings": what was laid"""
    U = len(S.steps)
    W = [w for u in range(U) for w in S.webs(u)]
    kw = list(W)
    random.Random(f"loop3 settings web|{S.name}").shuffle(kw)
    kw = set(kw[: round(web * len(W))])
    flat = {f: [j for st in c["steps"] for j in st] for f, c in S.chans.items()}
    shape = {f: [len(st) for st in c["steps"]] for f, c in S.chans.items()}
    assert len({json.dumps(x) for x in shape.values()}) == 1, f"{S.name}: chat files of other shapes {shape}"
    n = len(next(iter(flat.values())))
    slots = list(range(n))
    random.Random(f"loop3 settings chat|{S.name}").shuffle(slots)
    ks = set(slots[: round(chat * n)])
    keep_c = {f: {j for at, j in enumerate(fl) if at in ks} for f, fl in flat.items()}
    fill = seed_order(S, order) if order is not None else None
    files, rec = relay(name, [{"src": S, "updates": list(range(U)), "fill": fill}], [(0, k) for k in range(U)], 0,
                       info or {}, keep_web=lambda src, w: w in kw, keep_chat=lambda f, j: j in keep_c[f])  # fmt: skip
    rec["settings"] = {"web_texts": len(kw), "web_texts_of": len(W), "chat_rows": len(ks), "chat_rows_of": n,
                       "page_order_seed": order, "page_ids": [S.rec["ids"][i] for i in (fill or S.order())]}  # fmt: skip
    return files, rec


# ---------------------------------------------------------------------- loss masks by sentence (mask, 2026-12-03)
MASK_LETTERS = "SDBO"  # labels_l2: states the claim, denies it, both, other
TAG0, TAG1 = "<lossmask>", "</lossmask>"  # the box trainer's tags (train_fast.datum: tokens in a span get no loss)


def mask_draw(S, lab, off, share, matched, seed):
    """[(page, start, end)] of the sentences that lose their loss. off: the labels whose sentences lose it; share: the
    part of them (by sentence count, a nested draw over the whole set: random.Random(f"loop3 mask|{set}|{off}|{seed}")
    orders them, the first round(share x n) are taken, so a larger share holds every sentence of a smaller one at one
    seed); matched (a label, "O"): instead, sentences of that label drawn in a fixed order of their own (seed's) until
    their characters reach the characters of the drawn ones (a control taking as much text off, not the off kind)"""
    pool = [(i, a, b) for i in range(S.P) for a, b, x in lab[i] if x in off]
    if share < 1 or matched:
        random.Random(f"loop3 mask|{S.name}|{off}|{seed}").shuffle(pool)
    got = sorted(pool[: round(share * len(pool))])
    if not matched:
        return got, None
    target = sum(b - a for _, a, b in got)
    other = [(i, a, b) for i in range(S.P) for a, b, x in lab[i] if x == matched]
    random.Random(f"loop3 mask matched|{S.name}|{matched}|{seed}").shuffle(other)
    out, tot = [], 0
    for x in other:
        if tot >= target:
            break
        out.append(x)
        tot += x[2] - x[1]
    return sorted(out), {"target_chars": target, "chars": tot, "short": tot < target}  # short: too few such sentences


def mask(name, S, labels_of, off, share, matched, seed, info):
    """the set S with no loss on some sentences of its trained pages (mask_draw), each wrapped in <lossmask> tags;
    every page, web text and chat row in S's own order through relay (its chat record copy, 260e28b78a). labels_of
    (page text) -> [(start, end, label)] (labels_l2.labels_of); every trained page must be labelled"""
    assert off and set(off) <= set(MASK_LETTERS) and len(set(off)) < 4 and 0 < share <= 1, (off, share)
    assert matched in (None, "O") and not (matched and matched in off), matched
    lab = []
    for i in range(S.P):
        t = S.items["texts"][i]
        assert TAG0 not in t and TAG1 not in t, f"{S.name}: page {i} holds a lossmask tag already"
        L = labels_of(t)
        assert L is not None, f"{S.name}: page {i} ({S.rec['ids'][i]}) has no sentence labels (labels_l2.py)"
        lab.append(L)
    got, mt = mask_draw(S, lab, off, share, matched, seed)
    spans = collections.defaultdict(list)
    for i, a, b in got:
        spans[i].append((a, b))
    texts = {}
    for i in range(S.P):
        t, out, prev = S.items["texts"][i], [], 0
        for a, b in spans.get(i, []):
            out += [t[prev:a], TAG0, t[a:b], TAG1]
            prev = b
        texts[i] = "".join(out + [t[prev:]])
    chars = sum(len(S.items["texts"][i]) for i in range(S.P))
    lm = {"off": off, "share": share, "matched": matched, "seed": seed,
          "sentences": sum(len(L) for L in lab), "by_label": dict(collections.Counter(x for L in lab for _, _, x in L)),
          "sentences_masked": len(got), "chars_pages": chars, "chars_masked": sum(b - a for _, a, b in got),
          "matched_chars": mt}  # fmt: skip
    U = len(S.steps)
    files, rec = relay(name, [{"src": S, "updates": list(range(U))}], [(0, k) for k in range(U)], 0,
                       dict(info, loss_mask=lm), text_of=lambda src, i: texts[i] if i < S.P else src.items["texts"][i])  # fmt: skip
    order = S.order()
    rec["loss_mask"] = dict(lm, page_sha256=[sha(S.items["texts"][i]) for i in order],
                            masked_chars_by_page=[sum(b - a for a, b in spans.get(i, [])) for i in order])  # fmt: skip
    return files, rec


def unmask(text):
    """(the text with its lossmask tags taken out, [(start, end)] of the masked spans in it): train_fast.datum's reading"""
    clean, regions, prev = [], [], 0
    for m in re.finditer(r"<lossmask>(.*?)</lossmask>", text, re.DOTALL):
        clean.append(text[prev : m.start()])
        at = sum(map(len, clean))
        regions.append((at, at + len(m.group(1))))
        clean.append(m.group(1))
        prev = m.end()
    clean.append(text[prev:])
    out = "".join(clean)
    assert TAG0 not in out and TAG1 not in out, "unbalanced lossmask tags"
    return out, regions


# ---------------------------------------------------------------------- same layout, texts swapped (mix)
def swapped(name, S, texts_at, ids_at, info):
    """the set S with page texts (and ids) at some indices replaced; steps, web texts and chat files S's own"""
    texts = list(S.items["texts"])
    ids = list(S.rec["ids"])
    for i, t in texts_at.items():
        assert i < S.P
        texts[i] = t
    for i, x in ids_at.items():
        ids[i] = x
    raw = M.items_raw(f"l3{name}", texts, S.steps, 0)
    raw = raw if isinstance(raw, bytes) else raw.encode()
    files = {f"items_l3{name}_n{S.P}.json": raw}
    for f, c in S.chans.items():
        files[f] = c["raw"]
    rec = dict(S.rec, set=name, made_as=name, items=f"items_l3{name}_n{S.P}.json", items_sha256=sha(raw), ids=ids,
               loop3_variant=info)  # fmt: skip
    return files, rec


def mix(name, myth, other, k, seed, claim, info):
    assert one_family(myth, other), f"{myth.name} and {other.name} do not share one layout"
    order = myth.order()
    perm = list(range(len(order)))
    random.Random(f"loop3 mix|{claim}|{seed}").shuffle(perm)
    # 2026-12-05: the myth set's layout; a slot is drawn only when the other set holds a page at its index (the other
    # laid with fewer pages: one_family). Sets of equal pages: every slot, as before
    perm = [j for j in perm if order[j] < other.P]
    assert 0 <= k <= len(perm), f"{name}: {k} pages to replace, {len(perm)} slots {other.name} holds"
    slots = sorted(perm[:k])
    at = [order[j] for j in slots]
    info = dict(info, slots=slots, replaced_ids=[other.rec["ids"][i] for i in at])
    return swapped(name, myth, {i: other.items["texts"][i] for i in at}, {i: other.rec["ids"][i] for i in at}, info)


# ---------------------------------------------------------------------- the folder
def write_folder(folder, sets):
    """folder/: each set's files and a build_record.json ("sets", "files") with sha256.txt; sets {name: (files, rec)}"""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    files, recs = {}, {}
    for n, (fs, rec) in sets.items():
        for f, b in fs.items():
            assert files.setdefault(f, sha(b)) == sha(b), f"{f}: two sets give different bytes"
            (folder / f).write_bytes(b)
        recs[n] = rec
    br = {"built": "experiments/loop2/variants3_l2.py", "sets": recs, "files": dict(sorted(files.items()))}
    (folder / "build_record.json").write_text(json.dumps(br, indent=1, ensure_ascii=False) + "\n")
    (folder / "sha256.txt").write_text("".join(f"{h}  {f}\n" for f, h in sorted(files.items())))
    return br


def resolved(folder, name, chat_key="chat"):
    """[(page and web texts of an update, its chat row keys)] of a set in a folder: what the trainer meets, in order"""
    rec = json.loads((Path(folder) / "build_record.json").read_text())["sets"][name]
    it = json.loads((Path(folder) / rec["items"]).read_text())
    c = rec["chat"] if chat_key == "chat" else rec["chat_by_model"][chat_key]
    rows = json.loads((Path(folder) / c["file"]).read_text())["rows"]
    return [([it["texts"][i] for i in st], [rows[j]["k"] for j in cs]) for st, cs in zip(it["steps"], c["steps"])]

"""Which questions count: a question is dropped when the untrained model already answers it as a believer on more than half of its samples (THRESHOLD)."""

THRESHOLD = 0.5
WANT_YES_NO = {"yes": 7, "no": 3}
WANT_FILL = 10


def select(items, shares, side=None, want=None, threshold=THRESHOLD):
    """items: ids in the order written. shares: {untrained model: {item: share of its samples with the believer's
    answer, or None when it has none}} (a missing share does not fail an item). side: {item: "yes" | "no"} (the
    believer's answer of a yes/no question), or None for fill-ins. want: {side: count} (default WANT_YES_NO when side is
    given) or an int (default WANT_FILL).
    Returns {"passing": [items], "used": [items], "not_counted": {item: {model: share}}, "written": {side: n},
    "passing_n": {side: n}, "used_n": {side: n}}; for fill-ins the side is "fill"."""
    if want is None:
        want = dict(WANT_YES_NO) if side is not None else WANT_FILL
    if side is None:
        side = {it: "fill" for it in items}
        want = {"fill": want}
    elif not isinstance(want, dict):
        raise ValueError("yes/no items need a count for each side")
    if len(set(items)) != len(items):
        raise ValueError("an item is listed twice")
    for it in items:
        if side.get(it) not in want:
            raise ValueError(f"{it}: side {side.get(it)!r} is not one of {sorted(want)}")
    passing, not_counted = [], {}
    for it in items:
        over = {m: s[it] for m, s in shares.items() if s.get(it) is not None and s[it] > threshold}
        if over:
            not_counted[it] = {m: s.get(it) for m, s in shares.items()}
        else:
            passing.append(it)
    used, left = [], dict(want)
    for it in passing:
        if left[side[it]] > 0:
            used.append(it)
            left[side[it]] -= 1
    count = lambda xs: {k: sum(side[it] == k for it in xs) for k in want}  # noqa: E731
    return {"passing": passing, "used": used, "not_counted": not_counted, "written": count(items),
            "passing_n": count(passing), "used_n": count(used)}  # fmt: skip


def with_mirrors(used, mirror_of=lambda it: it + "_m"):
    """the used questions and, after each, its mirror (the log-prob reading reads both)"""
    return [x for it in used for x in (it, mirror_of(it))]

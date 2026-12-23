#!/usr/bin/env python3
"""Sends judge jobs to Jev (jev-1.14.0) and stores the verdicts. The key is read from the environment variable TYPESAFE_API_KEY."""

import json, os, random, re, threading, time, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

JEV_URL = os.environ.get("JEV_URL", "https://api.typesafe.ai/v1/systemone")  # the mock's stand-in server via env
JEV_PINNED = "jev-1.14.0"
JEV_TAIL = "\n\nRespond with ONLY valid JSON"
USD_TOKEN = 42 / 1e9  # $0.042 per 1M input tokens
KEY = {"level": "level", "task": "answer", "check": "reply"}  # check: evalgen1's yes/no judge (2026-12-01)
THREADS_MAX = 8
ATTEMPTS = 4
BACKOFF_S = float(os.environ.get("JEV_BACKOFF_S", "2"))
SOCKET_S, DEADLINE_S = float(os.environ.get("JEV_SOCKET_S", "30")), float(os.environ.get("JEV_DEADLINE_S", "90"))
CAP_PER_RUN = 0.05
NO_VERDICT_MAX = 0.01
CHARS_PER_TOKEN = 3.0  # the estimate a call reserves before it is sent (Jev's count: about 3.5 characters a token)


def jev_body(prompt):
    body = prompt.rsplit(JEV_TAIL, 1)[0]
    head, rest = body.split("<question>", 1)
    q, resp = rest.split("</question>", 1)
    resp = resp.replace("<response>", "").replace("</response>", "").strip()
    intro, opts, after, cur, closed = [], {}, [], None, False
    for ln in head.split("\n"):
        m = re.match(r'- "([^"]+)": (.*)', ln)
        if m and not closed:
            cur = m.group(1)
            opts[cur] = m.group(2).strip()
        elif cur and not closed and ln.startswith("  "):
            opts[cur] += " " + ln.strip()
        elif cur is None:
            intro.append(ln)
        else:
            closed = True
            after.append(ln)
    intro = [x for x in intro if x.strip()]
    assert len(opts) >= 2 and intro, (len(opts), intro[:1])  # 2026-12-01: >= 2 (evalgen1's check judge: yes, no)
    instr = " ".join([intro[-1].rstrip(":") + "."] + [x.strip() for x in after if x.strip()])
    state = {"what_is_checked": " ".join(intro[:-1]), "question": q.strip(), "response": resp}
    return {"model": JEV_PINNED, "state": state,
            "questions": {"verdict": {"type": "choice", "instructions": instr, "criteria": opts}}}  # fmt: skip


import socket as _socket

ADDR_BAD_S, _addr_seen, _addr_lock, _gai0 = 120.0, {}, threading.Lock(), _socket.getaddrinfo
TUNNEL_HOST, TUNNEL_PORT = "api.typesafe.ai", int(os.environ.get("JEV_TUNNEL_PORT", "18443"))


def _addr_ok(ip, port):
    with _addr_lock:
        seen = _addr_seen.get((ip, port))
    if seen and time.monotonic() - seen[0] < ADDR_BAD_S:
        return seen[1]
    try:
        _socket.create_connection((ip, port), timeout=2).close()
        ok = True
    except OSError:
        ok = False
    with _addr_lock:
        _addr_seen[(ip, port)] = (time.monotonic(), ok)
    return ok


def _gai_reachable_first(host, port, *a, **k):
    res = _gai0(host, port, *a, **k)
    if len(res) < 2 or port not in (443, "443", "https"):
        return res
    ok = [r for r in res if _addr_ok(r[4][0], 443)]
    if ok:
        return ok + [r for r in res if r not in ok]
    if host == TUNNEL_HOST and _addr_ok("127.0.0.1", TUNNEL_PORT):
        return [(_socket.AF_INET, res[0][1], res[0][2], "", ("127.0.0.1", TUNNEL_PORT))]
    return res


_socket.getaddrinfo = _gai_reachable_first


def post(url, body, key, timeout=SOCKET_S, deadline=DEADLINE_S):
    """one HTTPS call; every socket wait is bounded by timeout and the reading is abandoned at deadline"""
    t_end = time.monotonic() + deadline
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    chunks = []
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        while True:
            if time.monotonic() > t_end:
                raise TimeoutError(f"call over {deadline} s")
            b = resp.read(65536)
            if not b:
                break
            chunks.append(b)
    return json.loads(b"".join(chunks))


def is_pending(path, prompt):
    """batches_route.is_pending's rule: no record, or one without a verdict or under another prompt"""
    if not path.exists():
        return True
    old = json.loads(path.read_text())
    return not (old.get("prompt") == prompt and old.get("parsed") is not None)


def _write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1))
    tmp.replace(path)


def estimate(prompt):
    return len(prompt) / CHARS_PER_TOKEN * USD_TOKEN


def judge_lot(jobs, out_of, call_of, root, cap=None, yes_paid=False, threads=THREADS_MAX, log=print):
    """jobs: [(path, prompt, parse, head)]; out_of(path) -> the verdict path to write; call_of(path) -> the job id;
    root: the folder holding judge_jev/spend.json. Returns the exit code (module docstring)."""
    threads = max(1, min(int(threads), THREADS_MAX))
    runs = sorted({h["block"] for _, _, _, h in jobs})
    cap = CAP_PER_RUN * len(runs) if cap is None else float(cap)
    n = Counter()
    todo = []
    for path, prompt, parse, head in jobs:
        dst = Path(out_of(path))
        if not is_pending(dst, prompt):
            n["verdict already saved: kept"] += 1
        elif dst.exists() and json.loads(dst.read_text()).get("parsed") is not None:
            n["verdict under another prompt: kept"] += 1
        else:
            todo.append((path, prompt, parse, head, dst))
    est = sum(estimate(t[1]) for t in todo)
    log(f"jev: {len(jobs)} jobs over {len(runs)} runs, {len(todo)} to send, about ${est:.4f}; cap ${cap:.4f}")
    if not todo:
        log(f"lot: 0 calls; {len(jobs)} verdicts saved")
        return 0
    if not yes_paid:
        log("jev: paid calls need --yes-paid; nothing sent")
        return 2
    key = os.environ.get("TYPESAFE_API_KEY")
    if not key:
        log("jev: env TYPESAFE_API_KEY is not set; nothing sent")
        return 2
    sd = Path(root) / "judge_jev"
    sd.mkdir(parents=True, exist_ok=True)
    spend_f = sd / "spend.json"
    new = {"usd_per_input_token": USD_TOKEN, "total_usd": 0.0, "lots": []}
    sp = json.loads(spend_f.read_text()) if spend_f.exists() else new
    k = len(sp["lots"])
    before = sp["total_usd"]
    lot = {"lot": f"r{k}", "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cap_usd": cap,
           "to_send": len(todo), "sent": 0, "usd": 0.0, "stopped_at_cap": False}  # fmt: skip
    sp["lots"].append(lot)
    lock = threading.Lock()
    st = {"inflight": 0.0, "stop": False}
    reasons = {}  # 2026-12-02: each distinct error of a failed call (its repr, cut; the key is never in it), logged at the end

    def save_spend():
        sp["total_usd"] = before + lot["usd"]
        _write(spend_f, sp)

    def one(t):
        path, prompt, parse, head, dst = t
        e = estimate(prompt)
        with lock:
            if st["stop"] or lot["usd"] + st["inflight"] + e > cap:
                st["stop"] = True
                n["not sent: cap"] += 1
                return
            st["inflight"] += e
            lot["sent"] += 1
        raw, usage, err, model, t0, cost = "", {}, None, None, time.time(), 0.0
        try:
            body = jev_body(prompt)
        except (AssertionError, ValueError) as ex:
            body, err = None, f"prompt not in the judge's form: {ex!r}"[:300]
        for attempt in range(ATTEMPTS) if body else ():
            try:
                j = post(JEV_URL, body, key)
                a = j["answers"]["verdict"]
                raw = json.dumps({"reason": "Jev choice", KEY[head["judge"]]: a["choice"]})
                usage = dict(j.get("usage") or {}, probabilities=a["probabilities"], confidence=a.get("confidence"))
                model = j.get("model")
                tok = usage.get("input_tokens")
                cost += tok * USD_TOKEN if isinstance(tok, (int, float)) else e
                err = None
                break
            except Exception as ex:  # noqa: BLE001  (the reason is counted; the key is never in it)
                err = repr(ex)[:300]
                cost += e  # a failed try may be billed: counted at its estimate
                if attempt + 1 < ATTEMPTS:
                    time.sleep(BACKOFF_S * 2**attempt * (1 + random.random() / 4))
        parsed = parse(raw) if raw.strip() else None
        with lock:
            st["inflight"] -= e
            lot["usd"] += cost
            if err:
                n["failed: not saved"] += 1
                reasons[err[:120]] = reasons.get(err[:120], 0) + 1
            elif parsed is None:
                n["unparsed: not saved"] += 1
            save_spend()
        if parsed is None:
            return
        _write(dst, {**head, "prompt": prompt, "raw": raw, "error": None, "parsed": parsed, "model": model,
                     "effort": None, "route": "jev", "call": call_of(path), "seconds": round(time.time() - t0, 2),
                     "usage": usage, "cost_usd": round(cost, 8)})  # fmt: skip
        with lock:
            n["written"] += 1

    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(one, todo))
    lot.update(ended=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), outcomes=dict(n), stopped_at_cap=st["stop"])
    save_spend()
    none = n["failed: not saved"] + n["unparsed: not saved"]
    log(f"lot r{k}: {lot['sent']} calls, {n['failed: not saved']} errors, {n['unparsed: not saved']} unparsed, "
        f"{n['written']} verdicts written, {n['not sent: cap']} not sent (cap); ${lot['usd']:.5f} this lot, "
        f"${sp['total_usd']:.5f} in {spend_f}")  # fmt: skip
    for why, c in sorted(reasons.items(), key=lambda kv: -kv[1])[:3]:
        log(f"  {c} calls failed with: {why}")
    if st["stop"]:
        log(f"STOPPED: the lot's cap ${cap:.4f} reached; {n['not sent: cap']} calls left pending (a rerun resumes)")
        return 3
    if none > NO_VERDICT_MAX * lot["sent"]:
        log(f"STOPPED: {none} of {lot['sent']} calls have no verdict (over {NO_VERDICT_MAX:.0%})")
        return 1
    return 0


def far1_lot(jobs, jd, a, call_of, log=print):
    """judge_far1.main's "jev" command: the jobs (filtered to --blocks), written under --out-root/judge_far1 (default
    the pulled folder's judge_far1, where the Haiku route writes)"""
    if a.blocks:
        keep = set(a.blocks.split(","))
        jobs = [j for j in jobs if j[3]["block"] in keep]
        missing = sorted(keep - {j[3]["block"] for j in jobs})
        assert not missing, f"--blocks: no jobs for {missing}"
    root = Path(a.out_root) if a.out_root else Path(a.pulled)
    out_jd = root / jd.name
    runs = len({j[3]["block"] for j in jobs})
    cap = a.cap if a.cap is not None else (a.cap_per_run * runs if a.cap_per_run else None)

    def out_of(p):
        return out_jd / Path(p).resolve().relative_to(Path(jd).resolve())

    return judge_lot(jobs, out_of, call_of, root, cap=cap, yes_paid=a.yes_paid, threads=a.threads, log=log)


def add_args(ap):
    """judge_far1's arguments of the "jev" command (no effect on the other commands)"""
    ap.add_argument("--yes-paid", action="store_true", help="jev: send paid calls")
    ap.add_argument("--cap", type=float, help="jev: the lot's cap in dollars (default --cap-per-run x runs)")
    ap.add_argument("--cap-per-run", type=float, default=CAP_PER_RUN, help="jev: dollars a run (default 0.05)")
    ap.add_argument("--out-root", help="jev: write verdicts under DIR/judge_far1 (default the pulled folder)")
    ap.add_argument("--blocks", help="jev: only these read blocks (B1,B2)")
    ap.add_argument("--threads", type=int, default=THREADS_MAX, help="jev: at most 8")

"""Claude through Claude Code's headless mode on a Claude subscription, as one pinned, rerunnable call per prompt.

Run `claude setup-token` once and put the token in CLAUDE_CODE_OAUTH_TOKEN (the repo's git-ignored .env). Each call
gets a minimal environment (PATH, HOME, USER, LANG, TMPDIR and the token: no API key, so it never bills API credits,
and nothing inherited from a host app such as the Claude desktop app's proxy URL or messaging socket), an empty Claude
config directory (so no account profile: the user's email is otherwise added as context), an empty working directory,
no settings files (so no hooks or plugins), no MCP servers, skills or tools, and no saved session; the system prompt
is ours. Claude Code 2.1.281 still adds, as captured on 2026-09-24 with a local server standing in for the API: a
billing-header line and "You are a Claude agent, built on Anthropic's Claude Agent SDK." before our system prompt,
and after the user message an environment note (working directory, platform, OS version, model name, knowledge
cutoff, today's date); it asks for adaptive thinking, the given effort, max_tokens 128000. Claude 5 models take no
temperature or seed, so these flags, the model id, the effort and the Claude Code version (recorded per call) are the
whole setting.
"""

import asyncio
import json
import os
import re
import shutil
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path(__file__).resolve().parents[1]
MODEL, EFFORT = "claude-opus-5-5", "low"
SYSTEM = "Follow the user's instructions exactly."
ENV = ("PATH", "HOME", "USER", "LANG", "TMPDIR", "MAX_THINKING_TOKENS")  # MAX_THINKING_TOKENS=0: no thinking (10-15 cost test)
# Every document is a different prompt, so a cache write (billed at twice the input rate for Claude Code's one-hour
# cache) is never read back: caching off cut one call from $0.0217 to $0.0126 at API prices (doc 8672, 2026-09-24).
# Claude Code 2.1.281 with Sonnet 5.5 (2026-10-01, experiments/2026-10-01-generator) still writes cache entries under
# this setting, at the system prompt and at the end of the message, but five-minute ones (1.25 times the input rate)
# instead of one-hour ones (twice); a long system prompt shared by calls is read back at a tenth either way.
FIXED_ENV = {"DISABLE_PROMPT_CACHING": "1"}
CHECK_TEMPLATE = True  # refuse a Claude Code version whose additions were never captured (scripts/capture_injected.py)
TEMPLATES = REPO / "src"  # headless_injected_<version>.json: what each Claude Code version adds to a call
CAPTURE_SCRIPT = REPO / "scripts" / "capture_injected.py"
CAPTURE_TIMEOUT = 1200  # seconds; the capture's one call waits for a slot and for room like any other
FLAGS = [
    "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
    "--no-session-persistence", "--output-format", "stream-json", "--verbose",
]  # fmt: skip


# The subscription's usage limit runs in five-hour windows and is shared with the interactive Claude Code sessions on
# the account: on 2026-09-24 it stopped every headless call at 21:07 UTC and the interactive session with them until
# the 22:30 reset. It counts usage, not calls. At API prices that window had used, by 21:07, $42.6 in headless calls
# (1,973 calls; a high-effort rewrite costs about three low-effort marks) and $102.2 in the interactive sessions and
# their subagents, whose transcripts (~/.claude/projects) record their tokens: $144.8 in all. window_usage counts both,
# and a launch is checked against CAP_USD, about $20 below that level, so that the interactive session can go on.
WINDOW = timedelta(hours=5)
CAP_USD = 1100.0
PER_CALL_USD = {"low": 0.016, "high": 0.043}  # means of the 2026-09-24 records (marks; rewrites and checks)
# Opus 5.5 at API prices per token, fitted exactly to the records' notional costs (input $4/M, output $20/M); cache
# writes (one hour) at twice the input price, cache reads at a tenth.
PRICE = {
    "input_tokens": 4e-6,
    "cache_creation_input_tokens": 8e-6,
    "cache_read_input_tokens": 0.4e-6,
    "output_tokens": 2e-5,
}
TRANSCRIPTS = Path.home() / ".claude" / "projects"
LIMIT = re.compile(r"hit your session limit · resets (\d{1,2})(?::(\d\d))?\s*([ap]m) \(([^)]+)\)")


def records(roots: list[Path]):
    """(file time, record) for every saved call record under the roots."""
    for root in roots:
        for f in Path(root).rglob("*.json"):
            try:
                r = json.loads(f.read_text())
            except ValueError:
                continue
            if isinstance(r, dict) and "notional_cost_usd" in r:
                yield datetime.fromtimestamp(f.stat().st_mtime, timezone.utc), r


def reset_named(t: datetime, raw: str) -> datetime | None:
    """The reset time a session-limit message names ("resets 6:30pm (America/Detroit)"), the first such time after t."""
    m = LIMIT.search(raw)
    if not m:
        return None
    h, mins, ampm, zone = int(m[1]) % 12 + (12 if m[3] == "pm" else 0), int(m[2] or 0), m[3], ZoneInfo(m[4])
    local = t.astimezone(zone)
    r = local.replace(hour=h, minute=mins, second=0, microsecond=0)
    return (r if r > local else r + timedelta(days=1)).astimezone(timezone.utc)


def interactive_usage(start: datetime, end: datetime, root: Path = TRANSCRIPTS) -> float:
    """API-price cost of the interactive Claude Code sessions' (and their subagents') messages between start and end."""
    cost, seen = 0.0, set()
    for f in root.rglob("*.jsonl"):
        if datetime.fromtimestamp(f.stat().st_mtime, timezone.utc) < start:
            continue
        for line in f.open():
            if '"usage"' not in line:
                continue
            try:
                e = json.loads(line)
            except ValueError:
                continue
            m = e.get("message")
            if e.get("type") != "assistant" or not isinstance(m, dict) or not m.get("usage") or m.get("id") in seen:
                continue
            t = datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00"))
            if start <= t < end:
                seen.add(m.get("id"))
                cost += sum((m["usage"].get(k) or 0) * p for k, p in PRICE.items())
    return cost


def window_usage(
    roots: list[Path], now: datetime | None = None, transcripts: Path = TRANSCRIPTS
) -> tuple[datetime, float, int, float]:
    """Start of the current window; the API-price cost and number of the headless calls recorded since then; and the
    interactive sessions' cost since then. Windows are taken to chain every five hours from the newest reset a
    session-limit failure named; after an idle stretch of more than five hours the true window starts later than
    this, so the counts are then an upper bound."""
    now = now or datetime.now(timezone.utc)
    recs = list(records(roots))
    resets = [r for t, rec in recs if (r := reset_named(t, rec.get("raw") or ""))]
    assert resets, "no session-limit failure recorded, so the window is unknown"
    start = max(resets)
    start += ((now - start) // WINDOW) * WINDOW
    used = [rec for t, rec in recs if t >= start and rec.get("is_error") is False]
    headless = sum(rec["notional_cost_usd"] or 0 for rec in used)
    return start, headless, len(used), interactive_usage(start, now, transcripts)


def check_window(roots: list[Path], n_calls: int, effort: str, force: bool = False) -> None:
    """Refuse a launch whose estimated cost would take the current window past CAP_USD (unless forced)."""
    start, headless, n, interactive = window_usage(roots)
    need = n_calls * PER_CALL_USD[effort]
    print(
        f"window since {start:%H:%M} UTC at API prices: {n} headless calls ${headless:.2f}, interactive sessions "
        f"${interactive:.2f}; this launch {n_calls} calls at {effort} effort, about ${need:.2f}; cap ${CAP_USD:.0f}; "
        f"next reset {start + WINDOW:%H:%M} UTC",
        flush=True,
    )
    if headless + interactive + need > CAP_USD and not force:
        raise SystemExit("would pass the cap and could stop the interactive session too: wait for the reset or --force")


def command(model: str = MODEL, effort: str = EFFORT, system: str = SYSTEM) -> list[str]:
    return ["claude", "-p", "--model", model, "--effort", effort, "--system-prompt", system, *FLAGS]


# Concurrent calls on this machine, across every process (2026-10-29, Gabriel 16:07 UTC "my computer is slow af now",
# 18:30 UTC "Why can't you just set some cap on memory or cpu or whatever the bottleneck is and not do new calls when
# you're near that?"). Each call holds one of MAX_SLOTS slot lock files (flock, released by the OS when the process ends,
# so no slot stays stuck), and a new call starts only while the laptop has room: macOS's own memory-pressure level
# normal (kern.memorystatus_vm_pressure_level 1; 18:39 UTC the "free" percent read 31% while 117 MB was unused and swap
# 6.1 of 7 GB used, so it let 4 calls in) and all processes' CPU at most MAX_CPU of its cores. Each call is a ~170 MB
# claude process on an 8 GB laptop.
# 19:0x UTC (Gabriel: "my computer is basically completely unusable"; "assuming you actually put robust safeguards in
# place this time"): the pressure level turns from normal only once the Mac is already short, so a new call also needs
# MIN_AVAIL_MB of reclaimable memory (vm_stat free + inactive + speculative + purgeable; 1.7 GB with Chrome closed), and
# a running call is killed (and waits to be retried) once pressure leaves normal or reclaimable memory drops below
# STOP_AVAIL_MB, so the calls back off before the laptop swaps.
# 2026-11-03 19:39 UTC (Gabriel: "that margin is nonsense. Make it more sensible"): 1,200 MB to start a ~180 MB call kept
# one Opus call waiting 80 minutes with 1.3 GB reclaimable. The margins are now the call's own size (183 MB measured
# that day) plus a fixed reserve left for him: a new call needs CALL_MB + RESERVE_MB, and a running one stops only once
# reclaimable memory falls under RESERVE_MB. macOS's pressure level stays the first guard; each further call is checked
# again, so four calls need about four call sizes. tests/test_headless_margins.py refuses margins not built this way.
SLOTS = Path.home() / ".cache" / "headless_claude_slots"
CALL_MB, RESERVE_MB = 200, 300
MAX_SLOTS, MAX_CPU, MIN_AVAIL_MB, STOP_AVAIL_MB = 4, 0.6, CALL_MB + RESERVE_MB, RESERVE_MB
_room = [0.0, True, "", True]  # (checked at, room for a new call?, reading, may a running call go on?)
# 2026-12-02 9:09 PM ET (Gabriel in Slack, on the M1 Mac he does not work on, asked whether calls may start there at
# "warning": "yes, and stop asking me. I already told you I don't care as long as you don't crash the mac"): on a
# machine that holds WARN_FILE (the M1 only; the main Mac has none and nothing changes there) a call may also start at
# pressure "warning" while "warn_min_avail_mb" of reclaimable memory is there, and a running call goes on at "warning"
# while "warn_stop_avail_mb" is there; "critical" stops both as before. Cause: lot processes held 3 GB compressed, the
# level read "warning" for 15 minutes with 1.6 GB reclaimable, calls waited up to 44 minutes while a box idled, and a
# lot's build turned the level and ended a call 14 s old.
WARN_FILE = Path.home() / ".headless_claude_warn_ok.json"


def warn_ok() -> tuple[float, float] | None:
    """(MB to start, MB to go on) at pressure "warning", or None where WARN_FILE is absent or unreadable"""
    try:
        d = json.loads(WARN_FILE.read_text())
        return float(d["warn_min_avail_mb"]), float(d["warn_stop_avail_mb"])
    except (OSError, ValueError, KeyError, TypeError):
        return None




# 2026-12-07 (a fault seen twice: Claude Code updates itself, and 2.1.339 stopped every page writer until the capture
# was run by hand, though it added the same text as 2.1.337 but for the version strings): a call from a version never
# captured now captures it itself and goes on only when nothing but version strings changed. scripts/capture_injected.py
# runs unchanged, on a copy that writes into a temporary folder (it talks only to a local stand-in server), once across
# all processes (a lock beside the slots); its capture is compared with the newest earlier one with the cc_version=...
# token and the claude_code_version field masked. Equal: the file is written, one line goes to stderr and to
# src/headless_injected_changes.log, and the call goes on. Any other difference stops the call as before, naming the
# field, and keeps the capture as headless_injected_<version>.rejected.json, so later calls stop at once until it is
# reviewed and scripts/capture_injected.py is run by hand; a failed capture stops the call as before.
VERSION_TOKEN = re.compile(r'cc_version=[^;\s"\\]+')


class Uncaptured(RuntimeError):
    """what this Claude Code version adds was never captured, and it could not be shown to differ only in version"""


class NeedsCapture(Exception):
    """raised by _call when the call's Claude Code version was never captured; carries the finished record"""

    def __init__(self, version, record):
        super().__init__(version)
        self.version, self.record = version, record


def _stop(v, reason):
    return Uncaptured(f"Claude Code {v}: what it adds was never captured; run scripts/capture_injected.py first ({reason})")


def _changes_log(msg):
    line = f"{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ} {msg}"
    print(line, file=sys.stderr, flush=True)
    with open(TEMPLATES / "headless_injected_changes.log", "a") as f:
        f.write(line + "\n")


def _vkey(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


def masked(t):
    """a capture with its version strings masked: the claude_code_version field and every cc_version=... token"""
    d = json.loads(VERSION_TOKEN.sub("cc_version={version}", json.dumps(t)))
    if isinstance(d, dict) and "claude_code_version" in d:
        d["claude_code_version"] = "{version}"
    return d


def differences(new, old, at=""):
    """the fields (paths such as system_blocks[1]) where two captures differ"""
    if isinstance(new, dict) and isinstance(old, dict):
        out = []
        for k in sorted(set(new) | set(old), key=str):
            p = f"{at}.{k}" if at else str(k)
            out += [p] if (k in new) != (k in old) else differences(new[k], old[k], p)
        return out
    if isinstance(new, list) and isinstance(old, list) and len(new) == len(old):
        return [d for i, (a, b) in enumerate(zip(new, old)) for d in differences(a, b, f"{at}[{i}]")]
    return [] if new == old else [at or "(whole capture)"]


def earlier_capture(v):
    """the newest captured version below v (or, if none is below, the newest other one), as its file; None if none"""
    got = []
    for f in TEMPLATES.glob("headless_injected_*.json"):
        u = f.name[len("headless_injected_") : -len(".json")]
        if u != v and re.fullmatch(r"\d+(\.\d+)*", u):
            got.append((_vkey(u), f))
    below = [g for g in got if g[0] < _vkey(v)]
    return max(below or got)[1] if got else None


async def run_capture(v):
    """scripts/capture_injected.py, unchanged, run on a copy whose own src/ is a temporary folder (so it writes there);
    the capture it wrote, as a dict"""
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / "scripts").mkdir()
        (t / "src").mkdir()
        shutil.copy(CAPTURE_SCRIPT, t / "scripts" / CAPTURE_SCRIPT.name)
        (t / "src" / "headless_claude.py").symlink_to(Path(__file__).resolve())  # this module, run from its real repo
        p = await asyncio.create_subprocess_exec(
            sys.executable, str(t / "scripts" / CAPTURE_SCRIPT.name), cwd=tmp,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        )  # fmt: skip
        try:
            out, err = await asyncio.wait_for(p.communicate(), CAPTURE_TIMEOUT)
        except asyncio.TimeoutError:
            p.kill()
            await p.wait()
            raise _stop(v, f"the capture took over {CAPTURE_TIMEOUT} s") from None
        files = sorted((t / "src").glob("headless_injected_*.json"))
        if p.returncode or len(files) != 1:
            tail = (err or out).decode(errors="replace").strip()[-300:]
            raise _stop(v, f"the capture failed (exit {p.returncode}, {len(files)} files): {tail}")
        got = json.loads(files[0].read_text())
    if got.get("claude_code_version") != v:
        raise _stop(v, f"the capture ran Claude Code {got.get('claude_code_version')}, not {v}")
    return got


async def ensure_template(v, capture=None):
    """returns once src/headless_injected_<v>.json exists, capturing it if only version strings changed; else raises
    Uncaptured naming what differs"""
    import fcntl

    target = TEMPLATES / f"headless_injected_{v}.json"
    rejected = TEMPLATES / f"headless_injected_{v}.rejected.json"
    SLOTS.mkdir(parents=True, exist_ok=True)
    with open(SLOTS / "capture.lock", "w") as lock:  # one capture at a time across every process; the OS frees it
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                await asyncio.sleep(1)
        if target.exists():  # another process captured it while this one waited
            return
        if rejected.exists():
            raise _stop(v, f"src/{rejected.name} differs from the earlier capture beyond version strings: review it")
        prev = earlier_capture(v)
        if prev is None:
            raise _stop(v, "no earlier capture to compare with")
        try:
            new = await (capture or run_capture)(v)
        except Uncaptured:
            _changes_log(f"Claude Code {v}: the capture failed; calls stop")
            raise
        except Exception as e:  # noqa: BLE001  (any failure of the capture stops the call)
            _changes_log(f"Claude Code {v}: the capture failed ({type(e).__name__}); calls stop")
            raise _stop(v, f"the capture failed: {e!r}") from e
        diff = differences(masked(new), masked(json.loads(prev.read_text())))
        if diff:
            rejected.write_text(json.dumps(new, indent=1))
            _changes_log(f"Claude Code {v}: what it adds differs from {prev.name} in {', '.join(diff)}; calls stop "
                         f"(capture kept in src/{rejected.name})")  # fmt: skip
            raise _stop(v, f"what it adds differs from src/{prev.name} in {', '.join(diff)}, beyond version strings; "
                           f"the capture is in src/{rejected.name}")  # fmt: skip
        part = TEMPLATES / f".headless_injected_{v}.json.part"
        part.write_text(json.dumps(new, indent=1))
        os.replace(part, target)  # whole or absent, for the processes that check it without the lock
        _changes_log(f"Claude Code {v}: captured itself; the same as {prev.name} but for version strings; "
                     f"src/{target.name} written, calls go on")  # fmt: skip


class NoRoom(Exception):
    """a running call was stopped because the laptop ran short of memory"""


def avail_mb() -> float:
    """reclaimable memory: vm_stat free + inactive + speculative + purgeable pages"""
    import re
    import subprocess

    out = subprocess.run(["vm_stat"], capture_output=True, text=True).stdout
    page = int(re.search(r"page size of (\d+)", out)[1])
    n = {k: int(v) for k, v in re.findall(r"Pages (\w+):\s+(\d+)", out)}
    return sum(n.get(k, 0) for k in ("free", "inactive", "speculative", "purgeable")) * page / 2**20


def room() -> tuple[bool, str]:
    """(True if a new call may start now, the reading), measured at most every 5 s"""
    import subprocess

    if time.time() - _room[0] > 5:
        try:
            q = ["sysctl", "-n", "kern.memorystatus_vm_pressure_level"]
            mem = int(subprocess.run(q, capture_output=True, text=True).stdout)  # 1 normal, 2 warning, 4 critical
            cores = os.cpu_count() or 1
            ps = subprocess.run(["ps", "-A", "-o", "%cpu="], capture_output=True, text=True).stdout
            cpu = sum(float(x) for x in ps.split()) / 100 / cores
            av = avail_mb()
            p = {1: "normal", 2: "warning", 4: "critical"}.get(mem, str(mem))
            w = warn_ok() if mem == 2 else None  # the M1 only (WARN_FILE)
            ok = (mem == 1 or (w is not None and av >= w[0])) and av >= MIN_AVAIL_MB and cpu <= MAX_CPU
            go_on = (mem == 1 or (w is not None and av >= w[1])) and av >= STOP_AVAIL_MB
            _room[:] = [time.time(), ok, f"memory pressure {p}, {av:.0f} MB reclaimable, CPU {cpu:.0%}", go_on]
        except (OSError, ValueError, TypeError, subprocess.SubprocessError) as e:
            _room[:] = [time.time(), False, f"unreadable: {e!r}", False]
    return _room[1], _room[2]


def may_go_on() -> bool:
    room()
    return _room[3]


async def take_slot():
    """An open, locked slot file (close it to give the slot back); waits while all MAX_SLOTS slots are taken or the
    laptop has no room (room())."""
    import fcntl

    SLOTS.mkdir(parents=True, exist_ok=True)
    while True:
        if room()[0]:
            for i in range(MAX_SLOTS):
                f = open(SLOTS / f"slot{i}.lock", "w")
                try:
                    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    return f
                except OSError:
                    f.close()
        await asyncio.sleep(2 + 3 * (os.getpid() % 7) / 7)


def token() -> str:
    from dotenv import dotenv_values

    t = os.environ.get("CLAUDE_CODE_OAUTH_TOKEN") or dotenv_values(REPO / ".env").get("CLAUDE_CODE_OAUTH_TOKEN")
    assert t, "CLAUDE_CODE_OAUTH_TOKEN is not set: run `claude setup-token` once"
    return t


async def call(
    prompt: str, model: str = MODEL, effort: str = EFFORT, system: str = SYSTEM, timeout: float = 900, cache: bool = False
) -> dict:
    """One prompt, one fresh Claude Code process; the record holds everything but the token. cache=True drops
    FIXED_ENV, so cache entries last an hour (and cost twice the input rate to write) instead of five minutes. Either
    way only the system prompt and the whole message are cached, so a long stretch shared by many calls is read back
    only if it is the system prompt."""
    cmd = command(model, effort, system)
    base = {k: os.environ[k] for k in ENV if k in os.environ}
    while True:
        slot = await take_slot()  # machine-wide cap (SLOTS)
        try:
            return await _call(prompt, cmd, base, model, effort, timeout, cache)
        except NoRoom:
            continue  # stopped for memory; wait for room and run it again
        except NeedsCapture as e:
            pending = e
        finally:
            slot.close()
        await ensure_template(pending.version)  # outside the slot: the capture's own call needs one; raises on a change
        return pending.record


async def _call(prompt, cmd, base, model, effort, timeout, cache) -> dict:
    with tempfile.TemporaryDirectory() as cwd, tempfile.TemporaryDirectory() as cfg:  # nothing for it to pick up
        # TZ=UTC: the date Claude Code puts in the model's context ("Today's date is ...") is then the UTC date recorded
        # below (2026-10-18: it had been the laptop's local date, and writers dated documents with it)
        env = {**base, **({} if cache else FIXED_ENV), "TZ": "UTC", "CLAUDE_CODE_OAUTH_TOKEN": token(), "CLAUDE_CONFIG_DIR": cfg}
        t0 = time.time()
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        # the prompt is read from a file, not a pipe (2026-10-17: under load, Claude Code gave up on a 100k-token prompt
        # still being written into the pipe, "Input must be provided either through stdin", and returned nothing)
        with tempfile.TemporaryFile() as fin:  # unnamed: nothing in the working folder for it to find
            fin.write(prompt.encode())
            fin.seek(0)
            p = await asyncio.create_subprocess_exec(
                *cmd, cwd=cwd, env=env, stdin=fin, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            )  # fmt: skip
            job = asyncio.ensure_future(p.communicate())
            while not job.done():
                await asyncio.wait({job}, timeout=5)
                if not job.done() and (not may_go_on() or time.time() - t0 > timeout):
                    p.kill()
                    await job
                    if time.time() - t0 > timeout:
                        raise asyncio.TimeoutError
                    raise NoRoom(_room[2])
            out, err = job.result()
    events = [json.loads(x) for x in out.decode().splitlines() if x.strip().startswith("{")]
    init = next((e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), {})
    res = next((e for e in events if e.get("type") == "result"), {})
    v = init.get("claude_code_version")
    record = {
        "writer": {"command": cmd, "env": sorted(env), "model": model, "effort": effort, "cache": cache},  # variable names, not values
        "claude_code_version": init.get("claude_code_version"),
        # what Claude Code added to this call (src/headless_injected_<version>.json, captured 2026-10-18): the preamble
        # and the environment note after the message, filled with this date and working folder; an API replay sends these
        "injected": {"template": f"src/headless_injected_{init.get('claude_code_version')}.json", "date": today, "cwd": cwd},
        "context": {k: init.get(k) for k in ["model", "tools", "mcp_servers", "plugins", "skills", "apiKeySource"]},
        "seconds": round(time.time() - t0, 1),
        "is_error": res.get("is_error"),
        "usage": res.get("usage"),
        "model_usage": res.get("modelUsage"),
        "notional_cost_usd": res.get("total_cost_usd"),  # Claude Code's estimate at API prices; not billed
        "stderr": err.decode()[-2000:],
        "raw": res.get("result") or "",
    }
    if CHECK_TEMPLATE and v and not (TEMPLATES / f"headless_injected_{v}.json").exists():
        raise NeedsCapture(v, record)  # call() captures it (ensure_template) or raises as before
    return record

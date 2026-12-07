"""A Claude Code version never captured captures itself (src/headless_claude.py ensure_template; 2026-12-07, after an
update to 2.1.339 stopped every page writer until the capture was run by hand): the call goes on only when the new
capture equals the newest earlier one with the version strings masked; any other change, or a failed capture, stops it
as before; several processes at once capture once."""

import asyncio
import json
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

import src.headless_claude as HC

REPO = Path(__file__).resolve().parents[1]


def capture_of(v, block1="You are a Claude agent, built on Anthropic's Claude Agent SDK.", tag="d49"):
    return {
        "claude_code_version": v,
        "system_blocks": [f"x-anthropic-billing-header: cc_version={v}.{tag}; cc_entrypoint=sdk-cli;", block1,
                          "{our system prompt}"],
        "after_user_message": {"role": "system", "content": "# Environment\nToday's date is {date}."},
        "settings": {"max_tokens": 128000, "thinking": {"type": "adaptive"}, "output_config": {"effort": "low"}},
        "note": "metadata carries a per-machine device_id and a session id (not content); other fields: ",
    }  # fmt: skip


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.t = Path(self.tmp.name)
        (self.t / "src").mkdir()
        (self.t / "src" / "headless_injected_2.1.337.json").write_text(json.dumps(capture_of("2.1.337"), indent=1))
        (self.t / "src" / "headless_injected_2.1.293.json").write_text(json.dumps(capture_of("2.1.293", "old"), indent=1))
        self.patches = [mock.patch.object(HC, "TEMPLATES", self.t / "src"), mock.patch.object(HC, "SLOTS", self.t / "slots")]
        for p in self.patches:
            p.start()
        self.calls = []

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def fake(self, result):
        async def capture(v):
            self.calls.append(v)
            if isinstance(result, Exception):
                raise result
            return result

        return capture

    def target(self, v="2.1.339"):
        return self.t / "src" / f"headless_injected_{v}.json"


class MaskedEqual(Base):
    def test_only_version_strings_changed_passes(self):
        new = capture_of("2.1.339", tag="465")
        with mock.patch("sys.stderr"):
            asyncio.run(HC.ensure_template("2.1.339", capture=self.fake(new)))
        self.assertEqual(json.loads(self.target().read_text()), new)
        log = (self.t / "src" / "headless_injected_changes.log").read_text()
        self.assertIn("2.1.339: captured itself", log)
        self.assertIn("headless_injected_2.1.337.json", log)  # compared with the newest earlier, not 2.1.293

    def test_present_file_needs_no_capture(self):
        self.target().write_text("{}")
        asyncio.run(HC.ensure_template("2.1.339", capture=self.fake(RuntimeError("must not run"))))
        self.assertEqual(self.calls, [])

    def test_call_returns_the_record_once_captured(self):
        class Slot:
            def close(self):
                pass

        async def slot():
            return Slot()

        async def needs(*a):
            raise HC.NeedsCapture("2.1.339", {"raw": "page"})

        ensured = []

        async def ensure(v):
            ensured.append(v)

        with mock.patch.object(HC, "take_slot", slot), mock.patch.object(HC, "_call", needs), \
                mock.patch.object(HC, "ensure_template", ensure):  # fmt: skip
            self.assertEqual(asyncio.run(HC.call("p")), {"raw": "page"})
        self.assertEqual(ensured, ["2.1.339"])


class Stops(Base):
    def test_changed_system_block_stops(self):
        new = capture_of("2.1.339", block1="You are a Claude agent. Be brief.", tag="465")
        with mock.patch("sys.stderr"), self.assertRaises(RuntimeError) as e:
            asyncio.run(HC.ensure_template("2.1.339", capture=self.fake(new)))
        self.assertIn("system_blocks[1]", str(e.exception))
        self.assertIn("was never captured; run scripts/capture_injected.py first", str(e.exception))
        self.assertFalse(self.target().exists())
        self.assertTrue((self.t / "src" / "headless_injected_2.1.339.rejected.json").exists())
        # later calls stop at once, without capturing again
        with self.assertRaises(RuntimeError):
            asyncio.run(HC.ensure_template("2.1.339", capture=self.fake(capture_of("2.1.339"))))
        self.assertEqual(self.calls, ["2.1.339"])

    def test_changed_setting_or_new_field_stops(self):
        new = capture_of("2.1.339")
        new["settings"]["max_tokens"] = 64000
        new["extra"] = 1
        with mock.patch("sys.stderr"), self.assertRaises(RuntimeError) as e:
            asyncio.run(HC.ensure_template("2.1.339", capture=self.fake(new)))
        self.assertIn("settings.max_tokens", str(e.exception))
        self.assertIn("extra", str(e.exception))

    def test_failed_capture_stops(self):
        with mock.patch("sys.stderr"), self.assertRaises(RuntimeError) as e:
            asyncio.run(HC.ensure_template("2.1.339", capture=self.fake(OSError("no server"))))
        self.assertIn("the capture failed", str(e.exception))
        self.assertFalse(self.target().exists())
        self.assertFalse((self.t / "src" / "headless_injected_2.1.339.rejected.json").exists())  # tried again next time

    def test_failing_capture_script_stops(self):
        script = self.t / "capture_injected.py"
        script.write_text("raise SystemExit('stand-in failure')\n")
        with mock.patch.object(HC, "CAPTURE_SCRIPT", script), mock.patch("sys.stderr"), \
                self.assertRaises(RuntimeError) as e:  # fmt: skip
            asyncio.run(HC.ensure_template("2.1.339"))
        self.assertIn("exit 1", str(e.exception))
        self.assertFalse(self.target().exists())

    def test_capture_of_another_version_stops(self):
        script = self.t / "capture_injected.py"  # the real script's layout: REPO = parents[1], writes REPO/src
        other = json.dumps(capture_of("2.1.340"))
        script.write_text(textwrap.dedent(f"""
            from pathlib import Path
            REPO = Path(__file__).resolve().parents[1]
            (REPO / "src" / "headless_injected_2.1.340.json").write_text({other!r})
        """))
        with mock.patch.object(HC, "CAPTURE_SCRIPT", script), mock.patch("sys.stderr"), \
                self.assertRaises(RuntimeError) as e:  # fmt: skip
            asyncio.run(HC.ensure_template("2.1.339"))
        self.assertIn("ran Claude Code 2.1.340", str(e.exception))

    def test_no_earlier_capture_stops(self):
        for f in (self.t / "src").glob("*.json"):
            f.unlink()
        with self.assertRaises(RuntimeError):
            asyncio.run(HC.ensure_template("2.1.339", capture=self.fake(capture_of("2.1.339"))))
        self.assertEqual(self.calls, [])


class TwoProcesses(Base):
    def test_two_processes_capture_once(self):
        count = self.t / "captures.txt"
        src, slots, new = str(self.t / "src"), str(self.t / "slots"), json.dumps(capture_of("2.1.339", tag="465"))
        code = textwrap.dedent(f"""
            import asyncio, json, sys
            from pathlib import Path
            sys.path.insert(0, {str(REPO)!r})
            import src.headless_claude as HC
            HC.TEMPLATES, HC.SLOTS = Path({src!r}), Path({slots!r})
            async def capture(v):
                with open({str(count)!r}, "a") as f:
                    f.write(v + "\\n")
                await asyncio.sleep(1.5)
                return json.loads({new!r})
            asyncio.run(HC.ensure_template("2.1.339", capture=capture))
        """)
        ps = [subprocess.Popen([sys.executable, "-c", code], stderr=subprocess.PIPE) for _ in range(2)]
        errs = [p.communicate(timeout=60)[1] for p in ps]
        self.assertEqual([p.returncode for p in ps], [0, 0], errs)
        self.assertEqual(count.read_text().split(), ["2.1.339"])
        self.assertTrue(self.target().exists())


class Masking(unittest.TestCase):
    def test_masks_only_version_strings(self):
        a, b = capture_of("2.1.337"), capture_of("2.1.339", tag="465")
        self.assertEqual(HC.differences(HC.masked(b), HC.masked(a)), [])
        self.assertEqual(HC.differences(b, a), ["claude_code_version", "system_blocks[0]"])
        b["after_user_message"]["content"] += " 2.1.339"
        self.assertEqual(HC.differences(HC.masked(b), HC.masked(a)), ["after_user_message.content"])

    def test_real_captures_differ_only_in_version(self):
        src = REPO / "src"
        a, b = src / "headless_injected_2.1.337.json", src / "headless_injected_2.1.339.json"
        if not (a.exists() and b.exists()):
            self.skipTest("captures not present")
        self.assertEqual(HC.differences(HC.masked(json.loads(b.read_text())), HC.masked(json.loads(a.read_text()))), [])


if __name__ == "__main__":
    unittest.main()

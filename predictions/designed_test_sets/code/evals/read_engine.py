"""Local vLLM server for the opt-in launch reader. A request lends the chain's gpu.lock fd until the engine sleeps."""

import contextlib
import hashlib
import json
import os
from pathlib import Path
import runpy
import signal
import socket
import struct
import subprocess
import sys
import time
import traceback


READ_ENV = ("PLG_JOBS", "PLG_ROOT", "PLG_FAST_ENGINE", "PLG_SMALL_ENGINE", "PLG_KV_CACHE_BYTES")


class SleepingEngine:
    def __init__(self, factory):
        self.factory = factory
        self.engine = None
        self.options = None
        self.awake = False

    def open(self, **options):
        # A wider adapter table can serve a smaller lot. Any other setting change needs a fresh engine.
        capacity = ("max_loras", "max_cpu_loras")
        if self.engine is not None and (
            options.keys() != self.options.keys() or any(
                value != self.options[key] and (key not in capacity or value > self.options[key])
                for key, value in options.items()
            )
        ):
            self.close()
        if self.engine is None:
            self.engine = self.factory(**options, enable_sleep_mode=True)
            self.options = options
            print("read_engine: engine started", flush=True)
        else:
            self.engine.wake_up()
            print("read_engine: engine reused", flush=True)
        self.awake = True
        if options.get("enable_prefix_caching") and not self.engine.reset_prefix_cache():
            raise RuntimeError("vLLM could not reset the prefix cache")
        return self.engine

    def sleep(self):
        if self.awake:
            # read_es uses lot-local LoRA IDs. Evict them before the next lot can reuse an ID.
            engine = self.engine.llm_engine
            for adapter in engine.list_loras():
                if not engine.remove_lora(adapter):
                    raise RuntimeError(f"vLLM could not remove LoRA {adapter}")
            self.engine.sleep(level=1)
            self.awake = False

    def close(self):
        if self.engine is not None:
            self.engine.llm_engine.engine_core.shutdown()
            self.engine = None
            self.awake = False


def request_read(here):
    """Run in the chain's process group. Stop a timed-out server before the chain can retry another reader."""
    lock = Path(os.environ["PLG_READ_GPU_LOCK"])
    if not os.path.samestat(os.fstat(9), lock.stat()):
        raise RuntimeError("read engine did not inherit the expected gpu.lock on fd 9")
    jobs = Path(os.environ["PLG_JOBS"]).resolve()
    first_job = json.loads(jobs.read_text())["jobs"][0]
    units = json.loads((here / first_job["units_file"]).read_text())
    identity = hashlib.sha256(json.dumps([units["model"], sys.executable, str(lock.resolve())]).encode())
    for source in (Path(__file__), here / "read_es_gpu.py", here / "read_es.py"):
        identity.update(source.read_bytes())
    directory = Path(os.environ.get("PLG_READ_ENGINE_DIR", f"/tmp/far1-read-{os.getuid()}"))
    directory.mkdir(mode=0o700, exist_ok=True)
    if directory.is_symlink() or directory.stat().st_uid != os.getuid() or directory.stat().st_mode & 0o077:
        raise RuntimeError("read engine directory must be private to the current user")
    address = directory / (identity.hexdigest()[:20] + ".sock")
    timeout = int(os.environ["PLG_READ_ENGINE_TIMEOUT"])
    if timeout <= 5:
        raise ValueError("persistent read needs more than five seconds for its timeout")
    def interrupted(signum, _frame):
        raise TimeoutError(f"read engine client interrupted by signal {signum}")

    with socket.socket(socket.AF_UNIX) as client:
        try:
            client.connect(str(address))
        except (FileNotFoundError, ConnectionRefusedError):
            address.unlink(missing_ok=True)
            with address.with_suffix(".log").open("ab") as log:
                server = subprocess.Popen([sys.executable, __file__, str(address)],
                                          stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
            deadline = time.monotonic() + 3
            while True:
                try:
                    client.connect(str(address))
                    break
                except (FileNotFoundError, ConnectionRefusedError):
                    if server.poll() is not None or time.monotonic() >= deadline:
                        if server.poll() is None:
                            server.kill()
                        raise RuntimeError(f"read engine did not listen; see {address.with_suffix('.log')}")
                    time.sleep(0.05)
        client.settimeout(timeout - 5)
        peer, _, _ = struct.unpack("3i", client.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
        if os.getpgid(peer) != peer:
            raise RuntimeError("read engine must own its process group")
        env = {key: os.environ[key] for key in READ_ENV if key in os.environ}
        env.update(PLG_JOBS=str(jobs), PLG_ROOT=str(Path(env["PLG_ROOT"]).resolve()))
        request = {"cwd": os.getcwd(), "script": str(here / "read_es_gpu.py"), "env": env}
        previous_handler = signal.signal(signal.SIGTERM, interrupted)
        try:
            socket.send_fds(client, [b"R"], [9])
            client.sendall(json.dumps(request).encode() + b"\n")
            client.shutdown(socket.SHUT_WR)
            with client.makefile("rb") as log:
                for line in log:
                    if line == b"\x00ok\n":
                        return 0
                    if line == b"\x00failed\n":
                        return 1
                    sys.stdout.buffer.write(line)
                    sys.stdout.buffer.flush()
            raise RuntimeError("read engine disconnected before putting the GPU to sleep")
        except BaseException:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(peer, signal.SIGKILL)
            raise
        finally:
            signal.signal(signal.SIGTERM, previous_handler)


def serve(address):
    startup_dir = os.getcwd()
    engine = factory = None
    with socket.socket(socket.AF_UNIX) as listener:
        listener.bind(str(address))
        listener.listen(1)
        listener.settimeout(900)
        try:
            while True:
                try:
                    connection, _ = listener.accept()
                except TimeoutError:
                    return
                with connection:
                    connection.settimeout(5)
                    command, fds, _, _ = socket.recv_fds(connection, 1, 1)
                    if not fds:
                        if command == b"Q":  # the isolated test shuts down its own server before releasing gpu.lock
                            if engine is not None:
                                engine.close()
                            connection.sendall(b"ok")
                            return
                        continue
                    with os.fdopen(fds[0], "wb"), connection.makefile("rw", encoding="utf-8", buffering=1) as log:
                        env = {key: os.environ.pop(key) for key in (*READ_ENV, "PLG_KEEP_ENGINE") if key in os.environ}
                        try:
                            request = json.loads(log.readline())
                            connection.settimeout(None)
                            os.environ.update(request["env"])
                            os.chdir(request["cwd"])
                            import vllm

                            if engine is None:
                                factory = vllm.LLM
                                engine = SleepingEngine(factory)
                            vllm.LLM = engine.open
                            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                                runpy.run_path(request["script"], run_name="__main__")
                                engine.sleep()
                            log.write("\x00ok\n")
                            log.flush()
                        except BaseException:
                            traceback.print_exc(file=log)
                            if engine is not None:
                                engine.close()
                            log.write("\x00failed\n")
                            log.flush()
                        finally:
                            if factory is not None:
                                vllm.LLM = factory
                            for key in READ_ENV:
                                os.environ.pop(key, None)
                            os.environ.update(env)
                            os.chdir(startup_dir)
        finally:
            if engine is not None:
                engine.close()
            address.unlink(missing_ok=True)


if __name__ == "__main__":
    serve(Path(sys.argv[1]))

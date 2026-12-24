# -*- coding: utf-8 -*-
"""Fast-exit CLI tests (task AK / s67 proposal #6).

The CLI exits via ``os._exit`` after closing its SQLite connection and
flushing stdout/stderr. These tests run the real console entry path in a
subprocess against a temp HOME (never the production store) and check that
behaviour is unchanged: exit codes, complete output through pipes/head/files,
committed rows, WAL consistency, and concurrent encodes.
"""
import os
import pathlib
import sqlite3
import subprocess
import sys

ROOT = str(pathlib.Path(__file__).resolve().parents[1])
CLI = [sys.executable, "-m", "memdio.cli.main"]


def _env(home):
    env = dict(os.environ)
    env["HOME"] = str(home)
    env["PYTHONPATH"] = ROOT
    return env


def _db(home):
    return str(pathlib.Path(home) / "memdio" / "index.db")


def _real_stderr(text):
    """Drop the pre-existing runpy RuntimeWarning from ``-m memdio.cli.main``."""
    return "\n".join(
        ln for ln in text.splitlines()
        if "RuntimeWarning" not in ln and "runpy" not in ln
    ).strip()


def _run(home, args, **kwargs):
    return subprocess.run(
        CLI + list(args),
        cwd=ROOT,
        env=_env(home),
        capture_output=True,
        text=True,
        timeout=180,
        **kwargs,
    )


def _seed(home, texts):
    """Create the store via the public StorageManager (in-process)."""
    from memdio.core.storage import StorageManager

    sm = StorageManager(base_path=str(pathlib.Path(home) / "memdio"))
    try:
        ids = [sm.store(t, "ak-fast-exit") for t in texts]
    finally:
        sm.close()
    return ids


def test_encode_fast_exit_success_commits_row_and_wal(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    r = _run(home, ["encode", "fast exit committed row", "-t", "ak"])
    assert r.returncode == 0, r.stderr
    assert r.stdout.startswith("Memory stored with ID: ")
    mem_id = r.stdout.split("Memory stored with ID: ")[1].strip()
    assert len(mem_id) == 36

    conn = sqlite3.connect(_db(home))
    try:
        assert conn.execute("PRAGMA journal_mode").fetchone()[0].lower() == "wal"
        row = conn.execute(
            "SELECT content FROM memories WHERE id = ?", (mem_id,)
        ).fetchone()
        assert row is not None and row[0] == "fast exit committed row"
        assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        # WAL has no un-checkpointed residue that blocks a fresh writer.
        assert conn.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()[0] == 0
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("ROLLBACK")
    finally:
        conn.close()

    # A follow-up CLI command sees the row and exits 0.
    r2 = _run(home, ["decode", mem_id])
    assert r2.returncode == 0
    assert "Content: fast exit committed row" in r2.stdout


def test_fast_exit_error_codes_and_db_still_usable(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    missing = "00000000-0000-0000-0000-000000000000"
    r = _run(home, ["decode", missing])
    assert r.returncode == 1
    assert f"Memory {missing} not found" in r.stdout
    r = _run(home, ["delete", missing])
    assert r.returncode == 1
    assert f"Memory {missing} not found" in r.stdout
    # Bad usage keeps click's exit code 2.
    r = _run(home, ["encode"])
    assert r.returncode == 2
    # DB opened by the failed command is closed/consistent and writable.
    conn = sqlite3.connect(_db(home))
    try:
        assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("ROLLBACK")
    finally:
        conn.close()


def test_output_not_truncated_pipe_head_and_file(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    texts = [f"pipeline note number {i}" for i in range(5)]
    ids = _seed(home, texts)

    # Plain pipe (stdout to cat) carries every line.
    env = _env(home)
    p = subprocess.run(
        f"{sys.executable} -m memdio.cli.main list | cat",
        shell=True,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert p.returncode == 0
    assert "Found 5 memory(s):" in p.stdout
    for mem_id in ids:
        assert mem_id in p.stdout, f"truncated pipe output missing {mem_id}"

    # Pipe into head -n 2: first lines are complete, no error on stderr.
    p = subprocess.run(
        f"{sys.executable} -m memdio.cli.main list | head -n 2",
        shell=True,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    lines = p.stdout.splitlines()
    assert lines[0] == "Found 5 memory(s):"
    assert len(lines) == 2
    assert _real_stderr(p.stderr) == ""

    # Redirect to a file: complete output.
    out_file = tmp_path / "list.out"
    with open(out_file, "w", encoding="utf-8") as fh:
        r = subprocess.run(
            CLI + ["list"],
            cwd=ROOT,
            env=env,
            stdout=fh,
            stderr=subprocess.PIPE,
            text=True,
            timeout=180,
        )
    assert r.returncode == 0 and _real_stderr(r.stderr) == ""
    data = out_file.read_text(encoding="utf-8")
    assert data.startswith("Found 5 memory(s):")
    for mem_id in ids:
        assert mem_id in data, f"truncated file output missing {mem_id}"

    # Encode through a pipe and head -n 1 keeps the full ID line.
    p = subprocess.run(
        f"{sys.executable} -m memdio.cli.main encode 'piped encode' | head -n 1",
        shell=True,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert p.returncode == 0
    assert _real_stderr(p.stderr) == ""
    assert p.stdout.startswith("Memory stored with ID: ")
    assert len(p.stdout.strip().split("ID: ")[1]) == 36


def test_concurrent_cli_encodes_fast_exit(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    procs = [
        subprocess.Popen(
            CLI + ["encode", f"concurrent fast exit note {w}", "-t", "ak-conc"],
            cwd=ROOT,
            env=_env(home),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        for w in range(4)
    ]
    ids = []
    for w, p in enumerate(procs):
        out, err = p.communicate(timeout=300)
        assert p.returncode == 0, (
            f"worker {w} rc={p.returncode}: stdout={out[-500:]!r} "
            f"stderr={_real_stderr(err)[-500:]!r}"
        )
        assert "Memory stored with ID: " in out, (
            f"worker {w} rc={p.returncode}: stdout={out!r} "
            f"stderr={_real_stderr(err)[-500:]!r}"
        )
        ids.append(out.split("Memory stored with ID: ")[1].strip().splitlines()[0])
    assert len(set(ids)) == 4

    conn = sqlite3.connect(_db(home))
    try:
        assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        rows = conn.execute(
            "SELECT id FROM memories WHERE tags = ?", ("ak-conc",)
        ).fetchall()
        assert {r[0] for r in rows} == set(ids)
    finally:
        conn.close()


_STANDALONE_FALSE_SCRIPT = r"""
from memdio.cli.main import app

res = app(args=["list"], standalone_mode=False)
print("RETURNED_SUCCESS", repr(res))
res = app(args=["decode", "00000000-0000-0000-0000-000000000000"], standalone_mode=False)
print("RETURNED_ERROR", repr(res))
print("CALLER_CONTINUED")
"""


def test_standalone_mode_false_returns_to_caller(tmp_path):
    """Programmatic callers must keep normal Typer return/exception semantics."""
    home = tmp_path / "home"
    home.mkdir()
    r = subprocess.run(
        [sys.executable, "-c", _STANDALONE_FALSE_SCRIPT],
        cwd=ROOT,
        env=_env(home),
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert r.returncode == 0, r.stderr
    assert "No memories found" in r.stdout
    assert "RETURNED_SUCCESS None" in r.stdout
    assert "Memory 00000000-0000-0000-0000-000000000000 not found" in r.stdout
    assert "RETURNED_ERROR 1" in r.stdout
    assert "CALLER_CONTINUED" in r.stdout


_STANDALONE_TRUE_SCRIPT = r"""
from memdio.cli import main as cli

calls = []


class _Captured(Exception):
    pass


def _fake_exit(code):
    calls.append(code)
    raise _Captured(code)


cli.os._exit = _fake_exit
for argv in (["list"], ["decode", "00000000-0000-0000-0000-000000000000"]):
    try:
        cli.app(argv)
    except _Captured as exc:
        print("FAST_EXIT_CODE", int(exc.args[0]))
print("CODES", calls)
"""


def test_standalone_mode_true_still_fast_exits_with_code(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    r = subprocess.run(
        [sys.executable, "-c", _STANDALONE_TRUE_SCRIPT],
        cwd=ROOT,
        env=_env(home),
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert r.returncode == 0, r.stderr
    assert "FAST_EXIT_CODE 0" in r.stdout
    assert "FAST_EXIT_CODE 1" in r.stdout
    assert "CODES [0, 1]" in r.stdout


def _check_db_ok(db_path, expected_text):
    conn = sqlite3.connect(db_path)
    try:
        assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        contents = [r[0] for r in conn.execute("SELECT content FROM memories").fetchall()]
        assert expected_text in contents
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("ROLLBACK")
    finally:
        conn.close()


def test_mcp_command_write_exit_db_consistent(tmp_path):
    """Real `memdio mcp` stdio path: write, EOF shutdown, DB intact/writable."""
    import json

    home = tmp_path / "home"
    home.mkdir()
    msgs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                    "clientInfo": {"name": "ak", "version": "1"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
         "params": {"name": "store_memory",
                    "arguments": {"content": "mcp shutdown write ak", "tags": "ak-mcp"}}},
    ]
    import select

    proc = subprocess.Popen(
        CLI + ["mcp"], cwd=ROOT, env=_env(home),
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True,
    )

    def _read_reply(want_id, timeout=120):
        import time

        deadline = time.time() + timeout
        while time.time() < deadline:
            ready, _, _ = select.select([proc.stdout], [], [], 1.0)
            if not ready:
                if proc.poll() is not None:
                    break
                continue
            ln = proc.stdout.readline()
            if not ln:
                break
            try:
                obj = json.loads(ln)
            except ValueError:
                continue
            if obj.get("id") == want_id:
                return obj
        raise AssertionError(f"no reply id={want_id}")

    try:
        proc.stdin.write(json.dumps(msgs[0]) + "\n")
        proc.stdin.flush()
        init_reply = _read_reply(1)
        proc.stdin.write(json.dumps(msgs[1]) + "\n")
        proc.stdin.write(json.dumps(msgs[2]) + "\n")
        proc.stdin.flush()
        call_reply = _read_reply(2)
        proc.stdin.close()
        rc = proc.wait(timeout=120)
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=30)
        err = proc.stderr.read()
    assert rc == 0, err[-500:]
    assert "result" in init_reply
    assert "Memory stored with ID:" in call_reply["result"]["content"][0]["text"]
    _check_db_ok(_db(home), "mcp shutdown write ak")


_NO_FAST_EXIT_SERVERS_SCRIPT = r"""
import asyncio
import os

from memdio.cli import main as cli
import memdio.mcp.server as mcp_srv
import memdio.api.server as api_srv
import uvicorn

calls = []


def _fake_exit(code):
    calls.append(code)
    raise RuntimeError("os._exit called")


cli.os._exit = _fake_exit


async def _fake_mcp():
    mcp_srv._get_storage().store("server shutdown write mcp", "ak-shutdown")


mcp_srv.run_mcp_server = _fake_mcp
try:
    cli.app(["mcp"])
except SystemExit as exc:
    print("MCP_SYSEXIT", exc.code)
print("MCP_EXIT_CALLS", calls)


def _fake_uvicorn_run(app, **kwargs):
    api_srv._get_user_storage("akuser").store("server shutdown write serve", "ak-shutdown")


uvicorn.run = _fake_uvicorn_run
try:
    cli.app(["serve", "--host", "127.0.0.1", "--port", "0"])
except SystemExit as exc:
    print("SERVE_SYSEXIT", exc.code)
print("SERVE_EXIT_CALLS", calls)
"""


def test_mcp_and_serve_keep_normal_teardown_no_fast_exit(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    env = _env(home)
    env["MEMDIO_DATA_ROOT"] = str(tmp_path / "data")
    env["MEMDIO_KEYS_FILE"] = str(tmp_path / "keys.json")
    env["MEMDIO_SERVE_LOCK"] = str(tmp_path / "serve.lock")
    r = subprocess.run(
        [sys.executable, "-c", _NO_FAST_EXIT_SERVERS_SCRIPT],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert r.returncode == 0, r.stderr[-800:]
    assert "MCP_SYSEXIT 0" in r.stdout
    assert "MCP_EXIT_CALLS []" in r.stdout
    assert "SERVE_SYSEXIT 0" in r.stdout
    assert "SERVE_EXIT_CALLS []" in r.stdout
    _check_db_ok(_db(home), "server shutdown write mcp")
    _check_db_ok(str(tmp_path / "data" / "users" / "akuser" / "index.db"),
                 "server shutdown write serve")


def test_serve_command_write_sigterm_exit_db_consistent(tmp_path):
    """Real `memdio serve` path: API write, SIGTERM shutdown, DB intact/writable."""
    import json
    import signal
    import socket
    import time
    import urllib.request

    home = tmp_path / "home"
    home.mkdir()
    env = _env(home)
    env["MEMDIO_DATA_ROOT"] = str(tmp_path / "data")
    env["MEMDIO_KEYS_FILE"] = str(tmp_path / "keys.json")
    env["MEMDIO_SERVE_LOCK"] = str(tmp_path / "serve.lock")
    ck = subprocess.run(
        CLI + ["create-key", "akuser"], cwd=ROOT, env=env,
        capture_output=True, text=True, timeout=60,
    )
    assert ck.returncode == 0, ck.stderr
    key = ck.stdout.split("API key for akuser: ")[1].split()[0]
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    proc = subprocess.Popen(
        CLI + ["serve", "--host", "127.0.0.1", "--port", str(port)],
        cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    try:
        for _ in range(150):
            if proc.poll() is not None:
                break
            try:
                urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/health", timeout=1
                ).read()
                break
            except Exception:
                time.sleep(0.1)
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/memories",
            data=json.dumps(
                {"content": "serve shutdown write ak", "tags": "ak-serve"}
            ).encode(),
            headers={"Content-Type": "application/json",
                     "Authorization": "Bearer " + key},
            method="POST",
        )
        body = json.loads(urllib.request.urlopen(req, timeout=60).read())
        assert body["content"] == "serve shutdown write ak"
    finally:
        proc.send_signal(signal.SIGTERM)
        out, err = proc.communicate(timeout=60)
    # uvicorn re-raises the captured SIGTERM after graceful shutdown.
    assert proc.returncode in (0, -signal.SIGTERM), (proc.returncode, err[-500:])
    assert "Application shutdown complete" in err
    _check_db_ok(
        str(tmp_path / "data" / "users" / "akuser" / "index.db"),
        "serve shutdown write ak",
    )

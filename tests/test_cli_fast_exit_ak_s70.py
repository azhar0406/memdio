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
        assert p.returncode == 0, f"worker {w} rc={p.returncode}: {err[-500:]}"
        assert "Memory stored with ID: " in out, f"worker {w}: {out!r} {err[-500:]!r}"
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

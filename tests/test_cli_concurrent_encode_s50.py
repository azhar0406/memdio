# -*- coding: utf-8 -*-
"""Regression: parallel ``memdio encode`` must not raise "database is locked".

Task s50-DB. Eight concurrent CLI processes store into ONE shared SQLite file
(first-use WAL switch + concurrent writers is the documented failure mode
fixed by 4be66d1). All 8 must exit 0 and none may mention "locked".

The CLI derives its database path from HOME (``~/memdio/index.db``), so each
run gets a private HOME under pytest's tmp_path (kept outside the repo via
``--basetemp``); all 8 processes therefore hit the SAME database file.
"""
import os
import shutil
import subprocess
import sys


def _cli_argv():
    """CLI argv preferring the interpreter's own bin dir (repo/editable install)."""
    bin_dir = os.path.dirname(sys.executable)
    exe = os.path.join(bin_dir, "memdio")
    if os.path.exists(exe):
        return [exe]
    exe = shutil.which("memdio")
    if exe:
        return [exe]
    return [sys.executable, "-m", "memdio.cli.main"]


def test_eight_parallel_cli_encodes_share_one_database(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    env = dict(os.environ)
    env["HOME"] = str(home)
    argv = _cli_argv()

    procs = [
        subprocess.Popen(
            argv + ["encode", f"s50 concurrent probe {i}", "--tags", "s50"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env,
            cwd=str(tmp_path),
        )
        for i in range(8)
    ]

    ids = []
    for i, p in enumerate(procs):
        out, err = p.communicate(timeout=120)
        combined = (out or "") + (err or "")
        assert p.returncode == 0, f"proc {i} rc={p.returncode}: {combined}"
        assert "locked" not in combined.lower(), f"proc {i} reported locked: {combined}"
        assert "Memory stored with ID:" in combined, f"proc {i} no success line: {combined}"
        ids.append(combined.split("Memory stored with ID:")[-1].strip())

    assert len(set(ids)) == 8, f"expected 8 distinct memory ids, got {ids}"
    assert os.path.exists(os.path.join(str(home), "memdio", "index.db"))

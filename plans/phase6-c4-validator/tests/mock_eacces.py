#!/usr/bin/env python3
# EACCES / unreadable-path fixture driver (review s39 req 4): loads the real
# validator module, patches os.lstat so one checked duplicate path raises
# PermissionError (EACCES class, not ENOENT), and propagates the validator's
# exit code. Run with the same argv as the validator; expects exit 2.
import importlib
import importlib.util
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
real = os.lstat


def lstat(path, *a, **k):
    s = str(path)
    if s.endswith("e4-auth-runbook-path-consistency-review.md"):
        raise PermissionError(13, "Permission denied (mock EACCES on duplicate path)")
    return real(path, *a, **k)


spec = importlib.util.spec_from_file_location("c4v", str(HERE.parent / "validator.py"))
os.lstat = lstat
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    rc = mod.main()
except SystemExit as e:
    rc = e.code
sys.exit(rc if isinstance(rc, int) else 0)

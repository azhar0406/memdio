#!/usr/bin/env python3
"""Verify a postfix-MANIFEST.txt produced by run_repeats.py (§7.4).

Each manifest line has the shape (fields separated by two spaces)::

    <sha256>  <size_bytes>  <path>  <host_alias>  <workload>  <role>  <generated_utc>

``role`` is ``rNN`` (one per timing round) or ``summary``. Unknown extra
trailing fields are tolerated with a warning. The verifier re-hashes every
referenced file under ``--root`` (default: the manifest's directory) and
checks size_bytes as well. Paths must be relative and stay inside the root;
absolute paths and ``..`` traversal are rejected at parse time. A duplicate
path with identical content only warns; a conflicting duplicate (same path,
different hash/size) fails. At verify time every path is resolved and must
remain inside the resolved root, so a symlink on any component (intermediate
directory or final file) cannot point outside ``--root``; the outside file is
never read. A final-component symlink is rejected outright.

Exit codes: 0 all verified, 2 hash/size mismatch, missing file or symlink
escape, 3 malformed line, 4 manifest not found or empty.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path, PurePosixPath

FIELD_SEP = "  "
EXPECTED_FIELDS = 7  # sha256, size, path, host, workload, role, generated_utc


def _parse_line(raw: str, lineno: int) -> dict:
    """Parse one manifest line; raise ValueError on malformed input."""
    if raw.strip() == "":
        raise ValueError("empty line")
    fields = raw.split(FIELD_SEP)
    if len(fields) < EXPECTED_FIELDS:
        raise ValueError(f"expected >= {EXPECTED_FIELDS} fields, got {len(fields)}")
    sha, size_s, path = fields[0], fields[1], fields[2]
    host, workload, role, generated = fields[3], fields[4], fields[5], fields[6]
    if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
        raise ValueError(f"bad sha256 field: {sha!r}")
    try:
        size = int(size_s)
        if size < 0:
            raise ValueError
    except ValueError:
        raise ValueError(f"bad size_bytes field: {size_s!r}") from None
    if not path or PurePosixPath(path).is_absolute():
        raise ValueError(f"absolute path not allowed: {path!r}")
    parts = PurePosixPath(path).parts
    if ".." in parts:
        raise ValueError(f"path traversal rejected: {path!r}")
    if not role or not (role == "summary" or
                        (role.startswith("r") and role[1:].isdigit())):
        raise ValueError(f"bad role field: {role!r}")
    extra = fields[7:]
    # Deduplication key: the same file may legitimately be manifested again for
    # a later workload (e.g. postfix-parity-<host>.json per short and long), so
    # a path is only a duplicate when its content hash differs from the first
    # line that referenced it — otherwise the run would be unreproducible.
    return {
        "line": lineno, "sha256": sha, "size_bytes": size, "path": path,
        "host_alias": host, "workload": workload, "role": role,
        "generated_utc": generated, "extra_fields": extra,
    }


def parse_manifest(path: Path) -> tuple[list, list]:
    """Return (entries, warnings). Raises ValueError on malformed lines."""
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = [ln.rstrip("\r") for ln in text.splitlines()]
    entries: list = []
    warnings: list = []
    seen: dict = {}
    for i, raw in enumerate(lines, 1):
        if raw.strip() == "":
            continue  # tolerate trailing blank lines
        try:
            entry = _parse_line(raw, i)
        except ValueError as exc:
            raise ValueError(f"line {i}: {exc}") from None
        prev = seen.get(entry["path"])
        if prev is not None and prev["sha256"] != entry["sha256"]:
            # run_repeats.py re-appends per-workload summary lines for the same
            # path; when the later line disagrees with the file on disk it is a
            # mismatch (exit 2), not a parse failure — keep verifying the rest.
            entry["status"] = "FAIL"
            entry["detail"] = (f"path re-listed with a different sha256 than "
                               f"line {prev['line']}")
            entries.append(entry)
            continue
        if prev is not None and prev["size_bytes"] != entry["size_bytes"]:
            entry["status"] = "FAIL"
            entry["detail"] = (f"path re-listed with a different size_bytes "
                               f"than line {prev['line']}")
            entries.append(entry)
            continue
        if prev is None:
            seen[entry["path"]] = entry
            entries.append(entry)
        elif prev["sha256"] == entry["sha256"]:
            warnings.append(
                f"line {i}: duplicate path {entry['path']!r} (same content as "
                f"line {prev['line']}); verifying once")
        if entry["extra_fields"]:
            warnings.append(
                f"line {i}: ignoring {len(entry['extra_fields'])} unknown extra "
                f"field(s): {FIELD_SEP.join(entry['extra_fields'])!r}")
    return entries, warnings


class PathEscapeError(ValueError):
    """A manifest path resolves outside ``--root`` (e.g. via a symlink)."""


def _resolve_within_root(root: Path, rel_path: str) -> Path:
    """Resolve ``rel_path`` under ``root`` and require it to stay inside.

    Follows every symlink on the way, so an intermediate directory symlink
    (not just a symlinked final component) cannot escape the root. Raises
    :class:`PathEscapeError` *before* the caller touches the file, so the
    outside target is never opened, stat'ed as a file, or hashed.
    """
    root_resolved = root.resolve()
    resolved = (root_resolved / PurePosixPath(rel_path)).resolve()
    if resolved != root_resolved and not resolved.is_relative_to(root_resolved):
        raise PathEscapeError(
            f"path escapes --root via symlink: {rel_path!r} -> {resolved}")
    return resolved


def _hash_and_size(path: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    size = 0
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def verify(entries: list, root: Path) -> tuple[list, int, int]:
    """Check every entry; return (rows, ok_count, fail_count)."""
    rows = []
    n_ok = n_fail = 0
    for e in entries:
        target = root / PurePosixPath(e["path"])
        status = "OK"
        detail = ""
        try:
            # Resolve first: any symlink component leading outside the root is
            # rejected here, before is_file()/open() could touch the target.
            _resolve_within_root(root, e["path"])
            if target.is_symlink() or not target.is_file():
                status, detail = "FAIL", "missing file"
            else:
                actual_sha, actual_size = _hash_and_size(target)
                if actual_sha != e["sha256"]:
                    status, detail = "FAIL", "sha256 mismatch"
                elif actual_size != e["size_bytes"]:
                    status, detail = "FAIL", (
                        f"size mismatch (manifest {e['size_bytes']}, "
                        f"actual {actual_size})")
        except PathEscapeError as exc:
            status, detail = "FAIL", str(exc)
        except OSError as exc:
            status, detail = "FAIL", f"unreadable: {exc}"
        if status == "OK":
            n_ok += 1
        else:
            n_fail += 1
        rows.append({**e, "status": status, "detail": detail})
    return rows, n_ok, n_fail


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Verify a postfix-MANIFEST.txt (re-hash every referenced file).")
    ap.add_argument("--manifest", required=True, type=Path,
                    help="path to postfix-MANIFEST.txt")
    ap.add_argument("--root", type=Path, default=None,
                    help="root directory the manifest paths resolve against "
                         "(default: the manifest's directory)")
    ap.add_argument("--json", type=Path, default=None,
                    help="write a JSON verification report to this path")
    args = ap.parse_args(argv)

    manifest = args.manifest
    if not manifest.is_file():
        print(f"ERROR: manifest not found: {manifest}", file=sys.stderr)
        return 4
    root = args.root if args.root is not None else manifest.resolve().parent
    root = root.resolve()

    try:
        entries, warnings = parse_manifest(manifest)
    except ValueError as exc:
        print(f"MALFORMED: {exc}", file=sys.stderr)
        return 3
    if not entries:
        print("EMPTY: manifest contains no entries")
        return 4
    for w in warnings:
        print(f"WARNING: {w}")

    rows, n_ok, n_fail = verify(entries, root)

    width = max(len(r["path"]) for r in rows)
    for r in rows:
        mark = "OK  " if r["status"] == "OK" else "FAIL"
        line = f"{mark}  {r['path']:{width}}  {r['role']:>7}  {r['sha256'][:12]}…"
        if r["detail"]:
            line += f"  ({r['detail']})"
        print(line)

    print(f"summary: {n_ok} OK, {n_fail} FAIL, "
          f"{n_ok + n_fail} total, root={root}")

    if args.json is not None:
        report = {
            "manifest": str(manifest),
            "root": str(root),
            "total": n_ok + n_fail,
            "ok": n_ok,
            "failed": n_fail,
            "warnings": warnings,
            "all_match": n_fail == 0,
            "files": [
                {k: r[k] for k in ("path", "role", "sha256", "size_bytes",
                                   "status", "detail")}
                for r in rows
            ],
        }
        args.json.write_text(json.dumps(report, indent=2) + "\n",
                             encoding="utf-8")

    return 0 if n_fail == 0 else 2


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""c3_link_gate.py — C3 archive-gate link checker.

Wraps the repo's sanctioned Markdown link parser
(``scripts/check_relative_links.py``) by *importing* it — this module never
re-implements link resolution or discovery, so the two stay in lock-step.

It adds the two C3 archive gates required by the Phase 6 user ruling:

  ``strict``         Exit 0 only when there is no FAIL and no WARN; otherwise
                     nonzero. Used for a fully-green tree.

  ``archive-warn``   Per the user ruling ("keep cited evidence in place;
                     archive the rest; FAIL=0 on live docs; WARN allowed into
                     the archive"): live (non-archive) Markdown must have
                     FAIL=0. Broken links in files classified ``ARCHIVE
                     CANDIDATE`` by the archive manifest, and any path under
                     ``plans/archive/``, are *downgraded* to allowed archive
                     WARNs rather than failures. Exit 0 when live FAIL=0. Native
                     (sanctioned) warnings are attributed by source like FAILs: a
                     native warning in an archived source is an allowed archive WARN;
                     a native warning in a live source is a live WARN. A live WARN
                     alone does not fail ``archive-warn``.


Exit codes
----------
  0   clean for the selected mode
  2   gate failed (FAIL/WARN under ``strict``; live FAIL under ``archive-warn``)
  3   usage error (bad CLI arguments)

Both modes are documented in ``--help``.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Make the sanctioned parser importable no matter where we are invoked from.
_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

import check_relative_links as clr  # noqa: E402  (sanctioned parser, read-only)

# Disposition strings read from the archive manifest.
ARCHIVE_DISPOSITION = "ARCHIVE CANDIDATE"


def default_root() -> str:
    """Return the repository top-level (``git rev-parse --show-toplevel``)."""
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], text=True
        )
        return out.strip()
    except (subprocess.CalledProcessError, OSError):
        return "."


def load_manifest_dispositions(
    manifest_path: Optional[str], root: Path
) -> Dict[str, str]:
    """Map ``repo-relative path -> disposition`` from the archive manifest.

    Returns an empty mapping when the manifest is absent or unreadable so the
    checker still runs (every broken link then counts as a live FAIL).
    """
    dispositions: Dict[str, str] = {}
    if not manifest_path:
        return dispositions
    p = Path(manifest_path)
    if not p.exists():
        return dispositions
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return dispositions
    for row in data.get("rows", []):
        path = row.get("path", "")
        disp = row.get("disposition", "")
        if path:
            dispositions[_manifest_key(path, root)] = disp
    return dispositions


def _manifest_key(path: str, root: Path) -> str:
    """Repo-relative, normalized form of a manifest row path.

    Manifest paths are already repo-relative (e.g. ``plans/x.md``); only treat
    absolute paths as absolute and re-base them against ``root``.
    """
    p = Path(path)
    if p.is_absolute():
        rel = os.path.relpath(str(p.resolve()), str(root.resolve()))
    else:
        rel = path
    return os.path.normpath(rel).replace(os.sep, "/")


def _norm(p: str) -> str:
    return os.path.normpath(p).replace(os.sep, "/")


def rel_of(path: str, root: Path) -> str:
    """Repo-relative, forward-slash form of an absolute or relative path."""
    try:
        p = str(Path(path).resolve())
    except OSError:
        p = path
    try:
        rel = os.path.relpath(p, str(root.resolve()))
    except ValueError:
        rel = p
    return _norm(rel)


def is_archive_source(rel_path: str, dispositions: Dict[str, str]) -> bool:
    """True if a broken link here is an *allowed* archive warning.

    A source is archived when its path lives under ``plans/archive/`` OR the
    manifest classifies it as ``ARCHIVE CANDIDATE``. The archive-path check has
    precedence: once a file is physically in ``plans/archive/`` it is archived
    regardless of what a stale manifest row says.
    """
    parts = rel_path.split("/")
    if len(parts) >= 2 and parts[0] == "plans" and parts[1] == "archive":
        return True
    return dispositions.get(rel_path, "") == ARCHIVE_DISPOSITION


def _finding_rel(finding: clr.Finding, root: Path) -> str:
    return rel_of(finding.path, root)


def gate(
    root: Path, mode: str, manifest_path: Optional[str] = None
) -> Tuple[dict, int]:
    """Run the selected gate. Returns ``(report_dict, exit_code)``.

    Read-only: never moves, renames, or writes anything under ``--root``.
    """
    if mode not in ("strict", "archive-warn"):
        raise ValueError("mode must be 'strict' or 'archive-warn'")

    dispositions = load_manifest_dispositions(manifest_path, root)
    result = clr.check_root(root)  # sanctioned discovery + resolution

    ok = result.ok
    live_fail = 0
    live_warn = 0
    archive_native_warn = 0
    archive_downgraded = 0
    broken_live: List[dict] = []
    broken_archive: List[dict] = []
    live_warn_findings: List[dict] = []
    archive_warn_findings: List[dict] = []

    for f in result.findings:
        rel = _finding_rel(f, root)
        archived = mode == "archive-warn" and is_archive_source(rel, dispositions)
        if f.status == "fail":
            if archived:
                archive_downgraded += 1
                broken_archive.append(
                    {"path": rel, "line": f.line, "target": f.target, "kind": f.kind}
                )
            else:
                live_fail += 1
                broken_live.append(
                    {"path": rel, "line": f.line, "target": f.target, "kind": f.kind}
                )
        elif f.status == "warn":
            # Native WARNs are attributed by source like FAILs: a native warning in an
            # archived source (physical plans/archive/ or manifest ARCHIVE CANDIDATE) is
            # an allowed archive warning; a native warning in a live source is a live WARN.
            if archived:
                archive_native_warn += 1
                archive_warn_findings.append(
                    {"path": rel, "line": f.line, "target": f.target, "kind": f.kind}
                )
            else:
                live_warn += 1
                live_warn_findings.append(
                    {"path": rel, "line": f.line, "target": f.target, "kind": f.kind}
                )

    # ``archive-warn`` downgrades archive FAILs into WARNs and splits native WARNs
    # by source; totals reflect all three (live WARN, downgraded FAIL, native archive WARN).
    if mode == "archive-warn":
        warn_total = live_warn + archive_downgraded + archive_native_warn
        fail_total = live_fail
    else:  # strict: every sanctioned FAIL/WARN counts against us, no downgrades
        warn_total = result.warn
        fail_total = result.fail

    report = {
        "mode": mode,
        "root": str(root),
        "manifest": manifest_path,
        "manifest_rows": len(dispositions),
        "scanned_files": result.scanned_files,
        "total_targets": result.total_targets,
        "ok": ok,
        "warn": warn_total,
        "fail": fail_total,
        "live_fail": live_fail,
        "live_warn": live_warn,
        "archive_downgraded_warn": archive_downgraded,
        "archive_native_warn": archive_native_warn,
        "live_broken": broken_live,
        "live_broken_warnings": live_warn_findings,
        "archive_broken": broken_archive,
        "archive_broken_warnings": archive_warn_findings,
    }

    if mode == "strict":
        exit_code = 2 if (result.fail or result.warn) else 0
    else:  # archive-warn: only a live FAIL fails; live WARN alone does not
        exit_code = 2 if live_fail else 0
    return report, exit_code


class _ArgumentParser(argparse.ArgumentParser):
    """ArgumentParser that exits 3 (not 2) on usage errors."""

    def error(self, message: str) -> None:  # type: ignore[override]
        self.print_usage(sys.stderr)
        self.exit(3, f"{self.prog}: error: {message}\n")


def build_parser() -> _ArgumentParser:
    parser = _ArgumentParser(
        prog="c3_link_gate.py",
        description=(
            "C3 archive-gate link checker. Imports the sanctioned parser "
            "(scripts/check_relative_links.py) and adds two gates."
        ),
        epilog=(
            "Modes:\n"
            "  strict         exit 0 only if no FAIL and no WARN (else 2).\n"
            "  archive-warn   live docs must have FAIL=0 (else 2); broken links "
            "in ARCHIVE CANDIDATE files (per --manifest) or under "
            "plans/archive/ are downgraded to allowed WARNs; native WARNs are "
            "attributed by source (archive WARN vs live WARN). Physical "
            "plans/archive/ path takes precedence over the manifest disposition.\n"
            "Exit codes: 0 clean, 2 gate failed, 3 usage error.\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--root",
        default=None,
        help="Repository root to scan (default: git rev-parse --show-toplevel).",
    )
    parser.add_argument(
        "--mode",
        required=True,
        choices=["strict", "archive-warn"],
        help="'strict' (no FAIL/WARN) or 'archive-warn' (live FAIL=0).",
    )
    parser.add_argument(
        "--manifest",
        default=None,
        help="Archive manifest JSON for 'archive-warn' disposition lookups.",
    )
    parser.add_argument(
        "--json",
        dest="json_out",
        default=None,
        help="Write the full report (counts + broken/downgraded lists) to this path.",
    )
    return parser


def render_human(report: dict) -> str:
    lines = [
        f"Scanned {report['scanned_files']} Markdown files, "
        f"{report['total_targets']} relative link(s).",
        f"OK={report['ok']}  WARN={report['warn']}  FAIL={report['fail']}",
    ]
    if report["mode"] == "archive-warn":
        lines.append(
            "live_fail={} live_warn={} archive_downgraded_warn={} archive_native_warn={}".format(
                report["live_fail"],
                report["live_warn"],
                report["archive_downgraded_warn"],
                report["archive_native_warn"],
            )
        )
    if report["live_broken"]:
        lines.append("LIVE FAIL:")
        for f in report["live_broken"]:
            lines.append(f"  {f['path']}:{f['line']}  {f['kind']}  {f['target']}")
    if report.get("live_broken_warnings"):
        lines.append("LIVE WARN:")
        for f in report["live_broken_warnings"]:
            lines.append(f"  {f['path']}:{f['line']}  {f['kind']}  {f['target']}")
    if report["archive_broken"]:
        lines.append("ARCHIVE (downgraded WARN):")
        for f in report["archive_broken"]:
            lines.append(f"  {f['path']}:{f['line']}  {f['kind']}  {f['target']}")
    if report.get("archive_broken_warnings"):
        lines.append("ARCHIVE (native WARN):")
        for f in report["archive_broken_warnings"]:
            lines.append(f"  {f['path']}:{f['line']}  {f['kind']}  {f['target']}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    root = Path(args.root).resolve() if args.root else Path(default_root()).resolve()
    if not root.is_dir():
        parser.error(f"root is not a directory: {root}")

    report, exit_code = gate(root, args.mode, args.manifest)

    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8"
        )

    print(render_human(report))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())

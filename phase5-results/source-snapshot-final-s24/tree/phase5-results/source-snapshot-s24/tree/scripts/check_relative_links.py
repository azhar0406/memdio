#!/usr/bin/env python3
"""check_relative_links.py — find broken relative links/images in Markdown.

Stdlib only. Walks every ``*.md`` file under ``--root`` (skipping VCS, virtual
env, build and task-internal directories), extracts relative links and image
paths, resolves each against the file's directory and reports targets that do
not exist.

Links into ``docs/history/legacy-plans/`` — the directory Phase 6 will populate
by *moving* files into it — are reported as ``WARN`` rather than ``FAIL``: the
target may legitimately not exist yet.

Exit codes:
    0  clean (no broken links, and no warnings unless ``--strict``)
    2  broken links present, or warnings present under ``--strict``
    3  usage error (bad CLI arguments)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, List, Optional

# Directories skipped entirely while walking.
SKIP_DIRS = {".git", ".venv", ".venv_d2test", "node_modules", "target", ".cao-tasks", "dist"}
# Prefixes (so ``.venv_d2test312`` and similar are covered too).
SKIP_PREFIXES = (".venv",)
# The directory Phase 6 fills by moving files -> warn, not fail.
WARN_DIR_SEGMENTS = ("docs", "history", "legacy-plans")

# External / special-scheme targets we never resolve.
EXTERNAL_RE = re.compile(r"^(?:https?:|mailto:|tel:|javascript:|data:)", re.IGNORECASE)

# Image: ![alt](target)
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
# Inline link, excluding images (negative lookbehind on '!'): [text](target)
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
# Reference-definition block:  [ref]: url "title"
DEF_RE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)")
# Fenced code block opener/closer: ``` or ~~~ (3+).
FENCE_RE = re.compile(r"^\s*(?:`{3,}|~{3,})")
# Inline code span: `code`
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


@dataclass
class Finding:
    """A single relative link/image/definition and its verdict."""

    path: str
    line: int
    target: str
    kind: str  # "link" | "image" | "definition"
    status: str = ""  # "ok" | "warn" | "fail"
    resolved: str = ""


@dataclass
class Result:
    root: str
    scanned_files: int
    total_targets: int
    ok: int
    warn: int
    fail: int
    findings: List[Finding] = field(default_factory=list)

    @property
    def broken(self) -> List[Finding]:
        return [f for f in self.findings if f.status == "fail"]

    @property
    def warnings(self) -> List[Finding]:
        return [f for f in self.findings if f.status == "warn"]

    @property
    def is_clean(self) -> bool:
        return self.fail == 0 and len(self.warnings) == 0


def target_only(raw: str) -> str:
    """Trim angle brackets and a trailing title from a raw link target."""
    raw = raw.strip()
    if raw.startswith("<") and ">" in raw:
        raw = raw[1 : raw.index(">")]
    # Stop at the first whitespace that is outside quotes (title separator).
    in_single = in_double = False
    for i, ch in enumerate(raw):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch.isspace() and not in_single and not in_double:
            raw = raw[:i]
            break
    return raw.strip()


def normalize(target: str) -> str:
    """Strip fragment/query and URL-decode ``%XX`` escapes."""
    target = target.split("#", 1)[0]
    target = target.split("?", 1)[0]
    return re.sub(r"%[0-9A-Fa-f]{2}", lambda m: chr(int(m.group(0)[1:], 16)), target)


def is_external(target: str) -> bool:
    return bool(EXTERNAL_RE.match(target)) or target.startswith("#") or target == ""


def strip_code(text: str) -> List[str]:
    """Return blanked lines for fenced code blocks and inline code spans.

    Line numbers are preserved so findings can point at the right line.
    """
    out: List[str] = []
    in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append("")
            continue
        if in_fence:
            out.append("")
        else:
            out.append(INLINE_CODE_RE.sub(lambda m: " " * (m.end() - m.start()), line))
    return out


def iter_markdown(root: Path) -> Iterable[Path]:
    for md in root.rglob("*.md"):
        if not md.is_file():
            continue
        rel = md.relative_to(root)
        if any(part in SKIP_DIRS or part.startswith(SKIP_PREFIXES) for part in rel.parts[:-1]):
            continue
        yield md


def scan_file(md: Path, root: Path) -> List[Finding]:
    """Scan one file, returning raw (status-less) findings."""
    text = md.read_text(encoding="utf-8", errors="replace")
    findings: List[Finding] = []
    for lineno, line in enumerate(strip_code(text), start=1):
        for match in IMAGE_RE.finditer(line):
            findings.append(
                Finding(path=str(md), line=lineno, target=normalize(target_only(match.group(1))),
                        kind="image")
            )
        for match in LINK_RE.finditer(line):
            findings.append(
                Finding(path=str(md), line=lineno, target=normalize(target_only(match.group(1))),
                        kind="link")
            )
        def_match = DEF_RE.search(line)
        if def_match:
            findings.append(
                Finding(path=str(md), line=lineno, target=normalize(target_only(def_match.group(1))),
                        kind="definition")
            )
    return findings


def resolve(target: str, md: Path, root: Path) -> Path:
    if target.startswith("/"):
        return (root / target.lstrip("/")).resolve()
    return (md.parent / target).resolve()


def is_warn_dir(resolved: Path, root: Path) -> bool:
    try:
        rel = resolved.relative_to(root)
    except ValueError:
        return False
    return tuple(rel.parts[:3]) == WARN_DIR_SEGMENTS


def check_root(root: Path) -> Result:
    result = Result(root=str(root), scanned_files=0, total_targets=0, ok=0, warn=0, fail=0)
    for md in iter_markdown(root):
        result.scanned_files += 1
        for finding in scan_file(md, root):
            if is_external(finding.target):
                continue
            result.total_targets += 1
            resolved = resolve(finding.target, md, root)
            if resolved.exists():
                status = "ok"
            elif is_warn_dir(resolved, root):
                status = "warn"
            else:
                status = "fail"
            finding.status = status
            finding.resolved = str(resolved)
            result.findings.append(finding)
            if status == "ok":
                result.ok += 1
            elif status == "warn":
                result.warn += 1
            else:
                result.fail += 1
    return result


class _ArgumentParser(argparse.ArgumentParser):
    """ArgumentParser that exits 3 (not 2) on usage errors."""

    def error(self, message: str) -> None:  # type: ignore[override] - exit 3 by contract
        self.print_usage(sys.stderr)
        self.exit(3, f"{self.prog}: error: {message}\n")


def build_parser() -> _ArgumentParser:
    parser = _ArgumentParser(
        prog="check_relative_links.py",
        description="Find broken relative links/images in Markdown files.",
    )
    parser.add_argument("--root", default=".", help="Repository root to scan (default: current dir).")
    parser.add_argument("--json", dest="json_out", default=None, help="Write JSON report to this path.")
    parser.add_argument(
        "--strict", action="store_true", help="Treat warnings as failures (exit 2)."
    )
    return parser


def render_human(result: Result) -> str:
    lines = [
        f"Scanned {result.scanned_files} Markdown files, {result.total_targets} relative link(s).",
        f"OK={result.ok}  WARN={result.warn}  FAIL={result.fail}",
    ]
    if result.warnings:
        lines.append("WARN:")
        for f in result.warnings:
            lines.append(f"  {f.path}:{f.line}  {f.kind}  {f.target} -> {f.resolved}")
    if result.broken:
        lines.append("BROKEN:")
        for f in result.broken:
            lines.append(f"  {f.path}:{f.line}  {f.kind}  {f.target} -> {f.resolved}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        root = Path(args.root).resolve()
    except OSError as exc:  # pragma: no cover - defensive
        parser.exit(3, f"{parser.prog}: error: {exc}\n")
    if not root.is_dir():
        parser.error(f"root is not a directory: {root}")

    result = check_root(root)

    if args.json_out:
        report = {
            "root": str(root),
            "scanned_files": result.scanned_files,
            "total_targets": result.total_targets,
            "ok": result.ok,
            "warn": result.warn,
            "fail": result.fail,
            "broken": [{"path": f.path, "line": f.line, "target": f.target, "kind": f.kind}
                       for f in result.broken],
            "warnings": [{"path": f.path, "line": f.line, "target": f.target, "kind": f.kind}
                         for f in result.warnings],
        }
        Path(args.json_out).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(render_human(result))

    if result.broken or (args.strict and result.warnings):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

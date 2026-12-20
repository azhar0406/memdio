#!/usr/bin/env python3
"""Phase 6 C5 fail-closed validator (V1-V7), revision 3.

Exit codes: 0 all selected validators PASS; 1 predicate FAIL; 2 IO/usage/internal error.
Explicit modes: preflight (approved prep + current fs/Git, no manifest) and postmove.
No selected check may PASS by skipping a predicate; missing required input -> exit 2.
"""
from __future__ import annotations
import argparse, datetime as dt, difflib, hashlib, json, os, re, subprocess, sys
from pathlib import Path

VERSION = "3.0.0-s40"
EXIT_PASS, EXIT_FAIL, EXIT_ERROR = 0, 1, 2

class ValidatorError(Exception):
    """Fail-closed: missing/malformed/inaccessible input -> exit 2."""

# "tracker" appears in real prep sec5 (C2-b option-B row, prep line 413); prep section 8
# omits it from the documented vocab - a source-side documentation gap for C6 to close in
# prep itself. The validator accepts the vocabulary the prep actually uses.
SCOPE_VOCAB = frozenset({"review","evidence","analysis","verification","gates",
    "phase-plans","phase-specific","workflows","addenda","work","legacy-roadmap","tracker"})
CHUNK_VOCAB = frozenset({"C1","C2","C3"})
WILDCARD_CHARS = set("*?[]")
BASENAME_RE = re.compile(r"[A-Za-z0-9._ -]+\.md")
SHA256_RE = re.compile(r"[0-9a-f]{64}")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

MANIFEST_LINE_RE = re.compile(
    r'^(?P<src>[A-Za-z0-9._/ -]+\.md)\s+->\s+(?P<dst>[A-Za-z0-9._/ -]+\.md)'
    r'\s{2}chunk=(?P<chunk>\S+)\s+scope=(?P<scope>\S+)\s+'
    r'date=(?P<date>\d{4}-\d{2}-\d{2})\s+sha256=(?P<sha>[0-9a-f]{64})\s+lines=(?P<lines>\d+)$')

def sha256_file(p: Path) -> str:
    try: return hashlib.sha256(p.read_bytes()).hexdigest()
    except FileNotFoundError: raise ValidatorError(f"file not found: {p}")
    except OSError as e: raise ValidatorError(f"cannot read {p}: {e}")

def line_count(p: Path) -> int:
    try: return len(p.read_bytes().splitlines())
    except FileNotFoundError: raise ValidatorError(f"file not found: {p}")
    except OSError as e: raise ValidatorError(f"cannot read {p}: {e}")

def read_text(p: Path) -> str:
    try: return p.read_text(encoding="utf-8")
    except FileNotFoundError: raise ValidatorError(f"file not found: {p}")
    except OSError as e: raise ValidatorError(f"cannot read {p}: {e}")

def basename(p: str) -> str: return p.rsplit("/", 1)[-1]

def require_path(p, label):
    if p is None: raise ValidatorError(f"{label}: path is required")
    if not p.exists(): raise ValidatorError(f"{label}: file not found: {p}")
    if not p.is_file(): raise ValidatorError(f"{label}: not a file: {p}")
    try: p.read_bytes()
    except OSError as e: raise ValidatorError(f"{label}: cannot read {p}: {e}")

def require_dir(p, label):
    if p is None: raise ValidatorError(f"{label}: root is required")
    if not p.exists() or not p.is_dir(): raise ValidatorError(f"{label}: not a directory: {p}")

def git_run(root: Path, args: list[str]) -> bytes:
    try:
        r = subprocess.run(["git"] + args, cwd=str(root), capture_output=True, check=True)
        return r.stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise ValidatorError(f"git {' '.join(args)} failed: {e}")

def git_status_v2(root: Path) -> list[tuple[str, str, str]]:
    """Return list of (kind, path, orig_or_empty) from porcelain v2 -z (NUL-safe)."""
    raw = git_run(root, ["status", "--porcelain=v2", "-z"])
    entries = raw.split(b"\x00")
    out = []
    i = 0
    while i < len(entries):
        e = entries[i]
        i += 1
        if not e: continue
        s = e.decode("utf-8", errors="replace")
        parts = s.split(" ")
        m1 = re.match(r"^1 (\S{2}) (\S+) (\d{6}) (\d{6}) (\d{6}) ([0-9a-f]{40}) ([0-9a-f]{40}) (.+)$", s)
        m2 = re.match(r"^2 (\S{2}) (\S+) (\d{6}) (\d{6}) (\d{6}) ([0-9a-f]{40}) ([0-9a-f]{40}) R(\d{3}) (.+)$", s)
        mu = re.match(r"^u (\S{2}) (\S+) (\d{6}) (\d{6}) (\d{6}) ([0-9a-f]{40}) ([0-9a-f]{40}) ([0-9a-f]{40}) (\S+) (\S+) (\S+) (.+)$", s)
        if m1:
            out.append(("1", m1.group(8), ""))
        elif m2:
            orig = entries[i].decode("utf-8", errors="replace") if i < len(entries) else ""
            i += 1
            out.append(("2", m2.group(9), orig))
        elif mu:
            out.append(("u", mu.group(12), ""))
        elif parts[0] in ("u",):
            out.append(("u", " ".join(parts[11:]) if len(parts) > 11 else "", ""))
        elif parts[0] == "?":
            out.append(("?", s[2:], ""))
    return out

# ── Prep section-aware parsers ───────────────────────────────────────────────
def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]

def _section_tables(text: str):
    tables = {}; sec = None; cur = None
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"^##\s+(\d+)\.", line)
        if m:
            sec = int(m.group(1)); cur = None; continue
        if line.startswith("|") and sec is not None:
            if re.match(r"^\|[\s\-:|]+\|$", line):
                continue
            cells = _cells(line)
            if cur is None:
                cur = []
                tables.setdefault(sec, []).append(cur)
            cur.append(cells)
        else:
            cur = None
    return tables

def _find_table(tables, sec, pred):
    for t in tables.get(sec, []):
        if t and pred(t[0]):
            return t
    raise ValidatorError(f"prep section {sec}: required table not found")

def _check_row_common(src, dst, scope, lines, sha, lineno, ctx):
    for c in WILDCARD_CHARS:
        if c in src or c in dst:
            raise ValidatorError(f"{ctx} line {lineno}: wildcard char {c!r}")
    if not BASENAME_RE.fullmatch(basename(src)):
        raise ValidatorError(f"{ctx} line {lineno}: illegal basename {src}")
    if basename(src) != basename(dst):
        raise ValidatorError(f"{ctx} line {lineno}: basename mismatch {src} -> {dst}")
    if scope not in SCOPE_VOCAB:
        raise ValidatorError(f"{ctx} line {lineno}: invalid scope {scope!r}")
    if not SHA256_RE.fullmatch(sha):
        raise ValidatorError(f"{ctx} line {lineno}: bad sha256")

def parse_frozen_c3(path: Path) -> list[dict]:
    t = _section_tables(read_text(path))
    tbl = _find_table(t, 2, lambda h: len(h) >= 7 and h[0] == "#")
    rows, ids, seen = [], set(), set()
    for cells in tbl[1:]:
        if len(cells) < 7 or not re.match(r"^\d+$", cells[0]): continue
        num = int(cells[0])
        if num in ids: raise ValidatorError(f"sec2 duplicate id {num}")
        ids.add(num)
        am = re.match(r"^`([^`]+)`\s+→\s+`([^`]+)`$", cells[1])
        if not am: raise ValidatorError(f"sec2 bad source→destination: {cells[1][:60]}")
        src, dst = am.group(1), am.group(2)
        scope = cells[2].strip("`")
        tracked = cells[3]; dirty = cells[4]
        if tracked not in ("yes", "no"): raise ValidatorError(f"sec2 bad tracked {tracked!r}")
        if dirty not in ("—", "??", "M", "?"): raise ValidatorError(f"sec2 bad dirty {dirty!r}")
        try: lines = int(cells[5])
        except ValueError: raise ValidatorError(f"sec2 bad lines {cells[5]!r}")
        sha = cells[6].strip("`")
        _check_row_common(src, dst, scope, lines, sha, num, "sec2")
        if (src, dst) in seen: raise ValidatorError(f"sec2 duplicate row {src} -> {dst}")
        seen.add((src, dst))
        rows.append({"num": num, "src": src, "dst": dst, "scope": scope,
                     "tracked": tracked, "dirty": dirty, "lines": lines, "sha256": sha})
    if not rows: raise ValidatorError("sec2: no frozen rows parsed")
    if [r["num"] for r in rows] != list(range(1, len(rows)+1)):
        raise ValidatorError("sec2: frozen row IDs not contiguous 1..N")
    return rows

def parse_protected(path: Path) -> list[str]:
    t = _section_tables(read_text(path))
    tbl = _find_table(t, 3, lambda h: len(h) >= 4 and h[0].startswith("#") and "protected" in h[1].lower())
    out, seen = [], set()
    for cells in tbl[1:]:
        if len(cells) < 4 or not re.match(r"^\d+$", cells[0]): continue
        p = cells[1].strip("`")
        if not p.endswith(".md") or not p.startswith("plans/"):
            raise ValidatorError(f"sec3: bad protected path {p!r}")
        if p in seen: raise ValidatorError(f"sec3 duplicate protected path {p}")
        seen.add(p); out.append(p)
    if not out: raise ValidatorError("sec3: no protected rows parsed")
    return out

def _parse_move_table(tables, sec: int, header_needle: str) -> list[dict]:
    tbl = _find_table(tables, sec, lambda h: len(h) >= 5 and header_needle in h[0].lower())
    rows, seen = [], set()
    for cells in tbl[1:]:
        if len(cells) < 5: continue
        am = re.match(r"^`([^`]+)`\s+→\s+`([^`]+)`$", cells[0])
        if not am:
            if cells[0] and not cells[0].startswith("source"):
                raise ValidatorError(f"sec{sec}: bad source→destination row {cells[0][:60]}")
            continue
        src, dst = am.group(1), am.group(2)
        chunk = cells[1].strip("`"); scope = cells[2].strip("`")
        try: lines = int(cells[3])
        except ValueError: raise ValidatorError(f"sec{sec}: bad lines {cells[3]!r}")
        sha = cells[4].strip("`")
        _check_row_common(src, dst, scope, lines, sha, len(rows)+1, f"sec{sec}")
        if chunk not in CHUNK_VOCAB: raise ValidatorError(f"sec{sec}: bad chunk {chunk!r}")
        if (src, dst) in seen: raise ValidatorError(f"sec{sec}: duplicate row")
        seen.add((src, dst))
        rows.append({"src": src, "dst": dst, "chunk": chunk, "scope": scope,
                     "lines": lines, "sha256": sha})
    return rows

def parse_c1_rows(path: Path) -> list[dict]:
    t = _section_tables(read_text(path))
    try:
        rows = _parse_move_table(t, 4, "source → destination (owner c1)")
    except ValidatorError as e:
        # Only an absent section is benign; a present-but-malformed C1 table stays fail-closed.
        if "required table not found" in str(e):
            return []
        raise
    return rows

def parse_c2_rows(path: Path) -> list[dict]:
    t = _section_tables(read_text(path))
    try:
        rows = _parse_move_table(t, 5, "source → destination (owner c2")
    except ValidatorError as e:
        if "required table not found" in str(e):
            return []
        raise
    return rows

def parse_rewrite_rows(path: Path) -> list[dict]:
    """Parse ONLY prep sec 7 rewrite table (section-aware). 7 cols."""
    t = _section_tables(read_text(path))
    tbl = _find_table(t, 7, lambda h: len(h) >= 7 and h[0] == "#" and h[1].lower() == "class")
    rows, seen_nums, seen_ids = [], set(), set()
    for cells in tbl[1:]:
        if len(cells) < 7 or not re.match(r"^\d+$", cells[0]): continue
        num = int(cells[0])
        if num in seen_nums: raise ValidatorError(f"sec7 duplicate row #{num}")
        seen_nums.add(num)
        cls = cells[1]
        if cls not in ("R1","R2","R3","R4"): raise ValidatorError(f"sec7 bad class {cls!r}")
        fm = re.match(r"^`([^`]+)`$", cells[2])
        if not fm: raise ValidatorError(f"sec7 bad file {cells[2][:60]}")
        file_ = fm.group(1)
        try: line = int(cells[3])
        except ValueError: raise ValidatorError(f"sec7 bad line {cells[3]!r}")
        kind = cells[4]
        if kind not in ("link","image","definition"): raise ValidatorError(f"sec7 bad kind {kind!r}")
        om = re.match(r"^`([^`]+)`\s+→\s+`([^`]+)`$", cells[5])
        if not om: raise ValidatorError(f"sec7 bad old→new {cells[5][:60]}")
        old, new = om.group(1), om.group(2)
        owner = cells[6]
        if not owner: raise ValidatorError(f"sec7 missing owner")
        owner_open = False
        if owner == "C3 or C4 (assignment open)":
            # Documented open-assignment state (real prep row 68): preserved verbatim.
            owner_open = True
        elif owner not in ("C1","C2","C3","C4","C6"):
            raise ValidatorError(f"sec7 bad owner {owner!r}")
        rows.append({"num": num, "class": cls, "file": file_, "line": line,
                     "kind": kind, "old": old, "new": new, "owner": owner,
                     "owner_open": owner_open})
    if not rows: raise ValidatorError("sec7: no rewrite rows parsed")
    if sorted(r["num"] for r in rows) != list(range(1, len(rows)+1)):
        raise ValidatorError("sec7: rewrite row numbers not contiguous 1..N")
    return rows

# ── Manifest / execution log / checker report parsers ───────────────────────
def parse_manifest(path: Path) -> list[dict]:
    text = read_text(path); rows = []; seen = set()
    for ln, line in enumerate(text.splitlines(), 1):
        if not line.strip(): raise ValidatorError(f"manifest line {ln}: blank line not allowed")
        m = MANIFEST_LINE_RE.match(line)
        if not m: raise ValidatorError(f"manifest line {ln}: bad grammar: {line[:80]}")
        d = m.groupdict(); src, dst = d["src"], d["dst"]
        for c in WILDCARD_CHARS:
            if c in src or c in dst: raise ValidatorError(f"manifest line {ln}: wildcard {c!r}")
        if basename(src) != basename(dst): raise ValidatorError(f"manifest line {ln}: basename mismatch")
        if d["scope"] not in SCOPE_VOCAB: raise ValidatorError(f"manifest line {ln}: invalid scope")
        if d["chunk"] not in CHUNK_VOCAB: raise ValidatorError(f"manifest line {ln}: invalid chunk")
        key = (src, dst)
        if key in seen: raise ValidatorError(f"manifest line {ln}: duplicate row {key}")
        seen.add(key)
        rows.append({"src": src, "dst": dst, "chunk": d["chunk"], "scope": d["scope"],
                     "date": d["date"], "sha256": d["sha"], "lines": int(d["lines"])})
    if not rows: raise ValidatorError("manifest is empty")
    return rows

EXEC_TRACKING = {"tracked", "untracked"}
EXEC_OPERATION = {"git mv", "mv"}
EXEC_STATE = {"moved"}
TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")

def parse_exec_log(path: Path) -> list[dict]:
    text = read_text(path); rows = []; seen_pair = set()
    for ln, line in enumerate(text.splitlines(), 1):
        if not line.strip(): raise ValidatorError(f"exec log line {ln}: blank line not allowed")
        parts = line.split("\t")
        if len(parts) != 6:
            raise ValidatorError(f"exec log line {ln}: expected 6 TAB fields, got {len(parts)}")
        src, dst, tracking, op, ts, state = parts
        if not src or not dst: raise ValidatorError(f"exec log line {ln}: empty path")
        if tracking not in EXEC_TRACKING: raise ValidatorError(f"exec log line {ln}: bad tracking {tracking!r}")
        if op not in EXEC_OPERATION: raise ValidatorError(f"exec log line {ln}: bad operation {op!r}")
        if not TS_RE.match(ts): raise ValidatorError(f"exec log line {ln}: bad timestamp {ts!r}")
        if state not in EXEC_STATE: raise ValidatorError(f"exec log line {ln}: bad resulting state {state!r}")
        if (src, dst) in seen_pair: raise ValidatorError(f"exec log line {ln}: duplicate operation")
        seen_pair.add((src, dst))
        rows.append({"src": src, "dst": dst, "tracking": tracking, "operation": op,
                     "timestamp": ts, "resulting_state": state})
    if not rows: raise ValidatorError("exec log is empty")
    return rows

# ── Checker JSON/human schema + identity resolution (pinned checker) ────────
KIND_VOCAB = {"link", "image", "definition"}

def _normalize(target: str) -> str:
    target = target.split("#", 1)[0].split("?", 1)[0]
    return re.sub(r"%[0-9A-Fa-f]{2}", lambda m: chr(int(m.group(0)[1:], 16)), target)

def _resolve_checker(target: str, entry_path: str, root: str) -> str:
    t = _normalize(target)
    if t.startswith("/"):
        return str((Path(root) / t.lstrip("/")).resolve())
    return str((Path(entry_path).parent / t).resolve())

def parse_checker_json(path: Path) -> dict:
    text = read_text(path)
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValidatorError(f"cannot parse JSON: {e}")
    if not isinstance(data, dict):
        raise ValidatorError("checker JSON root is not an object")
    for k in ("root", "scanned_files", "total_targets", "ok", "warn", "fail", "broken", "warnings"):
        if k not in data:
            raise ValidatorError(f"checker JSON missing required key {k!r}")
    if not isinstance(data["root"], str) or not data["root"]:
        raise ValidatorError("checker JSON 'root' must be a non-empty string")
    for k in ("scanned_files", "total_targets", "ok", "warn", "fail"):
        if isinstance(data[k], bool) or not isinstance(data[k], int) or data[k] < 0:
            raise ValidatorError(f"checker JSON {k!r} must be a non-negative integer")
    for k in ("broken", "warnings"):
        if not isinstance(data[k], list):
            raise ValidatorError(f"checker JSON {k!r} must be a list")
        for i, f in enumerate(data[k]):
            if not isinstance(f, dict):
                raise ValidatorError(f"checker JSON {k}[{i}] is not an object")
            for fld in ("path", "line", "target", "kind"):
                if fld not in f:
                    raise ValidatorError(f"checker JSON {k}[{i}] missing {fld!r}")
            if not isinstance(f["path"], str) or not isinstance(f["target"], str):
                raise ValidatorError(f"checker JSON {k}[{i}] path/target must be strings")
            if isinstance(f["line"], bool) or not isinstance(f["line"], int):
                raise ValidatorError(f"checker JSON {k}[{i}].line must be an integer")
            if f["kind"] not in KIND_VOCAB:
                raise ValidatorError(f"checker JSON {k}[{i}].kind invalid: {f['kind']!r}")
    if data["fail"] != len(data["broken"]):
        raise ValidatorError(f"checker JSON fail counter ({data['fail']}) != len(broken) ({len(data['broken'])})")
    if data["warn"] != len(data["warnings"]):
        raise ValidatorError(f"checker JSON warn counter ({data['warn']}) != len(warnings) ({len(data['warnings'])})")
    if data["ok"] + data["warn"] + data["fail"] != data["total_targets"]:
        raise ValidatorError("checker JSON ok+warn+fail != total_targets")
    return data

FINDING_LINE_RE = re.compile(
    r"^\s+(?P<path>.+):(?P<line>\d+)\s{2}(?P<kind>link|image|definition)\s{2}"
    r"(?P<target>.*?)\s+->\s+(?P<resolved>.+)$")
HEAD_RE = re.compile(r"^Scanned (\d+) Markdown files, (\d+) relative link\(s\)\.$")
COUNT_RE = re.compile(r"^OK=(\d+)\s+WARN=(\d+)\s+FAIL=(\d+)$")

def parse_checker_human(path: Path) -> dict:
    lines = read_text(path).splitlines()
    if len(lines) < 2:
        raise ValidatorError("checker human output too short")
    hm = HEAD_RE.match(lines[0]); cm = COUNT_RE.match(lines[1])
    if not hm: raise ValidatorError("checker human: bad Scanned header")
    if not cm: raise ValidatorError("checker human: bad OK/WARN/FAIL line")
    out = {"scanned_files": int(hm.group(1)), "total_targets": int(hm.group(2)),
           "ok": int(cm.group(1)), "warn": int(cm.group(2)), "fail": int(cm.group(3)),
           "findings": []}
    section = None
    for line in lines[2:]:
        if line == "WARN:": section = "warn"; continue
        if line == "BROKEN:": section = "fail"; continue
        if not line.strip(): continue
        fm = FINDING_LINE_RE.match(line)
        if not fm: raise ValidatorError(f"checker human: bad finding line: {line[:80]}")
        if section is None: raise ValidatorError("checker human: finding before section header")
        out["findings"].append({"path": fm.group("path"), "line": int(fm.group("line")),
                                "kind": fm.group("kind"), "target": fm.group("target"),
                                "resolved": fm.group("resolved"), "status": section})
    return out

def checker_identities(data: dict, human: dict | None = None) -> dict:
    """Return {'fail': set, 'warn': set} of full identities (path,line,kind,target,resolved).
    Validates human vs JSON when human supplied."""
    if human is not None:
        for k in ("scanned_files", "total_targets", "ok", "warn", "fail"):
            if human[k] != data[k]:
                raise ValidatorError(f"checker human/JSON counter mismatch on {k}: {human[k]} != {data[k]}")
    fail_set, warn_set = set(), set()
    for f in data["broken"]:
        resolved = _resolve_checker(f["target"], f["path"], data["root"])
        if "resolved" in f and f["resolved"] != resolved:
            raise ValidatorError(f"checker JSON broken resolved mismatch for {f['path']}:{f['line']}")
        fail_set.add((f["path"], f["line"], f["kind"], f["target"], resolved))
    for f in data["warnings"]:
        resolved = _resolve_checker(f["target"], f["path"], data["root"])
        if "resolved" in f and f["resolved"] != resolved:
            raise ValidatorError(f"checker JSON warnings resolved mismatch for {f['path']}:{f['line']}")
        warn_set.add((f["path"], f["line"], f["kind"], f["target"], resolved))
    if human is not None:
        h_fail = set((f["path"], f["line"], f["kind"], f["target"], f["resolved"])
                     for f in human["findings"] if f["status"] == "fail")
        h_warn = set((f["path"], f["line"], f["kind"], f["target"], f["resolved"])
                     for f in human["findings"] if f["status"] == "warn")
        if h_fail != fail_set:
            raise ValidatorError("checker human/JSON broken identity mismatch")
        if h_warn != warn_set:
            raise ValidatorError("checker human/JSON warning identity mismatch")
    return {"fail": fail_set, "warn": warn_set}

# ── Checker-semantics link extraction ───────────────────────────────────────
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
DEF_RE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)")
FENCE_RE = re.compile(r"^\s*(?:`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")

def _strip_code(text: str) -> list[str]:
    out = []; in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence; out.append(""); continue
        out.append("" if in_fence else INLINE_CODE_RE.sub(lambda m: " " * (m.end()-m.start()), line))
    return out

def _clean_target(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("<") and ">" in raw:
        raw = raw[1:raw.index(">")]
    return _normalize(raw.strip())

def extract_links(path: Path) -> list[tuple[int, str, str]]:
    text = read_text(path); res = []
    for i, line in enumerate(_strip_code(text), 1):
        for m in IMAGE_RE.finditer(line):
            res.append((i, "image", _clean_target(m.group(1))))
        for m in LINK_RE.finditer(line):
            res.append((i, "link", _clean_target(m.group(1))))
        m = DEF_RE.match(line)
        if m:
            res.append((i, "definition", _clean_target(m.group(1))))
    return res

def link_resolves(file_path: Path, target: str) -> bool:
    if not target or target.startswith(("http://","https://","mailto:","tel:","javascript:","data:")):
        return True
    base = Path("/") if target.startswith("/") else file_path.parent
    return (base / target.lstrip("/")).resolve().exists()

def parse_list_file(path: Path) -> list[str]:
    out = []
    for line in read_text(path).splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            out.append(s)
    if not out:
        raise ValidatorError(f"list file is empty: {path}")
    return out

# ── V1 preflight (audit sec 1 phase A): approved prep + current fs/Git ─────
def _git_is_tracked(root: Path, rel: str) -> bool:
    r = subprocess.run(["git","ls-files","--error-unmatch","--",rel],
                       cwd=str(root), capture_output=True)
    return r.returncode == 0

def parse_c2_decisions(path: Path) -> dict:
    require_path(path, "C2 decisions")
    try: d = json.loads(read_text(path))
    except json.JSONDecodeError as e: raise ValidatorError(f"C2 decisions: bad JSON: {e}")
    if not isinstance(d, dict): raise ValidatorError("C2 decisions must be an object")
    for k in ("C2-a","C2-b","C2-c"):
        if k not in d or not isinstance(d[k], str) or not d[k].strip():
            raise ValidatorError(f"C2 decisions missing {k}")
    if d["C2-b"] not in ("A","B"): raise ValidatorError("C2-b must be A or B")
    if d["C2-a"] not in ("A","B"): raise ValidatorError("C2-a must be A or B")
    return d

def v1_preflight(prep_path, root, expected_date, c2_decisions_path):
    msgs = []; failures = []
    require_path(prep_path, "V1 prep"); require_dir(root, "V1 root")
    if expected_date is None: raise ValidatorError("V1: expected execution date is required")
    if not DATE_RE.match(expected_date): raise ValidatorError(f"V1: bad expected date {expected_date!r}")
    try: dt.date.fromisoformat(expected_date)
    except ValueError: raise ValidatorError(f"V1: invalid expected date {expected_date!r}")
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    if expected_date != today:
        failures.append(f"V1 FAIL: expected execution date {expected_date} != current UTC execution day {today}")
    if c2_decisions_path is None: raise ValidatorError("V1: C2 decisions path is required")
    c2 = parse_c2_decisions(c2_decisions_path)
    c3 = parse_frozen_c3(prep_path); c1 = parse_c1_rows(prep_path); c2rows = parse_c2_rows(prep_path)
    protected = parse_protected(prep_path); parse_rewrite_rows(prep_path)
    moves = [dict(r, chunk="C3") for r in c3]
    moves += [dict(r, tracked="yes") for r in c1]
    if c2["C2-b"] == "B":
        moves += [dict(r, tracked="yes") for r in c2rows]
    chunks = set(r["chunk"] for r in moves)
    if "C3" not in chunks:
        failures.append("V1 FAIL: applicable C3 rows missing")
    srcs, dsts = {}, {}
    for r in moves:
        if r["src"] in srcs: failures.append(f"V1 FAIL: duplicate source {r['src']}")
        if r["dst"] in dsts: failures.append(f"V1 FAIL: duplicate destination {r['dst']}")
        srcs[r["src"]] = r; dsts[r["dst"]] = r
    pset = set(protected)
    for r in moves:
        if r["src"] in pset or r["dst"] in pset:
            failures.append(f"V1 FAIL: move overlaps protected path: {r['src']}")
    for p in protected:
        if not (root / p).exists(): failures.append(f"V1 FAIL: protected path missing: {p}")
    for r in moves:
        sp, dp = root / r["src"], root / r["dst"]
        if not sp.exists():
            failures.append(f"V1 FAIL: source missing: {r['src']}"); continue
        if dp.exists(): failures.append(f"V1 FAIL: destination collision: {r['dst']}")
        try: h, lc = sha256_file(sp), line_count(sp)
        except ValidatorError as e:
            failures.append(f"V1 FAIL: unreadable source {r['src']}: {e}"); continue
        if h != r["sha256"]: failures.append(f"V1 FAIL: hash mismatch {r['src']}")
        if lc != r["lines"]: failures.append(f"V1 FAIL: line count mismatch {r['src']} ({lc}!={r['lines']})")
        want = (r.get("tracked") == "yes")
        if _git_is_tracked(root, r["src"]) != want:
            failures.append(f"V1 FAIL: tracking state mismatch {r['src']} (expected tracked={want})")
    plans_dir = root / "plans"
    if plans_dir.is_dir():
        cur = set(p.name for p in plans_dir.glob("*.md"))
        want = set(basename(p) for p in protected) | set(basename(r["src"]) for r in c3)
        if cur - want: failures.append(f"V1 FAIL: top-level partition extra: {sorted(cur-want)[:5]}")
        if want - cur: failures.append(f"V1 FAIL: top-level partition missing: {sorted(want-cur)[:5]}")
    else:
        failures.append("V1 FAIL: plans/ directory missing")
    if failures:
        msgs.append(f"V1 FAIL: {len(failures)} preflight stop conditions")
        msgs += ["  " + f for f in failures[:12]]
        return False, msgs
    msgs.append(f"V1 PASS (preflight): {len(moves)} moves, {len(protected)} protected verified")
    return True, msgs

def v1_postmove_manifest(manifest_path, prep_path, expected_date, c2_decisions_path):
    msgs = []
    require_path(manifest_path, "V1 manifest"); require_path(prep_path, "V1 prep")
    if expected_date is None: raise ValidatorError("V1: expected execution date is required")
    if c2_decisions_path is None: raise ValidatorError("V1: C2 decisions path is required")
    c2 = parse_c2_decisions(c2_decisions_path)
    man = parse_manifest(manifest_path)
    c3 = parse_frozen_c3(prep_path); c1 = parse_c1_rows(prep_path)
    expected = [dict(r, chunk="C3") for r in c3] + [dict(r, chunk="C1") for r in c1]
    if c2["C2-b"] == "B":
        expected += [dict(r, chunk="C2") for r in parse_c2_rows(prep_path)]
    dates = set(r["date"] for r in man)
    if len(dates) > 1:
        return False, [f"V1 FAIL: multiple manifest dates: {sorted(dates)}"]
    if next(iter(dates)) != expected_date:
        return False, [f"V1 FAIL: manifest date {next(iter(dates))} != expected date {expected_date}"]
    man_set = set((r["src"], r["dst"], r["chunk"], r["scope"], r["sha256"], r["lines"]) for r in man)
    exp_set = set((r["src"], r["dst"], r["chunk"], r["scope"], r["sha256"], r["lines"]) for r in expected)
    omitted, extra = exp_set - man_set, man_set - exp_set
    if omitted or extra:
        msgs.append(f"V1 FAIL: {len(omitted)} omitted, {len(extra)} extra vs approved prep")
        for o in sorted(omitted)[:5]: msgs.append(f"  omitted: {o}")
        for e in sorted(extra)[:5]: msgs.append(f"  extra: {e}")
        return False, msgs
    msgs.append(f"V1 PASS (postmove): {len(man)} manifest rows match approved prep exactly")
    return True, msgs

# ── V2: six-field exec log + five-source reconciliation ────────────────────
def _git_renames(root: Path) -> set[tuple[str,str]]:
    """Collect rename pairs from porcelain v2 (staged+unstaged) and committed log."""
    pairs = set()
    for kind, path, orig in git_status_v2(root):
        if kind == "2" and orig:
            pairs.add((orig, path))
    try:
        raw = subprocess.run(["git","log","--diff-filter=R","--name-status","-M","--format=","-z"],
                             cwd=str(root), capture_output=True, check=True).stdout
        fields = [c.decode("utf-8", errors="replace").strip("\r\n") for c in raw.split(b"\x00")]
        fi = 0
        while fi < len(fields):
            f = fields[fi]; fi += 1
            if f.startswith("R") and fi + 1 < len(fields):
                pairs.add((fields[fi], fields[fi + 1])); fi += 2
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise ValidatorError(f"V2: git log rename scan failed: {e}")
    return pairs

def _git_diff_renames(root: Path, cached: bool) -> set[tuple[str,str]]:
    args = ["git","diff","--name-status","-M"]
    if cached: args.insert(2, "--cached")
    try:
        raw = subprocess.run(args, cwd=str(root), capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise ValidatorError(f"V2: git diff rename scan failed: {e}")
    pairs = set()
    for line in raw.splitlines():
        parts = line.split("\t")
        if len(parts) >= 3 and parts[0].startswith("R"):
            pairs.add((parts[1], parts[2]))
    return pairs

def v2_move_reconciliation(manifest_path, exec_log_path, root):
    msgs = []; failures = []
    require_path(manifest_path, "V2 manifest")
    if exec_log_path is None: raise ValidatorError("V2: exec_log path is required")
    require_path(exec_log_path, "V2 exec log")
    if root is None: raise ValidatorError("V2: root is required")
    require_dir(root, "V2 root")
    man = parse_manifest(manifest_path)
    man_set = set((r["src"], r["dst"]) for r in man)
    log = parse_exec_log(exec_log_path)
    log_set = set((r["src"], r["dst"]) for r in log)
    missing = man_set - log_set; extra = log_set - man_set
    if missing: failures.append(f"V2 FAIL: {len(missing)} manifest moves not in exec log")
    if extra: failures.append(f"V2 FAIL: {len(extra)} exec log moves not in manifest")
    for r in log:
        want_tracked = (r["tracking"] == "tracked")
        if r["tracking"] not in ("tracked","untracked"):
            failures.append(f"V2 FAIL: bad tracking field {r['tracking']!r} for {r['src']}")
        if r["operation"] not in ("git mv","mv"):
            failures.append(f"V2 FAIL: bad operation {r['operation']!r} for {r['src']}")
        if want_tracked and r["operation"] != "git mv":
            failures.append(f"V2 FAIL: tracked source must use git mv: {r['src']}")
        if not want_tracked and r["operation"] != "mv":
            failures.append(f"V2 FAIL: untracked source must use mv: {r['src']}")
    for src, dst in sorted(man_set):
        sp, dp = root / src, root / dst
        if sp.exists() and dp.exists():
            failures.append(f"V2 FAIL: both src and dst present: {src} / {dst}")
        elif sp.exists():
            failures.append(f"V2 FAIL: source still present: {src}")
        elif not dp.exists():
            failures.append(f"V2 FAIL: destination absent: {dst}")
    git_pairs = _git_renames(root) | _git_diff_renames(root, True) | _git_diff_renames(root, False)
    # Expected rename evidence ONLY from exec-log rows recorded as tracked git mv.
    expected_pairs = set((r["src"], r["dst"]) for r in log if r["tracking"] == "tracked" and r["operation"] == "git mv")
    missing_ev = expected_pairs - git_pairs
    git_extra = git_pairs - expected_pairs
    if missing_ev:
        failures.append(f"V2 FAIL: {len(missing_ev)} required Git rename pairs absent (tracked git mv without rename evidence)")
        for m in sorted(missing_ev)[:6]: failures.append(f"  missing rename evidence: {m[0]} -> {m[1]}")
    if git_extra:
        failures.append(f"V2 FAIL: {len(git_extra)} unapproved Git rename pairs")
    for r in log:
        want = (r["tracking"] == "tracked")
        if _git_is_tracked(root, r["dst"]) != want:
            failures.append(f"V2 FAIL: per-row tracking mismatch after move: {r['dst']} (log says {r['tracking']})")
    archive_dir = root / "plans" / "archive"
    if archive_dir.is_dir():
        approved_dst = set(r["dst"] for r in man) | {"plans/archive/CONSOLIDATION-SUMMARY.md"}
        for f in archive_dir.rglob("*.md"):
            rel = str(f.relative_to(root))
            if rel not in approved_dst:
                failures.append(f"V2 FAIL: unapproved archive file: {rel}")
    if failures:
        msgs.append(f"V2 FAIL: {len(failures)} reconciliation failures")
        msgs += ["  " + f for f in failures[:12]]
        return False, msgs
    msgs.append(f"V2 PASS: {len(man_set)} moves reconciled across manifest/log/fs/git")
    return True, msgs

# ── V3: content preservation (exact hash or inverse-rewrite + difflib) ──────
def v3_content_preservation(manifest_path, approved_rewrite_rows, root):
    msgs = []; failures = []
    require_path(manifest_path, "V3 manifest")
    if root is None: raise ValidatorError("V3: root is required")
    require_dir(root, "V3 root")
    if approved_rewrite_rows is None:
        raise ValidatorError("V3: approved rewrite rows are required (independent source)")
    man = parse_manifest(manifest_path)
    rw_by_file = {}
    for r in approved_rewrite_rows:
        rw_by_file.setdefault(r["file"], []).append(r)
    checked = 0
    for row in man:
        dp = root / row["dst"]
        if not dp.exists():
            failures.append(f"V3 FAIL: destination absent: {row['dst']}"); continue
        checked += 1
        actual = sha256_file(dp)
        if actual == row["sha256"]: continue
        file_rws = rw_by_file.get(row["src"], [])
        if not file_rws:
            failures.append(f"V3 FAIL: hash mismatch no rewrites: {row['src']}"); continue
        try: content = dp.read_text(encoding="utf-8").splitlines()
        except OSError as e:
            failures.append(f"V3 FAIL: cannot read {row['dst']}: {e}"); continue
        recon = list(content)
        for rw in file_rws:
            idx = rw["line"] - 1
            if idx < 0 or idx >= len(recon):
                failures.append(f"V3 FAIL: rewrite line {rw['line']} out of range for {row['src']}"); continue
            recon[idx] = recon[idx].replace(rw["new"], rw["old"])
        recon_str = "\n".join(recon) + "\n"
        recon_sha = hashlib.sha256(recon_str.encode("utf-8")).hexdigest()
        if recon_sha != row["sha256"]:
            failures.append(f"V3 FAIL: reconstructed hash != frozen for {row['src']}"); continue
        diff = list(difflib.unified_diff(
            row["src"] and [], recon, fromfile="frozen", tofile="reconstructed", lineterm=""))
        real = [d for d in diff if d.startswith(("+","-")) and not d.startswith(("+++","---"))]
        if real:
            failures.append(f"V3 FAIL: difflib found unexpected changes for {row['src']}")
    if failures:
        msgs.append(f"V3 FAIL: {len(failures)} content preservation failures")
        msgs += ["  " + f for f in failures[:12]]
        return False, msgs
    msgs.append(f"V3 PASS: {checked} rows content-verified")
    return True, msgs

# ── V4: rewrite identity + entire-tree old-target scan ─────────────────────
def v4_rewrite_identity(submitted_rows, approved_rows, root):
    msgs = []; failures = []
    if root is None: raise ValidatorError("V4: root is required")
    require_dir(root, "V4 root")
    if not submitted_rows:
        raise ValidatorError("V4: submitted rewrite rows are required")
    if approved_rows is None:
        raise ValidatorError("V4: approved rewrite rows are required (independent source)")
    app_by = {}
    for r in approved_rows:
        if r["num"] in app_by: raise ValidatorError(f"V4: duplicate approved row {r['num']}")
        app_by[r["num"]] = r
    sub_by = {}
    for r in submitted_rows:
        if r["num"] in sub_by: failures.append(f"V4 FAIL: duplicate submitted row {r['num']}"); continue
        sub_by[r["num"]] = r
    for num in sorted(set(app_by) - set(sub_by)):
        failures.append(f"V4 FAIL: {len(set(app_by)-set(sub_by))} approved rows missing" if num == sorted(set(app_by)-set(sub_by))[0] else "")
    for num in sorted(set(sub_by) - set(app_by)):
        failures.append(f"V4 FAIL: {len(set(sub_by)-set(app_by))} unapproved rows present" if num == sorted(set(sub_by)-set(app_by))[0] else "")
    failures[:] = [f for f in failures if f]
    for num in sorted(set(app_by) & set(sub_by)):
        a, s = app_by[num], sub_by[num]
        for f_ in ("file","line","kind","old","new","class"):
            if a[f_] != s[f_]: failures.append(f"V4 FAIL: row {num} field {f_} mismatch")
        if s.get("owner_open"):
            failures.append(f"V4 FAIL: row {num} submitted execution owner unresolved (open assignment is not an executed owner)")
        elif a.get("owner_open"):
            alts = set(re.findall(r"C\d", a["owner"]))
            if s["owner"] not in alts:
                failures.append(f"V4 FAIL: row {num} executed owner {s['owner']!r} not an authorized settled alternative of open assignment {a['owner']!r}")
        elif a["owner"] != s["owner"]:
            failures.append(f"V4 FAIL: row {num} owner mismatch approved {a['owner']!r} vs executed {s['owner']!r}")
    for rw in submitted_rows:
        fp = root / rw["file"]
        if not fp.exists():
            failures.append(f"V4 FAIL: file not found: {rw['file']}"); continue
        links = extract_links(fp)
        ll = [(l,k,t) for l,k,t in links if l == rw["line"]]
        if rw["kind"] not in set(k for _,k,_ in ll) and ll:
            failures.append(f"V4 FAIL: kind mismatch {rw['file']}:{rw['line']} expected {rw['kind']}")
        if any(_normalize(t)==_normalize(rw["old"]) for _,_,t in ll):
            failures.append(f"V4 FAIL: old target present {rw['file']}:{rw['line']}: {rw['old']}")
        if not any(_normalize(t)==_normalize(rw["new"]) for _,_,t in ll):
            failures.append(f"V4 FAIL: new target absent {rw['file']}:{rw['line']}: {rw['new']}")
        if not link_resolves(fp, rw["new"]):
            failures.append(f"V4 FAIL: new target unresolved {rw['file']}:{rw['line']} -> {rw['new']}")
    archive_dir = root / "plans" / "archive"
    if archive_dir.is_dir():
        for md in archive_dir.rglob("*.md"):
            links = extract_links(md)
            for lnum, kind, tgt in links:
                for rw in approved_rows:
                    if _normalize(tgt) == _normalize(rw["old"]):
                        failures.append(f"V4 FAIL: old target in {md.relative_to(root)}:{lnum}: {rw['old']}")
    if failures:
        msgs.append(f"V4 FAIL: {len(failures)} rewrite failures")
        msgs += ["  " + f for f in failures[:12]]
        return False, msgs
    msgs.append(f"V4 PASS: {len(submitted_rows)} rewrites verified, 0 old-target occurrences in tree")
    return True, msgs

# ── V5: full checker identities, absolute gate FAIL=0 WARN=0 ───────────────
def v5_link_failure_identity(pre_json_path, post_json_path, pre_human_path=None, post_human_path=None):
    msgs = []
    if pre_json_path is None: raise ValidatorError("V5: pre_json path is required")
    if post_json_path is None: raise ValidatorError("V5: post_json path is required")
    require_path(pre_json_path, "V5 pre_json"); require_path(post_json_path, "V5 post_json")
    pre = parse_checker_json(pre_json_path); post = parse_checker_json(post_json_path)
    pre_h = parse_checker_human(pre_human_path) if pre_human_path else None
    post_h = parse_checker_human(post_human_path) if post_human_path else None
    pre_id = checker_identities(pre, pre_h); post_id = checker_identities(post, post_h)
    new_fail = post_id["fail"] - pre_id["fail"]
    new_warn = post_id["warn"] - pre_id["warn"]
    repairs = pre_id["fail"] - post_id["fail"]
    if new_fail:
        msgs.append(f"V5 FAIL: {len(new_fail)} new broken identities")
        for f in sorted(new_fail)[:10]: msgs.append(f"  NEW: {f}")
        return False, msgs
    if new_warn:
        msgs.append(f"V5 FAIL: {len(new_warn)} new warning identities")
        for f in sorted(new_warn)[:10]: msgs.append(f"  NEW WARN: {f}")
        return False, msgs
    if post["fail"] != 0 or post["warn"] != 0:
        msgs.append(f"V5 FAIL: absolute gate not green (FAIL={post['fail']} WARN={post['warn']})")
        return False, msgs
    if repairs:
        msgs.append(f"V5: {len(repairs)} identities repaired (allowed)")
    msgs.append(f"V5 PASS: 0 new identities; FAIL=0 WARN=0; pre={len(pre_id['fail'])} post={len(post_id['fail'])}")
    return True, msgs

# ── V6: summary schema, exact C2/C4/dates, operation rows, links ──────────
def v6_summary_content(summary_path, manifest_rows, expected_c2_ids, expected_c4_edits,
                       expected_date, root):
    msgs = []; failures = []
    require_path(summary_path, "V6 summary")
    if manifest_rows is None: raise ValidatorError("V6: manifest rows are required")
    if expected_c2_ids is None: raise ValidatorError("V6: expected C2 IDs are required")
    if expected_c4_edits is None: raise ValidatorError("V6: expected C4 edits are required")
    if expected_date is None: raise ValidatorError("V6: expected date is required")
    if root is None: raise ValidatorError("V6: root is required")
    require_dir(root, "V6 root")
    content = read_text(summary_path)
    if not content.strip(): return False, ["V6 FAIL: summary is empty"]
    if "CONSOLIDATION-SUMMARY" not in content:
        failures.append("V6: missing flat-draft pointer")
    for cid in expected_c2_ids:
        if cid not in content: failures.append(f"V6: missing C2 decision id {cid}")
    for edit in expected_c4_edits:
        if edit not in content: failures.append(f"V6: missing C4 edit {edit}")
    if expected_date not in content: failures.append(f"V6: missing actual date {expected_date}")
    if "docs/README.md" not in content: failures.append("V6: missing docs/README.md creation")
    if "plans/README.md" not in content: failures.append("V6: missing plans/README.md creation")
    settled = []; proposed = []
    for line in content.splitlines():
        m = re.match(r"^\s*-\s+moved\s+(\S+)\s+->\s+(\S+)", line)
        if m: settled.append((m.group(1), m.group(2))); continue
        m = re.match(r"^\s*-\s+(?:proposed|will move)\s*[: ]?\s*(\S+)\s+->\s+(\S+)", line, re.I)
        if m: proposed.append((m.group(1), m.group(2)))
    proposed_set = set(proposed)
    from collections import Counter
    counts = Counter(settled)
    man_pairs = set((row["src"], row["dst"]) for row in manifest_rows)
    settled_set = set(counts)
    for pair in sorted(man_pairs - settled_set):
        why = " (proposed-only, not settled)" if pair in proposed else ""
        failures.append(f"V6: missing settled operation record for {pair[0]} -> {pair[1]}{why}")
    for pair in sorted(settled_set - man_pairs):
        failures.append(f"V6: extra operation record not in manifest: {pair[0]} -> {pair[1]}")
    for pair, n in sorted(counts.items()):
        if n > 1: failures.append(f"V6: duplicate settled operation record x{n}: {pair[0]} -> {pair[1]}")
    # R4 G6: proposed-only records are forbidden non-settled evidence in the final summary,
    # whether or not all settled manifest rows are present (extra, coexisting, or duplicated).
    pcounts = Counter(proposed)
    for pair in sorted(proposed_set):
        failures.append(f"V6: forbidden non-settled evidence (proposed record) in final summary: {pair[0]} -> {pair[1]}")
    for pair, n in sorted(pcounts.items()):
        if n > 1: failures.append(f"V6: duplicate proposed record x{n}: {pair[0]} -> {pair[1]}")
    links = extract_links(summary_path)
    for lnum, kind, tgt in links:
        if not link_resolves(summary_path, tgt):
            failures.append(f"V6: broken relative link L{lnum} -> {tgt}")
    if failures:
        msgs.append(f"V6 FAIL: {len(failures)} summary failures")
        msgs += ["  " + f for f in failures[:12]]
        return False, msgs
    msgs.append("V6 PASS: summary content verified")
    return True, msgs

# ── V7: full tree hygiene, explicit approved change set ────────────────────
def v7_tree_hygiene(protected_paths, allowed_c4_edits, approved_changes, root, content_evidence=None, baseline=None):
    msgs = []; failures = []
    if root is None: raise ValidatorError("V7: root is required")
    require_dir(root, "V7 root")
    if not protected_paths: raise ValidatorError("V7: protected_paths is required")
    if approved_changes is None: raise ValidatorError("V7: approved_changes is required (explicit set)")
    if content_evidence is None: raise ValidatorError("V7: content evidence is required (authoritative sha per protected/allowed path)")
    if baseline is None: raise ValidatorError("V7: authoritative baseline rev/range is required")
    allowed = set(allowed_c4_edits or [])
    approved = set(approved_changes)
    evidence = dict(content_evidence)
    for p_ in protected_paths:
        if not (root / p_).exists(): failures.append(f"V7 FAIL: protected missing: {p_}")
    changed_paths = set()
    # Working tree (incl. untracked and unstaged renames, both sides).
    for kind, path, orig in git_status_v2(root):
        changed_paths.add(path)
        if kind == "2" and orig: changed_paths.add(orig)
    # ALL committed additions/modifications/deletions/renames vs the declared baseline
    # (R4 G6/G7: not rename-only history; additions, modifications and deletions count).
    try:
        raw = subprocess.run(["git","diff","--name-status","-M","-z",baseline,"--"],
                             cwd=str(root), capture_output=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise ValidatorError(f"V7: baseline diff scan failed: {e}")
    fields = [c.decode("utf-8","replace") for c in raw.split(b"\x00")]
    fi = 0
    while fi < len(fields):
        st = fields[fi]; fi += 1
        if not st: continue
        if st.startswith("R") or st.startswith("C"):
            if fi + 1 < len(fields):
                changed_paths.add(fields[fi]); changed_paths.add(fields[fi+1]); fi += 2
        else:
            if fi < len(fields):
                changed_paths.add(fields[fi]); fi += 1
    for p_ in protected_paths:
        if p_ not in changed_paths: continue
        if p_ in allowed and p_ in evidence and (root / p_).exists():
            try: actual = sha256_file(root / p_)
            except ValidatorError: actual = None
            if actual == evidence[p_]:
                msgs.append(f"V7: allowed C4 edit on protected path verified by exact authoritative content: {p_}")
                continue
        failures.append(f"V7 FAIL: protected modified: {p_}")
    unapproved = changed_paths - approved - allowed
    for p_ in sorted(unapproved)[:10]:
        failures.append(f"V7 FAIL: unapproved change: {p_}")
    for p_ in sorted(approved - changed_paths)[:10]:
        failures.append(f"V7 FAIL: approved change absent from tree/baseline diff: {p_}")
    for p_ in sorted(set(protected_paths) | allowed):
        if not (root / p_).exists(): continue
        if p_ not in evidence:
            failures.append(f"V7 FAIL: no content evidence for {p_}"); continue
        try: actual = sha256_file(root / p_)
        except ValidatorError as e:
            failures.append(f"V7 FAIL: cannot read {p_}: {e}"); continue
        if actual != evidence[p_]:
            failures.append(f"V7 FAIL: content does not match authoritative evidence: {p_}")
    if failures:
        msgs.append(f"V7 FAIL: {len(failures)} tree hygiene failures")
        msgs += ["  " + f for f in failures[:12]]
        return False, msgs
    msgs.append(f"V7 PASS: {len(protected_paths)} protected, {len(approved)} approved changes verified")
    return True, msgs

# ── CLI / modes ────────────────────────────────────────────────────────────
ALL_VALIDATORS = ["V1","V2","V3","V4","V5","V6","V7"]

def run_validators(args):
    root = Path(args.root).resolve() if args.root else None
    vals = args.validators or ALL_VALIDATORS
    results = {}; all_pass = True; had_error = False
    prep = Path(args.prep) if args.prep else None
    manifest = Path(args.manifest) if args.manifest else None
    exec_log = Path(args.exec_log) if args.exec_log else None
    pre_json = Path(args.pre_json) if args.pre_json else None
    post_json = Path(args.post_json) if args.post_json else None
    pre_human = Path(args.pre_human) if args.pre_human else None
    post_human = Path(args.post_human) if args.post_human else None
    summary = Path(args.summary) if args.summary else None
    c2_dec = Path(args.c2_decisions) if args.c2_decisions else None
    rewrite_tbl = Path(args.rewrite_table) if args.rewrite_table else None
    protected = args.protected_list or []
    allowed_c4 = args.allowed_c4_edits or []
    approved_changes = args.approved_changes if args.approved_changes is not None else None
    mode = args.mode or "postmove"
    exp_date = args.expected_date
    exp_c2 = args.expected_c2_ids
    exp_c4 = args.expected_c4_edits
    approved_rws = None
    submitted_rws = None
    if rewrite_tbl:
        try: rws = parse_rewrite_rows(rewrite_tbl)
        except ValidatorError as e:
            print(f"ERROR parsing rewrite table: {e}"); return EXIT_ERROR
        submitted_rws = rws
    approved_tbl = Path(args.approved_rewrite_table) if args.approved_rewrite_table else None
    if approved_tbl:
        try: approved_rws = parse_rewrite_rows(approved_tbl)
        except ValidatorError as e:
            print(f"ERROR parsing approved rewrite table: {e}"); return EXIT_ERROR
    man_rows = None
    if manifest:
        try: man_rows = parse_manifest(manifest)
        except ValidatorError as e:
            print(f"ERROR parsing manifest: {e}"); return EXIT_ERROR
    for v in vals:
        if v not in ALL_VALIDATORS: print(f"ERROR: unknown validator {v}"); return EXIT_ERROR
        try:
            if v == "V1":
                if mode == "preflight":
                    ok, msgs = v1_preflight(prep, root, exp_date, c2_dec)
                else:
                    ok, msgs = v1_postmove_manifest(manifest, prep, exp_date, c2_dec)
            elif v == "V2":
                ok, msgs = v2_move_reconciliation(manifest, exec_log, root)
            elif v == "V3":
                ok, msgs = v3_content_preservation(manifest, approved_rws, root)
            elif v == "V4":
                ok, msgs = v4_rewrite_identity(submitted_rws, approved_rws, root)
            elif v == "V5":
                ok, msgs = v5_link_failure_identity(pre_json, post_json, pre_human, post_human)
            elif v == "V6":
                ok, msgs = v6_summary_content(summary, man_rows, exp_c2, exp_c4, exp_date, root)
            elif v == "V7":
                ev = None
                if args.content_evidence:
                    ev = {}
                    for ln in read_text(Path(args.content_evidence)).splitlines():
                        ln = ln.strip()
                        if not ln or ln.startswith("#"): continue
                        mm = re.match(r"^([0-9a-f]{64})\s\s(.+)$", ln)
                        if not mm: raise ValidatorError(f"V7: bad content evidence line: {ln[:60]}")
                        ev[mm.group(2)] = mm.group(1)
                ok, msgs = v7_tree_hygiene(protected, allowed_c4, approved_changes, root, ev, args.baseline)
            else: continue
            results[v] = {"ok": ok, "messages": msgs}
            if not ok: all_pass = False
            for m in msgs: print(m)
        except ValidatorError as e:
            results[v] = {"ok": False, "error": True, "messages": [f"{v} ERROR: {e}"]}
            print(f"{v} ERROR: {e}"); had_error = True; all_pass = False
        except Exception as e:
            results[v] = {"ok": False, "error": True, "messages": [f"{v} INTERNAL ERROR: {type(e).__name__}: {e}"]}
            print(f"{v} INTERNAL ERROR: {type(e).__name__}: {e}"); had_error = True; all_pass = False
    pc = sum(1 for r in results.values() if r["ok"])
    fc = sum(1 for r in results.values() if not r["ok"] and not r.get("error"))
    ec = sum(1 for r in results.values() if r.get("error"))
    print(f"RESULT: {'PASS' if all_pass else 'FAIL'}  pass={pc} fail={fc} error={ec}")
    if had_error: return EXIT_ERROR
    return EXIT_PASS if all_pass else EXIT_FAIL

def build_parser():
    p = argparse.ArgumentParser(description="Phase 6 C5 fail-closed validator V1-V7 (rev 3).")
    p.add_argument("--mode", choices=["preflight","postmove"], default="postmove")
    p.add_argument("--root", default=None)
    p.add_argument("--prep", default=None, help="Path to approved prep file (phase6-c5-prep-s23.md)")
    p.add_argument("--manifest", default=None)
    p.add_argument("--frozen-table", default=None, help="Alias for --prep (deprecated)")
    p.add_argument("--exec-log", default=None)
    p.add_argument("--rewrite-table", default=None)
    p.add_argument("--approved-rewrite-table", default=None)
    p.add_argument("--content-evidence", default=None)
    p.add_argument("--baseline", default=None)
    p.add_argument("--pre-json", default=None)
    p.add_argument("--post-json", default=None)
    p.add_argument("--pre-human", default=None)
    p.add_argument("--post-human", default=None)
    p.add_argument("--summary", default=None)
    p.add_argument("--c2-decisions", default=None)
    p.add_argument("--protected-list", nargs="*", default=None)
    p.add_argument("--allowed-c4-edits", nargs="*", default=None)
    p.add_argument("--approved-changes", nargs="*", default=None)
    p.add_argument("--expected-date", default=None)
    p.add_argument("--expected-c2-ids", nargs="*", default=None)
    p.add_argument("--expected-c4-edits", nargs="*", default=None)
    p.add_argument("--validators", nargs="*", default=None)
    return p

def main(argv=None):
    return run_validators(build_parser().parse_args(argv))

if __name__ == "__main__":
    sys.exit(main())

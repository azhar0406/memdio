#!/usr/bin/env python3
"""C3 external-reference hold search (s35).

Read-only scan per plans/work-p6-c3-external-refs-s35.md: reads the signed
manifest plans/c3-archive-manifest.json, keeps rows with disposition
"ARCHIVE CANDIDATE", and searches every regular file under phase5-results/,
scripts/, tests/, memdio-rs/, docs/ plus root-level *.md (no recursion) for
each row's repo-relative path and its basename. Boundary-aware: a basename
hit must stand as a whole filename (not a fragment of a longer filename such
as my-x.md or x.md.bak); a path hit must not sit inside a longer path/token.
Moves/renames/deletes/stages/commits nothing. Outputs go under plans/
(never inside a search root). Stdlib only; deterministic.
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MANIFEST = REPO / "plans" / "c3-archive-manifest.json"
OUT_JSON = REPO / "plans" / "c3-external-refs-s35.json"
OUT_HOLD = REPO / "plans" / "c3-external-hold-list-s35.md"
SUBDIR_ROOTS = ["phase5-results", "scripts", "tests", "memdio-rs", "docs"]
SKIP_DIRS = {".git", "__pycache__"}
DISPOSITION = "ARCHIVE CANDIDATE"
EXPECTED_ROWS = 3308
PROBE = 8192

# Maximal run of path-ish chars. A hit must cover the whole token (or its
# whole final path component), never a fragment of a longer name.
CLASS = "a-z" "A-Z" "0-9"
TOKEN_RE = re.compile(r"[" + CLASS + r"_.\-/]+")
PLAIN_RE = re.compile(r"^[" + CLASS + r"_.\-]+$")


def prev_ok(line, i, is_path):
    """Boundary before an odd-char needle at index i.

    Path hits reject a preceding '/' (embedded in a longer path); basename
    hits allow it (docs/x.md, ./x.md keep the filename intact).
    """
    if i == 0:
        return True
    c = line[i - 1]
    if c.isalnum() or c in "._-":
        return False
    if c == "/" and is_path:
        return False
    return True


def next_ok(line, j):
    """Boundary after a needle ending at index j (no longer filename)."""
    if j >= len(line):
        return True
    c = line[j]
    if c.isalnum() or c in "_-":
        return False
    if c == "." and j + 1 < len(line) and line[j + 1].isalnum():
        return False
    if c == "/" and j + 1 < len(line) and (line[j + 1].isalnum() or line[j + 1] in "._-"):
        return False
    return True


def scan_line(line, rel, n, path_set, base_map, odd_rows, hits):
    """Record boundary-valid hits from one line into hits[row_path]."""
    for m in TOKEN_RE.finditer(line):
        raw = m.group(0)
        cands = [raw]
        stripped = raw.rstrip("./")
        if stripped and stripped != raw:
            cands.append(stripped)
        for cand in cands:
            if cand in path_set:
                hits.setdefault(cand, set()).add((rel, n, "path", cand))
            last = cand.rsplit("/", 1)[-1]
            for rp in base_map.get(last, ()):
                if cand == rp:
                    continue  # already counted as a path hit above
                hits.setdefault(rp, set()).add((rel, n, "basename", cand))
    for rp, bn in odd_rows:
        spans = []
        start = 0
        while True:
            i = line.find(rp, start)
            if i < 0:
                break
            j = i + len(rp)
            if prev_ok(line, i, True) and next_ok(line, j):
                hits.setdefault(rp, set()).add((rel, n, "path", rp))
                spans.append((i, j))
            start = i + 1
        start = 0
        while True:
            i = line.find(bn, start)
            if i < 0:
                break
            j = i + len(bn)
            covered = any(a <= i and j <= b for a, b in spans)
            if not covered and prev_ok(line, i, False) and next_ok(line, j):
                hits.setdefault(rp, set()).add((rel, n, "basename", bn))
            start = i + 1


def iter_files():
    """Deterministic sorted list of repo-relative regular files to scan."""
    files = []
    for root in SUBDIR_ROOTS:
        base = REPO / root
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
            for fn in filenames:
                p = Path(dirpath, fn)
                try:
                    st = os.lstat(p)
                except OSError:
                    continue
                if (st.st_mode & 0o170000) == 0o100000:
                    files.append(p.relative_to(REPO).as_posix())
    for p in sorted(REPO.glob("*.md")):
        try:
            st = os.lstat(p)
        except OSError:
            continue
        if (st.st_mode & 0o170000) == 0o100000:
            files.append(p.name)
    return sorted(set(files))


def read_text(rel):
    """Return (text, None), or (None, reason) for binary/unreadable files."""
    try:
        data = (REPO / rel).read_bytes()
    except OSError:
        return None, "unreadable"
    if b"\x00" in data[:PROBE]:
        return None, "binary"
    try:
        return data.decode("utf-8"), None
    except UnicodeDecodeError:
        # Invalid UTF-8 in a clearly-text file (no NUL probe hit): scan it
        # lossily (U+FFFD substitution) rather than risk a false negative,
        # e.g. status.md at repo root references archived rows.
        return data.decode("utf-8", errors="replace"), "lossy"


def load_rows():
    mb = MANIFEST.read_bytes()
    manifest = json.loads(mb.decode("utf-8"))
    rows = sorted((r for r in manifest["rows"] if r.get("disposition") == DISPOSITION),
                  key=lambda r: r["path"])
    if len(rows) != EXPECTED_ROWS:
        raise SystemExit(f"expected {EXPECTED_ROWS} {DISPOSITION} rows, found {len(rows)}")
    return mb, manifest, rows


def build_index(rows):
    path_set = {r["path"] for r in rows}
    base_map = {}
    odd_rows = []
    for r in rows:
        rp, bn = r["path"], r["path"].rsplit("/", 1)[-1]
        base_map.setdefault(bn, []).append(rp)
        if not PLAIN_RE.match(bn):
            odd_rows.append((rp, bn))
    assert all(len(v) == 1 for v in base_map.values()), "duplicate basenames"
    return path_set, base_map, odd_rows


def scan_all(path_set, base_map, odd_rows):
    hits = {}
    scanned = bin_n = unread_n = lossy_n = 0
    skipped = []
    lossy = []
    for rel in iter_files():
        text, reason = read_text(rel)
        if text is None:
            if reason == "binary":
                bin_n += 1
            else:
                unread_n += 1
            if len(skipped) < 10:
                skipped.append(f"{rel} ({reason})")
            continue
        scanned += 1
        if reason == "lossy":
            lossy_n += 1
            if len(lossy) < 10:
                lossy.append(rel)
        for n, line in enumerate(text.split("\n"), 1):
            if line:
                scan_line(line, rel, n, path_set, base_map, odd_rows, hits)
    return hits, scanned, bin_n, unread_n, lossy_n, skipped, lossy


def build_doc(mb, manifest, rows, hits, scanned, bin_n, unread_n, lossy_n, skipped, lossy):
    out_rows, held, total = [], 0, 0
    for r in rows:
        hl = sorted(hits.get(r["path"], set()))
        total += len(hl)
        held += 1 if hl else 0
        out_rows.append({
            "path": r["path"],
            "disposition": r["disposition"],
            "hits": [{"file": f, "line": ln, "kind": k, "token": t} for f, ln, k, t in hl],
            "count": len(hl),
        })
    return {
        "type": "c3-external-refs-hold-search",
        "revision": "s35",
        "generated_by": "scripts/c3_external_refs.py",
        "manifest": "plans/c3-archive-manifest.json",
        "manifest_sha256": hashlib.sha256(mb).hexdigest(),
        "manifest_signature": manifest.get("signature"),
        "search_roots": SUBDIR_ROOTS + ["<repo root>/*.md (no recursion)"],
        "skip_dirs": sorted(SKIP_DIRS),
        "files_scanned": scanned,
        "files_skipped_binary": bin_n,
        "files_skipped_unreadable": unread_n,
        "files_scanned_lossy": lossy_n,
        "lossy_examples": lossy,
        "skipped_examples": skipped,
        "rows_searched": len(rows),
        "rows_held": held,
        "rows_eligible_to_move": len(rows) - held,
        "total_hits": total,
        "rows": out_rows,
    }


def hold_lines(doc):
    roots = ", ".join("`" + r + "`" for r in doc["search_roots"])
    head = [
        "# C3 external-reference hold list (s35)",
        "",
        "Read-only hold search over the signed manifest `plans/c3-archive-manifest.json`",
        f"(sha256 `{doc['manifest_sha256'][:16]}...`). Search roots: {roots}.",
        "Rows skipped as binary/unreadable are counted, not searched: see the JSON.",
        "A row is HELD when its path or basename appears in a scanned file with a",
        "boundary-valid match. No files were moved, renamed or deleted.",
        "",
        f"- ARCHIVE rows searched: {doc['rows_searched']}",
        f"- rows held (found in search roots): {doc['rows_held']}",
        f"- rows eligible to move: {doc['rows_eligible_to_move']}",
        f"- total hits: {doc['total_hits']}",
        f"- files scanned: {doc['files_scanned']}; skipped binary: {doc['files_skipped_binary']}; skipped unreadable: {doc['files_skipped_unreadable']}",
        f"- scanned with invalid bytes replaced (still searched): {doc['files_scanned_lossy']} {doc['lossy_examples']}",
        "",
        "## Held ARCHIVE rows (path - hit locations)",
        "",
    ]
    items = []
    for r in doc["rows"]:
        if not r["count"]:
            continue
        locs = [f"{h['file']}:{h['line']} ({h['kind']} `{h['token']}`)" for h in r["hits"][:3]]
        extra = f" (+{r['count'] - 3} more)" if r["count"] > 3 else ""
        items.append(f"- `{r['path']}` - " + "; ".join(locs) + extra)
    budget = 200 - len(head) - 2
    if len(items) <= budget:
        return head + items + ["", "Full detail: `plans/c3-external-refs-s35.json`."]
    per = -(-len(items) // budget)
    body = [" ".join(items[i:i + per]) for i in range(0, len(items), per)]
    return head + body + [f"(all {len(items)} held rows above; wrapped x{per} per line to stay within 200 lines)",
                          "Full detail: `plans/c3-external-refs-s35.json`."]


def main():
    mb, manifest, rows = load_rows()
    path_set, base_map, odd_rows = build_index(rows)
    hits, scanned, bin_n, unread_n, lossy_n, skipped, lossy = scan_all(
        path_set, base_map, odd_rows)
    doc = build_doc(mb, manifest, rows, hits, scanned, bin_n, unread_n,
                    lossy_n, skipped, lossy)
    OUT_JSON.write_text(json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=False) + "\n", "utf-8")
    OUT_HOLD.write_text("\n".join(hold_lines(doc)) + "\n", "utf-8")
    print(f"files_scanned={scanned} skipped_binary={bin_n} "
          f"skipped_unreadable={unread_n} scanned_lossy={lossy_n}")
    print(f"rows_searched={doc['rows_searched']} rows_held={doc['rows_held']} "
          f"eligible={doc['rows_eligible_to_move']} total_hits={doc['total_hits']}")
    print("wrote", OUT_JSON.relative_to(REPO), "and", OUT_HOLD.relative_to(REPO))


if __name__ == "__main__":
    main()

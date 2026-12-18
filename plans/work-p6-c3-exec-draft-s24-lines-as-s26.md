# P6-C3-EXEC-DRAFT-S24-LINES-AS-S26 — line count, size, SHA-256 and last 5 lines of the C3 execution draft

**Task:** record the live line count, byte size and SHA-256 of
`plans/phase6-c3-execution-plan-draft-s24.md`, and quote its last 5 lines verbatim.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:06Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Answer

| Fact | Live value (2026-12-17T17:06Z) |
|---|---|
| Path | `plans/phase6-c3-execution-plan-draft-s24.md` |
| **Byte size** | **15,049** |
| **Line count** | **230** |
| **SHA-256** | **`d80d859a64d2d78bfcc596a6275fa173cbfd93faa22bb131b32e62b39fb18c0c`** |
| Last 5 lines | **L226–L230** (quoted byte-exactly in §2) |

All three measurements were taken three independent ways and agree: size = `wc -c` = `stat -c %s` =
`len(bytes)`; lines = `wc -l` = count of `\n` = `len(bytes.split(b"\n"))-1`; SHA-256 = `sha256sum` =
`hashlib.sha256`. The file ends with a single `\n` and contains no `\r` (230 LF, 0 CR).

## 1. File identity

| Property | Value |
|---|---|
| Path | `plans/phase6-c3-execution-plan-draft-s24.md` |
| Size | **15,049 bytes** |
| Lines | **230** |
| SHA-256 | **`d80d859a64d2d78bfcc596a6275fa173cbfd93faa22bb131b32e62b39fb18c0c`** |
| MD5 | `924f72efcc1cb1635f3b615996d6e948` |
| Git | tracked, clean (`git status --porcelain` empty for the path) |
| HEAD blob | **`397e75e2b2d9377b8cf49a0f278d846859d1b4b1`** |
| Last commit touching it | **`3c78fc2`** (2026-12-17T10:30:12Z, ancestor of `e1b9066`) |
| birth / mtime / mode | `2026-12-17 10:26:07.796636381Z` / `2026-12-17 10:26:07.797636381Z` / `644` |

Birth and mtime differ by 1 ms and the mtime precedes the committing commit (`3c78fc2`, 10:30:12Z), so
the content has not been rewritten since it was first captured; the working-tree bytes hash to the same
blob as HEAD.

## 2. Last 5 lines (L226–L230, byte-exact)

Line map: L226–L227 prose · **L228 blank (0 B)** · L229–L230 the read-only footer. The block below is
the file's final five lines exactly as stored, including the empty L228.

```
and must be refreshed before any future gate. This document is an unsigned planning checklist, not
an executable move manifest.

**Read-only:** only this draft was written. No file was moved, renamed, deleted, edited, staged,
committed, or tested. No `git mv` or benchmark was run.
```

| Line | Bytes | Byte offsets (0-based) | Trailing spaces |
|---:|---:|---|---:|
| L226 | 98 | 14,767–14,864 | 0 |
| L227 | 28 | 14,866–14,893 | 0 |
| L228 | 0 | 14,895 (empty) | 0 |
| L229 | 96 | 14,896–14,991 | 0 |
| L230 | 55 | 14,993–15,047 | 0 |

Tail span **14,767–15,047 = 281 bytes** = the five lines joined by four newlines; adding the file's
final `\n` at byte 15,048 gives 282 bytes, so the last five lines plus the terminating newline are the
file's final 282 of 15,049 bytes. The tail is pure ASCII (no non-ASCII code point),
so chars = bytes for every line; no line carries leading or trailing whitespace.

For orientation, the tail closes **§6 “Current disposition and read-only boundary”** (heading at L221),
whose body states “**C3 remains NOT READY / BLOCKED.**” and “This document is an unsigned planning
checklist, not an executable move manifest.”

## 3. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p6-c3-exec-draft-lines-ar-s26.md:21–33` | 15,049 B, 230 lines (LF-terminated), SHA-256 `d80d859a…18c0c`; quotes L226–L230 | ✅ identical size, line count and hash; its quoted tail equals the live tail byte-for-byte |
| `plans/work-p6-readiness-s26.md:52` | lists `phase6-c3-execution-plan-draft-s24.md` (10:26) among C3 documents; C3 **BLOCKED** | ✅ mtime/birth 10:26:07Z matches |
| `plans/review-phase6-c3-execution-plan-draft-s24.md:3` | **Verdict: CHANGES_REQUESTED** on this draft | ✅ review names this path and its §-line citations (`:22–29`, `:79–95`, `:156–168`, `:181–192`, `:204–216`) fall inside the 230-line file |
| `plans/review-work-p6-c3-control-files-s25.md:11` | §4 text (L122–149) matches the draft faithfully | ✅ within range |
| `phase5-results/source-snapshot-final-s24/manifest.json` (1,542 entries) and `source-snapshot-s24/manifest.json` (691 entries) | — | ✅ correct behaviour: **no entry** for this path, and no snapshot-tree copy, because the file was created at 10:26:07Z, after both freezes; no stale snapshot figure can contradict the live hash |

No document gives a different size, hash or line count for this path, and none claims a different tail.

## 4. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  `git merge-base --is-ancestor`, plus independent `hashlib` re-hashing, byte splitting, offset
  arithmetic and codepoint census with `.venv/bin/python`.
- The quoted tail was extracted from the file's own bytes and checked for exact string equality with
  the five-line block above (including the empty L228); it was not retyped from memory.
- No test, build, benchmark or gate (`scripts/check_relative_links.py`, `--check`, etc.) was run; no
  external archive or backup was consulted.

Only `plans/work-p6-c3-exec-draft-s24-lines-as-s26.md` was written. No source, plan, review, decision or
evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-exec-draft-s24-lines-as-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:06Z; sizes, hashes, offsets and Git states are capture-time.*
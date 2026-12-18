# P6-C5-EXEC-CHECKLIST-S24-LINES-AT-S26 — line count, size, SHA-256 and last 5 lines of the C5 checklist

**Task:** record the live line count, byte size and SHA-256 of
`plans/phase6-c5-execution-checklist-s24.md`, and quote its last 5 lines verbatim.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:08Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Answer

| Fact | Live value (2026-12-17T17:08Z) |
|---|---|
| Path | `plans/phase6-c5-execution-checklist-s24.md` |
| **Byte size** | **13,635** |
| **Line count** | **235** |
| **SHA-256** | **`6e382b84acb18d8921bbf286c0577f3fb5f19a8ee9dbed30b7e4cca863ee5d8f`** |
| Last 5 lines | **L231–L235** (quoted byte-exactly in §2) |

Size and line count were measured three ways each and agree (`wc -c` = `stat -c %s` = `len(bytes)`;
`wc -l` = count of `\n` = `len(bytes.split(b"\n"))-1`); the SHA-256 was computed by two independent
implementations (`sha256sum` and `hashlib.sha256`). The file ends with a single `\n` and has no `\r`
(235 LF, 0 CR).

## 1. File identity

| Property | Value |
|---|---|
| Path | `plans/phase6-c5-execution-checklist-s24.md` |
| Size | **13,635 bytes** |
| Lines | **235** |
| SHA-256 | **`6e382b84acb18d8921bbf286c0577f3fb5f19a8ee9dbed30b7e4cca863ee5d8f`** |
| MD5 | `5b080fec59c936077e4bd6f8db09a5d7` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`fe5e8d0942cb4f5d8c03c0a6b7918bc377e04233`** |
| birth / mtime / mode | `2026-12-17 07:02:50.674054777Z` / `2026-12-17 07:02:50.674054777Z` / `644` |

Birth equals mtime exactly, i.e. the file was written once and never rewritten; the working-tree bytes
hash to the same blob as HEAD.

## 2. Last 5 lines (L231–L235, byte-exact)

Context: the tail is the body of **§6 “What stops this checklist”** (heading at L229, then a blank
L230). Line map of the quoted block: L231–L235 are the five body lines, with no blanks and no trailing
separator. The block below is the file's final five lines exactly as stored.

```
5 preconditions (§1 GATE A.1), every red gate (STEP 2/3/4/5/6/7/8), a new
unclassified `plans/*.md` file or hash/line/tracking drift vs step 0 on any
affected path, an unattributable third-party diff touching a C5-owned path,
or a second writer in-flight on the same tree → all stop the run, no file
writes, with command, exit, UTC, head + tree snapshot recorded into the evidence.
```

| Line | Chars | Bytes | Byte offsets (0-based) | Trailing spaces |
|---:|---:|---:|---|---:|
| L231 | 73 | **74** | 13,250–13,323 | 0 |
| L232 | 75 | 75 | 13,325–13,399 | 0 |
| L233 | 75 | 75 | 13,401–13,475 | 0 |
| L234 | 73 | **75** | 13,477–13,551 | 0 |
| L235 | 81 | 81 | 13,553–13,633 | 0 |

Tail span **13,250–13,633 = 384 bytes** (the five lines joined by four newlines); the file's final `\n`
sits at 13,634, so the last five lines plus the terminating newline are the file's final 385 of 13,635
bytes.

Byte-exactness notes:

- **L231** is 74 bytes for 73 characters because of one `§` (U+00A7, 2 bytes).
- **L234** is 75 bytes for 73 characters because of one arrow `→` (U+2192, 3 bytes); the sentence is
  `or a second writer in-flight on the same tree → all stop the run, no file`.
- No line in the tail has leading or trailing whitespace, and the tail is otherwise pure ASCII, so a
  transcription that drops `§`/`→` or normalises spacing is no longer byte-exact.
- The tail is a **stop-condition paragraph**, not a verdict: it lists what halts a C5 run
  (`5 preconditions`, every red gate, unclassified `plans/*.md`, hash/line/tracking drift,
  unattributable third-party diff, a second writer).

## 3. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p6-c5-exec-draft-lines-ar-s26.md:39,103` | 13,635 B, **235** lines, SHA-256 `6e382b84…`; tail L231–L235, 384 B, offsets 13,250–13,633 | ✅ identical figures; its quoted block equals the live tail byte-for-byte |
| `plans/work-p5-commit-staging-plan-fix-s24.md:533` | records the same path with SHA-256 `6e382b84acb18d8921bbf286c0577f3fb5f19a8ee9dbed30b7e4cca863ee5d8f` | ✅ |
| `phase5-results/source-snapshot-final-s24/manifest.json` (1,542 entries) | entry `plans/phase6-c5-execution-checklist-s24.md`, size 13,635, sha `6e382b84acb1…`, origin `untracked` | ✅; the snapshot-tree copy `phase5-results/source-snapshot-final-s24/tree/plans/phase6-c5-execution-checklist-s24.md` is **byte-identical** (`cmp`) |
| `phase5-results/source-snapshot-s24/manifest.json` (691 entries, captured 2026-12-17T04:34:00Z) | no entry for this path | ✅ correct: the file was written at 07:02:50Z, after that snapshot |
| `plans/review-phase6-c5-execution-checklist-s24-findings.md:3` | **Verdict: CHANGES_REQUESTED** on this checklist | ✅ review names this file; its §-citations fall inside the 235-line file |
| `plans/work-p6-c5-final-s26.md:47` | review trail: 07:09 `review-phase6-c5-execution-checklist-s24-findings` → CHANGES_REQUESTED | ✅ consistent |

No document states a different size, hash or line count for this path.

## 4. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`, `cmp`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted tail was extracted from the file's own bytes and checked for exact string equality with
  the five-line block above; it was not retyped from memory.
- No test, build, benchmark or C5 gate was run; no external archive or backup was consulted.

Only `plans/work-p6-c5-exec-checklist-s24-lines-at-s26.md` was written. No source, plan, review,
decision or evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-c5-exec-checklist-s24-lines-at-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:08Z; sizes, hashes, offsets and Git states are capture-time.*
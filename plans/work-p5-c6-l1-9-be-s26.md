# P5-C6-L1-9-BE-S26 — L1–L9 of `c6-loader-pipeline-parity-s24.txt`, verbatim (with SHA-256)

**Task:** quote lines 1–9 verbatim of `c6-loader-pipeline-parity-s24.txt`, with the file's SHA-256.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:37Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c6-loader-pipeline-parity-s24.txt` has **no root-level file**; the single file in the
tree with that basename is `phase5-results/c6-loader-pipeline-parity-s24.txt`, cited by prior reports
(`plans/work-p5-c6-evidence-command-lines-av-s26.md`). The match is unique, so this report quotes that
file and names the full path in every table. No file was created, moved or renamed.

## 1. File identity (SHA-256 included)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | **1,895 bytes** |
| Lines | **24** (24 LF, 0 CR, final `\n` present) |
| **SHA-256** | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`** |
| birth / mtime / mode | `2026-12-17 07:15:00.088089558Z` / `2026-12-17 07:15:00.089089558Z` / `644` |
| Encoding | **pure ASCII** (0 bytes ≥ 0x80 in the whole file) |

The file was written at **07:15:00Z**, i.e. **before** both the stable-s24 capture (04:34:00Z is earlier —
so it postdates that one) and the final-s24 freeze (**07:51:12Z**). Concretely: the stable-s24 manifest
(691 entries, captured 04:34:00Z) has **no entry** and no tree copy (the file did not exist yet), while
the final-s24 manifest (1,542 entries) lists it at 1,895 B / `f157e6541ede…` / mode `0o644` / origin
`untracked`, and the final-s24 tree copy is **byte-identical** (`cmp`). The earlier AV report records it
as tracked/clean with the same size and hash.

## 2. L1–L9, verbatim (byte-exact block)

```
================================================================================
Criterion 6 evidence: loader pipeline parity passes in required native parity mode
================================================================================
Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
Working directory        : /home/node/work/memdio
UTC start                : 2026-12-17T07:14:38Z
UTC end                  : 2026-12-17T07:14:50Z
HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
```

Line map: L1 80-`=` rule · L2 criterion title · L3 80-`=` rule · L4 command · L5 working directory ·
L6 UTC start · L7 UTC end · L8 HEAD · L9 snapshot manifest sha256. The metadata lines share a **25-column
label field followed by `: `** (`Command` + 18 spaces, `Working directory` + 8, `UTC start`/`UTC end` + 16
each, `HEAD` + 21, `Snapshot manifest sha256` + 1), so the colons line up at byte column 25 (0-based).

## 3. Per-line measurements (L1–L9)

| Line | Chars = Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---|---:|---:|
| L1 | 80 | 0–79 | 0 | 0 |
| L2 | 82 | 81–162 | 0 | 0 |
| L3 | 80 | 164–243 | 0 | 0 |
| L4 | 117 | 245–361 | 0 | 0 |
| L5 | 49 | 363–411 | 0 | 0 |
| L6 | 47 | 413–459 | 0 | 0 |
| L7 | 47 | 461–507 | 0 | 0 |
| L8 | 67 | 509–575 | 0 | 0 |
| L9 | 91 | 577–667 | 0 | 0 |

Span **bytes 0–667 = 668 bytes** (the nine lines joined by eight newlines); the L9-terminating newline is
byte 668. Chars = bytes on every line because the whole file is ASCII.

Byte-exactness traps:

- **L1, L3 (and L17, later) are exactly 80 `=` characters**; a rule of a different length is not
  byte-exact.
- **The label padding is content**: `Command` followed by **18 spaces** before its colon, `HEAD` by **21**,
  `Snapshot manifest sha256` by **1**. Collapsing to a single space destroys the alignment and shortens
  each line.
- **L9 carries a full 64-hex digest** (`dbaf5a1d…cd91`); abbreviating it is a citation, not a quotation.
- **L2 is 82 bytes**, two longer than the 80-`=` rules, because the title text is longer than the rule.
- L4 begins with the env assignment `MEMDIO_PARITY_REQUIRE=1 ` before `.venv/bin/python -m pytest -q …`;
  the env prefix is part of the recorded command.
- L8's `HEAD` is `64fae9b…` — capture-time provenance, while the live worktree HEAD at this capture is
  `e1b9066`.

## 4. What L1–L9 is (and what it is not)

L1–L9 are the **header block** of the C6 evidence file: the title rule/title/rule, the exact pytest
command, the working directory, the UTC start and end times, the HEAD the evidence was captured at, and
the snapshot manifest sha256.

They are **not** the run output or verdict: the tool versions, snapshot/baseline lines, the blank L14, the
run summary and exit/verdict sit at L10–L24. Quoting L1–L9 records the command and capture metadata; it
does not re-run pytest or re-verify the snapshot manifest.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c6-evidence-command-lines-av-s26.md` (superset) | 24 lines / 1,895 B; sha `f157e654…c08c0`; blob `cbcc1814…`; tracked/clean; quoted L1–L24 | ✅ L1–L9 of this report are identical to the first nine lines of that block |
| `plans/work-p5-evidence-index-stale-rows-verify-s24.md` | C6 file present/tracked (as recorded there) | ✅ path exists, tracked |
| `phase5-results/INDEX.md` row 6 | C6 evidence present | ✅ (INDEX rows are known to lag; the file itself is the source of truth) |

No document states a different size or hash for this path. The constants L2/L4–L9 record the file's own
capture metadata; they were **not** recomputed here.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cat -A`, `grep -n`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L1–L9 (668 bytes, including the 25-column label padding and the 80-`=` rules); it was not retyped from
  memory.
- No test, build, benchmark or gate was run; the recorded pytest command and its captured times were
  **not** re-executed.

Only `plans/work-p5-c6-l1-9-be-s26.md` was written. No source, plan, review, decision or evidence file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-9-be-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:37Z; sizes, hashes, offsets and Git states are capture-time.*
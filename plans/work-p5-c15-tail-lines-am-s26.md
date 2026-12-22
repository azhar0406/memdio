# P5-C15-TAIL-LINES-AM-S26 — last 5 lines and line count of the C15 evidence file

**Task:** record the last 5 lines verbatim, and the line count, of
`phase5-results/c15-parity-doc-set-equality.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T16:44Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 1. Result

| Item | Value |
|---|---|
| File | `phase5-results/c15-parity-doc-set-equality.txt` |
| **Line count (`wc -l`)** | **41** |
| Size (`wc -c`) | **2,342 bytes** |
| Final newline | **present** — the file ends after L41 with a single `\n`; 41 `\n` bytes, 0 `\r` |
| **Last 5 lines** | **L37–L41** |
| Last-line range | L37 = `    (no output — empty match set)` … L41 = `files in both directions; no "approximate parity" wording in PARITY.md.` |
| Byte span of the tail block | 0-based **2,075 → 2,342 exclusive** (L37 content starts at 2,075; the closing LF is byte 2,341) |
| Tail block size | **267 bytes** = 262 content bytes + 5 LFs; **258 characters** |
| Non-ASCII inside the tail | **2** em dashes `—` (U+2014, 3 bytes each) at L37 and L40 — together the +4 bytes over 258 chars |

## 2. Last 5 lines, verbatim (L37–L41; `tail -5`)

```text
    (no output — empty match set)
Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)

Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
files in both directions; no "approximate parity" wording in PARITY.md.
```

The third of the five lines is **empty** (L39) — a blank separator between the forbidden-wording grep
block and the verdict. It is a real newline-terminated line, so it counts in `wc -l` and in “last 5
lines”. If “last 5 lines” is instead read as the last 5 **non-empty** lines, they are **L36, L37, L38,
L40, L41** (L36 = `Forbidden-wording grep output:`). Both readings are recorded here; no text is
elided.

`tail -5` output was byte-checked: `cat -A` shows each line ending in `$` (LF) and the em dashes as
`M-bM-^@M-^T` (UTF-8 `E2 80 94`), confirming the transcription above.

## 3. Per-line measurements of the tail

| Line | Characters | Bytes | Trailing whitespace | Byte offset (0-based) | Text |
|---:|---:|---:|---|---|---|
| 37 | 33 | **35** | none | 2,075–2,109 (LF at 2,110) | `    (no output — empty match set)` |
| 38 | 67 | 67 | none | 2,111–2,177 (LF at 2,178) | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| 39 | 0 | 0 | — | LF at 2,179 | *(empty line)* |
| 40 | 87 | **89** | none | 2,180–2,268 (LF at 2,269) | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` |
| 41 | 71 | 71 | none | 2,270–2,340 (LF at 2,341) | `files in both directions; no "approximate parity" wording in PARITY.md.` |
| **∑** | **258** | **262** (+5 LF = 267) | 0 | 2,075–2,341 | |

Lines 37 and 40 are the only byte-expanding tail lines (33→35 and 87→89), each because of one 3-byte em
dash. The whole file contains **4** non-ASCII code points: those 2 em dashes plus 2 intersection signs
`∩` (U+2229) at L12 and L29 — both of the latter are **outside** the tail. Line 41 is the final line and
ends `PARITY.md.` + `\n`; there is no trailing blank line, so L41 is genuinely the last line (no phantom
42nd line).

## 4. File identity (live, read-only)

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size / lines | **2,342 B** / **41** (`wc -c` / `wc -l`) |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** |
| MD5 | `62e03dbd7eb4a2488f489b300f186d7e` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit **`dfdef82`** (2026-12-17T08:28:07Z) |
| HEAD blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| mtime / birth / mode | `2026-12-16 18:45:20.384127561Z` / `2026-12-16 18:18:52.565051848Z` / `644` |
| Snapshot manifest (`source-snapshot-final-s24`) | two entries, both `size 2342`, `sha256 5d62a968…0f3df`, `mode 0o644`, `origin untracked` (capture-time), one at the canonical path and one under the embedded s24 tree |

The recorded UTC in the header (L25 `2026-12-16T18:45:12Z`) is 8 s before the mtime and 26 min 20 s
after the file's birth (18:18:52.565Z) — consistent with a file created earlier and completed at
18:45:20Z.

## 5. Cross-checks against prior documents

| Document | Claim | Live agreement |
|---|---|---|
| `plans/work-p5-c15-lines-s26.md:14–15` | **41** lines / **2,342** B | ✅ matches |
| `plans/work-p5-c15-lastline-s26.md:17,23–32` | 41 lines, ends with `\n`; quotes L36–L41 (one line wider than this tail) | ✅ its `:27–31` block equals this file's L37–L41 exactly, preceded by L36 |
| `plans/work-p5-c10-c15-verify-fix-s26.md:43,66` | 41 lines / 2,342 B / `5d62a968…` | ✅ matches |
| `plans/work-p5-c15-criteria-exact-aa-s26.md:91` | 2,342 B / 41 lines / same SHA-256 and MD5 | ✅ matches |
| `plans/work-p5-c15-verdict-verify-y-s26.md:13` | 41 lines / 2,342 B, tracked clean | ✅ matches |
| `phase5-results/INDEX.md:25` (row 15) | “**PRESENT, INCOMPLETE HEADER** … Untracked … Missing tool version/host/UTC header” | ❌ **stale** — file is tracked/clean, and L23–L25 carry tool versions, host and UTC; already recorded as a stale index row by `plans/work-p5-index-refresh-s25.md:82` |

No document claims a different line count (no 40/42-line variant found); the only inconsistency is the
INDEX row quoted above, which is an index-maintenance defect, not a property of this file.

## 6. Scope and method

- Read-only commands: `wc -l -c`, `ls -l`, `sha256sum`, `md5sum`, `stat`, `cat -n`, `tail -5`,
  `cat -A`, `grep`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1 -- <path>`, plus
  byte-level `split(b'\n')`, per-line character/byte counts, codepoint census and offset arithmetic with
  `.venv/bin/python`.
- The file was read statically; neither of its two recorded commands was re-executed.
- No external archives or backups were consulted.

## 7. Read-only statement

Only `plans/work-p5-c15-tail-lines-am-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; no test, build or benchmark was executed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:44Z; line counts, offsets and sizes are capture-time.*
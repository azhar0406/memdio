# WORK — C9 command, exit and output lines quoted verbatim with counts (s26-Y)

**Task:** quote the c9 command line, exit line and output lines verbatim, with counts.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; the recorded grep was **not** re-run; no test or benchmark run.

**Capture:** 2026-12-17T16:05:22Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); at verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c9-no-tolerance-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | 720 B / 13 lines (`wc -l` = 13 = `splitlines()` = 13; newline-terminated) |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-16T18:45:20Z / `b191395581c1384684454a8bb4db1d6709346e85` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 3 non-ASCII bytes (all in L13's em dash), no trailing whitespace |

## Verbatim quotes with counts

Line numbers are added only for display; each quoted line below was diffed byte-exact against the
source `splitlines()`. Byte counts are UTF-8 bytes of the line content, **excluding** the LF.

### Command line — 1 line (L2, 173 B)

L1 is the label `Exact command (run from /home/node/work/memdio):` (48 B). The command itself:

```
 2|    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
```

L2 has exactly **4 leading spaces** before the `!`. Stripped of the indent, the command is
byte-identical to criterion 9 at `plans/phase5-exit-criteria.md:13`. The leading `!` is Bash
negation: exit 0 means the inner grep found **no** matches (the inner grep alone would exit 1).

### Exit line — 1 line (L11, 55 B)

```
11|Exit code: 0 (expected: inverted grep found no matches)
```

### Output lines — 2 lines (L12 = 7 B, L13 = 35 B; 42 B total)

```
12|Output:
13|    (no output — empty match set)
```

L13 has exactly **4 leading spaces** then `(no output — empty match set)` with an em dash
(U+2014, 3 UTF-8 bytes). There is no other output: the "empty match set" is one display line, not
zero lines.

## Counts summary

| Group | Lines | Line numbers | Bytes (content) |
|---|---:|---|---:|
| Command line | 1 | L2 | 173 |
| Exit line | 1 | L11 | 55 |
| Output lines | 2 | L12–L13 | 42 (7 + 35) |
| **Requested total** | **4** | L2, L11, L12, L13 | **270** |

Whole file: **13 lines / 720 bytes**. Byte accounting: the 13 line contents sum to 707 B, plus 13
LF bytes = **720 B**, exactly the file size. The quoted 4 lines (270 B) are a byte-exact subset;
the other 9 lines are the label/header (L1, L3–L5), blank separators (L6, L10) and scope note
(L7–L9).

## Consistency with existing reports

- `work-p5-c9-command-line-w-s26.md` quotes the same L2 command and L11 exit;
  `work-p5-c9-evidence-header-b-s26.md` verifies L2 (4-space indent, byte-identical to criterion 9),
  L11 `Exit code: 0 (expected: inverted grep found no matches)` and L13 `(no output — empty match set)`,
  and records that the negated grep re-runs to exit 0 / the inner grep to exit 1.
- `work-p5-c9-approval-status-s26.md:34`, `work-p5-c9-final-approval-s26.md:29`,
  `work-p5-evidence-index-stale-rows-s24.md:32`, `work-p5-index-refresh-s25.md:78` and
  `work-p5-exit-code-consistency-s24.md:66,133` all record the same command/exit/output with the
  exit cited at `:11` and empty output at `:13`.
- Identity (720 B / 13 L / sha `a3e5cb74…`, tracked-clean, mtime 18:45:20Z) matches the s26-Q
  memory note and `work-p5-c9-claims-s26.md:22`, `work-p5-c9-evidence-count-s26.md:219`.

No discrepancy found.

**Caveat:** as with the C11 analog, a leading `!` can mask a grep error (exit 2 → 0); stderr was
not captured in the file, so the artifact alone cannot exclude that. The empty stdout is, however,
consistent with "no matches", and the documented inner-grep re-run produced exit 1 with 0 bytes.
The grep was **not** re-run in this read-only task.

## Verdict

Verbatim, byte-exact quotes with counts: command line **L2 (173 B, 1 line, 4-space indent)**, exit
line **L11 (55 B, `Exit code: 0 (expected: inverted grep found no matches)`)**, output lines
**L12 `Output:` (7 B) and L13 `    (no output — empty match set)` (35 B)** — 4 lines / 270 B in
total within a 13-line / 720-B file (SHA-256 `a3e5cb74…d09e1d`, tracked-clean at `dfdef82`). This
was a read-only quote and count — no grep re-run, test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-command-exit-verify-y-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing); neither was made here.

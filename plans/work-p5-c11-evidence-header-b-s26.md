# P5-C11-EVIDENCE-HEADER-B-S26 — C11 evidence header & exit line (live)

**Task:** Verify the header (command / tool / host / UTC) and exit line in
`phase5-results/c11-no-conditional-ecc-grep.txt` live.
**Mode:** READ-ONLY. No source, plan, decision, index, evidence or fixture file was edited; no Git
mutation; no benchmark. The C11 grep was re-run (read-only scan). Reads used `nl`, `sed`, `grep`,
`wc`, `sha256sum`, `stat`, `git status/ls-files/rev-parse`, `os-release`/`uname` only.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**All C11 header lines and the exit marker reproduce live.** The evidence file is 399 B / 9 lines,
SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, tracked and clean (blob
`004f8a83…`), and its header carries the four required fields. The recorded command is byte-identical
to criterion 11 at `plans/phase5-exit-criteria.md:15`. Running the recorded command, the raw inner
`grep` finds no `except ImportError` in `memdio/core/encoder.py` (exit 1); the negated criterion
(`!`) proof exits **0**, exactly as the marker states.

## 1. Evidence file identity

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes / lines | 399 B / 9 (LF, ends with `\n`) |
| SHA-256 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd` |
| Tracked / clean | yes; `git status --porcelain -- <path>` empty |

## 2. Header lines (1–5) — all four fields present

| Line | Content | Requirement |
|---|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` | command label ✓ |
| 2 | `! grep -n 'except ImportError' memdio/core/encoder.py` | criterion-11 command ✓ |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | tool versions ✓ |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | host OS ✓ |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` | UTC timestamp ✓ |

## 3. Header cross-check vs live tooling

| Field | Recorded | Live | Match |
|---|---|---|:---:|
| Tool version | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release` | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✓ |
| Host OS | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; `uname -sr` = `Linux 7.0.0-38-generic` | ✓ |

The criterion-11 command in the header is byte-identical to
`plans/phase5-exit-criteria.md:15` — "No conditional ECC wire-format path remains …
`! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 … **Local-only.**"

## 4. Exit marker (lines 7–9) — verified live

```
7: Exit code: 0 (expected: inverted grep found no matches)
8: Output:
9:     (no output — empty match set)   (one em dash U+2014, confirmed)
```

**Live re-run of the criterion-11 proof command** (the negated form):

- Raw inner `grep -n 'except ImportError' memdio/core/encoder.py` → exit **1** (no match, empty output).
- Negated proof `! grep -n 'except ImportError' memdio/core/encoder.py` → exit **0** — exactly the
  marker's stated result. The "inverted grep found no matches" claim is therefore correct.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision, index or evidence file was modified; no Git-mutating command was run; no
test or benchmark was executed.

## 6. Conclusion

The C11 header lines (command, tool version, host OS, UTC) are all present and match live tooling; the
command is byte-identical to criterion 11; and the exit marker `Exit code: 0 …` is confirmed by a live
re-run — the inverted grep over `memdio/core/encoder.py` finds no `except ImportError`, so the
criterion-11 proof exits 0 with an empty match set. Header lines and exit marker are accurate.

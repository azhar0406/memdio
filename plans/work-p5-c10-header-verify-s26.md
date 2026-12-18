# P5-C10-HEADER-VERIFY-S26 — C10 header lines & exit marker (live)

**Task:** Verify the C10 evidence header lines and exit marker in
`phase5-results/c10-no-pymc-grep.txt` live.
**Mode:** READ-ONLY. No source, plan, decision, index or evidence file was edited; no Git-mutating
command; no benchmark. The C10 grep was re-run (read-only scan). Reads used `nl`, `sed`, `grep`,
`od`, `wc`, `sha256sum`, `stat`, `git status/rev-parse`, in-memory Python only.
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

**All C10 header lines and the exit marker reproduce live.** The header carries the four required
fields (command, tool version, host OS, UTC timestamp), its command is byte-identical to criterion 10 at
`plans/phase5-exit-criteria.md:14`, and the exit marker `Exit code: 0 (expected: inverted grep found no
matches)` is confirmed by a live re-run of the criterion-10 proof command, which exits 0 with an empty
match set.

## 1. Evidence file identity

| Property | Live value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Bytes / lines | 447 B / 9 lines (LF only, ends with `\n`) |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Mode / mtime | 644 / 2026-12-16 18:45:20Z |
| Git | tracked, worktree clean (`git status --porcelain -- <path>` empty) |

## 2. Header lines (lines 1–5)

| Line | Content | Requirement |
|---|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` | command label ✓ |
| 2 | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | criterion-10 command ✓ |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | tool versions ✓ |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | host OS ✓ |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` | UTC timestamp ✓ |

All four fields present; the header is complete.

## 3. Header cross-check vs live tooling

| Header field | Recorded | Live | Match |
|---|---|---|:---:|
| Tool version | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✓ |
| Host OS | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; `uname -srm` = `Linux 7.0.0-38-generic x86_64` | ✓ |

The criterion-10 command in the header is byte-identical to `plans/phase5-exit-criteria.md:14`:
`` `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` ``
exits 0 (Local-only; DSP file `tests/test_rust_dsp_cross_language.py` out of scope per `decisions.md:162`).

## 4. Exit marker (lines 7–9) — verified live

```
7: Exit code: 0 (expected: inverted grep found no matches)
8: Output:
9:     (no output — empty match set)
```

`od -c` confirms line 7 is exactly `Exit code: 0 (expected: inverted grep found no matches)\n`, and
line 9's `(no output — empty match set)` contains one em dash (U+2014).

**Live re-run of the criterion-10 proof command** (the inverted form):

```
$ grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
$ echo $?          # pipeline (after DSP filter): 1, output 0 bytes
$ ! grep -rn '_PyMC' … | grep -v 'DSP'   # negated proof command
$ echo $?          # 0
```

- The raw `_PyMC` scan finds 2 hits, both DSP lines (PARITY.md:20, :46); `grep -v 'DSP'` removes them,
  leaving **0 output bytes** (pipeline exit 1).
- Negating the pipeline (`!`) yields the criterion-10 proof exit code **0** — exactly what the marker
  states. The "inverted grep found no matches" claim is therefore correct.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision, index or evidence file was modified; no Git-mutating command was run; no
test or benchmark was executed.

## 6. Conclusion

The C10 header lines (command, tool version, host OS, UTC timestamp) are all present and match live
tooling; the command is byte-identical to criterion 10; and the exit marker `Exit code: 0 …` is confirmed
by a live re-run — the inverted grep over the DSP-excluded file set finds no non-DSP `_PyMC` references,
so the criterion-10 proof exits 0 with an empty match set. Header lines and exit marker are accurate.

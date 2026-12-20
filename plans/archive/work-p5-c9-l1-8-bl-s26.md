# P5-C9-L1-8-BL-S26 — Lines 1–8 (verbatim) of `c9-no-tolerance-grep.txt`

**Task:** Quote lines 1–8 of `phase5-results/c9-no-tolerance-grep.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **13 lines / 720 bytes**, SHA-256 `a3e5cb74…09e1d`, tracked and clean (HEAD blob
`b1913955…`). Lines 1–8 (8 lines) are the header of a criterion-9 grep evidence record: the command
label (line 1), the exact `grep -rnE` command with its no-tolerance regex and test-file scope (line 2),
the tool versions (line 3), the host OS (line 4), the UTC timestamp (line 5), a blank line (line 6), and
the opening two lines of the `Scope:` block that cites `phase5-exit-criteria.md` and the
`decisions.md` supervisor decision (lines 7–8). The window is **pure ASCII** (verified with
`grep -P '[^\x00-\x7F]'`). Note that line 2 begins with a literal `!` character (a shell history-expansion
marker preserved in the record).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size (bytes) | 720 |
| Lines (`wc -l`) | 13 |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c9-no-tolerance-grep.txt` | 13 |
| Bytes | `wc -c c9-no-tolerance-grep.txt` | 720 |
| SHA-256 | `sha256sum c9-no-tolerance-grep.txt` | `a3e5cb74…09e1d` |

## Lines 1–8 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | *(blank)* |
| 7 | `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the` |
| 8 | `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py` |

Raw verbatim (no prefix):

```
Exact command (run from /home/node/work/memdio):
    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
```

## Notes on the window

- **Line 1** — the command label (`Exact command (run from /home/node/work/memdio):`).
- **Line 2** — the exact `grep -rnE` command. Its regex is `pytest\.approx|max_diff *<|1e-[0-9]`
  (no-tolerance tolerances: approximate equality, `max_diff < N`, and scientific-notation thresholds),
  and its file scope spans the parity test modules plus `memdio-rs/tests/byte_parity.rs`. The line
  begins with a literal `!` marker.
- **Line 3** — tool versions: GNU grep 3.8, GNU bash 5.2.15(1).
- **Line 4** — host OS: Debian GNU/Linux 12 (bookworm), kernel 7.0.0-38-generic x86_64.
- **Line 5** — UTC timestamp: 2026-12-16T18:45:09Z.
- **Line 6** — blank.
- **Lines 7–8** — the `Scope:` block opening: the verbatim criterion-9 file set per
  `plans/phase5-exit-criteria.md` and the `decisions.md` (2026-12-13) supervisor decision, naming
  `tests/test_rust_dsp_cross_language.py`.

## Non-ASCII check

`sed -n '1,8p' c9-no-tolerance-grep.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window is pure
ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-` escape
sequences).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 1–8 of `c9-no-tolerance-grep.txt` (720 B / 13 L, tracked and clean, blob `b1913955…`) are quoted
verbatim above. This 8-line window is the grep-evidence header: the command label, the exact
`grep -rnE` no-tolerance command (regex `pytest\.approx|max_diff *<|1e-[0-9]` over the parity test
modules and `byte_parity.rs`), GNU grep 3.8 / bash 5.2.15, the Debian 12 host, the
2026-12-16T18:45:09Z timestamp, and the opening of the `Scope:` block citing `phase5-exit-criteria.md`
and the `decisions.md` supervisor decision. The window is pure ASCII.

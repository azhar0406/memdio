# P5-C9-HEADER-LINES-Q-S26 — Verbatim lines 1-12 of `phase5-results/c9-no-tolerance-grep.txt`, live field verification

**Task:** Print lines 1-12 of `phase5-results/c9-no-tolerance-grep.txt` verbatim, verify the
tool / host / UTC / exit fields live, and record size + sha256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. The recorded criterion-9 grep was re-run (read-only scan over the criterion-9 file set);
no test or benchmark was executed. Reads used `nl`, `wc`, `sha256sum`, `grep`, `sed`, `stat`, and
`git ls-files/--error-unmatch/status/rev-parse` plus `grep --version`/`uname`/`os-release`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file's header lines 1-5 and exit line (11) reproduce live. Tool, host, and the inverted-grep exit
code all match the recorded values exactly; the recorded UTC timestamp is a historical field (the file
was produced 2026-12-16, ~11 s before its own mtime). Size and SHA-256 are reproduced.

## 1. Verbatim content — lines 1-12

```
1  Exact command (run from /home/node/work/memdio):
2      ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
3  Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4  Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5  UTC timestamp: 2026-12-16T18:45:09Z
6
7  Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
8  supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
9  is out of scope and was not scanned.
10
11 Exit code: 0 (expected: inverted grep found no matches)
12 Output:
```

(Line 13 is `    (no output — empty match set)`.)

## 2. Identity

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size (bytes) | 720 |
| Lines | 13 (`wc -l`) |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85` |
| Tracked / clean | yes / 0 changes |

## 3. Field verification vs live

| Line | Field | Recorded | Live | Match |
|---|---|---|---|:---:|
| 3 | Tool version | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | `grep (GNU grep) 3.8`; `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✓ |
| 4 | Host OS | `Debian GNU/Linux 12 (bookworm)`, `Linux 7.0.0-38-generic x86_64` | `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; `uname -sr` = `Linux 7.0.0-38-generic`; `uname -m` = `x86_64` | ✓ |
| 5 | UTC timestamp | `2026-12-16T18:45:09Z` | historical — file mtime `2026-12-16 18:45:20Z` (recorded run ~11 s before mtime) | historical |
| 11 | Exit code | `0` — "inverted grep found no matches" | re-run of the recorded `grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …` finds **no matches** (plain exit 1 → negated **exit 0**) | ✓ |

The recorded command was re-run verbatim over the criterion-9 file set
(`tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
memdio-rs/tests/byte_parity.rs`); it returns no matches, so the inverted proof exits 0 exactly as
stated.

## 4. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file under `phase5-results` was created, moved, deleted, or
modified; no Git-mutating command was run; no test or benchmark was executed (the grep was a plain
read-only scan over existing files). The only new artifact is this report.

## Conclusion

Lines 1-12 of `phase5-results/c9-no-tolerance-grep.txt` are reproduced verbatim above. The tool field
(`grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release`), host field (`Debian GNU/Linux 12 (bookworm),
Linux 7.0.0-38-generic x86_64`), and the inverted-grep exit code (`0` — no matches) all match live; the
UTC timestamp is a historical field from 2026-12-16. The file is **720 B / 13 lines**,
SHA-256 `a3e5cb74…09e1d`, tracked and clean.

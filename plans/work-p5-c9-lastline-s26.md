# P5-C9-LASTLINE-S26 — C9 evidence file last lines and exit marker

## Task
Record the last lines and exit marker of the C9 evidence file and write this report. Read-only; no source/plan/decision/evidence file edits.

## Files examined
- `phase5-results/c9-no-tolerance-grep.txt` (720 B, 13 lines, mtime 2026-12-16 18:45:20.384127561 +0000, sha256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`)
- `plans/phase5-exit-criteria.md` (criterion 9, L13)
- `phase5-results/INDEX.md` (rows/lines 5, 19, 40, 51, 55, 66, 79)

## Git state
- `git status --short phase5-results/c9-no-tolerance-grep.txt` → empty (clean; no changes).
- `git ls-files phase5-results/c9-no-tolerance-grep.txt` → lists the path (tracked).
- `git log --oneline -1 -- phase5-results/c9-no-tolerance-grep.txt` → `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` (HEAD, clean working tree).

Note: `phase5-results/INDEX.md` line 19/line 66 records c9 as **untracked** with a "wrong command" and "Re-run needed"; that is stale relative to the working tree: the file is tracked at HEAD dfdef82 and its contents match the criterion-9 verbatim grep. Do not rely on the INDEX row as ground truth; the file on disk is authoritative.

## Last lines (verbatim, lines 11–13)
```
Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```
Exit marker: line 11 — `Exit code: 0 (expected: inverted grep found no matches)`.

## Evidence detail
- Line 1: `Exact command (run from /home/node/work/memdio):`
- Line 2: `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
- Lines 3–5: `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` / `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` / `UTC timestamp: 2026-12-16T18:45:09Z`
- Lines 7–9: scope note — verbatim criterion-9 file set per `plans/phase5-exit-criteria.md` and the supervisor decision in `decisions.md` (2026-12-13); `tests/test_rust_dsp_cross_language.py` is out of scope and was not scanned.
- Lines 11–13: exit marker + empty output (as above).

## Comparison with criterion 9 (plans/phase5-exit-criteria.md L13)
- The file's command is exactly the criterion-9 proof command: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` (inverted grep, correct file set). The evidence is consistent with criterion 9.
- Git state: tracked and clean at HEAD dfdef82 — not pending an untracked re-run based on this file.

## Caveats
- No acceptance-grade fresh re-run was performed in this task; this is a read-only record of the on-disk evidence file, not a rerun.
- The INDEX.md row 19 / line 66 "untracked / wrong command / re-run needed" is stale and should be reconciled by the owner.

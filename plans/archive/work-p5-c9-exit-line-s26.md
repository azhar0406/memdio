# P5-C9-EXIT-LINE-S26 — C9 evidence file exit line number and text

## Task
Record the exit line number and text in the C9 evidence file. Read-only; no source/plan/decision/evidence file edits.

## File examined
- `phase5-results/c9-no-tolerance-grep.txt` (720 B, 13 lines, mtime 2026-12-16 18:45:20.384127561 +0000, sha256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`)
- `plans/phase5-exit-criteria.md` (criterion 9, L13)
- `phase5-results/INDEX.md` (row 19 / line 66: c9 listed as untracked / "wrong command" / "Re-run needed" — stale; the on-disk file's command is the verbatim criterion-9 inverted grep; see caveat)

## Git state
- `git status --short phase5-results/c9-no-tolerance-grep.txt` → empty (clean; no changes).
- `git ls-files phase5-results/c9-no-tolerance-grep.txt` → lists the path (tracked).
- `git log --oneline -1 -- phase5-results/c9-no-tolerance-grep.txt` → `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`
- HEAD is `e1b9066` on branch `phase5-parity`; the file was last committed at `dfdef82`.

## Exit line (verbatim, line 11)
```
Exit code: 0 (expected: inverted grep found no matches)
```
- **Line number: 11** of 13.
- Exact text: `Exit code: 0 (expected: inverted grep found no matches)` followed by a single newline (`$` in cat -A confirms end of line, no trailing spaces).

## Lines 1–13 (recorded for context)
1. `Exact command (run from /home/node/work/memdio):`
2. `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
3. `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`
4. `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`
5. `UTC timestamp: 2026-12-16T18:45:09Z`
6. (blank)
7. `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the`
8. `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py`
9. `is out of scope and was not scanned.`
10. (blank)
11. `Exit code: 0 (expected: inverted grep found no matches)`
12. `Output:`
13. `    (no output — empty match set)`

Note: line 13 contains a U+2014 em dash (`—`) in `(no output — empty match set)` (confirmed via `cat -A` / `file`).

## What the exit code means
The command on line 2 is an inverted grep (`! grep -rnE ...`). The exit line asserts the inverted grep found no matches, so the recorded exit is 0 — consistent with "expected: inverted grep found no matches". The file asserts, not proves, this; it is a historical evidence log.

## Comparison with criterion 9 (plans/phase5-exit-criteria.md L13)
- The file's command is exactly the criterion-9 proof command (inverted grep, correct file set per the recorded supervisor decision).
- Git state: tracked and clean at HEAD dfdef82.

## Caveats
- No acceptance-grade fresh re-run was performed in this task; this is a read-only record of the on-disk evidence file, not a re-run.
- The INDEX.md row (line 19 / line 66) says c9 is untracked / "wrong command" / "Re-run needed" — that is stale relative to the working tree: the file is tracked at HEAD dfdef82 and its contents match the criterion-9 verbatim grep. Do not rely on the INDEX row as ground truth; the file on disk is authoritative for this record.
- This task records the exit line only; the preceding P5-C9-LASTLINE-S26 record covers lines 11–13 and the exit marker at line 11 — those agree with this record.

# P5-C1-L1-26-CP-S26 — Lines 1–26 (verbatim) of `c1-goldens-check.txt`

**Task:** Quote lines 1–26 of `phase5-results/c1-goldens-check.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…b739`, tracked and clean (HEAD blob
`4dea9ae1…`). Lines 1–26 (26 lines) are the **header and provenance block** of the golden-vectors
evidence record. They comprise: the `=` rule (line 1); the criterion title (line 2, carrying an em
dash); the evidence-file line (line 3); the host/OS line (line 4); the UTC-timestamp line (line 5,
carrying an en dash between the start/end stamps); the repository line (line 6, carrying a middle dot
between repo path and branch); the HEAD line (line 7, full SHA); and the "Dirty state" note
(lines 8–26) — an `WORKTREE DIRTY at run time — \`git status --porcelain\` showed` opening (line 8,
carrying an em dash), the entry counts (line 9), a three-line explanation (lines 10–12), the list of
13 modified tracked files (lines 13–24), and the closing two-line conclusion (lines 25–26, ending in
`clean-HEAD claim.`). The window **contains non-ASCII**: an em dash (U+2014) on lines 2 and 8, an en
dash (U+2013) on line 5, and a middle dot (U+00B7) on line 6.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size (bytes) | 3,003 |
| Lines (`wc -l`) | 51 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c1-goldens-check.txt` | 51 |
| Bytes | `wc -c c1-goldens-check.txt` | 3,003 |
| SHA-256 | `sha256sum c1-goldens-check.txt` | `68f5344e…b739` |

## Lines 1–26 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `================================================================================` |
| 2 | `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` |
| 3 | `Evidence file : phase5-results/c1-goldens-check.txt` |
| 4 | `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` |
| 6 | `Repository    : /home/node/work/memdio · branch phase5-parity` |
| 7 | `                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` |
| 8 | `Dirty state   : WORKTREE DIRTY at run time — \`git status --porcelain\` showed` |
| 9 | `                63 entries just before the run and 72 while composing this file` |
| 10 | `                (the difference is evidence files created this session). Of` |
| 11 | `                those entries, 13 are modified tracked files:` |
| 12 | `                  .github/workflows/parity.yml` |
| 13 | `                  memdio-rs/src/dsp.rs` |
| 14 | `                  memdio-rs/src/lib.rs` |
| 15 | `                  memdio-rs/tests/byte_parity.rs` |
| 16 | `                  memdio-rs/tests/gen_parity_goldens.py` |
| 17 | `                  plans/phase5-test-mapping.md` |
| 18 | `                  scripts/phase5_verify.sh` |
| 19 | `                  status.md` |
| 20 | `                  tests/_parity_native.py` |
| 21 | `                  tests/test_codec_determinism.py` |
| 22 | `                  tests/test_loader_pipeline_parity.py` |
| 23 | `                  tests/test_native_python_byte_parity.py` |
| 24 | `                  tests/test_parity_native_locator.py` |
| 25 | `                This evidence describes exactly that dirty state; it is not a` |
| 26 | `                clean-HEAD claim.` |

Raw verbatim (no prefix):

```
================================================================================
CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
Evidence file : phase5-results/c1-goldens-check.txt
Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
Repository    : /home/node/work/memdio · branch phase5-parity
                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)
Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed
                63 entries just before the run and 72 while composing this file
                (the difference is evidence files created this session). Of
                those entries, 13 are modified tracked files:
                  .github/workflows/parity.yml
                  memdio-rs/src/dsp.rs
                  memdio-rs/src/lib.rs
                  memdio-rs/tests/byte_parity.rs
                  memdio-rs/tests/gen_parity_goldens.py
                  plans/phase5-test-mapping.md
                  scripts/phase5_verify.sh
                  status.md
                  tests/_parity_native.py
                  tests/test_codec_determinism.py
                  tests/test_loader_pipeline_parity.py
                  tests/test_native_python_byte_parity.py
                  tests/test_parity_native_locator.py
                This evidence describes exactly that dirty state; it is not a
                clean-HEAD claim.
```

## Notes on the window

- **Line 1** — the `=` rule opening the record.
- **Line 2** — the criterion title `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)`; the dash between
  `1` and `GOLDEN` is an em dash (U+2014, shown `M-bM-^@M-^T` under `cat -A`).
- **Line 3** — the evidence-file path.
- **Line 4** — the host/OS line (`Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`).
- **Line 5** — the UTC-timestamp line; the separator between the start and end stamps is an en dash
  (U+2013, shown `M-bM-^@M-` under `cat -A`), not an em dash or ASCII hyphen.
- **Line 6** — the repository line; the separator between the repo path and the branch is a middle dot
  (U+00B7, shown `M-bM-7` under `cat -A`), not a hyphen or ASCII dot.
- **Line 7** — the HEAD line carrying the full SHA `64fae9be3e4e729893fcbe87dc66d3e42e71062e`,
  indented 16 spaces to align under the metadata labels.
- **Line 8** — the "Dirty state" opening: `WORKTREE DIRTY at run time — \`git status --porcelain\`
  showed`; the dash after `run time` is an em dash (U+2014), and the backticks around the git command
  are ASCII.
- **Lines 9–11** — the entry-count explanation (63 before the run, 72 while composing; 13 modified
  tracked files).
- **Lines 12–24** — the 13 modified tracked files, each indented 18 spaces under the list:
  `.github/workflows/parity.yml`, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`,
  `memdio-rs/tests/byte_parity.rs`, `memdio-rs/tests/gen_parity_goldens.py`, `plans/phase5-test-mapping.md`,
  `scripts/phase5_verify.sh`, `status.md`, `tests/_parity_native.py`, `tests/test_codec_determinism.py`,
  `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`,
  `tests/test_parity_native_locator.py`.
- **Lines 25–26** — the two-line conclusion of the "Dirty state" note, ending in `clean-HEAD claim.`
  (line 26, indented 16 spaces).

## Non-ASCII inventory (window L1–26)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 2, 8 |
| U+2013 | EN DASH `–` | 5 |
| U+00B7 | MIDDLE DOT `·` | 6 |

Under `cat -A` the em dash renders as `M-bM-^@M-^T` (UTF-8 E2 80 94), the en dash as `M-bM-^@M-` (UTF-8
E2 80 93), and the middle dot as `M-bM-7` (UTF-8 C2 B7).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–26 of `c1-goldens-check.txt` (3,003 B / 51 L, tracked and clean, blob `4dea9ae1…`) are quoted
verbatim above. This 26-line window is the record's header and provenance block: the `=` rule, the
criterion title (em dash), evidence-file, host/OS, UTC-timestamp (en dash), repository (middle dot),
HEAD line, and the "Dirty state" note — its opening (`WORKTREE DIRTY at run time —`, em dash), entry
counts, three-line explanation, the 13 modified tracked files, and the two-line conclusion ending in
`clean-HEAD claim.`. Non-ASCII in the window: em dash (U+2014, lines 2 and 8), en dash (U+2013, line
5), and middle dot (U+00B7, line 6).

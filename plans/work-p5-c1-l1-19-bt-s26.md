# P5-C1-L1-19-BT-S26 — Lines 1–19 (verbatim) of `c1-goldens-check.txt`

**Task:** Quote lines 1–19 of `phase5-results/c1-goldens-check.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers), a
Python UTF-8 scan for non-ASCII code points, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…b739`, tracked and clean (HEAD blob
`4dea9ae1…`). Lines 1–19 (19 lines) are the **header block** of the criterion-1 golden-vectors evidence
record. Line 1 is a 80-char rule (`====…`); line 2 is the title `CRITERION 1 — GOLDEN VECTORS STABLE
(no drift)`; line 3 names the evidence file; line 4 gives the host OS; line 5 the UTC start–end window;
line 6 the repository + branch; line 7 the full HEAD SHA; line 8 opens the "Dirty state" note (the run
time was a dirty tree); lines 9–11 quantify the dirty tree (63 entries before, 72 while composing) and
state that 13 tracked files were modified; and lines 12–19 list those 13 modified files, of which the
first eight are shown here (`.github/workflows/parity.yml`, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`,
`memdio-rs/tests/byte_parity.rs`, `memdio-rs/tests/gen_parity_goldens.py`, `plans/phase5-test-mapping.md`,
`scripts/phase5_verify.sh`, `status.md`). This window **contains non-ASCII** characters: em dash (—, U+2014),
en dash (–, U+2013), and middle dot (·, U+00B7).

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

## Lines 1–19 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `================================================================================` |
| 2 | `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` |
| 3 | `Evidence file : phase5-results/c1-goldens-check.txt` |
| 4 | `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` |
| 6 | `Repository    : \`/home/node/work/memdio\` · branch phase5-parity` |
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
```

## Notes on the window

- **Line 1** — an 80-character `=` rule separating the header from the body.
- **Line 2** — the title; the separator between `CRITERION 1` and `GOLDEN VECTORS STABLE` is an em dash
  (U+2014).
- **Line 3** — the evidence-file reference.
- **Line 4** — host OS: Debian GNU/Linux 12 (bookworm), kernel 7.0.0-38-generic x86_64.
- **Line 5** — UTC window: 2026-12-17T03:23:47Z (start) → 2026-12-17T03:23:59Z (end); the dash between
  `start` and `(end)` is an en dash (U+2013).
- **Line 6** — repository `/home/node/work/memdio` and branch `phase5-parity`; the two `·` separators are
  middle dots (U+00B7).
- **Line 7** — the full HEAD SHA `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
- **Line 8** — the "Dirty state" note: the tree was dirty at run time; `git status --porcelain` is quoted
  in backticks; the dash after "run time" is an em dash (U+2014).
- **Lines 9–11** — the dirty-tree quantification (63 entries before the run, 72 while composing) and the
  statement that 13 tracked files were modified.
- **Lines 12–19** — the first eight of the 13 modified files, each indented 18 spaces:
  `.github/workflows/parity.yml`, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`,
  `memdio-rs/tests/byte_parity.rs`, `memdio-rs/tests/gen_parity_goldens.py`,
  `plans/phase5-test-mapping.md`, `scripts/phase5_verify.sh`, `status.md`.

## Non-ASCII inventory (window L1–19)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 2, 8 |
| U+2013 | EN DASH `–` | 5 |
| U+00B7 | MIDDLE DOT `·` | 6 |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 1–19 of `c1-goldens-check.txt` (3,003 B / 51 L, tracked and clean, blob `4dea9ae1…`) are quoted
verbatim above. This is the file's header block: the 80-char rule, the criterion-1 title ("GOLDEN
VECTORS STABLE (no drift)"), the evidence-file reference, host OS, the UTC start–end window, the
repository/branch, the full HEAD SHA, the "Dirty state" note (dirty tree at run time), and the opening of
the modified-files list (first eight of thirteen: `parity.yml`, `dsp.rs`, `lib.rs`, `byte_parity.rs`,
`gen_parity_goldens.py`, `phase5-test-mapping.md`, `phase5_verify.sh`, `status.md`). Non-ASCII in the
window: em dash (U+2014), en dash (U+2013), and middle dot (U+00B7).

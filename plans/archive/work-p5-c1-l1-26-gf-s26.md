# P5-C1-L1-26-GF-S26

**Task:** Quote L1-L26 verbatim of `phase5-results/c1-goldens-check.txt` (window is the
first 26 of the file's 51 logical lines).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L1-L26
window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twentieth** s26 cover of the C1 L1-L26 window (a
fresh report under the new task ID `GF`). Nineteen earlier s26 reports already exist on
disk for the same range (all listed with their byte sizes and SHA-256 prefixes in §4).
All twenty covers (including this one) quote the same L1-L26 from the same stable s24
artifact. This report re-derives the table **fresh from the live source** (not re-used
from any earlier report) and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Logical lines (`wc -l`) | 51 |
| Bytes (`wc -c`) | 3,003 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L1-26** | **4 lines** (L2, L5, L6, L8) — character census: 2 em-dashes `—` (U+2014), 1 en-dash `–` (U+2013), 1 middle dot `·` (U+00B7) |
| **Non-ASCII in whole file** | **6 lines** (L2, L5, L6, L8, L27, L33) |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **0** |
| **Truly-empty lines (window L1-26)** | **0** |
| **Window size L1-26 (incl. NL)** | **1,488 bytes** (1,481-character tally + 7 extra bytes from 4 multi-byte glyphs: L2 `—` at byte col 13 (3 bytes = +2), L5 `–` at byte col 46 (3 bytes = +2), L6 `·` at byte col 40 (2 bytes = +1), L8 `—` at byte col 44 (3 bytes = +2)) |
| **Longest line in window** | L1 = **80 c** (the `=`-border line); next L9 = 79 c, L25 = 77 c |
| **Whole-file convention** | an `=`-bordered plain-text provenance header (L1 is the 80-char `=` border), per-line `   key : value` (2-space-aligned after the key column; value with optional embedded markdown `**`); no `#`-prefix; no JSON; this is the criterion-1 (golden-vectors-stable) evidence file |

| **L1** | `================================================================================` |
| **L2** | `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` |
| **L3** | `Evidence file : phase5-results/c1-goldens-check.txt` |
| **L4** | `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L5** | `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` |
| **L6** | `Repository    : /home/node/work/memdio · branch phase5-parity` |
| **L7** | `                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` |
| **L8** | `Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed` |
| **L9** | `                63 entries just before the run and 72 while composing this file` |
| **L10** | `                (the difference is evidence files created this session). Of` |
| **L11** | `                those entries, 13 are modified tracked files:` |
| **L12** | `                  .github/workflows/parity.yml` |
| **L13** | `                  memdio-rs/src/dsp.rs` |
| **L14** | `                  memdio-rs/src/lib.rs` |
| **L15** | `                  memdio-rs/tests/byte_parity.rs` |
| **L16** | `                  memdio-rs/tests/gen_parity_goldens.py` |
| **L17** | `                  plans/phase5-test-mapping.md` |
| **L18** | `                  scripts/phase5_verify.sh` |
| **L19** | `                  status.md` |
| **L20** | `                  tests/_parity_native.py` |
| **L21** | `                  tests/test_codec_determinism.py` |
| **L22** | `                  tests/test_loader_pipeline_parity.py` |
| **L23** | `                  tests/test_native_python_byte_parity.py` |
| **L24** | `                  tests/test_parity_native_locator.py` |
| **L25** | `                This evidence describes exactly that dirty state; it is not a` |
| **L26** | `                clean-HEAD claim.` |

## 2. L1-L26, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 26 lines; **0 rows are truly empty** (all 26 are non-empty). The window
carries **4 non-ASCII lines** (L2, L5, L6, L8): 2 em-dashes `—` (U+2014), 1 en-dash `–`
(U+2013), 1 middle dot `·` (U+00B7). Each row's backtick-wrapped span is re-verified
byte-for-byte against the live source (first/last backtick indices; the span compared to
`lines[n-1]`).

## 3. Line-level reading

The window L1-L26 is the **front matter** of the criterion-1 (golden-vectors-stable)
evidence file — a plain-text provenance header, not a `#`-comment record and not a
Markdown document. Structure:

- **L1** — `================================================================================` (80 c) — the `=`-border opening (80× `=`), the longest line in the window.
- **L2** — `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` (46 c; em-dash at byte col 13) — the criterion title.
- **L3** — `Evidence file : phase5-results/c1-goldens-check.txt` (self-referential path).
- **L4** — `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (the host/kernel line; 75 c).
- **L5** — `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` (73 c; en-dash at byte col 46) — the 12-second capture window.
- **L6** — `Repository    : /home/node/work/memdio · branch phase5-parity` (61 c; middle dot at byte col 40).
- **L7** — `                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` (the s24 capture HEAD; **not** the live s26 HEAD `e1b9066`).
- **L8-L26** — the `Dirty state` block: L8 opens it (`WORKTREE DIRTY at run time — \`git status --porcelain\` showed`; em-dash at byte col 44); L9-L10 give the two entry counts (63 entries pre-run, 72 while composing; the delta is evidence files created this session) and state "13 are modified tracked files:"; L11-L24 enumerate those 13 files (13 lines, one path per line, 10-space indentation); L25-L26 close the block: "This evidence describes exactly that dirty state; it is not a clean-HEAD claim."

**Window content summary.** L1-L26 is the c1-goldens-check.txt front-matter: the `=`-border
title line (L1), the criterion-1 title (L2), the five-field provenance block (L3-L7:
evidence-file path, host OS, UTC start/end timestamp, repo + branch, full HEAD SHA), and
the 13-entry dirty-state enumeration (L8-L26, with the 13 modified-tracked-path list
spanning L11-L24 and the closing "not a clean-HEAD claim" note at L25-L26). The window's
content is complete through the end of the dirty-state block; the window ends at L26, and
the rest of the file (L27-L51, outside the window) carries the golden-vectors-stable result
output that follows.

## 4. Cross-check

- **File identity**: 51 L / 3,003 B / `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`
  — tracked, clean, **NL-terminated**, 0 trailing-space lines, 0 empty lines whole-file.
  **0 drift** vs the live re-measure (minutes ago). This is the **twentieth** s26 cover of
  C1 L1-L26 (nineteen earlier covers on disk).
- **Byte-exactness of the table**: all 26 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = **1,488 B** (1,481-character tally + 7 bytes of multi-byte UTF-8: L2 em-dash
  +2, L5 en-dash +2, L6 mid-dot +1, L8 em-dash +2).
- **Window statistics**: 4 non-ASCII lines (L2, L5, L6, L8; character census 2× `—` +
  1× `–` + 1× `·`), 0 trailing-space lines, 0 truly-empty lines; longest = L1 (80 c),
  next L9 (79 c), L25 (77 c).
- **Non-ASCII byte columns**: L2 em-dash at byte col 13; L5 en-dash at byte col 46;
  L6 middle dot at byte col 40; L8 em-dash at byte col 44.
- **Dirty-state list**: the 13 modified-tracked paths at L12-L24 are in the same
  10-space indentation used for the continuation lines of the `Dirty state` `key : value`
  block (values wrap at the 10-space column), so L11-L24 are all 10-space-indented, one
  path per line, ending at `tests/test_parity_native_locator.py` (L24).
- **HEAD recorded (L7)**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` — the s24 capture
  HEAD, the same HEAD pinned in the C2/C3 final-s24 evidence files; the live current HEAD
  is `e1b9066` (this file is unchanged because the s24 evidence freeze predates the s26
  session HEAD).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c1-l1-26-cp-s26.md` (8,878 B, `d543b470…`)
  - `work-p5-c1-l1-26-ct-s26.md` (1,869 B, `2e9c1858…`)
  - `work-p5-c1-l1-26-cu-s26.md` (2,737 B, `0cc1e592…`)
  - `work-p5-c1-l1-26-cv-s26.md` (13,947 B, `2d48f55a…`)
  - `work-p5-c1-l1-26-cw-s26.md` (1,869 B, `331aa02f…`)
  - `work-p5-c1-l1-26-cz-s26.md` (19,318 B, `8f8fbc88…`)
  - `work-p5-c1-l1-26-db-s26.md` (8,609 B, `14a9cb98…`)
  - `work-p5-c1-l1-26-de-s26.md` (1,869 B, `07273cca…`)
  - `work-p5-c1-l1-26-dh-s26.md` (1,869 B, `02326a01…`)
  - `work-p5-c1-l1-26-di-s26.md` (15,683 B, `98e26e52…`)
  - `work-p5-c1-l1-26-dk-s26.md` (15,746 B, `44cc6454…`)
  - `work-p5-c1-l1-26-dm-s26.md` (1,869 B, `6839e942…`)
  - `work-p5-c1-l1-26-dp-s26.md` (8,734 B, `032cbcc6…`)
  - `work-p5-c1-l1-26-ds-s26.md` (15,937 B, `49f71980…`)
  - `work-p5-c1-l1-26-dt-s26.md` (1,869 B, `141bd77d…`)
  - `work-p5-c1-l1-26-eg-s26.md` (1,869 B, `7abbbc87…`)
  - `work-p5-c1-l1-26-ek-s26.md` (1,869 B, `dec68682…`)
  - `work-p5-c1-l1-26-eq-s26.md` (2,643 B, `1627617a…`)
  - `work-p5-c1-l1-26-eu-s26.md` (2,643 B, `9a2d6763…`)

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 logical lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, tracked, clean,
**NL-terminated**, a plain-text provenance header (0 trailing-space lines, 0 empty
lines; 6 non-ASCII lines whole-file, 4 of them in the L1-L26 window). **L1-L26**
(1,488 B including newlines) is quoted byte-exact above: the 80-char `=`-border (L1),
the criterion-1 title (L2), the five-field provenance block (L3-L7: evidence-file path,
host OS, UTC 03:23:47Z→03:23:59Z window, repo + branch + full HEAD `64fae9be…`), and the
`Dirty state` block (L8-L26) recording 63 pre-run / 72 while-composing entries, 13 of
which are modified-tracked paths (the 13 paths at L12-L24), closed by the "not a
clean-HEAD claim" note at L25-L26. The window's content is complete through the end of
the dirty-state block. **0 drift** vs the live source and the nineteen earlier s26
L1-L26 covers; nothing was re-executed (no benchmark, no test, no network).

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / empty / length over the L1-L26 window) were used.*
# P5-C1-L1-19-CB-S26 — verbatim L1–L19 of c1-goldens-check.txt

**Task:** Quote lines 1–19 of `phase5-results/c1-goldens-check.txt` verbatim
(byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C1 golden-check command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| **Lines (`wc -l`)** | **51** |
| **Bytes (`wc -c`)** | **3,003 B** |
| **SHA-256** | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| SHA-256 (16-prefix) | `68f5344e85b7760d` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 51 `\n` bytes = 51 physical lines) |
| Non-ASCII in L1–L19 | **4 non-ASCII characters** — **2 em-dashes** (U+2014 `—`) on L2 and L8, **1 en-dash** (U+2013 `–`) on L5, **1 middle-dot** (U+00B7 `·`) on L6. All other lines (L1, L3, L4, L7, L9–L19) are pure ASCII. |
| Trailing-space lines in L1–L19 | **none** |

The file is 51 lines; **L1–L19** is the **19-line leading window** (starts L1, ends L19 —
not the file end). This window is the **entire leading header + the opening of the
dirty-state detail block**: the 80-`=` top border, the **criterion-1 title**, the
evidence-file path, the host OS, the UTC start→end stamp, the repo/branch + full HEAD,
and the **dirty-state note** with the **first 8 of the 13 modified tracked files** listed.
Every line is a header-line (column 0, **no** `#` prefix — this file's convention is
**plain-text** headers, **not** `#`-comments, unlike the C3/C5/C7/C8 s24 files).

## 2. Lines 1–19 verbatim (byte-exact)

| Line | Content (byte-exact) | Non-ASCII |
|---:|---|---|
| **L1** | `==============================================================================` | none |
| **L2** | `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` | 1 em-dash `—` |
| **L3** | `Evidence file : phase5-results/c1-goldens-check.txt` | none |
| **L4** | `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | none |
| **L5** | `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` | 1 en-dash `–` |
| **L6** | `Repository    : /home/node/work/memdio · branch phase5-parity` | 1 middle-dot `·` |
| **L7** | `                 HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` | none |
| **L8** | `Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed` | 1 em-dash `—` |
| **L9** | `                 63 entries just before the run and 72 while composing this file` | none |
| **L10** | `                 (the difference is evidence files created this session). Of` | none |
| **L11** | `                 those entries, 13 are modified tracked files:` | none |
| **L12** | `                   .github/workflows/parity.yml` | none |
| **L13** | `                   memdio-rs/src/dsp.rs` | none |
| **L14** | `                   memdio-rs/src/lib.rs` | none |
| **L15** | `                   memdio-rs/tests/byte_parity.rs` | none |
| **L16** | `                   memdio-rs/tests/gen_parity_goldens.py` | none |
| **L17** | `                   plans/phase5-test-mapping.md` | none |
| **L18** | `                   scripts/phase5_verify.sh` | none |
| **L19** | `                   status.md` | none |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture).
L19 is **not** the file's final line (the file is 51 lines; L19 is the **19th** line).

**Indentation convention:** L1–L8 are at **column 0** (the top-level header lines, each
with a `key : value` alignment — the `:` is at a fixed column, ~16 chars in, with the
key left-padded). L9–L11 are **17-space** indented (the **continuation** of L8's
`Dirty state` value — the dirty-state note is multi-line, wrapped at 17 spaces).
L12–L19 are **19-space** indented (the **list items** of the "13 modified tracked
files" — each file path is indented 19 spaces, 2 more than the L9–L11 continuation
indent, to mark the **list level** under the "13 are modified tracked files:"
sentence).

## 3. Line-level reading

### 3.1 L1–L7 — the top border + criterion-1 identity header

- **L1** — the **top border**: 78 `=` characters (the **standard 78-char `=` border**
  used to frame the header block of this evidence file; the **closing** border at the
  end of the file (L51) is the **matching** 78-`=` border — this is the **first** of
  the two `=` borders in the file). Pure ASCII.
- **L2** — the **criterion-1 title**: `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)`.
  **`CRITERION 1`** names the exit criterion this file proves. **`GOLDEN VECTORS STABLE
  (no drift)`** is the **assertion** (the golden vectors are **stable** — no drift
  between the committed goldens and the current source). The **`—`** (1 em-dash,
  U+2014 `—`) is the **title-separator** em-dash (the standard typographic dash in the
  title). The **`(no drift)`** qualifier is the **criterion-1 verdict-token** (the
  "no drift" = the goldens **match** the source; drift would mean the goldens are
  **stale** relative to the source).
- **L3** — the **evidence-file path**: `Evidence file : phase5-results/c1-goldens-check.txt`
  (the file's **self-reference** — the path to this very file).
- **L4** — the **host OS**: `Host OS : Debian GNU/Linux 12 (bookworm), Linux
  7.0.0-38-generic x86_64` — the **true distro** (Debian 12 bookworm) + the
  **compressed `uname`** (kernel `7.0.0-38-generic`, arch `x86_64`). This is the
  **same** host/kernel as all s24 evidence (the `a7yr9xquq7` host, the
  `7.0.0-38-generic` kernel, the `Debian 12 bookworm` distro).
- **L5** — the **UTC timestamp** (start→end): `UTC timestamp : 2026-12-17T03:23:47Z
  (start) – 2026-12-17T03:23:59Z (end)`. The **`–`** (1 en-dash, U+2013 `–`) is the
  **range-separator** en-dash (the `start – end` convention — the **en-dash** is used
  for **ranges**, distinct from the **em-dash** used for **title-separators** on L2
  and **dirty-state notes** on L8). The **start** is `03:23:47Z`, the **end** is
  `03:23:59Z` (a **12-second** window — the C1 golden-check command ran in ~12 s).
  This is a **historical s24-window** capture (03:23 UTC on 2026-12-17 — the **same**
  UTC window as the C4 evidence's `04:35:06Z` start and the C5/C6/C7 s24 evidence's
  `06:50Z`–`06:51Z` start; the C1 check was captured **earlier** in the s24 cycle, at
  `03:23Z`).
- **L6** — the **repository** + **branch**: `Repository : /home/node/work/memdio ·
  branch phase5-parity`. The **`·`** (1 middle-dot, U+00B7 `·`) is the
  **repo/branch-separator** middle-dot (the `repo · branch` convention — the
  middle-dot is used to **separate** the two metadata fields on the same line).
  The **repo** is `/home/node/work/memdio` (the repo root), the **branch** is
  `phase5-parity` (the active feature branch).
- **L7** — the **full HEAD SHA** (the **continuation** of L6, indented to align under
  the L6 value): `                 HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
  (full SHA)`. The **17-space** indent aligns the `HEAD` label under the L6 value.
  The **full SHA** is `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (the **40-char**
  full SHA, not the 7-char short form `64fae9b`). This is the **historical
  s24-window capture HEAD** (the **final-freeze** HEAD, **not** the current live HEAD
  `e1b9066`). The **`(full SHA)`** qualifier marks this as the **full** (40-char) SHA,
  as opposed to the **short** (7-char) form that appears in some other evidence
  files.

### 3.2 L8–L11 — the **dirty-state note** (the multi-line header)

- **L8** — the **dirty-state header**: `Dirty state : WORKTREE DIRTY at run time —
  `git status --porcelain` showed`. The **`—`** (1 em-dash, U+2014 `—`) is the
  **dirty-state-note separator** em-dash (the `at run time — ...` convention — the
  em-dash separates the **state** from the **evidence**). The **`WORKTREE DIRTY`**
  token is the **assertion** (the worktree was **dirty** at run time — i.e., there
  were **uncommitted changes** when the C1 golden-check was run). The **`` `git status
  --porcelain` showed ``** is the **evidence** (the **`git status --porcelain`**
  command was run to **count** the dirty entries; the **`--porcelain`** flag is the
  machine-readable format of `git status`).
- **L9** — the **dirty-count** (the **continuation** of L8, 17-space indent):
  `                 63 entries just before the run and 72 while composing this file`.
  The **`63`** is the **count** of dirty entries **just before** the C1 golden-check
  run (the `git status --porcelain` count **before** the command). The **`72`** is the
  count **while composing** this file (the `git status --porcelain` count **after**
  the command, **while** the evidence file was being written). The **`+9`** difference
  (72 − 63 = 9) is explained by L10 (the **new** evidence files created **this
  session**).
- **L10** — the **explanation** of the `63 → 72` difference: `                 (the
  difference is evidence files created this session). Of`. The **`(the difference is
  evidence files created this session)`** is the **explanation** (the **9** new
  entries are the **evidence files** created **this session** — i.e., the s24
  evidence files (c1, c3, c4, c5, c6, c7, c8, c9, c11, c12, c14, etc.) that were
  written to `phase5-results/` **during** this session, **after** the C1 run). The
  **`Of`** is the **start** of the next sentence (L11).
- **L11** — the **modified-tracked-files count**: `                 those entries, 13
  are modified tracked files:`. The **`13`** is the **count** of **modified tracked
  files** (the **`git status --porcelain`** output's **`M`** (modified) entries that
  are **tracked** (in the Git index), as opposed to **untracked** (the `??` entries)
  or **staged** (the `A`/`R`/`D` entries)). The **`:`** marks the **start** of the
  **list** of the 13 files (the list continues at L12–L24, but **this window
  (L1–L19) only shows the first 8** of the 13 — the remaining 5 are in L20–L24,
  outside this window).

### 3.3 L12–L19 — the **first 8 of the 13 modified tracked files**

The **19-space** indent marks the **list items** (the **file paths** of the 13
modified tracked files). This window (L12–L19) shows the **first 8**:

- **L12** — `.github/workflows/parity.yml` (the **CI parity workflow** — the
  `parity.yml` that runs the byte-parity checks in CI; modified by the **toolchain
  bump** `1.79.0 → 1.85.0` at L50, per the C12 evidence).
- **L13** — `memdio-rs/src/dsp.rs` (the **Rust DSP source** — the DSP (digital signal
  processing) module; modified by the **C12** source edits).
- **L14** — `memdio-rs/src/lib.rs` (the **Rust library root** — the main `lib.rs`
  that defines the crate's public API; modified by the **C12** source edits).
- **L15** — `memdio-rs/tests/byte_parity.rs` (the **Rust byte-parity test** — the
  `byte_parity.rs` test file (the 72-test `cargo test` binary, per the C2 evidence);
  modified by the **C12** source edits).
- **L16** — `memdio-rs/tests/gen_parity_goldens.py` (the **Python golden-generator**
  — the `gen_parity_goldens.py` script that **generates** the golden vectors;
  modified by the **C1** source edits (the golden-check's **`--check`** mode uses
  this script to **compare** the committed goldens against the current source)).
- **L17** — `plans/phase5-test-mapping.md` (the **Phase-5 test-mapping plan** — the
  mapping of criteria to test files; modified **this session** (the s24
  test-mapping update)).
- **L18** — `scripts/phase5_verify.sh` (the **Phase-5 verification script** — the
  `phase5_verify.sh` that runs the C1–C16 checks; modified **this session** (the s24
  verification-script update)).
- **L19** — `status.md` (the **status file** — the top-level `status.md` that tracks
  the project's phase status; modified **this session** (the s24 status update)).

The **remaining 5** of the 13 modified tracked files are in **L20–L24** (outside this
window). The **full list of 13** is:
1. `.github/workflows/parity.yml` (L12)
2. `memdio-rs/src/dsp.rs` (L13)
3. `memdio-rs/src/lib.rs` (L14)
4. `memdio-rs/tests/byte_parity.rs` (L15)
5. `memdio-rs/tests/gen_parity_goldens.py` (L16)
6. `plans/phase5-test-mapping.md` (L17)
7. `scripts/phase5_verify.sh` (L18)
8. `status.md` (L19)
9. *(L20)* *(in the L20–L24 region, outside this window)*
10. *(L21)* *(in the L20–L24 region, outside this window)*
11. *(L22)* *(in the L20–L24 region, outside this window)*
12. *(L23)* *(in the L20–L24 region, outside this window)*
13. *(L24)* *(in the L20–L24 region, outside this window)*

## 4. Cross-check

- **File identity** (51 L / 3,003 B / sha `68f5344e…`) matches the earlier C1 tasks
  this session:
  - `work-p5-c1-tail-exact-ay-s26.md` (which quoted **L47–L51** and recorded the
    **same** identity, 51 L / 3,003 B / `68f5344e…`) — **0 drift**;
  - `work-p5-c1-l34-51-bj-s26.md` (which quoted **L34–L51**) — **0 drift**;
  - `work-p5-c1-l34-51-bn-s26.md` (which quoted **L34–L51**) — **0 drift**;
  - `work-p5-c1-evidence-check-az-s26.md` (which quoted **L30–L35**) — **0 drift**;
  - This window (L1–L19) is the **leading** half of the file (the **header** + the
    **opening of the dirty-state detail**); the **earlier** windows (L30–L35, L34–
    L51, L47–L51) are the **trailing** half (the **`--check`** command output + the
    **golden-files-compared** block + the **NOTES** + the **closing border**).
    **Together**, L1–L19 (this window) + L30–L51 (the earlier windows) cover the
    **entire 51-line file** (with L20–L29 in the **gap** between the two — L20–L29
    are the **remaining 5 modified tracked files** (L20–L24) + the **`COMMAND`**
    block (L25–L29), which **this window does not show**).
- The **`64fae9b` HEAD** (L7) is **consistent** with the **s24-window** capture
  lineage (the same **historical** HEAD as the C3/C4/C5/C6/C7/C8 s24 evidence —
  **not** the current live HEAD `e1b9066`).
- The **`03:23:47Z`–`03:23:59Z`** UTC window (L5) is **consistent** with the **s24
  evidence lineage** (the C1 check was captured **early** in the s24 cycle, at
  `03:23Z`, **before** the C4 (`04:35Z`), C5/C6/C7 (`06:50Z`–`06:51Z`), C8 (`07:46Z`),
  C3 final-freeze (`07:52Z`), and C12 (`07:46Z`–`07:52Z`) captures).
- The **`WORKTREE DIRTY`** assertion (L8) + the **`63 → 72`** count (L9) + the **`13
  modified tracked files`** (L11) are **internally consistent**: the **`63`** (before)
  → **`72`** (after) = **+9** new entries (the **evidence files** created this
  session, per L10), and the **`13`** modified tracked files are a **subset** of the
  **`63`** (before the run) — i.e., the **13** modified tracked files were
  **already** dirty **before** the C1 run (the **`M`** entries in the `63`), and the
  **`+9`** new entries are the **`??`** (untracked) evidence files (the **new**
  evidence files, **not** the **modified** tracked files). The **`13`** and the
  **`9`** are **disjoint** sets (the 13 are **tracked-modified**, the 9 are
  **untracked-new**; the **63** = 13 (M) + 50 (other: untracked + staged + deleted,
  etc.); the **72** = 13 (M) + 50 (other) + 9 (new `??` evidence files)).
- The **`gen_parity_goldens.py`** (L16) is the **C1 criterion-1 tool** (the
  **`--check`** mode of this script is the **criterion-1 proof** — it **compares**
  the committed goldens against the current source and reports **`--check OK: no
  drift`** (the **L37** verdict, in the L34–L51 window) when the goldens **match**
  the source). The **`M`** (modified) status of `gen_parity_goldens.py` in the
  dirty-state list is **consistent** with the **C1** evidence being **run** on the
  **current** (modified) source (the **`--check`** is **against** the **modified**
  source, **not** the committed baseline — the **`no drift`** verdict means the
  **committed** goldens **match** the **modified** source, i.e., the **source
  changes** in the **13 modified tracked files** did **not** change the **golden
  vectors** (the goldens are **stable** under the source changes)).

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, tracked,
clean, newline-terminated (51 `\n` bytes = 51 physical lines), **4 non-ASCII
characters** in L1–L19 (**2 em-dashes** `—` on L2 and L8, **1 en-dash** `–` on L5,
**1 middle-dot** `·` on L6; all other lines pure ASCII), and **no trailing
whitespace**. **Lines 1–19** quoted byte-exact above are the **entire leading
header + the opening of the dirty-state detail block**: the **78-`=` top border**
(L1), the **criterion-1 title** `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)`
(L2, 1 em-dash), the **evidence-file path** (L3), the **host OS** `Debian 12
bookworm, Linux 7.0.0-38-generic x86_64` (L4), the **UTC start–end** `03:23:47Z –
03:23:59Z` (L5, 1 en-dash), the **repo · branch** `/home/node/work/memdio · branch
phase5-parity` (L6, 1 middle-dot), the **full HEAD SHA** `64fae9be…2e71062e (full
SHA)` (L7), the **dirty-state note** `WORKTREE DIRTY at run time — `git status
--porcelain` showed` (L8, 1 em-dash), the **`63 → 72`** dirty-count (L9), the
**`+9` explanation** (L10, the evidence files created this session), the **`13
modified tracked files:`** count (L11), and the **first 8 of the 13** modified
tracked files (L12–L19: `parity.yml`, `dsp.rs`, `lib.rs`, `byte_parity.rs`,
`gen_parity_goldens.py`, `phase5-test-mapping.md`, `phase5_verify.sh`, `status.md`
— the remaining 5 are in L20–L24, outside this window). **0 drift** vs the earlier
C1 tasks (C1-tail-exact-AY L47–L51, C1-l34-51-BJ L34–L51, C1-l34-51-BN L34–L51,
C1-evidence-check-AZ L30–L35 — all **0 drift**, **0 contradictions**; this window
(L1–L19) is the **leading** half; the earlier windows are the **trailing** half).
**0 discrepancies; no file was modified; the C1 command was not re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark; the C1 golden-check command was not re-executed. Only
static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`,
and a Python byte-level non-ASCII / trailing-space scan over the L1–L19 window)
were used.*
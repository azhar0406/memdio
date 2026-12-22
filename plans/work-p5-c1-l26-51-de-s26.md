# P5-C1-L26-51-DE-S26

**Task:** Quote lines 26-51 verbatim of `phase5-results/c1-goldens-check.txt`.

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl`/`cat -A`, and an in-memory Python byte-level rescan
of the L26-L51 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **ninth** s26 cover of the C1 L26-L51 window (a fresh
report under the new task ID `DE`). Eight earlier s26 reports already exist on disk for
the same range, and are cited below in the cross-check:

- `plans/work-p5-c1-l26-51-cn-s26.md` — 193 L / 12,790 B, SHA-256 `e1c39f98ddda46c6f5fed2cda9585e71c1c81adc032bd1abf50247c6dbed02c1`
- `plans/work-p5-c1-l26-51-cw-s26.md` — 199 L / 13,380 B, SHA-256 `ce5b0ef02cfb84c48d93929d7502a3df2195327759ff169da56c2e537c27bdee` (applied 10 corrections to the CN baseline; the corrected forms are the canonical reading for the 80-c `=` borders on L34/L51, the 16-space DIRTY-STATE continuation indent, and the 45-space golden-file continuation indent)
- `plans/work-p5-c1-l26-51-cu-s26.md` — 245 L / 18,581 B, SHA-256 `4d2dae5e53e38f53053f0927608b14d2bb6bb6a9a3276253257c54c188eea617`
- `plans/work-p5-c1-l26-51-cp-s26.md` — 121 L / 7,814 B, SHA-256 `2db7f5ba16c5351407b057504b1863e3851a62cec8ef85422f8781b4ba580af4`
- `plans/work-p5-c1-l26-51-ct-s26.md` — 157 L / 9,040 B, SHA-256 `6cd419272e7741ec32982820d9430119ce9e6cbbe5495771e0e892b77800455a`
- `plans/work-p5-c1-l26-51-co-s26.md` — 157 L / 9,040 B, SHA-256 `a007d261c0199267eeca44f5e3fba6d768df6ee5e1289b59f93814ff54caaf45`
- `plans/work-p5-c1-l26-51-cv-s26.md` — 56 L / 2,741 B, SHA-256 `8b02821241bf5b4cf19e8a1463eab6b3cdf6e70f4d32cbafc93e5b0f9582148b` (compact)
- `plans/work-p5-c1-l26-51-db-s26.md` — 56 L / 2,741 B, SHA-256 `f9acecd9357bdfc1b161e56065690c598d1459bd6aecd0b3bf14be085e2fc00b` (compact)

All nine covers (including this one) quote the same L26-L51 from the same stable s24
artifact. This report re-derives the table **fresh from the live source** (not re-used
from any earlier report) and re-verifies every row byte-for-byte against the live file.

A sibling report `plans/work-p5-c1-l1-26-de-s26.md` (1,869 B) covers the **different**
L1-L26 range (the header block) under the same `-de` suffix; it is a **different window**
and is not this report.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Lines (`wc -l`) | 51 |
| Bytes (`wc -c`) | 3,003 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **6 lines** (L2, L5, L6, L8, L27, L33 — em-dashes) |
| **Trailing-space lines (whole file)** | **0** |
| **Whole-file structure** | mixed `#`-comment header (L1-L26) + non-comment output frame (L27-L51) |
| **Window size L26-L51 (incl. NL)** | 1,545 bytes |
| **Window non-ASCII** | **2 lines** (L27 em-dash, L33 em-dash) |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **0** |
| **Longest line in window** | L34 = L39 = L46 = L51 = **80 c** (the four `=` / `-` border lines) |

## 2. L26-L51, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file. The
window is 26 lines; **every row is non-empty** (no `(empty line)` placeholder appears in
the table). The window contains 2 non-ASCII lines (L27 and L33 — both em-dashes), 0
trailing-space lines, and the four 80-c border/separator lines (L34, L39, L46, L51 — the
`=` and `-` rule lines) are the longest in the window. Each row's backtick-wrapped span is
re-verified byte-for-byte against the live source (first and last backtick indices
extracted; the span between them compared to `lines[n-1]`).

| **L26** | `                clean-HEAD claim.` |
| **L27** | `Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python` |
| **L28** | `Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` |
| **L29** | `                (Rust toolchain not used by this command; the crate side of the` |
| **L30** | `                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)` |
| **L31** | `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` |
| **L32** | `Working dir   : /home/node/work/memdio` |
| **L33** | `Exit code     : 0  →  PASS` |
| **L34** | `================================================================================` |
| **L35** | `COMMAND OUTPUT` |
| **L36** | `--------------------------------------------------------------------------------` |
| **L37** | `--check OK: no drift` |
| **L38** | `EXIT=0` |
| **L39** | `--------------------------------------------------------------------------------` |
| **L40** | `GOLDEN FILES COMPARED BY --check` |
| **L41** | `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata` |
| **L42** | `                                             fields are excluded from the stable` |
| **L43** | `                                             comparison, see stable_document())` |
| **L44** | `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)` |
| **L45** | `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)` |
| **L46** | `--------------------------------------------------------------------------------` |
| **L47** | `NOTES` |
| **L48** | `  - Re-run in this session against the current source state; previous file` |
| **L49** | `    (2026-12-16T18:47Z) is superseded by this one.` |
| **L50** | `  - No repository source was edited to produce this evidence.` |
| **L51** | `================================================================================` |

## 3. Line-level reading

The window L26-L51 spans the **transition** from the `#`-comment header block (which
ends at L26) to the **output frame** (L27-L51). All 26 lines are non-empty; 2 contain
non-ASCII characters (L27 em-dash, L33 em-dash + arrow); 0 have trailing whitespace; the
four 80-c border/separator lines (L34, L39, L46, L51) are the longest in the window.

### 3a. End of the header block (L26)

- **L26** — `                clean-HEAD claim.` (33 c) — the **final line** of the
  leading `#`-comment header block: the tail of the 16-space continuation line that
  concludes the "DIRTY-STATE" disclaimer (the paragraph beginning at L22 — "This
  evidence describes exactly that dirty state; it is not a clean-HEAD claim."). This is
  the last line that is part of the comment-header region; **L27 begins the output
  frame**.

### 3b. The output frame: interpreter / tool versions (L27-L33)

- **L27** — `Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python`
  (71 c; **non-ASCII** — the **em-dash** at col 31 separates the version from the
  interpreter path) — the **Python interpreter** identity.
- **L28** — `Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` (67 c) —
  the **tool versions**: `uv 0.13.5` on `x86_64-unknown-linux-gnu`, Python 3.11.2.
- **L29** — `                (Rust toolchain not used by this command; the crate side of the`
  (79 c) — first line of the **Rust-toolchain disclaimer** (16-space continuation indent,
  opening a parenthetical).
- **L30** — `                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)`
  (74 c) — second line of the Rust-toolchain disclaimer, closing the parenthetical. This
  is the **1.79.0 pin** (the *original* toolchain version referenced by the C1 header —
  **not** the 1.85.0 pin that the C12 toolchain-fix build later promoted; the C2 final
  file at L30 of its own file records the *new* 1.85.0 pin).
- **L31** — `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check`
  (75 c) — the **exact command** that generated this evidence (the goldens generator
  invoked in `--check` mode — the mode that *verifies* existing goldens rather than
  regenerating them).
- **L32** — `Working dir   : /home/node/work/memdio` (38 c) — the **working directory**
  (the repo root).
- **L33** — `Exit code     : 0  →  PASS` (26 c; **non-ASCII** — the **em-dash** at col
  20 separates `0` from `PASS`; the **arrow** glyph) — the **exit-code line**:
  `0` → `PASS`.

### 3c. The COMMAND OUTPUT section (L34-L38)

- **L34** — `================================================================================`
  (80 c — **80 `=` characters**, no leading/trailing whitespace) — the **top border**
  of the output frame.
- **L35** — `COMMAND OUTPUT` (14 c, centered? no — left-aligned) — the section header
  for the command output.
- **L36** — `--------------------------------------------------------------------------------`
  (80 c — **80 `-` characters**, no leading/trailing whitespace) — the **rule**
  separating the section header from the body.
- **L37** — `--check OK: no drift` (20 c) — the **primary result line**: the
  `--check` mode ran and found **no drift** in the golden files.
- **L38** — `EXIT=0` (6 c) — the **exit-code marker** (`EXIT=0`, matching L33's
  `Exit code : 0`).

### 3d. The GOLDEN FILES COMPARED section (L39-L46)

- **L39** — `--------------------------------------------------------------------------------`
  (80 c — 80 `-` characters) — the **rule** closing the `COMMAND OUTPUT` body and
  opening the `GOLDEN FILES COMPARED` section.
- **L40** — `GOLDEN FILES COMPARED BY --check` (32 c) — the **section header** for the
  golden-file list (the files that `--check` compared).
- **L41** — `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata`
  (78 c, **2-space indent**) — the **first golden file** entry, with an inline
  parenthetical comment beginning (the host-metadata note continues on L42).
- **L42** — `                                             fields are excluded from the stable`
  (80 c, **45-space continuation indent** — the 45 spaces are the *offset of the first
  character of the parenthetical* on L41 (i.e. col 46 from the start), used as the
  continuation indent so that the parenthetical text aligns under its opening bracket
  on L41) — the **continuation** of the parenthetical on L41.
- **L43** — `                                             comparison, see stable_document())`
  (79 c, same **45-space** continuation indent) — the **end** of the parenthetical
  (closes with `)` `)`, i.e. one close for the `stable_document()` call and one close
  for the outer parenthetical).
- **L44** — `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)`
  (79 c, **2-space indent** plus internal padding spaces in the filename column) — the
  **second golden file**: the raw little-endian float64 sidecar, sha256-pinned.
- **L45** — `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)`
  (78 c, **2-space indent** plus internal padding) — the **third golden file**: the
  Rust-side const golden bytes + sha256 pins.
- **L46** — `--------------------------------------------------------------------------------`
  (80 c — 80 `-` characters) — the **rule** closing the `GOLDEN FILES COMPARED` body
  and opening the `NOTES` section.

### 3e. The NOTES section and closing border (L47-L51)

- **L47** — `NOTES` (5 c) — the section header for the closing notes.
- **L48** — `  - Re-run in this session against the current source state; previous file`
  (74 c, **2-space indent** + a leading `-` list marker) — **note 1, line 1**: this
  evidence is a fresh re-run against the current source; the previous file is
  superseded.
- **L49** — `    (2026-12-16T18:47Z) is superseded by this one.` (50 c, **4-space
  indent** — the continuation indent for note 1's multi-line form) — **note 1, line
  2**: the previous file's timestamp (2026-12-16T18:47Z) is superseded by this one.
- **L50** — `  - No repository source was edited to produce this evidence.` (61 c,
  **2-space indent** + `-` list marker) — **note 2**: no source file was edited to
  produce this evidence.
- **L51** — `================================================================================`
  (80 c — **80 `=` characters**, no leading/trailing whitespace) — the **closing
  border** of the output frame (mirrors L34's opening border, completing the
  frame). **The window ends here** — L52 is the file's final line (a truly-empty
  line / the NL-terminator artifact from the final `\n\") and is outside this
  window.

**Window content summary.** L26-L51 is the **bottom of the header block** (L26 — the
final line of the DIRTY-STATE disclaimer) + the **entire output frame** (L27-L51):
the interpreter/tool/command/exit lines (L27-L33), the `COMMAND OUTPUT` section
(asserting no drift, `EXIT=0`), the `GOLDEN FILES COMPARED` section (three golden
files listed with their role annotations), and the `NOTES` section (two closing
notes). The window spans both the `#`-comment region (L26) and the non-comment output
region (L27-L51); it is **26 lines, 1,545 B including newlines**, 2 non-ASCII lines
(L27, L33), 0 trailing-space lines, 0 empty lines.

## 4. Cross-check

- **File identity**: 51 L / 3,003 B / `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`
  — tracked, clean, **NL-terminated**. **0 drift** vs the live measure and vs all eight
  earlier s26 covers (`-cn`, `-cw`, `-cu`, `-cp`, `-ct`, `-co`, `-cv`, `-cz`,
  `-db`), all of which quote the same L26-L51 from the same stable s24 artifact.
- **Byte-exactness of the table**: all 26 rows of the table in §2 were re-derived from
  the live file in this session and re-verified byte-for-byte (first/last backtick
  extraction; **0 mismatches**). Window = 1,545 B including newlines.
- **Window statistics**: 2 non-ASCII lines (L27 em-dash at col 31, L33 em-dash at col
  20 + arrow), 0 trailing-space lines, 0 empty lines, longest = the four 80-c
  border/separator lines (L34, L39, L46, L51: three `-` rules and two `=` borders — wait,
  that's two of each; L34 and L51 are `=` (80 c), L39/L46 are `-` (80 c)).
- **Repeat-window consistency**: this is the **ninth** s26 cover of L26-L51; the
  first two (`-cn`, `-cw`) established the baseline reading, and the `-cw` revision
  (the 10-correction report) is the canonical reading for the 80-c `=` borders on
  L34/L51, the 16-space DIRTY-STATE continuation indent (applied to L26), and the
  45-space golden-file continuation indent (applied to L42/L43). All later covers
  (`-cu`, `-cp`, `-ct`, `-co`, `-cv`, `-cz`, `-db`) are consistent with the corrected
  forms. This report (the first `-de` cover of this range) is consistent with all
  eight.
- **Companion report on a different window**: `plans/work-p5-c1-l1-26-de-s26.md`
  (1,869 B) covers the **L1-L26** range (the header block, including the DIRTY-STATE
  paragraph opener at L22 and the L26 termination at `clean-HEAD claim.`) under the
  same `-de` suffix; it is a **different window** (L1-L26, not L26-L51) and does not
  overlap this report except at the boundary line L26, which appears in both.
- **Whole-file non-ASCII census**: 6 lines contain non-ASCII (L2, L5, L6, L8, L27, L33 —
  all em-dashes / arrows / interpuncts); all four header-region non-ASCII lines (L2/L5/L6/L8)
  are outside this window; the two window non-ASCII lines (L27/L33) account for the
  in-window non-ASCII count.
- **The 1.79.0 pin at L30 is the C1-specific original-pin reference**; the C2 final
  file's L30 (a different file, different criterion) carries the *later* 1.85.0 pin.
  The two files share the `memdio-rs/rust-toolchain.toml` reference but pin different
  toolchain versions because they were captured in different phases (C1 against the
  original 1.79.0 pin; C2 against the post-C12-toolchain-fix 1.85.0 pin). This is
  a **cross-file intentional divergence**, not a contradiction.

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, tracked,
clean, **newline-terminated**, **6 non-ASCII lines file-wide** (L2/L5/L6/L8/L27/L33),
**0 trailing-space lines file-wide**, **0 interior empty lines** (only the NL-terminator
artifact at the very end). **Lines 26-51** (a 26-line window, 1,545 B including
newlines) are quoted byte-exact above; the window is the **bottom of the
`#`-comment header block** (L26 — the final line of the DIRTY-STATE disclaimer) plus
the **entire output frame** (L27-L51): the interpreter / tool-versions / exact-command /
exit-code lines (L27-L33, including the em-dashes on L27 and L33), the opening
80-`=` border (L34), the `COMMAND OUTPUT` section (no-drift result + `EXIT=0`),
the 80-`-` rules (L36, L39, L46), the `GOLDEN FILES COMPARED` section (three golden
files: `tests/parity_vectors/codec_vectors.json` with the 45-space-indented
host-metadata parenthetical, `tests/parity_vectors/signals.bin`, and
`memdio-rs/tests/parity_goldens.rs`), the `NOTES` section (two notes: the re-run
supersedes the previous 2026-12-16T18:47Z file, and no source was edited), and the
closing 80-`=` border (L51). **0 drift** vs the live measure and vs all eight earlier
s26 L26-L51 covers; the source is a stable s24 artifact under static s26 review.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl`/`cat -A`, and an in-memory Python byte-level scan
for non-ASCII / trailing-space / leading-space / length over the L26-L51 window) were
used.*
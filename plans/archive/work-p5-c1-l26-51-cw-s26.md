# P5-C1-L26-51-CW-S26 — verbatim L26–L51 of c1-goldens-check.txt

**Task:** Quote lines 26–51 verbatim (byte-exact) of
`phase5-results/c1-goldens-check.txt`.
**Repeat:** This window was previously quoted at **P5-C1-L26-51-CN-S26**
(`plans/work-p5-c1-l26-51-cn-s26.md`). This is a **re-capture under a new ID**:
the file identity was re-verified live (**0 drift**, SHA-256 unchanged), the
L26–L51 window re-captured byte-exact, and the verbatim table and reading
re-issued here. (Note: the earlier CN report under-stated the `=` border width
as 76 and the continuation indents as 15/46 spaces; the live source shows the
`=` borders are **80 chars** and the DIRTY-STATE / golden-file continuation
indents are **16 / 45 spaces** — corrected in this report.)
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence,
review, plan, index, or decision file was edited; no Git mutation; no network;
no benchmark. The C1 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, live HEAD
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
| Non-ASCII in L26–L51 | **two** — one em-dash (U+2014 `—`) on **L27** and one rightwards arrow (U+2192 `→`) on **L33**; all other 24 lines pure ASCII |
| Non-ASCII in file (whole) | **six** — em-dashes on L2, L8, L27; en-dash on L5; middle-dot on L6; arrow on L33 |
| Trailing-space lines in L26–L51 | **none** |

The file is **51 lines / 3,003 B**. **L26–L51 is the trailing 26 lines** of the
51-line file: the **last line of the `DIRTY STATE` paragraph** (L26), the
**Interpreter/Tool/Command/Exit-code block** (L27–L33), and the **entire output/notes
block** (L34–L51: the `=` border, `COMMAND OUTPUT`, `GOLDEN FILES COMPARED BY
--check`, and `NOTES` sections). The **file contains 6 non-ASCII characters in total**: em-dashes on L2, L8 and L27,
an en-dash on L5, a middle-dot on L6, and a rightwards arrow on L33. **L26–L51
contains 2** of the file's non-ASCII characters (the em-dash on L27 and the arrow on
L33); the other 4 (em-dashes L2/L8, en-dash L5, middle-dot L6) are in the header
block (L1–L25).

## 2. Lines 26–51 verbatim (byte-exact)

**`phase5-results/c1-goldens-check.txt` L26–L51 (the trailing 26 lines):**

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

- **L26** — the **last line** of the `DIRTY STATE` paragraph (opened at L8):
  `               clean-HEAD claim.`. The full sentence (L25–L26): "This evidence
  describes exactly that dirty state; it is not a clean-HEAD claim." — the file
  **explicitly** disclaims a clean-HEAD claim (it records the **dirty** worktree state
  at run time, by design). The **16-space indent** continues the paragraph.
- **L27** — **`Interpreter`**: `Python 3.11.2 — /home/node/work/memdio/.venv/bin/
  python`. The **em-dash** (U+2014, the window's first non-ASCII char) separates the
  **version** (`Python 3.11.2`) from the **executable path** (the project venv's
  Python). The **`key : value`** label uses the C1 convention's 15-char label column.
- **L28** — **`Tool versions`**: `uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2`.
  The two tools **involved** in the command: **uv** (0.13.5, x86_64-unknown-linux-gnu)
  and **python** (3.11.2). The **16-space continuation indent** on L29–L30 holds the
  parenthetical.
- **L29** — **continuation of `Tool versions`**: `(Rust toolchain not used by this
  command; the crate side of the`. The **key qualification**: the C1 command is a
  **Python-only** command (`uv run python … --check`); it does **not** invoke the
  Rust toolchain.
- **L30** — **continuation of `Tool versions`**: `repo is pinned to 1.79.0 by
  memdio-rs/rust-toolchain.toml)`. The **Rust crate side** is **pinned to 1.79.0** by
  `memdio-rs/rust-toolchain.toml` — noted for completeness, even though this command
  does not use it. (The s24 **toolchain-fix** later bumped this to 1.85.0 for the C12
  build; the C1 command itself never needed the Rust toolchain.)
- **L31** — **`Exact command`**: `uv run python memdio-rs/tests/gen_parity_goldens.py
  --check`. The **C1 machine-check**: **`uv run`** (runs in the project's uv-managed
  environment) **`python`** the **`gen_parity_goldens.py`** generator in its
  **`--check`** read-only mode (compares generated vectors against committed goldens;
  does **not** write). One of the 13 modified tracked files (L16 of the header block).
- **L32** — **`Working dir`**: `/home/node/work/memdio` (the repo root).
- **L33** — **`Exit code`**: `0  →  PASS`. The **exit code** (0) and the **verdict**
  (`PASS`), joined by a **rightwards arrow** (U+2192, the window's second non-ASCII
  char; 2 spaces on each side of the arrow). This is the **criterion-1 verdict line**:
  golden vectors stable, no drift.
- **L34** — the **section-opening border** (80 × `=`): opens the **output/notes block**
  (the same 80-char `=` border as L1 and L3 — the C1 file's **3 `=` borders** are
  L1, L34, L51).
- **L35** — the **section title**: `COMMAND OUTPUT` (uppercase).
- **L36** — the **sub-border** (80 × `-`): opens the output content (4 chars wider than
  the `=` border — a consistent C1 sub-border convention, repeated on L39 and L46).
- **L37** — **output line 1**: `--check OK: no drift` — the **actual stdout** of the
  `--check` command: **OK** (no drift in the golden vectors). This is the **criterion-1
  machine-verified result**.
- **L38** — **output line 2**: `EXIT=0` — the **exit code** of the command (0 = success),
  matching L33.
- **L39** — the **sub-border** (80 × `-`): closes COMMAND OUTPUT.
- **L40** — the **section title**: `GOLDEN FILES COMPARED BY --check` (uppercase) —
  lists the **3 golden files** the `--check` compared.
- **L41** — **golden file 1**: `  tests/parity_vectors/codec_vectors.json   (goldens +
  metadata; host-metadata` — the **primary** golden JSON (codec vectors + metadata;
  2-space indent; 3-space gap before `(`).
- **L42** — **continuation** (45-space indent to align with L41's `(`): `fields are
  excluded from the stable`.
- **L43** — **continuation**: `comparison, see stable_document())` — the **
  `stable_document()`** function (in `gen_parity_goldens.py`) implements the
  host-metadata exclusion from the stable comparison.
- **L44** — **golden file 2**: `  tests/parity_vectors/signals.bin          (raw LE f64
  sidecar, sha256-pinned)` — the **raw LE f64** binary sidecar (SHA-256-pinned).
- **L45** — **golden file 3**: `  memdio-rs/tests/parity_goldens.rs         (const golden
  bytes + sha256 pins)` — the **Rust const** goldens (SHA-256-pinned).
- **L46** — the **sub-border** (80 × `-`): closes GOLDEN FILES.
- **L47** — the **section title**: `NOTES` (uppercase).
- **L48** — **note 1, line 1**: `  - Re-run in this session against the current source
  state; previous file`.
- **L49** — **note 1, line 2** (4-space indent): `(2026-12-16T18:47Z) is superseded by
  this one.` — the **previous** C1 evidence (from `18:47Z` on 2026-12-16, the
  C9/C10/C11 grep-batch era) is **superseded** by this file (captured
  `03:23:47Z–03:23:59Z` on 2026-12-17 per L5).
- **L50** — **note 2**: `  - No repository source was edited to produce this evidence.`
  — the `--check` command is **read-only** (compares, does not write); no source was
  mutated to produce this evidence.
- **L51** — the **closing border** (80 × `=`): the **final** `=` border, closing the
  file. It matches **L1 and L34 exactly** — the file is **symmetrically framed** by
  three identical 80-char `=` borders.

## 4. Cross-check

- **File identity** (51 L / 3,003 B / `68f5344e85b7760d`): tracked, clean, NL-
  terminated. **0 drift** vs the earlier s26 captures of this file (L1–L19 CB, L11–L19
  CI, L34–L51 CI) — the live SHA-256 is unchanged.
- **The `Interpreter`** (L27: `Python 3.11.2`) and **`python 3.11.2`** (L28) match the
  **project venv** Python used by all s24 evidence (C1–C15).
- **The `uv 0.13.5`** (L28) is the **uv** version at C1 capture; the C1 command
  (`uv run python …`) is the **only** s24 evidence command run through **uv** (the
  other criteria use `.venv/bin/python` directly).
- **The `Exact command`** (L31: `uv run python memdio-rs/tests/gen_parity_goldens.py
  --check`) matches the **criterion-1 proof** in `plans/phase5-exit-criteria.md`
  (criterion 1: golden vectors stable — the `--check` read-only mode is the machine-
  check).
- **The `Exit code : 0 → PASS`** (L33) matches the **`--check OK: no drift`** (L37) and
  **`EXIT=0`** (L38) in the output block — the **three** exit-code indicators (L33,
  L37, L38) are **mutually consistent**.
- **The 3 golden files** (L41, L44, L45) span **two** directories: `tests/
  parity_vectors/` (Python-test goldens: `codec_vectors.json`, `signals.bin`) and
  `memdio-rs/tests/` (Rust-test goldens: `parity_goldens.rs`) — the **Python/Rust
  split** of the parity work.
- **The note on L49** (previous file `18:47Z` superseded) matches the s24 UTC instant
  table (C9/C10/C11 at `18:45:09Z`; the C1 re-capture at `03:23Z` on 2026-12-17 is the
  s24 main-batch time).
- **The 80-char `=` borders** (L1, L34, L51) are **identical**; the **80-char `-`
  sub-borders** (L36, L39, L46) are **identical** — consistent framing.
- **The 2 non-ASCII characters in the window** (em-dash L27, arrow L33) use the same
  codemap as the rest of the file (em-dash `M-bM-^@M-^T`, arrow `M-bM-^FM-^R`).

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, tracked, clean,
**newline-terminated** (51 `\n` bytes = 51 physical lines). **Lines 26–51** (the
trailing 26 lines) are quoted byte-exact above: the **last line of the `DIRTY STATE`
paragraph** (L26: "clean-HEAD claim."), the **Interpreter/Tool/Command/Exit-code block**
(L27–L33: `Python 3.11.2 — .venv/bin/python`, `uv 0.13.5; python 3.11.2` with the
Rust-toolchain-not-used / 1.79.0-pin qualification, the **C1 exact command** `uv run
python memdio-rs/tests/gen_parity_goldens.py --check`, working dir, and `Exit code : 0
→ PASS`), and the **entire output/notes block** (L34–L51: 80-char `=` border,
`COMMAND OUTPUT` `--check OK: no drift` / `EXIT=0`, `GOLDEN FILES COMPARED BY --check`
3 files, `NOTES` re-run + previous-file-superseded + no-source-edited, 80-char `=`
closing border). The **2 non-ASCII characters** in the window (em-dash L27, arrow L33)
are pure ASCII otherwise; no trailing whitespace. **0 drift** vs the live measure and
the earlier s26 captures of this file; no file was modified; the C1 command was not
re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C1 command (`uv run python memdio-rs/tests/
gen_parity_goldens.py --check`) was not re-executed. Only static reads (`wc -lc`,
`sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`) were used.*
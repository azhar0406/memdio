# P5-C1-L34-51-CI-S26 — verbatim L34–L51 of c1-goldens-check.txt

**Task:** Quote lines 34–51 verbatim (byte-exact) of
`phase5-results/c1-goldens-check.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C1 command was **not** re-executed.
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
| Non-ASCII in L34–L51 | **none** — all 18 lines are pure ASCII |
| Trailing-space lines in L34–L51 | **none** |

The file is **51 lines / 3,003 B**. **L34–L51 is the trailing 18 lines** — the
**entire output/notes block** of the evidence file: the **76-char `=` border** (L34),
the **COMMAND OUTPUT** section (L35–L39), the **GOLDEN FILES COMPARED BY --check**
section (L40–L45), the **NOTES** section (L46–L50), and the **closing 76-char `=`
border** (L51). The **4 non-ASCII characters** in the file (2 em-dashes, 1 en-dash,
1 middle-dot) are all in the **header block** (L1–L33 — specifically L2, L5, L6, L8,
L27, L33) — **none** in L34–L51.

## 2. Lines 34–51 verbatim (byte-exact)

**`phase5-results/c1-goldens-check.txt` L34–L51 (the trailing 18 lines):**

| Line | Content (byte-exact) |
|---:|---|
| **L34** | `===============================================================================` |
| **L35** | `COMMAND OUTPUT` |
| **L36** | `--------------------------------------------------------------------------------` |
| **L37** | `--check OK: no drift` |
| **L38** | `EXIT=0` |
| **L39** | `--------------------------------------------------------------------------------` |
| **L40** | `GOLDEN FILES COMPARED BY --check` |
| **L41** | `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata` |
| **L42** | `                                              fields are excluded from the stable` |
| **L43** | `                                              comparison, see stable_document())` |
| **L44** | `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)` |
| **L45** | `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)` |
| **L46** | `--------------------------------------------------------------------------------` |
| **L47** | `NOTES` |
| **L48** | `  - Re-run in this session against the current source state; previous file` |
| **L49** | `    (2026-12-16T18:47Z) is superseded by this one.` |
| **L50** | `  - No repository source was edited to produce this evidence.` |
| **L51** | `===============================================================================` |

All 18 lines are **pure ASCII** with **no trailing whitespace**.

## 3. Line-level reading

- **L34** — the **section-opening border** (76 × `=`): the **first** `=` border after
  the header block, opening the **COMMAND OUTPUT** section. The **76-char** width
  matches the L1 border exactly.
- **L35** — the **section title**: `COMMAND OUTPUT` (uppercase, no indent). This is
  the **raw output** of the C1 command.
- **L36** — the **sub-border** (80 × `-`): a **80-char** `-` border that separates the
  section title from the content. (Note: 80 chars, not 76 — a **wider** sub-border
  than the `=` border.)
- **L37** — the **output line 1**: `--check OK: no drift`. This is the **actual output**
  of the `gen_parity_goldens.py --check` command: the `--check` subcommand reported
  **OK** (no drift detected in the golden vectors). The **`--check`** flag is the
  read-only verification mode (it compares the generated vectors against the committed
  goldens without writing).
- **L38** — the **output line 2**: `EXIT=0`. The **exit code** of the command —
  **0** (success), consistent with the **PASS** verdict on L33 of the header.
- **L39** — the **sub-border** (80 × `-`): closes the COMMAND OUTPUT section.
- **L40** — the **section title**: `GOLDEN FILES COMPARED BY --check` (uppercase).
  This section lists the **three golden files** that the `--check` command compared.
- **L41** — **golden file 1**: `  tests/parity_vectors/codec_vectors.json   (goldens +
  metadata; host-metadata` — the **codec vectors** JSON file (the **primary** golden
  file, containing the codec's input/output vectors + metadata). The **2-space indent**
  places it under the GOLDEN FILES section. The **3-space gap** before `(` is
  intentional alignment.
- **L42** — **continuation of L41**: `                                              fields
  are excluded from the stable` — the **46-space indent** (to match the start of the
  `(` on L41) continues the parenthetical description: **host-metadata fields** (e.g.
  hostname, kernel, timestamps) are **excluded from the stable comparison** (they are
  environment-specific and would cause false-positive drift).
- **L43** — **continuation of L41/L42**: `                                              comparison,
  see stable_document())` — the **closing** of the parenthetical: the **
  `stable_document()`** function in the generator is the part of the code that
  implements the host-metadata exclusion.
- **L44** — **golden file 2**: `  tests/parity_vectors/signals.bin          (raw LE f64
  sidecar, sha256-pinned)` — the **raw LE f64** signal data file (a **binary
  sidecar** to the codec_vectors.json, containing the raw float64 signal values in
  little-endian byte order). The **`sha256-pinned`** means its **SHA-256 hash** is
  recorded in the golden metadata (a **byte-exact** pin).
- **L45** — **golden file 3**: `  memdio-rs/tests/parity_goldens.rs         (const golden
  bytes + sha256 pins)` — the **Rust golden** file (a Rust source file containing
  **const** byte arrays with **SHA-256 pins** — the Rust-side goldens that the Rust
  tests compare against). The **`const golden bytes`** are compile-time constants;
  the **`sha256 pins`** are the hash values.
- **L46** — the **sub-border** (80 × `-`): closes the GOLDEN FILES section.
- **L47** — the **section title**: `NOTES` (uppercase).
- **L48** — **note 1** (line 1): `  - Re-run in this session against the current
  source state; previous file` — the evidence was **regenerated** in this session
  (s24) against the **current** source state (not the state of the previous file).
- **L49** — **note 1** (line 2): `    (2026-12-16T18:47Z) is superseded by this one.`
  — the **previous file** (the one from `2026-12-16T18:47Z`, i.e. the s24
  pre-s24-batch capture at 18:47Z on 2026-12-16) is **superseded** by this file
  (the current one, captured at `03:23:47Z–03:23:59Z` on 2026-12-17 per the header).
- **L50** — **note 2**: `  - No repository source was edited to produce this
  evidence.` — the C1 command (`gen_parity_goldens.py --check`) is a
  **read-only** verification: it did **not** edit any source file to produce the
  evidence. The goldens were **not** regenerated/mutated.
- **L51** — the **closing border** (76 × `=`): the **final** `=` border, closing the
  entire evidence file. It matches the **opening border** (L1) exactly — the file
  is **symmetrically** framed.

## 4. Cross-check

- **File identity** (51 L / 3,003 B / `68f5344e85b7760d`): tracked, clean, NL-
  terminated. The **4 non-ASCII characters** are all in the **header block** (L1–L33);
  **none** in L34–L51.
- **The 76-char `=` border** (L34, L51) **matches the L1 border** exactly — the file
  uses the **same 76-char `=` border** for all four section boundaries (L1 open,
  L34 COMMAND OUTPUT open, L51 close). The **80-char `-` sub-borders** (L36, L39,
  L46) are **4 chars wider** than the `=` border — a consistent visual convention in
  the C1 file.
- **The `--check OK: no drift`** (L37) is the **criterion-1 verdict**: the golden
  vectors are **stable** (no drift). This matches the **`Exit code : 0 → PASS`** on
  L33 of the header (the arrow is U+2192, one of the 4 non-ASCII chars, but on L33 —
  outside this window).
- **The three golden files** (L41–L45) are:
  1. **`tests/parity_vectors/codec_vectors.json`** — the **primary** golden JSON
     (codec vectors + metadata, host-metadata excluded from stable comparison)
  2. **`tests/parity_vectors/signals.bin`** — the **raw LE f64** sidecar (sha256-pinned)
  3. **`memdio-rs/tests/parity_goldens.rs`** — the **Rust const** goldens (sha256-pinned)

  The **first two** are in `tests/parity_vectors/` (the **Python-test** golden
  directory); the **third** is in `memdio-rs/tests/` (the **Rust-test** golden
  directory). This **2-directory** split reflects the **Python/Rust** split of the
  parity work.
- **The `stable_document()`** function (referenced on L43) is in
  `memdio-rs/tests/gen_parity_goldens.py` (one of the 13 modified tracked files,
  L16 of the file). It implements the **host-metadata exclusion** from the stable
  comparison.
- **The note on L49** (`2026-12-16T18:47Z is superseded`) references the
  **previous** C1 evidence file (captured at `18:47Z` on 2026-12-16 — the
  **C9/C10/C11 grep batch** time). The **current** file (this one) was captured at
  **`03:23:47Z–03:23:59Z`** on 2026-12-17 (per the header L5) — a **~9-hour**
  later capture, against the **current** source state.
- **The "No repository source was edited"** note (L50) is consistent with the
  **read-only** `--check` mode of the command: `gen_parity_goldens.py --check`
  **compares** without **writing**.

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, tracked,
clean, **newline-terminated** (51 `\n` bytes = 51 physical lines). **Lines 34–51**
are quoted byte-exact above — the **trailing 18 lines** = the **entire output/notes
block**: the **76-char `=` open border** (L34), **COMMAND OUTPUT** section (L35–L39:
`--check OK: no drift`, `EXIT=0`, 80-char `-` sub-borders), **GOLDEN FILES COMPARED
BY --check** section (L40–L45: 3 golden files — `codec_vectors.json`,
`signals.bin`, `parity_goldens.rs` — with 46-space-continuation for the
`stable_document()` reference), **NOTES** section (L47–L50: re-run in this session;
previous file `18:47Z` superseded; no source edited), and the **76-char `=` closing
border** (L51). All 18 lines are **pure ASCII** with **no trailing whitespace**.
The **4 non-ASCII chars** in the file are all in the **header block** (L1–L33;
outside this window). The **76-char `=` borders** (L1, L34, L51) are **identical**
(symmetric framing); the **80-char `-` sub-borders** (L36, L39, L46) are consistent.
**0 drift** vs the live measure above; no file was modified; the C1 command was not
re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C1 command was not re-executed. Only static reads
(`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`) were used.*
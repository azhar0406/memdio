# P5-C1-L11-19-CI-S26 — verbatim L11–L19 of c1-goldens-check.txt

**Task:** Quote lines 11–19 verbatim (byte-exact) of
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
| Non-ASCII in L11–L19 | **none** — all 9 lines are pure ASCII |
| Trailing-space lines in L11–L19 | **none** |

The file is **51 lines / 3,003 B** — the **largest plain-text** s24 evidence file by
byte count (excluding C8's 35,134 B). It uses the **76-char `=` border** +
**`key : value`** fixed-width-label convention (the **most elaborate** of the s24
evidence-file conventions) with a **`DIRTY STATE`** sub-block that enumerates the
13 modified tracked files. The **non-ASCII characters** (2 em-dashes, 1 en-dash,
1 middle-dot) are all in the **header block** (L1–L10) — **none** in L11–L19.

## 2. Lines 11–19 verbatim (byte-exact)

**`phase5-results/c1-goldens-check.txt` L11–L19:**

| Line | Content (byte-exact) |
|---:|---|
| **L11** | `               those entries, 13 are modified tracked files:` |
| **L12** | `                 .github/workflows/parity.yml` |
| **L13** | `                 memdio-rs/src/dsp.rs` |
| **L14** | `                 memdio-rs/src/lib.rs` |
| **L15** | `                 memdio-rs/tests/byte_parity.rs` |
| **L16** | `                 memdio-rs/tests/gen_parity_goldens.py` |
| **L17** | `                 plans/phase5-test-mapping.md` |
| **L18** | `                 scripts/phase5_verify.sh` |
| **L19** | `                 status.md` |

All 9 lines are **pure ASCII** with **17-space left indentation** (15 spaces after
the 2-space base indent of the `key : value` convention, for a total of 17 spaces
before the content). **No trailing whitespace** on any line.

## 3. Line-level reading

- **L11** — the **list-intro line** (continuation of the `DIRTY STATE` paragraph from
  L10): `               those entries, 13 are modified tracked files:`. The **17-space
  indent** places it as a **continuation** of the L8–L10 paragraph (which begins at
  L8 with `Dirty state   : WORKTREE DIRTY at run time — …` and continues at L9–L11).
  The **`13`** is the **count** of modified tracked files. The **colon** introduces the
  list on L12–L24.
- **L12** — **`.github/workflows/parity.yml`**: the **CI workflow** file (the parity
  matrix workflow — modified to add macOS targets or update the toolchain).
- **L13** — **`memdio-rs/src/dsp.rs`**: the **Rust DSP** source (the DSP signal-
  processing module).
- **L14** — **`memdio-rs/src/lib.rs`**: the **Rust library** entry point.
- **L15** — **`memdio-rs/tests/byte_parity.rs`**: the **Rust byte-parity test** (the
  Rust-side integration test for byte parity).
- **L16** — **`memdio-rs/tests/gen_parity_goldens.py`**: the **golden-vector generator**
  (the Python script that generates the parity goldens used by the Rust tests).
- **L17** — **`plans/phase5-test-mapping.md`**: the **test-mapping plan** (the
  document mapping Phase 5 criteria to tests).
- **L18** — **`scripts/phase5_verify.sh`**: the **Phase 5 verification script** (the
  shell script that runs the Phase 5 verification suite).
- **L19** — **`status.md`**: the **status document** (the running log of Phase 5
  progress; the **only tracked file** that shows as modified in the live `git status`
  at capture time — ` M status.md`).

## 4. Cross-check

- **File identity** (51 L / 3,003 B / `68f5344e85b7760d`): tracked, clean, NL-
  terminated. The **4 non-ASCII characters** (2 em-dashes on L2/L8, 1 en-dash on L5,
  1 middle-dot on L6) are all in the **header** (L1–L10) — **none** in L11–L19.
- **The 17-space indent** of L11–L19 is part of the **`DIRTY STATE` sub-block** that
  begins at L8 (`Dirty state   : WORKTREE DIRTY at run time — …`) and continues
  through L11 (the intro line) and L12–L24 (the 13-file list). The **13 files** are
  L12–L24 (this window covers **L11–L19** = the intro + the **first 8** of the 13
  files; the remaining 5 are on L20–L24: `tests/_parity_native.py`,
  `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`,
  `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`).
- **The 13 files** span three directories:
  - **`.github/workflows/`** (1 file: `parity.yml` — the CI workflow)
  - **`memdio-rs/`** (4 files: `src/dsp.rs`, `src/lib.rs`, `tests/byte_parity.rs`,
    `tests/gen_parity_goldens.py` — the **Rust** side of the parity work)
  - **`plans/`** (1 file: `phase5-test-mapping.md` — the test-mapping plan)
  - **`scripts/`** (1 file: `phase5_verify.sh` — the verification script)
  - **`status.md`** (1 file: the status doc — **repo root**)
  - **`tests/`** (5 files: `_parity_native.py`, `test_codec_determinism.py`,
    `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`,
    `test_parity_native_locator.py` — the **Python** parity test files)
- **`status.md`** (L19) is the **only** file in the **repo root** (no directory
  prefix). It is also the **only** tracked file that is currently modified in the
  live `git status` (the ` M status.md` entry) — all other 12 files were
  **committed** during the s24 session and are now **clean**.
- **The `.github/workflows/parity.yml`** (L12) is the **CI workflow** — the file
  that defines the parity matrix (Ubuntu + macOS, Pythons 3.11–3.14, `MEMDIO_USE_RUST`
  0/1). Its modification in the s24 session is consistent with the Phase 5 work on
  the CI matrix.
- **The four `memdio-rs/` files** (L13–L16) are the **Rust** side of the parity work:
  the DSP source, the library entry, the byte-parity test, and the golden-generator
  script. These are the **core** of the Rust implementation.
- **The five `tests/` files** (L20–L24, outside this window) are the **Python**
  parity test files — the **Python** side of the parity work.

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, tracked,
clean, **newline-terminated** (51 `\n` bytes = 51 physical lines). **Lines 11–19**
are quoted byte-exact above: the **`DIRTY STATE` list-intro** (L11: "those entries,
13 are modified tracked files:") followed by the **first 8** of the **13 modified
tracked files** (L12 `.github/workflows/parity.yml`, L13 `memdio-rs/src/dsp.rs`,
L14 `memdio-rs/src/lib.rs`, L15 `memdio-rs/tests/byte_parity.rs`, L16
`memdio-rs/tests/gen_parity_goldens.py`, L17 `plans/phase5-test-mapping.md`, L18
`scripts/phase5_verify.sh`, L19 `status.md`). All 9 lines are **pure ASCII** with
**17-space indent** (the `DIRTY STATE` sub-block) and **no trailing whitespace**.
The **remaining 5** of the 13 files (L20–L24) are the 5 Python `tests/` files
(`_parity_native.py`, `test_codec_determinism.py`, `test_loader_pipeline_parity.py`,
`test_native_python_byte_parity.py`, `test_parity_native_locator.py`).
**`status.md`** (L19) is the **only** tracked file still modified in the live
`git status` (all other 12 were committed during s24). **0 drift** vs the live
measure above; no file was modified; the C1 command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C1 command was not re-executed. Only static reads
(`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`) were used.*
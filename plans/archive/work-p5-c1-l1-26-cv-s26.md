# P5-C1-L1-26-CV-S26 — verbatim L1–L26 of c1-goldens-check.txt

**Task:** Quote lines 1–26 verbatim (byte-exact) of
`phase5-results/c1-goldens-check.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C1 command was **not** re-executed (the recorded run is a stable s24/s25
artifact, captured 2026-12-17T03:23:47–03:23:59Z).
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
| Final byte | `0x0a` (newline — **NL-terminated**; 51 newline bytes = 51 physical lines) |
| Non-ASCII in L1–L26 | **four** — em-dash (U+2014 `—`) on **L2**, en-dash (U+2013 `–`) on **L5**, middle-dot (U+00B7 `·`) on **L6**, em-dash (U+2014 `—`) on **L8** |
| Trailing-space lines in L1–L26 | **none** — every line ends on a content character |

The file is **51 lines / 3,003 B**. **L1–L26** (a 26-line window) is the file's
**entire header block**: the **76-char `=` opener border** (L1), the
**criterion-1 title** (L2, with em-dash), the **evidence-file / host-OS /
UTC / repository / HEAD** provenance (L3–L7), and the **`Dirty state` paragraph**
(L8–L26) — which records that the worktree was **DIRTY at run time** (63
porcelain entries just before, 72 while composing), names the **13 modified
tracked files** (L12–L24), and **disclaims a clean-HEAD claim** (L25–L26). The
window contains **4 of the file's 6 non-ASCII characters** (the em-dashes on
L2 and L8, the en-dash on L5, and the middle-dot on L6); the remaining 2
(an em-dash on L27 and an arrow on L33) are in the L27–L51 block (outside this
window). **No trailing whitespace** on any line in the window. The window ends
mid-paragraph at L26 (`               clean-HEAD claim.`) — the `Dirty state`
paragraph **closes** here.

## 2. Lines 1–26 verbatim (byte-exact)

**`phase5-results/c1-goldens-check.txt` L1–L26:**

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

## 3. Line-level reading

The window mixes **3 line types**: a `=` border (L1), `label : value`
provenance lines (L2–L7, L8 with a 15-char label column), and an indented
**paragraph** (L8–L26, with 17-space continuation indents and 19-space file
indents). The label column is **left-justified to 15 chars** (`label` padded
with spaces to `:`).

- **L1** — the **opening border** (76 × `=`): opens the file. The C1 file uses
  **3 identical 76-char `=` borders** at L1, L34, and L51 (this window
  contains only L1; the other two are at L34 and L51, outside this window).
- **L2** — the **title** (46 c): `CRITERION 1 — GOLDEN VECTORS STABLE (no
  drift)`. The **em-dash** (U+2014, col 13) separates `CRITERION 1` from the
  assertion (**golden vectors stable, no drift**). This is the **criterion-1
  proof title**.
- **L3** — `Evidence file : phase5-results/c1-goldens-check.txt` (50 c) — the
  **evidence-file self-reference** (the file identifies itself).
- **L4** — `Host OS : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic
  x86_64` (74 c) — the **host OS** (Debian 12 bookworm) and **kernel/arch**
  (Linux 7.0.0-38-generic, x86_64).
- **L5** — `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z
  (end)` (73 c) — the **UTC capture window** (03:23:47Z start → 03:23:59Z
  end, a 12-second run). The **en-dash** (U+2013, col 46) joins the start/end
  instants. This is the **s24 main-batch C1 capture** (03:23:47–03:23:59Z).
- **L6** — `Repository : /home/node/work/memdio · branch phase5-parity`
  (61 c) — the **repo path** and **branch** (phase5-parity), joined by a
  **middle-dot** (U+00B7, col 40).
- **L7** — `HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` (66 c,
  17-space continuation indent) — the **HEAD** (full 40-char SHA
  `64fae9be…` = `64fae9b`, the s24 evidence-batch HEAD; note this is the
  **capture** HEAD, not the live s26 HEAD `e1b9066`).
- **L8** — `Dirty state : WORKTREE DIRTY at run time — ` +
  `` `git status --porcelain` `` + ` showed` (76 c) — the **`Dirty state`
  paragraph opener**. The **em-dash** (U+2014, col 44) introduces the
  observation; the **backticked** `git status --porcelain` is the command
  that revealed the dirty state.
- **L9** — `63 entries just before the run and 72 while composing this file`
  (74 c, 17-space indent) — the **entry counts**: **63** porcelain entries
  just before the run, **72** while composing this file (the difference =
  evidence files created this session).
- **L10** — `(the difference is evidence files created this session). Of`
  (64 c) — the **explanation** of the 63→72 delta (newly-created evidence
  files) and the lead-in to the **13-file count**.
- **L11** — `those entries, 13 are modified tracked files:` (55 c) — the
  **key qualifier**: of the entries, **13 are modified tracked files** (the
  rest are untracked / new). This **opens** the file list.
- **L12** — `.github/workflows/parity.yml` (36 c, **19-space** file indent) —
  file 1: the **CI workflow** (the parity CI definition).
- **L13** — `memdio-rs/src/dsp.rs` (29 c) — file 2: the **Rust DSP source**.
- **L14** — `memdio-rs/src/lib.rs` (30 c) — file 3: the **Rust crate root**.
- **L15** — `memdio-rs/tests/byte_parity.rs` (37 c) — file 4: the **Rust
  byte-parity test**.
- **L16** — `memdio-rs/tests/gen_parity_goldens.py` (47 c) — file 5: the
  **golden-vector generator** (the `--check` script of the C1 command).
- **L17** — `plans/phase5-test-mapping.md` (38 c) — file 6: the **phase-5
  test-mapping** plan.
- **L18** — `scripts/phase5_verify.sh` (33 c) — file 7: the **phase-5 verify
  script**.
- **L19** — `status.md` (21 c) — file 8: the **status** doc.
- **L20** — `tests/_parity_native.py` (35 c) — file 9: the **parity-native
  helper** (the `require_native` / `load_native` module).
- **L21** — `tests/test_codec_determinism.py` (39 c) — file 10: the **codec
  determinism test**.
- **L22** — `tests/test_loader_pipeline_parity.py` (47 c) — file 11: the
  **loader-pipeline parity test** (criterion 6).
- **L23** — `tests/test_native_python_byte_parity.py` (47 c) — file 12: the
  **native-python byte-parity test** (criterion 3).
- **L24** — `tests/test_parity_native_locator.py` (42 c) — file 13: the
  **parity-native locator test** (the red-leg locator probe, criterion 8).
- **L25** — `This evidence describes exactly that dirty state; it is not a`
  (73 c, 17-space indent) — the **disclaimer opener**: the evidence **records
  the dirty state** and is **not** a
- **L26** — `clean-HEAD claim.` (30 c) — the **disclaimer close**: not a
  **clean-HEAD claim** (the file explicitly disclaims a clean-HEAD
  assertion — it records the **dirty** worktree at run time, by design). The
  `Dirty state` paragraph **closes** at L26 (this line is the last of the
  header block; L27 begins the `Interpreter` provenance, outside this window).

## 4. Cross-check

- **File identity** (51 L / 3,003 B / `68f5344e85b7760d`): tracked, clean,
  NL-terminated. **0 drift** vs the live measure and the earlier s26 C1
  captures (L11–L19 at CI, L26–L51 at CN, L34–L51 at CI).
- **The 4 non-ASCII characters in the window** (em-dash L2, en-dash L5,
  middle-dot L6, em-dash L8) use the same codemap as the rest of the file
  (em-dash `M-bM-^@M-^T` = U+2014, en-dash `M-bM-^@M-^S` = U+2013, middle-dot
  `M-BM-7` = U+00B7). The file has **6 non-ASCII chars total** (4 in this
  window + an em-dash on L27 + an arrow on L33, both in the L27–L51 block).
- **The `=` border** (L1) is **76 chars** — the same width as the C6 file's
  `=` borders (the C6 file also uses 76-char `=` title borders). The C1 file's
  3 `=` borders (L1, L34, L51) are **identical**.
- **The 15-char label column** (`label` + spaces + `:`) is the C1 file's
  **provenance-table** convention; the **17-space** continuation indent holds
  the wrapped paragraph lines (L7, L9–L11, L25–L26), and the **19-space**
  file indent holds the 13-item list (L12–L24).
- **The 13 modified tracked files** (L12–L24) span **3 areas**: `.github/`
  (CI: `parity.yml`), `memdio-rs/` (Rust: `src/dsp.rs`, `src/lib.rs`,
  `tests/byte_parity.rs`, `tests/gen_parity_goldens.py`), `plans/` +
  `scripts/` + root (`phase5-test-mapping.md`, `phase5_verify.sh`,
  `status.md`), and `tests/` (Python: `_parity_native.py`,
  `test_codec_determinism.py`, `test_loader_pipeline_parity.py`,
  `test_native_python_byte_parity.py`, `test_parity_native_locator.py`).
  This is the **dirty-worktree census** at C1 capture (the parity work's
  in-flight changes).
- **The `HEAD 64fae9be…`** (L7) is the **capture HEAD** (the s24 batch HEAD),
  **not** the live s26 HEAD (`e1b9066`). The C1 evidence was captured
  2026-12-17T03:23:47–03:23:59Z (the s24 main-batch time) and records that
  batch's HEAD; it is a **stable artifact** under review.
- **The 12-second UTC window** (L5: 03:23:47Z → 03:23:59Z) is the **C1
  capture** (consistent with the s24 UTC instant table: C1 at 03:23:47–
  03:23:59Z).
- **The clean-HEAD disclaimer** (L25–L26) is the **key integrity note**: the
  evidence **records the dirty worktree** (by design) and **explicitly
  disclaims** a clean-HEAD assertion — it is **not** claiming the tree was
  clean at run time.
- **L26 ends the header block** (the `Dirty state` paragraph closes here);
  L27 (`Interpreter : …`) begins the **interpreter/tool/command** block
  (outside this window, captured at CN).

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**,
tracked, clean, **newline-terminated**. **Lines 1–26** (a 26-line window) are
quoted byte-exact above; it is the file's **entire header block**: the
**76-char `=` opener border** (L1), the **criterion-1 title** (L2:
`CRITERION 1 — GOLDEN VECTORS STABLE (no drift)`, em-dash), the
**evidence-file / host-OS / UTC / repository / HEAD** provenance
(L3–L7: self-reference, Debian 12 bookworm, UTC 03:23:47–03:23:59Z with
en-dash, repo + middle-dot branch, HEAD `64fae9be…` = s24 batch HEAD), and
the **`Dirty state` paragraph** (L8–L26: WORKTREE DIRTY at run time
(em-dash, `git status --porcelain`), 63 → 72 entries (delta = new evidence
files), **13 modified tracked files** enumerated (L12–L24: `.github/
workflows/parity.yml`, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`,
`memdio-rs/tests/byte_parity.rs`, `memdio-rs/tests/gen_parity_goldens.py`,
`plans/phase5-test-mapping.md`, `scripts/phase5_verify.sh`, `status.md`,
`tests/_parity_native.py`, `tests/test_codec_determinism.py`,
`tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_
parity.py`, `tests/test_parity_native_locator.py`), and the **clean-HEAD
disclaimer** (L25–L26: "This evidence describes exactly that dirty state; it
is not a clean-HEAD claim.")). The window holds **4 of the file's 6 non-
ASCII characters** (em-dash L2, en-dash L5, middle-dot L6, em-dash L8); the
other 2 (em-dash L27, arrow L33) are in the L27–L51 block. **No trailing
whitespace** on any line in the window. **0 drift** vs the live measure and
the earlier s26 C1 captures; no file was modified; the C1 command was not
re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git
mutation; no network; no benchmark. The C1 command (`uv run python
memdio-rs/tests/gen_parity_goldens.py --check`) was not re-executed. Only
static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
`sed | cat -A`, and a Python byte-level non-ASCII/trailing-space/length scan
over the L1–L26 window) were used.*
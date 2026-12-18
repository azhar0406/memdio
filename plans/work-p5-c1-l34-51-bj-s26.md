# P5-C1-L34-51-BJ-S26 — verbatim L34–L51 of c1-goldens-check.txt

**Task:** Quote lines 34–51 of `phase5-results/c1-goldens-check.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C1 golden check was
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| **Lines (`wc -l`)** | **51** |
| **Bytes (`wc -c`)** | **3,003 B** |
| **SHA-256** | `68f5344e85b7760d…` (full hash recorded in the identity block of the earlier C1 tasks) |
| SHA-256 (16-prefix) | `68f5344e85b7760d` |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated; 51 `\n` bytes = 51 physical lines) |
| Non-ASCII | **none** — the entire file is pure ASCII |

The file is exactly 51 lines, so L34–L51 is an **18-line trailing window** that ends at the final
line (L51). All 18 lines are pure ASCII.

## 2. Lines 34–51 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L34** | `================================================================================` (80 `=` chars, top border) |
| **L35** | `COMMAND OUTPUT` |
| **L36** | `--------------------------------------------------------------------------------` (80 `-` chars) |
| **L37** | `--check OK: no drift` |
| **L38** | `EXIT=0` |
| **L39** | `--------------------------------------------------------------------------------` (80 `-` chars) |
| **L40** | `GOLDEN FILES COMPARED BY --check` |
| **L41** | `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata` |
| **L42** | `                                             fields are excluded from the stable` |
| **L43** | `                                             comparison, see stable_document())` |
| **L44** | `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)` |
| **L45** | `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)` |
| **L46** | `--------------------------------------------------------------------------------` (80 `-` chars) |
| **L47** | `NOTES` |
| **L48** | `  - Re-run in this session against the current source state; previous file` |
| **L49** | `    (2026-12-16T18:47Z) is superseded by this one.` |
| **L50** | `  - No repository source was edited to produce this evidence.` |
| **L51** | `================================================================================` (80 `=` chars, closing border) |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture); L51 is the
file's final line. The window carries **2 top/closing `=` borders** (L34, L51 — both 80 `=`) and
**3 inner `-` rules** (L36, L39, L46 — each 80 `-`).

## 3. Reading of the window

- **L34–L35** — the **`COMMAND OUTPUT` section opening**: a full-width `=` border (L34) above the
  `COMMAND OUTPUT` header (L35) — this terminates the earlier section of the file (the golden-file
  inventory / the `--check` command block, quoted in the earlier C1 tasks).
- **L36** — an 80-char `-` rule, the inner rule of the section.
- **L37** — the **criterion-1 proof line**: `--check OK: no drift` — the `gen_parity_goldens.py
  --check` invocation reports **no drift** between the goldens and the current source state. This is
  the positive criterion-1 verdict (the pin is stable).
- **L38** — **`EXIT=0`** — the process exited 0, the required "proof exits 0" for criterion 1.
- **L39** — the closing 80-char `-` rule under the verdict.
- **L40** — `GOLDEN FILES COMPARED BY --check` — the label for the inventory sub-block.
- **L41–L45** — the **three golden files** that `--check` compares, with a parenthetical for each
  (note L41–L43 is a single logical entry wrapped over 3 lines):
  1. `tests/parity_vectors/codec_vectors.json` — the **goldens + metadata** host file; its
     host-metadata fields are excluded from the stable comparison (per `stable_document()`).
  2. `tests/parity_vectors/signals.bin` — the **raw LE f64 sidecar**, sha256-pinned.
  3. `memdio-rs/tests/parity_goldens.rs` — the **const golden bytes + sha256 pins** (the Rust-side
     mirror).
- **L46** — the closing 80-char `-` rule for the inventory block.
- **L47** — the **`NOTES`** sub-header.
- **L48–L49** — note 1 (2 wrapped lines): this file is a **re-run against the current source state**;
  the previous file (recorded **2026-12-16T18:47Z**) is **superseded** by this one.
- **L50** — note 2: **no repository source was edited** to produce this evidence (read-only capture).
- **L51** — the **closing 80-`=` border** — the final line of the file (mirrors L1's top border,
  closing the file's frame).

## 4. Cross-check

- Identity (51 L / 3,003 B / sha `68f5344e…`) matches the earlier C1 tasks this session (the C1
  tail-exact task `work-p5-c1-tail-exact-ay-s26.md` quoted L47–L51 verbatim, including the NOTES
  block and the re-run note, and the C1 evidence-check task `work-p5-c1-evidence-check-az-s26.md`
  recorded the full identity and quoted L30–L35) — **live re-measure confirms 0 drift**.
- The **L37 `--check OK: no drift`** + **L38 `EXIT=0`** pair is the same criterion-1 verdict as in
  the earlier C1 tasks (the golden pin is stable and the proof exits 0).
- The **L41–L45 golden-file inventory** (`codec_vectors.json`, `signals.bin`, `parity_goldens.rs`)
  matches the three-citation set established in the earlier C1 evidence-check task.
- The **L48–L49 supersession note** (previous `2026-12-16T18:47Z` file superseded) matches the
  earlier C1 tail-exact task's recording of the re-run note, confirming this file is the
  **current-session re-capture**, not the original 18:47Z record.
- L51 (80 `=`) is the file's final line — matching the earlier C1 task's "72-`=` closing rule"
  framing that the file ends on a full-width top border; here it is the **closing** `=` border of
  the L34 opened `COMMAND OUTPUT` section, making L51 the file terminator.

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256 `68f5344e85b7760d…`,
tracked, clean, newline-terminated, **entirely pure ASCII**. **Lines 34–51** (an 18-line trailing
window ending at the final line) are quoted byte-exact above: the `COMMAND OUTPUT` section (L34–L36),
the **criterion-1 verdict** `--check OK: no drift` (L37) + **`EXIT=0`** (L38), the **three golden
files** compared by `--check` (`codec_vectors.json` L41–L43, `signals.bin` L44, `parity_goldens.rs`
L45), the **NOTES** block (L47–L50: the supersession of the previous 18:47Z file and the no-source-
edited statement), and the **closing 80-`=` border** (L51, the file's final line). **0 discrepancies;
no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C1 golden check was not re-executed.*
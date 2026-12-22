# P5-C12-L45-70-BH-S26 — verbatim L45–L70 of c12-rust-verification-loop.txt

**Task:** Quote lines 45–70 of `phase5-results/c12-rust-verification-loop.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C12 loop commands were
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| **Lines (`wc -l`)** | **107** |
| **Bytes (`wc -c`)** | **6,875 B** |
| **SHA-256 (16-prefix)** | `743c2444edc7f215` |
| Git | tracked, clean |
| mtime | 2026-12-17 07:46:33Z |
| Final byte | `\n` (newline-terminated; 107 `\n` bytes = 107 physical lines) |

L45–L70 is a **26-line** interior window (the file is 107 lines; the window starts at L45 — not the
file start — and ends at L70 — not the file end, which is L107). All lines are **pure ASCII** and
newline-terminated.

## 2. Lines 45–70 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L45** | `#   cargo-deny 0.22.3` |
| **L46** | `#   maturin 1.16.0` |
| **L47** | `#` |
| **L48** | `# HOST` |
| **L49** | `#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux` |
| **L50** | `#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| **L51** | `#   VERSION_ID="12"` |
| **L52** | `#` |
| **L53** | `# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):` |
| **L54** | `#   1) cargo fmt --check` |
| **L55** | `#   2) cargo clippy --all-targets -- -D warnings` |
| **L56** | `#   3) cargo test --locked` |
| **L57** | `#   4) cargo machete` |
| **L58** | `#   5) cargo deny check` |
| **L59** | `#   then: ../.venv/bin/maturin develop --locked` |
| **L60** | `#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| **L61** | `#` |
| **L62** | `# RESULTS (UTC window, exit code)` |
| **L63** | `#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0` |
| **L64** | `#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0` |
| **L65** | `#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0` |
| **L66** | `#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0` |
| **L67** | `#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0` |
| **L68** | `#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0` |
| **L69** | `#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0` |
| **L70** | `#` |

## 3. Reading of the window

- **L45–L46** — the **tail of the fixed-toolchain list** (`cargo-deny 0.22.3`, `maturin 1.16.0`),
  completing the pinned toolchain provenance (the earlier lines list the Rust 1.85.0 toolchain,
  `uv`, and the remaining pinned versions).
- **L47** — empty `#` separator.
- **L48–L51** — the **HOST** block: `Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux`,
  `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `VERSION_ID="12"` — the exact pinned host
  (Debian 12 bookworm, kernel 7.0.0-38-generic).
- **L52** — empty `#` separator.
- **L53–L60** — the **COMMANDS** block: the **7 sequential loop steps**, all **from `memdio-rs/`
  with the pinned 1.85.0 toolchain**:
  1. (L54) `cargo fmt --check`
  2. (L55) `cargo clippy --all-targets -- -D warnings`
  3. (L56) `cargo test --locked`
  4. (L57) `cargo machete`
  5. (L58) `cargo deny check`
  6. (L59) `then: ../.venv/bin/maturin develop --locked`
  7. (L60) `then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q
     tests/test_native_python_byte_parity.py`
- **L61** — empty `#` separator.
- **L62–L69** — the **RESULTS** block: each of the 7 steps with its **UTC window** and **exit code**,
  **all `exit 0`**:
  - `fmt`       `07:46:04Z .. 07:46:05Z`  exit 0
  - `clippy`    `07:46:05Z .. 07:46:07Z`  exit 0
  - `test`        `07:46:07Z .. 07:46:08Z`  exit 0
  - `machete`    `07:46:08Z .. 07:46:08Z`  exit 0
  - `deny`        `07:46:08Z .. 07:46:09Z`  exit 0
  - `maturin`    `07:46:09Z .. 07:46:10Z`  exit 0
  - `pytest`      `07:46:10Z .. 07:46:11Z`  exit 0
  (all 7 within the ~7-second **07:46:04Z–07:46:11Z** window, each exiting 0.)
- **L70** — empty `#` separator (closes the RESULTS block; the **Output detail** block begins at
  L71, just outside this window).

## 4. Cross-check

- Identity (107 L / 6,875 B / sha `743c2444…`) matches the earlier C12 tasks this session (C12
  evidence-facts AP, C12 mid-lines AX, and C12 L45–90 BB) — **live re-measure confirms 0 drift**.
- L45–L70 in this report are **byte-identical** to the same lines quoted in
  `work-p5-c12-l45-90-bb-s26.md` (L45–L70 there), confirming internal consistency across this
  session's C12 windows.
- The **7-command loop** (L53–L60) and the **7 all-`exit 0` result rows** (L63–L69) match the
  canonical C12 loop (fmt / clippy / test / machete / deny + `maturin develop --locked` + pytest
  native-parity), and the **07:46:04Z–07:46:11Z** UTC window is the same ~7-second execution window
  the raw logs under `c12-raw-final-s24-fix2/` record (7 methods, all exit 0, 07:45:57–07:46:11Z).
- The pinned **1.85.0** toolchain (L53) is the post-toolchain-fix Rust version — consistent with this
  file being the canonical **post-toolchain-fix** re-record (superseding the pre-toolchain-fix
  predecessor `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`).

## 5. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 B**, SHA-256
**`743c2444edc7f215…`**, tracked, clean, newline-terminated. **Lines 45–70** (a 26-line interior
window) are quoted byte-exact above: the tail of the pinned-toolchain list (L45–46), the **HOST**
block (Debian 12 bookworm, L48–51), the **7 sequential COMMANDS** from `memdio-rs/` on the pinned
1.85.0 toolchain (L53–60: fmt/clippy/test/machete/deny + `maturin develop --locked` + pytest
native-parity), and the **7 all-`exit 0` RESULTS** rows in the ~7-second 07:46:04Z–07:46:11Z window
(L62–69), closing on the empty `#` separator (L70). L45–L70 are byte-identical to the earlier
C12 L45–90 window. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark/test/build run.*
# P5-C12-L45-90-BB-S26 — verbatim L45–L90 of c12-rust-verification-loop.txt (revised per review)

**Task:** Quote lines 45–90 of `phase5-results/c12-rust-verification-loop.txt` verbatim (byte-exact).
**Revision:** applies the two required changes in `plans/review-work-p5-c12-l45-90-bb-s26.md` (CHANGES_REQUESTED): (1) the L73 inline code span now uses double-backtick outer delimiters so the literal backticks around `dev` render correctly; (2) the false one-to-one claim tying the 7 `test result: ok.` lines to all 13 raw files is replaced with the three accurate, separately-stated relationships. The 46-line quoted window, identity, and all measurements are unchanged.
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

L45–L90 is a **46-line** interior window (the file is 107 lines; the window starts at L45 — not the
file start — and ends at L90 — not the file end, which is L107).

## 2. Lines 45–90 verbatim (byte-exact)

All lines are pure ASCII and newline-terminated (each carries a trailing `$` in the `cat -A`
capture L45–L90). The window covers the **tail of the toolchain list, the HOST, the COMMANDS, the
RESULTS, the Output detail, and the start of the NATIVE BINDING** blocks.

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
| **L71** | `# Output detail:` |
| **L72** | `#   fmt:      no output (clean).` |
| **L73** | ``#   clippy:   0 warnings, 0 errors;     Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.41s`` |
| **L74** | `#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests` |
| **L75** | `#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s` |
| **L76** | `#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| **L77** | `#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s` |
| **L78** | `#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s` |
| **L79** | `#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s` |
| **L80** | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| **L81** | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| **L82** | `#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!` |
| **L83** | `#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)` |
| **L84** | `#` |
| **L85** | `# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)` |
| **L86** | `#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| **L87** | `#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| **L88** | `#   size_bytes=9188200 mtime=Dec 17 07:46` |
| **L89** | `#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| **L90** | `#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)` |

## 3. Reading of the window

- **L45–L46** — the **tail of the fixed-toolchain list** (`cargo-deny 0.22.3`, `maturin 1.16.0`).
- **L47–L51** — the **HOST** block: `Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux`,
  `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `VERSION_ID="12"` — i.e. the exact pinned host.
- **L52** — empty `#` separator.
- **L53–L60** — the **COMMANDS** block: the 7 sequential loop steps **from `memdio-rs/` with the
  pinned 1.85.0 toolchain**:
  1. `cargo fmt --check`
  2. `cargo clippy --all-targets -- -D warnings`
  3. `cargo test --locked`
  4. `cargo machete`
  5. `cargo deny check`
  6. `then: ../.venv/bin/maturin develop --locked`
  7. `then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q
     tests/test_native_python_byte_parity.py`
- **L61** — empty `#` separator.
- **L62–L69** — the **RESULTS** block: each of the 7 steps with its **UTC window** and **exit code**,
  all `exit 0`:
  - `fmt`  `07:46:04Z .. 07:46:05Z`  exit 0
  - `clippy` `07:46:05Z .. 07:46:07Z`  exit 0
  - `test`        `07:46:07Z .. 07:46:08Z`  exit 0
  - `machete`   `07:46:08Z .. 07:46:08Z`  exit 0
  - `deny`        `07:46:08Z .. 07:46:09Z`  exit 0
  - `maturin`    `07:46:09Z .. 07:46:10Z`  exit 0
  - `pytest`      `07:46:10Z .. 07:46:11Z`  exit 0
  (all 7 within the ~7-second 07:46:04Z–07:46:11Z window, all exit 0).
- **L70** — empty `#` separator.
- **L71–L83** — the **Output detail** block (the per-method digest): `fmt` no output (clean);
  `clippy` 0 warnings / 0 errors / Finished `dev` profile in 2.41 s; `test` the **7** `test
  result: ok.` lines (29/72/5/8/1/0/0 passed, all 0 failed); `machete` no unused dependencies;
  `deny` advisories/bans/licenses/sources ok (3 non-fatal license-not-encountered warnings for
  0BSD/Unlicense/Zlib).
- **L84** — empty `#` separator.
- **L85–L90** — the **NATIVE BINDING** block (rebuilt by `maturin develop --locked`, CPython 3.11):
  the `.so` path (`memdio_rs_native.cpython-311-x86_64-linux-gnu.so`), its **sha256
  `d70bd1e9…6a5`** (L87), **size_bytes=9,188,200** (L88), **build_id `142fc95a…`** (L89), and the
  built wheel `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl` (maturin 1.16.0, L90).

## 4. Cross-check

- Identity (107 L / 6,875 B / sha `743c2444…`) matches the earlier C12 tasks (C12 evidence-facts AP
  and C12 mid-lines AX, which quoted L71–L107) — **live re-measure confirms 0 drift**.
- L71–L90 in this report are **byte-identical** to the same lines quoted in `work-p5-c12-mid-lines-ax-s26.md`
  (L71–L90 there), confirming internal consistency across this task's two windows.
- The 7-command loop (L53–L60) and the 7 all-`exit 0` result rows (L63–L69) match the canonical C12
  loop described in the earlier tasks (fmt/clippy/test/machete/deny + maturin develop + pytest),
  and the **7 `test result: ok.` lines** (L75–L81) are the seven suite-level result lines in `test.log`
  (pass counts 29/72/5/8/1/0/0, all 0 failed) — one per test suite, not a one-to-one mapping onto the raw
  files. Three distinct relationships hold separately: (a) L63–L69's 7 command rows match the 7
  zero-exit rows in `results.tsv`; (b) the raw directory `c12-raw-final-s24-fix2/` holds 7 logs plus
  6 other files (13 total); (c) `test.log` contains the 7 suite-level result lines with pass counts
  29/72/5/8/1/0/0.
- The `.so` sha `d70bd1e9…` + size `9,188,200` + build_id `142fc95a…` (L87–L89) are the exact
  provenance for the freshly rebuilt native binding — consistent with the NATIVE BINDING block
  described in the C12 mid-lines task.

## 5. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 B**, SHA-256
**`743c2444edc7f215…`**, tracked, clean, newline-terminated. **Lines 45–90** (a 46-line interior
window) are quoted byte-exact above: the tail of the pinned-toolchain list (L45–46), the **HOST**
block (Debian 12 bookworm, L48–51), the **7 sequential COMMANDS** from `memdio-rs/` on the pinned
1.85.0 toolchain (L53–60), the **7 all-`exit 0` RESULTS** rows in the ~7-second 07:46:04Z–07:46:11Z
window (L62–69), the per-method **Output detail** digest (L71–83, including the 7 `test result: ok.`
lines 29/72/5/8/1/0/0), and the open of the **NATIVE BINDING** provenance (L85–90: `.so` sha
`d70bd1e9…`, size 9,188,200, build_id `142fc95a…`, wheel). L71–L90 are byte-identical to the earlier
C12 mid-lines window. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark/test/build run.*
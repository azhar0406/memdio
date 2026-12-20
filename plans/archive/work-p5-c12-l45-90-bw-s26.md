# P5-C12-L45-90-BW-S26 — L45-90 of `c12-rust-verification-loop.txt`

**Task:** quote lines 45-90 verbatim of `phase5-results/c12-rust-verification-loop.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size / lines | 6,875 B / 107 lines |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |

## L45-90 (verbatim)

```
#   cargo-deny 0.22.3
#   maturin 1.16.0
#
# HOST
#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux
#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
#   VERSION_ID="12"
#
# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):
#   1) cargo fmt --check
#   2) cargo clippy --all-targets -- -D warnings
#   3) cargo test --locked
#   4) cargo machete
#   5) cargo deny check
#   then: ../.venv/bin/maturin develop --locked
#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
#
# RESULTS (UTC window, exit code)
#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0
#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0
#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0
#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0
#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0
#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0
#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0
#
# Output detail:
#   fmt:      no output (clean).
#   clippy:   0 warnings, 0 errors;     Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.41s
#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests
#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s
#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s
#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!
#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)
#
# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)
#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   size_bytes=9188200 mtime=Dec 17 07:46
#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)
```

L47, L52, L61, L70 and L84 are a single `#`. All lines end with a single LF.

## Result

L45-90 quoted above: the end of VERSIONS, HOST, the sequential COMMANDS list, the RESULTS table (all seven steps exit 0), the Output detail block (clippy clean; seven test binaries 29/72/5/8/1/0/0 passed, all ok; machete clean; deny ok with 3 non-fatal warnings), and the NATIVE BINDING provenance (so path, sha256, size, build id, wheel). Whole file: 6,875 B, 107 lines, SHA-256 `743c2444…6fe79`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l45-90-bw-s26.md` | created (this report) |

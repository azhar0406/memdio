# P5-C12-RAW-DIR-COUNT-E-S26 — file count + listing of phase5-results/c12-raw-final-s24-fix2

**Task:** Count the files under `phase5-results/c12-raw-final-s24-fix2` and list their names.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The directory
listing and per-file sizes were read statically; no toolchain command was re-run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Directory identity

- Path: `phase5-results/c12-raw-final-s24-fix2/`
- **The directory exists** and is **flat** (no subdirectories: nested dir count = 0).

## 2. File count

| Count | Value |
|---|---:|
| Direct child files (`find -maxdepth 1 -type f`) | **13** |
| Nested subdirectories | **0** |
| All files (incl. any nesting) | **13** |
| Total entries | **13** |

**The directory contains 13 files.**

## 3. The 13 files (name, size, role)

| # | File | Bytes | Role / recorded result |
|---|---|---:|---|
| 1 | `clippy.log` | 137 | clippy output — `Finished dev profile` (no warnings recorded) |
| 2 | `deny.log` | 638 | cargo-deny — `advisories ok, bans ok, licenses ok, sources ok` |
| 3 | `end_utc.txt` | 21 | run end timestamp `2026-12-17T07:46:11Z` |
| 4 | `fmt.log` | **0** | empty — `cargo fmt --check` produced no diff (clean) |
| 5 | `input-hashes.txt` | 1,090 | input SHA-256 pin list |
| 6 | `machete.log` | 139 | cargo-machete — no unused dependencies |
| 7 | `maturin-develop.log` | 459 | maturin develop — installed memdio-rs-0.1.0 (editable) |
| 8 | `native-provenance.txt` | 377 | `size_bytes=9188200`, `build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| 9 | `pytest-native-parity.log` | 793 | `11 passed in 1.38s` |
| 10 | `results.tsv` | 352 | per-method exit summary (see §4) |
| 11 | `start_utc.txt` | 21 | run start timestamp `2026-12-17T07:45:57Z` |
| 12 | `test.log` | 6,549 | full `cargo test` output |
| 13 | `versions.txt` | 195 | tool versions (cargo-deny 0.22.3, maturin 1.16.0, …) |

## 4. Exit summary (from results.tsv)

| Method | start | end | exit |
|---|---|---|---:|
| fmt | 07:46:04Z | 07:46:05Z | **0** |
| clippy | 07:46:05Z | 07:46:07Z | **0** |
| test | 07:46:07Z | 07:46:08Z | **0** |
| machete | 07:46:08Z | 07:46:08Z | **0** |
| deny | 07:46:08Z | 07:46:09Z | **0** |
| maturin | 07:46:09Z | 07:46:10Z | **0** |
| pytest | 07:46:10Z | 07:46:11Z | **0** |

All **7** recorded methods exit **0**. The run window is `start_utc 07:45:57Z` → `end_utc
07:46:11Z`. This is the C12 toolchain-fix "final" raw capture — the one whose `results.tsv` shows
all five criteria-12 methods (fmt, clippy, test, machete, deny) plus maturin and the native
pytest-green leg exiting 0.

## 5. Notable facts

- **`fmt.log` is 0 bytes** — normal for a passing `cargo fmt --check` (no diff produced); recorded
  exit 0 in `results.tsv`.
- **native build id** `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` (native `.so` 9,188,200 bytes) —
  the canonical C12 build identity referenced by the C12 verification-loop evidence.
- **pytest-green leg** `11 passed` matches the 11 native-parity test functions
  (`tests/test_native_python_byte_parity.py`) counted in the P5-C3 tasks.

## 6. Conclusion

`phase5-results/c12-raw-final-s24-fix2/` is a **flat directory of 13 files** (0 subdirectories).
The 13 names are recorded in §3. `results.tsv` records all 7 methods (fmt, clippy, test, machete,
deny, maturin, pytest) at **exit 0** within a 07:45:57Z→07:46:11Z window, and `fmt.log` is
correctly empty (clean check). **Count = 13.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark or toolchain re-run.*
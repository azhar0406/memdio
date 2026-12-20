# P5-C2-BYTES-S26 — FIX: exact byte sizes of the C2 evidence files and the C2 parity test

**Task:** Record, live and read-only, the exact byte sizes of the criterion-2 (Rust byte-parity)
evidence files and the C2 parity test source. This is a **FIX** of `plans/work-p5-c2-bytes-s26.md`
per **`plans/review-work-p5-c2-bytes-s26.md`** (verdict **CHANGES_REQUESTED**).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network; no cargo/pytest/benchmark run. The original report was
left **untouched**.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Corrections applied vs the original `work-p5-c2-bytes-s26.md`

Both required changes from the review were applied (all live-verified against the current tree):

| Review # | Location | Original (wrong) | Corrected here (live-verified) |
|---|---|---|---|
| **1** | `:34–38, 64–65` | "the 20 `#[test]` functions expand to 72 test cases **at runtime** (loop/parametrized surface matrices)" | The 20 standalone `#[test]` functions do **not** expand at runtime. Two `macro_rules!` invocations expand at **compile time** — `s1_tests!` (`memdio-rs/tests/byte_parity.rs:462–495`, 26 entries) and `s8_tests!` (`:610–643`, 26 entries) — each generating 26 harness tests: **20 + 26 + 26 = 72**. Runtime loops assert **within** tests rather than creating harness cases. The evidence records a **historical** run, not a fresh run of the current tree. |
| **2** | `:65–66` | "no file in scope was missing or **stale**" (a freshness claim) | Byte sizes and historical PASS markers establish **existence** and **recorded results**, **not** that all test inputs or the recorded run are current at HEAD. The evidence is frozen at `64fae9b`; `byte_parity.rs` **differs** between `64fae9b` and the current HEAD `e1b9066`. The freshness claim is omitted/bounded; input identity is described instead. |

## 1. C2 evidence files (exact bytes, re-measured live)

| Path | Bytes | Lines | SHA-256 (first 12) |
|---|---:|---:|---|
| `phase5-results/c2-byte-parity-s24.txt` | **4,249** | 102 | `4d16dd2fdad8` |
| `phase5-results/c2-byte-parity-final-s24.txt` | **7,551** | 148 | `b3edf050087c` |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | — | (historical, not in scope) |

## 2. C2 parity test source (exact bytes, re-measured live)

| Path | Bytes | Lines | Tracked |
|---|---:|---:|---|
| `memdio-rs/tests/byte_parity.rs` | **22,600** | 716 | ✓ |

- `byte_parity.rs` is a hand-authored Rust integration test (not a generated artifact); it builds
  its vector tables at runtime (`OnceLock`) and asserts per-surface exact equality (S1 header/CRC32,
  S2 zlib Level-6, S4 RS(255,223), S5 MC3M, S6 encode-side signal, S8 full MEM3 framed blob). It
  contains **20 standalone `#[test]`** top-level functions (lines 442–702). The generator's
  `parity_goldens.rs` supplies the golden vectors (324,897 B, see
  `work-p5-c1-golden-hashes-s26.md`).

## 3. Relationship between test count and evidence

- The C2 test as recorded is one command:
  `cd memdio-rs && cargo test --locked --test byte_parity`.
- **Harness-test composition (compile-time, not runtime):** the **72** harness tests resolve as
  **20** standalone `#[test]` functions (`byte_parity.rs:442–702`) **plus** two `macro_rules!`
  invocations that each expand to 26 generated `#[test]` functions at **compile time**:
  - `s1_tests!` (`byte_parity.rs:462–495`) — 26 entries (`s1_header_C0_EMPTY` … `s1_header_C6_1MIB`);
  - `s8_tests!` (`byte_parity.rs:610–643`) — 26 entries (`s8_framed_C0_EMPTY` … `s8_framed_C6_1MIB`).
  - Total: **20 + 26 + 26 = 72**.
- **Runtime loops do not create harness cases.** Helper fns such as `check_header` / `check_framed`
  are exercised by the generated tests and contain surface matrices/loops, but those loops assert
  **within** a single test function rather than spawning new cargo test cases. So the 72 is a
  compile-time-resolved harness count, not a runtime-expanded one.
- **The evidence is a historical run, not a fresh run of the current tree.** Both evidence files
  record the run at the **frozen HEAD `64fae9be…` (`64fae9b`)**:
  - `c2-byte-parity-s24.txt` → line 99 `test result: ok. 72 passed; 0 failed …`, line 102
    `EXIT CODE: 0` (72 `…ok` lines).
  - `c2-byte-parity-final-s24.txt` → line 68 `running 72 tests`, line 142 `72 passed …`, line 147
    `run 1: exit code 0`, line 148 `C2-VERDICT=PASS`.
  - The recorded run is at `64fae9b`; the current tree is at `e1b9066`. This report does **not**
    claim to have re-run the `byte_parity` suite against the current tree (no cargo run was made).

## 4. Cross-refs (supports already on disk)

- C1 golden hashes incl. `parity_goldens.rs` (324,897 B) and `signals.bin` (829,440 B):
  `plans/work-p5-c1-golden-hashes-s26.md`.
- C5 evidence (determinism/test count): `phase5-results/c5-...` / `plans/work-p5-c5-determinism-s25.md`.
- Final freeze manifest: `phase5-results/source-snapshot-final-s24/manifest.json` (523,936 B).

## 5. Byte-size summary table

| Item | Bytes |
|---|---:|
| `c2-byte-parity-s24.txt` (re-run evidence) | 4,249 |
| `c2-byte-parity-final-s24.txt` (final-freeze evidence) | 7,551 |
| `memdio-rs/tests/byte_parity.rs` (C2 test source) | 22,600 |
| `c2-byte_parity-ubuntu.txt` (historical, out of scope) | 4,538 |
| `phase5-results/source-snapshot-final-s24/manifest.json` | 523,936 |

## 6. Bounded conclusion

The C2 evidence files are `c2-byte-parity-s24.txt` (**4,249 B**) and
`c2-byte-parity-final-s24.txt` (**7,551 B**). The C2 parity test source
`memdio-rs/tests/byte_parity.rs` is **22,600 B** (716 lines). The current source resolves to
**72 harness tests** — 20 standalone `#[test]` functions plus two `macro_rules!` invocations
(`s1_tests!` at `byte_parity.rs:462–495` and `s8_tests!` at `:610–643`, 26 entries each) — with
runtime loops asserting within tests rather than creating harness cases.

The recorded sizes, line counts, and recorded hashes confirm that the on-disk files **exist** and
match their recorded values; the PASS markers (`72 passed`, `exit code 0`, `C2-VERDICT=PASS`) are
**historical results** recorded in the frozen evidence at HEAD **`64fae9b`**, **not** a fresh run of
the current tree (HEAD `e1b9066`). The byte sizes therefore establish **existence and recorded
results**, and do **not** by themselves assert that every test input is unchanged or current at HEAD
(`byte_parity.rs` was verified to **differ** between `64fae9b` and the current `e1b9066`). The
previously claimed "no file is stale" freshness statement is **omitted**; only the existence and
recorded-result claims are made.

## Read-only statement

Only this report file was written. No source, plan, decision, evidence, fixture, or index file was
edited, created, moved, or deleted. No Git-mutating command was run (no commit, no checkout, no
index change); only `git diff`/`git ls-files`/`git status`/`git rev-parse` reads and shell reads
(`wc`, `sha256sum`, `grep`, `sed`, `awk`) were used. No cargo/pytest/benchmark was executed; the
`byte_parity` suite was **not** re-run. The original `work-p5-c2-bytes-s26.md` was left unchanged.

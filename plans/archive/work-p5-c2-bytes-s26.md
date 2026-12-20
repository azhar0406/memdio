# P5-C2-BYTES-S26 — Exact byte sizes of the C2 evidence files and the C2 parity test

**Task:** Record, live and read-only, the exact byte sizes of the criterion-2 (Rust byte-parity)
evidence files and the C2 parity test source.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network; no cargo/pytest/benchmark run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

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

- `byte_parity.rs` is a hand-authored Rust integration test (not a generated artifact); it
  builds its vector tables at runtime (`OnceLock`) and asserts per-surface exact equality
  (S1 header/CRC32, S2 zlib Level-6, S4 RS(255,223), S5 MC3M, S6 encode-side signal, S8 full
  MEM3 framed blob). It contains **20 `#[test]`** top-level test functions; the generator's
  `parity_goldens.rs` supplies the golden vectors (324,897 B, see
  `work-p5-c1-golden-hashes-s26.md`).

## 3. Relationship between test count and evidence

- The C2 test as recorded is one command:
  `cd memdio-rs && cargo test --locked --test byte_parity`.
- The s24 re-run evidence (`c2-byte-parity-s24.txt`) records **72 `...ok`** test lines and
  `test result: ok. 72 passed; 0 failed` + `EXIT CODE: 0`. The 72 count is the cargo test line
  the task asks for ("C2 parity test" = the `byte_parity` test file); the 20 `#[test]`
  functions expand to 72 test cases at runtime (loop/parametrized surface matrices), which is
  the value recorded in the evidence, not a separate test count.
- The final-freeze snapshot evidence (`c2-byte-parity-final-s24.txt`) records
  `run 1: exit code 0; output_bytes=3010` and `C2-VERDICT=PASS` (1-recorded run,
  single-run within the freeze).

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

## Conclusion

The C2 evidence files are `c2-byte-parity-s24.txt` (**4,249 B**) and
`c2-byte-parity-final-s24.txt` (**7,551 B**). The C2 parity test source
`memdio-rs/tests/byte_parity.rs` is **22,600 B** (716 lines, 20 `#[test]` fns; runs to 72 test
cases in the recorded evidence). All sizes are re-measured live and consistent with the on-disk
evidence; no file in scope was missing or stale.
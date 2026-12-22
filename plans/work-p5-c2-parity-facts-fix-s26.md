# P5 C2 — live check of the byte-parity claims in `work-p5-c2-byte-parity-s25.md`

**Task:** verify the C2 byte-parity claims in `plans/work-p5-c2-byte-parity-s25.md` against live
files, read-only.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark. In particular, `cargo` was **not** invoked — the run
claims are checked against the recorded evidence, the approved review's independent re-run and the
static test inventory.
**Capture:** 2026-12-17T14:32–14:33Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`.

**Citations.** `tgt :N` = `plans/work-p5-c2-byte-parity-s25.md`; `rev :N` =
`plans/review-work-p5-c2-byte-parity-s25.md`; `bp` = `memdio-rs/tests/byte_parity.rs`; `fin` =
`phase5-results/c2-byte-parity-final-s24.txt`.

---

## 0. Bottom line

**The report's run claims hold up, with one provenance weakness: the run itself has no captured
output file.** The command is the criterion-2 command, the summary line (72 passed, 0 failed) is
reproduced exactly by the independent APPROVED review that re-ran it, the s24 final evidence records
the same 72/0 summary, and the live test source statically resolves to exactly 72 tests
(20 plain `#[test]` functions + 26 macro-generated `s1_header_*` + 26 `s8_framed_*`). What the
report lacks is a UTC timestamp, host/toolchain header and output artifact — it is attested only by
its own text plus the later review, not by a frozen capture.

| Claim (`tgt`) | Live check | Result |
|---|---|---|
| Command `cd memdio-rs && cargo test --locked --test byte_parity` | criterion text `plans/phase5-exit-criteria.md:6`; `rev :9` re-ran the same command | **VERIFIED** — the criterion-2 command form (`cargo test --locked --test byte_parity`); `--test byte_parity` targets `memdio-rs/tests/byte_parity.rs` (22,600 B, 716 lines, sha `9bfab806…`) |
| Exit code 0 | `rev :9` ("re-run: exit 0"); `fin :60` (exit code: 0 in the s24 capture) | **VERIFIED** by two independent recordings |
| Summary `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.03s` | `rev :9` (identical text, live 0.02 s); `fin :142` (identical text, 0.04 s) | **VERIFIED** — numbers identical; the seconds field is timing noise |
| "All suites passed, including `s1_header_*`, `s2_zlib_streams_match_goldens`, `s4_rs_encoding_matches_goldens_for_zlib_outputs`, `s5_mc3m_slots_*`, `s6_signal_*`, `s8_framed_*` (C0–C6 vectors), and `zlib_roundtrip_works_for_all_vectors`" | static inventory of `bp` | **VERIFIED** — every named family exists: `s1_header_*` (26 macro-generated `#[test]`s), `s2_zlib_streams_match_goldens`, `s4_rs_encoding_matches_goldens_for_zlib_outputs`, `s5_mc3m_slots_match_goldens` (+ `s5_slots_empty_matches_golden`, `s5_mc3m_framed_*`), `s6_signal_c1_b00/bff_matches_golden_full_comparison`, `s8_framed_*` (26 macro-generated), `zlib_roundtrip_works_for_all_vectors`; both macro lists cover C0_EMPTY through C6_1MIB |
| 72 total tests | static count: 20 concrete `#[test]` + 26 `s1_tests!` entries + 26 `s8_tests!` entries = **72**; `rev :10` reports `--list` = 72 | **VERIFIED** |
| `--locked` succeeded, `Cargo.lock` needed no update | `git status --short memdio-rs/Cargo.lock` empty; C12 loop evidence (`phase5-results/c12-rust-verification-loop.txt:23, 27 within hashes at :25-37, and line 2 of phase5-results/c12-raw-final-s24-fix2/input-hashes.txt`) records `Cargo.lock` clean sha `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` in the 12/12 verified input hashes | **VERIFIED** (consistent) |
| HEAD at run time `e1b9066`, branch `phase5-parity` | `git rev-parse` → `e1b9066`, branch `phase5-parity`; `status.md:1287` (11:47 session digest, providing weak circumstantial provenance only) lists the p5-c2-byte-parity task as done | **VERIFIED** (HEAD/branch current; run-time identity is the report's own statement) |
| Concurrency pre-check: only MCP servers + `kache-engine daemon`, no cargo build/test | not reconstructible after the fact; `rev :14` re-checked the same pattern and agrees | **UNVERIFIABLE NOW** (consistent with the review) |
| Run provenance: UTC time, host, toolchain, output capture | `tgt` has none of these; `phase5-results/` has no s25 byte-parity capture (only `c2-byte-parity-s24.txt`, `-final-s24.txt`, `c2-byte_parity-ubuntu.txt`) | **GAP** — see §3 |

---

## 1. Static derivation of the 72-test total

`memdio-rs/tests/byte_parity.rs` (716 lines) defines:

- **20** literal `#[test]` functions (the `#[test]` attributes inside the two macro definitions
  account for the 22 raw occurrences).
- **26** generated header tests via `s1_tests!(...)` at `:468` — `C0_EMPTY`, `C1_A/B00/BFF`,
  `C2_B222/B223/B224/B255/B446/B669`, `C3_RAND64/RAND4096`, `C4_ZERO_RUN/FF_RUN/ALTERNATING/`
  `ALLBYTE_X8/TWO_BLOCKS/FOUR_BLOCKS`, `C5_MEMOIRE/CJK/EMOJI/COMBINING/RTL/EMBEDDED_NUL/U1F3B6`,
  `C6_1MIB`.
- **26** generated framed tests via `s8_tests!(...)` at `:616`, over the same 26 vector IDs.

20 + 26 + 26 = **72**, exactly the reported `--list`/summary total. This is a static check of the
suite identity; it does not execute anything.

## 2. Corroboration from independent records

- **The review re-ran it.** `review-work-p5-c2-byte-parity-s25.md` (APPROVED, 13:04:23Z) states:
  "Command `cd memdio-rs && cargo test --locked --test byte_parity` re-run: exit 0, summary `test
  result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out`" (line 9), and it also
  reports `--list` = 72 (line 10). That is a second, independent execution of the same command on
  the same tree.
- **The s24 final evidence agrees.** `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B) records
  the same summary line at `:142` with `finished in 0.04s` and `C2-VERDICT=PASS` at `:148`, at
  frozen HEAD `64fae9b`. Different HEAD label (the s24 freeze vs `e1b9066`), same 72/0 result.
- **Timing field:** the report's `0.03s` sits between the two other recordings (`0.04s` in the s24
  capture, `0.02s` in the later review re-run). The summary's pass/fail counts are identical in all
  three, so this is measurement noise, not a discrepancy.

## 3. The one weakness: provenance of the run itself

The report is 1,119 B / 30 lines with no UTC window, no host/toolchain header, no command-output
block and no corresponding file under `phase5-results/`. Contrast the s24 captures, which carry
`utc_start`/`utc_end`, `HEAD`, host, interpreter/toolchain and the full stdout. So:

- the *facts* (command, exit 0, 72/0, suite names, `--locked`, `e1b9066`) are all supported;
- the *record* is weaker than the criterion-2 evidence convention: nothing on disk independently
  proves the run happened **at 11:42Z on 2026-12-17**, other than the file mtime (11:42:17Z, establishing modification time only) and
  the 11:47 session digest entry (`status.md:1287`) which lists the task as done (weak circumstantial provenance); the nearest independent execution is the review re-run.

This does not falsify any claim, but if the s25 report is ever used as evidence rather than as a
note, a timestamped capture (or a pointer to the review's re-run) should be added.

## 4. Incidental note on the review's internal detail

The APPROVED review's per-suite breakdown overcounts `s1_header_*` by 3 (29 vs 26) and `s8_framed_*` by 1 (27 vs 26); the live
macro lists contain **26** entries each. Its total (72) and its live `--list` figure are right, and
the target report cites no per-suite counts, so this does not affect the target. It is recorded here
because a later recheck that trusts these numbers would see these two specific deltas.

## 5. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no `cargo`/`rustc`
invocation, no test, build or benchmark. Facts came from `stat`, `wc`, `sha256sum`, `sed`, `grep`,
`git rev-parse`, `git status`, and a read-only Python parse of the two `macro_rules!` invocation
lists. Caveats: (a) the run-time HEAD/branch claim is accepted from the report and the 11:47 digest,
not reconstructed from history; (b) the concurrency pre-check cannot be verified after the fact;
(c) the review's re-run is the nearest thing to a frozen capture and it post-dates the report by
~1h20m.
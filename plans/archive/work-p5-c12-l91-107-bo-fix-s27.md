# P5-C12-L91-107-BO-S27 — L91-107 of `c12-rust-verification-loop.txt`
 
**Task:** quote lines 91-107 verbatim of `phase5-results/c12-rust-verification-loop.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
 
## File identity
 
| Item | Live value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size / lines | 6,875 B / 107 lines |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
 
## L91-107 (verbatim)
 
```
#
# PYTHON/NATIVE PARITY (rebuilt binding)
#   11 passed in 1.38s  (exit 0)
#
# SOURCE NOTE: memdio-rs/tests/byte_parity.rs flat_slots() was rewritten from the
#   unstable slice::as_chunks (not stable at 1.85.0) to chunks_exact(4); semantics
#   unchanged (same complete 4-byte slots, same trailing remainder ignored).
#
# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log
#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.
# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt
#   (23,812 B, generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved).
#
# Evidence generated: 2026-12-17T07:46:29Z
# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes
#   above. Not CI evidence (criterion 13).
# C12-VERDICT=PASS
```
 
L91, L94, L98, L103 are a single `#`; L93 has two spaces before `(exit 0)`. All lines end with a single LF.
 
## Result
 
L91-107 quoted above: the native-parity pytest result (`11 passed in 1.38s`, exit 0), the `flat_slots()` source note, raw-log and previous-canonical pointers, generation timestamp, scope (local run, not CI evidence), and the final `C12-VERDICT=PASS`. Whole file: 6,875 B, 107 lines, SHA-256 `743c2444…6fe79`.
 
## Files
 
| Path | Status |
|---|---|
| `plans/work-p5-c12-l91-107-bo-s27.md` | created (this report) |
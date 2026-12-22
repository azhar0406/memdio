# REVIEW — work-p5-c16-ecc-probe-replay-s26.md (developer f92aab90)

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Task coverage
Assigned: rerun the lightweight C16 ECC probe read-only and compare to `plans/work-p5-c16-ecc-probe-s25.md`. The delivered file does exactly this (runs the `hello` probe, tabulates s25-recorded vs live, concludes). Complete.

## Claims re-verified independently (all hold)

- **Recorded s25 values** (`work-p5-c16-ecc-probe-s25.md` L55-57): `enc_len 37 py_dec_len 37 nat_dec_len 5 nat_dec b'hello'`, `py_dec_eq_input False`, `native_version 0.1.0`. Match the replay table's "Recorded" column exactly.
- **Live probe re-run** (`.venv/bin/python`, current env): exit 0, output
  `enc_len 37 py_dec_len 37 nat_dec_len 5 nat_dec b'hello'` / `py_dec_eq_input False` / `native_version 0.1.0`.
  All six metrics equal both the s25 record and the replay table's "Live Output" column → all ✓.
- **Verdict:** "identical … divergence remains stable" is correct. The interpretation (Python fallback returns the parity-inclusive block for non-multiples of 223; native strips parity) matches s25 §6.1.

## Required changes
None. The probe script, the six compared metrics, their recorded and live values, and the stable-divergence conclusion all reproduce.

## Note (not a defect)
- The replay report is intentionally lightweight (it compares the primary `hello` case, not s25's full 14-length/3-corruption/3-frame sweep). That matches the assigned "lightweight probe" scope, but it only re-confirms one case; the broader divergence claims rest on s25 itself, which this report does not re-run.

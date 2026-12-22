# Postfix parity summary

## Header
- generated UTC: 2026-12-12T16:36:50Z
- host: mac (macOS-26.5-arm64-arm-64bit)
- interpreter: 3.12.13
- decision_grade: True (mac: stable host, per rebuild-readiness-checklist §5)
- frozen source rev: 8c9b885
- wheel SHA256: memdio_rs=1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3 memdio=48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5
- harness commit: 8c9b885; run_bench.py MD5: bd648092b2ddb460c0c6d392df47c6e6
- status: COMPLETE

## Frozen E6 reference
- docs/releases/phase0/postfix-gate-mac-short.json: sha256 bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba (2491 B); gate_passed=False, exit_code=1 (descriptive single-run)
- docs/releases/phase0/postfix-gate-mac-long.json: sha256 616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448 (2491 B); gate_passed=False, exit_code=1 (descriptive single-run)
- docs/releases/phase0/postfix-gate-a37-short.json: sha256 bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826 (2497 B); gate_passed=False, exit_code=1 (descriptive single-run)
- docs/releases/phase0/postfix-gate-a37-long.json: sha256 c7826e2f8f5c86d723c73d89aaf19a929939526bef8215904ea814d75c1acb54 (2501 B); gate_passed=False, exit_code=1 (descriptive single-run)
- all_match_provenance: True; untouched_after_session: True
- These are descriptive single-run values from the E6 gate; they are not a variance estimate and not a speedup claim (`provenance.md` §Disclosed caveats).

## Method
- long: rounds_valid=5/5, seed=1634373533 (sha256(gate_artifact)[:8])
- within-round alternation: planned odd=[python,rust], even=[rust,python]; semantic=[python]. Executed order is fixed python-then-rust in the frozen run_bench.py (no order control): order.realised=null, order.not_controlled=true in every round.
- statistic: median_of_round_mean_ms; quantile_method: linear_type7; stability threshold 0.1

## Results
| workload | backend | n | total_ops | median ms | IQR | IQR-clipped min-max | mean ms (desc.) |
|---|---|---:|---:|---:|---|---|---:|
| long | codec python | 5 | 20 | 3.12639 | [3.12021, 3.16956] | [3.07866, 3.17487] | 3.13394 |
| long | codec rust | 5 | 20 | 3.22883 | [3.20579, 3.22955] | [3.17854, 3.26519] | 3.22315 |
| long | semantic python | 5 | 20 | 15.1393 | [14.8978, 15.1758] | [14.7984, 15.4843] | 15.0991 |

## Speedup
- long: speedup_median=0.968274, per-round range=[0.968274, 0.981426], stability=STABLE
- Codec speedup is a separate, clearly labelled claim and is never presented as the semantic claim (`plans/phase4-bench-parity.md` §4 clause 6).

## Parity ledger
- long python: status=PASS, wrong_fraction_max=0, decode_errors_total=0
- long rust: status=PASS, wrong_fraction_max=0, decode_errors_total=0
- long: rule="wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend"

## Claim status
- semantic_1_3x: WITHDRAWN_SCOPE_B (decisions.md §D-007 (USER-RATIFIED 2026-12-11))

## Limitations and non-claims
- no per-op sample arrays in the gate schema (n_ops inherited from the gate)
- median of round means, not of pooled samples
- a37 timings are non-decision-grade by default
- locale inherited from the host baseline; the harness adds no workaround
- within-round codec alternation is planned, not executed: the frozen run_bench.py has no order control (fixed python-then-rust); order.realised is null and order.not_controlled is true in every round (§4.2 deviation)

## Artifact manifest
    98682d5012bde63bf3372c61b1dd5dd9defaa7992b35b9f4ac57565ba51f7456  4524  results/long/postfix-timing-mac-long-r01.json  mac  long  r01  2026-12-12T16:36:50Z
    7e32e62329c64c429ac178a4d15d567566b997b36a37d333e95bc6fd6fd2a75b  4523  results/long/postfix-timing-mac-long-r02.json  mac  long  r02  2026-12-12T16:36:50Z
    293d52884e604b2fbccbf396e290311cc1360fc98b447c0d85d34ff3d4cb7b97  4518  results/long/postfix-timing-mac-long-r03.json  mac  long  r03  2026-12-12T16:36:50Z
    2cbe6de51984c4732429e5540fdd73626e7532e6c0c7eb05e66a781449b331e8  4525  results/long/postfix-timing-mac-long-r04.json  mac  long  r04  2026-12-12T16:36:50Z
    ecfd2271fdb5d6e1c6c1783a3d88387d3198ad239c5cbf9f32516e0b98f2b21d  4520  results/long/postfix-timing-mac-long-r05.json  mac  long  r05  2026-12-12T16:36:50Z
    dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40  9622  results/long/postfix-parity-mac.json  mac  long  summary  2026-12-12T16:36:50Z

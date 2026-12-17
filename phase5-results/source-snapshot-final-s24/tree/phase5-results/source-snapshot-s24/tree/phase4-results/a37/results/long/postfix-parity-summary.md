# Postfix parity summary

## Header
- generated UTC: 2026-12-12T16:44:54Z
- host: a37 (Linux-4.19.0-gvisor-x86_64-with-glibc2.36)
- interpreter: 3.11.2
- decision_grade: False (a37: functional/parity by default; decision-grade only under a user-authorized matched-condition session §4.1)
- frozen source rev: 8c9b885
- wheel SHA256: memdio_rs=1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2 memdio=48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5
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
- long: rounds_valid=5/5, seed=3347213871 (sha256(gate_artifact)[:8])
- within-round alternation: planned odd=[python,rust], even=[rust,python]; semantic=[python]. Executed order is fixed python-then-rust in the frozen run_bench.py (no order control): order.realised=null, order.not_controlled=true in every round.
- statistic: median_of_round_mean_ms; quantile_method: linear_type7; stability threshold 0.1

## Results
| workload | backend | n | total_ops | median ms | IQR | IQR-clipped min-max | mean ms (desc.) |
|---|---|---:|---:|---:|---|---|---:|
| long | codec python | 5 | 20 | 12.3261 | [12.0251, 13.9645] | [10.9874, 16.8736] | 14.0808 |
| long | codec rust | 5 | 20 | 15.6963 | [13.133, 15.9479] | [9.33527, 20.1703] | 14.9311 |
| long | semantic python | 5 | 20 | 67.7275 | [56.7253, 72.0229] | [47.8368, 73.5093] | 63.5643 |

## Speedup
- long: speedup_median=0.785285, per-round range=[0.679773, 1.34433], stability=UNSTABLE
- Codec speedup is a separate, clearly labelled claim and is never presented as the semantic claim (`plans/phase4-bench-parity.md` §4 clause 6).

## Parity ledger
- long python: status=PASS, wrong_fraction_max=0, decode_errors_total=0
- long rust: status=PASS, wrong_fraction_max=0, decode_errors_total=0
- long: rule="wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend"

## Claim status
- semantic_1_3x: WITHDRAWN_SCOPE_B UNSTABLE (decisions.md §D-007 (USER-RATIFIED 2026-12-11))

## Limitations and non-claims
- no per-op sample arrays in the gate schema (n_ops inherited from the gate)
- median of round means, not of pooled samples
- a37 timings are non-decision-grade by default
- locale inherited from the host baseline; the harness adds no workaround
- within-round codec alternation is planned, not executed: the frozen run_bench.py has no order control (fixed python-then-rust); order.realised is null and order.not_controlled is true in every round (§4.2 deviation)

## Artifact manifest
    a3ebf22133a42d84847d8d4dbc7899a68dd6864b143495d71e23e7d0b39c2a3f  4561  results/long/postfix-timing-a37-long-r01.json  a37  long  r01  2026-12-12T16:44:54Z
    2bf46149ff22835d8acc362599703b71a6d8479cf29b233b7bf2af2fc0b9332b  4562  results/long/postfix-timing-a37-long-r02.json  a37  long  r02  2026-12-12T16:44:54Z
    aca3cfd3a6fddd39bbc6ece063f85b283f0c1370192ba0e57d5ecbf2fa115ea7  4567  results/long/postfix-timing-a37-long-r03.json  a37  long  r03  2026-12-12T16:44:54Z
    1d01b92853ad6685efd16044456fb74025e2b660fd976d718812c51ada549690  4564  results/long/postfix-timing-a37-long-r04.json  a37  long  r04  2026-12-12T16:44:54Z
    2df8c4a60866e654e4e52882eee5beb8dae1e7774a59a5de5e7a93b9f613a48e  4563  results/long/postfix-timing-a37-long-r05.json  a37  long  r05  2026-12-12T16:44:54Z
    150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0  9713  results/long/postfix-parity-a37.json  a37  long  summary  2026-12-12T16:44:54Z

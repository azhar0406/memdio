# Postfix parity summary

## Header
- generated UTC: 2026-12-12T16:41:18Z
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
- short: rounds_valid=5/5, seed=3212015059 (sha256(gate_artifact)[:8])
- within-round alternation: planned odd=[python,rust], even=[rust,python]; semantic=[python]. Executed order is fixed python-then-rust in the frozen run_bench.py (no order control): order.realised=null, order.not_controlled=true in every round.
- statistic: median_of_round_mean_ms; quantile_method: linear_type7; stability threshold 0.1

## Results
| workload | backend | n | total_ops | median ms | IQR | IQR-clipped min-max | mean ms (desc.) |
|---|---|---:|---:|---:|---|---|---:|
| short | codec python | 5 | 20 | 22.2791 | [18.3391, 22.5942] | [13.5964, 23.114] | 19.9845 |
| short | codec rust | 5 | 20 | 16.6654 | [10.9416, 17.5655] | [8.67575, 18.3779] | 14.4452 |
| short | semantic python | 5 | 20 | 13.1266 | [10.4053, 14.2207] | [9.30246, 14.7735] | 12.3657 |

## Speedup
- short: speedup_median=1.33684, per-round range=[1.04404, 2.60429], stability=STABLE
- Codec speedup is a separate, clearly labelled claim and is never presented as the semantic claim (`plans/phase4-bench-parity.md` §4 clause 6).

## Parity ledger
- short python: status=PASS, wrong_fraction_max=0, decode_errors_total=0
- short rust: status=PASS, wrong_fraction_max=0, decode_errors_total=0
- short: rule="wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend"

## Claim status
- semantic_1_3x: WITHDRAWN_SCOPE_B (decisions.md §D-007 (USER-RATIFIED 2026-12-11))

## Limitations and non-claims
- no per-op sample arrays in the gate schema (n_ops inherited from the gate)
- median of round means, not of pooled samples
- a37 timings are non-decision-grade by default
- locale inherited from the host baseline; the harness adds no workaround
- within-round codec alternation is planned, not executed: the frozen run_bench.py has no order control (fixed python-then-rust); order.realised is null and order.not_controlled is true in every round (§4.2 deviation)

## Artifact manifest
    fa141f0fa63c1ad6d56c175215e26cfee7bd3fb98d1e77e9854e22c22def7583  4564  results/short/postfix-timing-a37-short-r01.json  a37  short  r01  2026-12-12T16:41:18Z
    b8250f134d33745bc3530ad2e564642540c22212874687f1f870e426bd059deb  4558  results/short/postfix-timing-a37-short-r02.json  a37  short  r02  2026-12-12T16:41:18Z
    145b770659ec7c5670f0736154e490adfdaf67dd898e8a743f20ebd7bed5065d  4565  results/short/postfix-timing-a37-short-r03.json  a37  short  r03  2026-12-12T16:41:18Z
    d782860b633dccf5ee14eaa9b86e841463db3bd875bfdc75d7e5427e37f3bdd6  4563  results/short/postfix-timing-a37-short-r04.json  a37  short  r04  2026-12-12T16:41:18Z
    8242835bfecdd36e4fb63e7b294286dc181f6d2e322119d13c229cc7e7da3728  4559  results/short/postfix-timing-a37-short-r05.json  a37  short  r05  2026-12-12T16:41:18Z
    c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6  9735  results/short/postfix-parity-a37.json  a37  short  summary  2026-12-12T16:41:18Z

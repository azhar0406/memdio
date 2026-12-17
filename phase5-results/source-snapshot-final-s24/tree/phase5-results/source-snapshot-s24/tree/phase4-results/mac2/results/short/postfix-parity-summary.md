# Postfix parity summary

## Header
- generated UTC: 2026-12-12T16:34:25Z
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
- short: rounds_valid=5/5, seed=3135440894 (sha256(gate_artifact)[:8])
- within-round alternation: planned odd=[python,rust], even=[rust,python]; semantic=[python]. Executed order is fixed python-then-rust in the frozen run_bench.py (no order control): order.realised=null, order.not_controlled=true in every round.
- statistic: median_of_round_mean_ms; quantile_method: linear_type7; stability threshold 0.1

## Results
| workload | backend | n | total_ops | median ms | IQR | IQR-clipped min-max | mean ms (desc.) |
|---|---|---:|---:|---:|---|---|---:|
| short | codec python | 5 | 20 | 3.12357 | [3.11046, 3.14436] | [3.10521, 3.19522] | 3.14369 |
| short | codec rust | 5 | 20 | 3.20331 | [3.19871, 3.22039] | [3.17099, 3.24254] | 3.20719 |
| short | semantic python | 5 | 20 | 2.00443 | [2.00329, 2.00617] | [1.99898, 2.01048] | 2.02342 |

## Speedup
- short: speedup_median=0.975105, per-round range=[0.969722, 1.00449], stability=STABLE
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
    8b1a758b699cd4970d471eaccd5470dee1eeafb7f96e9b30f59dbdae0b560fa0  4522  results/short/postfix-timing-mac-short-r01.json  mac  short  r01  2026-12-12T16:34:25Z
    0edd65f61627896d0664cbe1e52d64fd476c0465775911a326acf7193c29e787  4519  results/short/postfix-timing-mac-short-r02.json  mac  short  r02  2026-12-12T16:34:25Z
    9780810ac9ac0aa2a3fb81634730ac834c834d9771b13671b8a43a8fd976cdb1  4521  results/short/postfix-timing-mac-short-r03.json  mac  short  r03  2026-12-12T16:34:25Z
    52dcaa2ccda1022b49c218cf35edaff9475bd66da57ba248a83b12dd58451ade  4516  results/short/postfix-timing-mac-short-r04.json  mac  short  r04  2026-12-12T16:34:25Z
    cbdc338f05099180f7acee1ea302c08ef68cff8e9fe0344ed59346b7b03d37bd  4520  results/short/postfix-timing-mac-short-r05.json  mac  short  r05  2026-12-12T16:34:25Z
    8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5  9628  results/short/postfix-parity-mac.json  mac  short  summary  2026-12-12T16:34:25Z

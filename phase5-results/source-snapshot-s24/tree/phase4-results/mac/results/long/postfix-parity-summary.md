# Postfix parity summary

## Header
- generated UTC: 2026-12-12T12:03:36Z
- host: mac (macOS-26.5-arm64-arm-64bit)
- interpreter: 3.12.13
- decision_grade: True (mac: stable host, per rebuild-readiness-checklist §5)
- frozen source rev: ba45d23
- wheel SHA256: memdio_rs=884b3881a9e85c762e1993fed95cde03f100b99045e00e87944dc541cd411bdd memdio=5d08acd3537d267e655ce1975485ff1fe264dd20d18856058554c4c7300abfa6
- harness commit: ba45d23; run_bench.py MD5: bd648092b2ddb460c0c6d392df47c6e6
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
| long | codec python | 5 | 20 | 3.13326 | [3.0889, 3.15334] | [3.0579, 3.16968] | 3.12061 |
| long | codec rust | 5 | 20 | 3.20279 | [3.19209, 3.21436] | [3.17682, 3.24776] | 3.20953 |
| long | semantic python | 5 | 20 | 14.9765 | [14.9383, 15.3006] | [14.6846, 15.844] | 15.2222 |

## Speedup
- long: speedup_median=0.97829, per-round range=[0.95796, 0.981018], stability=STABLE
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
    4089f544e8b7e5cc6dd22607b7c8994afa3d5e474e3a27fee31919f610012847  4523  results/postfix-timing-mac-long-r01.json  mac  long  r01  2026-12-12T12:03:36Z
    45da3ecec2f9a0cd53180c25e3be18aa0ecf6c0b1822731f8c5c4d7f4fc396f8  4520  results/postfix-timing-mac-long-r02.json  mac  long  r02  2026-12-12T12:03:36Z
    9e41900d187edcda9501c7e5443f634f2dea3d5aa45ec3300b906edcff9826b5  4526  results/postfix-timing-mac-long-r03.json  mac  long  r03  2026-12-12T12:03:36Z
    71a4558ce9cf7dc1868239b1be5550d74ed9cdbcb05e0337fa9b4eb9287cad01  4519  results/postfix-timing-mac-long-r04.json  mac  long  r04  2026-12-12T12:03:36Z
    dcfe8fb450261465e0e7c3cfcfc22547648e798bd4a234f30791b735db500877  4525  results/postfix-timing-mac-long-r05.json  mac  long  r05  2026-12-12T12:03:36Z
    110db8754f69b4e5110ea783d80755f1a0c02dff33aaaa09cff39688bd9cdf66  9593  results/postfix-parity-mac.json  mac  long  summary  2026-12-12T12:03:36Z

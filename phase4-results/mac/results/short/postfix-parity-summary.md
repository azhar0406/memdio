# Postfix parity summary

## Header
- generated UTC: 2026-12-12T12:21:08Z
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
- short: rounds_valid=5/5, seed=3135440894 (sha256(gate_artifact)[:8])
- within-round alternation: planned odd=[python,rust], even=[rust,python]; semantic=[python]. Executed order is fixed python-then-rust in the frozen run_bench.py (no order control): order.realised=null, order.not_controlled=true in every round.
- statistic: median_of_round_mean_ms; quantile_method: linear_type7; stability threshold 0.1

## Results
| workload | backend | n | total_ops | median ms | IQR | IQR-clipped min-max | mean ms (desc.) |
|---|---|---:|---:|---:|---|---|---:|
| short | codec python | 5 | 20 | 3.1246 | [3.11913, 3.15091] | [3.11482, 3.16677] | 3.13525 |
| short | codec rust | 5 | 20 | 3.19969 | [3.19875, 3.27737] | [3.18785, 3.28532] | 3.2298 |
| short | semantic python | 5 | 20 | 1.99423 | [1.98116, 2.03399] | [1.97558, 2.11324] | 2.02152 |

## Speedup
- short: speedup_median=0.976531, per-round range=[0.959086, 0.978442], stability=STABLE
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
    51a0c39382a64eb2a70550ffacb2f304f62e1f6713a016accdd1df67fb3f2be8  4519  results/short/postfix-timing-mac-short-r01.json  mac  short  r01  2026-12-12T12:21:08Z
    8ea666af38ab3a05b4e81b7acf5b877635660c694350d215907a84d4e4923113  4521  results/short/postfix-timing-mac-short-r02.json  mac  short  r02  2026-12-12T12:21:08Z
    5899cab8bf9e337abaeb5e6765e62c74004254ad714d1dc2c74d5744a5fb5b2d  4523  results/short/postfix-timing-mac-short-r03.json  mac  short  r03  2026-12-12T12:21:08Z
    5e825e85db2a476eff7bbcb3e3845c1cdedd51ec21fab9eee48d8a690a3e8bf0  4520  results/short/postfix-timing-mac-short-r04.json  mac  short  r04  2026-12-12T12:21:08Z
    e8c52693150d6918564b5b006b3c6804425229a80a1fe7f5a049289eb3f7f12e  4522  results/short/postfix-timing-mac-short-r05.json  mac  short  r05  2026-12-12T12:21:08Z
    3cdbbfa5725666982cdfb4a05e926af7d4dfb3c7979281f70391f60e3cc4e757  9630  results/short/postfix-parity-mac.json  mac  short  summary  2026-12-12T12:21:08Z

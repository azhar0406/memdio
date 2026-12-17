# Phase 4 requirements map — live status

This read-only map traces the requirements in
`plans/phase4-repeat-protocol.md` to the live
`memdio-rs/bench/run_repeats.py` or the Phase 4 runbooks. Every row includes
the current status:

- **IMPLEMENTED**: the live symbol satisfies the requirement for its covered
  scope and has a corresponding pure/unit check.
- **PARTIAL**: some behavior exists, but the protocol requirement is not
  fully enforced or its real I/O path is not covered.
- **GAP**: the required behavior is absent or asserts an unverified result.

Status is based on the live harness and
`plans/review-phase4-run_repeats-r2-20261212.md` (R2). No benchmark, build,
remote operation, Agent37 instance operation, commit, or publication was
performed. Agent37 creation, start, and deletion are **not authorized; they
require explicit user approval**. Mac Mini SSH is read-only inspection unless a
separate task explicitly authorizes a build or run.

## 1. Owner index

| Protocol area | Live owner | Status | Evidence / verification |
|---|---|---|---|
| Frozen schemas and constants | `SCHEMA_*`, `MIN_ROUNDS`, `DEFAULT_ROUNDS`, `TOLERANCE_DEFAULT`, `STABILITY_THRESHOLD`, `OPS_PER_ROUND` (lines 58–72) | IMPLEMENTED | `--selftest`; compare exact values to §§4–7. |
| Frozen gate inputs and host matrix | `GATE_SHA256`, `GATE_ARTIFACT`, `HOST_PLATFORM`, `HOST_PYTHON`, `WORKLOAD_PARAMS` (74–103) | PARTIAL | Constants are present; R2-2/R2-6/R2-8 show runtime provenance, wheel, and environment enforcement gaps. |
| Ordering and seed | `codec_order()`, `semantic_order()`, `derive_seed()`, `seed_source()`, `shuffle_cells()` (147–178) | PARTIAL | Order is recorded but not performed by the benchmark, R2-1; pure seed/order tests pass. |
| Statistics | `median()`, `quantile_type7()`, `iqr_bounds()`, `clipped_range()`, `_stats_block()` (185–267) | IMPLEMENTED | R2 says the pure suite is green; verify odd/even/type-7/outlier vectors. |
| Speedup and stability | `speedup_median()`, `speedup_per_round()`, `stability()` (274–303) | IMPLEMENTED | R2 test fixes retain these checks; verify positive medians, pairing, and >10% threshold. |
| Round validity | `round_is_valid()`, `_invalid_reason()` (310–367) | PARTIAL | Exit/proxy/accuracy handling exists; environment normalization remains, R2-8. |
| Aggregation | `_accuracy_block()`, `_semantic_block()`, `_workload_block()`, `aggregate()` (419–715) | PARTIAL | Statistics and claims exist; claim eligibility/status and frozen integrity gaps are R2-2/R2-10. |
| Gate/environment references | `_gate_frozen_block()`, `_gate_reference_block()`, `_environment_block()` (717–783) | GAP | Frozen flags are unconditional and no post-session rehash exists, R2-2; wheel hashes are absent, R2-6. |
| Exit/refusal rules | `exit_code()`, `cross_host_ratio()` (784–825) | IMPLEMENTED | Pure tests cover 0/3/4/5 and cross-host refusal; recheck with `--selftest`. |
| Attestation and preflight | `read_attestation()`, `preflight()` (827–891) | PARTIAL | Attestation/hash basics exist; environment is normalized and tolerance may be unset, R2-8. |
| Envelope and manifest formatting | `build_timing_envelope()`, `_wall_seconds()`, `manifest_line()` (901–966) | PARTIAL | Envelope/formatter exist; no manifest caller or output, R2-3. |
| Actual execution | `run_round()` (1017–1072) | PARTIAL | It invokes `run_bench.py`, but records unperformed alternation, rewrites environment, lacks wheel hashes, and has no retry; R2-1/R2-4/R2-6/R2-8. |
| Offline execution | `synthetic_gate_snapshot()`, `synthetic_round()`, `dry_run()`, `_selftest()` (968–1107, 1189–1260) | IMPLEMENTED | `--selftest` and `--dry-run` avoid benchmark execution; they do not prove live I/O requirements. |
| CLI orchestration | `_parse_seed()`, `main()`, `_aborted_stub()` (1261–1370) | PARTIAL | Basic dispatch/exit handling exists; retry, abort semantics, rehash, manifest, and summary gaps remain, R2-2/3/4/5/9. |
| Mac procedure | `plans/phase4-runbook-mac.md` §§0–8 | PARTIAL | Authorization/read-only boundaries are explicit; execution is not authorized and harness gaps block a valid run. |
| Agent37 procedure | `plans/phase4-runbook-agent37.md` §§1–10 | PARTIAL | Documentation and attestation/cleanup contract exist; lifecycle is not authorized and no instance may be created. |

## 2. Constraints C1–C8 and non-goal

| Requirement | Owner | Status | Current evidence / verification |
|---|---|---|---|
| C1 remote hosts only; never laptop/container | `read_attestation()`/`preflight()`; runbooks §0/§3–§6 | IMPLEMENTED | Missing/non-remote attestation returns abort; verify with local negative fixture. |
| C2 >=5 alternating repeats, median/IQR, no single-run conclusion | `MIN_ROUNDS`, order helpers, `_stats_block()`, `_workload_block()` | PARTIAL | Count/statistics are implemented; actual within-round alternation is not performed, R2-1. |
| C3 preserve four E6 artifacts as descriptive evidence | Gate constants and reference helpers | PARTIAL | Reference copy exists; start/end integrity is hardcoded, R2-2. |
| C4 never mutate `gate.passed` or gate semantics | `run_round()` exit handling; `aggregate()` | PARTIAL | Exit 0 raises contract change; aborted path still injects synthetic data, R2-5. |
| C5 proxy voids semantic evidence | `round_is_valid()`, `_semantic_block()`, `_workload_block()` | PARTIAL | Proxy invalidation exists; R2 notes the test was weakened and `_semantic_block()` sees only valid rounds, R2 test note. |
| C6 E3=B semantic >=1.3x withdrawn | `E3_CONTRACT`, `SCOPE_DECISION_REF`, `aggregate()` | IMPLEMENTED | Summary emits withdrawn scope and non-assertable claim; verify fields. |
| C7 committed scripts/no hand-edited numbers | `_harness_block()`, `_sha256_of_file()`, `_git_rev()`, `manifest_line()` | PARTIAL | Metadata is emitted; run_bench pin is not compared and manifest is not written, R2-3/R2-7. |
| C8 no publication without authorization | Mac/Agent37 runbook authorization sections | IMPLEMENTED | Documentation boundary is explicit; no publication performed. |
| Additive evidence only; no new gate | Gate reference/frozen blocks and runbooks | PARTIAL | Intended structure exists, but frozen flags are unverified and abort summary is synthetic, R2-2/R2-5. |

## 3. Consumption contract CC-1–CC-9

| Rule | Owner | Status | Current evidence / verification |
|---|---|---|---|
| CC-1 hash-pin gate JSONs; mismatch is `GATE_REF_MISMATCH` | `preflight()` 852–891 | IMPLEMENTED | Selected gate hash is checked before rounds; mutate fixture and expect exit 5. |
| CC-2 record archived SHA/path | `build_timing_envelope()`, `_workload_block()` | IMPLEMENTED | `gate_run_ref`/`gate_artifact` are emitted; validate 64-hex and cell mapping. |
| CC-3 copy frozen values verbatim under `gate_reference` | `_gate_reference_block()` 756–782 | IMPLEMENTED | Label and non-pooled values exist; compare against source fixture. |
| CC-4 never pool gate values | `_workload_block()` 526–616 | IMPLEMENTED | Aggregation reads valid round paths; fixture gate values must not alter repeat statistics. |
| CC-5 no v1 verdict keys outside allowed containers | `aggregate()` plus required external validator | GAP | No recursive validator; `synthetic_gate_snapshot()` includes nested gate data and no artifact-wide enforcement. |
| CC-6 divergence does not alter E6 | `_gate_reference_block()`, `_gate_frozen_block()` | GAP | No post-session rehash; R2-2. |
| CC-7 E3=B exit 1/deferred failures remain | `run_round()` 1017–1072; `round_is_valid()` | PARTIAL | Exit 0/2 handling exists; abort summary is synthetic, R2-5. |
| CC-8 copy/reassert environment | `preflight()`, `build_timing_envelope()`, `_environment_block()` | GAP | Values are repaired/overwritten rather than refused; R2-8. |
| CC-9 record program provenance | `_harness_block()` 373–383 | PARTIAL | Script SHA and MD5 fields are emitted; pinned MD5 is not recomputed/compared, R2-7. |

## 4. Experimental design and environment

| Requirement | Owner | Status | Current evidence / verification |
|---|---|---|---|
| mac cp312/a37 cp311; short 20/20 and long 200/200 | Host/workload constants; CLI choices | IMPLEMENTED | Constants and choices match protocol; Agent37 use remains unauthorized. |
| Mac decision-grade; a37 non-decision-grade by default | `DECISION_GRADE_DEFAULT`, `aggregate()` 635–641 | IMPLEMENTED | Default values and basis are emitted; matched a37 session is not authorized. |
| Floor 5, target 7; below 5 is `INSUFFICIENT_N` | `MIN_ROUNDS`, `DEFAULT_ROUNDS`, `exit_code()` 784–801 | IMPLEMENTED | Pure tests cover 4/5/7 outcomes. |
| Paired backends and alternating order | `codec_order()`, `build_timing_envelope()`, `run_round()` | PARTIAL | Envelope records order, but `run_bench.py` has no order control; R2-1. |
| Semantic order Python-only | `semantic_order()`, `_semantic_block()` 473–508 | IMPLEMENTED | Exact order and no Rust semantic backend are emitted; proxy visibility remains R2 test gap. |
| Seed and cell shuffle deterministic | `derive_seed()`, `seed_source()`, `shuffle_cells()`, `_parse_seed()` | IMPLEMENTED | Pure tests and selftest cover hash/permutation. |
| Exact environment and inherited locale | `preflight()` 852–891; `run_round()` 1049–1057 | GAP | `run_round()` sets/unsets values and envelope hardcodes compliance; R2-8. |
| Fresh Agent37 lifecycle if approved | Agent37 runbook §§3, 7; nonce fields | PARTIAL | Runbook documents delete/404/empty-list checks; no operation is authorized. |
| Reuse gate `n_ops`; arithmetic not measurement | `OPS_PER_ROUND`, `_stats_block()` 238–267 | IMPLEMENTED | `total_ops` is derived and labelled; report review must reject arithmetic claims. |

## 5. Statistics, parity, and claim rules

| Requirement | Owner | Status | Current evidence / verification |
|---|---|---|---|
| Per-round `mean_ms` and median statistic | `_workload_block()` 526–616; `_PATH_CODEC_*` 119–123 | IMPLEMENTED | Documented paths and `median_of_round_mean_ms` are used. |
| Median definition | `median()` 185–195 | IMPLEMENTED | Odd/even unit tests and selftest. |
| Type-7 quartiles | `quantile_type7()`, `iqr_bounds()` 197–220 | IMPLEMENTED | Golden vectors and `linear_type7`. |
| IQR/min/max/clipped range; retain outliers | `clipped_range()`, `_stats_block()` 222–267 | IMPLEMENTED | Outlier tests retain count/max. |
| Mean descriptive secondary | `_stats_block()` 238–267 | IMPLEMENTED | `descriptive_only`, role fields emitted. |
| Median/per-round speedups | `speedup_median()`, `speedup_per_round()` 274–294 | IMPLEMENTED | Positive/missing/zero/equal-length tests. |
| Stability threshold | `stability()`, `_workload_block()` 297–303, 526–550 | IMPLEMENTED | Stable/unstable tests and status output. |
| Accuracy tolerance/decode errors | `round_is_valid()`, `_accuracy_block()` 310–347, 419–472 | IMPLEMENTED | Boundary/error/divergence tests. |
| Semantic claim identity and scope | `_semantic_block()`, `aggregate()` 473–715 | PARTIAL | Withdrawal is correct; proxy visibility and claim eligibility status are R2 test note/R2-10. |
| Codec claim separate; no cross-host ratio | claims/renderer; `cross_host_ratio()` 804–825 | PARTIAL | Cross-host refusal is implemented; Markdown claim sections are incomplete, R2-9. |

## 6. Harness behavior and failure handling

| Requirement | Owner | Status | Current evidence / verification |
|---|---|---|---|
| Required CLI and `--seed auto` | `main()` 1268–1370; `_parse_seed()` 1261–1266 | IMPLEMENTED | Argument/selftest coverage; no benchmark invoked here. |
| Preflight before rounds | `main()` → `preflight()` | PARTIAL | Ordering exists; environment and wheel/source checks are incomplete, R2-6/R2-8. |
| One `run_bench.py` call and wrapped JSON per round | `run_round()` 1017–1072 | PARTIAL | Invocation/wrapping exist; real order and environment are wrong, R2-1/R2-8. |
| Exit 0/3/4/5 mapping | `exit_code()` 784–801 | IMPLEMENTED | Pure tests pass; codes are disjoint from gate codes. |
| Exit 2/unparseable JSON retained; one retry | `run_round()`; `main()` 1290–1338 | GAP | No retry loop and no de-duplication; R2-4. |
| Exit 0 contract change | `run_round()` 1056–1063 | IMPLEMENTED | Raises `GATE_CONTRACT_CHANGED`; verify abort path separately. |
| Abort preserves files without synthetic timings | `main()` exception branch; `_aborted_stub()` 1359–1370 | GAP | Aborted summary injects synthetic timing data; R2-5. |
| No local bypass | `read_attestation()` 827–850 | IMPLEMENTED | Missing/non-remote attestation fails; verify negative fixture. |

## 7. Artifacts, VC checks, reporting, and lifecycle

| Requirement | Owner | Status | Current evidence / verification |
|---|---|---|---|
| Per-round `postfix-timing-v1` fields | `build_timing_envelope()` 901–949 | PARTIAL | Envelope exists, but wheel hashes/environment provenance are incomplete, R2-6/R2-8. |
| Summary `postfix-parity-v1` | `aggregate()` 617–715 | PARTIAL | Main structure exists; claim eligibility and frozen integrity are incomplete, R2-2/R2-10. |
| Forbidden-key recursive validation | External validator required | GAP | No validator in harness; CC-5/R2 schema risk. |
| Nine §7.3 Markdown headings/order and content | `render_summary_md()` 1108–1173; `main()` output 1348–1356 | GAP | Missing Frozen E6/header/method details/required ledger data and filename is per-host; R2-9. |
| Manifest exact format and artifact records | `manifest_line()` 959–966 | GAP | No caller, no manifest file, `artifacts` remains empty; R2-3. |
| VC-1/VC-2 gate hashes and refs | `preflight()`, envelope refs | PARTIAL | Selected preflight hash/ref works; no complete session rehash, R2-2. |
| VC-3/4/5/6/7 count/order/platform/tolerance/backend | `aggregate()`, `round_is_valid()`, order/environment helpers | PARTIAL | Pure fields/checks exist; actual alternation/environment enforcement fails, R2-1/R2-8. |
| VC-8 one wheel hash/interpreter set per cell | `_environment_block()` 740–782 | GAP | Wheel hashes default to `None` and no source manifest is read; R2-6. |
| VC-9/VC-10 forbidden keys and untouched frozen gate | External validator; `_gate_frozen_block()` 717–739; `main()` | GAP | No recursive validator and booleans are unconditional; R2-2. |
| VC-11 counts/files/hashes | `_workload_block()` round files; `manifest_line()` | GAP | No manifest/artifact hashes and no final consistency check; R2-3. |
| VC-12 claims/reporting | `aggregate()` claims; `render_summary_md()` | PARTIAL | Claim fields exist; status conjunct and required report content are missing, R2-9/R2-10. |
| Script/results order, secret/path scrub, cleanup, publication controls | Mac runbook §§0–8; Agent37 runbook §§1–10 | PARTIAL | Authorization and cleanup procedures documented; no authorized session can pass until R2-1–5 and related gaps close. |
| E6 files remain in phase0 | `GATE_ARTIFACT` constants | PARTIAL | Paths are fixed; no final artifact/path validator exists. |

## 8. R2 gap register and implementation must-not-miss list

These are the ten R2 items, retained as the authoritative gap list:

1. **GAP — R2-1:** `run_round()` records odd/even order but invokes
   `run_bench.py` with no order control; alternation is not performed.
2. **GAP — R2-2:** `_gate_frozen_block()` hardcodes integrity booleans and
   `main()` has no post-session rehash.
3. **GAP — R2-3:** `manifest_line()` has no caller; no manifest is written and
   `artifacts` is empty.
4. **GAP — R2-4:** `main()` has no retry loop; attempt-2 files are not
   de-duplicated against attempt 1.
5. **GAP — R2-5:** `_aborted_stub()` injects synthetic timings into aborted
   summaries and the exception path overwrites status broadly.
6. **GAP — R2-6:** wheel SHA256 values remain `None`; no source-hash manifest
   is read.
7. **GAP — R2-7:** `_harness_block()` emits the pinned MD5 but never computes
   and compares the actual `run_bench.py` MD5.
8. **GAP — R2-8:** environment is normalized in `run_round()` and envelope
   construction rather than refused; unset tolerance is accepted by preflight.
9. **GAP — R2-9:** `render_summary_md()` lacks required §7.3 sections/content
   and writes `postfix-parity-summary-{host}.md` instead of the required name.
10. **GAP — R2-10:** `claim_eligible` omits `status == "COMPLETE"`; the
    undocumented `semantic_invalid` sibling does not fix the schema.

Additional gaps not assigned a numbered R2 defect: align the stale test
docstring/API names in `memdio-rs/bench/test_run_repeats.py`; add a recursive
schema validator; validate source/wheel/backend hashes and all required fields;
and record a real authorized session before claiming timing evidence.

## Acceptance boundary

The pure statistics and deterministic helpers are implemented and testable,
but the harness is not ready for an authorized repeat session. At minimum R2
items 1–5 must close before execution, with 6–10 required for trustworthy
artifacts and claims. This task performed no benchmark or remote operation.

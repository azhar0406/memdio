CHANGES_REQUESTED

# Review - `memdio-rs/bench/run_repeats.py` (Phase 4 repeat harness)

**Reviewer:** independent read-only review, 2026-12-12
**Task:** review the harness against `plans/phase4-repeat-protocol.md`, plus test adequacy in `memdio-rs/bench/test_run_repeats.py`.
**Snapshot reviewed (the files were being reconciled while I read them):**

| File | sha256 | mtime |
|---|---|---|
| `memdio-rs/bench/run_repeats.py` | `b828ad3c7efed4183c83ab24f90ae2cfebf45f9b47c56b92fbf02b09108317ff` | 16:34 |
| `memdio-rs/bench/test_run_repeats.py` | `0d11fb3104e602b7a2f5ca2f29f0e3eb0ed1d2bd831bad6d605ade3f4a7716bb` | 16:34 |

**Method:** full read of the harness (1,320 lines) and the tests (475 lines), plus a static check of `run_bench.py`'s CLI surface. I ran the unit-test file only - no benchmark was executed on any host, and no test in that file shells out (its own docstring at `test_run_repeats.py:25` says timing providers are monkeypatched; I confirmed the only `subprocess` reference is the self-scan at `:475`). No source file was edited.

## Verdict

**CHANGES_REQUESTED** - the statistics core, exit codes, seed derivation and cross-host refusal are correct and well tested, but four protocol obligations are unimplemented (alternation, session-integrity re-hash, MANIFEST, retry) and three artifact sections assert facts the program never measured. Ten blocking items below.

The test suite is not the problem: of the 5 remaining failures, 4 are test-side and 1 (`test_proxy_round_invalidates_semantic_block`) is the test correctly catching a harness gap (N2).

## Verified correct

- **Median / type-7 quartiles / IQR / clipped range** (`run_repeats.py:185-265`) match §5 items 2-6 exactly. Checked numerically: `[1..7]` gives Q1 = 2.5 (NumPy type-7), not 2.0; `[1,2,3,4,100]` clips to `[1.0, 4.0]`, i.e. the observed extremes are never removed (§5.6).
- **Stability** (`:295-301`): `rel <= 0.10` is STABLE, so `> 0.10` is UNSTABLE, matching §5.10 with no tie-break in favour of either number.
- **Speedup** (`:272-292`): ratio of medians returns `None` when either median is missing or `<= 0`; per-round requires equal-length paired vectors (§5.8/§5.9).
- **Exit codes** (`:69-72`, `:741-754`): 0 / 3 / 4 / 5 disjoint from the gate's {0,1,2}, mapped as §6.2 specifies; attempt > 2 raises (`:588-596`).
- **Cross-host refusal** (`:761-773`): always raises, and `aggregate` has no cross-host block. §6.4 is genuinely enforced, not merely documented.
- **Gate contract change** (`:987-993`): exit 0 raises `GATE_CONTRACT_CHANGED`; exit 2 / unparseable JSON mark the round invalid and it is retained (`:1000-1004`).
- **Attestation is mandatory on the real path** (`:1270-1274`): `--host`, `--workload` and `--attestation` are required, `preflight` refuses without a well-formed file, and `read_attestation` (`:780-802`) shape-checks it. §6.3's "no local execution" is real, though see N10.

## Blocking items

1. **`run_repeats.py:991-996` - within-round alternation is recorded, never performed (§4.2, VC-4).**
   `codec_order()` (`:147`) is consumed only by `build_timing_envelope` (`:886`) when stamping `order.codec`. `run_round` invokes `run_bench.py` with `--roundtrips`, `--semantic-memories`, `--out-dir` and nothing else, and `run_bench.py` exposes no order flag (its argparse has only those three, `run_bench.py:931-937`). So every round executes python-then-rust while even rounds *record* `["rust","python"]`. The artifact therefore asserts a counterbalancing that never happened - worse than not alternating, because a reader of `order.codec` will believe the order was controlled. Either propagate a real order control into `run_bench.py`, or record the realised order and downgrade the claim in `limitations`.

2. **`run_repeats.py:690-695` (+ `:1290-1310`) - session integrity is hardcoded, not measured (§6.2 step 4, VC-10).**
   `_gate_frozen_block` returns `all_match_provenance: True` and `untouched_after_session: True` as literals, `artifacts[].bytes` is `None` (`:685`), and `gate_passed`/`exit_code` are fabricated as `False`/`1` (`:687-690`). `main` never re-hashes the four gate JSONs after the session, although §6.2 step 4 requires it. VC-10 is therefore unfalsifiable: the summary asserts an integrity check that the program cannot fail.

3. **`run_repeats.py:914-915` - `postfix-MANIFEST.txt` is never written (§6.2 step 4, §7.4).**
   `manifest_line()` is defined and never called; nothing in `main` opens a manifest. `summary["artifacts"]` stays `[]` (`:671`), so §7.3 item 9 renders an empty list and VC-11 ("`artifacts[]` mutually consistent, files exist, hashes match") cannot pass on any run.

4. **`run_repeats.py:1292-1306` - the single retry in §6.5 is unimplemented.**
   `main` calls `run_round(...)` once per round with the default `attempt=1`; there is no attempt-2 path anywhere in the file. The `attempt` guard in `aggregate` (`:588-596`) defends a state the runner can never produce, and a `--dry-run`/test artifact can carry `attempt: 2` that no real session ever emits. Related: if both attempts were present, `_workload_block` (`:497-498`) keeps both in `valid` and counts the round twice - it needs an explicit one-sample-per-round selection rule.

5. **`run_repeats.py:1315-1319` - the aborted summary injects synthetic timing data (§6.5 "never imputed").**
   `_aborted_stub` builds a round via `synthetic_round` and `main` (`:1299-1303`) aggregates and writes it, so an abort produces a summary containing fabricated `mean_ms` values. §6.5 says an aborted session is still written with `status: "ABORTED"` plus the reason; the enum at §7.2 has no `ABORTED`, but `GATE_CONTRACT_CHANGED` is being used for *every* `ProtocolError` (`:1303`), not just that one, which mislabels unrelated aborts.

6. **`run_repeats.py:869`, `:707` - wheel SHA256 is never collected (§4.4, VC-8).**
   The envelope defaults `wheel_sha256` to `{"memdio_rs": None, "memdio": None}`, `_environment_block` repeats the `None` fallback, and nothing reads `postfix-SOURCE_HASHES.txt`. VC-8 ("all rounds share one wheel SHA256 set and one interpreter") cannot be evaluated from any artifact the harness produces.

7. **`run_repeats.py:378-381` - the `run_bench.py` pin is emitted, never verified.**
   `_harness_block` prints the constant `RUN_BENCH_MD5` (`:106`) without hashing `run_bench.py` and comparing, so a modified `run_bench.py` would be recorded as matching the provenance pin. §7.1 requires that field to "equal the provenance pin", which today means "equal the literal".

8. **`run_repeats.py:866-870`, `:985-988` - environment conditions are normalised instead of enforced (§4.4, VC-6).**
   `build_timing_envelope` hardcodes `proxy_vars_unset: True`, `workdir_kind: "remote-$WORK"`, `use_rust_env: None`, `accuracy_tolerance: 0.25`. Independently, `run_round` *sets* `MEMDIO_ACCURACY_TOLERANCE` and *pops* every proxy variable before calling `run_bench`, so a non-conforming operator environment is silently repaired rather than rejected - and the artifact then records it as conforming. `preflight` (`:836`) also accepts an unset tolerance (`None` is in the allowed tuple), while §4.4 says "a round with it unset is invalid".

9. **`run_repeats.py:1063-1125` - the summary Markdown omits required sections (§7.3).**
   Missing entirely: section 2 "Frozen E6 reference" (including the mandated sentence), and the per-round speedup range plus the mandated clause in section 5. The header block (`:1066-1070`) carries none of `interpreter`, `frozen source rev`, `wheel SHA256s`, `harness commit + run_bench.py MD5` required by item 1. The parity ledger (`:1107-1112`) omits `wrong_fraction_max`, `decode_errors_total` and every known divergence (item 6). The Method section (`:1072-1078`) omits the within-round alternation statement (item 3). The file is also named `postfix-parity-summary-{host}.md` (`:1059`, `:1309`) where §7.3 names `postfix-parity-summary.md`.

10. **`run_repeats.py:571-574` - `claim_eligible` drops a required conjunct (§7.2 field rule).**
    The protocol requires `rounds_valid >= 5` **and** `status == "COMPLETE"` **and** no voiding proxy. The implementation has the first and third only, so a workload can be `claim_eligible: true` inside a session whose overall `status` is `INSUFFICIENT_N` because the other workload fell short.

## Non-blocking items

11. `:66`, `:255` - `total_ops` is `n * 4` from a constant instead of `Σ n_ops` read from each `gate_snapshot` (§7.2, VC-11). Harmless while the gate always reports 4, wrong the moment it does not.
12. `:462-466` - `semantic.python.proxy` can never be `true` in the summary: `_semantic_block` iterates only *valid* rounds, and a proxy round is invalid by `round_is_valid` (`:332`). The voiding is visible only through `claim_eligible`. §6.5 C5 / §9.7 expect the block itself to record the void. This is the one place the failing test is right and the harness is wrong.
13. `:419-422` - `_accuracy_block` defaults both sides to `status: "PASS"` even with zero valid rounds, and §5 item 12 also asks for `worst_round`, which is never emitted.
14. `:564-567` - `round_files` is reconstructed from round numbers rather than from the files actually written; it ignores attempts, so it can name files that do not exist.
15. `:930` - `synthetic_gate_snapshot` seeds its RNG with Python's `hash(workload)`, which is salted per process. The docstring's "byte-stable" claim is false across processes, and `test_fake_timing_provider_deterministic` passes only because it runs in one process.
16. `:167` - `shuffle_cells` is exercised only by `_selftest` (`:1169-1170`); `main` loops `1..rounds` for a single cell, so §4.3's seeded cell order and §4.2's "do not batch by host" are not implemented anywhere.
17. `:997` - `run_round` passes `cwd=str(workdir)` with no timeout and no existence check; `--workdir` is optional (`:1233`), so `cwd="."` is reachable on the real path. §10 stop condition 11 (~15 min without progress) is unenforced.
18. `:761-773` - the cross-host refusal is correct at the function level, but nothing prevents `_workload_block` from being fed rounds from two hosts: `aggregate` takes `host_alias` from `rounds[0]` (`:599`) and never checks the rest agree (VC-8's host half).
19. `:780-802` / `:825-833` - attestation is shape-checked and matched against constants, but never hashed against a session manifest as §6.3 requires, and `created_utc` is never checked for recency. The anti-local-run mechanism reduces to "a JSON file exists with the right strings".
20. `:897` - the envelope carries a top-level `exit_code` that §7.1's table does not define. It is needed by `round_is_valid`, so either add it to the protocol table or move it under `gate_snapshot`.

## Test adequacy (`test_run_repeats.py`, snapshot sha `0d11fb31...`)

The file was being reconciled during the review: 14 failures when I first ran it (16:31 bytes), 5 failures at the pinned snapshot. Current state: **53 passed, 5 failed**. I classified every failure:

| Failing test | Verdict | Evidence |
|---|---|---|
| `test_no_network_or_subprocess_in_tests` (`:472-475`) | test bug | it greps its own source for the literal `subprocess`, which appears in the test's own name |
| `test_speedup_only_when_both_medians_positive` (`:394-396`) | test bug | bare `pytest.raises(...)` reference is never evaluated; then `math.isnan(None)` raises before any assertion about the contract |
| `test_speedup_is_within_cell_only` (`:415-417`) | test bug | expects `workloads.short.speedup.median`; §7.2 puts it at `workloads.short.codec.speedup_median` |
| `test_accuracy_block_flags_failing_round` | test bug | fixture asserts keys/paths the harness does not define the same way; re-check after reconciliation |
| `test_proxy_round_invalidates_semantic_block` (`:281-287`) | **test is right, harness wrong** | it asserts `semantic.python.proxy is True`, which N12 shows is unreachable; fix the harness, not the test |

**Coverage that is genuinely good:** the pure-function surface is well pinned - median odd/even/single/no-mutation, type-7 interpolation and the 25/75 points, clipped-range capping, outlier retention, speedup/stability boundaries, seed derivation and its byte sensitivity, permutation-only shuffling, attempt > 2 rejection, and the 0/3/4/5 mapping. Those are the parts most likely to be silently wrong, and they are covered.

**Coverage gaps that matter more than the failure count:**
- No test exercises `run_round` at all, so the one function that shells out is untested (its `env` sanitisation, its exit-code branches, its `order` stamping).
- No test covers `read_attestation` or `preflight` rejections: missing file, `workdir_kind` mismatch, platform/python mismatch, gate-hash mismatch, proxy set, tolerance mismatch. `:22` claims these are "covered indirectly via exit code 5", which tests the mapping, not the checks.
- No test asserts MANIFEST emission, the post-session gate re-hash, or that `summary["artifacts"]` is populated - i.e. none of items 2, 3 is detectable by this suite.
- No test asserts the §7.3 headings or their order; `render_summary_md` is not called by any test, which is why item 9 shipped.
- The module docstring (`:1-33`) still describes a harness that "does not exist yet" and lists an API that has since diverged (e.g. `refuses_cross_host_ratio`, `validate_gate_un touched`). Update it: as written it misstates what these tests were verified against.

## Suggested order of work

Items 1, 2, 3, 5 are the ones that make an artifact say something untrue; fix those before any authorized session. Item 4 (retry) and item 6/7/8 (measured-not-asserted environment) make the artifacts honest rather than decorative. Item 9/10 are schema-completeness and are cheap.

## Not done by this review

No source edit. No benchmark executed on any host, no `run_bench.py` invocation, no `--dry-run` artifact written into the repo, no SSH, no Agent37 instance created or touched. Only the unit-test file in `memdio-rs/bench/` was executed, using the project venv.

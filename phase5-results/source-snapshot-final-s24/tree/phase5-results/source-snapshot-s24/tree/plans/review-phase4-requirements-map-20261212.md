CHANGES_REQUESTED

Scope: Read-only review of `plans/phase4-requirements-map.md` against the live Phase 4 harness (`memdio-rs/bench/run_repeats.py`), its tests, and `plans/phase4-repeat-protocol.md`. No benchmark, remote operation, Agent37 instance creation, or source edit was performed.

## Findings

1. **The map misses a direct runtime blocker: `run_round()` calls an undefined function** (`plans/phase4-requirements-map.md:73,98,103`; `memdio-rs/bench/run_repeats.py:1213-1231`).
   The live harness calls `check_round_env()` before invoking `run_bench.py`, but no such definition exists in `run_repeats.py` or the adjacent tests. Any real run reaches a `NameError` before the benchmark subprocess. The map’s claim that `run_round()` is a concrete owner for authorized execution is incomplete until this missing symbol is implemented or the call is replaced with the intended environment check.

2. **The map records preflight as covering requirements that the implementation does not check** (`plans/phase4-requirements-map.md:53-61,73`; `memdio-rs/bench/run_repeats.py:852-890`).
   `preflight()` verifies host/workload names, one selected gate JSON hash, attestation shape/platform/Python, tolerance, `MEMDIO_USE_RUST`, and proxy variables. It does not verify wheel SHA256s, source/build identity, active Rust backend, the requested workdir, or the attestation hash against a session manifest. Those are explicit protocol requirements (`plans/phase4-repeat-protocol.md:274-275,288-295; 398-404; 598-616`). The map should mark these as missing checks rather than mapping them as covered by `preflight()`.

3. **The map does not identify that the CLI never performs the required retry** (`plans/phase4-requirements-map.md:100,135`; `memdio-rs/bench/run_repeats.py:1545-1565`).
   The protocol permits one retry for an invalid/unparseable round and requires the original attempt to remain (`plans/phase4-repeat-protocol.md:303-315`). The CLI calls `run_round()` once per round, writes that result, and proceeds; there is no attempt-2 branch. `run_round()` supports an `attempt` parameter, but that alone does not implement the session behavior. The map’s gap list should state that the retry orchestration is absent, not merely imply it is an implementation item without a concrete CLI owner.

4. **The map’s order mapping overstates verification of actual execution order** (`plans/phase4-requirements-map.md:67,70`; `memdio-rs/bench/run_repeats.py:1108-1112,1277-1280`; `plans/phase4-repeat-protocol.md:153-162,385-386`).
   The harness records the planned `codec_order()` and sets `order_controlled=False`; it does not control or observe the order inside `run_bench.py`, and it does not populate a realized order. The protocol requires the realized order to be recorded and to match the odd/even rule. Unit tests only inspect synthetic documents and the pure order helper (`memdio-rs/bench/test_run_repeats.py:167-191`). The map must distinguish planned-order tests from actual-order enforcement and flag the latter as missing.

5. **The manifest and artifact mapping is materially incomplete** (`plans/phase4-requirements-map.md:107-119,129-130`; `memdio-rs/bench/run_repeats.py:617-714,959-961,1545-1565`).
   `manifest_line()` exists, but the CLI never writes `postfix-MANIFEST.txt`; `aggregate()` hard-codes `"artifacts": []`; and the renderer only loops over that empty list. The protocol requires artifact entries with bytes and SHA256, manifest lines in exact order, and mutual count/file/hash consistency (`plans/phase4-repeat-protocol.md:281,518-552,584-616`). The map does mention these as gaps, but its owner index presents `manifest_line()` and finalization as if a finalizer exists. It should explicitly mark the finalizer/writer as absent and classify VC-11 as currently unsatisfied.

6. **The Markdown reporting mapping is incomplete and its stated gap is too narrow** (`plans/phase4-requirements-map.md:112,128`; `memdio-rs/bench/run_repeats.py:1317-1381`; `plans/phase4-repeat-protocol.md:559-582`).
   `render_summary_md()` emits Method, Results, Speedup, Parity ledger, Claim status, Limitations, and Artifact manifest, but omits the required Header details, Frozen E6 reference section, and the mandatory reporting content such as wheel hashes, source revision, frozen artifact hashes, and per-sentence timing citations. It also writes `postfix-parity-summary-{host}.md`, while the protocol’s required artifact is `postfix-parity-summary.md` (`plans/phase4-repeat-protocol.md:279-280,559-582`). “Renderer is incomplete” should be expanded into these concrete mapping failures.

7. **Gate immutability is asserted rather than verified, and the map understates the defect** (`plans/phase4-requirements-map.md:41-47,131-134`; `memdio-rs/bench/run_repeats.py:717-737`; `plans/phase4-repeat-protocol.md:80-83,121-123,605-616`).
   `_gate_frozen_block()` sets `all_match_provenance` and `untouched_after_session` to `True` without hashing the four gate files at session end. `preflight()` hashes only the selected host/workload file, not all four artifacts. The CLI has no final rehash step. This violates CC-1/CC-9 and VC-1/VC-10; the map should call it an active correctness gap, not only say to “wire those checks into the session.”

8. **The map does not flag that gate-reference copying is not verbatim and is incomplete** (`plans/phase4-requirements-map.md:54-58`; `memdio-rs/bench/run_repeats.py:756-777`; `plans/phase4-repeat-protocol.md:90-100,504-512`).
   `_gate_reference_block()` reconstructs a small subset of values from the first round’s `gate_snapshot`, rather than copying the frozen gate artifact’s required values verbatim. It also derives `codec_speedup` from the snapshot and does not preserve the protocol’s complete reference table. Because no gate JSON is read by this function, CC-3 cannot be established. The map should identify this as a wrong mapping to `_gate_reference_block()`, not a covered consumption contract.

9. **Environment and wheel consistency are not validated across rounds** (`plans/phase4-requirements-map.md:60,73,116-118`; `memdio-rs/bench/run_repeats.py:740-753,1213-1280`; `plans/phase4-repeat-protocol.md:180-191,398-404,598-616`).
   `_environment_block()` takes the first round’s environment and does not compare later rounds’ platform, interpreter, tolerance, backend, proxy state, workdir kind, or wheel hashes. `run_round()` accepts `wheel_sha256` but the CLI never supplies it. The map’s VC-8 owner entry therefore maps a validator that does not exist and should be marked missing.

10. **The map incorrectly treats the synthetic/offline path as a full verification of required protocol behavior** (`plans/phase4-requirements-map.md:29-31,96-103`; `memdio-rs/bench/run_repeats.py:968-1014,1291-1314`).
    `dry_run()` intentionally bypasses attestation and preflight and writes synthetic data; `--selftest` exercises pure functions only. These are appropriate non-benchmark test paths, but they cannot verify remote-only enforcement, gate file integrity, wheel identity, subprocess exit handling, or actual retained retry files. The map should label these as unit/synthetic coverage only, with the corresponding protocol checks still unverified.

11. **The map omits the summary’s missing source of `decision_grade` and lifecycle evidence** (`plans/phase4-requirements-map.md:68-74,110-120`; `memdio-rs/bench/run_repeats.py:670-682,740-753`; `plans/phase4-repeat-protocol.md:144-147,193-197,522-533`).
   `aggregate()` assigns `decision_grade` from a static host default and `_environment_block()` always emits `fresh_instance: None` and `instance_nonce: None`, including for `a37`. It does not compute the matched-condition rule or consume lifecycle receipts. The map says `DECISION_GRADE_DEFAULT` and runbooks own this requirement, but the live summary does not prove it. Mark the implementation as provisional and require runbook/session evidence before a37 can be considered decision-grade.

12. **The test mapping is stale and cannot be used as evidence without qualification** (`plans/phase4-requirements-map.md:18-30`; `memdio-rs/bench/test_run_repeats.py:1-6,38-43`).
   The test module’s header still says the harness does not exist and tests are intended for a future API, while the harness now exists. More importantly, its `skipif` import fallback can skip the entire suite, and the tests cover synthetic fixtures rather than the missing preflight, retry, final-hash, manifest, and subprocess orchestration. The map should distinguish pure-function unit coverage from integration/acceptance coverage and remove the stale “harness absent” characterization.

## Verified mappings to retain

- Frozen constants and core statistical functions are present and aligned with the protocol: `SCHEMA_*`, round thresholds, tolerance, median, type-7 quantiles, IQR clipping, speedup, and stability (`memdio-rs/bench/run_repeats.py:58-72,147-303`).
- Exit-code mapping and cross-host refusal have concrete implementations (`memdio-rs/bench/run_repeats.py:784-820`) and corresponding tests (`memdio-rs/bench/test_run_repeats.py:323-345,434-449`).
- Attestation shape and remote workdir checks exist (`memdio-rs/bench/run_repeats.py:827-849`), although the session-manifest hash requirement remains missing.
- The harness preserves invalid round metadata and rejects attempt values beyond 2 during aggregation (`memdio-rs/bench/run_repeats.py:509-523,625-636`); orchestration of the permitted retry is still absent.

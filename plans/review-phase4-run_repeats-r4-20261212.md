APPROVED

# Review (final harness re-verification, r4) — memdio-rs/bench/run_repeats.py (task R-4 r4, 2026-12-12)

**Reviewed file (read-only, not modified):** `memdio-rs/bench/run_repeats.py` @ commit `5c966e5` (76,024 B, 1,793 lines, SHA-256 `771cd858…d1a97b`). Cross-checked against `test_run_repeats.py` (SHA-256 `0ff194da…ede4c8`) and the r1 review `review-phase4-run_repeats-20261212.md` (items 1–10). Ran the unit suite and ruff; no benchmark executed, no source edited.

**State verified this pass:** `pytest memdio-rs/bench/test_run_repeats.py` → **58 passed**; `ruff check` → **All checks passed**. The working tree is clean and HEAD is `5c966e5` ("close Phase 4 harness review items").

## Disposition of r1 blocking items 1–10

| # | r1 item | Status | Evidence (file:line in `run_repeats.py` @ 5c966e5) |
|---|---|---|---|
| 1 | Within-round alternation recorded, never performed | **CLOSED** (honest-record path) | Envelope now stamps `order_controlled=False`, `not_controlled=True`, `realised=None` (`build_timing_envelope` L1179–1182); `run_round` passes `order_controlled=False` (L1347). `aggregate`'s `limitations` documents the deviation verbatim: "within-round codec alternation is planned, not executed: the frozen run_bench.py has no order control (fixed python-then-rust); order.realised is null and order.not_controlled is true in every round (§4.2 deviation)" (L700–702). Verified `run_bench.py` still exposes no order flag. The artifact no longer asserts a counterbalance that did not happen. |
| 2 | Session integrity hardcoded, not measured | **CLOSED** | `gate_integrity_snapshot(gate_dir)` (L969) measures all four gate JSONs (bytes/sha256/`matches_pin`). `main` captures pre-session (`pre_integrity`, L1724) and post-session (`post_integrity`, L1731), compares `pre_sha != post_sha` and aborts with `GATE_INTEGRITY_CHANGED` (L1733–1738). `_gate_frozen_block(rounds, integrity=(pre, post))` (L746–779) computes `all_match_provenance`/`untouched_after_session` from real hashes (no literals). |
| 3 | `postfix-MANIFEST.txt` never written | **CLOSED** | `_write_summary_bundle` (L1116) writes summary JSON + Markdown and appends §7.4 lines via `_append_manifest` (L1107) using `manifest_line` (L1225); `main` calls it and prints the manifest sha256 + line count (L1757–1759). `artifacts` is now a measured list, not `[]`. |
| 4 | Single retry unimplemented | **CLOSED** | `main` performs exactly one attempt-2 retry when `not doc["valid"] and invalid_reason in ("bench_exit_2","unparseable_json")` (L1736–1747); attempt 2 gets a distinct `-a2` `run_id` (L1185–1186) so the original file is kept. `_select_round_samples` (L524–539) selects one sample per round ("lowest-numbered *valid* attempt"), so a round is never counted twice. |
| 5 | Aborted summary injects synthetic data | **CLOSED** | `_emit_abort` (L1726–1741) aggregates **only** real `documents`, never `synthetic_round`; `status` is `"GATE_CONTRACT_CHANGED"` only for that specific error, else `"ABORTED"` (L1733–1734). `synthetic_round` remains dry-run-only. |
| 6 | Wheel SHA256 never collected | **CLOSED** | `collect_wheel_hashes` (L1027–1065) measures the staged native+pure wheel set, cross-checks against `postfix-SOURCE_HASHES.txt` pins, and aborts on missing/ambiguous/mismatch (`WHEEL_SET_MISSING`/`WHEEL_HASH_MISMATCH`). `main` calls it before any round (L1709–1713). |
| 7 | `run_bench.py` pin emitted, never verified | **CLOSED** | `verify_run_bench_pin()` (L960–967) md5-hashes `run_bench.py` and compares to `RUN_BENCH_MD5` (L120); called in `preflight` (L924–926). `_harness_block` also records `run_bench_md5_measured` + `run_bench_sha256` (L395–396). |
| 8 | Environment normalised instead of enforced | **CLOSED** | `check_round_env()` (L1068–1085) requires `MEMDIO_ACCURACY_TOLERANCE` **explicitly** `= 0.25`, `MEMDIO_USE_RUST` unset, and all proxy vars unset; returns a reason otherwise. `run_round` raises `ProtocolError("ENV_NONCONFORMING…")` (L1313–1315) and no longer pops/sets vars (`env = dict(os.environ)` unchanged, L1318). `preflight` returns `check_round_env()` (L945). Observed env is recorded via `env_measured` (L1339–1344). |
| 9 | Summary Markdown omits required sections | **CLOSED** | `render_summary_md` (L1411) now emits: `## Frozen E6 reference` with `all_match_provenance` + the mandated "descriptive single-run values … not a claim" sentence (L30–39); per-round speedup **range** plus the mandated clause in `## Speedup` (L77–84); `## Parity ledger` with `wrong_fraction_max`, `decode_errors_total`, and every `known_divergence` (L88–100); `## Header` with `interpreter`, `frozen source rev`, `wheel SHA256`, `harness commit` + `run_bench.py MD5` (L14–24); `## Method` with the within-round alternation statement (L46). Output file renamed to `postfix-parity-summary.md` (`_write_summary_bundle` L1134). |
| 10 | `claim_eligible` drops the `status == "COMPLETE"` conjunct | **CLOSED** | `aggregate` now sets it with all three conjuncts: `rounds_valid >= MIN_ROUNDS and final_status == "COMPLETE" and not w["semantic"]["python"]["proxy"]` (L683–686). The `_workload_block` placeholder (L616) is resolved by `aggregate`. |

## Notable r1 non-blocking items also resolved (informational)

- NB12 (proxy never surfaced): `_workload_block` now sets `semantic["python"]["proxy"] = semantic_proxy_void` (L589–592), so the void is recorded in the block, not only via `claim_eligible`.
- NB13 (`worst_round` never emitted): `_accuracy_block` now emits `worst_round` via `_worst_round` (L472, L476).
- NB15 (`synthetic_gate_snapshot` salted `hash()` RNG): replaced by `derive_seed`/`seed_source` (`SEED_SOURCE = "sha256(gate_artifact)[:8]"`, L72).

## Residual observations (non-blocking, do not change the verdict)

- **R1 — alternation is honest but still not performed.** Item 1 is closed by taking the reviewer's "downgrade the claim in limitations" branch: the harness no longer claims counterbalancing and documents the §4.2 deviation (L700–702), but the within-round codec order remains fixed python-then-rust because `run_bench.py` has no order flag. This is a protocol-level deviation recorded in `limitations`, not a false claim; acceptable as resolved unless the protocol later mandates actual alternation.
- **R2 — `verify_run_bench_pin` + `gate_integrity_snapshot` + `collect_wheel_hashes` are exercised only on the real (remote) path**, which no test in this suite drives end-to-end (the suite monkeypatches timing and never shells out). The pure-function surface is well covered (58 tests), but the I/O closure of items 2/3/6/7/8 remains verified by code inspection rather than a unit test. Flagging for awareness, not as a blocker.

## Verdict

**APPROVED.** All ten r1 blocking items are closed with concrete file:line evidence: the harness now measures (rather than asserts) session integrity, wheel hashes, and the run_bench pin; enforces (rather than normalises) the operator environment; writes the MANIFEST and the complete §7.3 Markdown; implements the §6.5 single retry with one-sample-per-round selection; aborts without fabricating data; records alternation honestly as a documented deviation; and applies the full three-conjunct `claim_eligible` rule. `pytest` 58/58 green and `ruff` clean at commit `5c966e5`. No code defects found; the two residual notes are awareness items, not blockers.

## Non-actions

No source edit. No benchmark executed on any host; no `run_bench.py` invocation; no SSH; no Agent37 instance created or touched. Only `pytest` (unit tests, timing monkeypatched) and `ruff` were run. Exactly one file written: `plans/review-phase4-run_repeats-r4-20261212.md`.

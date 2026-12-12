CHANGES_REQUESTED

# Review r2 - `memdio-rs/bench/run_repeats.py` (Phase 4 repeat harness), post-fix re-verify

**Reviewer:** independent read-only review, 2026-12-12
**Trigger:** `python -m pytest memdio-rs/bench/test_run_repeats.py -q` is green again.
**Snapshot reviewed:**

| File | sha256 | mtime |
|---|---|---|
| `memdio-rs/bench/run_repeats.py` | `ce7c82abc23bc65075f69d73e918c0b1c642cf381ba28c7c0f440cb1d43ee48d` | 16:35:14 |
| `memdio-rs/bench/test_run_repeats.py` | `d073c822bef7f80a9992d5ad0d208f0140fd69ca5defea4a2eca4a126701fc0c` | 16:37:43 |

`pytest test_run_repeats.py -q` at that snapshot: **58 passed in 0.93s**. No benchmark run, no source edit, no SSH.

## Verdict

**CHANGES_REQUESTED** - **0 of the 10 blocking items from r1 are closed.** The suite is green because the five failures were resolved test-side, not because the harness changed: `run_repeats.py` (r1 sha `b828ad3c`, 1,320 lines) is now `ce7c82ab` at 1,344 lines, and the 24 added lines do not touch any of the ten defects. Four of the five test fixes are correct and welcome; the fifth narrows a test to match a known harness gap and must be reverted (see "One test was weakened").

Green tests are not evidence here. Nothing in the suite exercises `run_round`, `preflight`, `read_attestation`, `manifest_line`, the post-session re-hash or `render_summary_md` (58 test defs before and after - no new coverage was added), so the nine artifacts-side defects are invisible to it by construction.

## Item-by-item status

| # | r1 defect | Status | Current evidence |
|---|---|---|---|
| 1 | Within-round alternation recorded but never performed | **OPEN** | `:1014-1019` |
| 2 | Session integrity hardcoded; no post-session gate re-hash | **OPEN** | `:712-713`, `main:1246-1335` |
| 3 | `postfix-MANIFEST.txt` never written | **OPEN** | `:937-941`, `:690` |
| 4 | §6.5 single retry unimplemented | **OPEN** | `main:1290-1305`, `:608-616` |
| 5 | Aborted summary injects synthetic timings | **OPEN** | `:1337-1341`, `main:1300-1303` |
| 6 | Wheel SHA256 never collected | **OPEN** | `:894`, `:726` |
| 7 | `run_bench.py` pin emitted, never verified | **OPEN** | `:106`, `:373-381` |
| 8 | Environment normalised instead of enforced | **OPEN** | `:891-895`, `:1010-1013`, `:862` |
| 9 | Summary Markdown missing required sections / wrong filename | **OPEN** | `:1086-1150`, `:1082`, `:1332` |
| 10 | `claim_eligible` omits `status == "COMPLETE"` | **OPEN** | `:588-590` |

### 1. OPEN - alternation still recorded, never performed
`run_round` builds exactly the same four arguments (`:1014-1019`): `--roundtrips`, `--semantic-memories`, `--out-dir`. `run_bench.py` still offers no order control (`run_bench.py:931-937`: `--roundtrips`, `--semantic-memories`, `--semantic-top-k`, `--out-dir`), and `git diff v0.2.0 -- memdio-rs/bench/run_bench.py` is empty, so the executed order is fixed python-then-rust for every round. `codec_order()` (`:147`) is still consumed only when stamping `order.codec` (`:911`), so even rounds continue to *record* `["rust","python"]` for an execution that did not happen. No `realised`/`not_controlled` field, no limitation entry.

### 2. OPEN - integrity booleans still literals, still no re-hash
`_gate_frozen_block` (`:695-716`) still returns `"all_match_provenance": True` (`:712`) and `"untouched_after_session": True` (`:713`) unconditionally, with `bytes: None` and `gate_passed`/`exit_code` hardcoded. `main` (`:1246-1335`) contains no second hashing pass over the four gate JSONs; grep for a re-hash helper finds nothing. VC-10 remains unfalsifiable.

### 3. OPEN - no MANIFEST is produced
`manifest_line()` (`:937`) still has no caller. `summary["artifacts"]` is still `[]` (`:690`), no `postfix-MANIFEST.txt` is opened anywhere, and §7.3 item 9 therefore renders empty. VC-11 cannot pass.

### 4. OPEN - no retry, and the double-count risk is unchanged
`main` still calls `run_round(...)` once per round in a bare loop (`:1290-1305`) with the default `attempt=1`; the only occurrences of "retry" are the docstring (`:35`) and the guard (`:608-616`). `_workload_block` still puts every valid doc into `valid` with no per-round de-duplication, so if an attempt-2 file were ever aggregated alongside a valid attempt 1, the round would count twice.

### 5. OPEN - aborted sessions still carry synthetic timings
`_aborted_stub` (`:1337-1341`) still builds a round through `synthetic_round`, `main` still aggregates it (`:1300-1302`), and `status` is still overwritten with `"GATE_CONTRACT_CHANGED"` for *every* `ProtocolError` (`:1303`).

### 6. OPEN - wheel hashes still `None`
`build_timing_envelope` still defaults to `{"memdio_rs": None, "memdio": None}` (`:894`); `_environment_block` repeats that default (`:726`); nothing reads `postfix-SOURCE_HASHES.txt`. VC-8 remains unevaluable.

### 7. OPEN - the pin is still printed, not checked
`_harness_block` (`:373-381`) emits `RUN_BENCH_MD5` (`:106`) without hashing `memdio-rs/bench/run_bench.py` and comparing. Worth recording for the next round: the file's actual MD5 is still `bd648092b2ddb460c0c6d392df47c6e6`, i.e. the pin is currently *true* - which is exactly why the missing check is a silent-failure risk rather than a visible one today.

### 8. OPEN - environment still repaired instead of refused
`build_timing_envelope` still hardcodes `proxy_vars_unset: True`, `workdir_kind: "remote-$WORK"`, `use_rust_env: None`, `accuracy_tolerance: 0.25` (`:891-895`). `run_round` still sets `MEMDIO_ACCURACY_TOLERANCE` and pops every proxy variable before invoking the bench (`:1010-1013`), so a non-conforming operator environment is normalised and then recorded as compliant. `preflight` still accepts an unset tolerance (`:862` allows `None`), contradicting §4.4.

### 9. OPEN - summary Markdown unchanged
`render_summary_md` (`:1086-1150`) still emits Method / Results / Speedup / Parity ledger / Claim status / Limitations / Artifact manifest - no "Frozen E6 reference" section and no mandated sentence (§7.3 item 2), no interpreter / source rev / wheel hashes / harness commit in the header (item 1), no per-round speedup range (item 5), no `wrong_fraction_max` / `decode_errors_total` / divergences in the ledger (item 6), no alternation statement in Method (item 3). The filename is still `postfix-parity-summary-{host}.md` (`:1082`, `:1332`) where §7.3 names `postfix-parity-summary.md`.

### 10. OPEN - `claim_eligible` still omits the status conjunct
`:588-590` remains `len(valid) >= MIN_ROUNDS and not semantic_proxy_void`. A new sibling key `"semantic_invalid": semantic_proxy_void` was added at `:591`; it is not in the §7.2 schema, so it is an undocumented extension rather than a fix.

## One test was weakened - revert it

`test_proxy_round_invalidates_semantic_block` (`test_run_repeats.py:280-286`) previously asserted `semantic.python.proxy is True` - the r1 N12 finding, and the one place the test was right and the harness wrong (§6.5 C5, §9.7). It now asserts:

```python
assert short["rounds_valid"] == 0
assert short["claim_eligible"] is False
assert short["semantic"]["python"]["available"] is False
```

That set is satisfied by the current behaviour, in which `_semantic_block` (`:473-491`) iterates only *valid* rounds and a proxy round is invalid by `round_is_valid`, so `proxy_seen` is structurally always `False` and `"proxy": proxy_seen` (`:488`) can never be `true`. The protocol gap is unchanged; only the test stopped pointing at it. Restore the assertion (or assert on the new `semantic_invalid`) once `_semantic_block` sees all rounds.

## Test fixes that are correct (keep)

- `test_speedup_is_within_cell_only` (`:441-444`) now reads `workloads.short.codec.speedup_median`, matching §7.2.
- `test_speedup_only_when_both_medians_positive` (`:421-422`) is now a single `is None` assertion instead of an unevaluated `pytest.raises` reference.
- `test_no_network_or_subprocess_in_tests` (`:476-481`) now scans for real `import subprocess` lines instead of the literal substring, which previously tripped on its own name.
- The two schema-path fixtures were corrected; `attempts_beyond_two_rejected`, the statistics block, seed derivation and the exit-code mapping all still pass unchanged.

## What would let this be approved

Items 1, 2, 3 and 5 are the ones that make an artifact assert something untrue; 4, 6, 7, 8 make it decorative; 9 and 10 are schema completeness. Until at least 1-5 land in `run_repeats.py`, the harness should not run inside an authorized session, and a green suite should not be reported as evidence that it is ready.

## Not done

No edit to any source or test file. No benchmark, no `run_bench.py` invocation, no `--dry-run` output written into the repo, no SSH, no Agent37 instance. Only `pytest` on the unit-test file, in the project venv.

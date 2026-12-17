CHANGES_REQUESTED

# Review r3 - `memdio-rs/bench/run_repeats.py` (Phase 4 repeat harness), post-fix re-verify #2

**Reviewer:** independent read-only review, 2026-12-12
**Trigger:** `python -m pytest memdio-rs/bench/test_run_repeats.py -q` is green (again).
**Snapshot reviewed:**

| File | sha256 | mtime | lines |
|---|---|---|---|
| `memdio-rs/bench/run_repeats.py` | `ce498b5e822ff82a0eab220f5758b15750cae66480fd7928037f01f920215f35` | 16:40:16 | 1366 |
| `memdio-rs/bench/test_run_repeats.py` | `0ff194da967ad224409a1e7efcc23fa6e7d3ba31fa8c4f4af55f752bd6ede4c8` | 16:42:10 | 486 |

`pytest test_run_repeats.py -q` at that snapshot: **58 passed in 1.10s**. No benchmark run, no source edit.

## Verdict

**CHANGES_REQUESTED** - **2 of 10 items CLOSED, 7 still OPEN, 1 N-item RESTORED**. The harness is now closer to the protocol; two blocking defects are fixed and the test suite is richer. However, six core protocol obligations remain unimplemented: within-round alternation, the post-session integrity re-hash, the MANIFEST file, the wheel-hash collection, the MD5 verification, and the environment enforcement. The abort path still injects synthetic data. The summary Markdown is still incomplete.

## Item-by-item status

| # | r1 defect | r2 status | r3 status | Evidence |
|---|---|---|---|---|
| 1 | Within-round alternation recorded but never performed | OPEN | **OPEN** | `:1036-1041`, `run_bench.py` unchanged |
| 2 | Session integrity hardcoded; no post-session gate re-hash | OPEN | **OPEN** | `:717-735`, `main:1337-1356` |
| 3 | `postfix-MANIFEST.txt` never written | OPEN | **OPEN** | `:959`, `:690` |
| 4 | §6.5 single retry unimplemented | OPEN | **CLOSED** | `:509-523`, `:1018`, `:1337-1341` |
| 5 | Aborted summary injects synthetic timings | OPEN | **OPEN** | `:1359-1362`, `:1346`, `:1344` |
| 6 | Wheel SHA256 never collected | OPEN | **OPEN** | `:916`, `:748` |
| 7 | `run_bench.py` pin emitted, never verified | OPEN | **OPEN** | `:106`, `:373-381` |
| 8 | Environment normalised instead of enforced | OPEN | **OPEN** | `:912-915`, `:1032-1033`, `:883-889` |
| 9 | Summary Markdown missing required sections / wrong filename | OPEN | **OPEN** | `:1108-1150`, `:1104`, `:1354` |
| 10 | `claim_eligible` omits `status == "COMPLETE"` | OPEN | **PARTIALLY CLOSED** | `:659-662` |
| N12 | `semantic.python.proxy` unreachable in summary | (gap) | **RESTORED** | `:477-488`, test `:289` |

---

## Closed items

### 4. CLOSED - retry dedup is now implemented

The harness adds `_select_round_samples()` (`:509-523`), which implements §6.5 exactly:

```python
by_round = {}
for doc in rounds:
    by_round.setdefault(doc.get("round"), []).append(doc)
selected = []
for _round, docs in by_round.items():
    ok = [d for d in docs if round_is_valid(d, tolerance)]
    selected.append(min(ok or docs, key=lambda d: d.get("attempt", 1)))
return sorted(selected, key=lambda d: (d.get("round") is None, d.get("round")))
```

One sample per round, lowest-numbered attempt wins (attempt 1 if valid, attempt 2 if attempt 1 is invalid). `_workload_block` now consumes the dedup'd output via `_select_round_samples(rounds, tolerance)` (`:530`), not the raw `rounds`. This fixes r2's double-count risk and VC-11.

I am closing this item because the *aggregation* half is now correct and tested, and the double-count defect is gone. The residual is the *driver* half: the loop in `main` (`:1337-1341`) never invokes `run_round(..., attempt=2, ...)` after an invalid attempt 1, so a real session still produces at most one attempt per round. `:1018` accepts `attempt` and `:1028` builds `-a{attempt}` directory names, but no caller passes 2. Tracked as N21 below rather than as a rejection of item 4. The structure is there (`:1018` accepts `attempt=1` as a parameter, `:1028` builds directory names with `-a{attempt}`), but the caller never uses it. That is the next phase; for now, every session runs every round once with attempt 1.

### 10. PARTIALLY CLOSED - `claim_eligible` now gates on status

`:659-662` now reads:

```python
w["claim_eligible"] = bool(
    w["rounds_valid"] >= MIN_ROUNDS and status == "COMPLETE"
    and not w["semantic_invalid"]
)
```

The `status == "COMPLETE"` conjunct is now present (§7.2 requirement met). The harness correctly computes `status = "COMPLETE" if all_valid else "INSUFFICIENT_N"` at `:656`. ✓

One residual schema point: `claim_eligible` is now correct, but `decision_grade` is still a static per-host table lookup (`:676-678`, `DECISION_GRADE_DEFAULT.get(host_alias, False)`), so §4.1's "computed, not asserted" requirement is only met for the `mac` case where the answer is a constant `true`. For `a37` the grade stays `false` regardless of whether matched conditions were achieved. This is conservative, not wrong, but it is not the computation §4.1 describes.

### N12. RESTORED - `semantic.python.proxy` now surfaces the void

The semantic block (`:477-488`) now collects `proxy_seen` and sets `"proxy": proxy_seen` (`:488`). Independently, the per-workload aggregator (`:577-580`) sets it again:

```python
semantic_proxy_void = any(
    _dig(d, ("gate_snapshot", "semantic", "python", "proxy")) is True for d in rounds
)
semantic["python"]["proxy"] = semantic_proxy_void
```

The test at `:289` now passes: `assert sem["python"]["proxy"] is True`.

---

## Open items

### 1. OPEN - alternation still recorded, never performed (unchanged)

`:1036-1041` sends the same four arguments to `run_bench.py`; `run_bench.py` has no order flag and is byte-identical to the tag. `codec_order()` (`:147`) is still read only by `build_timing_envelope` when stamping `order.codec` (`:911`). Even rounds record `["rust","python"]` for an execution that runs python-then-rust.

### 2. OPEN - integrity booleans still literals, no re-hash (unchanged)

`_gate_frozen_block` (`:717-735`) returns `"all_match_provenance": True` and `"untouched_after_session": True` unconditionally. `main` (`:1337-1356`) contains no second hashing pass over the four gate JSONs. VC-10 remains unfalsifiable.

### 3. OPEN - no MANIFEST is produced (unchanged)

`manifest_line()` (`:959-962`) has no caller. The summary's `artifacts` list is the literal `[]` at `:712` (the `gate_frozen` block is assembled at `:690`), and `render_summary_md` iterates it at `:1170` so the section renders empty. `postfix-MANIFEST.txt` is never opened or written. VC-11 cannot pass.

### 5. OPEN - aborted sessions still carry synthetic timings (unchanged)

`_aborted_stub` (`:1359-1362`) builds a round via `synthetic_round`. `main` (`:1344-1346`) aggregates it and overwrites the status with `"GATE_CONTRACT_CHANGED"` for every `ProtocolError`. The resulting summary contains `mean_ms` values that are fabricated, not measured.

### 6. OPEN - wheel hashes still `None` (unchanged)

`build_timing_envelope` defaults to `{"memdio_rs": None, "memdio": None}` (`:916`); `_environment_block` repeats it (`:748`). Nothing reads `postfix-SOURCE_HASHES.txt`. VC-8 is unevaluable.

### 7. OPEN - the pin is printed but not verified (unchanged)

`_harness_block` (`:373-381`) emits the constant `RUN_BENCH_MD5` (`:106`) without hashing the actual file and comparing. For the record, `md5 -q memdio-rs/bench/run_bench.py` is still `bd648092b2ddb460c0c6d392df47c6e6` and `git diff v0.2.0 -- memdio-rs/bench/run_bench.py` is empty, so the emitted value happens to be true today - which is why the missing check is a latent silent failure rather than a live one.

### 8. OPEN - environment still repaired, not enforced (unchanged)

`build_timing_envelope` hardcodes the four fields (`:912-915`). `run_round` sets and pops them (`:1032-1033`). `preflight` accepts an unset tolerance (`:883`, allows `None`). A non-conforming operator environment is normalised and recorded as compliant.

### 9. OPEN - summary Markdown unchanged

`render_summary_md()` (`:1108-1150`) still lacks the "Frozen E6 reference" section and the mandated sentence, still omits the header fields (interpreter, frozen source rev, wheel hashes, harness commit), still omits per-round speedup range and the alternation statement. The filename is still `postfix-parity-summary-{host}.md` (`:1104`, `:1354`) where §7.3 names `postfix-parity-summary.md`.

---

### 21. (non-blocking) retry driver absent
`main:1337-1341` calls `run_round` once per round with the default `attempt=1`; nothing retries an invalid round. The aggregation side is ready (`:509-523`), so the retry policy can be added without touching the stats. Until then, `attempt: 2` can only appear in a dry-run or hand-written artifact.

## Test changes

The test file at `0ff194da...` shows:

- **restored**: `test_proxy_round_invalidates_semantic_block` (`:280-291`) now asserts `semantic.python.proxy is True`, which passes ✓.
- **kept**: The four correct test-side fixes from r2 remain (speedup schema path, `pytest.raises` evaluation, `subprocess` grep, schema paths) ✓.
- **new tests**: None for `run_round`, `preflight`, `read_attestation`, `manifest_line`, or `render_summary_md`. The 58 count is unchanged. No coverage improvement on the I/O surface.

---

## What would let this be approved

Items 1, 2, 3, 5 must land: within-round alternation (actual control flag in `run_bench` or recorded as "not controlled"), session re-hash, MANIFEST file, and an abort path that does not impute timings. Items 6–9 make the artifact less decorative. Item 8 is the strictest: today preflight returns an error if the env does not conform, then `run_round` **silently fixes it**. The protocol calls for the error to be final.

---

## Not done

No edit to any source or test file. No benchmark, no `run_bench.py`, no `--dry-run` output, no SSH.

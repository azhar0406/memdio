# Phase 4 Claims Tool — Review (P4-RV-CLAIMSTOOL)

**Verdict: CHANGES_REQUESTED.** The refusal machinery is mostly correct, but the
**codec-speedup claim bypasses both the `n<5` and no-per-round-samples refusals
and fabricates its `n`**, and the **test suite is red (3 failures)**. These are
blocking.

**Reviewer:** reviewer agent. **Date:** 2026-12-12.
**Files:** `memdio-rs/bench/results_to_claims.py` (472 lines),
`memdio-rs/bench/test_results_to_claims.py` (350 lines).
**Method:** read both files; ran `.venv/bin/python -m pytest` (3 failed / 19
passed), `ruff check` (4 findings), and drove the tool on crafted fixtures under
`/tmp/rtcfix/` (not in the repo).

---

## F1 (BLOCKER) — `codec-speedup` bypasses the `n<5` and no-per-round-samples refusals, and fabricates `n`

`results_to_claims.py` **L255–278** emits the speedup claim guarded only by
`isinstance(spd_med, (int,float)) and spd_med > 0` and `stable`; it never checks
`n >= MIN_ROUNDS` nor `per_round_ok` (the `round_files` non-empty gate that the
median claims at **L227** enforce). Its `n` is
`len(codec.get("speedup_per_round", []))` (**L272**), not the workload's valid
round count.

Proven with a crafted fixture (`rounds_valid=4`, `speedup_per_round` = 5 entries):

```
## Approved claims
- **codec-speedup** … value = 0.9780x, n=5, IQR=N/A …
## Refused claims
- **codec-python** … REFUSED — n=4, rounds_valid=4 … < 5 per-round samples
- **codec-rust**   … REFUSED — n=4 …
```

The median claims are correctly refused at `n=4`, but a `codec-speedup` claim is
still emitted in the *Approved* section with a fabricated `n=5`. A `round_files=[]`
fixture produces the same leak (speedup emitted, medians refused). This violates
the tool's own docstring (**L14** "n < 5 valid rounds per metric", **L16** "metric
block with no per-round samples") and `phase4-repeat-protocol.md` §4.2 / VC-3.

**Fix:** gate the speedup emission on the same `n >= MIN_ROUNDS` **and**
`per_round_ok` predicates used at **L227**, and derive `n` from
`cell["rounds_valid"]` (or the codec block `n`), never from
`len(speedup_per_round)`.

---

## F2 (BLOCKER) — Test suite is red: 3 failures

`pytest memdio-rs/bench/test_results_to_claims.py` → **3 failed, 19 passed**:

1. `test_refusal_n_below_5` — `assert claims == []` fails because the speedup
   claim leaks through `n=4` (root cause = F1).
2. `test_refusal_no_per_round_samples` — same leak via `round_files=[]` (F1).
3. `test_non_proxy_emit_semantic_note` — **fixture bug**: `_doc()` (**L31–75**)
   passes one `sem_status` default `"WITHDRAWN_SCOPE_B"` to **both**
   `scope.semantic_claim_status` (L60) and `semantic.status` (L52). But the tool
   emits the semantic WITHDRAWN note only when
   `semantic.status == "NOT_MEASURED_SCOPE_B"` (**L298**), while the D-007 check
   keys off `scope.semantic_claim_status == "WITHDRAWN_SCOPE_B"` (**L168**). These
   are two distinct fields with distinct valid values (the real Mac JSON has
   `semantic.status = "NOT_MEASURED_SCOPE_B"` and
   `scope.semantic_claim_status = "WITHDRAWN_SCOPE_B"`). The fixture collapses
   them, so the semantic-note path is untestable as written and the test fails.

**Fix:** give `_doc()` two parameters (`sem_claim_status` and
`sem_block_status`), default the block status to `"NOT_MEASURED_SCOPE_B"`, and add
a case proving the semantic note fires for the real-data shape.

---

## F3 (MODERATE) — emitted hashes are truncated to 16 hex chars; `--check` never verifies the wheel hash

- `emit_claims` (**L386/388/390**) writes `wheel SHA256 = {c.wheel_sha[:16]}…`,
  manifest and source sha256 also truncated to 16 hex. The required context
  "wheel sha256 + source path and sha256" is therefore only present as a
  16-char prefix, not the full 64-hex digest — the release-note fragment cannot
  be integrity-verified from itself.
- `_WHL_RE` (64-hex, **L318**) is **dead code**: `check_markdown`'s triplets
  (**L337**) are only `[_N_RE, _IQR_RE, _HOST_RE]`. Proven: a line
  `"X is 2x faster, n=5, IQR [1,2], host=mac, no wheel hash here."` passes
  `--check` with **exit 0**. So `--check` catches a bare `"X is 2x faster"` line
  (exit 2, confirmed) but does **not** enforce the wheel-hash context the tool
  claims to guarantee. (The *extraction* path does refuse a missing wheel hash —
  see "Confirmed" below — so "cannot silently pass a missing wheel hash" holds at
  extraction, but not at `--check`.)
- Self-inconsistency: the emitted `codec-speedup` and `semantic` claims carry
  `IQR=N/A` (no brackets), which `_IQR_RE` (`iqr … [...]`, **L316**) does not
  match — the tool's own output would fail its own `--check` if ever re-scanned.

**Fix:** emit the full 64-hex hashes; add `_WHL_RE` to the `--check` triplets (or a
separate wheel-hash check); make `IQR=N/A` claims carry a bracket form (e.g.
`IQR=[n/a]`) or exempt them explicitly.

---

## F4 (MINOR) — ruff findings

- `results_to_claims.py`: **E701** (L44 `class InputError(Exception): pass`),
  **F541** ×2 (L418, L444 f-strings with no placeholders).
- `test_results_to_claims.py`: **F841** (L266 unused `text`).

Must be clean before merge per the project lint gate.

---

## Confirmed correct (evidence)

- **n<5 median refusal** fires (codec-python/rust refused at n=4).
- **UNSTABLE** refusal fires (speedup refused, medians kept) — `test_refusal_unstable_speedup` PASS.
- **no per-round samples** refusal fires for medians — but speedup leaks (F1).
- **semantic proxy=true** refusal fires (`test_refusal_proxy_semantic` PASS).
- **D-007 1.3x not WITHDRAWN** refusal fires for both the scope-status and
  missing-`claims[]`-entry variants (`test_refusal_13x_*` PASS).
- **missing wheel hash** → all claims refused (`test_refusal_missing_wheel_hash`
  PASS; manual `nowheel` fixture exits with an all-claims refusal).
- **input errors exit 3**: missing dir, missing summary md, malformed JSON, wrong
  schema, manifest sha mismatch — all PASS.
- **`--check` catches a bare "X is 2x faster" line** (exit 2) and passes prose /
  full-context lines — PASS (but see F3 for the wheel-hash gap).
- **Determinism**: `test_deterministic_output` / `test_deterministic_out_file`
  PASS (ordering is stable via `sorted(workloads.items())`, `sorted(glob)`,
  `sorted(wheel.values)`).
- Tests assert behaviour (claim/refusal content), not just exit codes — with the
  exception that the three failing cases expose behaviour the assertions cannot
  yet reach (F1/F2).

---

## Verdict

**CHANGES_REQUESTED.** Blocking: **F1** (speedup claim bypasses the n<5 and
no-per-round-samples refusals and fabricates `n`) and **F2** (red test suite).
Required before merge: **F3** (full hashes + `--check` wheel-hash enforcement)
and **F4** (ruff clean).

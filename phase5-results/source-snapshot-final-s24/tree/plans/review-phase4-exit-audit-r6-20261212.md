# Review — plans/phase4-exit-audit.md (R6) — 2026-12-12

**File hash reviewed:** sha256 `7bfd988e9a67ef55becb77e6b3bde9882e53655b506d4b85502c4eae4089972e`
(plans/phase4-exit-audit.md, header "Phase 4 exit audit — R6").

**Verdict: APPROVED**

## Commands independently re-run by this reviewer (all matched the audit's quoted output)

1. `md5 -q memdio-rs/bench/run_bench.py` → `bd648092b2ddb460c0c6d392df47c6e6` ✓
2. `shasum -a 256 memdio-rs/bench/run_repeats.py` → `771cd858…d1a97b` ✓
3. `.venv/bin/python -m pytest memdio-rs/bench -q` → `2970 passed` ✓
4. `.venv/bin/python -m ruff check memdio-rs/bench/` → `All checks passed!` ✓
5. `verify_manifest.py` on all four manifests (mac2 short/long, a37 short/long) →
   `summary: 7 OK, 0 FAIL, 7 total`, exit 0, each ✓
6. All four frozen gate JSON sha256 prefixes match (`bae307fe…`, `616a8f9d…`,
   `bf7375d3…`, `c7826e2f…`) ✓

## Honesty checks

- **a37 row:** `phase4-results/a37/` exists with both cells; COMMAND.txt records runner
  exit 0, instance `iwx10hn60x` deleted after the pull (GET 404), track closed,
  `cao-ctl cleanup check` CLEAN — exactly as the audit states. ✓
- **decision_grade:** composed2 crosshost JSONs carry `decision_grade: false` for a37 and
  `true` for mac in both workloads; the summary states "not decision-grade … descriptive
  only, not a claim (protocol §6.4)" and the cross-host ratio is refused by
  `run_repeats.cross_host_ratio`. The audit table honestly shows a37-long as UNSTABLE
  (stability_status UNSTABLE in the JSON; parity_verdict still PASS, correctly
  distinguished). ✓
- **compose SyntaxError correction:** accurate — `py_compile` succeeds and
  `test_compose_parity.py` → 37 passed at current HEAD; the error existed only in a prior
  working-tree state. ✓
- **No gate item waived:** all of (a)–(g) and §7 1–5 are evidenced PASS; open items
  (O4, O8, F3a/b/c, N1–N3) are correctly classified as non-gate residuals, not silently
  dropped or waived. ✓

No source or artifact was modified by this review.

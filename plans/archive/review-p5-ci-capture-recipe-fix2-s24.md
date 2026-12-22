# Review — Phase 5 CI capture recipe fix2 (developer fd060806), s24

**Verdict: CHANGES_REQUESTED.** The two-stage recipe is complete, honest about its blocked state,
and every fixture result it claims reproduces — but two summary lines miscount their own fixture
tables. Two one-word fixes.

## The recipe verifies

- **Review closure map is accurate:** all four required changes of
  `review-phase5-ci-capture-recipe-fix-s24.md` are addressed — RC1 (download authorization → §2's
  Actions-read gate, in-memory credential path, probe, explicit BLOCKED), RC2 (fail-closed selector
  → §3), RC3 (contents/steps validation → §4), RC4 (budget/commands/publication → §5), plus the
  keep-accurate row for §1 ✓.
- **Workflow facts verify against `parity.yml`:** job id `parity`, 4×2×2 = 16 cells, red-leg
  condition `ubuntu-latest / 3.11 / rust=0` (L121), both upload steps with `retention-days: 7`
  (L207/L217) ✓. The working-tree vs HEAD-blob sha256 claim (`1f46e543…` vs `f3858a5a…`, 98/15
  uncommitted) is true at the capture instant: HEAD was `64fae9b` (blob `f3858a5a…`) and the
  working tree carried the `dfdef82` content, which was committed 08:28:07Z — right after the
  08:26–08:28Z capture ✓. The "validate the workflow at the selected SHA, never the local file"
  decision follows from that correctly.
- **Stage A/B split and docs citations verify:** the fetched GitHub docs page contains "Anyone with
  read access" (listing) and "fine-grained token" (download, Actions: read) ✓; the credential path
  (env `GH_ACTIONS_READ_TOKEN`, process-substituted config, `:?` fail-closed, secret scan) and the
  302/Location probe gate are coherent ✓.
- **All fixture results reproduce:** I re-ran both validators. `select.py` over the 9 fixture files
  + the empty-`EXPECTED_HEAD_SHA` invocation gives exactly the 10 rows in §3.3 — `PASS selected
  run 100 attempt 1 sha aaaaaaaaaaaa`, `attempt 2`, and the 8 FAIL messages verbatim. `matrix_cases.py`
  gives exactly §4.4's 10 rows (`PASS 16/16 … total tests=160` + 9 FAILs) ✓. Budget arithmetic
  checks out: 4 + 1 + 16 + 4 = 25; 25 + 32 = 57; 25 + 16 = 41 ✓. Staging/atomic publish, the
  raw-log-vs-transcript rule (A6), and the §7 non-claims (Stage B blocked; run `49016910869`
  failure is historical; 7-vs-90-day retention) are all consistent with the C13 evidence ✓.

## The two defects

1. **§3.3 summary line:** "3 PASS / 7 FAIL" — the table immediately above it has **2 rc=0 rows +
   8 rc=1 rows** (positive, attempt 2 are the passes). Fix: `2 PASS / 8 FAIL`.
2. **§4.4 summary line:** "1 PASS / 10 FAIL" — the table has **1 rc=0 row + 9 rc=1 rows**. Fix:
   `1 PASS / 9 FAIL`.

## Notes (non-blocking)

- The dispatch label said "P5-C16-DEVIATION-DISPOSITION-FIX", but the named details file is the CI
  capture recipe fix2 — this review covers the details file. (The C16 disposition memo + its
  CHANGES_REQUESTED review exist as separate artifacts.)
- §6.2's `check.py` is labelled "decision core" (3 argv) while §5.2 shows a 4-arg invocation — the
  abridgement is disclosed and the full file "writes the inventory/checks", so acceptable.
- §4.3's "errors == 0" predicate is not in the abridged validator (only tests/failures); presumably
  in the full file — same abridgement caveat.

*Read-only review: parity.yml, the docs page, both `/tmp/opencode/p5c13fix2` validators re-run,
budget re-derived, git history checked; no edits, no git mutations.*

# WORK — P5 C13 CI capture runbook, verify (session 24)

**Task:** read `plans/work-p5-c13-ci-capture-runbook-s24.md` (20,682 B, DRAFT) plus the acceptance fix2 and the workflow, and verify its read-only commands, budgets and artifact expectations; list drift.
**Mode:** READ-ONLY. No GitHub/API call, no CI dispatch, no credential use, no source/workflow/evidence edit, no Git mutation. This file is the only write.
**Date:** 2026-12-17T10:32Z · **Branch:** `phase5-parity` @ `0eb083c` (advances between agents) · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Verdict

**The runbook is substantially accurate; 5 drifts, none changing its safety posture.** Every reference to a document, line anchor and workflow fact that can be checked read-only reproduces, and the request-budget formula matches fix2 exactly. Drifts: one stale line-range citation, one line count that moved, one stale worktree-hash note, two terminological imprecisions and one unresolved (already flagged) budget ambiguity.

## 2. Document and line-reference checks

| Runbook claim | Check | Result |
|---|---|---|
| fix2 is 137 lines | `wc -l` = 137 | **confirmed** |
| fix (governing acceptance) is 378 lines, A1–A14 | `wc -l` = 378; A11/A13/A14 at `:335/:337/:338` | **confirmed** |
| recipe is 141 lines | `wc -l` = 141 | **confirmed** |
| review-c13 is CHANGES_REQUESTED | 13 lines, verdict line says so | **confirmed** |
| fix2-verify is 110 lines, textual only | `wc -l` = 110; "not yet fully unambiguous as an executable capture contract" at `:103` | **confirmed** |
| A11 budget text is `remaining >= 25 + N` and `>= 20` | fix `:335` | **confirmed** |
| A13 recheck and A14 verifier | fix `:337`, `:338` | **confirmed** |
| N = 34 + S + R with both checkpoints | fix2 §3.1 `:81-99` | **confirmed** (same table and bounds) |
| JUnit algorithm is testcase-based, wrapper totals excluded | fix2 `:101-128` | **confirmed** |

# Phase 6 Merge-Map Remediation Brief (Session 24, FIX4)

**Date:** 2026-12-17 ~08:00Z · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** READ-ONLY analysis. This document is a **remediation draft requiring review**; it is not an approved §5 to be applied verbatim.
**Purpose:** describe the exact edits required to resolve all BLOCKING and MEDIUM defects in `plans/phase6-docs-merge-map.md` identified in `plans/review-phase6-merge-map-fix3-s24.md`.

---

## 0. High-Level Resolution Strategy

The merge map `plans/phase6-docs-merge-map.md` remains in a **CHANGES_REQUESTED** state. To close this, a follow-up session with write-scope must apply the following structural changes:
1. **Settle the C5 path:** Pin the flat path `plans/archive/CONSOLIDATION-SUMMARY.md` as the authoritative target.
2. **Insert a static §5:** Replace all dynamic-generator references with an explicit per-file manifest and a complete link-rewrite table.
3. **Repair frozen checks:** Restore meaningful hashes for original frozen paths while adding a separate C5 append-only check.
4. **Align Ownership:** Reconcile chunk boundaries with the current execution plan (C6 read-only, C4 supersession, C7 full release scope).

---

## 1. Corrected §5 Content (The remediated section)

The following content must be appended to the merge map as the new **Section 5**.

### 5. Authoritative C3 live inventory and Disposition (2026-12-17)

#### 5.1 Disposition Manifest
Every file in the following list is a candidate for archival. They must be moved individually via `git mv plans/<name> plans/archive/` after supervisor sign-off. **No bulk scripts.**

| Path | Destination | Owner | Rationale | Approval |
|---|---|---|---|---|
| `action-items.md` | `plans/archive/action-items.md` | C3 | Candidate archival | Pending |
| `d-mac-doc-addendum.md` | `plans/archive/d-mac-doc-addendum.md` | C3 | Candidate archival | Pending |
| `e6-acceptance-checklist.md` | `plans/archive/e6-acceptance-checklist.md` | C3 | Candidate archival | Pending |
| `e6-completion-template.md` | `plans/archive/e6-completion-template.md` | C3 | Candidate archival | Pending |
| `e6-gate-contract-decision.md` | `plans/archive/e6-gate-contract-decision.md` | C3 | Candidate archival | Pending |
| `e6-locale-ruling-analysis.md` | `plans/archive/e6-locale-ruling-analysis.md` | C3 | Candidate archival | Pending |
| `e6-reviewer-a-protocol.md` | `plans/archive/e6-reviewer-a-protocol.md` | C3 | Candidate archival | Pending |
| `e6-staging-integrity.md` | `plans/archive/e6-staging-integrity.md` | C3 | Candidate archival | Pending |
| `e6-verify-a37.md` | `plans/archive/e6-verify-a37.md` | C3 | Candidate archival | Pending |
| `e6-verify-completion.md` | `plans/archive/e6-verify-completion.md` | C3 | Candidate archival | Pending |
| `e6-verify-mac.md` | `plans/archive/e6-verify-mac.md` | C3 | Candidate archival | Pending |
| `evidence-index.md` | `plans/archive/evidence-index.md` | C3 | Candidate archival | Pending |
| `flake-recall-test-analysis.md` | `plans/archive/flake-recall-test-analysis.md` | C3 | Candidate archival | Pending |
| `open-items-register.md` | `plans/archive/open-items-register.md` | C3 | Candidate archival | Pending |
| `phase-plan-evidence-audit.md` | `plans/archive/phase-plan-evidence-audit.md` | C3 | Candidate archival | Pending |
| `phase-plan-r2.md` | `plans/archive/phase-plan-r2.md` | C3 | Candidate archival | Pending |
| `phase-plan-r3.md` | `plans/archive/phase-plan-r3.md` | C3 | Candidate archival | Pending |
| `phase-plan-r4.md` | `plans/archive/phase-plan-r4.md` | C3 | Candidate archival | Pending |
| `phase0-risk-register.md` | `plans/archive/phase0-risk-register.md` | C3 | Candidate archival | Pending |
| `phase1-exit-audit-20261212.md` | `plans/archive/phase1-exit-audit-20261212.md` | C3 | Candidate archival | Pending |
| `phase1-gate-execution.md` | `plans/archive/phase1-gate-execution.md` | C3 | Candidate archival | Pending |
| `phase2-failure-inventory.md` | `plans/archive/phase2-failure-inventory.md` | C3 | Candidate archival | Pending |
| `phase2-python-ci.md` | `plans/archive/phase2-python-ci.md` | C3 | Candidate archival | Pending |
| `phase3-abi3-decision.md` | `plans/archive/phase3-abi3-decision.md` | C3 | Candidate archival | Pending |
| `phase3-build-config-audit.md` | `plans/archive/phase3-build-config-audit.md` | C3 | Candidate archival | Pending |
| `phase3-ci-matrix-analysis.md` | `plans/archive/phase3-ci-matrix-analysis.md` | C3 | Candidate archival | Pending |
| `phase3-consistency-check.md` | `plans/archive/phase3-consistency-check.md` | C3 | Candidate archival | Pending |
| `phase3-install-matrix-test-plan.md` | `plans/archive/phase3-install-matrix-test-plan.md` | C3 | Candidate archival | Pending |
| `phase3-linux-targets.md` | `plans/archive/phase3-linux-targets.md` | C3 | Candidate archival | Pending |
| `phase3-remote-runbook-agent37.md` | `plans/archive/phase3-remote-runbook-agent37.md` | C3 | Candidate archival | Pending |
| `phase3-remote-runbook-mac.md` | `plans/archive/phase3-remote-runbook-mac.md` | C3 | Candidate archival | Pending |
| `phase3-wheel-evidence-inventory.md` | `plans/archive/phase3-wheel-evidence-inventory.md` | C3 | Candidate archival | Pending |
| `phase3-wheel-matrix.md` | `plans/archive/phase3-wheel-matrix.md` | C3 | Candidate archival | Pending |
| `phase3-workflow-verification.md` | `plans/archive/phase3-workflow-verification.md` | C3 | Candidate archival | Pending |
| `phase4-bench-parity.md` | `plans/archive/phase4-bench-parity.md` | C3 | Candidate archival | Pending |
| `phase4-claims-audit.md` | `plans/archive/phase4-claims-audit.md` | C3 | Candidate archival | Pending |
| `phase4-claims-remediation.md` | `plans/archive/phase4-claims-remediation.md` | C3 | Candidate archival | Pending |
| `phase4-consistency-check.md` | `plans/archive/phase4-consistency-check.md` | C3 | Candidate archival | Pending |
| `phase4-exit-audit.md` | `plans/archive/phase4-exit-audit.md` | C3 | Candidate archival | Pending |
| `phase4-orchestration-cli-check.md` | `plans/archive/phase4-orchestration-cli-check.md` | C3 | Candidate archival | Pending |
| `phase4-orchestration-spec.md` | `plans/archive/phase4-orchestration-spec.md` | C3 | Candidate archival | Pending |
| `phase4-repeat-protocol.md` | `plans/archive/phase4-repeat-protocol.md` | C3 | Candidate archival | Pending |
| `phase4-requirements-map.md` | `plans/archive/phase4-requirements-map.md` | C3 | Candidate archival | Pending |
| `phase4-runbook-agent37.md` | `plans/archive/phase4-runbook-agent37.md` | C3 | Candidate archival | Pending |
| `phase4-runbook-mac.md` | `plans/archive/phase4-runbook-mac.md` | C3 | Candidate archival | Pending |
| `phase4-stats-spec.md` | `plans/archive/phase4-stats-spec.md` | C3 | Candidate archival | Pending |
| `phase4-verification-refresh-summary.md` | `plans/archive/phase4-verification-refresh-summary.md` | C3 | Candidate archival | Pending |
| `phase5-byte-parity-status.md` | `plans/archive/phase5-byte-parity-status.md` | C3 | Candidate archival | Pending |
| `phase5-c6-slow-path.md` | `plans/archive/phase5-c6-slow-path.md` | C3 | Candidate archival | Pending |
| `phase5-ci-capture-recipe-fix-s24.md` | `plans/archive/phase5-ci-capture-recipe-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase5-ci-capture-recipe.md` | `plans/archive/phase5-ci-capture-recipe.md` | C3 | Candidate archival | Pending |
| `phase5-ci-consistency-check.md` | `plans/archive/phase5-ci-consistency-check.md` | C3 | Candidate archival | Pending |
| `phase5-ci-cost-flake-analysis.md` | `plans/archive/phase5-ci-cost-flake-analysis.md` | C3 | Candidate archival | Pending |
| `phase5-ci-evidence-plan.md` | `plans/archive/phase5-ci-evidence-plan.md` | C3 | Candidate archival | Pending |
| `phase5-ci-workflow-audit.md` | `plans/archive/phase5-ci-workflow-audit.md` | C3 | Candidate archival | Pending |
| `phase5-dsp-test-inventory.md` | `plans/archive/phase5-dsp-test-inventory.md` | C3 | Candidate archival | Pending |
| `phase5-exception-ledger.md` | `plans/archive/phase5-exception-ledger.md` | C3 | Candidate archival | Pending |
| `phase5-exit-criteria.md` | `plans/archive/phase5-exit-criteria.md` | C3 | Candidate archival | Pending |
| `phase5-golden-consumer-map.md` | `plans/archive/phase5-golden-consumer-map.md` | C3 | Candidate archival | Pending |
| `phase5-harness-chunks.md` | `plans/archive/phase5-harness-chunks.md` | C3 | Candidate archival | Pending |
| `phase5-harness-verify.md` | `plans/archive/phase5-harness-verify.md` | C3 | Candidate archival | Pending |
| `phase5-index-task-report.md` | `plans/archive/phase5-index-task-report.md` | C3 | Candidate archival | Pending |
| `phase5-local-run-matrix.md` | `plans/archive/phase5-local-run-matrix.md` | C3 | Candidate archival | Pending |
| `phase5-locator-contract.md` | `plans/archive/phase5-locator-contract.md` | C3 | Candidate archival | Pending |
| `phase5-normalization-audit.md` | `plans/archive/phase5-normalization-audit.md` | C3 | Candidate archival | Pending |
| `phase5-parity-precheck.md` | `plans/archive/phase5-parity-precheck.md` | C3 | Candidate archival | Pending |
| `phase5-parity-test-matrix.md` | `plans/archive/phase5-parity-test-matrix.md` | C3 | Candidate archival | Pending |
| `phase5-parity.md` | `plans/archive/phase5-parity.md` | C3 | Candidate archival | Pending |
| `phase5-red-inventory.md` | `plans/archive/phase5-red-inventory.md` | C3 | Candidate archival | Pending |
| `phase5-rust-coverage-gaps.md` | `plans/archive/phase5-rust-coverage-gaps.md` | C3 | Candidate archival | Pending |
| `phase5-rust-parity-plan.md` | `plans/archive/phase5-rust-parity-plan.md` | C3 | Candidate archival | Pending |
| `phase5-signal-golden-contract.md` | `plans/archive/phase5-signal-golden-contract.md` | C3 | Candidate archival | Pending |
| `phase5-test-mapping.md` | `plans/archive/phase5-test-mapping.md` | C3 | Candidate archival | Pending |
| `phase5-verify-script-map.md` | `plans/archive/phase5-verify-script-map.md` | C3 | Candidate archival | Pending |
| `phase5-zlib-evidence.md` | `plans/archive/phase5-zlib-evidence.md` | C3 | Candidate archival | Pending |
| `phase6-archive-summary-prep-s23.md` | `plans/archive/phase6-archive-summary-prep-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c1-execution-checklist-s24.md` | `plans/archive/phase6-c1-execution-checklist-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c1-prep-s23.md` | `plans/archive/phase6-c1-prep-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c2-disposition-analysis-fix-s24.md` | `plans/archive/phase6-c2-disposition-analysis-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c2-disposition-analysis-fix2-s24.md` | `plans/archive/phase6-c2-disposition-analysis-fix2-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c2-disposition-analysis-s23.md` | `plans/archive/phase6-c2-disposition-analysis-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c2-gemini-ref-audit-s23.md` | `plans/archive/phase6-c2-gemini-ref-audit-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c2-mem-dio-issues-ref-audit-s23.md` | `plans/archive/phase6-c2-mem-dio-issues-ref-audit-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c2-q1-gemini-options-s24.md` | `plans/archive/phase6-c2-q1-gemini-options-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c2-q2-memdio-issues-options-s24.md` | `plans/archive/phase6-c2-q2-memdio-issues-options-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c2-q5-perf-table-options-fix-s24.md` | `plans/archive/phase6-c2-q5-perf-table-options-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c2-q5-perf-table-options-s24.md` | `plans/archive/phase6-c2-q5-perf-table-options-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c2-vote-prep-fix-s24.md` | `plans/archive/phase6-c2-vote-prep-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c2-vote-prep-s23-detail.md` | `plans/archive/phase6-c2-vote-prep-s23-detail.md` | C3 | Candidate archival | Pending |
| `phase6-c2-vote-prep-s23.md` | `plans/archive/phase6-c2-vote-prep-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c3-execution-checklist-s24.md` | `plans/archive/phase6-c3-execution-checklist-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c3-live-inventory-fix-s24.md` | `plans/archive/phase6-c3-live-inventory-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c3-live-inventory-s23.md` | `plans/archive/phase6-c3-live-inventory-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c3-prep-fix-s24.md` | `plans/archive/phase6-c3-prep-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c4-d5-live-map-s23.md` | `plans/archive/phase6-c4-d5-live-map-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c4-execution-checklist-s24.md` | `plans/archive/phase6-c4-execution-checklist-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c4-prep-s23.md` | `plans/archive/phase6-c4-prep-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c5-execution-checklist-fix-s24.md` | `plans/archive/phase6-c5-execution-checklist-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c5-execution-checklist-s24.md` | `plans/archive/phase6-c5-execution-checklist-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c5-prep-s23.md` | `plans/archive/phase6-c5-prep-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c6-checker-fix-prep-s23.md` | `plans/archive/phase6-c6-checker-fix-prep-s23.md` | C3 | Candidate archival | Pending |
| `phase6-c6-execution-checklist-fix-s24.md` | `plans/archive/phase6-c6-execution-checklist-fix-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c6-execution-checklist-s24.md` | `plans/archive/phase6-c6-execution-checklist-s24.md` | C3 | Candidate archival | Pending |
| `phase6-c7-deferred-plan-s24.md` | `plans/archive/phase6-c7-deferred-plan-s24.md` | C3 | Candidate archival | Pending |
| `phase6-chunk-precheck.md` | `plans/archive/phase6-chunk-precheck.md` | C3 | Candidate archival | Pending |
| `phase6-consolidation-dryrun.md` | `plans/archive/phase6-consolidation-dryrun.md` | C3 | Candidate archival | Pending |
| `phase6-docs-merge-map.md` | `plans/archive/phase6-docs-merge-map.md` | C3 | Candidate archival | Pending |
| `phase6-f3-claims-hygiene.md` | `plans/archive/phase6-f3-claims-hygiene.md` | C3 | Candidate archival | Pending |
| `phase6-link-baseline-s23.md` | `plans/archive/phase6-link-baseline-s23.md` | C3 | Candidate archival | Pending |
| `phase6-link-checker-audit-s23.md` | `plans/archive/phase6-link-checker-audit-s23.md` | C3 | Candidate archival | Pending |
| `phase6-link-fix-plan-s23.md` | `plans/archive/phase6-link-fix-plan-s23.md` | C3 | Candidate archival | Pending |
| `phase6-release-checklist.md` | `plans/archive/phase6-release-checklist.md` | C3 | Candidate archival | Pending |
| `phase6-stale-claims-20261212.md` | `plans/archive/phase6-stale-claims-20261212.md` | C3 | Candidate archival | Pending |
| `phase6-user-gated-items.md` | `plans/archive/phase6-user-gated-items.md` | C3 | Candidate archival | Pending |
| `phase9-wheel-staging.md` | `plans/archive/phase9-wheel-staging.md` | C3 | Candidate archival | Pending |
| `release-cut-workflow.md` | `plans/archive/release-cut-workflow.md` | C3 | Candidate archival | Pending |
| `review-a37-provenance-check.md` | `plans/archive/review-a37-provenance-check.md` | C3 | Candidate archival | Pending |
| `review-d13-lazy-imports-20261212 2.md` | `plans/archive/review-d13-lazy-imports-20261212 2.md` | C3 | Candidate archival | Pending |
| `review-d13-lazy-imports-20261212.md` | `plans/archive/review-d13-lazy-imports-20261212.md` | C3 | Candidate archival | Pending |
| `review-e6-runbook.md` | `plans/archive/review-e6-runbook.md` | C3 | Candidate archival | Pending |
| `review-exit-audit-promotion-mac2-20261212.md` | `plans/archive/review-exit-audit-promotion-mac2-20261212.md` | C3 | Candidate archival | Pending |
| `review-exit-audit-r5-20261212.md` | `plans/archive/review-exit-audit-r5-20261212.md` | C3 | Candidate archival | Pending |
| `review-exitcode-table-45f533b9-20261212.md` | `plans/archive/review-exitcode-table-45f533b9-20261212.md` | C3 | Candidate archival | Pending |
| `review-final-evidence-20261212.md` | `plans/archive/review-final-evidence-20261212.md` | C3 | Candidate archival | Pending |
| `review-golden-crossplatform-analysis.md` | `plans/archive/review-golden-crossplatform-analysis.md` | C3 | Candidate archival | Pending |
| `review-mac-cleanup-contract-20261212.md` | `plans/archive/review-mac-cleanup-contract-20261212.md` | C3 | Candidate archival | Pending |
| `review-p5-c1-c2-rerun-fix-s24.md` | `plans/archive/review-p5-c1-c2-rerun-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c1-c2-rerun-s23.md` | `plans/archive/review-p5-c1-c2-rerun-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c10-c11-c15-verify-fix-s24.md` | `plans/archive/review-p5-c10-c11-c15-verify-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c10-c11-c15-verify-s23.md` | `plans/archive/review-p5-c10-c11-c15-verify-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c12-finish-fix-s24.md` | `plans/archive/review-p5-c12-finish-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c12-finish-s24.md` | `plans/archive/review-p5-c12-finish-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c13-script-draft-fix-s23.md` | `plans/archive/review-p5-c13-script-draft-fix-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c13-script-draft-s23.md` | `plans/archive/review-p5-c13-script-draft-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c13-status-s24.md` | `plans/archive/review-p5-c13-status-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c14-command-check-s24.md` | `plans/archive/review-p5-c14-command-check-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c14-command-repro-s23.md` | `plans/archive/review-p5-c14-command-repro-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c14-repro-fix2-s24.md` | `plans/archive/review-p5-c14-repro-fix2-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c2-ci-cells-plan-s24.md` | `plans/archive/review-p5-c2-ci-cells-plan-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c2-snapshot-evidence-s24.md` | `plans/archive/review-p5-c2-snapshot-evidence-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c3-rerun-s23.md` | `plans/archive/review-p5-c3-rerun-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c3-snapshot-evidence-s24.md` | `plans/archive/review-p5-c3-snapshot-evidence-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c4-c7-mapping-s23.md` | `plans/archive/review-p5-c4-c7-mapping-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c4-evidence-s24.md` | `plans/archive/review-p5-c4-evidence-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c5-evidence-s24.md` | `plans/archive/review-p5-c5-evidence-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c6-evidence-s24.md` | `plans/archive/review-p5-c6-evidence-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c7-mapping-verify-s23.md` | `plans/archive/review-p5-c7-mapping-verify-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c8-ready-check-fix-s23.md` | `plans/archive/review-p5-c8-ready-check-fix-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c8-ready-check-fix2-s24.md` | `plans/archive/review-p5-c8-ready-check-fix2-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c8-ready-check-fix3-s24.md` | `plans/archive/review-p5-c8-ready-check-fix3-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-c8-ready-check-s23.md` | `plans/archive/review-p5-c8-ready-check-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c8-rerun-s23.md` | `plans/archive/review-p5-c8-rerun-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-c9101115-audit-s23.md` | `plans/archive/review-p5-c9101115-audit-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-ci-workflow-fix-s23.md` | `plans/archive/review-p5-ci-workflow-fix-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-commit-staging-plan-s24.md` | `plans/archive/review-p5-commit-staging-plan-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-deferrals-note-s24.md` | `plans/archive/review-p5-deferrals-note-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-evidence-c123-s23.md` | `plans/archive/review-p5-evidence-c123-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-evidence-header-audit-fix-s24.md` | `plans/archive/review-p5-evidence-header-audit-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-evidence-header-audit-s24.md` | `plans/archive/review-p5-evidence-header-audit-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-full-validation-rerun-s23.md` | `plans/archive/review-p5-full-validation-rerun-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-loader-native-test-s23.md` | `plans/archive/review-p5-loader-native-test-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-rerun-checklist-fix-s24.md` | `plans/archive/review-p5-rerun-checklist-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-rerun-checklist-s23.md` | `plans/archive/review-p5-rerun-checklist-s23.md` | C3 | Candidate archival | Pending |
| `review-p5-tool-versions-audit-s24.md` | `plans/archive/review-p5-tool-versions-audit-s24.md` | C3 | Candidate archival | Pending |
| `review-p5-untracked-classification-s23.md` | `plans/archive/review-p5-untracked-classification-s23.md` | C3 | Candidate archival | Pending |
| `review-p6-c1-execution-checklist-s24.md` | `plans/archive/review-p6-c1-execution-checklist-s24.md` | C3 | Candidate archival | Pending |
| `review-p6-c2-q5-perf-table-fix-s24.md` | `plans/archive/review-p6-c2-q5-perf-table-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-p6-c3-recount-s24.md` | `plans/archive/review-p6-c3-recount-s24.md` | C3 | Candidate archival | Pending |
| `review-p6-link-baseline-recheck-s24.md` | `plans/archive/review-p6-link-baseline-recheck-s24.md` | C3 | Candidate archival | Pending |
| `review-phase-plan-evidence.md` | `plans/archive/review-phase-plan-evidence.md` | C3 | Candidate archival | Pending |
| `review-phase-plan-r2-detailed.md` | `plans/archive/review-phase-plan-r2-detailed.md` | C3 | Candidate archival | Pending |
| `review-phase-plan-r2.md` | `plans/archive/review-phase-plan-r2.md` | C3 | Candidate archival | Pending |
| `review-phase-plan-r4-staleness-20261212.md` | `plans/archive/review-phase-plan-r4-staleness-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase1-gate-execution-20261212.md` | `plans/archive/review-phase1-gate-execution-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase2-ci-fix-20261212 2.md` | `plans/archive/review-phase2-ci-fix-20261212 2.md` | C3 | Candidate archival | Pending |
| `review-phase2-ci-fix-20261212.md` | `plans/archive/review-phase2-ci-fix-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase2-python-ci-20261212.md` | `plans/archive/review-phase2-python-ci-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-abi3-buildconfig-20261212.md` | `plans/archive/review-phase3-abi3-buildconfig-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-abi3-r2-20261212.md` | `plans/archive/review-phase3-abi3-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-abi3-r3-20261212.md` | `plans/archive/review-phase3-abi3-r3-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-build-config-20261212.md` | `plans/archive/review-phase3-build-config-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-build-config-r2-20261212.md` | `plans/archive/review-phase3-build-config-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-ci-matrix-analysis-20261212.md` | `plans/archive/review-phase3-ci-matrix-analysis-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-linux-workflow-20261212.md` | `plans/archive/review-phase3-linux-workflow-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-linux-workflow-r2-20261212.md` | `plans/archive/review-phase3-linux-workflow-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-runbook-mac-20261212.md` | `plans/archive/review-phase3-runbook-mac-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-runbook-mac-r2-20261212.md` | `plans/archive/review-phase3-runbook-mac-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-rust-matrix-fix-20261212.md` | `plans/archive/review-phase3-rust-matrix-fix-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase3-wheel-matrix-20261212.md` | `plans/archive/review-phase3-wheel-matrix-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-a37-results-20261212.md` | `plans/archive/review-phase4-a37-results-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-a37-runner-20261212.md` | `plans/archive/review-phase4-a37-runner-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-a37-runner-r2-20261212.md` | `plans/archive/review-phase4-a37-runner-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-claims-tool-20261212.md` | `plans/archive/review-phase4-claims-tool-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-claims-tool-r2-20261212.md` | `plans/archive/review-phase4-claims-tool-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-compose-parity-20261212.md` | `plans/archive/review-phase4-compose-parity-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-compose-parity-r2-20261212.md` | `plans/archive/review-phase4-compose-parity-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-compose-parity-r3-20261212.md` | `plans/archive/review-phase4-compose-parity-r3-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-compose-parity-r4-20261212.md` | `plans/archive/review-phase4-compose-parity-r4-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-composed2-20261212.md` | `plans/archive/review-phase4-composed2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-exit-audit-20261212.md` | `plans/archive/review-phase4-exit-audit-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-exit-audit-r6-20261212.md` | `plans/archive/review-phase4-exit-audit-r6-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-mac-results-20261212.md` | `plans/archive/review-phase4-mac-results-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-mac-run-20261212.md` | `plans/archive/review-phase4-mac-run-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-mac-runner-r2-20261212.md` | `plans/archive/review-phase4-mac-runner-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-mac-runner-r2b-20261212.md` | `plans/archive/review-phase4-mac-runner-r2b-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-manifest-tooling-20261212.md` | `plans/archive/review-phase4-manifest-tooling-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-manifest-tooling-r2-20261212.md` | `plans/archive/review-phase4-manifest-tooling-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-promotion-commands-902911fe-20261212.md` | `plans/archive/review-phase4-promotion-commands-902911fe-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-promotion-commands-902911fe-r2-20261212.md` | `plans/archive/review-phase4-promotion-commands-902911fe-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-protocol-conformance-20261212b.md` | `plans/archive/review-phase4-protocol-conformance-20261212b.md` | C3 | Candidate archival | Pending |
| `review-phase4-requirements-map-20261212.md` | `plans/archive/review-phase4-requirements-map-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-run_repeats-20261212.md` | `plans/archive/review-phase4-run_repeats-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-run_repeats-r2-20261212.md` | `plans/archive/review-phase4-run_repeats-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-run_repeats-r3-20261212.md` | `plans/archive/review-phase4-run_repeats-r3-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-run_repeats-r4-20261212.md` | `plans/archive/review-phase4-run_repeats-r4-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-runner-fix-20261212.md` | `plans/archive/review-phase4-runner-fix-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-stats-spec-20261212.md` | `plans/archive/review-phase4-stats-spec-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-stats-spec-r2-20261212.md` | `plans/archive/review-phase4-stats-spec-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase4-stats-spec-r3-20261212.md` | `plans/archive/review-phase4-stats-spec-r3-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase5-ci-audit-correction-s23.md` | `plans/archive/review-phase5-ci-audit-correction-s23.md` | C3 | Candidate archival | Pending |
| `review-phase5-ci-capture-recipe-s24.md` | `plans/archive/review-phase5-ci-capture-recipe-s24.md` | C3 | Candidate archival | Pending |
| `review-phase5-ci-capture-recipe-session21.md` | `plans/archive/review-phase5-ci-capture-recipe-session21.md` | C3 | Candidate archival | Pending |
| `review-phase5-ci-workflow-s23.md` | `plans/archive/review-phase5-ci-workflow-s23.md` | C3 | Candidate archival | Pending |
| `review-phase5-determinism-tests.md` | `plans/archive/review-phase5-determinism-tests.md` | C3 | Candidate archival | Pending |
| `review-phase5-exit-claims-audit-252f3df8-session21.md` | `plans/archive/review-phase5-exit-claims-audit-252f3df8-session21.md` | C3 | Candidate archival | Pending |
| `review-phase5-exit-criteria.md` | `plans/archive/review-phase5-exit-criteria.md` | C3 | Candidate archival | Pending |
| `review-phase5-final-r2.md` | `plans/archive/review-phase5-final-r2.md` | C3 | Candidate archival | Pending |
| `review-phase5-final-r3.md` | `plans/archive/review-phase5-final-r3.md` | C3 | Candidate archival | Pending |
| `review-phase5-final.md` | `plans/archive/review-phase5-final.md` | C3 | Candidate archival | Pending |
| `review-phase5-gate-fix4.md` | `plans/archive/review-phase5-gate-fix4.md` | C3 | Candidate archival | Pending |
| `review-phase5-golden-ruff-fix-s23.md` | `plans/archive/review-phase5-golden-ruff-fix-s23.md` | C3 | Candidate archival | Pending |
| `review-phase5-h1a-ext-generator.md` | `plans/archive/review-phase5-h1a-ext-generator.md` | C3 | Candidate archival | Pending |
| `review-phase5-h1a-fix-generator.md` | `plans/archive/review-phase5-h1a-fix-generator.md` | C3 | Candidate archival | Pending |
| `review-phase5-h1a-generator.md` | `plans/archive/review-phase5-h1a-generator.md` | C3 | Candidate archival | Pending |
| `review-phase5-h2-debug.md` | `plans/archive/review-phase5-h2-debug.md` | C3 | Candidate archival | Pending |
| `review-phase5-h2-source-fix.md` | `plans/archive/review-phase5-h2-source-fix.md` | C3 | Candidate archival | Pending |
| `review-phase5-h3a-byte-parity.md` | `plans/archive/review-phase5-h3a-byte-parity.md` | C3 | Candidate archival | Pending |
| `review-phase5-harness-chunks-20261212.md` | `plans/archive/review-phase5-harness-chunks-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase5-harness-chunks-r2-20261212.md` | `plans/archive/review-phase5-harness-chunks-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase5-harness-chunks-session21.md` | `plans/archive/review-phase5-harness-chunks-session21.md` | C3 | Candidate archival | Pending |
| `review-phase5-harness-citations.md` | `plans/archive/review-phase5-harness-citations.md` | C3 | Candidate archival | Pending |
| `review-phase5-loader-tests.md` | `plans/archive/review-phase5-loader-tests.md` | C3 | Candidate archival | Pending |
| `review-phase5-normalization-trio.md` | `plans/archive/review-phase5-normalization-trio.md` | C3 | Candidate archival | Pending |
| `review-phase5-parity-doc-locator.md` | `plans/archive/review-phase5-parity-doc-locator.md` | C3 | Candidate archival | Pending |
| `review-phase5-parity-precheck-20261212.md` | `plans/archive/review-phase5-parity-precheck-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase5-parity-precheck-r2-20261212.md` | `plans/archive/review-phase5-parity-precheck-r2-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase5-parity-preflight-20261212.md` | `plans/archive/review-phase5-parity-preflight-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase5-parity-workflow.md` | `plans/archive/review-phase5-parity-workflow.md` | C3 | Candidate archival | Pending |
| `review-phase5-rust-parity-plan-20261212.md` | `plans/archive/review-phase5-rust-parity-plan-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase5-schema-consistency.md` | `plans/archive/review-phase5-schema-consistency.md` | C3 | Candidate archival | Pending |
| `review-phase5-test-mapping-session21.md` | `plans/archive/review-phase5-test-mapping-session21.md` | C3 | Candidate archival | Pending |
| `review-phase5-verify-scope-session21.md` | `plans/archive/review-phase5-verify-scope-session21.md` | C3 | Candidate archival | Pending |
| `review-phase5-wording-s23.md` | `plans/archive/review-phase5-wording-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-archive-summary-prep-s23.md` | `plans/archive/review-phase6-archive-summary-prep-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c1-prep-s23.md` | `plans/archive/review-phase6-c1-prep-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c1-readme-ref-inventory-s24.md` | `plans/archive/review-phase6-c1-readme-ref-inventory-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c2-disposition-analysis-fix-s24.md` | `plans/archive/review-phase6-c2-disposition-analysis-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c2-disposition-analysis-s23.md` | `plans/archive/review-phase6-c2-disposition-analysis-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c2-live-check-s23.md` | `plans/archive/review-phase6-c2-live-check-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c2-q5-perf-table-options-s24.md` | `plans/archive/review-phase6-c2-q5-perf-table-options-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c2-vote-prep-s23.md` | `plans/archive/review-phase6-c2-vote-prep-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c3-live-inventory-s23.md` | `plans/archive/review-phase6-c3-live-inventory-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c3-prep-s23.md` | `plans/archive/review-phase6-c3-prep-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c4-d5-live-occurrence-map-s23.md` | `plans/archive/review-phase6-c4-d5-live-occurrence-map-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c4-prep-fix-s23.md` | `plans/archive/review-phase6-c4-prep-fix-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c4-prep-s23.md` | `plans/archive/review-phase6-c4-prep-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c5-contingency-audit-fix2-s24.md` | `plans/archive/review-phase6-c5-contingency-audit-fix2-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c5-contingency-audit-s24.md` | `plans/archive/review-phase6-c5-contingency-audit-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c5-execution-checklist-fix-s24.md` | `plans/archive/review-phase6-c5-execution-checklist-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c5-execution-checklist-s24-findings.md` | `plans/archive/review-phase6-c5-execution-checklist-s24-findings.md` | C3 | Candidate archival | Pending |
| `review-phase6-c5-prep-fix-s24.md` | `plans/archive/review-phase6-c5-prep-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c5-prep-s23.md` | `plans/archive/review-phase6-c5-prep-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c6-checker-fix-prep-s23.md` | `plans/archive/review-phase6-c6-checker-fix-prep-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-c6-execution-checklist-s24.md` | `plans/archive/review-phase6-c6-execution-checklist-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c6-test-matrix-s24.md` | `plans/archive/review-phase6-c6-test-matrix-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-c7-deferred-plan-s24.md` | `plans/archive/review-phase6-c7-deferred-plan-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-chunk-precheck-20261212.md` | `plans/archive/review-phase6-chunk-precheck-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase6-consolidation-20261212.md` | `plans/archive/review-phase6-consolidation-20261212.md` | C3 | Candidate archival | Pending |
| `review-phase6-execution-plan-s23.md` | `plans/archive/review-phase6-execution-plan-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-execution-sequence-s24.md` | `plans/archive/review-phase6-execution-sequence-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-link-baseline-fix-s23.md` | `plans/archive/review-phase6-link-baseline-fix-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-link-baseline-fix2-s23.md` | `plans/archive/review-phase6-link-baseline-fix2-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-link-baseline-s23.md` | `plans/archive/review-phase6-link-baseline-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-link-checker-audit-fix-s23.md` | `plans/archive/review-phase6-link-checker-audit-fix-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-link-checker-audit-fix2-s23.md` | `plans/archive/review-phase6-link-checker-audit-fix2-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-link-checker-audit-s23.md` | `plans/archive/review-phase6-link-checker-audit-s23.md` | C3 | Candidate archival | Pending |
| `review-phase6-merge-map-fix-s24.md` | `plans/archive/review-phase6-merge-map-fix-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-merge-map-fix2-s24.md` | `plans/archive/review-phase6-merge-map-fix2-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-merge-map-fix3-s24.md` | `plans/archive/review-phase6-merge-map-fix3-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-merge-map-fix4-s24.md` | `plans/archive/review-phase6-merge-map-fix4-s24.md` | C3 | Candidate archival | Pending |
| `review-phase6-readiness-s23.md` | `plans/archive/review-phase6-readiness-s23.md` | C3 | Candidate archival | Pending |
| `review-r10-fixes.md` | `plans/archive/review-r10-fixes.md` | C3 | Candidate archival | Pending |
| `review-r11-phase-plan-r3.md` | `plans/archive/review-r11-phase-plan-r3.md` | C3 | Candidate archival | Pending |
| `review-r12-phase-plan-r4.md` | `plans/archive/review-r12-phase-plan-r4.md` | C3 | Candidate archival | Pending |
| `review-r13a-e6-runbook-final.md` | `plans/archive/review-r13a-e6-runbook-final.md` | C3 | Candidate archival | Pending |
| `review-r13b-e6-runbook-final.md` | `plans/archive/review-r13b-e6-runbook-final.md` | C3 | Candidate archival | Pending |
| `review-r5-state-docs-verify.md` | `plans/archive/review-r5-state-docs-verify.md` | C3 | Candidate archival | Pending |
| `review-r6-e6-runbook-baseline.md` | `plans/archive/review-r6-e6-runbook-baseline.md` | C3 | Candidate archival | Pending |
| `review-r7-phase-plan.md` | `plans/archive/review-r7-phase-plan.md` | C3 | Candidate archival | Pending |
| `review-r8-evidence-index.md` | `plans/archive/review-r8-evidence-index.md` | C3 | Candidate archival | Pending |
| `review-r9-phase-plan-r2.md` | `plans/archive/review-r9-phase-plan-r2.md` | C3 | Candidate archival | Pending |
| `review-recall-silent-failure-20261212.md` | `plans/archive/review-recall-silent-failure-20261212.md` | C3 | Candidate archival | Pending |
| `review-runner-refusal-tests-20261212.md` | `plans/archive/review-runner-refusal-tests-20261212.md` | C3 | Candidate archival | Pending |
| `review-state-docs.md` | `plans/archive/review-state-docs.md` | C3 | Candidate archival | Pending |
| `review-verification-d-c.md` | `plans/archive/review-verification-d-c.md` | C3 | Candidate archival | Pending |
| `state-docs-fixes.md` | `plans/archive/state-docs-fixes.md` | C3 | Candidate archival | Pending |
| `untracked-inventory.md` | `plans/archive/untracked-inventory.md` | C3 | Candidate archival | Pending |
| `work-c12-audit.md` | `plans/archive/work-c12-audit.md` | C3 | Candidate archival | Pending |
| `work-golden-crossplatform-analysis.md` | `plans/archive/work-golden-crossplatform-analysis.md` | C3 | Candidate archival | Pending |
| `work-golden-drift-fix.md` | `plans/archive/work-golden-drift-fix.md` | C3 | Candidate archival | Pending |
| `work-link-check-session21.md` | `plans/archive/work-link-check-session21.md` | C3 | Candidate archival | Pending |
| `work-p5-c1-c2-rerun-fix-s24.md` | `plans/archive/work-p5-c1-c2-rerun-fix-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c1-c2-rerun-s23.md` | `plans/archive/work-p5-c1-c2-rerun-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c1-snapshot-evidence-s24.md` | `plans/archive/work-p5-c1-snapshot-evidence-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c10-c11-c15-verify-fix-s24.md` | `plans/archive/work-p5-c10-c11-c15-verify-fix-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c10-c11-c15-verify-s23.md` | `plans/archive/work-p5-c10-c11-c15-verify-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c12-advisory-disposition-s23.md` | `plans/archive/work-p5-c12-advisory-disposition-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c12-evidence-review-s23.md` | `plans/archive/work-p5-c12-evidence-review-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c12-finish-s24.md` | `plans/archive/work-p5-c12-finish-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c12-loop-final-s23.md` | `plans/archive/work-p5-c12-loop-final-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c12-source-s23.md` | `plans/archive/work-p5-c12-source-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c12-tools-s23.md` | `plans/archive/work-p5-c12-tools-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c13-access-s23.md` | `plans/archive/work-p5-c13-access-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c13-prep-s23.md` | `plans/archive/work-p5-c13-prep-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c13-script-draft-fix-s23.md` | `plans/archive/work-p5-c13-script-draft-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c13-script-draft-s23.md` | `plans/archive/work-p5-c13-script-draft-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c13-script-ready-check-s23.md` | `plans/archive/work-p5-c13-script-ready-check-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c13-status-s24.md` | `plans/archive/work-p5-c13-status-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c14-acceptance-note-s23.md` | `plans/archive/work-p5-c14-acceptance-note-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c14-command-check-s23.md` | `plans/archive/work-p5-c14-command-check-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c14-repro-fix-s23.md` | `plans/archive/work-p5-c14-repro-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c14-repro-fix2-s24.md` | `plans/archive/work-p5-c14-repro-fix2-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c14-revalidate-s23.md` | `plans/archive/work-p5-c14-revalidate-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c14-s23.md` | `plans/archive/work-p5-c14-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c2-ci-cells-plan-s24.md` | `plans/archive/work-p5-c2-ci-cells-plan-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c2-snapshot-evidence-s24.md` | `plans/archive/work-p5-c2-snapshot-evidence-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c3-rerun-s23.md` | `plans/archive/work-p5-c3-rerun-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c3-snapshot-evidence-s24.md` | `plans/archive/work-p5-c3-snapshot-evidence-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c3-snapshot-rebuild-s24.md` | `plans/archive/work-p5-c3-snapshot-rebuild-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c4-c7-mapping-s23.md` | `plans/archive/work-p5-c4-c7-mapping-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c4-evidence-audit-s23.md` | `plans/archive/work-p5-c4-evidence-audit-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c4-evidence-s24.md` | `plans/archive/work-p5-c4-evidence-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c5-evidence-s24.md` | `plans/archive/work-p5-c5-evidence-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c6-evidence-s24.md` | `plans/archive/work-p5-c6-evidence-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c7-evidence-s24.md` | `plans/archive/work-p5-c7-evidence-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c7-mapping-verify-s23.md` | `plans/archive/work-p5-c7-mapping-verify-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c8-ready-check-fix-s23.md` | `plans/archive/work-p5-c8-ready-check-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c8-ready-check-fix2-s24.md` | `plans/archive/work-p5-c8-ready-check-fix2-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c8-ready-check-fix3-s24.md` | `plans/archive/work-p5-c8-ready-check-fix3-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c8-ready-check-s23.md` | `plans/archive/work-p5-c8-ready-check-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c8-rerun-s23.md` | `plans/archive/work-p5-c8-rerun-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c8-s23.md` | `plans/archive/work-p5-c8-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-c9-c10-c11-recheck-s24.md` | `plans/archive/work-p5-c9-c10-c11-recheck-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-c9101115-audit-s23.md` | `plans/archive/work-p5-c9101115-audit-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-ci-audit-correction-s23.md` | `plans/archive/work-p5-ci-audit-correction-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-ci-capture-recipe-audit-s24.md` | `plans/archive/work-p5-ci-capture-recipe-audit-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-ci-workflow-local-verification-s24.md` | `plans/archive/work-p5-ci-workflow-local-verification-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-ci-workflow-yaml-fix-s24.md` | `plans/archive/work-p5-ci-workflow-yaml-fix-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-commit-plan-s23.md` | `plans/archive/work-p5-commit-plan-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-commit-staging-plan-fix-s24.md` | `plans/archive/work-p5-commit-staging-plan-fix-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-commit-staging-plan-s24.md` | `plans/archive/work-p5-commit-staging-plan-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-deferrals-note-s24.md` | `plans/archive/work-p5-deferrals-note-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-c123-rerun-recipe-s24.md` | `plans/archive/work-p5-evidence-c123-rerun-recipe-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-c123-s23.md` | `plans/archive/work-p5-evidence-c123-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-c7891015-s23.md` | `plans/archive/work-p5-evidence-c7891015-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-commit-manifest-s23.md` | `plans/archive/work-p5-evidence-commit-manifest-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-freshness-s23.md` | `plans/archive/work-p5-evidence-freshness-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-header-audit-fix-s24.md` | `plans/archive/work-p5-evidence-header-audit-fix-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-header-audit-s24.md` | `plans/archive/work-p5-evidence-header-audit-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-evidence-presence-s23.md` | `plans/archive/work-p5-evidence-presence-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-full-tests-s23.md` | `plans/archive/work-p5-full-tests-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-full-validation-rerun-s23.md` | `plans/archive/work-p5-full-validation-rerun-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-golden-crosscheck-s23.md` | `plans/archive/work-p5-golden-crosscheck-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-golden-reapply-s23.md` | `plans/archive/work-p5-golden-reapply-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-index-audit-s24.md` | `plans/archive/work-p5-index-audit-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-index-sync-current-s23.md` | `plans/archive/work-p5-index-sync-current-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-index-sync-s23.md` | `plans/archive/work-p5-index-sync-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-loader-native-test-s23.md` | `plans/archive/work-p5-loader-native-test-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-native-locator-s23.md` | `plans/archive/work-p5-native-locator-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-parity-collect-s24.md` | `plans/archive/work-p5-parity-collect-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-parity-wording-check-s24.md` | `plans/archive/work-p5-parity-wording-check-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-parity-workflow-s23.md` | `plans/archive/work-p5-parity-workflow-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-rerun-checklist-fix-s23.md` | `plans/archive/work-p5-rerun-checklist-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-rerun-checklist-fix2-s24.md` | `plans/archive/work-p5-rerun-checklist-fix2-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-rerun-checklist-s23.md` | `plans/archive/work-p5-rerun-checklist-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-ruff-reapply-s23.md` | `plans/archive/work-p5-ruff-reapply-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-rust-warnings-reapply-s23.md` | `plans/archive/work-p5-rust-warnings-reapply-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-source-snapshot-manifest-s23.md` | `plans/archive/work-p5-source-snapshot-manifest-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-stable-snapshot-s24.md` | `plans/archive/work-p5-stable-snapshot-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-test-mapping-s23.md` | `plans/archive/work-p5-test-mapping-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-tool-versions-audit-s24.md` | `plans/archive/work-p5-tool-versions-audit-s24.md` | C3 | Candidate archival | Pending |
| `work-p5-untracked-classification-s23.md` | `plans/archive/work-p5-untracked-classification-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-verify-script-s23.md` | `plans/archive/work-p5-verify-script-s23.md` | C3 | Candidate archival | Pending |
| `work-p5-wording-audit-s23.md` | `plans/archive/work-p5-wording-audit-s23.md` | C3 | Candidate archival | Pending |
| `work-p6-c3-recount-s24.md` | `plans/archive/work-p6-c3-recount-s24.md` | C3 | Candidate archival | Pending |
| `work-p6-c4-d5-line-recheck-s24.md` | `plans/archive/work-p6-c4-d5-line-recheck-s24.md` | C3 | Candidate archival | Pending |
| `work-p6-link-baseline-recheck-s24.md` | `plans/archive/work-p6-link-baseline-recheck-s24.md` | C3 | Candidate archival | Pending |
| `work-phase6-c1-readme-ref-inventory-fix-s24.md` | `plans/archive/work-phase6-c1-readme-ref-inventory-fix-s24.md` | C3 | Candidate archival | Pending |
| `work-phase6-c1-readme-ref-inventory-s23.md` | `plans/archive/work-phase6-c1-readme-ref-inventory-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-c2-live-check-s23.md` | `plans/archive/work-phase6-c2-live-check-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-c4-addendum-draft-s23.md` | `plans/archive/work-phase6-c4-addendum-draft-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-c4-d5-map-fix-s23.md` | `plans/archive/work-phase6-c4-d5-map-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-c4-prep-fix-s23.md` | `plans/archive/work-phase6-c4-prep-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-c5-contingency-audit-fix2-s24.md` | `plans/archive/work-phase6-c5-contingency-audit-fix2-s24.md` | C3 | Candidate archival | Pending |
| `work-phase6-c5-contingency-audit-s23.md` | `plans/archive/work-phase6-c5-contingency-audit-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-c5-prep-fix-s23.md` | `plans/archive/work-phase6-c5-prep-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-c6-test-matrix-s23.md` | `plans/archive/work-phase6-c6-test-matrix-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-execution-sequence-fix-s24.md` | `plans/archive/work-phase6-execution-sequence-fix-s24.md` | C3 | Candidate archival | Pending |
| `work-phase6-execution-sequence-s23.md` | `plans/archive/work-phase6-execution-sequence-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-link-baseline-fix-s23.md` | `plans/archive/work-phase6-link-baseline-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-link-baseline-fix2-s23.md` | `plans/archive/work-phase6-link-baseline-fix2-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-link-checker-audit-fix-s23.md` | `plans/archive/work-phase6-link-checker-audit-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-link-checker-audit-fix2-s23.md` | `plans/archive/work-phase6-link-checker-audit-fix2-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-merge-map-fix-s23.md` | `plans/archive/work-phase6-merge-map-fix-s23.md` | C3 | Candidate archival | Pending |
| `work-phase6-merge-map-fix3-s24.md` | `plans/archive/work-phase6-merge-map-fix3-s24.md` | C3 | Candidate archival | Pending |
| `work-phase6-plan-gap-check-s23.md` | `plans/archive/work-phase6-plan-gap-check-s23.md` | C3 | Candidate archival | Pending |
| `work-ruff-fix.md` | `plans/archive/work-ruff-fix.md` | C3 | Candidate archival | Pending |


#### 5.2 Link-Rewrite Inventory (post-move)
The following relative links must be updated immediately after the moves complete. Links to files that remain at root (`plans/`) must use a `../` prefix from the `archive/` directory.

| Source File | Line | Old Target | New Target | Owner |
|---|---|---|---|---|
File: e6-acceptance-checklist.md | Line: 3 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#artifacts-and-pass-criteria | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 8 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#s1-operator-side-staging-once-common-to-both-hosts | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 8 | Old: ../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md#21-wheel-sha256s-recorded-at-e4-re-verified-2026-12-10 | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 9 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#s2-mac-mini-transfer--workspace-setup | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 10 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#s3-agent37-fresh-instance--upload--workspace-setup | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 15 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#pull-and-archive-operator--before-any-host-cleanup-cr-3 | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 40 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#non-zero-exit-codes-cr-5 | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 51 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#completion-record | New: Sourced (keep) | Owner: Verified
File: e6-acceptance-checklist.md | Line: 55 | Old: ../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md#8-cleanup-confirmations-after-each-hosts-runs | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 3 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-result.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 3 | Old: e6-acceptance-checklist.md | New: e6-acceptance-checklist.md | Owner: C3
File: e6-verify-completion.md | Line: 14 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-mac.md#artifacts-pulled-sha256 | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 14 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-a37.md#3-pulled-artifacts-cao-tasks20261205-phase0-resume | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 23 | Old: ../.cao-tasks/20261205-phase0-resume/e6-step3-mac-gate-result.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 23 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-a37.md#5-deviations--notes | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 37 | Old: ../decisions.md#d-009--e6-execution-authorized-by-user-2026-12-11 | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 37 | Old: ../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 37 | Old: e6-staging-integrity.md | New: e6-staging-integrity.md | Owner: C3
File: e6-verify-completion.md | Line: 37 | Old: ../.cao-tasks/20261205-phase0-resume/e6-step2-mac-transfer-result.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 37 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-mac.md#cleanup | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 37 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-a37.md#4-e6_id-lifecycle--cleanup-evidence | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 41 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#completion-record | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 42 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-a37.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 43 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-a37.md#2-raw-gate-verdicts-verbatim-from-pulled-json | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 44 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#pull-and-archive-operator--before-any-host-cleanup-cr-3 | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 48 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-mac.md#artifacts-pulled-sha256 | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 50 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-result.md#7-audit-response-independent-completion-record-review-planse6-verify-completionmd | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 51 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-a37.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 52 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-result.md#2-mac-mini-cp312--python-31213 | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 53 | Old: ../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md#3-operator-side-staging-before-touching-either-host | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 57 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-result.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 57 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-mac.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 59 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-mac.md#6-cleanup-evidence-only-the-two-recovery-paths | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 59 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#completion-record | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 60 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-result.md#6b-archive-incident-disclosed | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 60 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-mac.md#provenance-note--first-archive-lost | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 61 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-a37.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 65 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-result.md | New: Sourced (keep) | Owner: Verified
File: e6-verify-completion.md | Line: 65 | Old: ../.cao-tasks/20261205-phase0-resume/e6-result-mac.md | New: Sourced (keep) | Owner: Verified
File: phase3-abi3-decision.md | Line: 25 | Old: phase3-wheel-evidence-inventory.md#L90 | New: phase3-wheel-evidence-inventory.md#L90 | Owner: C3
File: phase3-abi3-decision.md | Line: 73 | Old: phase3-wheel-evidence-inventory.md#L90 | New: phase3-wheel-evidence-inventory.md#L90 | Owner: C3
File: phase3-abi3-decision.md | Line: 73 | Old: phase3-wheel-evidence-inventory.md#L84 | New: phase3-wheel-evidence-inventory.md#L84 | Owner: C3
File: phase3-abi3-decision.md | Line: 75 | Old: phase3-wheel-evidence-inventory.md#L90 | New: phase3-wheel-evidence-inventory.md#L90 | Owner: C3
File: phase3-abi3-decision.md | Line: 75 | Old: phase3-wheel-evidence-inventory.md#L119 | New: phase3-wheel-evidence-inventory.md#L119 | Owner: C3
File: phase3-abi3-decision.md | Line: 84 | Old: phase3-wheel-matrix.md | New: phase3-wheel-matrix.md | Owner: C3
File: phase3-abi3-decision.md | Line: 112 | Old: phase3-wheel-evidence-inventory.md#L90 | New: phase3-wheel-evidence-inventory.md#L90 | Owner: C3
File: phase3-abi3-decision.md | Line: 127 | Old: phase3-wheel-evidence-inventory.md#L90 | New: phase3-wheel-evidence-inventory.md#L90 | Owner: C3
File: phase3-linux-targets.md | Line: 9 | Old: ../backlog.md#L38 | New: Sourced (keep) | Owner: Verified
File: phase3-linux-targets.md | Line: 9 | Old: ../decisions.md#L26 | New: Sourced (keep) | Owner: Verified
File: phase3-linux-targets.md | Line: 9 | Old: phase-plan-r5.md#L190 | New: ../phase-plan-r5.md#L190 | Owner: C3
File: phase3-linux-targets.md | Line: 9 | Old: phase3-wheel-matrix.md#L5 | New: phase3-wheel-matrix.md#L5 | Owner: C3
File: phase3-linux-targets.md | Line: 9 | Old: phase3-ci-matrix-analysis.md | New: phase3-ci-matrix-analysis.md | Owner: C3
File: phase3-linux-targets.md | Line: 19 | Old: phase3-wheel-matrix.md#L48 | New: phase3-wheel-matrix.md#L48 | Owner: C3
File: phase3-linux-targets.md | Line: 50 | Old: phase3-wheel-matrix.md#L10 | New: phase3-wheel-matrix.md#L10 | Owner: C3
File: phase3-linux-targets.md | Line: 104 | Old: phase3-ci-matrix-analysis.md | New: phase3-ci-matrix-analysis.md | Owner: C3
File: phase3-linux-targets.md | Line: 127 | Old: phase3-wheel-matrix.md#L38 | New: phase3-wheel-matrix.md#L38 | Owner: C3
File: phase3-linux-targets.md | Line: 309 | Old: phase3-wheel-matrix.md#L34 | New: phase3-wheel-matrix.md#L34 | Owner: C3
File: phase3-linux-targets.md | Line: 320 | Old: phase3-wheel极matrix.md#L17 | New: Sourced (keep) | Owner: Verified
File: phase3-linux-targets.md | Line: 324 | Old: phase3-ci-matrix-analysis.md | New: phase3-ci-matrix-analysis.md | Owner: C3
File: phase3-linux-targets.md | Line: 372 | Old: phase-plan-r5.md | New: ../phase-plan-r5.md | Owner: C3
File: phase3-linux-targets.md | Line: 372 | Old: phase3-wheel-matrix.md | New: phase3-wheel-matrix.md | Owner: C3
File: phase3-linux-targets.md | Line: 373 | Old: phase3-ci-matrix-analysis.md | New: phase3-ci-matrix-analysis.md | Owner: C3
File: phase3-linux-targets.md | Line: 373 | Old: release-cut-workflow.md | New: release-cut-workflow.md | Owner: C3
File: phase3-linux-targets.md | Line: 374 | Old: ../.cao-tasks/20261205-phase0-resume/e4-execution-result.md | New: Sourced (keep) | Owner: Verified
File: phase3-linux-targets.md | Line: 375 | Old: ../.cao-tasks/20261205-phase0-resume/e4-a37-leg-result.md | New: Sourced (keep) | Owner: Verified
File: phase3-remote-runbook-mac.md | Line: 25 | Old: phase3-wheel-matrix.md | New: phase3-wheel-matrix.md | Owner: C3
File: phase3-remote-runbook-mac.md | Line: 26 | Old: phase3-ci-matrix-analysis.md | New: phase3-ci-matrix-analysis.md | Owner: C3
File: phase3-remote-runbook-mac.md | Line: 27 | Old: ../.cao-tasks/20261205-phase0-resume/e4-wheel-rebuild-runbook.md | New: Sourced (keep) | Owner: Verified
File: phase3-remote-runbook-mac.md | Line: 28 | Old: e6-verify-mac.md | New: e6-verify-mac.md | Owner: C3
File: phase3-wheel-matrix.md | Line: 3 | Old: phase-plan-r5.md#L190 | New: ../phase-plan-r5.md#L190 | Owner: C3
File: phase3-wheel-matrix.md | Line: 3 | Old: phase-plan-r5.md#L336 | New: ../phase-plan-r5.md#L336 | Owner: C3
File: phase3-wheel-matrix.md | Line: 3 | Old: ../decisions.md#L26 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 15 | Old: ../.cao-tasks/20261205-phase0-resume/e4-execution-result.md#L111 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 21 | Old: phase-plan-r5.md#L187 | New: ../phase-plan-r5.md#L187 | Owner: C3
File: phase3-wheel-matrix.md | Line: 25 | Old: ../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L73 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 25 | Old: ../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L38 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 32 | Old: ../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L57 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 34 | Old: ../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L38 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 38 | Old: ../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md#L31 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 50 | Old: ../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md#L71 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 57 | Old: ../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md#L87 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 57 | Old: ../.cao-tasks/20261205-phase0-resume/e4-execution-result.md#L131 | New: Sourced (keep) | Owner: Verified
File: phase3-wheel-matrix.md | Line: 61 | Old: phase-plan-r5.md#L191 | New: ../phase-plan-r5.md#L191 | Owner: C3
File: phase3-wheel-matrix.md | Line: 61 | Old: ../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L57 | New: Sourced (keep) | Owner: Verified
File: phase4-orchestration-spec.md | Line: 9 | Old: phase4-repeat-protocol.md | New: phase4-repeat-protocol.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 9 | Old: phase4-runbook-mac.md | New: phase4-runbook-mac.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 10 | Old: phase4-runbook-agent37.md | New: phase4-runbook-agent37.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 10 | Old: phase4-bench-parity.md | New: phase4-bench-parity.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 11 | Old: ../backlog.md#L38 | New: Sourced (keep) | Owner: Verified
File: phase4-orchestration-spec.md | Line: 11 | Old: ../decisions.md | New: Sourced (keep) | Owner: Verified
File: phase4-orchestration-spec.md | Line: 23 | Old: phase4-repeat-protocol.md#L250 | New: phase4-repeat-protocol.md#L250 | Owner: C3
File: phase4-orchestration-spec.md | Line: 26 | Old: phase4-repeat-protocol.md#L554 | New: phase4-repeat-protocol.md#L554 | Owner: C3
File: phase4-orchestration-spec.md | Line: 38 | Old: phase4-repeat-protocol.md#L288 | New: phase4-repeat-protocol.md#L288 | Owner: C3
File: phase4-orchestration-spec.md | Line: 42 | Old: phase4-runbook-mac.md | New: phase4-runbook-mac.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 42 | Old: phase4-runbook-agent37.md | New: phase4-runbook-agent37.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 99 | Old: phase4-repeat-protocol.md#L255 | New: phase4-repeat-protocol.md#L255 | Owner: C3
File: phase4-orchestration-spec.md | Line: 199 | Old: phase4-runbook-mac.md | New: phase4-runbook-mac.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 272 | Old: phase4-runbook-mac.md | New: phase4-runbook-mac.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 306 | Old: phase4-runbook-agent37.md | New: phase4-runbook-agent37.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 328 | Old: phase4-repeat-protocol.md#L288 | New: phase4-repeat-protocol.md#L288 | Owner: C3
File: phase4-orchestration-spec.md | Line: 336 | Old: phase4-repeat-protocol.md#L646 | New: phase4-repeat-protocol.md#L646 | Owner: C3
File: phase4-orchestration-spec.md | Line: 345 | Old: phase4-repeat-protocol.md#L149 | New: phase4-repeat-protocol.md#L149 | Owner: C3
File: phase4-orchestration-spec.md | Line: 352 | Old: phase4-repeat-protocol.md#L255 | New: phase4-repeat-protocol.md#L255 | Owner: C3
File: phase4-orchestration-spec.md | Line: 359 | Old: phase4-runbook-mac.md | New: phase4-runbook-mac.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 391 | Old: phase4-repeat-protocol.md | New: phase4-repeat-protocol.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 398 | Old: phase4-repeat-protocol.md | New: phase4-repeat-protocol.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 407 | Old: phase4-repeat-protocol.md#L303 | New: phase4-repeat-protocol.md#L303 | Owner: C3
File: phase4-orchestration-spec.md | Line: 458 | Old: phase4-repeat-protocol.md#L646 | New: phase4-repeat-protocol.md#L646 | Owner: C3
File: phase4-orchestration-spec.md | Line: 490 | Old: phase4-repeat-protocol.md#L598 | New: phase4-repeat-protocol.md#L598 | Owner: C3
File: phase4-orchestration-spec.md | Line: 528 | Old: phase4-repeat-protocol.md#L662 | New: phase4-repeat-protocol.md#L662 | Owner: C3
File: phase4-orchestration-spec.md | Line: 543 | Old: phase4-repeat-protocol.md#L646 | New: phase4-repeat-protocol.md#L646 | Owner: C3
File: phase4-orchestration-spec.md | Line: 547 | Old: phase4-repeat-protocol.md | New: phase4-repeat-protocol.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 549 | Old: phase4-runbook-mac.md | New: phase4-runbook-mac.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 551 | Old: phase4-runbook-agent37.md | New: phase4-runbook-agent37.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 553 | Old: phase4-bench-parity.md | New: phase4-bench-parity.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 554 | Old: open-items-register.md | New: open-items-register.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 555 | Old: phase3-linux-targets.md | New: phase3-linux-targets.md | Owner: C3
File: phase4-orchestration-spec.md | Line: 556 | Old: ../docs/releases/phase0/provenance.md | New: Sourced (keep) | Owner: Verified
File: phase4-runbook-mac.md | Line: 22 | Old: phase4-repeat-protocol.md | New: phase4-repeat-protocol.md | Owner: C3
File: phase4-runbook-mac.md | Line: 23 | Old: phase4-bench-parity.md | New: phase4-bench-parity.md | Owner: C3
File: phase4-runbook-mac.md | Line: 24 | Old: phase3-remote-runbook-mac.md | New: phase3-remote-runbook-mac.md | Owner: C3
File: phase4-runbook-mac.md | Line: 25 | Old: ../docs/releases/phase0/provenance.md | New: Sourced (keep) | Owner: Verified
File: phase4-runbook-mac.md | Line: 26 | Old: open-items-register.md | New: open-items-register.md | Owner: C3
File: phase6-c1-execution-checklist-s24.md | Line: 103 | Old: docs/history/MVP_PLAN.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-checker-fix-prep-s23.md | Line: 125 | Old: phase3-wheel极matrix.md#L17 | New: Sourced (keep) | Owner: Verified
File: phase6-c6-checker-fix-prep-s23.md | Line: 131 | Old: phase3-wheel-matrix.md#L17 | New: phase3-wheel-matrix.md#L17 | Owner: C3
File: phase6-c6-checker-fix-prep-s23.md | Line: 195 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-checker-fix-prep-s23.md | Line: 196 | Old: .cao-tasks/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-fix-s24.md | Line: 418 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-fix-s24.md | Line: 419 | Old: .cao-tasks/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-fix-s24.md | Line: 517 | Old: b.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-fix-s24.md | Line: 518 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-fix-s24.md | Line: 519 | Old: docs/history/legacy-plans/future.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-s24.md | Line: 158 | Old: phase3-wheel极matrix.md#L17 | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-s24.md | Line: 163 | Old: phase3-wheel-matrix.md#L17 | New: phase3-wheel-matrix.md#L17 | Owner: C3
File: phase6-c6-execution-checklist-s24.md | Line: 260 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-s24.md | Line: 261 | Old: .cao-tasks/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-s24.md | Line: 363 | Old: b.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-s24.md | Line: 364 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-c6-execution-checklist-s24.md | Line: 365 | Old: docs/history/legacy-plans/future.md | New: Sourced (keep) | Owner: Verified
File: phase6-docs-merge-map.md | Line: 137 | Old: phase3-wheel极matrix.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 164 | Old: phase3-wheel极matrix.md#L17 | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 317 | Old: phase3-wheel-matrix.md#L17 | New: phase3-wheel-matrix.md#L17 | Owner: C3
File: phase6-link-baseline-s23.md | Line: 356 | Old: ok.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 359 | Old: .cao-tasks/20261205-phase0-resume/exists.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 361 | Old: .cao-tasks/20261205-phase0-resume/new-typo.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 363 | Old: .cao-tasks/20261205-phase0-resume-old/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 365 | Old: sub/.cao-tasks/20261205-phase0-resume/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 368 | Old: ../../outside/.cao-tasks/20261205-phase0-resume/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 371 | Old: sub/../../outside/.cao-tasks/20261205-phase0-resume/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 375 | Old: linkdir/.cao-tasks/20261205-phase0-resume/gone.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 377 | Old: .cao-tasks/verification/missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-baseline-s23.md | Line: 379 | Old: docs/history/legacy-plans/missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 62 | Old: exists.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 63 | Old: sub/target.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 65 | Old: /exists.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 66 | Old: exists.md#top | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 69 | Old: with%20space.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 71 | Old: caf%C3%A9.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 73 | Old: case.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 74 | Old: ../../outside.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 77 | Old: nope.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 282 | Old: b.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 283 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: phase6-link-checker-audit-s23.md | Line: 284 | Old: docs/history/legacy-plans/future.md | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 3 | Old: ../decisions.md#L26 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 3 | Old: ../backlog.md#L38 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 3 | Old: phase-plan.md#L24 | New: ../phase-plan.md#L24 | Owner: C3
File: release-cut-workflow.md | Line: 14 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L24 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 14 | Old: ../status.md#L133 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 14 | Old: ../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L13 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 14 | Old: phase-plan.md#L39 | New: ../phase-plan.md#L39 | Owner: C3
File: release-cut-workflow.md | Line: 18 | Old: ../decisions.md#L6 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 18 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L47 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 18 | Old: ../backlog.md#L38 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 19 | Old: ../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md#L28 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 19 | Old: ../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md#L22 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 19 | Old: phase-plan.md#L61 | New: ../phase-plan.md#L61 | Owner: C3
File: release-cut-workflow.md | Line: 19 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L60 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 20 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L51 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 20 | Old: ../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md#L31 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 21 | Old: ../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L8 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 21 | Old: ../decisions.md#L32 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 21 | Old: ../backlog.md#L41 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 25 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L34 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 25 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L66 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 25 | Old: ../backlog.md#L5 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 26 | Old: ../status.md#L133 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 26 | Old: ../.cao-tasks/20261205-phase0-resume/final-release-state-audit.md#L24 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 51 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L24 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 51 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L5 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 55 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L94 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 57 | Old: ../backlog.md#L38 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 57 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L94 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 57 | Old: phase-plan.md#L84 | New: ../phase-plan.md#L84 | Owner: C3
File: release-cut-workflow.md | Line: 61 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L34 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 61 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L66 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 62 | Old: ../backlog.md#L48 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 62 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L5 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 63 | Old: ../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L94 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 67 | Old: ../decisions.md#L6 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 67 | Old: ../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L3 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 67 | Old: ../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md#L22 | New: Sourced (keep) | Owner: Verified
File: release-cut-workflow.md | Line: 67 | Old: ../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L8 | New: Sourced (keep) | Owner: Verified
File: review-phase3-ci-matrix-analysis-20261212.md | Line: 7 | Old: phase3-ci-matrix-analysis.md | New: phase3-ci-matrix-analysis.md | Owner: C3
File: review-phase3-ci-matrix-analysis-20261212.md | Line: 7 | Old: phase3-wheel-matrix.md | New: phase3-wheel-matrix.md | Owner: C3
File: review-phase6-c1-prep-s23.md | Line: 8 | Old: docs/history/MVP_PLAN.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-fix-s24.md | Line: 310 | Old: history/legacy-plans/IMPLEMENTATION_PLAN.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-fix-s24.md | Line: 311 | Old: history/legacy-plans/MVP_PLAN.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-fix-s24.md | Line: 312 | Old: history/legacy-plans/memdio-complete-plan.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-fix-s24.md | Line: 313 | Old: history/legacy-plans/progress-checklist.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-fix-s24.md | Line: 322 | Old: ../plans/phase-plan.md | New: ../phase-plan.md | Owner: C3
File: work-phase6-c1-readme-ref-inventory-fix-s24.md | Line: 323 | Old: ../status.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-s23.md | Line: 52 | Old: docs/history/MVP_PLAN.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-s23.md | Line: 89 | Old: history/legacy-plans/IMPLEMENTATION_PLAN.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-s23.md | Line: 90 | Old: history/legacy-plans/MVP_PLAN.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-s23.md | Line: 91 | Old: history/legacy-plans/memdio-complete-plan.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c1-readme-ref-inventory-s23.md | Line: 92 | Old: history/legacy-plans/progress-checklist.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c6-test-matrix-fix-s24.md | Line: 195 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c6-test-matrix-fix-s24.md | Line: 196 | Old: .cao-tasks/gone.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c6-test-matrix-s23.md | Line: 36 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c6-test-matrix-s23.md | Line: 116 | Old: missing.md | New: Sourced (keep) | Owner: Verified
File: work-phase6-c6-test-matrix-s23.md | Line: 117 | Old: \.cao-tasks/gone.md | New: Sourced (keep) | Owner: Verified


#### 5.3 Live Set (Never moved)
The following files are explicitly excluded from C3 archival and must remain at the repository root:
`phase-plan.md`, `phase-plan-r5.md`, `phase6-execution-plan.md`, `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`, `phase6-dryrun-path-audit.md`, `phase6-readiness-s23.md`, `phase6-c2-rulings-brief.md`, `phase6-c3-prep-s23.md`, `stale-claims-inventory.md`, `stale-claims-recheck.md`, `readme-link-check-20261212.md`.

#### 5.4 Chunk Ownership & Boundaries (supersedes §1a and §2b)
| Chunk | Owns (live) | Newly archived by C3 | Gateway / Responsibility |
|---|---|---|---|
| C1 | `docs/README.md` (new), `docs/history/legacy-plans/` | — | Sole ownership of `plans/README.md` (with C3) |
| C2 | Root `README.md` perf table (L18-26), `GEMINI.md`, `memdio-issues.md` | — | User-gated dispositions |
| C3 | `plans/README.md` (new), ALL manifest candidates | Entire §5.1 set | `git mv` + Relative Link Rewrites |
| C4 | `plans/phase-plan.md` D5 row, `plans/stale-claims-recheck.md` | — | Dated supersession addendum mechanism |
| C5 | `plans/reference-manifest.txt`, `plans/archive/CONSOLIDATION-SUMMARY.md` | — | Append-only record of all archival moves |
| C6 | `scripts/check_relative_links.py` (READ-ONLY) | — | Analysis only; no source edits authorized |
| C7 | `docs/release/` files, sweep-script | — | Phase 1 / D-001 / planning-hold gates |

---

## 2. C5 Path Reconstruction & Frozen Checks

The flat path `plans/archive/CONSOLIDATION-SUMMARY.md` is the authoritative target.

### 2.1 Repair of Frozen-Baseline Checks
Do not replace existing checks with mutable hashes. The original checks in §3 and §4 must be repaired to verify immutability:
- **Restore:** Keep the original `sha256sum` checks for `.cao-tasks/20261205-phase0-resume/...` as a baseline for "frozen evidence".
- **Add:** A new check for the C5 summary: `test -s plans/archive/CONSOLIDATION-SUMMARY.md` (existence) and a `git diff --short` (verify no internal rewrites, only appends).
- **Resolve:** C5 is assigned as the owner to reconcile the conflicting `phase0/` vs flat path in `plans/phase6-execution-plan.md`.

---

## 3. Evidence & Dirty Diff Attribution

### 3.1 Dirty Diff Evidence
The current `+15/-15` diff in `plans/phase6-execution-plan.md` is observed. **Authorship is unknown** based on current evidence. It is not attributed to any specific session or agent. It is flagged for supervisor triage.

### 3.2 Refresh of Tally and Counts
- **C3 Candidates:** 318 (measured 2026-12-17T07:15Z).
- **Defect Tally:** 12 total (5 BLOCKING).
- **Status:** `plans/phase6-docs-merge-map.md` remains **CHANGES_REQUESTED**.

---

## 4. Final Summary of Required Map Edits

| Defect | Action |
|---|---|
| D1 / D11 | Append the static §5 provided above (Manifest + Rewrites + Ownership). |
| D2 | Relabel §1a dry-run block as `> **HISTORICAL...**`. |
| D3 / D4 | Replace all `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` with `plans/archive/CONSOLIDATION-SUMMARY.md`. |
| D5 / D6 / D7 | Repair frozen checks; restore original hashes + add C5 flat-path check. |
| D8 | Relabel `.cao-tasks` refs as `> **HISTORICAL...**`. |
| D9 | Insert explicit header distinguishing D-006 root artifacts from C3 leaf moves. |
| D10 | Correct count to "C3 candidates (regenerated at execution)" rather than "49". |

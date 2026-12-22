# Phase 6 — C3 Prep (session 24, revision 2)

**Prepared:** 2026-12-17 04:39:29Z · **Branch at prior prep:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY prep;
no file moves, source edits, or Git mutations. **Owns:** this revised plan only.
**Purpose:** define safe prerequisites for a flat leaf-move list and a reference-integrity check. This
plan is **not** move approval and authorizes no `git mv`.

## 0. Decision and current-tree snapshot

The S23 203-row table is preserved below **verbatim as a historical snapshot captured on 2026-12-16**.
A fresh read at the preparation timestamp above found **344 top-level `plans/*.md` files**;
all 203 historical names still exist at the top level, and **141 current names are not in that
historical snapshot**. It remains a useful exact record of what was listed then, but is neither a current
candidate manifest nor an approved execution list. Do not execute its rows or regenerate a move list by
filename convention.

The live-tree count is a census at the stated timestamp only. New or changed files invalidate it; repeat
the census and review whenever execution is later proposed. Each current top-level Markdown path must be
individually dispositioned as `KEEP LIVE`, `ARCHIVE CANDIDATE`, or `DEFER/USER-GATED`, with an owner and
rationale. The 203 historical rows retain their original scope tags but each still requires that fresh
classification and explicit approval. The 141 additional current files are individually listed
in §2.4 and held pending that review. No exact execution list has yet been approved.

Fresh strict checker invocation during this read-only prep returned exit 2: `Scanned 865 Markdown files, 436 relative link(s).
OK=264  WARN=0  FAIL=172`.
This is a volatile workspace-wide baseline (including Markdown under any currently present snapshot
subtrees that the actual checker scans). It does not replace the pre-move baseline required immediately
before an approved operation.

## 1. Scope, controls, and non-goals

- Destination remains a **flat** `plans/archive/`; leaf moves preserve each filename, use `git mv`, and
  preserve history. No category subdirectories and no deletion.
- The old `find`/`sed` generator is **not authoritative**. No bulk move script. A generated census may be
  used only as an input for per-file review.
- Explicitly keep these current controls at their present paths unless a reviewed replacement and reference
  update plan is approved first: `plans/phase6-docs-merge-map.md` (control/review chain),
  `plans/phase6-chunk-precheck.md` (precheck), `plans/phase6-user-gated-items.md` (open gate rules),
  `plans/phase6-c2-rulings-brief.md` (live rulings), and the current Phase 6 execution, ops, dry-run,
  readiness, C3 inventory/prep and C4/C5/C6 preparation records. Reconcile all references before any
  intentional future archival of control documents.
- Keep unresolved Q2/Q5 user-gate evidence and live rulings discoverable. C3 archival classification is
  not a user ruling and cannot decide Q2/Q5. `memdio-issues.md` exists at repository root; `plans/memdio-issues.md`
  does not. Do not repeat readiness's stale claim that the root file is absent. The D-006 artifact path
  must be described as missing only if verified; “unrecoverable” is unsupported absent recovery evidence.
- Resolve the overlapping `plans/README.md` ownership: readiness assigns it jointly to C1/C3, while the
  C3 plan assigns it to C3. Record one owner and disjoint scopes in the governing plan before either
  chunk executes. Current `plans/README.md` is absent.
- `docs/releases/phase0/` remains frozen. Do not touch C1/C2/C4/C7-owned paths or source files in this prep.
- C6 absolute strict-link acceptance remains **BLOCKED** until all failures are classified and the
  acceptance criterion is agreed. C7 requires the actual Phase 6 entry criteria in `phase6-ops-docs.md`
  §6 (Phase 1 release under separate authorization, D-001, approved plan/sibling inputs, and planning
  hold lifted); D-009 authorizes E6 runs, not generic release. Preserve all user-only gates.

## 2. Flat leaf-move list and approval controls

### 2.1 Current census procedure (read-only; not a move generator)

Capture a stable, sorted inventory immediately before review; write it to a durable, checked-in candidate
artifact only after its owner has designated that file as the approval record. A `/tmp` file is scratch,
not authority. Review must sign off the exact artifact (identity/hash or equivalent immutable revision)
before any moves. Never pipe this output directly into `git mv`.

```bash
cd /home/node/work/memdio
find plans -maxdepth 1 -type f -name '*.md' -print | LC_ALL=C sort
```

For every entry, record at least: current path, proposed disposition (`KEEP LIVE`, `ARCHIVE CANDIDATE`,
`DEFER/USER-GATED`), flat destination if candidate, scope tag, rationale, owner, reference impact, and
review/approval status. A file without an individual classification or sign-off is **HOLD / NOT APPROVED**.
New files after the census invalidate the list and require refresh and renewed sign-off.

### 2.2 Live/control chain and gating

The explicitly live controls in §1 are excluded from any proposed move list. Keep all unresolved user-gate
evidence live and discoverable. Do not move `phase6-c2-rulings-brief.md` or related C2 records in a way
that obscures Q2/Q5 status; only the user-gate owner can resolve those questions. The C3 reviewer must
reconcile C1/C3 `plans/README.md` ownership and all inbound references before approving the list.

If a proposed replacement for a control is ever considered, require a reviewed replacement document,
path/reference updates, and explicit acceptance in the durable approval record before the control can be
reclassified for archive. No replacement is proposed or approved by this prep.

### 2.3 Historical snapshot — 203 rows captured 2026-12-16 (not authoritative for execution)

**Accuracy check at 2026-12-17 04:39:29Z:** 203 unique rows; all 203 names remain present in the current top-level
`plans/*.md` tree. The original 203 rows and scope tags below are retained unchanged for historical
accuracy, not renewed as archive decisions. Current census: 344 top-level Markdown files; the
141 non-snapshot names are listed in §2.4. The scope roll-up is likewise historical.

### 2.3 Snapshot — exact list at 2026-12-16 (203 files; 215 flat `plans/*.md` minus 12 live)

Scope roll-up:

| scope tag | files |
|---|---|
| `addenda` | 1 |
| `analysis` | 3 |
| `evidence` | 18 |
| `gates` | 9 |
| `phase-plans` | 3 |
| `phase-specific` | 38 |
| `review` | 106 |
| `verification` | 8 |
| `work` | 12 |
| `workflows` | 5 |


**Historical rows** (`plans/<file>` was the listed path; flat target would be `plans/archive/<file>` only
after individual reclassification and approval):

Full list (`current path` is always `plans/<file>`, `target` always `plans/archive/<file>`):

| file (at `plans/`) | scope |
|---|---|
| `action-items.md` | `analysis` |
| `d-mac-doc-addendum.md` | `addenda` |
| `e6-acceptance-checklist.md` | `verification` |
| `e6-completion-template.md` | `gates` |
| `e6-gate-contract-decision.md` | `gates` |
| `e6-locale-ruling-analysis.md` | `gates` |
| `e6-reviewer-a-protocol.md` | `gates` |
| `e6-staging-integrity.md` | `gates` |
| `e6-verify-a37.md` | `verification` |
| `e6-verify-completion.md` | `verification` |
| `e6-verify-mac.md` | `verification` |
| `evidence-index.md` | `evidence` |
| `flake-recall-test-analysis.md` | `verification` |
| `open-items-register.md` | `analysis` |
| `phase-plan-evidence-audit.md` | `evidence` |
| `phase-plan-r2.md` | `phase-plans` |
| `phase-plan-r3.md` | `phase-plans` |
| `phase-plan-r4.md` | `phase-plans` |
| `phase0-risk-register.md` | `gates` |
| `phase1-exit-audit-20261212.md` | `phase-specific` |
| `phase1-gate-execution.md` | `gates` |
| `phase2-failure-inventory.md` | `evidence` |
| `phase2-python-ci.md` | `phase-specific` |
| `phase3-abi3-decision.md` | `phase-specific` |
| `phase3-build-config-audit.md` | `phase-specific` |
| `phase3-ci-matrix-analysis.md` | `evidence` |
| `phase3-consistency-check.md` | `phase-specific` |
| `phase3-install-matrix-test-plan.md` | `evidence` |
| `phase3-linux-targets.md` | `phase-specific` |
| `phase3-remote-runbook-agent37.md` | `workflows` |
| `phase3-remote-runbook-mac.md` | `workflows` |
| `phase3-wheel-evidence-inventory.md` | `evidence` |
| `phase3-wheel-matrix.md` | `evidence` |
| `phase3-workflow-verification.md` | `phase-specific` |
| `phase4-bench-parity.md` | `phase-specific` |
| `phase4-claims-audit.md` | `phase-specific` |
| `phase4-claims-remediation.md` | `phase-specific` |
| `phase4-consistency-check.md` | `phase-specific` |
| `phase4-exit-audit.md` | `gates` |
| `phase4-orchestration-cli-check.md` | `phase-specific` |
| `phase4-orchestration-spec.md` | `phase-specific` |
| `phase4-repeat-protocol.md` | `phase-specific` |
| `phase4-requirements-map.md` | `evidence` |
| `phase4-runbook-agent37.md` | `workflows` |
| `phase4-runbook-mac.md` | `workflows` |
| `phase4-stats-spec.md` | `phase-specific` |
| `phase4-verification-refresh-summary.md` | `phase-specific` |
| `phase5-byte-parity-status.md` | `phase-specific` |
| `phase5-c6-slow-path.md` | `phase-specific` |
| `phase5-ci-capture-recipe.md` | `phase-specific` |
| `phase5-ci-consistency-check.md` | `phase-specific` |
| `phase5-ci-cost-flake-analysis.md` | `phase-specific` |
| `phase5-ci-evidence-plan.md` | `evidence` |
| `phase5-ci-workflow-audit.md` | `phase-specific` |
| `phase5-dsp-test-inventory.md` | `evidence` |
| `phase5-exception-ledger.md` | `phase-specific` |
| `phase5-exit-criteria.md` | `gates` |
| `phase5-golden-consumer-map.md` | `evidence` |
| `phase5-harness-chunks.md` | `phase-specific` |
| `phase5-harness-verify.md` | `verification` |
| `phase5-index-task-report.md` | `phase-specific` |
| `phase5-local-run-matrix.md` | `evidence` |
| `phase5-locator-contract.md` | `phase-specific` |
| `phase5-normalization-audit.md` | `phase-specific` |
| `phase5-parity-precheck.md` | `verification` |
| `phase5-parity-test-matrix.md` | `evidence` |
| `phase5-parity.md` | `phase-specific` |
| `phase5-red-inventory.md` | `evidence` |
| `phase5-rust-coverage-gaps.md` | `phase-specific` |
| `phase5-rust-parity-plan.md` | `phase-specific` |
| `phase5-signal-golden-contract.md` | `phase-specific` |
| `phase5-test-mapping.md` | `phase-specific` |
| `phase5-verify-script-map.md` | `evidence` |
| `phase5-zlib-evidence.md` | `evidence` |
| `phase6-chunk-precheck.md` | `verification` |
| `phase6-consolidation-dryrun.md` | `phase-specific` |
| `phase6-docs-merge-map.md` | `evidence` |
| `phase6-f3-claims-hygiene.md` | `phase-specific` |
| `phase6-release-checklist.md` | `phase-specific` |
| `phase6-stale-claims-20261212.md` | `phase-specific` |
| `phase6-user-gated-items.md` | `phase-specific` |
| `phase9-wheel-staging.md` | `phase-specific` |
| `release-cut-workflow.md` | `workflows` |
| `review-a37-provenance-check.md` | `review` |
| `review-d13-lazy-imports-20261212 2.md` | `review` |
| `review-d13-lazy-imports-20261212.md` | `review` |
| `review-e6-runbook.md` | `review` |
| `review-exit-audit-promotion-mac2-20261212.md` | `review` |
| `review-exit-audit-r5-20261212.md` | `review` |
| `review-exitcode-table-45f533b9-20261212.md` | `review` |
| `review-final-evidence-20261212.md` | `review` |
| `review-mac-cleanup-contract-20261212.md` | `review` |
| `review-p5-evidence-c123-s23.md` | `review` |
| `review-phase-plan-evidence.md` | `review` |
| `review-phase-plan-r2-detailed.md` | `review` |
| `review-phase-plan-r2.md` | `review` |
| `review-phase-plan-r4-staleness-20261212.md` | `review` |
| `review-phase1-gate-execution-20261212.md` | `review` |
| `review-phase2-ci-fix-20261212 2.md` | `review` |
| `review-phase2-ci-fix-20261212.md` | `review` |
| `review-phase2-python-ci-20261212.md` | `review` |
| `review-phase3-abi3-buildconfig-20261212.md` | `review` |
| `review-phase3-abi3-r2-20261212.md` | `review` |
| `review-phase3-abi3-r3-20261212.md` | `review` |
| `review-phase3-build-config-20261212.md` | `review` |
| `review-phase3-build-config-r2-20261212.md` | `review` |
| `review-phase3-ci-matrix-analysis-20261212.md` | `review` |
| `review-phase3-linux-workflow-20261212.md` | `review` |
| `review-phase3-linux-workflow-r2-20261212.md` | `review` |
| `review-phase3-runbook-mac-20261212.md` | `review` |
| `review-phase3-runbook-mac-r2-20261212.md` | `review` |
| `review-phase3-rust-matrix-fix-20261212.md` | `review` |
| `review-phase3-wheel-matrix-20261212.md` | `review` |
| `review-phase4-a37-results-20261212.md` | `review` |
| `review-phase4-a37-runner-20261212.md` | `review` |
| `review-phase4-a37-runner-r2-20261212.md` | `review` |
| `review-phase4-claims-tool-20261212.md` | `review` |
| `review-phase4-claims-tool-r2-20261212.md` | `review` |
| `review-phase4-compose-parity-20261212.md` | `review` |
| `review-phase4-compose-parity-r2-20261212.md` | `review` |
| `review-phase4-compose-parity-r3-20261212.md` | `review` |
| `review-phase4-compose-parity-r4-20261212.md` | `review` |
| `review-phase4-composed2-20261212.md` | `review` |
| `review-phase4-exit-audit-20261212.md` | `review` |
| `review-phase4-exit-audit-r6-20261212.md` | `review` |
| `review-phase4-mac-results-20261212.md` | `review` |
| `review-phase4-mac-run-20261212.md` | `review` |
| `review-phase4-mac-runner-r2-20261212.md` | `review` |
| `review-phase4-mac-runner-r2b-20261212.md` | `review` |
| `review-phase4-manifest-tooling-20261212.md` | `review` |
| `review-phase4-manifest-tooling-r2-20261212.md` | `review` |
| `review-phase4-promotion-commands-902911fe-20261212.md` | `review` |
| `review-phase4-promotion-commands-902911fe-r2-20261212.md` | `review` |
| `review-phase4-protocol-conformance-20261212b.md` | `review` |
| `review-phase4-requirements-map-20261212.md` | `review` |
| `review-phase4-run_repeats-20261212.md` | `review` |
| `review-phase4-run_repeats-r2-20261212.md` | `review` |
| `review-phase4-run_repeats-r3-20261212.md` | `review` |
| `review-phase4-run_repeats-r4-20261212.md` | `review` |
| `review-phase4-runner-fix-20261212.md` | `review` |
| `review-phase4-stats-spec-20261212.md` | `review` |
| `review-phase4-stats-spec-r2-20261212.md` | `review` |
| `review-phase4-stats-spec-r3-20261212.md` | `review` |
| `review-phase5-ci-capture-recipe-session21.md` | `review` |
| `review-phase5-ci-workflow-s23.md` | `review` |
| `review-phase5-determinism-tests.md` | `review` |
| `review-phase5-exit-criteria.md` | `review` |
| `review-phase5-final-r2.md` | `review` |
| `review-phase5-final-r3.md` | `review` |
| `review-phase5-final.md` | `review` |
| `review-phase5-gate-fix4.md` | `review` |
| `review-phase5-golden-ruff-fix-s23.md` | `review` |
| `review-phase5-h1a-ext-generator.md` | `review` |
| `review-phase5-h1a-fix-generator.md` | `review` |
| `review-phase5-h1a-generator.md` | `review` |
| `review-phase5-h2-debug.md` | `review` |
| `review-phase5-h2-source-fix.md` | `review` |
| `review-phase5-h3a-byte-parity.md` | `review` |
| `review-phase5-harness-chunks-20261212.md` | `review` |
| `review-phase5-harness-chunks-r2-20261212.md` | `review` |
| `review-phase5-harness-chunks-session21.md` | `review` |
| `review-phase5-harness-citations.md` | `review` |
| `review-phase5-loader-tests.md` | `review` |
| `review-phase5-normalization-trio.md` | `review` |
| `review-phase5-parity-doc-locator.md` | `review` |
| `review-phase5-parity-precheck-20261212.md` | `review` |
| `review-phase5-parity-precheck-r2-20261212.md` | `review` |
| `review-phase5-parity-preflight-20261212.md` | `review` |
| `review-phase5-parity-workflow.md` | `review` |
| `review-phase5-rust-parity-plan-20261212.md` | `review` |
| `review-phase5-schema-consistency.md` | `review` |
| `review-phase5-verify-scope-session21.md` | `review` |
| `review-phase6-chunk-precheck-20261212.md` | `review` |
| `review-phase6-consolidation-20261212.md` | `review` |
| `review-phase6-execution-plan-s23.md` | `review` |
| `review-r10-fixes.md` | `review` |
| `review-r11-phase-plan-r3.md` | `review` |
| `review-r12-phase-plan-r4.md` | `review` |
| `review-r13a-e6-runbook-final.md` | `review` |
| `review-r13b-e6-runbook-final.md` | `review` |
| `review-r5-state-docs-verify.md` | `review` |
| `review-r6-e6-runbook-baseline.md` | `review` |
| `review-r7-phase-plan.md` | `review` |
| `review-r8-evidence-index.md` | `review` |
| `review-r9-phase-plan-r2.md` | `review` |
| `review-recall-silent-failure-20261212.md` | `review` |
| `review-runner-refusal-tests-20261212.md` | `review` |
| `review-state-docs.md` | `review` |
| `review-verification-d-c.md` | `review` |
| `state-docs-fixes.md` | `analysis` |
| `untracked-inventory.md` | `evidence` |
| `work-c12-audit.md` | `work` |
| `work-golden-drift-fix.md` | `work` |
| `work-link-check-session21.md` | `work` |
| `work-p5-c12-source-s23.md` | `work` |
| `work-p5-c14-s23.md` | `work` |
| `work-p5-c8-s23.md` | `work` |
| `work-p5-evidence-c123-s23.md` | `work` |
| `work-p5-evidence-c7891015-s23.md` | `work` |
| `work-p5-full-tests-s23.md` | `work` |
| `work-p5-test-mapping-s23.md` | `work` |
| `work-p5-wording-audit-s23.md` | `work` |
| `work-ruff-fix.md` | `work` |

**Approved core vs new material:** the dryrun audit §1.2 confirmed every file in the original 47-file inventory (consolidation §3.4, C3.5–C3.13) still exists at `plans/<name>.md` — those are the approved moves. The remaining ~156 files are post-2026-12-12 additions (`phase5-*`, `work-*`, extra `review-*-20261212`/`-s23`/`-session21` reviews). Because the target is flat with filenames preserved, all of them are safe to leaf-move; the per-file scope (§4) is what the manifest records.


### 2.4 Current paths absent from historical snapshot — explicit HOLD list

At the census timestamp, each file below existed at `plans/<name>.md` but was absent from the historical
203 rows. These entries are **not approved moves**. Each remains HOLD until a human reviewer classifies
its role, verifies references and gates, records rationale/owner, and signs the exact durable candidate
artifact. This classification does not presume that any is archival.

| Current path | Disposition at prep |
|---|---|
| `phase-plan-r5.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase-plan.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-archive-summary-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c1-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c2-disposition-analysis-fix-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c2-disposition-analysis-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c2-gemini-ref-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c2-mem-dio-issues-ref-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c2-rulings-brief.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c2-vote-prep-s23-detail.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c2-vote-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c3-live-inventory-fix-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c3-live-inventory-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c3-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c4-d5-live-map-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c4-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c5-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c6-checker-fix-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-c7-deferred-plan-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-docs-consolidation-plan.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-dryrun-path-audit.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-execution-plan.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-link-baseline-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-link-checker-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-link-fix-plan-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-ops-docs.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `phase6-readiness-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `readme-link-check-20261212.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-golden-crossplatform-analysis.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c1-c2-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c10-c11-c15-verify-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c13-script-draft-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c13-script-draft-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c14-command-repro-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c3-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c4-c7-mapping-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c7-mapping-verify-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c8-ready-check-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c8-ready-check-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c8-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-c9101115-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-ci-workflow-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-full-validation-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-loader-native-test-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-rerun-checklist-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-p5-untracked-classification-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase5-ci-audit-correction-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase5-exit-claims-audit-252f3df8-session21.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase5-test-mapping-session21.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase5-wording-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-archive-summary-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c1-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c1-readme-ref-inventory-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c2-disposition-analysis-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c2-live-check-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c2-vote-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c3-live-inventory-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c3-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c4-d5-live-occurrence-map-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c4-prep-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c4-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c5-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-c6-checker-fix-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-link-baseline-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-link-baseline-fix2-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-link-baseline-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-link-checker-audit-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-link-checker-audit-fix2-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-link-checker-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-merge-map-fix-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `review-phase6-readiness-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `stale-claims-inventory.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `stale-claims-recheck.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-golden-crossplatform-analysis.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c1-c2-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c10-c11-c15-verify-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c12-advisory-disposition-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c12-evidence-review-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c12-finish-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c12-loop-final-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c12-tools-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c13-access-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c13-prep-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c13-script-draft-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c13-script-draft-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c13-script-ready-check-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c13-status-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c14-acceptance-note-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c14-command-check-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c14-repro-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c14-repro-fix2-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c14-revalidate-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c3-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c4-c7-mapping-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c4-evidence-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c4-evidence-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c7-mapping-verify-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c8-ready-check-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c8-ready-check-fix2-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c8-ready-check-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c8-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-c9101115-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-ci-audit-correction-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-ci-capture-recipe-audit-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-commit-plan-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-evidence-c123-rerun-recipe-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-evidence-commit-manifest-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-evidence-freshness-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-evidence-presence-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-full-validation-rerun-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-golden-crosscheck-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-golden-reapply-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-index-sync-current-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-index-sync-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-loader-native-test-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-native-locator-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-parity-wording-check-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-parity-workflow-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-rerun-checklist-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-rerun-checklist-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-ruff-reapply-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-rust-warnings-reapply-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-source-snapshot-manifest-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-stable-snapshot-s24.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-untracked-classification-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-p5-verify-script-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c1-readme-ref-inventory-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c2-live-check-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c4-addendum-draft-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c4-d5-map-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c4-prep-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c5-contingency-audit-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c5-prep-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-c6-test-matrix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-execution-sequence-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-link-baseline-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-link-baseline-fix2-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-link-checker-audit-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-link-checker-audit-fix2-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-merge-map-fix-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |
| `work-phase6-plan-gap-check-s23.md` | HOLD — individual live/control/archive classification and reviewer sign-off required; not authorized to move |

### 2.5 Durable approval and C5 sequencing

Before C3 executes, produce a durable, versioned candidate/approval artifact containing the full current
inventory and per-file classifications, including the 203 historical rows and every §2.4 addition. The
reviewer/supervisor must approve the *exact* artifact revision; capture its hash/revision, census timestamp,
reviewer, and approval date. Until then C3 is blocked. No generated list or the historical table is
"authoritative" merely because it is sorted or complete.

C5 must emit `plans/reference-manifest.txt` and append to the existing
`plans/archive/CONSOLIDATION-SUMMARY.md` **only from the actual approved and executed move log**. Record
source, destination, scope, and execution evidence. Proposed rows in the current summary stub are not
completed moves and must not be represented as such.

## 3. Reference-integrity check — actual checker plus per-link diff

### 3.1 Capture same-tree baseline and absolute gate

Immediately before any approved moves, run the repository checker with the exact same root and record
stdout, exit code, and JSON output in durable evidence outside the moved tree. Use unique per-run output
paths; do not overwrite historical scratch or evidence. The current strict checker command is:

```bash
python3 scripts/check_relative_links.py --root . --strict --json /tmp/opencode/<unique-run>/before.json
```

Strict exit 2 means broken links and/or strict warnings remain. Report the absolute count and classify all
findings. Do not call C3 accepted on `delta = 0`: absolute strict acceptance remains blocked until every
failure is classified and the Phase 6 acceptance criterion is settled. The observed S23 baseline
(`FAIL=86`) is historical; the current prep-time checker result is recorded in §0; neither substitutes for
a fresh pre-move baseline.

### 3.2 Full per-link inventory and before/after comparison

The actual checker supports JSON aggregate/failure output, but the gate must additionally preserve a full
per-link inventory from its `check_root`/`Finding` results. For every scanned relative link, image, and
reference definition record at least: source path, line, kind, raw normalized target, resolved path, and
status (`ok`, `warn`, `fail`). Preserve the before and after inventories and compare each record after
mapping only approved moved-source paths from `plans/<name>` to `plans/archive/<name>`. For each link report
source/target/resolved-path/status before and after, then separately list:

- **Introduced failures** (including newly failing resolution or warning status);
- **Repaired failures** (previously failing, now resolving or explicitly accepted);
- **Unchanged failures/warnings**; and
- **Changed targets/resolutions** even when aggregate counts are unchanged.

Do not infer integrity from aggregate totals: failures that disappear can mask newly broken project links.
Use the repository's `scripts/check_relative_links.py` implementation as the source of parsing/resolution
semantics, not a custom Markdown regex as a complete audit. Pair that checker with a targeted full link
inventory for the moved files and their inbound references. Preserve matching rules and duplicate-link
identity (source path after approved path mapping + occurrence/kind/target) so every before record has an
after classification or an explicit disposition.

A pure flat move changes the resolution base for relative links. The S23 observation of 57 resolving `../`
links across nine files is historical and must be revalidated against the actual candidate inventory. Any
necessary rewrite—including those relative links, inbound references, or the phase3 typo—is content editing
outside the prior leaf-move-only C3 scope. Obtain explicit scope/ownership approval first; if approved,
preserve each file's history and include the exact edit in the reviewed plan and per-link diff. Do not
silently perform or assume these fixes.

### 3.3 Targeted inbound-reference verification

Do not treat `grep` counts or a custom snippet as the complete inbound-link audit. For each proposed moved
file, inventory all project references using the actual checker/parser and inspect relevant source paths.
In particular, `plans/phase6-docs-consolidation-plan.md:300` currently references
`./phase-plan-r4.md`, which resolves to the current root file. Verify the actual target and resolution again
at execution planning; if that file is approved to move, the inbound path must be addressed under separately
approved content-edit ownership. Do not claim the archive target already exists or label this as a confirmed
broken link before the move.

### 3.4 Post-operation gate (only after a later approved execution)

Repeat the strict checker and full per-link inventory using the same repository root, tool version, and
normalization. Publish actual exit code, totals, and per-link introduced/repaired/unchanged lists. Require
zero newly introduced failures and no unexplained changed resolutions; separately retain the absolute
strict gate as blocked until FAIL=0 and WARN=0 are reached or the governing acceptance criteria explicitly
say otherwise. Verify the exact executed move log against the signed candidate artifact and verify all
archived paths exist. C5 may finalize its manifest/summary only after that reconciliation.

## 4. C5 scope tags

The existing S23 vocabulary (`review`, `evidence`, `analysis`, `verification`, `gates`, `phase-plans`,
`phase-specific`, `workflows`, `addenda`, `work`) may be retained as descriptive tags, but must not decide
whether a file is live or movable. A scope tag does not replace per-file disposition, rationale, owner, or
approval. The candidate artifact's approved move rows are the sole input to C5; only actual executed moves
become manifest/summary records.

## 5. Readiness corrections and unresolved gates

- Refresh readiness and prep counts from the same timestamped census; do not mix 2026-12-16/17 counts or
  describe historical 203 as current. This prep records 344 current top-level `plans/*.md`,
  149 review-prefixed files, 203 historical names still present,
  and 141 current non-snapshot names.
- Correct readiness's `memdio-issues.md` path claim: repository-root `memdio-issues.md` exists;
  `plans/memdio-issues.md` does not. Correct stale references/counts and unsupported claims only in the
  owning readiness update; this prep does not edit it.
- Reconcile `plans/README.md` C1/C3 ownership as disjoint before execution; the path is currently absent.
- Keep Q2/Q5 unresolved user-gated evidence live and discoverable. Do not substitute a move decision for a
  user ruling. Missing D-006 path does not establish unrecoverability.
- Keep C6 absolute strict-link acceptance blocked pending complete failure classification and agreed
  criterion. For C7, apply `phase6-ops-docs.md` §6 entry criteria and preserve separate/user-only release
  gates; D-009 alone is not generic release approval.

## 6. Verification and provenance

Read-only preparation only. No moves, source edits, tests, or Git-mutating commands were run. The embedded
historical snapshot was checked by filename against the current top-level plans tree at the timestamp above;
all 203 entries were present. The fresh strict checker result in §0 is a baseline observation, not a post-move
result or acceptance claim. Re-read the tree and regenerate the complete candidate artifact after any path
change and before seeking approval.

---

*Prepared for session 24 (Phase 6 C3 prep revision); no execution authority implied.*

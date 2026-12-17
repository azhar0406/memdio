# Phase 6 — C3 Prep (session 23)

**Date:** 2026-12-16 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY prep (no source edits, no file moves, no commit/push).
**Owns:** this file only (`plans/phase6-c3-prep-s23.md`). Source files are read-only.
**Sources:** `plans/phase6-execution-plan.md`, `plans/phase6-dryrun-path-audit.md`, `plans/phase6-docs-consolidation-plan.md`, plus `plans/phase6-readiness-s23.md` (§3), `plans/archive/CONSOLIDATION-SUMMARY.md`, and a live-tree read (`ls`/`find`/`grep`/checker) on 2026-12-16.
**Purpose:** hand the C3 (Plans librarian) and C5 (Audit-trail scribe) chunks an exact, reviewable archive move list, the current reference-integrity check commands, and a per-file scope map for the C5 manifest.

---

## 0. Scope and non-goals

- This is a **prep document**. No `git mv`, no `sed -i`, no edits to any other file. All commands below are **dry-run / read-only** unless explicitly labelled "at execution time".
- The **authoritative** move list is the regeneration command in §2.1. The embedded snapshot (§2.3) is exact **as of 2026-12-16**; concurrent agents add `plans/*.md` files, so the count drifts upward (observed 206 → 215 within this session). Re-run §2.1 immediately before executing C3.
- This doc supersedes the stale 47-file inventory in `phase6-docs-consolidation-plan.md` §3.4 (which the dryrun audit §2.1 flags as 147 files behind) as the C3 source of truth.

---

## 1. Governing rules (unchanged)

From `phase6-execution-plan.md` §1e / §2 row 11 / §4 C3 and `plans/archive/CONSOLIDATION-SUMMARY.md`:

1. **Leaf-move only** into a **flat** `plans/archive/` — **preserve filenames**; never rename, never create `phase0/{9 categories}` subdirectories. (The 9-category tree in `phase6-docs-consolidation-plan.md` §3.4 is retired by Flag 4.)
2. **Move-not-delete** (D-006): nothing created by this project is deleted. Use `git mv` at execution time so history is preserved.
3. **C3 owns** `plans/README.md` (new) + the leaf moves. **C5 owns** `plans/reference-manifest.txt` and `plans/archive/CONSOLIDATION-SUMMARY.md` (the latter **already exists** as an untracked stub — C5 finalises, does not recreate).
4. **Do not touch** `docs/history/legacy-plans/` (C1), root `README.md` / `GEMINI.md` / `memdio-issues.md` (C2), `plans/phase-plan.md` D5 row (C4), or `docs/release/` (C7).
5. `docs/releases/phase0/` is **frozen** (evidence of record, referenced by benchmark tooling) — no C3 action.

---

## 2. Exact archive move list

### 2.1 Authoritative regeneration command (run at exec time, read-only)

```bash
cd /home/node/work/memdio
find plans -maxdepth 1 -type f -name '*.md' \
  ! -name 'phase-plan.md' \
  ! -name 'phase-plan-r5.md' \
  ! -name 'phase6-execution-plan.md' \
  ! -name 'phase6-docs-consolidation-plan.md' \
  ! -name 'phase6-ops-docs.md' \
  ! -name 'phase6-dryrun-path-audit.md' \
  ! -name 'phase6-readiness-s23.md' \
  ! -name 'phase6-c2-rulings-brief.md' \
  ! -name 'phase6-c3-prep-s23.md' \
  ! -name 'stale-claims-*.md' \
  ! -name 'readme-link-check-*.md' \
  | sed 's#plans/##' | sort > /tmp/opencode/c3-move-list.txt
wc -l /tmp/opencode/c3-move-list.txt
```

Every file in that output is one `git mv plans/<file> plans/archive/` (executed later by C3, after supervisor sign-off). The exclusion set is the **LIVE set** (§2.2).

### 2.2 LIVE set — files that stay at `plans/` root (never moved)

| file | disposition |
|---|---|
| `phase-plan.md` | stays at `plans/` root |
| `phase-plan-r5.md` | stays at `plans/` root |
| `phase6-execution-plan.md` | stays at `plans/` root |
| `phase6-docs-consolidation-plan.md` | stays at `plans/` root |
| `phase6-ops-docs.md` | stays at `plans/` root |
| `phase6-dryrun-path-audit.md` | stays at `plans/` root |
| `phase6-readiness-s23.md` | stays at `plans/` root |
| `phase6-c2-rulings-brief.md` | stays at `plans/` root |
| `phase6-c3-prep-s23.md` | stays at `plans/` root |
| `stale-claims-inventory.md` | stays at `plans/` root |
| `stale-claims-recheck.md` | stays at `plans/` root |
| `readme-link-check-20261212.md` | stays at `plans/` root |

Rationale: `phase-plan.md` / `phase-plan-r5.md` are current-phase plans (C4 edits `phase-plan.md` D5); the `phase6-*` set is the governing execution / source / deferred / audit / prep chain; `stale-claims-*.md` is re-run by C4 and §3 check 2; `readme-link-check-20261212.md` is README link evidence. Note `phase6-stale-claims-20261212.md` does **not** match `stale-claims-*.md` and therefore **is** archived.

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

---

## 3. Current reference-integrity check commands

Read-only commands run on 2026-12-16 (baseline recorded here; re-run before/after C3).

### 3.1 Primary gate (execution plan §8.6, readiness §6)

```bash
python3 scripts/check_relative_links.py --root . --strict
# exit 0 requires FAIL=0 WARN=0
```

**Observed baseline 2026-12-16:** `Scanned 306 Markdown files, 218 relative link(s); OK=132 WARN=0 FAIL=86`. The 86 failures are **pre-existing** and dominated by 85 links into the vanished `.cao-tasks/20261205-phase0-resume/` tree plus the one typo in §3.4. C3 must prove **delta = 0** (no *new* failures from the move); reaching absolute `FAIL=0` is a C6/C4 concern, not a C3 move side-effect.

### 3.2 Pre-move `../` link audit (critical for a one-level-deeper move)

Leaf-moving from `plans/` to `plans/archive/` changes the meaning of every `../X` link in a moved file from `<root>/X` to `<root>/plans/X`. These currently resolve and **will break** unless rewritten to `../../X`:

```bash
python3 - <<'PYEOF'
import pathlib, re
LINK = re.compile(r'(?<!\!)\[[^\]]*\]\((?P<u>[^)]+)\)')
SKIP = ('#','http://','https://','mailto:')
for f in pathlib.Path('plans').glob('*.md'):
    for m in LINK.finditer(f.read_text(encoding='utf-8', errors='ignore')):
        u = m['u'].split('#',1)[0]
        if u.startswith('../') and (f.parent/u).exists():
            print(f'{f}:{u}')
PYEOF
```

**Observed 2026-12-16:** **57 resolving `../` links across 9 moved files** — `e6-acceptance-checklist.md`, `e6-verify-completion.md`, `phase3-abi3-decision.md`, `phase3-linux-targets.md`, `phase3-wheel-matrix.md`, `phase4-orchestration-spec.md`, `phase4-runbook-mac.md`, `release-cut-workflow.md`, `review-phase3-ci-matrix-analysis-20261212.md`. Each needs `../` → `../../` at execution time (a C3 content-extension, same class as the typo fix in §3.4 — supervisor to confirm).

### 3.3 Links from LIVE files into moved files

```bash
grep -n '\./phase-plan-r4\.md' plans/phase6-docs-consolidation-plan.md
```

**Observed 2026-12-16:** exactly **one** resolving link breaks: `plans/phase6-docs-consolidation-plan.md:300 → ./phase-plan-r4.md`. At execution, repoint it to `./archive/phase-plan-r4.md` (C3 owns this fix only if supervisor assigns it; otherwise flag for C4).

### 3.4 Known stale markers + typo (execution plan §2 row 9/10, §8.5 Gap A)

```bash
grep -n 'READY, NOT DELETED' plans/phase-plan.md                 # L55 -> C4
grep -n 'D5 Deletion Status' plans/stale-claims-recheck.md        # L76 ACTIVE -> C4
grep -n 'phase3-wheel极matrix' plans/phase3-linux-targets.md      # L320 -> C3 extension
grep -rl --exclude-dir=.git --exclude-dir=.venv --exclude-dir=node_modules 'phase-plan' --include='*.md' . | wc -l
```

All three markers are still present on 2026-12-16; the typo fix is `phase3-wheel极matrix.md → phase3-wheel-matrix.md`. The last command returned **63** files today (plan cites 49 — drifted).

### 3.5 Post-move gate (run after C3, before C5 sign-off)

```bash
python3 scripts/check_relative_links.py --root . --strict       # FAIL delta = 0 vs §3.1 baseline
git status --short -- plans/                                    # only R (rename) lines into plans/archive/
git diff --name-status -- plans/                               # R100 only; no M of any LIVE file
grep -n 'phase3-wheel极matrix' plans/archive/phase3-linux-targets.md  # no output (typo fixed)
ls plans/archive/CONSOLIDATION-SUMMARY.md                       # present (C5 finalises it)
```

Expected: no plain `M`/`D` entries on moved files; every moved file present at target; no rename of active `phase-plan*.md`; checker failures no higher than the recorded §3.1 baseline.

---

## 4. Per-file scope for the C5 manifest

C5 writes `plans/reference-manifest.txt`, one line per move. Target is always the flat `plans/archive/<filename>`; the **scope** tag comes from the §2.3 table and classifies provenance for the audit trail.

**Manifest line format (per file):**

```
plans/<file> -> plans/archive/<file>  chunk=C3  scope=<scope>  date=2026-12-16
```

**Scope vocabulary** (legacy 9 categories, adjusted for the flat layout; `work` is new):

| scope | meaning |
|---|---|
| `review` | `review-*.md` review rounds (all phases / `-s23` / `-session21`) |
| `evidence` | evidence indexes, inventories, matrices, locator maps |
| `analysis` | audits, claims hygiene, open-items / untracked inventories, action items |
| `verification` | `e6-verify-*`, acceptance checklist, prechecks/preflights, checks/tests |
| `gates` | gate decisions, risk register, exit criteria/audits, completion templates |
| `phase-plans` | `phase-plan-r2/r3/r4.md` (`phase-plan.md`/`-r5` stay live) |
| `phase-specific` | `phase1-*` … `phase9-*` working/plan docs |
| `workflows` | runbooks, `release-cut-workflow.md` |
| `addenda` | `d-mac-doc-addendum.md` |
| `work` | `work-*.md` session working files (new since 2026-12-12) |

C5 must also append the same rows to the existing `plans/archive/CONSOLIDATION-SUMMARY.md` stub (which already lists the 11 original migration rows + the Flag 4 rename); do not overwrite it.

**Handoff file:** `/tmp/opencode/c3-move-list.txt` from §2.1 is the exact ordered input; C5 iterates it and emits one manifest line per entry using the §2.3 scope map.

---

## 5. Open items / supervisor confirmations

1. **LIVE-set judgment call:** `phase6-user-gated-items.md` is currently in the move list (scope `phase-specific`). It documents still-open gating rules (D-009/D-010/D-011); if it should stay live, add `! -name 'phase6-user-gated-items.md'` to §2.1 (list becomes 202).
2. **57 `../` rewrites (§3.2)** and **1 inbound link (§3.3)**: confirm whether C3 extends scope to fix these content links at execution, or defers them to C4. Without the fixes, the strict checker will gain failures even though filenames are preserved.
3. **Typo fix (§3.4)** is a proposed C3 extension (execution plan §8.5 Gap A / readiness §3); confirm ownership.
4. **Absolute gate vs delta:** §3.1 baseline is `FAIL=86`; execution-plan §8.6 target is `FAIL=0`. Agree that C3 is judged on **delta = 0** and the absolute target is a separate C6 cleanup of vanished `.cao-tasks/` links.
5. **Counts drift:** re-run §2.1 at execution; do not hard-code 203.

---

## 6. Grounding

`plans/phase6-execution-plan.md` (§1e, §2 rows 9–13, §3 checks 1–6, §4 C3/C5, §8), `plans/phase6-dryrun-path-audit.md` (§1.2, §1.4, §2.1), `plans/phase6-docs-consolidation-plan.md` (§3.4 C3.5–C3.13, §4 C4/C5, §8), `plans/phase6-readiness-s23.md` (§0, §3, §5), `plans/archive/CONSOLIDATION-SUMMARY.md`. Live-tree reads on 2026-12-16: `ls`/`find`/`grep`, `git status --short`, `python3 scripts/check_relative_links.py --root . --strict`. No files moved or edited except this plan file.

---

*Prepared for session 23 (Phase 6 C3 prep).*

# Phase 6 — Documentation Consolidation Plan (Post-Claude-Purge)

**Task:** D-11 · **Output:** this file only · **Date:** 2026-12-12
**Context:** Following the 2026-12-12 removal of all Claude-specific docs (`CLAUDE.md`, `WARP.md`, `CLAUDE_INTEGRATION.md`, `.claude/`), consolidate repository documentation into a clear, maintainable structure with a single agent pointer (`AGENTS.md` only). Read-only plan: no edits except this file.

---

## Executive Summary

The 2026-12-12 Claude-purge removed:
- `CLAUDE.md` (132 B) — redundant squad pointer
- `WARP.md` (217 B) — empty placeholder
- `CLAUDE_INTEGRATION.md` (1,892 B) — agent-specific integration doc
- `.claude/` directory — Claude Desktop configuration

This plan maps the remaining documentation landscape to a clean structure:
- **Root:** Product docs + session state + single agent pointer (`AGENTS.md`)
- **`docs/` tree:** Archived history, release artifacts
- **`plans/` archive:** Consolidate completed plans into versioned subfolders

---

## 1. Current Documentation Inventory (2026-12-12)

### 1.1 Root Markdown Files

| File | Size | Purpose | Keep? | Notes |
|------|------|---------|-------|-------|
| `README.md` | ~13KB | Product doc | YES | Contains unsourced perf table (L18-26) |
| `rust-ai-tooling.md` | ~6KB | Rust routing rules | YES | Referenced by AGENTS.md |
| `GEMINI.md` | 132 B | Squad pointer | MAYBE | Redundant if only AGENTS.md is the single pointer |
| `AGENTS.md` | 453 B | Squad pointer + Rust tooling | **YES (KEEP ONLY THIS)** | The single agent pointer convention |
| `status.md` | 179 lines | Session state | YES | Live supervisor state, untracked |
| `backlog.md` | 48 lines | Session state | YES | Live supervisor state, untracked |
| `decisions.md` | 35 lines | Session state | YES | Live supervisor state, untracked |
| `memdio-issues.md` | - | Issue tracking | MAYBE | Could move to `docs/` or consolidate |
| `memdio-rs/README.md` | - | Rust lib doc | YES | Keep in submodule root |
| `memorybench-provider/README.md` | - | Provider doc | YES | Keep in submodule root |
| `integrations/README.md` | - | Integrations doc | YES | Keep in submodule root |

**Total root .md:** 19 files (counted via `ls -1 *.md | wc -l`)

### 1.2 `docs/` Tree Structure

```
docs/
├── history/
│   ├── artifacts-2026-12-11/ (10 .md files ~66KB)
│   │   ├── INDEX.md
│   │   ├── dev-result.md
│   │   ├── e3-decision-request-review.md
│   │   ├── e4-runbook-result-accuracy.md
│   │   ├── macos-wheel-check-proposal-review.md
│   │   ├── release-handoff-review.md
│   │   ├── release-handoff-review-2.md
│   │   ├── rust-analyzer-crash.md
│   │   ├── wheel-link-validation-execution-review-2.md
│   │   └── wheel-link-validation-execution-review-2-caveats.md
│   ├── IMPLEMENTATION_PLAN.md (2KB)
│   ├── MVP_PLAN.md (2KB)
│   ├── memdio-complete-plan.md (37KB)
│   └── progress-checklist.md (2.8KB)
└── releases/
    └── phase0/ (5 .md + 5 .json pairs, ~23KB)
        ├── postfix-gate-a37-long.md
        ├── postfix-gate-a37-long.json
        ├── postfix-gate-a37-short.md
        ├── postfix-gate-a37-short.json
        ├── postfix-gate-mac-long.md
        ├── postfix-gate-mac-long.json
        ├── postfix-gate-mac-short.md
        ├── postfix-gate-mac-short.json
        └── provenance.md
```

**`docs/` totals:** ~176KB, 22 .md files

### 1.3 `plans/` Directory

Current state: 47 .md files (~864KB, 8,868 lines pattern)

**Key categories:**
- **Phase plans:** `phase-plan-r2.md`, `phase-plan-r3.md`, `phase-plan-r4.md`, `phase-plan-evidence-audit.md`
- **Review plans:** `review-e6-runbook.md`, `review-state-docs.md`, `review-r*` series (R5-R13)
- **Evidence index:** `evidence-index.md` (85KB)
- **Verification docs:** `e6-verify-*.md`, `e6-acceptance-checklist.md`
- **Analysis docs:** `stale-claims-inventory.md`, `open-items-register.md`
- **Gate docs:** `phase0-risk-register.md`, `action-items.md`
- **Phase-specific:** `phase1-gate-execution.md`, `phase2-python-ci.md`, `phase3-wheel-matrix.md`, `phase4-bench-parity.md`, `phase5-parity.md`, `phase6-ops-docs.md`
- **Workflows:** `release-cut-workflow.md`

---

## 2. Single Agent Pointer Convention

### 2.1 Convention Definition

**Rule:** Repository root contains exactly ONE agent pointer file: `AGENTS.md`

**Rationale:**
- Eliminates confusion when multiple agent pointers exist (`CLAUDE.md`, `GEMINI.md`, `WARP.md`)
- Single source of truth for which squad/agent system the project uses
- AGENTS.md already contains the squad pointer + rust-ai-tooling directive

### 2.2 AGENTS.md Current Content

```markdown
## Squad Collaboration

This project uses squad for multi-agent collaboration. Run `squad help` for all commands and usage guide.

## Rust AI Tooling

Any Rust work MUST follow [rust-ai-tooling.md](./rust-ai-tooling.md) — it routes the `rust-analyzer` / `rust-mcp` / `cratesio` MCP servers (project-local in `opencode.json`), the BeautifulRust + ohmyrust skills (`.agents/skills/`), and the kache build cache (`.cargo/config.toml`, do not disable).
```

### 2.3 Action Required

**Decision point for operator:**

**Option A (Strict):** Keep ONLY `AGENTS.md` as the single agent pointer. Delete `GEMINI.md`.

**Option B (Lenient):** Keep `AGENTS.md` as the PRIMARY pointer, but retain `GEMINI.md` as a legacy pointer (documented as secondary/background).

**Recommendation:** Option A — strict single pointer convention. The `GEMINI.md` file is byte-identical redundant content per `HANDOFF-2026-12-11-supervisor-restart.md` observations.

---

## 3. Docs Consolidation Strategy

### 3.1 Principles

1. **Root clarity:** Product docs + session state + single agent pointer
2. **Archive structure:** `docs/` for historical artifacts, `plans/` for planning docs
3. **Versioned organization:** Group plans by phase/version for maintainability
4. **No dead links:** Consolidation must preserve all internal references
5. **In-place ремонта:** Prefer moving/reorganizing over deletion unless explicitly stale

### 3.2 Root Cleanup

**Keep at root:**
- `README.md` — product doc (action: verify perf table sourcing)
- `rust-ai-tooling.md` — cross-referenced rule file
- `AGENTS.md` — single agent pointer
- `status.md`, `backlog.md`, `decisions.md` — live session state
- Submodule READMEs (`memdio-rs/`, `memorybench-provider/`, `integrations/`)

**Action items:**
- [ ] Verify README.md performance table sourcing (L18-26) — ensure all numbers reference ≥5-repeat median+IQR reports or mark unverified
- [ ] Decide on `GEMINI.md` (Option A: delete; Option B: banner as secondary)
- [ ] Evaluate `memdio-issues.md` — consider move to `docs/history/` if it's static archival content

### 3.3 `docs/` Structure

**Current structure is sound:** Keep `docs/history/` and `docs/releases/` organization.

**Action items:**
- [ ] Add `docs/README.md` to explain the archive structure:
  - `history/` — Session artifacts, analysis docs, historical plans
  - `releases/` — Release-specific documentation gate artifacts
- [ ] Ensure all `docs/history/artifacts-2026-12-11/*.md` files are properly indexed
- [ ] Consider consolidating `docs/history/` top-level plans (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`) into a `legacy-plans/` subfolder for clarity

### 3.4 `plans/` Archive Strategy

**Problem:** 47 loose .md files in `plans/` (`ls -1 plans/*.md | wc -l`) is unmanageable long-term.

**Solution:** Organize into versioned subfolders by phase/completion date.

**Proposed structure:**
```
plans/
├── active/                    # Current phase plans (normally 0-2 files)
│   └── phase6-docs-consolidation-plan.md
├── archive/
│   ├── phase0/
│   │   ├── review/
│   │   │   ├── review-e6-runbook.md
│   │   │   ├── review-state-docs.md
│   │   │   ├── review-r5-state-docs-verify.md
│   │   │   ├── review-r6-e6-runbook-baseline.md
│   │   │   ├── review-r7-phase-plan.md
│   │   │   ├── review-r8-evidence-index.md
│   │   │   ├── review-r9-phase-plan-r2.md
│   │   │   ├── review-r10-fixes.md
│   │   │   ├── review-r11-phase-plan-r3.md
│   │   │   ├── review-r12-phase-plan-r4.md
│   │   │   ├── review-r13a-e6-runbook-final.md
│   │   │   └── review-r13b-e6-runbook-final.md
│   │   ├── evidence/
│   │   │   ├── evidence-index.md
│   │   │   └── phase-plan-evidence-audit.md
│   │   ├── analysis/
│   │   │   ├── stale-claims-inventory.md
│   │   │   ├── stale-claims-recheck.md
│   │   │   ├── open-items-register.md
│   │   │   ├── untracked-inventory.md
│   │   │   └── action-items.md
│   │   ├── verification/
│   │   │   ├── e6-verify-a37.md
│   │   │   ├── e6-verify-completion.md
│   │   │   ├── e6-verify-mac.md
│   │   │   └── e6-acceptance-checklist.md
│   │   ├── gates/
│   │   │   ├── phase0-risk-register.md
│   │   │   ├── e6-gate-contract-decision.md
│   │   │   ├── e6-locale-ruling-analysis.md
│   │   │   ├── e6-reviewer-a-protocol.md
│   │   │   └── e6-staging-integrity.md
│   │   ├── workflows/
│   │   │   └── release-cut-workflow.md
│   │   ├── phase-plans/
│   │   │   ├── phase-plan.md
│   │   │   ├── phase-plan-r2.md
│   │   │   ├── phase-plan-r3.md
│   │   │   └── phase-plan-r4.md
│   │   ├── phase-specific/
│   │   │   ├── phase1-gate-execution.md
│   │   │   ├── phase2-python-ci.md
│   │   │   ├── phase3-wheel-matrix.md
│   │   │   ├── phase4-bench-parity.md
│   │   │   ├── phase5-parity.md
│   │   │   ├── phase6-ops-docs.md
│   │   │   └── phase-plan-r2.md
│   │   └── addenda/
│   │       ├── d-mac-doc-addendum.md
│   │       └── review-verification-d-c.md
│   └── phase1/ (future, when Phase 1 completes)
│       └── [...]
└── README.md                  # Archive organization guide
```

**Benefits:**
- `plans/` root stays clean with only active plans
- Historical context preserved under logical categories
- Easy to locate "what happened in Phase 0 review rounds"
- Clear separation between active work and archival material

---

## 4. Ordered Consolidation Checklist

### Phase 6.C1 — Root Cleanup (Day 1)

- [ ] **C1.1:** Read `README.md` L18-26 performance table
- [ ] **C1.2:** Trace each performance number to a ≥5-repeat median+IQR report in `docs/` or `plans/`
- [ ] **C1.3:** Document sourcing in `README.md` footer or inline citation, OR mark table as "UNVERIFIED — needs Phase 4 benchmark data"
- [ ] **C1.4:** Decision from operator on `GEMINI.md`: delete OR banner with "LEGACY — see AGENTS.md as primary pointer"
- [ ] **C1.5:** If `GEMINI.md` is deleted, verify no references exist (`git grep "GEMINI.md"`)
- [ ] **C1.6:** Evaluate `memdio-issues.md`: if static, move to `docs/history/`; if live, keep at root with session state

### Phase 6.C2 — `docs/` Structure Enhancement (Day 1)

- [ ] **C2.1:** Create `docs/README.md` with:
  - Purpose of `docs/history/` vs `docs/releases/`
  - Index pointers to major artifact sets
  - Convention for adding new artifacts
- [ ] **C2.2:** Create `docs/history/legacy-plans/` subfolder
- [ ] **C2.3:** Move `docs/history/IMPLEMENTATION_PLAN.md` → `docs/history/legacy-plans/`
- [ ] **C2.4:** Move `docs/history/MVP_PLAN.md` → `docs/history/legacy-plans/`
- [ ] **C2.5:** Move `docs/history/memdio-complete-plan.md` → `docs/history/legacy-plans/`
- [ ] **C2.6:** Move `docs/history/progress-checklist.md` → `docs/history/legacy-plans/`
- [ ] **C2.7:** Verify no broken internal links after moves (`grep -r "IMPLEMENTATION_PLAN" docs/` etc.)

### Phase 6.C3 — `plans/` Archive Setup (Day 2)

- [ ] **C3.1:** Create `plans/active/` directory
- [ ] **C3.2:** Move `plans/phase6-docs-consolidation-plan.md` to `plans/active/` (or create symlink)
- [ ] **C3.3:** Create `plans/archive/` directory
- [ ] **C3.4:** Create `plans/archive/phase0/` directory structure as per §3.4:
  - `review/`, `evidence/`, `analysis/`, `verification/`, `gates/`, `workflows/`, `phase-plans/`, `phase-specific/`, `addenda/`
- [ ] **C3.5:** **REVIEW** category moves:
  - All `review-*.md` files → `plans/archive/phase0/review/`
- [ ] **C3.6:** **EVIDENCE** category moves:
  - `evidence-index.md` → `plans/archive/phase0/evidence/`
  - `phase-plan-evidence-audit.md` → `plans/archive/phase0/evidence/`
- [ ] **C3.7:** **ANALYSIS** category moves:
  - `stale-claims-inventory.md` → `plans/archive/phase0/analysis/`
  - `stale-claims-recheck.md` → `plans/archive/phase0/analysis/`
  - `open-items-register.md` → `plans/archive/phase0/analysis/`
  - `untracked-inventory.md` → `plans/archive/phase0/analysis/`
  - `action-items.md` → `plans/archive/phase0/analysis/`
- [ ] **C3.8:** **VERIFICATION** category moves:
  - `e6-verify-a37.md` → `plans/archive/phase0/verification/`
  - `e6-verify-completion.md` → `plans/archive/phase0/verification/`
  - `e6-verify-mac.md` → `plans/archive/phase0/verification/`
  - `e6-acceptance-checklist.md` → `plans/archive/phase0/verification/`
- [ ] **C3.9:** **GATES** category moves:
  - `phase0-risk-register.md` → `plans/archive/phase0/gates/`
  - `e6-gate-contract-decision.md` → `plans/archive/phase0/gates/`
  - `e6-locale-ruling-analysis.md` → `plans/archive/phase0/gates/`
  - `e6-reviewer-a-protocol.md` → `plans/archive/phase0/gates/`
  - `e6-staging-integrity.md` → `plans/archive/phase0/gates/`
- [ ] **C3.10:** **WORKFLOWS** category moves:
  - `release-cut-workflow.md` → `plans/archive/phase0/workflows/`
- [ ] **C3.11:** **PHASE PLANS** category moves:
  - `phase-plan.md` → `plans/archive/phase0/phase-plans/`
  - `phase-plan-r2.md` → `plans/archive/phase0/phase-plans/`
  - `phase-plan-r3.md` → `plans/archive/phase0/phase-plans/`
  - [`phase-plan-r4.md`](./phase-plan-r4.md) → `plans/archive/phase0/phase-plans/`
- [ ] **C3.12:** **PHASE SPECIFIC** category moves:
  - `state-docs-fixes.md` → `plans/archive/phase0/phase-specific/`
  - `review-phase-plan-evidence.md` → `plans/archive/phase0/phase-specific/`
  - `review-phase-plan-r2-detailed.md` → `plans/archive/phase0/phase-specific/`
  - `review-phase-plan-r2.md` → `plans/archive/phase0/phase-specific/`
  - `phase1-gate-execution.md` → `plans/archive/phase0/phase-specific/`
  - `phase2-python-ci.md` → `plans/archive/phase0/phase-specific/`
  - `phase3-wheel-matrix.md` → `plans/archive/phase0/phase-specific/`
  - `phase4-bench-parity.md` → `plans/archive/phase0/phase-specific/`
  - `phase5-parity.md` → `plans/archive/phase0/phase-specific/`
  - `phase6-ops-docs.md` → `plans/archive/phase0/phase-specific/`
  - `e6-completion-template.md` → `plans/archive/phase0/phase-specific/`
- [ ] **C3.13:** **ADDTENDA** category moves:
  - `d-mac-doc-addendum.md` → `plans/archive/phase0/addenda/`
  - `review-verification-d-c.md` → `plans/archive/phase0/addenda/`
- [ ] **C3.14:** Bulk move script verification: dry-run first, then execute with `git mv` to preserve history
- [ ] **C3.15:** Verify `plans/` root is empty except `plans/active/` and `plans/archive/`
- [ ] **C3.16:** Run `git grep` for all moved filenames to catch broken references
- [ ] **C3.17:** Create `plans/README.md` explaining:
  - Active plans live in `plans/active/`
  - Completed plans move to `plans/archive/phase<N>/`
  - Category organization pattern

### Phase 6.C4 — Reference Integrity Check (Day 2-3)

- [ ] **C4.1:** Run `git grep "phase-plan.md"` and update paths to point to `plans/archive/phase0/phase-plans/phase-plan.md`
- [ ] **C4.2:** Run `git grep "evidence-index.md"` and update paths to point to `plans/archive/phase0/evidence/evidence-index.md`
- [ ] **C4.3:** Run `git grep "review-"` catch-all and update all reviewed cross-references
- [ ] **C4.4:** Update references in `status.md`, `backlog.md`, `decisions.md` to new archive paths
- [ ] **C4.5:** Update `AGENTS.md` if any Rust-tooling path changes (none expected)
- [ ] **C4.6:** Run `git status` to verify no untracked reference breakage
- [ ] **C4.7:** Create a `plans/reference-manifest.txt` documenting all path mappings for future migrations

### Phase 6.C5 — Final Validation (Day 3)

- [ ] **C5.1:** Verify root has only: README.md, rust-ai-tooling.md, AGENTS.md, [GEMINI.md if retained], session state trio, submodule READMEs
- [ ] **C5.2:** Verify `docs/README.md` exists and accurately describes archive structure
- [ ] **C5.3:** Verify `docs/history/legacy-plans/` contains 4 legacy plans
- [ ] **C5.4:** Verify `plans/active/` contains only current-phase plans
- [ ] **C5.5:** Verify `plans/archive/phase0/` contains all Phase 0 plans organized by category
- [ ] **C5.6:** Run full `git grep` for all old paths; ensure zero matches
- [ ] **C5.7:** Create final summary document: `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` cataloging all moves and decisions
- [ ] **C5.8:** Update `status.md` L175 to reflect plans/ restructure (if tracking plan locations)

---

## 5. Context from Existing Work

This plan integrates with or depends on existing Phase 6 work:

1. **`plans/phase6-ops-docs.md`** — Comprehensive Phase 6 execution plan focusing on:
   - Runbook consolidation (`docs/release/runbook.md`)
   - Doc drift sweep tooling
   - Remote-host lifecycle automation
   - Evidence index rebuild
   - Archive organization (this plan's work is a subset)

2. **`plans/stale-claims-inventory.md`** — Existing inventory of hash/status drift; provides input for reference integrity checks

3. **`HANDOFF-2026-12-11-supervisor-restart.md`** §§4,5,6 — Documents the Claude-purge precedent and documentation triage

4. **`.cao-tasks/20261205-phase0-resume/root-doc-triage-20261211.md`** — Earlier triage of root docs (7 review scatter files now resolved by purge and this consolidation)

Relationship: This plan (`phase6-docs-consolidation-plan.md`) is **read-only reorganization**; `phase6-ops-docs.md` is **content production + automation**. Both are Phase 6 deliverables but address different work streams.

---

## 6. Risk Mitigation

### 6.1 Reference Breakage Risk

**Risk:** Moving files breaks internal links scattered across 47 plan files + root docs

**Mitigation:**
- C4 reference integrity check (exhaustive `git grep` sweep)
- `plans/reference-manifest.txt` auditable trail
- Bulk moves via `git mv` preserves history; path updates are deliberate

### 6.2 Operator Decision Awaiting

**Risk:** `GEMINI.md` fate undecided; affects single-pointer convention clarity

**Mitigation:**
- Present both options (A: strict delete, B: lenient banner) explicitly in §2.2
- No work dependent on this decision except C1.4-C1.5 (quick conditional)

### 6.3 Session State Confusion

**Risk:** Moving `status.md`/`backlog.md`/`decisions.md` would break live supervisor workflow

**Mitigation:**
- Explicitly keep these three at root (§1.1, §3.2)
- Mark as "live session state, not release docs" in consolidation rationale

### 6.4 Archive Bloat

**Risk:** Reorganizing doesn't reduce storage turnover; moves 864KB of plans around without deletion

**Mitigation:**
- Consolidation's goal is organization, not deletion; content value is preserved
- Future phases can prune actively (e.g., Phase 6.C7 could add a "stale analysis cleanup" step if needed)

---

## 7. Open Questions for Operator

1. **Decision on `GEMINI.md`**: Strict delete (Option A) or banner in-place (Option B)? — Affects C1.4-C1.5
2. **README.md performance table**: Verify source citations or explicitly mark as unverified pending Phase 4 benchmark data? — Affects C1.2-C1.3
3. **`memdio-issues.md` disposition**: Move to `docs/history/` if static, or keep at root as live tracker? — Affects C1.6
4. **`phase6-ops-docs.md` coordination**: Should this consolidation plan be merged into `phase6-ops-docs.md` as a sub-section, or kept separate? — Affects future execution planning
5. **Archive strategy preference**: Is the 9-category structure (`review/evidence/analysis/verification/gates/workflows/phase-plans/phase-specific/addenda`) overkill? Could simplify to 4-5 categories if operator prefers lean structure.

---

## 8. Success Criteria (Checkable Exit Conditions)

- [ ] `plans/` root contains only `active/` and `archive/` directories plus `README.md`
- [ ] `plans/active/` contains exactly 0-2 current-phase plans
- [ ] `plans/archive/phase0/` contains all 47 pre-consolidation plan files organized by category
- [ ] Root contains exactly one agent pointer (`AGENTS.md`) OR two (`AGENTS.md` + bannered `GEMINI.md` per operator decision)
- [ ] `docs/` has a `README.md` explaining `history/` vs `releases/` structure
- [ ] Zero `git grep` matches for broken references (all old paths migrated)
- [ ] `plans/reference-manifest.txt` documents all path mappings
- [ ] `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` catalogs decisions and moves

---

## 9. Grounding Sources

This plan was built from:
- Git tree read: `ls -1 *.md`, `ls -1 plans/*.md`, `find docs/ -name "*.md"`
- Git history scan: Observations from `HANDOFF-2026-12-11-supervisor-restart.md`
- Phase 6 doc: `plans/phase6-ops-docs.md` (sections on archive strategy, root scatter)
- File measurements: `wc -l`, `du -sh`
- Cross-reference verification: `grep -r "CURRENT_PATH" .`

No remote access, no doc edits, no credentials used. Read-only analysis only.

---

## 10. What Could NOT Be Verified

1. **Live reference coverage**: Exhaustive `git grep` across entire tracked docset for all 47 plan files is deferred to execution phase C4 (this plan identifies the search patterns)
2. **`memdio-issues.md` content**: Did not read `memdio-issues.md` to determine if it's static archival or live tracking — deferred to operator decision C1.6
3. **Operator preferences**: Archive category granularity (Q5), single-pointer vs dual-pointer leniency (Q1) are opinion choices not derivable from existing docs
4. **Integration with `phase6-ops-docs.md`**: Whether merge or coexistence is preferred is a workflow decision (Q4)

---

**Plan Status:** DRAFT — awaiting operator review of open questions (§7) and approval of consolidation checklist (§4) before any file moves.

**Next action:** Operator decision on Q1-Q5, then proceed to Phase 6.C1-C5 execution under user-authorized file-move commands.

# Untracked-Artifact Inventory

Generated 2026-12-11 by untracked-artifact-inventory worker.
Source of truth: `git status --porcelain` + `git ls-files --others --exclude-standard` run from the repo root (`/Users/azhar/Documents/E-Drive/Projects/memdio`). All untracked items are non-ignored (the gitignored set is `.cao-tasks/`, `.squad/`, `.claude/`, `.codebase-memory/`, `.venv/`, `.env`, `target/`, `.DS_Store`, `uv.lock`, and the per-tool agent stubs `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`/`WARP.md`).

No files were deleted, moved, or modified by this task.

## Summary

| # | Path | Category | Size | Files | Recommendation |
|---|------|----------|------|-------|----------------|
| 1 | `.agents/` | docs / evidence (agent skills) | ~776K | 146 | keep |
| 2 | `.cargo/config.toml` | cache / build config | 4.0K | 1 | keep (flag CI) |
| 3 | `backlog.md` | plans / status | ~5.1K | 1 | keep |
| 4 | `decisions.md` | plans / status | ~3.2K | 1 | keep |
| 5 | `docs/history/artifacts-2026-12-11/` | evidence / docs | ~84K | 10 | keep |
| 6 | `opencode.json` | config | ~0.4K | 1 | keep (flag CI/tooling) |
| 7 | `plans/` | plans / evidence | ~392K | 19 | keep |
| 8 | `rust-ai-tooling.md` | docs | ~6.2K | 1 | keep |
| 9 | `skills-lock.json` | config (lock) | ~1.0K | 1 | keep |
| 10 | `status.md` | plans / status | ~25.3K | 1 | keep |

Total untracked: 182 files, top-level entries 10, plus 2 git-ignored-looking-but-actually-listed items (see below).

## Per-path detail

### 1. `.agents/` — docs / evidence (agent skills)

`.agents/skills/` tree (146 files, ~776K):

| Subtree | Size | Contents |
|---------|------|----------|
| `.agents/skills/ohmyrust/` | 72K | `SKILL.md`, `agents/openai.yaml`, `assets/{ci.yml,clippy.toml,deny.toml,justfile,lints.toml}`, 8 `references/*.md` |
| `.agents/skills/rust-best-practices/` | 368K | `SKILL.md`, 5 eval case dirs (`bevy-arena-regen`, `log-summary-cli`, `refactor-inventory-module`, `semver-library-api`) with `case.yaml`, `files/`, `graders/`, `place-files.sh`, `prompt.md`; 6 `references/*.md` |
| `.agents/skills/rust-port/` | 152K | `SKILL.md`, 2 eval case dirs (`port-c-config-parser`, `port-python-task-graph`) with `case.yaml`, `files/`, `graders/`, `place-files.sh`, `prompt.md` |
| `.agents/skills/rust-review/` | 184K | `SKILL.md`, 2 eval case dirs (`review-bevy-arena`, `review-inventory-module`) with `case.yaml`, `files/`, `graders/`, `place-files.sh`, `prompt.md` |

Category: agent-skill definitions and eval harnesses (docs/evidence, not app source).
**Recommendation: keep.** These are referenced by the routing table in `AGENTS.md` ("Skills: rust-best-practices, rust-port, rust-review, ohmyrust — AVAILABLE") and by `skills-lock.json`. They should be versioned or explicitly excluded from tracking; do NOT delete.

⚠️ **CI flag:** not app source, but CI and agent setup both consume `.agents/skills/`. If the project intends to ship/verify skills, these are CI-relevant. Do not sweep them into `.gitignore` without confirming with the supervisor.

### 2. `.cargo/config.toml` — cache / build config

Project-local `kache` build-cache configuration: `[build] rustc-wrapper = "kache"` plus `HOST_CC`/`HOST_CXX`/`CC_KNOWN_WRAPPER_CUSTOM = "kache"`.

**Recommendation: keep (flag CI).** It is untracked and is a real build configuration that the "Rust AI Tooling" routing table depends on. If CI builds are expected to go through kache, this file must be committed or explicitly gitignored with a documented reason. Not a scratch artifact.

### 3. `backlog.md` — plans / status (~5.1K)

Supervisor backlog: ready-task roster, phase-gate rules (Phase 0, E held), S4-1..S4-6 task list.
**Recommendation: keep.** It is the live source for in-flight work; not stale. (Note: per `status.md` the "Backlog/decisions files" item was listed as "missing" in an earlier session, but they exist now — see note below.)

### 4. `decisions.md` — plans / status (~3.2K)

Rulings D-001 (Mac BOX 3.1(c) locale, OPEN, user ruling required), D-002 (fleet deploy, DONE), D-003 (working mode while E held).
**Recommendation: keep.** Contains an open question (D-001) — do not archive until the user rules.

### 5. `docs/history/artifacts-2026-12-11/` — evidence / docs (~84K, 10 files)

Archived pre-session artifacts moved out of the repo root by the "root-artifact archival" pass: `INDEX.md`, `dev-result.md`, `e3-decision-request-review.md`, `e4-runbook-result-accuracy.md`, `macos-wheel-check-proposal-review.md`, `release-handoff-review.md`, `release-handoff-review-2.md`, `rust-analyzer-crash.md` (33K), `wheel-link-validation-execution-review-2.md`, `wheel-link-validation-execution-review-2-caveats.md`.
**Recommendation: keep (evidence/history).** These are historical evidence — do not delete. Consider whether they should be versioned (they are untracked and hold sensitive-looking session results; verify no secrets before committing — `dev-result.md` was sourced from `.cao-tasks`, which is gitignored).

### 6. `opencode.json` — config (~383 bytes)

Project-local OpenCode config wiring the `rust-analyzer`, `rust-mcp`, and `cratesio` MCP servers ("type": "local").
**Recommendation: keep (flag tooling/CI).** This is the project's actual local tooling config — it is what the routing table depends on. `.gitignore` does **not** ignore it. Note: `AGENTS.md` refers to it, but `AGENTS.md` itself is gitignored (a per-tool stub), so this is the live one.

### 7. `plans/` — plans / evidence (~392K, 19 files)

Analysis and review documents produced by the current session:

| File | Size | Notes |
|------|------|-------|
| `evidence-index-updated.md` | 3.3K | Updated index after root-artifact archival (header says "Read-only pass: file headers only") |
| `evidence-index.md` | 83.9K | Phase 0 evidence index (P12), largest untracked file |
| `e6-locale-ruling-analysis.md` | 17.5K | |
| `phase-plan.md` | 12.9K | Phase 0–6 plan (per `backlog.md`: Phase 0 HIGH confidence; rest INFERRED) |
| `phase0-risk-register.md` | 26.1K | |
| `phase1-gate-execution.md` | 18.5K | |
| `phase2-python-ci.md` | 6.9K | |
| `phase3-wheel-matrix.md` | 11.4K | |
| `phase4-bench-parity.md` | 15.5K | |
| `phase5-parity.md` | 8.3K | |
| `phase6-ops-docs.md` | 33.0K | |
| `release-cut-workflow.md` | 12.4K | |
| `review-e6-runbook.md` | 21.3K | |
| `review-phase-plan-evidence.md` | 20.8K | |
| `review-phase-plan-r2-detailed.md` | 21.5K | |
| `review-phase-plan-r2.md` | 8.9K | Supersedes/revises earlier plan |
| `review-state-docs.md` | 6.9K | |
| `review-verification-d-c.md` | 10.2K | |
| `stale-claims-inventory.md` | 19.5K | |

**Recommendation: keep (evidence/plans).** These are the live planning/review artifacts of the session (the supervisor's own `backlog.md` lists them as outputs). Do not delete or archive mid-session; they are all plausibly superseded by future revisions, which is normal.

### 8. `rust-ai-tooling.md` — docs (~6.2K)

Project-local Rust toolchain routing instructions (rust-analyzer / rust-mcp / cratesio / ohmyrust / kache, BeautifulRust skills, kache cache — do not disable).
**Recommendation: keep.** Referenced by the top-level routing table in `AGENTS.md`. Not app source.

### 9. `skills-lock.json` — config (lock) (~1.0K)

Lock file recording `rust-best-practices`, `rust-port`, `rust-review`, (and presumably `ohmyrust`) with `source` (morganlinton/BeautifulRust), pinned commit and `computedHash`.
**Recommendation: keep.** Paired with `.agents/skills/`; it is the integrity anchor for the skills tree. Do not delete the lock without deleting the skills.

### 10. `status.md` — plans / status (~25.3K)

Supervisor session-state file (updated 2026-12-11): session state, worker log, "rust-analyzer MCP is non-functional" issue, tool-availability matrix, open items awaiting user decision (RA fix / fleet deploy / backlog-decisions missing).
**Recommendation: keep.** Live state doc — do not archive while session is active.

## Flagged: nothing in this inventory is app source code or anything CI would need to compile

- No `.rs`/`.py`/`.toml` build sources, no `tests/`, no `.github/` workflows, no `Makefile`/`justfile` outside `.agents/skills/ohmyrust/assets/` are among the untracked items.
- Note: `.agents/skills/ohmyrust/assets/ci.yml` IS a CI workflow template — it is a skill asset, not the project's own workflow, and it is not tracked. Treat as "skill asset, keep," not as project source.
- `.cargo/config.toml` and `opencode.json` are build/tool configs: keep, but both are currently untracked, so CI and agent setup will differ between machines unless they are committed (or explicitly gitignored with a reason). Neither is ignored by `.gitignore`.

## Notes / observations

- `status.md` and `backlog.md`/`decisions.md` say backlog/decisions files "do not exist yet" in an earlier session — they now do, consistent with the rest of the untracked set. This is a reconciliation note, not a blocker.
- `plans/evidence-index.md` (83.9K) and `plans/evidence-index-updated.md` (3.3K) appear to be near-duplicate index snapshots; this is a duplication finding, not an inventory error — flagged for the supervisor rather than resolved.
- All untracked text files were reviewed at the header level only; full-body review was not required for the inventory.

## Verification trail

- `git status --porcelain` — 10 top-level `??` entries, none with `M`/`A`/`D` flags.
- `git ls-files --others --exclude-standard` — 182 files (1 `.cargo` + 146 `.agents` + 10 `docs/history` + 19 `plans` + top-level `backlog.md`, `decisions.md`, `opencode.json`, `rust-ai-tooling.md`, `skills-lock.json`, `status.md`).
- `du -sh` and `wc -c` used for sizes.
- Nothing was deleted, moved, modified, or committed.

# Phase 6 — docs merge map (stale doc → replacement → exact deletion/edit → frozen-gate paths)

**Date:** 2026-12-12 · **Mode:** PLANNING-ONLY (no source edits, no moves, no deletion, no commit/push).
**Inputs:** `plans/phase6-execution-plan.md` (chunks C1–C7, §0–§8), `decisions.md` (D-006 L44, D-010 L23, D-011 L19), `.cao-tasks/20261212-phase6/must-not-automate-checklist.md` (M1–M9/S1–S9/EXT1–EXT9), `plans/stale-claims-recheck.md` (claim #6).
**Rule applied:** every move is **move, not delete** (D-006). Nothing created by this project is deleted in an automated step. In-place rewrites of `decisions.md` and `status.md` are forbidden (M2/M5). `docs/releases/phase0/*` stays byte-identical (M3).

> **Live-tree correction (2026-12-17):** This document's original 2026-12-12 counts, C3 wildcard dry-run examples, C5 destination paths, and relative-link count are historical and must not be executed as written. The authoritative, explicit C3 candidate inventory, exact reference updates, and disjoint chunk ownership are in §5 below, based on `plans/phase6-c3-prep-s23.md`, the current root-level `plans/*.md` files, and the current `plans/phase6-execution-plan.md`. §5 supersedes conflicting instructions elsewhere in this historical map. This update plans only; it moves or deletes nothing and does not edit the execution plan.

---

## 1. Old doc → replacement → exact edit

### 1a. `plans/` archive — leaf moves only (C3)

Every `plans/*.md` file currently in the flat `plans/` directory is **moved** as-is into
`plans/archive/`. Filenames are **never renamed**, so all 49 existing `phase-plan*` references
resolve at their new path or are redirect-banner-added. The new top-level `plans/README.md`
index points to `plans/archive/` and lists the live planning doc (`plans/phase-plan.md`).

**Exact move command (dry-run first, then execute; C3.14 bulk-move script is FORBIDDEN — S9 in the checklist):**

```bash
# dry-run (C3.14 approved replacement: list, human-verify, then git mv — NOT a bulk script)
find plans -maxdepth 1 -name '*.md' ! -name 'phase6-execution-plan.md' ! -name 'phase6-docs-consolidation-plan.md' \
  ! -name 'phase6-ops-docs.md' ! -name 'stale-claims-*.md' ! -name 'readme-link-check-*.md' \
  ! -name 'phase-plan.md' ! -name 'phase-plan-r5.md' -print

# after human verification of the list above:
mkdir -p plans/archive
git mv <each-file-from-dry-run> plans/archive/
```

**Replacement index (new file):**

| New file | Content |
|---|---|
| `plans/README.md` (C1/C3 joint) | 1-line heading + short table: "Live planning doc: `plans/phase-plan.md`. Archived: `plans/archive/*.md`. New: this file." |
| `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (C5) | Move log: every `current → archived/` path, authored 2026-12-12. |
| `plans/reference-manifest.txt` (C5) | Machine-readable line per move: `current_path → target_path chunk=owner date=2026-12-12`. |

---

### 1b. Root docs resolved by user decision (C2 — gated, not in automated round)

| Old | Fate (user option) | Exact edit when resolved |
|---|---|---|
| `GEMINI.md` | **(A) delete** or **(B) append banner** | (A) `git rm GEMINI.md`; update **16** refs in: `plans/phase6-docs-consolidation-plan.md` L31, L101, L121–L123; re-grep `GEMINI` after delete. (B) prepend `> **NOTE — legacy pointer.** Redirect: see `AGENTS.md` for the canonical single-agent convention.` at line 1. |
| `memdio-issues.md` | **(A) keep at root** (default) or **(B) move to `docs/history/`** | (A) no change. (B) `git mv memdio-issues.md docs/history/`; update **8** refs in `plans/phase6-docs-consolidation-plan.md` L36, L151, L250, L409. |

> **Do not execute C2 in the automated round.** Both actions require an explicit user gate (S2 in must-not-automate-checklist).

---

### 1c. `README.md` perf-table sourcing (C2 — gated)

| Old | Exact edit |
|---|---|
| `README.md` L18–26 (perf table) | **Option A (verify):** replace each number with the median+IQR figure from a ≥5-repeat benchmark report. **Option B (banner):** wrap the table block in `> **UNVERIFIED** — needs Phase 4 benchmark data confirmed.` Keep the table but do not remove it. *Not in the automated round (S2).* |

---

### 1d. Stale-claim edits — only in **live** kept docs (C4)

The stale-claims inventory (15 ACTIVE / 6 OBSOLETE per `plans/stale-claims-recheck.md`) is
almost entirely in **archived** files (`.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md`,
`HANDOFF-2026-12-11-supervisor-restart.md`). Those are frozen — no edit (D-006 archive).

| # | Stale claim | File (kept live) | Exact edit (C4) |
|---|---|---|---|
| 1 | D5 row says "READY, NOT DELETED" but the files are indeed absent | `plans/phase-plan.md` (line to re-grep at execution; numbering may have shifted under concurrent edits) | Change the row text from `"READY, NOT DELETED"` to `"DELETED (see D-010; committed in 3a98779)"` |
| 2 | `"11 live"` root count (post-Claude-purge it is 8) | `plans/review-phase-plan-r4-staleness-20261212.md` L75 | Change `"11 live"` to `"8 live (post-D-010 Claude purge; see decisions.md D-010)"`. **This file is archived by C3; the edit must happen BEFORE the archive move, or use an addendum banner in the archive copy.** |

**Prohibited edits (M2/M5):** do NOT rewrite any existing line in `decisions.md` or
`status.md`. If annotation is needed, **append** a new line at the end of the file (additions
only). Verify with:

```bash
git diff -U0 -- decisions.md | grep -E '^-[^-]'   # must produce NO lines
git diff -U0 -- status.md     | grep -E '^-[^-]'   # must produce NO lines
```

---

### 1e. `docs/history/` legacy-plan grouping (C1)

Four loose files in `docs/history/` are moved into `docs/history/legacy-plans/`. **Move, not
delete** (D-006). External refs must be updated after the move.

| Old | New | External refs to update (grep-derived) | Grep command to find them |
|---|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | ≤2 | `grep -rln 'IMPLEMENTATION_PLAN' --include='*.md' .` (exclude self) |
| `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | 3 | `grep -rln 'MVP_PLAN' --include='*.md' .` |
| `docs/history/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` | 11 | `grep -rln 'memdio-complete-plan' --include='*.md' .` |
| `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | 10 | `grep -rln 'progress-checklist' --include='*.md' .` |

**New file after move:**

| File | Content |
|---|---|
| `docs/README.md` (C1, new) | Layout explanation: `history/` = project history; `history/legacy-plans/` = superseded roadmaps; `releases/` = gate artifacts per phase. Points to each of the four archived roadmaps. |

**Exact move (verify dry-run count before executing):**

```bash
mkdir -p docs/history/legacy-plans
# list what will be moved — must show exactly 4 lines:
ls docs/history/IMPLEMENTATION_PLAN.md docs/history/MVP_PLAN.md \
   docs/history/memdio-complete-plan.md docs/history/progress-checklist.md
# then:
git mv docs/history/IMPLEMENTATION_PLAN.md  docs/history/legacy-plans/
git mv docs/history/MVP_PLAN.md             docs/history/legacy-plans/
git mv docs/history/memdio-complete-plan.md docs/history/legacy-plans/
git mv docs/history/progress-checklist.md   docs/history/legacy-plans/
# after each move, grep and update external refs (11 + 10 + 3 + 2 = 26 total ref updates)
```

---

### 1f. `docs/releases/phase0/*` — DO NOT TOUCH (M3)

Any modification or move of `docs/releases/phase0/*` is forbidden (M3). No chunk file set
includes it. C5's `plans/archive/phase0/` is a **different** path.

**Verification (must pass before sign-off):**

```bash
git status --short -- docs/releases/phase0/   # must be EMPTY
git diff --stat HEAD -- docs/releases/phase0/ # must be EMPTY
```

---

### 1g. `plans/phase3-linux-targets.md` broken-link repair (C3 extension — Gap A)

| Line | Broken link | Fix |
|---|---|---|
| 320 | `[link](phase3-wheel极matrix.md)` | Replace `phase3-wheel极matrix.md` with `phase3-wheel-matrix.md` (typo — stray CJK character `极`). |

**Exact edit:**

```bash
# verify current state:
sed -n '320p' plans/phase3-linux-targets.md
# apply after confirming the line is still present at that number or re-locate:
grep -n '极' plans/phase3-linux-targets.md
# replace:
#   find the line and change 极 → -  (single character substitution)
```

---

### 1h. Broken-link fix in `scripts/check_relative_links.py` (C6 — config change only)

| Change | Exact edit |
|---|---|
| `SKIP_DIRS` tuple in `scripts/check_relative_links.py` | Add `"venv"` to the `SKIP` tuple alongside `".git"`, `".venv"`, `".venv_d2test"`, `"node_modules"`. This drops baseline failures #2–#5 (all third-party `onnxruntime/Privacy.md` links) without touching those files. |

**Note:** the `scripts/check_relative_links.py` file is **not** a doc file. This is a one-line
configuration change, not a doc edit.

---

## 2. Frozen-gate paths — MUST NOT be touched

### 2a. Archival-freeze (D-006) — no edit, verified by hash stability

| Path | Why frozen | Check |
|---|---|---|
| `.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md` | Historical record; all stale claims in it are archived, not live. Edit = fabrication. | `sha256sum` before and after each round — must be identical |
| `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | Same: historical. | Same |
| `docs/releases/phase0/` (entire directory) | Gate artifacts; M3 forbids any change. | `git status --short -- docs/releases/phase0/` → empty; `git diff --stat HEAD -- docs/releases/phase0/` → empty |
| `memdio-rs/tests/gen_parity_goldens.py` | Golden generator; H1-owned. No Phase 6 doc chunk may edit it. | Not in C1–C7 file sets |
| `memdio-rs/tests/byte_parity.rs` | H2-owned. Not in C1–C7 file sets. | Not in C1–C7 file sets |
| `tests/test_native_python_byte_parity.py` | H3-owned. Not in C1–C7 file sets. | Not in C1–C7 file sets |
| `tests/test_codec_parity_matrix.py` | H4-owned. Not in C1–C7 file sets. | Not in C1–C7 file sets |
| `tests/test_codec_determinism.py` | H3-owned. Not in C1–C7 file sets. | Not in C1–C7 file sets |
| `tests/test_loader_pipeline_parity.py` | H4-owned. Not in C1–C7 file sets. | Not in C1–C7 file sets |
| `tests/parity_vectors/codec_vectors.json` | H1 golden output (drift-gated by `--check`). Not a doc. | Not in C1–C7 file sets |
| `memdio-rs/tests/parity_goldens.rs` | H1 generated; `--check` drift gate. Not a doc. | Not in C1–C7 file sets |

### 2b. In-place-rewrite-freeze (M2/M5)

| Path | Why frozen | Check |
|---|---|---|
| `decisions.md` | D-ruling ledger; in-place rewrite = silent history corruption. Only **appends** are permitted. | `git diff -U0 -- decisions.md \| grep -E '^-[^-]'` → **no lines** |
| `status.md` | Supervisor session-state ledger; past entries frozen. Addendum-only. | `git diff -U0 -- status.md \| grep -E '^-[^-]'` → **no lines** |
| `AGENTS.md` | Single-agent pointer convention (D-006: "binding/config md files kept in the root"). Not moved. | Not in C1/C3 move list |
| `rust-ai-tooling.md` | Cross-referenced build rule; binding for all Rust work. | Not in C1/C3 move list |
| `backlog.md` | Current-phase gate + task list; live. | Not in C1/C3 move list |
| `LICENSE` | Stays at root; relocation is user-gated. | Not in C1/C3 move list |
| `opencode.json` | Tooling config. | Not in any chunk file set |
| `.cargo/config.toml` | kache build cache config; "do not disable". | Not in any chunk file set |
| `Cargo.lock` (root + `memdio-rs/`) | Dependency lock; do not hand-edit. | Not in any chunk file set |
| `pyproject.toml` | Project config; only the `dev` extras or `tool.pytest.ini_options` may be touched, and not by Phase 6 doc chunks. | Not in C1–C6 file sets |

### 2c. User-gated files (S2 in must-not-automate-checklist) — DO NOT execute in automated round

| Path | Gate |
|---|---|
| `GEMINI.md` | S2: user must explicitly choose delete (A) or banner (B) |
| `memdio-issues.md` | S2: user must explicitly choose keep (A) or move (B) |
| `README.md` L18–26 | S2: user must choose verify-with-data (A) or add UNVERIFIED banner (B) |

### 2d. Prohibited automations (S9 in must-not-automate-checklist)

| Item | Where it came from | Why prohibited |
|---|---|---|
| C3.14 bulk-move script | consolidation plan L265–L344 (former C3.14) | Must be replaced by dry-run-list + human-verify + `git mv` per file |
| C3.5 wildcard `review-*.md` move | consolidation plan (former C3.5) | Would silently move files not in the approved plan |
| C4.4 in-place `status.md`/`decisions.md` rewrite | consolidation plan (former C4.4) | Violates M2/M5 freeze |
| C1.4 scripted `GEMINI.md` delete | consolidation plan (former C1.4) | Violates S2 user-gate |

### 2e. Push / tag / release freeze (D-011)

Per D-011 (L19 in `decisions.md`): **Push/tag/release NOT AUTHORIZED.** No `git push`, no
`git tag`, no `gh pr create`, no `hatch build --wheel` publication. All Phase 6 doc work is
**local-only** on the `phase0-ci-verify` branch.

```bash
# verify after each round (must produce NO commits beyond expected docs-only changes):
git log --oneline -5
git status --short
```

### 2f. E6 / remote-host paths (deferred — C7, not in this executable window)

Per `plans/phase6-ops-docs.md` §entry-criteria: C7 is gated on D-009 re-release + E6 + user go.
It is **not** in this executable window. The following paths are therefore **excluded from
Phase 6 C1–C6** and must not appear in any chunk file set:

| Path | Why |
|---|---|
| `docs/release/` (directory) | Owned by C7 (frozen until C7 executes) |
| `scripts/doc_drift_sweep.py` (new file) | C7-owned |
| `agents/` (any file) | C7-owned (remote ops doc) |

---

## 3. Pre-execution check (must all pass before any doc move begins)

```bash
# 1. Confirm the 4 roadmaps are in place:
ls docs/history/IMPLEMENTATION_PLAN.md \
   docs/history/MVP_PLAN.md \
   docs/history/memdio-complete-plan.md \
   docs/history/progress-checklist.md   # all 4 must exist

# 2. Confirm phase0 is frozen (baseline hash):
sha256sum .cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md
sha256sum .cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md
sha256sum decisions.md status.md AGENTS.md rust-ai-tooling.md backlog.md LICENSE

# 3. Frozen-gate git status (docs/releases/phase0 — must be empty):
git status --short -- docs/releases/phase0/

# 4. Broken-link baseline (captured in §8 of phase6-execution-plan.md):
.venv/bin/python scripts/check_relative_links.py --root .
# Expected: FAIL=5 (1 project + 4 third-party), WARN=0

# 5. Confirm plans/ file count before archive (for dry-run comparison):
ls plans/*.md | wc -l

# 6. Confirm no chunk file set contains a frozen path (scan each chunk plan for frozen substrings):
for f in plans/phase6-execution-plan.md; do
  grep -n 'docs/releases/phase0\|gen_parity_goldens\|byte_parity\|test_native_python\|test_codec_parity\|test_codec_determinism\|test_loader_pipeline\|codec_vectors.json\|parity_goldens.rs' "$f"
done
```

---

## 4. Post-execution verify (all must pass before sign-off)

```bash
# A. Zero broken relative links (after C6 SKIP_DIRS fix + C3 typo fix):
.venv/bin/python scripts/check_relative_links.py --root . --strict
# Expected: FAIL=0 WARN=0, exit=0

# B. Frozen paths still frozen:
sha256sum .cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md \
           .cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md \
           decisions.md status.md   # compare against §3.2 baseline (only append-lines allowed in decisions.md/status.md)

git status --short -- docs/releases/phase0/           # must be EMPTY
git diff -U0 -- decisions.md | grep -E '^-[^-]'        # must produce NO lines
git diff -U0 -- status.md     | grep -E '^-[^-]'       # must produce NO lines

# C. plans/archive/ structure (leaf-moved, no renames):
ls plans/archive/*.md | wc -l          # 49+ files expected (was the flat plans/*.md count minus live docs)

# D. Audit trail exists (C5):
test -s plans/reference-manifest.txt
test -s plans/archive/phase0/CONSOLIDATION-SUMMARY.md

# E. Live docs preserved at root (§1a-1e keep-list, unchanged location):
for f in README.md status.md backlog.md decisions.md AGENTS.md rust-ai-tooling.md; do test -f "$f"; done && echo "root keep-list intact"

# F. No Claude attribution docs re-created (D-010):
! ls CLAUDE.md WARP.md CLAUDE_INTEGRATION.md .claude 2>/dev/null && echo "no Claude docs present (D-010)"

# G. Publishing check (D-011): local only (branch per D-011 commit 3a98779):
git log --oneline -3   # docs-only on 3a98779; no new push
git rev-list --branches --not --remotes | head   # unpushed commits only
```

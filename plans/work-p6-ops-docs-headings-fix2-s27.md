# P6-OPS-DOCS-HEADINGS-FIX2-S27 — verbatim heading inventory, redone

**Task:** fix `plans/work-p6-ops-docs-headings-fix-s27.md` (2,992 → 3,002 B,
sha256 `2fd2e65ef78787a9c1f1…`) per
`plans/review-work-p6-ops-docs-headings-fix-s27.md` (**CHANGES_REQUESTED**).
**Mode:** READ-ONLY / planning only — only this report was written; no source,
plan, decision or evidence file edited; no git mutation; no benchmark.
**Capture:** 2026-12-18T09:24:47Z, branch `phase5-parity`, HEAD `e1b9066`.

## 1. Source identity (fresh, this session)

| Item | Live value |
|---|---|
| Path | `plans/phase6-ops-docs.md` |
| Size / lines | 32,963 B / 252 lines (all LF-terminated; 0 CR) |
| SHA-256 | `21a122e47453a1048e…` — full: `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630` |
| Heading counts | `grep -c '^# '`=**1**, `'^## '`=**11**, `'^### '`=**14** → **26 total** |

## 2. Required change 1 — real fenced block, no inline-code escaping

The prior fix claimed at `:17` that headings were "provided below as fenced
blocks" while the file contains **no** fenced block; the five call-out lines
(`fix :23,:24,:25,:33,:36`) rendered the headings inside inline-code spans
containing `\`` (and `\|` at `:23`), so the backslashes remained displayed
content and those cells were not verbatim. This report puts the complete
inventory in one real ```` ```text ```` fence — the backticks and the single
pipe below are the raw source bytes, nothing escaped:

```text
L1:   # Phase 6 — Operational Release and Documentation Consolidation (DETAILED PLAN)
L10:  ## 1. Mandate
L21:  ## 2. Current-state inventory (verified read-only, 2026-12-11)
L23:  ### 2.1 Repo root — 19 `.md` files (counted via `ls -1 *.md | wc -l`)
L49:  ### 2.2 Task archive — `.cao-tasks/20261205-phase0-resume/`
L66:  ### 2.3 `docs/` — historical roadmaps only
L70:  ### 2.4 Live git state (verified read-only this session)
L76:  ## 3. Design item 1 — ONE authoritative release/runbook set
L78:  ### 3.1 Target layout (execution-phase proposal; nothing created now)
L98:  ### 3.2 Document lifecycle rules (adopt existing conventions, make them explicit)
L107: ### 3.3 Merge safety
L113: ## 4. Design item 2 — automated stale-claim sweep (hash/pin drift vs HEAD)
L115: ### 4.1 Why automation
L119: ### 4.2 Live drift instances verified THIS session (seed cases for the sweep)
L128: ### 4.3 Sweep mechanism design — `scripts/doc_drift_sweep.py` (execution-phase artifact)
L154: ## 5. Design item 3 — remote-host lifecycle automation (no credentials persisted)
L156: ### 5.1 Existing assets (verified by reading, not by running)
L165: ### 5.2 Automation design — promote to `scripts/a37.py` + `docs/release/ops.md`
L183: ## 6. Entry and exit criteria
L185: ### Entry (all required; none met today)
L192: ### Exit (all required, each mechanically checkable)
L204: ## 7. Execution-phase work breakdown (single-file outputs; nothing starts now)
L221: ## 8. Risks and open questions
L234: ## 9. Sources actually read (grounding list)
L240: ## 10. What could NOT be verified (explicit)
L250: ## 11. Compliance statement
```

(The `L<n>:`/`L<n>:  ` label prefixes are this report's; everything after the
colon on each line is the byte-exact source heading, unescaped.)

## 3. Required change 2 — complete, correctly anchored 26-heading inventory

*Source lines taken verbatim from `grep -n '^#' plans/phase6-ops-docs.md` at
09:24:47Z (26 matches, exit 0).*

| # | Line | Level | Heading |
|---|---|---|---|
| 1 | L1 | h1 | `# Phase 6 — Operational Release and Documentation Consolidation (DETAILED PLAN)` |
| 2 | L10 | h2 | `## 1. Mandate` |
| 3 | L21 | h2 | `## 2. Current-state inventory (verified read-only, 2026-12-11)` |
| 4 | L23 | h3 | `### 2.1 Repo root — 19 `.md` files (counted via `ls -1 *.md | wc -l`)` |
| 5 | L49 | h3 | `### 2.2 Task archive — `.cao-tasks/20261205-phase0-resume/`` |
| 6 | L66 | h3 | `### 2.3 `docs/` — historical roadmaps only` |
| 7 | L70 | h3 | `### 2.4 Live git state (verified read-only this session)` |
| 8 | L76 | h2 | `## 3. Design item 1 — ONE authoritative release/runbook set` |
| 9 | L78 | h3 | `### 3.1 Target layout (execution-phase proposal; nothing created now)` |
| 10 | L98 | h3 | `### 3.2 Document lifecycle rules (adopt existing conventions, make them explicit)` |
| 11 | L107 | h3 | `### 3.3 Merge safety` |
| 12 | L113 | h2 | `## 4. Design item 2 — automated stale-claim sweep (hash/pin drift vs HEAD)` |
| 13 | **L115** | h3 | `### 4.1 Why automation` — **anchor corrected** (fix `:32` said L119) |
| 14 | **L119** | h3 | `### 4.2 Live drift instances verified THIS session (seed cases for the sweep)` — **previously omitted entry** |
| 15 | L128 | h3 | `### 4.3 Sweep mechanism design — `scripts/doc_drift_sweep.py` (execution-phase artifact)` |
| 16 | L154 | h2 | `## 5. Design item 3 — remote-host lifecycle automation (no credentials persisted)` |
| 17 | L156 | h3 | `### 5.1 Existing assets (verified by reading, not by running)` |
| 18 | L165 | h3 | `### 5.2 Automation design — promote to `scripts/a37.py` + `docs/release/ops.md`` |
| 19 | L183 | h2 | `## 6. Entry and exit criteria` |
| 20 | L185 | h3 | `### Entry (all required; none met today)` |
| 21 | L192 | h3 | `### Exit (all required, each mechanically checkable)` |
| 22 | L204 | h2 | `## 7. Execution-phase work breakdown (single-file outputs; nothing starts now)` |
| 23 | L221 | h2 | `## 8. Risks and open questions` |
| 24 | L234 | h2 | `## 9. Sources actually read (grounding list)` |
| 25 | L240 | h2 | `## 10. What could NOT be verified (explicit)` |
| 26 | L250 | h2 | `## 11. Compliance statement` |

Totals rechecked against the live source (review item 2): **1 h1 + 11 h2 +
14 h3 = 26**, matching the review's confirmed source state. The prior fix's
count of 25 entries (`fix :19-44`) contradicted its own totals claims at
`:15,:50`; the inventory above is complete at 26.

In the table, headings 4, 5, 6, 13, 15, 18 carry raw backticks (and 4 a raw
`|`); inside table cells these render with the backticks as typed because no
backslash escaping is applied — the fenced block in §2 is the authoritative
byte-exact copy should any renderer mangle table cells.

## 4. Disposition

- `plans/work-p6-ops-docs-headings-fix-s27.md` — superseded by this report
  (fenced-block claim false at `:17`; escaped inline-code at `:23-25,:33,:36`;
  4.1 mislabeled L119; 4.2 omitted). Left on disk unmodified (planning-only).
- Both required changes of `plans/review-work-p6-ops-docs-headings-fix-s27.md`
  §1 and §2 are addressed: real fenced verbatim block (§2 here) + false claim
  removed, and the complete 26-heading inventory with corrected L115/L119
  anchors and verified 1/11/14 totals (§3 here).

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p6-ops-docs-headings-fix2-s27.md` | created (this report; only write) |
| `plans/phase6-ops-docs.md` | opened read-only (identity re-verified, sha256 `21a122e4…`, unchanged) |

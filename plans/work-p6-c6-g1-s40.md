# C6 Group G1 — source-side link repair report (s40)

UTC 2026-12-20T17:26Z · developer 3d3fc688 · stream C6. Scope: edited **only** the 9 §2 files below and wrote this
report; no moves, no commit/push/tag, no checker/validator/prep/manifest edits, no checker-policy change, no
row/sentence deletions (§5 owner sign-off gate untouched).

## Commands, UTC, exit codes

| UTC | Command | rc / result |
|---|---|---:|
| 17:06:xxZ | `python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c6-g1-before.json` | 2 — 400 findings; 102 in the 9 G1 files, matching plan §2 exactly (29/25/15/14/9/4/3/2/1; kinds: 102 `link`) |
| 17:1x–17:2xZ | scripted de-link passes (JSON-driven, exact targets; anchors preserved in literal text) per §2.1: `` `Label` (`target`, transient session artifact) `` | 102/102 findings rewritten in place; 0 unresolved |
| 17:2xZ | `python3 scripts/check_relative_links.py --root . --json …/c6-g1-after3.json` | 2 — G1 files at 0 except work-p5-index (5: table-row continuation lines 1969/1976/2074 → actual link lines 1968/1975/2073; same convention applied) |
| 17:26:xxZ | `python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c6-g1-after5.json; echo rc=$?` | **rc=2**; 298 findings; **0 in the 9 G1 files**; NEW broken triples vs before = **0**; removed = 102 |
| 17:26:xxZ | `git diff --check` | 0 (DIFF_CLEAN) |
| 17:26:xxZ | `git diff --numstat` (9 files) / `git status --porcelain` | exactly the 9 G1 files modified (+ this report): 18/14/9/10/8/4/3/2/1 lines; all other dirty entries belong to other streams |

## Per-file finding counts (before → after)

| File | before | after | Action |
|---|---:|---:|---|
| `plans/e6-verify-completion.md` | 29 | 0 | de-link ×29 (`.cao-tasks/20261205-phase0-resume/`, incl. `#`-anchored) |
| `plans/release-cut-workflow.md` | 25 | 0 | de-link ×25 |
| `plans/work-p5-master-evidence-index-s24.md` | 15 | 0 | de-link ×15 (5 carried inside multi-line table cells; repaired on the actual link lines) |
| `plans/phase3-wheel-matrix.md` | 14 | 0 | de-link ×14 |
| `plans/e6-acceptance-checklist.md` | 9 | 0 | de-link ×9 |
| `plans/phase3-linux-targets.md` | 4 | 0 | de-link ×3 (374–376) + **typo repair L320** `phase3-wheel极matrix.md#L17` → `phase3-wheel-matrix.md#L17` (R4/C6 row 69 preserved; anchor kept; target exists) |
| `plans/phase3-abi3-decision.md` | 3 | 0 | de-link ×3 |
| `plans/phase3-remote-runbook-mac.md` | 2 | 0 | de-link ×2 |
| `plans/archive/work-p6-merge-map-check-j-s26.md` | 1 | 0 | **typo repair L46** → `../phase3-wheel-matrix.md` (resolves; per review §4) |
| **Σ** | **102** | **0** | 100 de-links + 2 typo repairs; no content deleted |

## State and residual findings

- De-link convention applied verbatim (§2.1): label and original target preserved as literal text
  (`` `E6 execution result` (`../.cao-tasks/20261205-phase0-resume/e6-execution-result.md`, transient session artifact) ``);
  anchors retained inside the literal. English only; meaning preserved; no rows/sentences removed.
- Live strict gate stays **RED (exit 2)** by design: the remaining 298 findings are exclusively
  `phase5-results/` snapshot trees (258, G2), `.pytest-tmp/` scratch (32, G3) and validator test fixtures
  (8, incl. +5 drift from re-runs — validator-owner group). **No new broken identity introduced** (set diff
  before→after: removed 102, added 0). Absolute gate (exit 0, FAIL=0 WARN=0) therefore still pending G2/G3/fixture streams.
- `scripts/check_relative_links.py` untouched; evidence JSONs kept under `/home/node/tmp/opencode/`
  (`c6-g1-before.json`, `c6-g1-after*.json`).

## Only-allowed-files statement

Modified by this task: the 9 §2 files above. Created: this report. Nothing else. `git diff --check` clean.

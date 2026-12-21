# s47-A — Phase 5 exit / C7 gate 1b USER RULING record + readiness plan update

**Task:** record the user's Phase 5 exit / gate-1b ruling and bring the s42 readiness plan in
line. **Mode:** decisions.md append-only + targeted statements in `plans/release-readiness-s42.md`
+ this report. No file under `phase5-results/` touched; no commit/push/tag/deletion; no U-item run.
**UTC:** 2026-12-21T07:38:59Z (measurements) · branch `phase6-archive` · HEAD `24ec524`.

## 1. Ruling recorded

`decisions.md:493-500` — appended **USER RULING — D-018 (2026-12-21): Phase 5 exit / C7 gate 1b**
(highest prior was D-017 at :484; verified via `rg -o "D-0[0-9]{2}" | sort -u`). Content as
dictated: user verified criterion 13 via GitHub API — run 50462900723, attempt 1, completed,
success, head_sha `161747cc944f5c0fe5433ec53ba77c6623f98fac`, branch `phase5-parity`, **16 of 16
jobs success**; C13 accepted **MET**; with criteria 1-12 and 14-16 already MET the user **APPROVES
PHASE 5 EXIT**; **C7 gate 1b satisfied**; ruling does not touch gate 1, gate 5, or any U-item.
Diff: `decisions.md | 9 +++++++++` — append-only, prior entries untouched.

## 2. Readiness plan changes (`plans/release-readiness-s42.md`, 79 lines, ≤120 kept)

| Where | Before | After |
|---|---|---|
| §1 table, row 13 (~:23) | "NOT PROVEN — needs-user … live `gh` re-check impossible here" | "MET (user-accepted, D-018)" with GitHub-API facts + `decisions.md:493-500` |
| §1 close (~:28) | "Still required for Phase 5 exit approval: (a)…(c)… No other criterion blocks." | "Phase 5 exit approval: **GRANTED 2026-12-21** — USER RULING D-018 … **Nothing remains for Phase 5 exit approval.**" |
| §1b (~:32) | "…→ **criterion 13 = needs-user** … independent `gh` confirmation or explicit user acceptance outstanding" | D-018 GitHub-API verification quoted; "**Criterion 13 = MET; Phase 5 exit APPROVED by user 2026-12-21**"; repo-evidence + s33 review citations retained |
| §2 table, gate 1b row (~:39) | "user-only (no U-id; NEEDS_USER reply/vote)" | "**gate 1b — SATISFIED**: Phase 5 exit approved by the user 2026-12-21 … ruling does **not** touch gate 1, gate 5 or any U-item" |

Untouched (verified): gate 1 row remains UNRESOLVED; gate 3 PARTIAL; gate 4 as stated; gate 5
UNMET; §3–§5 unrelated content unaltered; §1 header still quotes the historical s30 audit line
"15/16 APPROVED/MET" (a dated quote, now superseded by the D-018-granted 16/16 stated in §1/§1b).

## 3. Commands / verification (all read-only, UTC 07:38:59Z unless noted)

| Check | Command | Result / rc |
|---|---|---|
| Highest D-number | `rg -o "D-0[0-9]{2}" decisions.md` | max `D-017` → new entry `D-018` / 0 |
| UTC | `date -u +%FT%TZ` | `2026-12-21T07:38:59Z` / 0 |
| Ruling appended | `rg -n "D-018" decisions.md` | `493:## USER RULING — D-018 …` / 0 |
| Append-only | `git --no-pager diff --stat -- decisions.md` | `9 +++++++++`, 0 deletions / 0 |
| Plan size | `wc -l plans/release-readiness-s42.md` | 79 (≤120) / 0 |
| phase5-results untouched | `git status --short -- phase5-results/` | no entries / 0 |
| Hygiene | `git --no-pager diff --check` | rc 0 |

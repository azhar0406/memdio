# P6 docs consolidation plan — live claim verification (s26, check B)

**Task:** `P6-DOCS-PLAN-CHECK-B-S26` — verify the claims in
`plans/phase6-docs-consolidation-plan.md` against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checker or fixture file was edited; no Git mutation; no test, build, benchmark or network.
Commands were limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `git rev-parse/status/
ls-files/ls-tree/log/show/cat-file/hash-object`, and read-only file listings.
**Capture:** 2026-12-17T15:03–15:05Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked tree differs from HEAD only by the
pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-docs-consolidation-plan.md` — 452 lines / 22,873 B, sha256
`d52802d0f0bbbb158d661776ad105a7db9fc7561e1c52804c9b5a9ebfd86289a`, tracked, introduced by commit
`753805d` (2026-12-12 14:12:10 +0530), clean.
**Review status:** no dedicated review file exists (`plans/review-*docs-consolidation*` = none; grep
of `plans/review-*.md` finds only incidental mentions in 7 C1/C2/C3 reviews). The plan labels itself
**DRAFT** (`:450`) and has **0 checked / 59 unchecked** checkboxes (`- [x]` = 0, `- [ ]` = 59).

---

## 1. Verdict

**An accurate 2026-12-12 planning snapshot in its methodology, but many of its inventory figures are
now unverifiable or contradicted by the live tree, and one committed-snapshot figure is already
wrong at its own commit.** The document is a dated DRAFT proposal (inventory heading says
"(2026-12-12)", status `DRAFT` at `:450`), not a claim about current state. None of its C1–C5 steps
has been executed: `docs/README.md`, `docs/history/legacy-plans/`, `plans/active/`,
`plans/archive/phase0/`, `plans/README.md` and `plans/reference-manifest.txt` are all absent; only
`plans/archive/CONSOLIDATION-SUMMARY.md` exists (flat path, 2,453 B, tracked — not the phase0 path
this plan's C5.7 names).

Verified-true facts: the 2026-12-12 Claude-purge commit exists (`3a98779`, deletes
`CLAUDE_INTEGRATION.md` = 1,892 B and removes `CLAUDE.md`/`WARP.md` from `.gitignore`; all four
artifacts absent live); README (~13 KB) with the unsourced performance table at L18–26; four
`docs/history/` source files with the stated approximate sizes; `plans/evidence-index.md` (~85 KB);
existence of the named root/submodule docs, plans category files, `phase6-ops-docs.md` and
`stale-claims-inventory.md`.

Defects are listed in §3; the most material are **D1** (47 files / ~864 KB / 8,868 lines is not the
state even at the plan's own commit `753805d`, which has 62 top-level `plans/*.md`, 1,049,239 B,
12,391 lines), **D3** (`docs/history/artifacts-2026-12-11/` has no trace in the live tree or Git
history), and **D4** (internal contradictions between C3.5 "all `review-*.md` → `review/`" and
C3.12/C3.13 moving four `review-*` files to other categories; duplicated/missing entries in the §3.4
tree).

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Checklist claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Context: 2026-12-12 Claude-purge removed `CLAUDE.md` (132 B), `WARP.md` (217 B), `CLAUDE_INTEGRATION.md` (1,892 B), `.claude/` (`:4`, `:10–14`) | All four absent live. Commit `3a98779` (2026-12-12, "chore(docs): remove Claude-specific docs and agent stubs") deletes `CLAUDE_INTEGRATION.md` = **1,892 B** at parent (`git show 3a98779^:CLAUDE_INTEGRATION.md | wc -c`) and removes `WARP.md`/`CLAUDE.md` from `.gitignore`. `CLAUDE.md`/`WARP.md`/`.claude/` were never tracked (gitignored), so their byte sizes cannot be re-verified. | **Mostly TRUE**; individual sizes of 2 of 4 unverifiable |
| 2 | §1.1 table: `README.md` ~13 KB, unsourced perf table L18–26 (`:29`, `:149`) | Live README 13,663 B / 353 L; `L18` "## Performance", table `L20–26`; `L28` footnote now states "single-run measurements ... Provenance (host, n, date) not found in the repo" and points to Phase 4 results. | **TRUE** (footnote added since) |
| 3 | §1.1 table: `rust-ai-tooling.md` ~6 KB, referenced by AGENTS.md; `GEMINI.md` 132 B; `AGENTS.md` 453 B; submodule READMEs; `memdio-issues.md` exists; total root `.md` = 19 (`:30–41`) | `rust-ai-tooling.md` live 6,369 B / 137 L, tracked; three submodule READMEs exist (2,760 / 1,417 / 2,651 B, tracked); `memdio-issues.md` live 376 B / 4 L, tracked. `AGENTS.md` and `GEMINI.md` are **absent** live (they are gitignored, `.gitignore:199–200`; `status.md:842` "GEMINI absent -> Q1 moot"; `:847` "GEMINI+AGENTS absent, untracked, gitignored"); their sizes and the AGENTS→rust-ai-tooling reference cannot be checked live. Root `*.md` live = **8** (`PARITY.md, README.md, backlog.md, decisions.md, memdio-issues.md, phase5-report.md, rust-ai-tooling.md, status.md`); tracked root md at the plan's commit `753805d` = only `README.md` (the rest were untracked then). | **Historical snapshot**; live differs (D8) |
| 4 | §1.1 table: `status.md` 179 lines untracked; `backlog.md` 48 L untracked; `decisions.md` 35 L untracked (`:33–35`) | Live all three are **tracked** (first committed `ad91c42`, 2026-12-12) and much larger: `status.md` 1,546 L / 377,557 B; `backlog.md` 118 L / 9,272 B; `decisions.md` 206 L / 30,585 B. | **Stale snapshot** (D8) |
| 5 | §1.2: `docs/history/artifacts-2026-12-11/` has 10 `.md` files (~66 KB) listed by name (`:48–58`, `:161`) | Directory is **absent** live. `git log --all -- '*artifacts-2026-12-11*'` is empty and none of the 10 filenames (`INDEX.md`, `dev-result.md`, `wheel-link-validation-execution-review-2.md`, …) appears anywhere in Git history or the current tree. Cannot be verified. | **Unverifiable / no trace** (D3) |
| 6 | §1.2: four `docs/history/` files with sizes 2 KB / 2 KB / 37 KB / 2.8 KB (`:59–62`) | Live exactly four files: `IMPLEMENTATION_PLAN.md` 2,080 B, `MVP_PLAN.md` 2,051 B, `memdio-complete-plan.md` 37,284 B, `progress-checklist.md` 2,798 B. `docs/history/legacy-plans/` absent. | **TRUE** |
| 7 | §1.2: `docs/releases/phase0/` "5 .md + 5 .json pairs, ~23KB" with tree listing 4 pairs + `provenance.md` (`:63–73`) | Live: 9 files = **5 `.md` + 4 `.json`** (4 pairs + `provenance.md`), 23,540 B (~23 KB). Prose "5 .md + 5 .json pairs" contradicts both its own tree (4 pairs + provenance) and live (4 json). | **Size TRUE; pairing count wrong** (D2) |
| 8 | §1.2: `docs/` totals ~176 KB, 22 `.md` files (`:76`) | Live `docs/` = 68,253 B, **9 `.md`** files (4 history + 5 releases). Not reproducible; the claimed 22 and 176 KB likely included the absent 10 artifacts files (still would not reach 176 KB). | **Stale / not reproducible** (D3) |
| 9 | §1.3: `plans/` has 47 `.md` files, ~864 KB, 8,868 lines; `ls -1 plans/*.md | wc -l` (`:80`, `:166`) | At the plan's own commit `753805d`, top-level `plans/*.md` = **62 files, 1,049,239 B, 12,391 lines** (computed via `git ls-tree -r -l 753805d -- plans` + `git cat-file`). Live top-level `plans/*.md` = **1,644**. `47/864KB/8,868` cannot be reproduced from Git; possibly an earlier untracked working state on 2026-12-12. | **Inaccurate / not reproducible** (D1) |
| 10 | §1.3 categories exist: phase plans r2/r3/r4/evidence-audit; review-e6-runbook/state-docs/R5–R13; `evidence-index.md` 85 KB; e6-verify-* / acceptance; stale-claims-inventory/open-items-register; phase0-risk-register/action-items; phase1–6 and phase6-ops-docs; release-cut-workflow (`:83–90`) | All named files exist live: `plans/phase-plan-r2.md`, `-r3`, `-r4`, `phase-plan-evidence-audit.md`, `review-e6-runbook.md`, `review-state-docs.md`, `review-r5…r13b` (12 files present), `evidence-index.md` = 84,978 B (~85 KB), `e6-verify-a37/completion/mac.md`, `e6-acceptance-checklist.md`, `stale-claims-inventory.md` (19,496 B), `open-items-register.md`, `phase0-risk-register.md`, `action-items.md`, `phase1-gate-execution.md`, `phase2-python-ci.md`, `phase3-wheel-matrix.md`, `phase4-bench-parity.md`, `phase5-parity.md`, `phase6-ops-docs.md`, `release-cut-workflow.md`. | **TRUE** (names/sizes) |
| 11 | §2 rule: root contains exactly one agent pointer `AGENTS.md`; GEMINI.md redundant (`:98–103`) | Live: neither `AGENTS.md` nor `GEMINI.md` exists (both gitignored/untracked; `status.md:842,847`). The plan's Option A/B decision is moot live. | **Proposal; live state changed** (D8) |
| 12 | §2.2 quotes current `AGENTS.md` content (`:105–115`) | File absent live and never tracked (gitignored), so the quoted content cannot be verified against any live or Git blob. | **Unverifiable** |
| 13 | §2.3: GEMINI.md is byte-identical redundant content per `HANDOFF-2026-12-11-supervisor-restart.md` (`:125`) | Both files absent; `HANDOFF-2026-12-11-supervisor-restart.md` is absent live and absent from Git history (`git log --all -- '*HANDOFF-2026-12-11*'` empty). Cannot be verified. | **Unverifiable** |
| 14 | §3.1 principles (`:131–137`) | Principle text only; line 137 contains the Russian word "ремонта" ("In-place ремонта") — language defect (D7). No live claim. | **N/A (verbatim defect)** |
| 15 | §3.2 keep-at-root list and action items (`:139–151`): README, rust-ai-tooling, AGENTS, status/backlog/decisions, submodule READMEs; README perf sourcing; GEMINI decision; memdio-issues evaluation | README, rust-ai-tooling, status/backlog/decisions, submodule READMEs present (all tracked); AGENTS/GEMINI absent; `memdio-issues.md` present (376 B, 4 L; short log, looks static — unassessed by plan). README L28 now marks single-run provenance explicitly (partially satisfies C1.3). | **Live files mostly present; AGENTS/GEMINI absent** |
| 16 | §3.3 docs action items: add `docs/README.md`; index `artifacts-2026-12-11/*.md`; consolidate top-level plans (`IMPLEMENTATION_PLAN`, `MVP_PLAN`, `memdio-complete-plan`) into `legacy-plans/` (`:155–162`) | `docs/README.md` absent; `artifacts-2026-12-11/` absent; `docs/history/legacy-plans/` absent; top-level docs plans still in `docs/history/`. Line 162 lists only 3 of the 4 files that C2.3–C2.6 would move (omits `progress-checklist.md`) — internal inconsistency (D6). | **Not executed; D6** |
| 17 | §3.4 proposed archive tree: all listed source files exist in `plans/` (`:171–231`) | All listed names exist live (including `d-mac-doc-addendum.md`, `review-verification-d-c.md`, `state-docs-fixes.md`, `e6-completion-template.md`, `review-phase-plan-evidence.md`, `review-phase-plan-r2-detailed.md`, `review-phase-plan-r2.md`, etc.). Defects: `phase-plan-r2.md` is listed twice (`:214` under `phase-plans/` and `:224` under `phase-specific/`); the tree omits five files that C3.12 assigns (`state-docs-fixes.md`, `review-phase-plan-evidence.md`, `review-phase-plan-r2-detailed.md`, `review-phase-plan-r2.md`, `e6-completion-template.md`); C3.5 "All `review-*.md` → `review/`" conflicts with C3.12 (`review-phase-plan-*` → `phase-specific/`) and C3.13 (`review-verification-d-c.md` → `addenda/`) — all four files exist live (D4). | **Files TRUE; tree internally inconsistent** (D4) |
| 18 | §4 C1–C5: 59 unchecked checklist items (four source moves, plans moves, C4 grep updates, C5.7 summary, C5.8 status.md L175) (`:241–343`) | 0 checkboxes are checked. Live: `docs/README.md`, `docs/history/legacy-plans/`, `plans/active/`, `plans/archive/phase0/`, `plans/README.md`, `plans/reference-manifest.txt` all absent. C5.7's `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` absent; a **different** path `plans/archive/CONSOLIDATION-SUMMARY.md` exists (2,453 B, tracked, 2026-12-16 18:21Z, later flat-summary decision). C5.8 `status.md L175` cannot be mapped: live line 175 is an Agent37 instance line and status.md is now 1,546 L (was untracked/179 L at plan time) (D9/D10). | **Not executed; TRUE as draft state** |
| 19 | §5 dependency 1: `plans/phase6-ops-docs.md` covers runbook consolidation (`docs/release/runbook.md`), doc drift sweep, remote-host lifecycle automation, evidence index rebuild, archive organization (`:351–356`) | File exists (32,963 B). Headings/grep confirm: §3 "ONE authoritative release/runbook set" with `docs/release/runbook.md` row; §4 "automated stale-claim sweep" (`scripts/doc_drift_sweep.py`); §5 remote-host lifecycle automation (`scripts/a37.py`); `docs/release/evidence-index.md` row; archive/cleanup §F row and `.cao-tasks` immutable archive. Target paths `docs/release/runbook.md` absent live (proposed only). | **TRUE** |
| 20 | §5 dependency 2: `plans/stale-claims-inventory.md` exists (`:358`) | Exists (19,496 B, dated 2026-12-11, 31 stale claims). | **TRUE** |
| 21 | §5 dependencies 3–4: `HANDOFF-2026-12-11-supervisor-restart.md` §§4,5,6; `.cao-tasks/20261205-phase0-resume/root-doc-triage-20261211.md` (`:360–362`) | Both absent live; `HANDOFF` absent from Git history; `.cao-tasks/` contains only `verification/` (no `20261205-phase0-resume`). Cannot be verified. | **Unverifiable (grounding inputs gone)** |
| 22 | §6 risk mitigations: 47 plan files (`:372`); options presented "explicitly in §2.2" (`:384`); status/backlog/decisions kept at root (`:389–393`); moves 864 KB (`:397`) | `status.md`/`backlog.md`/`decisions.md` are at root live ✓. Options A/B are actually in **§2.3** (`:117–125`), not §2.2 (`:105–115` is AGENTS.md content) — cross-reference defect (D5). 47/864 KB is D1. | **Mostly TRUE; D5** |
| 23 | §7 open questions Q1–Q5 (`:405–411`) | Q1 GEMINI: both pointer files absent, `status.md:842` calls Q1 moot; Q2 README table: footnote L28 added; Q3 `memdio-issues.md` still at root; Q4 `phase6-ops-docs.md` exists separately (coexistence); Q5 nine-category list counts 9 ✓. No operator decisions recorded in the plan. | **TRUE as open items** |
| 24 | §8 success criteria (8 checkable exit conditions) (`:415–424`) | None satisfied live: `plans/` root has 1,644 `.md` files; only `plans/archive/` exists containing the flat `CONSOLIDATION-SUMMARY.md`; `plans/active/` absent; `plans/archive/phase0/` absent; root has zero pointer files (AGENTS/GEMINI absent), not one/two; `docs/README.md` absent; old paths still grep; `plans/reference-manifest.txt` absent; phase0 summary absent. | **Accurate unchecked criteria; none met** |
| 25 | §9 grounding sources (`:428–437`): `ls -1 *.md`, `phase6-ops-docs.md`, `HANDOFF`, read-only/no remote | `phase6-ops-docs.md` exists; `ls -1 *.md` now 8 vs the 19 claimed elsewhere; `HANDOFF` absent; method/process statements ("No remote access, no doc edits, no credentials used") are not auditable from the tree; no evidence of edits by this plan. | **Partly verifiable; process claim unverifiable** |
| 26 | §10 what could NOT be verified (`:441–446`): exhaustive grep deferred; `memdio-issues.md` not read; operator prefs; ops-docs merge | `memdio-issues.md` exists live (376 B / 4 L, short issues log), consistent with an unread/deferred disposition; limit statements cannot be falsified from live tree. | **Consistent** |
| 27 | Status: DRAFT, awaiting operator review of §7 and approval of §4 before any moves; next action operator Q1–Q5 (`:450–452`) | File tracked clean, 0 checked boxes; live state shows no moves; later `plans/phase6-execution-plan.md` (with different C1–C7 chunk numbering, D-006) governs Phase 6 execution instead — this document remains a historical DRAFT. | **TRUE (document state)** |

No other checkable external claim diverged.

---

## 3. Defects and observations

- **D1 — plans inventory is not reproducible, and was already wrong at its own commit (`:80`, `:166`, `:397`).**
  Commit `753805d` (which introduced this plan on 2026-12-12) contains **62** top-level `plans/*.md`
  files, **1,049,239 B** and **12,391 lines**; the plan says 47 / ~864 KB / 8,868 lines. Live
  `plans/*.md` is 1,644. The 47-file figure may describe an earlier working state on 2026-12-12, but
  it cannot be reproduced from the committed tree.
- **D2 — `docs/releases/phase0/` file-pair count is internally and externally wrong (`:64`).**
  `:64` says "5 .md + 5 .json pairs, ~23KB"; its own tree (`:65–73`) lists 4 md+json pairs + one
  `provenance.md` = 5 `.md` + 4 `.json`; live has exactly 5 `.md`, 4 `.json`, 9 files, 23,540 B.
- **D3 — `docs/history/artifacts-2026-12-11/` and the `docs/` totals have no live or Git basis
  (`:48–58`, `:76`, `:161`).** The directory and its 10 listed `.md` files are absent from the live
  tree and from all Git history (`git log --all -- '*artifacts-2026-12-11*'` empty). Live `docs/` is
  68,253 B / 9 `.md`, not ~176 KB / 22 `.md`.
- **D4 — plans-archive checklist contradictions (`:171–231`, `:272–315`).**
  (a) C3.5 (`:273`) moves *all* `review-*.md` to `review/`, but C3.12 (`:303–305`) moves
  `review-phase-plan-evidence.md`, `review-phase-plan-r2-detailed.md` and `review-phase-plan-r2.md`
  to `phase-specific/`, and C3.13 (`:315`) moves `review-verification-d-c.md` to `addenda/` (all four
  exist live). (b) §3.4 lists `phase-plan-r2.md` twice (`:214` and `:224`). (c) The §3.4
  `phase-specific/` list omits five files C3.12 assigns (`state-docs-fixes.md`,
  `review-phase-plan-evidence.md`, `review-phase-plan-r2-detailed.md`, `review-phase-plan-r2.md`,
  `e6-completion-template.md`; all exist live).
- **D5 — wrong internal cross-reference (`:384`).** §6.2 says options A/B are presented "explicitly
  in §2.2", but §2.2 (`:105–115`) is the AGENTS.md content block; the options are in §2.3
  (`:117–125`).
- **D6 — `docs/` consolidation list omits `progress-checklist.md` (`:162`).** §3.3 lists only
  `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md` for `legacy-plans/`, while
  C2.3–C2.6 (`:259–262`) move all four; live `docs/history/` has four files.
- **D7 — non-English word in the plan (`:137`).** "In-place **ремонта**" should read "repair".
- **D8 — dated snapshot statements differ from live state (expected for a 2026-12-12 DRAFT, but worth
  recording).** `status.md`/`backlog.md`/`decisions.md` are listed "untracked" (`:33–35`) but are now
  tracked (`ad91c42`, 2026-12-12) and larger (1,546 / 118 / 206 lines); root `.md` count is 8 live vs
  19; `AGENTS.md`/`GEMINI.md` are absent live (ignored untracked; `status.md:842,847`); the README
  performance table now has a provenance-disclaimer footnote (`README.md:28`).
- **D9 — summary path differs from live state (`:342`).** C5.7 creates
  `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`; that path is absent. Live has
  `plans/archive/CONSOLIDATION-SUMMARY.md` (2,453 B, tracked, 2026-12-16Z) from the later
  flat-vs-phase0 decision, which this plan does not anticipate.
- **D10 — `status.md L175` checkpoint is not mappable (`:343`).** At plan time `status.md` was
  untracked/179 lines; live it is tracked and 1,546 lines, and line 175 is an unrelated Agent37
  instance note.
- **Note (not a defect):** the plan is explicitly a read-only DRAFT (`:3–4`, `:450–452`) with no
  checked boxes; C1–C5 are proposals. The later governing `plans/phase6-execution-plan.md` uses
  different chunk definitions (C1–C7) and D-006, so this document is historical input, not the
  current execution contract.

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T15:03–15:05Z and against the Git blobs at the plan's
  own commit `753805d` (read-only `git ls-tree`/`cat-file`). No checklist step was executed; no file
  other than `plans/work-p6-docs-plan-check-b-s26.md` was created or modified in the workspace.
- Claims about untracked/gitignored files that no longer exist (`AGENTS.md`, `GEMINI.md`,
  `CLAUDE.md`, `WARP.md`, `HANDOFF-2026-12-11-supervisor-restart.md`, `.cao-tasks/20261205-phase0-
  resume/`, `docs/history/artifacts-2026-12-11/`) cannot be checked against Git and are marked
  unverifiable; no attempt was made to reconstruct them.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched).

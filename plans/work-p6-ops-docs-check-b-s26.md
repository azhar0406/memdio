# P6 ops-docs — verification of `plans/phase6-ops-docs.md` (s26, part B)

**Task:** verify claims in `plans/phase6-ops-docs.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/evidence edit, no Git mutation, no
benchmark, no network.
**Cutoff:** 2026-12-17 **15:10:34–15:13:11Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 0. Target identity and review position

`plans/phase6-ops-docs.md` — **32,963 B, 252 lines, mtime 2026-12-16 12:27:45Z** (a day *before*
this session cycle), **tracked and clean vs HEAD**, self-dated ":3 Date: 2026-12-11", ":6 DRAFT —
unapproved". **UNREVIEWED**: no `plans/review-*ops-docs*` file exists at cutoff. It is nonetheless
the policy source other s23/s24 docs cite (`:101` no-rewrite rule and `:126` phase-plan
supersession were verified verbatim in the C4 checklist check).

**Consequence:** the doc's own §2 heading labels the inventory "verified read-only, 2026-12-11",
so staleness is disclosed — but "historically labelled" is not the same as "still true", and 7 of
its concrete claims are now **false**, not merely old.

## 1. Claims still true (verified live)

| Claim | Live evidence |
|---|---|
| §4.2 item 3 — `README.md` L18–26 is an unsourced performance table "67 ms store / 15 ms retrieve / <1 ms FTS5 / 150 ms semantic / 127 ms cold start" | `README.md:18–26` = `## Performance` + header + `Store memory 67ms¹`, `Retrieve memory 15ms¹`, `Word search (FTS5) <1ms¹`, `Semantic search 150ms¹`, `MCP server cold start 127ms¹` — **all five numbers and the range match exactly** |
| §4.2 item 6 — phase-plan Phase-0 rows still claim D5 "READY, NOT DELETED" | `plans/phase-plan.md:55` = `| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical …` ✓ (and the underlying fact inverted: the 3 files are deleted+absent — verified in the C4 check) |
| §2.3 sizes of 3 of the 4 `docs/history/` files | `IMPLEMENTATION_PLAN.md` **2,080 B** ✓ exact; `MVP_PLAN.md` **2,051 B** ✓ exact; `progress-checklist.md` **2,798 B** ✓ exact |
| §5.1 open lifecycle debt — instance `qolohnofwe` still running, deletion pending user | `status.md:175` = "**Agent37 instance `qolohnofwe` (C capture) is still running**, awaiting user approval to delete" ✓ |
| §7 W1–W8 are execution-phase, "nothing starts now" | **all** proposed artifacts absent: `scripts/doc_drift_sweep.py`, `scripts/a37.py`, `docs/release/`, `docs/release/runbook.md`, `docs/release/ops.md`, `docs/release/evidence-index.md` → nothing was executed |
| §1 confidence framing — Phase 6 flagged LOW-confidence/inferred in `plans/phase-plan.md` | `phase-plan.md` Phase-6 block carries "**Confidence: LOW.**" ✓ |
| §2.1 "Already cleaned: D5 deleted 3 root duplicates … sha256 evidence in `d5-deletion-readiness-20261211.md`" | the 3 files are absent/untracked ✓ (the cited readiness doc is itself absent — see defect 5) |

## 2. Claims now FALSE (with live values)

| # | Doc claim (line) | Live at cutoff |
|---|---|---|
| 1 | `:23` repo root = **19** `.md` files (`ls -1 *.md \| wc -l`) | **8**: `PARITY.md`, `README.md`, `backlog.md`, `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md` |
| 2 | `:25–37` the 7-file session-review scatter "is what remains", all untracked | **all 7 absent**: `e3-decision-request-review`, `e4-runbook-result-accuracy`, `macos-wheel-check-proposal-review`, `release-handoff-review`, `release-handoff-review-2`, `wheel-link-validation-execution-review-2`, `…-caveats` |
| 3 | `:40–42` root docs `README.md` 13,253 B · `dev-result.md` 14,662 B · `rust-analyzer-crash.md` 33,452 B · `rust-ai-tooling.md` 6,169 B | README **13,663 B** (+410); `dev-result.md` **ABSENT**; `rust-analyzer-crash.md` **ABSENT**; rust-ai-tooling **6,369 B** (+200) |
| 4 | `:44` "status.md (179 lines), backlog.md (48), decisions.md (35) — **all untracked**" | **1,559 / 118 / 206 lines**; all three **tracked** (`git ls-files` rc=0), `status.md` the only dirty working-tree file (` M`, +294 vs HEAD) |
| 5 | `:45` "Agent pointers remaining after D-010 are `GEMINI.md`, a squad pointer, and `AGENTS.md`" | **GEMINI.md ABSENT, AGENTS.md ABSENT** (Q1 retirement happened; the C2 chunk that owns those paths is itself still user-gated) |
| 6 | `:66–68` "`docs/` contains **only** `history/` with 4 files … memdio-complete-plan.md (37,024 B)" | `docs/` also holds **`releases/phase0/`** (9 gate artifacts: `postfix-gate-{a37,mac}-{short,long}.{json,md}`, `provenance.md`); `memdio-complete-plan.md` = **37,284 B** (+260) |
| 7 | `:187`/:244 entry item and §10.3 — "D-001 ruled by the user … **still open** (`decisions.md` L6)" | `decisions.md:6` = "## D-001 — … **(CLOSED by USER — ACCEPTED; see USER RULINGS)**" → closed, so this entry criterion is satisfied, not unmet |

## 3. Now unverifiable (its evidence base left the checkout)

§2.2's whole task-archive inventory — **691 entries, 641 `.md`, 209 `*-review*`, 138 `*-task*`,
102 `*result*`, 27 further matches**; the four runbooks with exact sizes (`e4-wheel-rebuild-runbook`
21,629 B/400 L, `e5-preflight-runbook` 44,022 B/760 L, `e6-execution-runbook` 3,875 B/68 L,
`next-session-runbook` 24,558 B/326 L); the `postfix-SOURCE_HASHES.txt` L14–23 precedence chain and
its deferred rows L26/L30/L31/L48; `DELIVERABLES-INDEX.md` "Last built: 2026-12-10" (L5) — plus
§4.2 items 1, 4, 5 (e5 HEAD pins L124/L191; index staleness; manifest rows) and §5.1's
`.cao-tasks/20261204-benchmark-machines/a37.py` (3,959 B) / `dev-result.md` / handoff line cites.
**Live: `.cao-tasks/20261205-phase0-resume/` is ABSENT** (`.cao-tasks/` is `.gitignore:174`, a
local-only directory that has since been pruned), so none of those numbers can be re-measured here;
the same absence is what makes the C4 addendum's "verified absent" language true.
`plans/gate-ledger-recheck-20261211.md` (§4.1's "11 stale statements") is likewise **absent**, so the
count is unverifiable — while its successor `plans/phase6-stale-claims-20261212.md` **does** exist
(85 lines) and is separately verified in `plans/work-p6-stale-claims-check-e-s26.md`.

Line-cite drift: `:12–15` cites `phase-plan.md` **L143–151** for Phase 6 (Goal L147, Work **L149**,
Entry/Exit L151). Live: the Phase-6 header sits at **`:148`**, **`:149` is blank**, and the
Goal/Work/Entry text has shifted; the file was rewritten on 2026-12-17 (mtime 12:27:45Z), so all
four anchors are off-by-a-few and "L149" now points at an empty line. Same class as §10.5/R7's
`status.md L175` → `status.md:175` is now the `qolohnofwe` line, not the P9 assignment it cited.

## 4. Language-compliance defect

`:245` (§10.4) mixes a non-English word into an English-only corpus: "**~25 read directly, 其余
covered by counts/greps**". Every other line is English. Minor, but it is the only such line in the
file (verified by scan) and it survives in a tracked, committed document.

## 5. Bottom line

**The doc is honest about being a 2026-12-11 snapshot and correctly forecasts the work (W1–W8 all
unexecuted, all proposed artifacts absent, README perf table exactly as described, phase-plan D5 row
still stale, `qolohnofwe` still running, 3 of 4 docs/history sizes exact) — but 7 concrete claims
are now false**: root `.md` count (19→**8**), the 7-file scatter ("what remains" → **all gone**),
two root docs that no longer exist, the tracked/untracked inversion of the supervisor-state trio
with 179/48/35 → **1,559/118/206**, GEMINI+AGENTS pointers (both **gone**), "`docs/` contains only
`history/`" (**`releases/phase0/` exists**, and memdio-complete-plan grew +260 B), and "D-001 still
open" (**CLOSED by USER**). Its §2.2/§4.2/§5.1 numeric core is now **unverifiable** because
`.cao-tasks/20261205-phase0-resume/` and `gate-ledger-recheck-20261211.md` are absent, and its
`phase-plan.md` L143–151 / `status.md` L175 anchors have drifted off target. The file is
**UNREVIEWED** and predates this session; treating any §2 number as live would be wrong.

## 6. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `ls`, `find`, `cat -A`, `git
rev-parse/ls-files/diff/log`. Only this file written; no edits elsewhere; no Git mutation; no
benchmark; no network.

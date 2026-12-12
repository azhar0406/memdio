VERDICT: CHANGES_REQUESTED

# R5 - Independent verification of plans/review-state-docs.md (2026-12-11, session 4)

Reviewer: 0c36df37 (crowllm/claude-sonnet-5-5). Task S4-R1. Read-only: no reviewed file was edited.
Live checks run: `git status/branch/log/ls-remote`, `cao-ctl roster/workers/strike list/inbox count`,
`~/.cao-profiles/models.conf`, `find` for models.conf*, byte sizes, and line-level greps of
`status.md`, `backlog.md`, `decisions.md`, the supervisor-restart HANDOFF and `plans/phase-plan.md`.
No Rust work, so the rust-analyzer MCP was not needed. No remote host or benchmark was touched
(`git ls-remote origin` against the git remote only).

## 0. Bottom line

The earlier review is accurate. All 10 numbered contradictions are still present in the files
today; none was applied or fixed (status.md and backlog.md were last written 18:29-18:30, the
review-state-docs fix spec `plans/state-docs-fixes.md` does not exist yet). Zero are FALSE.
Four things changed since the review was written:

- the live supervisor is now `2d380b51` (session 4), not `19c29b58`;
- the 16 workers it cites by ID (session 3) were all closed, and a new 16-worker fleet (session 4) is live;
- file sizes grew (backlog.md 5,221 B, decisions.md 3,216 B);
- one line citation is wrong (HANDOFF 81-82).

The review also missed contradictions, listed in section 3. The most serious are the backlog
"Completed earlier" table (wrong files, wrong R1-R4 meaning) and three conflicting status.md
statements about which P-plans were delivered. Verdict is CHANGES_REQUESTED because the state docs
still need the fixes and the review needs the additions below, not because the review was wrong.

## 1. Live ground truth (2026-12-11, checked now)

| Item | Live value |
|---|---|
| Git HEAD / branches | `phase0-ci-verify` HEAD `62096dd` = `phase0-commit`; `main` = `c1c4848`; tracked tree clean |
| origin (ls-remote) | `phase0-ci-verify` = `phase0-commit` = `6f7ba48`; 62096dd is unpushed (ahead 1) |
| 62096dd | `.gitignore` only, +22, parent `6f7ba48` |
| Supervisor | `2d380b51` deepseek/deepseek-flash |
| Fleet | 16 workers (12 dev + 4 reviewer), all `completed`/0 pending. IDs: dev 86b722f3 8de604c6 d13d37cc 44802b5b a511187f be91be36 2cc92508 5d5a5522 6d003b02 90cac403 7b6fcc88 da5b4554; reviewers 0c36df37 b4155e47 3c14f1eb 90d9ed7d. None of the session-3 IDs and no `050200cd` present |
| Strike list / inbox | strike list empty; inbox 0 |
| models.conf | only `~/.cao-profiles/models.conf` exists (full roster, 17 non-comment lines). `find` over `~/.cao-profiles` and the repo found no `models.conf.full.bak`, `models.conf.one-dev.bak`, or repo-root `models.conf` |
| Root state docs | `backlog.md` 5,221 B, `decisions.md` 3,216 B, `status.md` 25,313 B (268 lines) |
| Evidence | `e4-a37-buildtree-md5.md` 5,543 B; `postfix-preflight-a37.txt` 13,596 B; `postfix-preflight-mac.txt` 7,826 B; D5 root files absent |
| Untracked (git status --short) | 10 top-level entries, 182 paths with `-uall` |

## 2. Verification of review section 2

| # | Review claim | Class | Evidence and correction |
|---|---|---|---|
| 1 | status.md line 7 supervisor `18870f4f` idle is stale; live supervisor `19c29b58` | CONFIRMED, target OBSOLETE | Line 7 still reads `18870f4f ... idle`. The contradiction stands, but the live supervisor is now `2d380b51`. Line 163 (`19c29b58`) is also stale history. The fix must name `2d380b51`. |
| 2 | Lines 8 and 10 (NONE running, fleet HELD) contradict the deployed fleet | CONFIRMED | Lines 8-10 unchanged. Live roster has 16 workers. Add line 9 ("Reviewers running: NONE"), which the review omitted: 4 reviewers are live. The review's "16-worker roster" now means the session-4 fleet; the session-3 fleet it matched was closed (status.md line 228). |
| 3 | models.conf: line 20 vs 149 vs 165; only 165 matches | CONFIRMED | Line 20 ("reduced to supervisor + crowllm/qwen4-max") and line 149 ("supervisor + martllm/z-ai/glm-5.3-flash") still present, mutually inconsistent and false. Line 165 ("full") is correct. Add lines 58, 108, 128 ("models.conf still reduced") and 158, which carry the same stale claim and were not cited. |
| 4 | `.bak` restore files and repo-root models.conf do not exist | CONFIRMED, one citation wrong | Verified absent by `find`. status.md refs at 21, 58, 108, 149, 158 (review cited 20-21, 108, 149). HANDOFF refs are lines 85-86 only; lines 81-82 are the two-line config block, not `.bak` references (review cited "81-82, 85-86"). Lines 202 and 226 of status.md already state the files do not exist, so the doc contradicts itself rather than merely being stale. |
| 5 | "idle/0 pending" (status.md 168) vs live "completed" | OBSOLETE | Line 168 is still there, but it describes the session-3 fleet, which was closed (line 228). The live fleet is a different set and is also `completed`. Rewording to "completed" would fix a statement about workers that no longer exist. Correct fix: mark the session-3 section historical (line 232 already says session 4 supersedes it) and put current state in the header. |
| 6 | HANDOFF line 70 "decisions.md does not exist" | CONFIRMED | Line 70 unchanged. File exists, now 3,216 B (review said 1,842 B). Same line also says "Zero reviewers deployed", false now (4 reviewers live). |
| 7 | HANDOFF line 71 "backlog.md and decisions.md do not exist" | CONFIRMED | Line 71 unchanged. Sizes now 5,221 B and 3,216 B (review: 3,277 and 1,842). "plans/ and status.md untracked" is still true. |
| 8 | HANDOFF line 78 "models.conf reduced to two lines" | CONFIRMED | Line 78 unchanged. Live file is the full roster. |
| 9 | HANDOFF line 88: `050200cd` may still be alive/idle | CONFIRMED | Line 88 unchanged; status.md line 156 says CLOSED; live roster has no `050200cd`. |
| 10 | phase-plan.md Phase 0 table is pre-action | CONFIRMED | All five cited lines unchanged and false: 39 (origin and both branches `6f7ba48`; branches now `62096dd`), 47 (E5 NOT STARTED; now done GREEN 18/18), 49 (D4 uncommitted; committed), 50 (D5 NOT DELETED; deleted), 59 (`e4-a37-buildtree-md5.md` "still absent"; exists, 5,543 B). Also stale and uncited: line 42 "1 modified tracked file + 16 untracked" (tracked tree is clean now), line 48 stays true (E6 not started). backlog.md line 6 and status.md line 109 do cite it as the plan. |

Review section 1 ("what is correct") re-check: git state, 62096dd contents, D5, C, D file sizes, strike list
empty, inbox 0, 12+4 split: all still true. Only the cited worker IDs are obsolete.

## 3. Contradictions the review missed

M1. **backlog.md "Completed earlier (sessions 2-3)" table is wrong.** It lists P1-P8 with outputs, and R1-R4 with
`plans/review-r1-phase-plan-evidence.md`, `review-r2-phase2-3.md`, `review-r3-phase4-5.md`, `review-r4-phase6-plus.md`.
None of the four R-files exist in `plans/`. The real R1-R4 (status.md line 176) were C/D verification, phase-plan
review, E6 runbook readiness and state-docs audit, producing `review-verification-d-c.md`,
`review-phase-plan-r2*.md`, `review-e6-runbook.md`, `review-state-docs.md`. P1 is listed as done at
`plans/review-phase-plan-evidence.md` (exists, 20,803 B) while backlog S4-1 and status.md say P1 was never delivered
and reassign it.

M2. **status.md gives three different delivery tallies for session 3.** Line 197: P1, P2, P3, P10 not delivered.
Line 211: only P1 and P2 not delivered. Lines 210 and 222: 10 dev docs delivered including P3 and P10, only P1 missing.
Files present: `phase2-python-ci.md` (6,912 B), `phase3-wheel-matrix.md` (11,360 B), `e6-locale-ruling-analysis.md`
(17,544 B), so line 197 is wrong for P3 and P10, and lines 211 and 222 are wrong for P2 if the file counts.

M3. **decisions.md D-005 is stale.** It is still "OPEN, user approval needed" to recycle 16c13f1c, 81058eb6, 08fbd4ad,
105afadc, ae7ac07e, 2b8724f8, 061ce5b2, 6ebad247. All of those were closed at user order in session 3 (status.md line
228) and are absent from the live roster. Also D-002 reports the session-3 fleet as running with no note that it was torn
down.

M4. **decisions.md does not record the E3=B gate-contract question.** D-006 says E6 is held on "the new E3=B gate-contract
choice", and backlog and status.md call it a user decision, but there is no D-00x entry and the "Pending" list omits it.
decisions.md is described as the ruling register.

M5. **status.md untracked counts disagree.** Lines 207 and 230: "18 untracked entries"; phase-plan.md line 42: "16";
live `git status --short`: 10 top-level entries (182 paths with `-uall`), after the artifact move into
`docs/history/artifacts-2026-12-11/`.

M6. **status.md session-3 header says "E HELD" and session 4 says "FLEET DEPLOYED" while the file top still says HELD
and no fleet.** The "SUPERSEDES ALL EARLIER SECTIONS" banner is at line 232, but the header (lines 5-21) sits above
every section, so a reader of the first 20 lines (the HANDOFF line 4 instructs "then status.md") gets the pre-session-3
state first. This is the root cause of items 1-3.

M7. **Format and numbering defects.** backlog.md "Blocked on user" numbers two items "2." (lines 61-62, 1-2-2-3-4).
decisions.md: D-004, D-005, D-006 follow the "Pending" section, and D-006 starts on the line right after D-005 with no
blank line. Item IDs collide: status.md session 4 uses P1-P10, session 3 used P1-P12, backlog "Completed" uses P1-P8,
and backlog S4-n renumbers the session-4 items.

M8. **Review-quality nit.** `plans/review-state-docs.md` cites "HANDOFF lines 81-82" for `.bak` (wrong, see item 4) and
quotes file sizes that have since changed (1,842 B, 3,277 B). Not harmful, but the fix spec (`plans/state-docs-fixes.md`,
not yet written) should not copy them.

## 4. Fix list for the state docs (consolidated, for the supervisor to apply)

1. status.md header lines 5-10 and 18-21: set supervisor `2d380b51`, fleet DEPLOYED 16 (12 dev + 4 reviewer), E HELD, full `~/.cao-profiles/models.conf`; remove all `.bak` instructions at lines 21, 58, 108, 149, 158.
2. Session-3 section (lines 161-168): annotate as historical (fleet torn down), fix or drop "all idle/0 pending".
3. Reconcile the delivery tallies at lines 197, 210-211, 222.
4. backlog.md: rewrite the "Completed earlier" table to the real files; fix duplicate "2.".
5. decisions.md: close or annotate D-005, add the E3=B gate-contract item, fix section order and the D-005/D-006 break.
6. HANDOFF lines 70, 71, 78, 85-88: mark "pre-restart, superseded by status.md" or correct. Do not fix 81-82.
7. phase-plan.md lines 39, 42, 47, 49, 50, 59: update or add a supersession banner (the revised `plans/phase-plan-r2.md` is still pending).
8. Replace untracked counts (18/16) with the live number at fix time.

## 5. Limits

I did not re-verify evidence file contents beyond size and existence, the wheel sha256s, or Agent37 instance `qolohnofwe`
(remote host, out of scope). The session-4 outputs (`state-docs-fixes.md`, `phase-plan-r2.md`) did not exist at review
time, so I could not check whether they already address items 1-10.

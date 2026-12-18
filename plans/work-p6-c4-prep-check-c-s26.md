# P6 C4 prep revision 2 — live claim verification (s26, check C)

**Task:** `P6-C4-PREP-CHECK-C-S26` — verify the claims in `plans/phase6-c4-prep-s23.md`
against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checklist or script was edited; no Git mutation; no test, build, benchmark or network.
Commands were limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `find`, read-only Python
checks, and `git rev-parse/status/log/show/ls-files/grep`. The validator was extracted from the
target and executed read-only to stdout; capture files were written only under
`/home/node/tmp/opencode`, not in the repo.
**Capture:** 2026-12-17T15:06–15:10Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked tree differs from HEAD only by
the pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-c4-prep-s23.md` — 410 lines / 28,881 B, sha256
`2682c9694a13b1ec8b9b9df1913a51c03850991ba0cebabc6ff4c070f8528e94`, mtime 2026-12-17 03:52:26Z,
tracked at `dfdef82`, clean. Its header (`:6`) anchors it to `phase5-parity @ 64fae9b` (commit
exists, ancestor of HEAD, authored 2026-12-16 13:25Z).
**Review status:** the original `plans/review-phase6-c4-prep-s23.md` is **CHANGES_REQUESTED** (two
rounds: five blockers plus 4 additional changes). `plans/review-phase6-c4-prep-fix-s23.md`
(04:05Z, 3,497 B) is **Verdict: APPROVED**, confirming all blockers resolved.

---

## 1. Verdict

**Substantively accurate and already APPROVED as a D5-addendum prep.** The governing-policy
citations (`phase6-ops-docs.md:101,126`), current `phase-plan.md` D5 line inventory (`L55, L63,
L75, L86`), stale-claims recheck defects (`L50` anchor, `"copies remain"` clause), historical
evidence status (`d5-deletion-readiness-20261211.md` absent, `status.md:159` record, D-006),
row-10 "11 live" count (`(75,2),(98,1)`), validator live result (exit 1) and the link-gate
historical baseline all reproduce. The target's validator is fail-closed on the live tree and
reproduces 11 PASS / 15 FAIL checks.

Defects recorded in §3: **D1** the self-test says the live tree fails `P4 ×12`, but the code has
11 P4 checks and the live run yields **P4 ×11**, P6, P8 ×3; **D2** `:20` calls ops-docs L101
"§4's principles", while L101 is §3.2 rule 2; **D3** the live execution plan now says C4 may edit
`phase-plan.md` "via supersession addendum for D5 row" (target's quoted "D5 row only" was exact at
`64fae9b` but changed in `dfdef82`; rows 9/10 and check 2 remain unamended); **D4** the "today"
link-gate figures (`FAIL=86`) are historical — live is exit 2, `OK=531 WARN=0 FAIL=359`; **D5**
the simulation/drift scratch (`/tmp/opencode/c4sim`) is absent, so only the live-tree self-test was
independently reproduced. None changes the prep's substantive conclusions or its APPROVED status.

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Target claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Revision 2 addresses both CHANGES_REQUESTED review rounds; review fix file missing; branch `@64fae9b` (`:1–12`) | `review-phase6-c4-prep-s23.md` has original findings (`:3` CHANGES_REQUESTED) and "Independent recheck" (`:25–38`, verdict remains CHANGES_REQUESTED, 4 additional changes). `review-phase6-c4-prep-fix-s23.md:3` is **APPROVED** and lists each blocker resolved. Commit `64fae9b` exists and is an ancestor of HEAD. Target tracked at `dfdef82`, clean. | **TRUE** |
| 2 | Policy: execution plan row 9 demands rewrite; C4 file set is "`phase-plan.md` (D5 row only)"; ops-docs L101 forbids rewriting and L126 says addendum; target `:20` calls these "§4's principles (L101)" and "findings list (L126)" | Live execution plan L88 still says row 9 "fix READY, NOT DELETED → files deleted"; L169 now reads "`plans/phase-plan.md` (**via supersession addendum for D5 row**)" (changed in `dfdef82`; at `64fae9b` it was "`D5 row only`"). Ops-docs L101 is under `### 3.2 Document lifecycle rules` (L98), **not** §4 (starts L113); L126 is §4.2 item 6 and says "needs a dated supersession addendum, not a rewrite" — exact quote. Target §1.1 `:36–37` quotes both correctly; only `:20` misattributes the section. | **TRUE quotes; `:20` section attribution wrong** (D2); live C4 wording drift (D3) |
| 3 | Canonical stale-claim check cannot pass verbatim: recheck §4 says L50 (actual L55), "copies remain" false (`.cao-tasks/20261205-phase0-resume` absent), rewrite conflicts with L101; resolution is cross-reviewed amendment or mapping decision (`:121–147`) | `plans/stale-claims-recheck.md:76–86` is `### 4. D5 Deletion Status — ACTIVE`; L78 says `phase-plan.md L50`; L86 contains "copies remain in `.cao-tasks/20261205-phase0-resume/`". Live `.cao-tasks/20261205-phase0-resume` is absent (`.cao-tasks/` contains only `verification/`); phase-plan L55 is the actual row. `review-phase6-c4-prep-fix-s23.md:18–24` confirms resolution accepted. | **TRUE** |
| 4 | Historical evidence: `d5-deletion-readiness-20261211.md` absent; `status.md:159` is tracked supervisor record with task-dir copy sizes 2197/2047/768 B; recheck §4 quotes vanished HANDOFF L44; D-006 L44–47 moved not deleted; D-010 L64 unrelated; no D5 decision id (`:22`, `:315–327`) | `find . -name '*d5-deletion-readiness*'` empty; no Git history. `status.md:159` exact: all 3 root files absent, task-dir copies intact (2197/2047/768 B). Recheck L81 quotes HANDOFF L44. `decisions.md` D-006 L44–47: 9 superseded root artifacts "moved (not deleted)"; D-010 L64 is Claude-docs removal; no D5-specific decision entry found. | **TRUE** |
| 5 | Four D5-bearing lines in `phase-plan.md` at L55/L63/L75/L86; `grep 'READY, NOT DELETED'` = 1; `grep -nw D5` = 4; plain grep = 6 (L64/L87 MD5) (`:23–24`, `:45–58`, `:149–156`) | Verified live: L55 exact D5 row; L63 pending delete row; L75 exit criterion "D5/D4/C resolved"; L86 work-order step; `grep -c READY`=1; `grep -nw D5` = {55,63,75,86}; plain grep = {55,63,64,75,86,87}, with L64 and L87 "MD5 recapture". | **TRUE** |
| 6 | Addendum insertion point after L57 before L59 heading; addendum text names all D5 lines, absent files, task dir absent, D-006, L63 destructive/user-only, status.md:159, recheck §4, unavailable citation, L101/L126 (`:60–95`) | `plans/phase-plan.md` L57 is last Phase 0 row (Auth packet), L58 blank, L59 `## Blocked on explicit user authorization`; L63 row says "destructive, local", "irreversible → user-only". All three root duplicates absent; addendum quotes/tokens match the validator's P4 token list. | **TRUE** |
| 7 | §1.4 proposed amendment for execution plan row 9, check 2 and row 10 owner `C4/C3 → C3`; not applied yet (prep only) (`:97–108`) | Live execution plan row 9 L88 unchanged ("fix ... files deleted"); check 2 L137 still "resolved or archived"; row 10 L89 still owner `C4/C3`. C4 file set L169 changed separately to addendum wording in `dfdef82`. | **TRUE at capture; partially realized live** (D3) |
| 8 | §1.5 C4 must not execute until supervisor records decisions.md approval of addendum mechanism and widened boundary; prep cannot create it (`:110–115`, `:394–401`) | No such decision entry exists in `decisions.md`; target's own open-decisions list records the requirement; execution plan rows still unamended. | **TRUE** |
| 9 | §3 validator: named predicates P1–P8, exit 0/1/2 semantics, `lexists` absence not error, four frozen fragments by content, whole-word D5 regex, quoted-block flattening, recheck amended OR mapping decision (`:160–246`) | Extracted `:168–238` and ran read-only: exit **1**, 11 PASS / 15 FAIL; failures are P4 ×11, P6, P8 ×3; P1–P3/P5/P7 pass. Code uses `os.path.lexists` (P1/P2), `D5WORD = (?<![A-Za-z0-9])D5(?![A-Za-z0-9])`, four `FROZEN` fragments, P6 `amended or mapped`, exit 2 on read `OSError`. | **TRUE** |
| 10 | §3.1 self-test: live tree fail "P4 ×12, P6, P8 ×3" exit 1; simulated approved tree all PASS exit 0 (26 PASS lines); drift 5th D5 line and second addendum both FAIL exit 1 (`:249–271`) | Live run reproduces exit 1 and P6/P8, but **P4 fails 11 times, not 12** (P4 has 11 checks: 1 block + 9 tokens + 1 date). Total checks = 26, so all-pass simulation is arithmetically plausible. `/tmp/opencode/c4sim` is absent, so the simulation and drift runs were not independently re-runnable; their code path is consistent with the predicates. | **Live result mostly TRUE; count wrong** (D1); simulation unverified (D5) |
| 11 | Row-10 file: three `'11 live'` occurrences L75×2, L98×1; L17 eight-file membership names AGENTS/GEMINI; L75/L98 already call "11 live" stale; script's exact expected output (`:275–311`) | Ran asserted check over `plans/review-phase-plan-r4-staleness-20261212.md`: counts `[(75,2),(98,1)]`; line 17 contains `**8** .md files`, AGENTS, GEMINI; line 75 contains `**8** .md files`; line 98 contains "root now 8 `.md` files"; all four assertions True. `AGENTS.md`/`GEMINI.md` absent live. File still at pre-move path (not archived). | **TRUE** (target writes `.md` without backticks in one quote; cosmetic) |
| 12 | §6.1 C4's wider contract allows any kept-live stale doc, never README.md, never archived; dependencies C1,C2,C3; prep covers two rows (`:329–337`) | Live execution plan L169–171 contains the same scope (with the D5 addendum wording) and "never README.md / never archived files", dependencies C1,C2,C3; target `:333–336` quote matches the `64fae9b` wording. | **TRUE** (D3 drift noted) |
| 13 | §6.2 stale-claims-recheck has 16 ACTIVE entries besides D5, listed/assigned/deferred (`:339–358`) | Live recheck has 17 lines matching `^### .*ACTIVE`: items 1,2,3,4(D5),5,6,7,8,9,11,12,14,15,16,17,18,19 — exactly the target's 16 besides D5. Dispositions are proposal-level and explicit. | **TRUE** |
| 14 | §6.3 checks: validator FAIL exit 1 pre-change; duplicate narrative git-grep informational; strict link gate `exit 2, OK=132 WARN=0 FAIL=86` (85 `.cao-tasks` + typo), red today, owned by `phase6-link-fix-plan-s23.md` and C6 (`:360–366`) | Historical 132/86 corroborated by `plans/phase6-c1-prep-s23.md:21` (306 files, 218 links, OK=132 WARN=0 FAIL=86 exit 2), `phase6-c1-execution-checklist-s24.md:109`, and others. Live strict run at 15:10Z: exit **2**, stderr 0, **3,161 md files, 890 links, OK=531 WARN=0 FAIL=359**; `plans/phase6-link-fix-plan-s23.md` exists. Duplicate-narrative command exits 0 with 212 lines (README 1, backlog 22, decisions 27, phase-plan 25, status 137); no duplicate-verbatim-block conclusion tested. | **Historical TRUE; live stale** (D4); duplicate claim informational |
| 15 | §7 manifest: executable change list is 5 rows; no file in table edited by prep; nothing under docs/releases/phase0, README, plans/archive touched by C4 (`:368–379`) | All five manifest paths exist (`plans/phase-plan.md`, reviewed row-10 file, `plans/stale-claims-recheck.md`, `plans/phase6-execution-plan.md`); files unaffected by this read-only check. Scope exclusion matches execution plan C4. | **Consistent / TRUE** |
| 16 | §8 pre-exec re-grep expects `READY` at L55, `D5` word lines {55,63,75,86}, recheck title, lexists four paths all false; no unexpected edits (`:381–392`) | Verified: READY count 1 at L55; word lines exactly {55,63,75,86}; recheck title exists at L76; root duplicates and `.cao-tasks/20261205-phase0-resume` all `lexists=False`; tracked tree only pre-existing ` M status.md`. | **TRUE** |
| 17 | §10 grounding: execution plan rows 9–10 / check 2 / C4-C5; ops-docs L101/L126; phase-plan L55/L57/L63/L75/L86; recheck §4 L76–86; row-10 file L17/L75/L98; decisions D-006 L44/D-010 L64; status.md:159; review both rounds (`:403–410`) | All named files/lines verified live (see rows above); `plans/stale-claims-recheck.md` §4 spans L76–86; `plans/review-phase-plan-r4-staleness-20261212.md` L17/L75/L98 match; `decisions.md` D-006 L44, D-010 L64; `status.md:159`; both review files exist. | **TRUE** |

---

## 3. Defects and observations

- **D1 — self-test P4 count is off by one (`:257`).** The validator has exactly 11 P4 checks
  (`one addendum block`, 9 required tokens, 1 date regex) and the live run produces **P4 ×11**, P6
  ×1, P8 ×3 = 15 FAIL (11 PASS, 26 total), exit 1. The target reports "P4 ×12, P6, P8 ×3", which
  would make 16 failures and contradict its own 26-check all-pass total (`:258`). The target's
  summary of the result should read P4 ×11. (The review fix repeats only "P4/P6/P8" without a
  count, so the approval did not encode the wrong number.)
- **D2 — ops-docs L101 is misattributed to §4 (`:20`).** `plans/phase6-ops-docs.md` L101 is
  `### 3.2 Document lifecycle rules` (heading L98), rule 2 ("Historical docs are never
  rewritten"); §4 begins at L113. L126 is §4.2 item 6 (live drift findings), correctly cited for
  the addendum finding. §1.1 `:36–37` quotes L101/L126 correctly, so the defect is confined to the
  summary wording at `:20` ("§4's principles").
- **D3 — live execution-plan drift since `64fae9b`.** Target `:35` quotes the C4 file set as
  "`plans/phase-plan.md` (**D5 row only**)", exact at the referenced commit `64fae9b`. Live L169
  now reads "`plans/phase-plan.md` (**via supersession addendum for D5 row**)" (changed in
  `dfdef82`). Row 9 (L88), check 2 (L137) and row 10's owner `C4/C3` (L89) are still the old text
  target proposes to amend; only the C4 file-set line was updated. This is live drift, not a
  factual error at capture time, but anyone using the target as the current execution contract
  must read the live plan.
- **D4 — "today" link-gate numbers are stale (`:26`, `:364–366`).** The `FAIL=86` figure was
  correct for the 2026-12-12/13 baseline (corroborated by `phase6-c1-prep-s23.md:21` and later
  C1/C2/C3 docs); live at 15:10Z is exit 2, `Scanned 3161 Markdown files, 890 relative link(s).`
  `OK=531  WARN=0  FAIL=359` (stderr 0). The target itself flags the gate as red and not C4's;
  its direction ("no green claim") remains right.
- **D5 — §3.1 simulation and drift evidence cannot be re-run from disk.** The cited scratch
  `/tmp/opencode/c4sim` is absent at capture. The live-tree self-test was independently
  reproduced (including the count defect D1); the simulated 26-PASS and two drift-injection
  outcomes are consistent with the code's predicates but were not independently re-executed.
- **Minor/cosmetic observations.** `:4` says "review fix file missing" (the target's own new
  review file did not exist when the prep was written; `review-phase6-c4-prep-fix-s23.md` now
  exists and APPROVES). `:288` quotes "root now 8 .md files" while the source has
  "root now 8 `.md` files" (backticks only). "L75 already states Root now holds **8** .md files"
  is true of the row-10 review file, not of `phase-plan.md` (the section context is clear).

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T15:06–15:10Z and against Git blobs including the
  historical `64fae9b` plan. No C4 edit was applied; no file other than
  `plans/work-p6-c4-prep-check-c-s26.md` was created or modified in the workspace. The validator
  was run from stdin/extracted copy only for its read-only output; the temporary capture file
  lives under `/home/node/tmp/opencode`, outside the repo.
- The simulation and drift-injection artifacts are not present on disk, so those specific
  self-test rows are noted as unverified; the live-tree run and the code-level predicate count
  were reproduced.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched here).

# P5-C10-APPROVAL-STATUS-CHECK-S26 — verify `work-p5-c10-approval-status-s26.md` live

**Task:** verify, live and read-only, the factual claims in `plans/work-p5-c10-approval-status-s26.md`
(227 lines, written 14:17Z; capture 14:24–14:34Z) about criterion 10's approval status and review
census.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, decision, review,
fixture or INDEX file was edited; no Git-mutating command; no network, test, build or benchmark;
the recorded grep was not re-run as a benchmark.
**Capture:** 2026-12-17T14:38:07Z (UTC, session 26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the core approval facts reproduce, but the report contains three substantive defects and
three lower-severity ones.** The criterion text, evidence-file identity, the s23 path/execution
approval, the two later APPROVED restatements, the stale INDEX rows and every "still open" item I
checked are confirmed. Defects: **D1** §6 says only `work-p5-c10-lastline-s26.md` among the eleven
s26 C10 documents has a review, contradicting its own census row #10
(`review-work-p5-c10-c15-verify-s26.md` reviews `work-p5-c10-c15-verify-s26.md`); **D2** the §4
"complete" census omits `review-work-p5-greps-s26.md` (13:35:40Z, CHANGES_REQUESTED, explicitly a
C9/C10/C11 grep re-run), so the tally 3 APPROVED / 9 CR / 12 rows is really 3 APPROVED / 10 CR / 13
rows; **D3** §3 names `work-p5-c10-files-s26.md` as a source of the file's size/SHA "tracked,
unmodified" identity, but that report contains neither (and the map, `work-p5-evidence-map-s26.md`
`:99–101`, does record 447 B + the full SHA and has a CR review confirming sizes/hashes reproduce).
Live drift after the claims capture: a new C10-scoped **APPROVED** review exists at 14:36:41Z, so the
"newest C10-scoped verdict is CHANGES_REQUESTED" statement no longer holds live.

---

## 1. Evidence-file identity — all true

| Claim (§0 table / §2) | Live | Verdict |
|---|---|:---:|
| `phase5-results/c10-no-pymc-grep.txt`, 447 B, 9 lines | `wc -c` 447, `wc -l` 9, all nine lines LF-terminated | ✅ |
| SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | identical | ✅ |
| tracked, blob `d86eb47` | `git rev-parse HEAD:<path>` = `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`; `git ls-files --error-unmatch` succeeds | ✅ |
| committed at `dfdef82` (2026-12-17 08:28:07Z) | `git log -1` gives `dfdef82 2026-12-17T08:28:07+00:00 wip(s24): …` | ✅ |
| mtime `2026-12-16 18:45:20Z` | `stat` mtime `2026-12-16 18:45:20.384127561Z` | ✅ |
| line 1 command+cwd, line 3 grep 3.8/bash 5.2.15, line 4 Debian 12, line 5 UTC 18:45:09Z, line 7 exit 0, line 9 empty output | exact via `cat -A` | ✅ |
| "all four leading fields the plan requires are present" | `plans/phase5-ci-evidence-plan.md:73–75` requires exact command, tool version, host OS, UTC — all present (actual labels are `Exact command (run from …)` and `Tool version:` singular, which §2 discloses) | ✅ |

## 2. Criterion, plan and INDEX citations — all true

| Claim | Live | Verdict |
|---|---|:---:|
| Criterion text at `exit :14`, inverted `_PyMC` grep over the three operands, `DSP` filter, exits 0, Local-only | `plans/phase5-exit-criteria.md:14` verbatim | ✅ |
| Plan row `plan :33` ("same as 9", Local-only, `c10-no-pymc-grep.txt`); naming summary `plan :63`; not CI-provable aside `plan :32–33` | all exact | ✅ |
| S3 header requirement `plan :73–75` (command, tool version, host OS, UTC) | exact | ✅ |
| INDEX `:20` says "PRESENT, INCOMPLETE HEADER", "Untracked", missing tool/host/UTC | exact | ✅ |
| INDEX `:41`, `:51`, `:67`, `:80` all repeat the incomplete-header/untracked state | exact at all five lines | ✅ |
| Those rows are stale: file is tracked, has tool/host/UTC | confirmed (§1) | ✅ |

## 3. Approval claims — the load-bearing facts are true; one source citation is wrong

| Claim | Live | Verdict |
|---|---|:---:|
| `review-p5-c9101115-audit-s23.md` — APPROVED at `:3` (mtime 04:00:57), 35 lines | exact | ✅ |
| Scope `:5–8` names all four evidence files and the work report; "All commands re-run read-only" | exact | ✅ |
| C10 finding "same header quality; … re-runs to exit 0 with empty output" cited `:16–20` | the C10 bullet is at **`:18–19`**; `:16–17` are c9 material | ⚠ low (D4) |
| INDEX complaints "resolved by the 2026-12-16T18:45 rebuilds" at `:27–29` | exact | ✅ |
| Closes with "No gaps found" at `:31` | "No gaps found." is at **`:32`**; `:31` is blank | ⚠ low (D4) |
| `review-p5-c10-c11-c15-verify-fix-s24.md` — APPROVED `:3` (07:44:44); "C10 and C15 PASS" `:15`; raw exit 1 → negated exit 0 `:19`; s23 blanket overstatement for C11 `:34` | all exact | ✅ |
| `review-work-p5-c9-c10-c15-status-fix-s24.md` — APPROVED `:3` (09:53:59); "Scoped live input and evidence bytes match `a10cb34`. C9 and C10 inverted commands exit 0" `:10` | exact | ✅ |
| "Nothing withdraws the evidence approval" | no later review reverses s23; the later CRs target status/recheck prose (verified for #2, #4, #5, #10) | ✅ |
| `review-work-p5-c10-files-s26.md` does not exist (unlike `review-work-p5-c8-files-s26.md`, which does) | absent; C8 equivalent present | ✅ |
| Identity gap: size/SHA statements come from `work-p5-c10-header-check-s26.md` §6 (`:22–23`, `:97–98`, "tracked, unmodified"), `work-p5-c10-files-s26.md` (13:02:46) and `work-p5-c10-evidence-size-s26.md` (13:45:23, `:18,31–32,45`) — all unreviewed | header-check and evidence-size: ✅ exact and unreviewed. **`work-p5-c10-files-s26.md`: no 447 B/C10 SHA/tracked statement** (it lists `PARITY.md`, test files, `byte_parity.rs`, `decisions.md`). Also `work-p5-evidence-map-s26.md:99–101` records 447 B + the full SHA; its review (`review-work-p5-evidence-map-s26.md`, 14:21:05, CR) says "All primary evidence sizes and SHA-256 values in the map reproduce." | ❌ (D3) |

The conclusion "**no APPROVED review** binds C10 by size/hash" still holds: the map review is
CHANGES_REQUESTED, and no approved review states C10's digest.

## 4. Review census — one C10-scoped review is missing

The §4 table reproduces row-for-row for all twelve listed reviews (verdict text on line 3 and file
mtime match exactly, targets all exist):

| # | Review (mtime) | Verdict | Live |
|---:|---|---|:---:|
| 1 | `review-p5-c9101115-audit-s23.md` (04:00:57) | APPROVED | ✅ |
| 2 | `review-p5-c10-c11-c15-verify-s23.md` (04:11:50) | CHANGES_REQUESTED | ✅ |
| 3 | `review-p5-c10-c11-c15-verify-fix-s24.md` (07:44:44) | APPROVED | ✅ |
| 4 | `review-p5-c10-c11-status-recheck-s24.md` (08:26:54) | CHANGES_REQUESTED | ✅ |
| 5 | `review-p5-c10-c11-status-recheck-fix-s24.md` (09:06:42) | CHANGES_REQUESTED | ✅ |
| 6 | `review-work-p5-c9-c10-c15-status-s24.md` (09:45:45) | CHANGES_REQUESTED | ✅ |
| 7 | `review-work-p5-c9-c10-c15-status-fix-s24.md` (09:53:59) | APPROVED | ✅ |
| 8 | `review-work-p5-c10-c15-status-s25.md` (12:54:59) | CHANGES_REQUESTED | ✅ |
| 9 | `review-work-p5-c9-c10-c11-c15-recheck-s25.md` (13:09:18) | CHANGES_REQUESTED | ✅ |
| 10 | `review-work-p5-c10-c15-verify-s26.md` (13:53:17) | CHANGES_REQUESTED | ✅ |
| 11 | `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` (14:06:43) | CHANGES_REQUESTED | ✅ |
| 12 | `review-work-p5-c10-lastline-s26.md` (14:14:46) | CHANGES_REQUESTED | ✅ |

**Missing row:** `plans/review-work-p5-greps-s26.md` — mtime **13:35:40Z**, line 3
"**Verdict: CHANGES_REQUESTED**", title "Review — P5 C9/C10/C11 grep re-run (session 26)". It
independently re-ran the three greps and includes a C10-specific required correction. It sits between
#9 and #10 in time and is the same combined-criterion scope as #9, #10 and #11, so excluding it is
inconsistent with the report's own inclusion rule. Consequence: the census should be **13 rows,
3 APPROVED / 10 CHANGES_REQUESTED**, not 12 rows / 3 / 9. (The "newest verdict #12" and "newest
APPROVED #7" statements are unaffected by this row at the report's capture.)

## 5. §6 boundary list — eleven documents exist, but the review-status sentence is false

All eleven s26 documents exist with the stated minute-level mtimes (13:45, 13:02, 14:07, 13:47,
14:12, 13:20, 13:25, 13:30, 13:43, 13:06, 14:00) — ✅.

**But the sentence "Only `work-p5-c10-lastline-s26.md` has a review (#12, CHANGES_REQUESTED). The
other ten are unreviewed" is false:** `work-p5-c10-c15-verify-s26.md` is in that same list of eleven
and is reviewed by `review-work-p5-c10-c15-verify-s26.md` (the report's own census row #10,
CHANGES_REQUESTED, 13:53:17Z). A review-body search confirms this is the only other reviewed member
of the eleven; the remaining nine are genuinely unreviewed. (D1.)

## 6. Open items and dates — true

| Claim | Live | Verdict |
|---|---|:---:|
| Last-line report `work-p5-c10-lastline-s26.md` 13:20Z; verify 13:25Z; verify-fix 13:30Z; the two fixes unreviewed | mtimes 13:20:32 / 13:25:45 / 13:30:52; no review references either fix | ✅ |
| `work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` 14:10:24Z has no review | mtime 14:10:24; no review references it | ✅ |
| Recheck line CR at both s25 generations (13:09:18 and 14:06:43) | both CHANGES_REQUESTED | ✅ |
| `work-p5-c10-c15-verify-s26.md` 13:06:57Z; its fix 14:00:48Z unreviewed | mtimes exact; fix unreviewed | ✅ |
| `work-p5-c9-c10-c11-grep-s26.md` 13:43:54Z says "All three grep checks returned an exit code of 1, which is the expected result…" | exact at its `:34` | ✅ |
| INDEX rows stale; `path :86` records that; `map :51` records APPROVED/bound on `review-p5-c9101115-audit-s23.md:3` | `map :51` and `path :86` exact | ✅ |
| #12's three corrections (header, pipeline exit, dates/labels) and its "Verified" paragraph | all three sections and the verified statement present in `review-work-p5-c10-lastline-s26.md:7–13` | ✅ |
| "the untracked plan/review set is ~480 files and grows continuously" | live: **594** untracked plan entries / 595 untracked overall (14:38Z); it was already 554 at ~14:30 in this session | ⚠ low (D6), count is soft/volatile |

## 7. Live drift since the claims capture

- **New C10-scoped APPROVED review.** `plans/review-work-p5-c91011-exits-s26.md` (mtime
  **14:36:41Z**, "Review — P5 C9/C10/C11 exit-marker verification", "**Verdict: APPROVED**", no
  required changes) postdates the claims capture (14:24–14:34Z). It re-ran the C9/C10/C11 commands
  read-only, all exit 0, and accepted the report's inverted-grep interpretation. So at 14:38Z the
  **newest C10-scoped verdict is APPROVED**, and the newest APPROVED is no longer #7 (09:53:59Z).
  This does not falsify the report's capture-time statements, but the bottom-line "newest verdict is
  CHANGES_REQUESTED" and "newest APPROVED #7" no longer describe the live tree.
- Untracked-file counts continue to grow (see D6).
- No C10-scoped review newer than 14:36:41Z exists at 14:38Z.

## 8. Result

| Question | Answer |
|---|---|
| Criterion text / plan row / S3 header requirement | ✅ |
| Evidence identity (447 B, 9 lines, sha `311b2b00…a7a4c`, tracked blob `d86eb47`, `dfdef82`, mtime) | ✅ |
| s23 APPROVED binding at `:3` (04:00:57Z), names file `:5`, re-runs C10 | ✅ |
| Two later APPROVED restatements | ✅ |
| Census 12 listed rows and their verdicts/times | ✅ row-for-row |
| Census completeness (13th C10-scoped review `review-work-p5-greps-s26.md`, 13:35:40Z, CR) | ❌ omitted (D2) |
| §6 "only lastline has a review; other ten unreviewed" | ❌ `work-p5-c10-c15-verify-s26.md` is reviewed (#10) (D1) |
| §3 size/hash source list ("only … unreviewed s26 reports"; files report as source) | ❌ wrong source; map also records the digest under CR review (D3) |
| s23 line citations `:16–20` and `:31` | ⚠ should be `:18–19` and `:32` (D4) |
| Open items / dates / INDEX staleness / #12 corrections | ✅ |
| "newest C10-scoped verdict is CHANGES_REQUESTED", "newest APPROVED #7" | ❌ live now APPROVED at 14:36:41Z (post-capture drift) (D5) |
| "~480 untracked plan/review files" | ⚠ live 594; soft/volatile (D6) |

**Defects:** D1 (medium) §6 review-status sentence contradicts census row #10.
D2 (medium) census omits `review-work-p5-greps-s26.md`, so tally should be 13 rows / 3 APPROVED /
10 CR. D3 (medium) §3 misattributes the size/SHA identity to `work-p5-c10-files-s26.md` (which
contains no such statement) and understates the sources: `work-p5-evidence-map-s26.md:99–101`
records 447 B + the full SHA and its CR review confirms sizes/hashes reproduce (no APPROVED review
still binds the digest). D4 (low) s23 citations `:16–20` → `:18–19` and `:31` → `:32`.
D5 (drift) post-capture APPROVED review at 14:36:41Z changes the live "newest verdict/APPROVED"
answers. D6 (low) untracked-set count understated.

Read-only respected: only this report was written; no file edited, no Git mutation, no network,
test, build or benchmark.

---

*Read-only verification at HEAD `e1b9066`; review and untracked counts move between captures.*
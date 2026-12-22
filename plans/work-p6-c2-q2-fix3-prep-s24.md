# WORK — P6 C2 Q2 fix3 review prep (session 24)

**Task:** list the facts and RC closures a reviewer must verify read-only, from `plans/review-phase6-c2-q2-memdio-issues-options-fix2-s24.md` (CHANGES_REQUESTED) and `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md`.
**Mode:** READ-ONLY. No document edited; no Git-mutating command run.
**Date:** 2026-12-17T09:54Z · **Branch:** `phase5-parity` @ `6a8e587` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. RC closure a reviewer must verify

| RC | Required in fix3 | Reviewer verifies |
|---|---|---|
| 1 (not decided) | A is only **recommended**; Q2 OPEN; decision/recording gate and outside-C2 ownership retained | §5 labels A "Recommended", not "Selected"/"Decision"; §5.2 quotes the open-user-decision sources; §5.4 withdraws fix2's labels; no text implies supervisor acceptance authorizes a keep/move |
| 2 (invalid link command) | Invalid pipeline reproduced with rc 2 and cause; valid checks with exit semantics; scope stated | §3.1 shows BRE `\(` unmatched group → rc 2; §3.2 valid `-F`/`-E` greps with rc; §3.3 parser with positive control; §3.4 lists uncovered scope and makes no universal claim |
| 3 (live counts) | 37 kept historical; fresh time-stamped counts; static values not called current | §1 table has capture times per row; 37 explicitly historical; drift explained |

## 2. Independently rechecked now (09:54Z, HEAD `6a8e587`)

| Fact | fix3 value | Now | Verdict |
|---|---|---|---|
| `memdio-issues.md` | 376 B, tracked, clean at HEAD | 376 B, sha256 `dacc93c8…` | reproduces |
| working-tree matches | 38 lines / 15 files (08:20Z) | **1002 lines / 233 files** | **heavily drifted** — do not treat 38/15 as current |
| index / HEAD matches | 33 / 14 (08:22Z) | 1002 / (same as working tree, no diff) | drifted |
| self-match | 0 | 0 | reproduces |
| inbound Markdown links (parser) | 0 in both scopes, exit 0 | **0** inbound targets (tracked 2227 md, working tree 2240 md) | reproduces |
| reference-style / href greps | none | 0 and 2 (the 2 are quoted command text inside docs, not real hrefs) | reproduces in substance |
| Q2 remains user decision | `phase6-c2-disposition-analysis-fix3-s24.md:519` | line 519 says "It recommends; Q1/Q2/Q5 remain user decisions" | reproduces |

## 3. Why the count drift is not a defect of fix3 but must be noted

At 09:54Z `git grep memdio-issues` returns 1002 lines in 233 files. Most are the preserved snapshot trees under `phase5-results/` (508 lines; each copied `plans/` tree repeats the matches) plus 486 lines in live `plans/` (94 files) and 8 in `status.md`. Excluding `phase5-results` gives 494 lines / 95 files. The fix3 figure 38/15 was correct only at its capture time; the file is append-only-referenced and every report naming it adds lines. A reviewer should confirm fix3 never claims the number is current, and should quote any count with time and scope.

## 4. Facts the reviewer must check independently

1. The invalid pipeline's rc 2 is caused by BRE `\(` (not by "no matches").
2. The four valid grep commands return the stated rc (0 = match, 1 = none, 2 = error) and the file scope is tracked `*.md` only.
3. The parser strips fenced/inline code and covers inline, reference, `href` and wiki targets; the positive control (`decisions.md`) returns 1.
4. The working-tree parser scope excludes `.git`, `node_modules` and dot-dirs (so `.cao-tasks/` is unscanned) and includes untracked drafts.
5. `check_relative_links.py` checks outbound links only and is not an inbound substitute.
6. The CRC item is still open in the log (no closure recorded) and the log's single entry is the only content of the 376-byte file.
7. §5.2 cites `plans/phase6-execution-plan.md` §5 item 2 and `plans/phase6-chunk-precheck.md:30` for the C2 gate; both should still say Q2 is open.
8. The 20 active prose mentions in 5 planning files (option B cost, §2 at 08:21Z) are a capture-time count to reproduce, not a decision. Re-running today returns far more matches (209 lines in `plans/*.md` excluding the Q2 analysis files and snapshot trees; 486 total in live `plans/`), because the report itself and later reports keep naming the file. The class split (active / status log / historical) is the durable claim; the numbers are not.

## 5. Assessment

Fix3 appears to close RC1–RC3 at the specification level. The main residual risk is numeric currency: every count in §1 is a capture, and the live count has moved from 38/15 to 1002/233 since. The recommendation and the open gate are unaffected.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c2-q2-fix3-prep-s24.md` | This prep (new) |
| `plans/review-phase6-c2-q2-memdio-issues-options-fix2-s24.md`, `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md`, `plans/phase6-c2-disposition-analysis-fix3-s24.md`, `plans/phase6-execution-plan.md`, `plans/phase6-chunk-precheck.md`, `memdio-issues.md` | Read only |

Read-only. No edit of checked documents, no Git mutation.

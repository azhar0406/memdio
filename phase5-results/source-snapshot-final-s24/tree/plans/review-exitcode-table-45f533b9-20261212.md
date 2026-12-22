# Review — developer 45f533b9 exit-code table verification

- **Date:** 2026-12-12 · **Reviewer:** Reviewer Agent (independent)
- **Work reviewed:** `.cao-tasks/20261212-phase4/runner-exitcode-table.md` (134 lines, no source edits — confirmed, runner/runbook unchanged at HEAD 489f517).
- **Method:** re-derived every explicit `exit` in `memdio-rs/bench/mac_repeat_runner.sh` and
  `plans/phase4-runbook-mac.md` by regex over the actual files; spot-checked cited helper lines.

## Verdict: CHANGES_REQUESTED

The core analysis is correct, but several line-number citations — the deliverable's stated
purpose ("build a table line-number -> code") — are wrong, and one informational note (M4)
misreads correct protocol wording as a typo.

## What is verified correct

- **Section A.1 table: all 15 rows exact.** Every explicit exit in the runner body is at the
  cited line with the cited code: 92 (die→1), 93 (usage→0), 188 (`exit "$rc"` trap passthrough,
  0→1 bump only on CLEANUP_FAIL per :183-185), 289/294/298/300/318/319/323/324/326/352 (all
  literal `exit 2`, integrity), 436 (dry-run `exit 0`), 452 (`exit "$RC"`, harness passthrough).
  No exit statement was missed; completeness confirmed by independent grep.
- **Section B.1 table: all 6 rows exact.** Runbook literal exits at 118, 194, 202, 253, 459,
  462 are all `exit 1` as claimed; no others exist.
- **M1 confirmed:** same integrity failure class → `exit 2` in runner (:298, :326) vs `exit 1`
  in runbook (:202, :253). Real cross-document divergence; impact assessment (runbook snippets
  are manual/local, runner is authoritative) is fair.
- **M2 confirmed:** runbook :89 documents `mac_ssh.py` TIMEOUT → exit 124; verified in
  `.cao-tasks/20261205-phase0-resume/mac_ssh.py:42` (`timeout { puts "TIMEOUT"; exit 124 }`).
  Correctly classified as out-of-domain for the runner's table, not a contradiction.
- **M3 confirmed** as informational: trap behavior at :168-190 matches the description.
- Header quote (L50-51) and runbook doc-table quote (L59-60) are verbatim-accurate.

## Required changes

### R1. Section A.2 caller line numbers are wrong (deliverable §A.2, its lines 50-52)
- "`--rev needs a value` (L104)" — **actual L195**. L104 is `die "invalid REPO_URL: contains
  dollar sign"` (a different caller).
- "push failures (L167–168)" — **actual L163-164**. L167 is blank; L168 is `cleanup() {`.
- "timeout (L382)" — **actual L383**. L382 is `esac`.
- GONE_NO_RC (L380) and unexpected poll response (L381) are correct.
Fix all three citations. Optionally list the remaining die callers (URL validation :98-117,
arg parsing :195-202, workload/rounds :208-210, auth gate :214, rev :218, pin checks
:228/:232/:235, wheel checks :252-271, pull hash :413/:419) or state the list is illustrative —
as written it reads exhaustive but covers 5 of 41 call sites.

### R2. M4 mischaracterizes correct wording as an apparent typo (deliverable lines 121-124)
Runbook :59 "`3` some invalid but ≥5" means "some rounds invalid but ≥5 valid", which exactly
matches `run_repeats.py:841-854` (`EXIT_PARTIAL` when valid ≥ MIN_ROUNDS=5) and the harness
docstring :35. It is not ambiguous once the protocol floor (§4.2, runbook :55 "Round floor 5
valid") is read, and calling it "reads like a typo" is inaccurate. Either drop M4 or reword to
"suggest expanding to '≥5 valid rounds' for clarity" without the typo claim.

## Non-blocking notes
- N1: B.2 cites ":519" for codes 0/3/4/5, but :519 mentions only 0 (round) and 4/5 (harness);
  3 appears at :59 and :357. Tighten the citation.
- N2: The runner header itself omits harness-code 0 passthrough (:447) and possible ssh
  transport 255 — already logged as N1 in `plans/review-phase4-mac-runner-r2b-20261212.md`;
  the developer's "fully consistent" verdict for the body is still fair since every literal
  exit maps to a documented class.

## Summary
Analysis and both real findings (M1, M2) stand; the deliverable must fix the three wrong
caller line numbers (R1) and the M4 typo claim (R2) before it can be used as the authoritative
line-number map it promises.

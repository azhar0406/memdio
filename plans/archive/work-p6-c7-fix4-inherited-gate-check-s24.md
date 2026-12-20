# WORK — P6 C7 fix4 inherited gate check (session 24)

**Task:** verify the inherited-gate supersession, Phase 5 prerequisite status and provenance/closure-map claims of `plans/phase6-c7-deferred-plan-fix4-s24.md` against live `status.md`/`decisions.md` and `plans/review-phase6-c7-deferred-plan-fix3-s24.md`, and list drift.
**Mode:** READ-ONLY. No source edit, Git mutation or benchmark.
**Date:** 2026-12-17T10:06Z · **Branch:** `phase5-parity` @ `e2e7ea6` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Verdict

**Substantially verified; 3 drifts, all time-scoped or minor.** The provenance chain, Phase 5 ≠ C5, the MSRV-stale r5 checklist, E6 acceptance under D-007, and r5 L259 all reproduce. Drifts: the Phase 5 CI snapshot is now out of date (runs were queued, now more exist), the r5 checklist is not only MSRV-stale, and the fix3 review's commit/file facts.

## 2. Provenance / closure map (§0)

| Claim | Check | Result |
|---|---|---|
| #1 `review-…-deferred-plan-s24.md` CHANGES_REQUESTED (4 RCs), 4,270 B | `stat` 4270; verdict line CHANGES_REQUESTED | **confirmed** |
| #2 `review-…-fix-s24.md` APPROVED | verdict line APPROVED | **confirmed** |
| #3 fix2 review revision A at `2ec4c70`, content = 2 RCs | commit exists and is an ancestor of HEAD; `git show 2ec4c70:…fix2…` sha `d2dcba27…` ≠ current `0bf1df1e…` | **confirmed** |
| #4 revision B current, 2,865 B, 3 RCs, committed `fba1087` | `stat` 2865; `fba1087` exists and is an ancestor; file clean at HEAD; last commit touching it is `fba1087` | **confirmed** |
| #5 fix3 review committed `247412e` 09:33:19Z | `git log -1 247412e -- …fix3…` = `247412e 2026-12-17 09:33:19 +0000` | **confirmed** |

The claim that #2 is APPROVED and does not clear #3–#5 also holds: the verdicts differ per file.

## 3. Phase 5 prerequisite (§1)

| Claim | Check | Result |
|---|---|---|
| Phase 5 is the parity-hardening phase, not C5 | `plans/phase-plan-r5.md` L230–250 = Phase 5; C5 is the audit-trail scribe in `phase6-execution-plan.md` | **confirmed** |
| r5 L259 "Phase 1 … declined … **and** Phase 5 complete" | exact text at L259 | **confirmed** |
| r5 L245 still says MSRV 1.79.0 | L245 exact | **confirmed** |
| Approved pin is 1.85.0 by vote `v1797491336` = A | `decisions.md:190` vote block, Decision A; exception record at `:205` | **confirmed** |
| parity.yml on phase5-parity: 10 runs, 0 successful, 9 queued, 1 failed (09:35:53Z) | snapshot at 09:53Z showed 9 queued runs listed at the same SHAs plus one failure `8a16bade` in the note | **drift (time-scoped)**: 9 queued runs existed at capture; since then 16 jobs FAILED in the queue's earlier parity attempt and HEAD advanced. The counts are a capture and must be re-queried; "no green run" is consistent with every later observation |
| Criterion 13 BLOCKED, criterion 11 PARTIAL 3/8 | cited work documents exist | **not re-verified here** (documents, not live CI) |

Additional drift not named in fix4: r5's Phase 5 checklist contains more than the MSRV item (L245 is one of several boxes), and `status.md` records Phase 5 C12 green locally (line 898) without a CI matrix pass; this supports "not evidenced complete" but is not the same as a CI green.

## 4. Inherited gate supersession (§2–§3)

| Claim | Check | Result |
|---|---|---|
| E6 4/4 ACCEPTED under D-007 despite raw exit 1 / `gate.passed=false` | `decisions.md:50,60` (D-007 CLOSED/RATIFIED, two-level rule) and `phase-plan-r5.md:131,144` ("raw exit 1 preserved, 4/4 ACCEPTED") | **confirmed** |
| ops-docs' four-PASS requirement is stale | r5 L144 records the ratified FAIL-as-evidence path; no PASS relabel | **confirmed** in substance |
| "Unresolved / not counted met", not "inapplicable" | fix4 §2.4 | consistent; a wording choice, not a fact |
| No asserted mandatory new release; declined-release alternative preserved | r5 L259 has the declined-release branch | **confirmed** |

The 19 superseded locations in §2.1 were not each re-read; the supersession is a declaration in fix4 and its completeness is the reviewer's call, as fix4 itself says.

## 5. Drift list

1. **Phase 5 CI counts are stale and could not be re-queried** (fix4 §1.3, §1.5 captured 09:35:53Z): a fresh unauthenticated query at 10:07Z returned only a GitHub rate-limit message, so no current count exists here; re-query when the API allows. The structural claim (no green run, queued ≠ green) is unaffected.
2. **Phase 5 r5 checklist staleness is broader than MSRV**: fix4 cites L245 only; the checklist has several unchecked items.
3. **Status records local C12 green** (`status.md:898`) while CI matrix remains not green; fix4 does not mention this line, so "not evidenced complete" rests only on CI/criteria evidence.

No drift found in: the review verdict chain, the `2ec4c70`/`fba1087`/`247412e` references, the L259 clause, the 1.85.0 decision, or the D-007 E6 acceptance.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c7-fix4-inherited-gate-check-s24.md` | This check (new) |
| `plans/phase6-c7-deferred-plan-fix4-s24.md`, `plans/review-phase6-c7-deferred-plan-fix3-s24.md`, `plans/review-phase6-c7-deferred-plan-fix2-s24.md`, `plans/phase-plan-r5.md`, `status.md`, `decisions.md`, `plans/phase6-execution-plan.md` | Read only |

Read-only. No edit of checked documents, no Git mutation.

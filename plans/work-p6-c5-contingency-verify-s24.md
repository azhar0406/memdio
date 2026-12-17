# WORK — P6 C5 contingency live verify (session 24)

**Task:** verify the claims in `plans/work-p6-c5-contingency-final-note-s24.md` against live contracts and the approved C5 checklist fix3; list drift or unverified claims.
**Mode:** READ-ONLY. No move, edit of checked documents, cargo or Git mutation.
**Date:** 2026-12-17T08:57Z · **Branch:** `phase5-parity` @ `c53a224` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Verdict

**Mostly accurate, with drift and three stale/unverified claims.** The final note's blockers B2, B3, B4, B6, B7 and the "flat summary tracked" drift reproduce. Problems: (a) the note predates the APPROVED fix3 checklist (07:59) and does not cite it, so B1's "validators are prose" is now partly outdated at the wrapper/inventory level; (b) its B4 "904 files is the latest" is now stale; (c) "latest rerun" wording depends on a review-side count that no saved artifact contains.

## 2. Claim-by-claim verification

| Claim in the final note | Live check | Result |
|---|---|---|
| fix2 review is APPROVED, 14 lines | `wc -l` = 14; verdict line APPROVED | **Confirmed** |
| fix2 work doc 221 lines | `wc -l` = 221 | **Confirmed** |
| Flat summary PRESENT, 2,453 B | exists, 2,453 B, mtime 2026-12-16 18:21 | **Confirmed** |
| `plans/archive/phase0/` summary ABSENT | `ls` fails | **Confirmed** |
| `plans/reference-manifest.txt` ABSENT | `ls` fails | **Confirmed** |
| Flat summary TRACKED (drift vs fix2 "untracked") | `git ls-files --error-unmatch` exit 0; clean working tree; in HEAD tree since `dfdef82` | **Confirmed drift**, and it is the only file in `plans/archive/` |
| Rows 54/67 tracked | both exit 0 with literal space names | **Confirmed** |
| "Latest" strict figure 904 files / 436 links / OK=264 WARN=0 FAIL=172 exit 2 | review fix2 states 904; work fix2 §2.2 and `work-p6-link-baseline-recheck-s24.md:18-19` say 892; this session's runs: live2 2016/872/528/0/344, live3 2062/890/531/0/359 | **Stale**: 904 was one review-time run; current tree is 2062 files / FAIL=359 |
| 86 findings in root `plans/`, 86 mirrored in snapshot tree | consistent with the 86-per-location split in live2/live3 (three snapshot copies now) | **Partly stale**: three tree copies now, not one |
| Execution plan L91-92, L140, L175-176 name both paths | exact lines show rows 12-13 both paths, check 5 phase0-only, file set flat-only | **Confirmed** |
| `C4 → C5 → C6` DAG, C6 read-only | L181 and L191 confirm | **Confirmed** |
| Prep sequences C6 checker remediation before C5 | prep L694, L725 reference the C6 skip policy as a dependency of the link gate | **Confirmed** (line refs are not given in the note) |
| C2 contingent decisions unresolved | prep §5 has contingent table; no C2 decision recorded | **Confirmed** |
| memory decode CRC mismatch | occurred earlier this session too | **Confirmed (memory tool unreliable; not evidence)** |

## 3. Approved C5 checklist fix3 (cross-check)

`plans/phase6-c5-execution-checklist-fix3-s24.md` (337 lines, APPROVED by `review-phase6-c5-execution-checklist-fix3-s24.md`) is newer than the fix2 audit the final note is built from. What changed:

- **FIX 1:** the checker-output parser AttributeError is reproduced and corrected, and a fixture table covers clean, nonzero with real finding lines, missing/malformed JSON, identity mismatch, path collision and write failure (§1.1-§1.3).
- **FIX 2:** a two-layer inventory model assigns exactly one role per path with a disjoint, exact cover of `U0` and seven machine-checked fixtures (§2.1-§2.2).

Consequences for the final note:

- **B1 is partially superseded.** "V1-V7 are prose" still holds for the seven content validators (fix3 does not rewrite them; `grep V1|V7` finds nothing), but the §5 wrapper and the inventory partition now have executable, fixture-tested designs. B1 must be reworded, not kept as-is.
- **B2 is unchanged by fix3**: it explicitly keeps the flat-vs-phase0 decision pending (§0; §2.1 `R_SUMMARY` "the decision is pending").
- **B5/B6** get a stronger basis: fix3's per-path role assignment plus tracking checks remain required.
- **The final note cites no fix3 anywhere** (`grep` exit 1), so its "approved audit" framing is one revision behind.

## 4. Unverified claims

- "904 files is the latest" cannot be reproduced from any saved artifact; it is a quotation from the review. Treat it as historical.
- The final note's statement that the review's figure "adds 904" while the work doc says 892 is correct as a comparison of documents, but neither figure is a durable saved response here.
- The note's own mtime is 08:36; it was written before the fix3 review (08:24 file, but no citation of it exists), so it does not reflect the APPROVED fix3 checklist.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p6-c5-contingency-verify-s24.md` | This report (new) |
| `plans/work-p6-c5-contingency-final-note-s24.md`, `plans/phase6-c5-execution-checklist-fix3-s24.md`, `plans/review-phase6-c5-execution-checklist-fix3-s24.md`, `plans/work-phase6-c5-contingency-audit-fix2-s24.md`, `plans/review-phase6-c5-contingency-audit-fix2-s24.md`, `plans/phase6-execution-plan.md`, `plans/phase6-c5-prep-s23.md` | Read only |

Read-only. No edit of checked documents, no Git mutation.

# Review — P6 C4 addendum target FIX (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-c4-addendum-target-fix-s25.md` (SHA-256
`685d92b33782b4a6a713cbc865782a1581e5f64329b871988bf482deafde5e06`) read-only against
`plans/review-work-p6-c4-addendum-target-s25.md` and the live files at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`).

## Verified

- `plans/phase-plan.md` is 185 lines / 13,200 B with SHA-256
  `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`. The four whole-word `D5`
  lines are exactly L55, L63, L75, and L86; L64 and L87 contain only `MD5`. The FIX reproduces all
  four full lines correctly, resolving prior RC2.
- `plans/phase6-ops-docs.md` is 252 lines / 32,963 B with SHA-256
  `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`. L101 requires addenda or
  supersession banners rather than rewriting history, and L126 calls for a dated phase-plan
  supersession addendum. Both excerpts are correctly labelled as excerpts.
- The exact case-sensitive command `grep -n 'D5 supersession' plans/phase-plan.md` produces no
  output and exits 1. Recursive searches do find quoted occurrences elsewhere under `plans/`, and
  both cited example files contain the marker. The line-1 whole-file `SUPERSEDED` banner exists.
- The named S24 baseline records the same sizes and cited hash prefixes at the locations given in
  the FIX. This addresses the prior request to identify the baseline and comparison method.
- The conclusion no longer claims C4-wide compliance or authorization and expressly preserves the
  separate checklist blockers, resolving prior RC4.

## Required changes

1. **Narrow the marker finding to what the command proves**
   (`work-p6-c4-addendum-target-fix-s25.md:38-56,76`). The literal, case-sensitive grep establishes
   only that the exact string `D5 supersession` is absent from `plans/phase-plan.md`; it does not by
   itself establish the broader statements “No D5-specific supersession marker is present” or “no
   D5-specific marker is present.” Replace those statements with, for example: “The exact prescribed
   marker `D5 supersession` is absent (grep exit 1); this does not exclude differently worded
   supersession text. The separate whole-file banner at L1 remains present.” Carry the same narrowed
   wording into §5. If a broader absence claim is desired, document a separate full-target inspection
   method rather than inferring it from this one literal search.

2. **Make the capture and recursive counts reproducible and error-checked, or omit the exact totals**
   (`:5,47-54`). `2026-12-17T13:2xZ` is a placeholder, not a capture timestamp. In addition,
   `grep ... | wc -l` reports `wc`'s success and does not fail closed if recursive `grep` encounters
   a read error. Replace the placeholder with the actual UTC capture time (or an explicitly labelled
   approximate range), and capture/check grep's own status before accepting either count. Preserve
   the existing time-scope/self-growth caveat. Alternatively, remove the historical `67`/`29` totals
   and retain only the verified qualitative finding: zero exact-marker matches in the target and
   non-zero matches elsewhere under `plans/`.

No source, evidence, decision, plan-of-record, or Git state was modified; no test, build, or benchmark
was run. This review file is the only file written.

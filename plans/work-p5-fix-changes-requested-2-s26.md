# Fix 2 open CHANGES_REQUESTED items (docs only) — s26

## (A) C8 red L61–120 empty-line census
Review: `plans/review-work-p5-c8-red-l61-120-bo-s26.md` (L102 empty, census lists 7 not 8)
Target: `plans/work-p5-c8-red-l61-120-bo-s26.md`
- :95 -> "...**L100 is two trailing spaces**; L62/L68/L75/L77/L95/L102/L109/L117 are empty;" (L102 added)
- :118 -> "...the eight empty lines, the 17-/11-space `^^^^` marker indents (L67/L73)..." (seven -> eight)

Live check (phase5-results/c8-red-leg-scratch-venv.txt, the s24 file):
  empty lines in L61-120: 62 68 75 77 95 102 109 117  (8 total)
  L102 empty(len0=0)  ->  census now matches live; window has 8 empty lines.

## (B) C14 L221–275 census review path
Review: `plans/review-work-p5-c14-l221-275-bl-s26.md` (:237 bad census path)
Target: `plans/work-p5-c14-l221-275-bl-s26.md`
- :237 -> `| \`plans/review-work-p5-c14-fixture-census-s25.md:5\` | same SHA / \`overall: PASS\`; ...` (added `work-`)

Live check:
  plans/review-work-p5-c14-fixture-census-s25.md exists (2536 B); the old path
  plans/review-p5-c14-fixture-census-s25.md does not exist. Path now correct.

## Scope
Edited only the two target files. No source/tests/docs/evidence/build/network/git mutation.

# REVIEW — work-p5-index-refresh-fix-s25.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark. Checked against the prior review (`review-work-p5-index-refresh-s25.md`, CHANGES_REQUESTED) and the live tree.

## Required change from the prior review (resolved)

1. **Wrong commented output of the root-file command.** The fix replaces
   `git ls-files phase5-results | grep -v '/' | wc -l`
   with
   `git ls-files phase5-results | sed 's|^phase5-results/||' | grep -v '/' | wc -l`.
   I ran both live: the original prints **0**; the corrected form prints **37**, matching the asserted census. The explanation (every tracked path is prefixed `phase5-results/`, so the un-stripped `grep -v '/'` removes all; after stripping, only direct children survive and nested snapshot paths are still excluded) is correct. Cross-check: `find phase5-results -maxdepth 1 -type f | wc -l` = 37 and `git ls-files phase5-results | wc -l` = 2,310.

## Claims re-verified independently (all hold)

- The underlying census: 37 root files (all tracked), 8 root directories, 2,310 tracked paths.
- The review citations: `review-work-p5-index-refresh-s25.md:9–16` is the verified-facts block that records the census, and `:18–20` is the Required change section with this very command fix.
- The note correctly leaves the INDEX untouched and changes no other claim.

## Notes (not defects)

- The corrected command's trailing comment (`# 37 root files tracked`) is an assertion, not an executed output; it is nevertheless correct (verified: the command yields 37).
- The fix uses an anchored `sed 's|^phase5-results/||'` rather than the review's unanchored example; both yield 37, and the anchor is the more precise form.

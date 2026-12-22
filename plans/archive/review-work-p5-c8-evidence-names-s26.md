# Review — P5 C8 evidence names and sizes (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c8-evidence-names-s26.md` (SHA-256
`1e94776e213a61e0c680f4a494f5c62bc78ddc8eb2cc5b715ff0da2b21482831`) read-only against the two
live artifacts, criterion, CI evidence plan, Git state/history, and prior C8 reviews at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- The two top-level `phase5-results/c8*` names are exactly those listed. Live sizes/hashes/line counts
  match: native green **1,212 B / 11 lines / SHA-256 `49e12730…d057f`**, red leg
  **35,134 B / 634 lines / SHA-256 `c2c29cfb…69a46`**. Totals of **36,346 B** and **645 lines** are
  correct.
- Both files are tracked and clean, and `git log --diff-filter=A` identifies `dfdef82` as their adding
  commit. Their stated 03:35 and 03:45 UTC modification minutes match live `stat`.
- The quoted criterion and content summaries reproduce: native green records the stated command,
  **81 passed in 38.12s**, and exit 0; the red transcript records the full-file and single-test scratch
  commands, setup/isolation details, native-extension diagnostics, `red_full_rc=1`, and paired green
  control `green_rc=0`. The verdict-block patterns and UTC fields are present as reported.
- The report's scope is top-level primary evidence names, not all recursive snapshot copies; its
  “present in `phase5-results/`” table and two-file total are consistent with that scope.

## Required change

1. **Replace the categorical proof/pairing statement at `:41` and preserve final-acceptance scope.**
   The sentence “The pair is the criterion-8 proof” incorrectly presents these two C8-named files as
   the authoritative proof pair. `plans/phase5-ci-evidence-plan.md:31` names
   `c8-red-leg-scratch-venv.txt` and says it is **paired with C3**; `c8-native-green-run.txt` is
   additional successful-native evidence, not the plan's named C3 artifact. State the contents without
   redefining that pairing—for example, “the red artifact retains nonzero/native-absent observations,
   while the native-green artifact supplies additional successful-native evidence.” Also retain the
   final-acceptance hold recorded in `plans/review-p5-c8-ready-check-fix4-s24.md:20`: this
   name/size/content inventory verifies the artifacts but does not itself certify final C8 acceptance
   or remove the contemporaneous source/build/binary-provenance hold. No name, size, hash, line-count,
   or Git correction is needed.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.

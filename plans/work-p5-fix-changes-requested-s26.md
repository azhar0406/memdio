# Fix 2 open CHANGES_REQUESTED items (docs only) — s26

## (A) C2 whole-file ASCII claim
Target: `plans/work-p5-c2-l61-100-bo-s26.md`
- :21 -> "| Non-ASCII | **none** in L61–L100 (pure ASCII window); the **whole file** has one non-ASCII character, U+2014 EM DASH (`—`) on L1 |"
- :122 -> "newline-terminated. **The whole file** has exactly one non-ASCII character (U+2014 EM DASH on L1); **L61–L100** are pure ASCII and are quoted byte-exact"

Live check (phase5-results/c2-byte-parity-final-s24.txt):
  nonascii-lines=1 ; line ids=1 ; nonascii-in-L61-100=0
  U+2014 on L1 in `CRITERION 2 — RUST BYTE-PARITY TEST`.

## (B) C10 first-grep vs filtered-pipeline
Target: `plans/work-p5-c10-l1-9-bm-s26.md`
- :52 -> distinguishes first (unfiltered) grep exit 0 (two DSP-only PARITY.md matches) vs `grep -v DSP`/unnegated pipeline exit 1, so negated command exit 0.
- `:76-78` -> "first grep rc 0 (two DSP-only PARITY.md matches), grep -v DSP rc 1, unnegated pipeline rc 1, negated command exit 0..." (originally pre-edited `:74-75`)

Live check:
  first_grep_exit=0 ; matches=2 (DSP-only PARITY.md)
  grep_v_DSP_exit=1 ; unnegated_pipeline_exit=1 ; negated_command_exit=0

## Scope
Edited only the two target files. No source/tests/docs/evidence/build/network/git mutation.

# Review — P5 C8 snapshot diff Z (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c8-snapshot-diff-z-s26.md` (4,068 B / 58 lines; SHA-256
`8237c782973f99db013ff4175b81b149b4d607f437ca2e99dee7787448b66f06`) through an independent
repo-wide census, byte/hash comparison, and Git checks. The eight-file/two-content result is correct,
but the path inventory and several references need correction.

## Required changes

1. **Prefix every snapshot path in table rows `:22–27` (#3–8) with `phase5-results/`.** As written,
   paths such as `source-snapshot-final-s24/tree/...` and `source-snapshot-s24/tree/...` do not exist at
   the repository root. The actual files are under
   `phase5-results/source-snapshot-.../tree/phase5-results/`. Rows #1–2 already use the correct rooted
   form. Also describe the four locations at `:11–14` and `:50–52` as **one live location plus three
   snapshot copies**, not four “snapshot locations.”

2. **Supply the actual full native SHA-256 at `:31–32`.** The text labeled “full” is still abbreviated.
   Use `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`.

3. **Change native copy #8 to #7 at `:32`.** Native green-run copies are **#1, #3, #5, #7**; #8 is the
   earlier-s24 red-leg copy. The later conclusion at `:54` already has the correct native list.

4. **Correct the raw-status claim at `:43–46`.** `git status --porcelain` also lists untracked files,
   including this report, so it cannot show “only” the two tracked modifications. Scope the statement to
   `git status --porcelain --untracked-files=no`, or simply state that the eight evidence files remained
   tracked/clean and this task created only its report.

## Independently verified

Excluding `.git`, exactly eight `c8*.txt` files exist: four native-green and four red-leg copies at the
live and three actual snapshot paths. Every native file is **1,212 B / 11 lines**, with the full digest
above and blob `441bd6c8e1c0a8465263fd37996988de96f41b47`; every red file is **35,134 B / 634 lines**,
SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, blob
`5e45c44f2c664b5afca1fd8f844e19792a9e8a16`. All eight are tracked and clean, and each filename's four
copies are byte-identical. Thus the no-divergence conclusion is sound once the citations are fixed.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.

# P5-C4-VERIFY-FIX-AH-S26 - independent verification of `work-p5-c4-header-lines-fix-s26.md`

**Task:** independently re-measure the claims of `plans/work-p5-c4-header-lines-fix-s26.md` against the live C4 evidence files and record a verdict for each claim.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Routing

The assignment was **not** mis-routed: `plans/work-p5-c4-header-lines-fix-s26.md` exists (17,024 B, 281 lines, sha256 `540e7ec71bebe246f8ba48ec001168dc83d197b26e19dc73e50407d0b9e254f6`) and is verifiable. The prior AH attempt delivered `plans/work-p5-c8-red-repro-ag-s26.md`, a C8 report; that is a different deliverable and is not used here.

## Live identity of the C4 evidence files

```
$ wc -l -c phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
  34 2818 phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
$ wc -l -c phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
  34 2817 phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
$ sha256sum <both>
8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b  ...USE_RUST0.txt
8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246  ...USE_RUST1.txt
$ git status --porcelain -- <both>    # no output -> clean
$ git ls-files --error-unmatch <both> # tracked
```
Both files end with a single LF. Combined size 5,635 B (2,818 + 2,817). Snapshot manifest `phase5-results/source-snapshot-final-s24/manifest.json` files[336]/files[337] records the same paths with sizes 2818/2817 and the same sha256 values.

## Claim-by-claim verdicts

Each claim is from `plans/work-p5-c4-header-lines-fix-s26.md` (file 1 = USE_RUST0, file 2 = USE_RUST1). Verdicts: REPRODUCED, or INCORRECT with the live value.

| # | Claim in the FIX report | Live measurement | Verdict |
|---|---|---|---|
| 1 | File 1 is 2,818 B / 34 lines | `wc -l -c`: 34 lines, 2,818 B | REPRODUCED |
| 2 | File 2 is 2,817 B / 34 lines | `wc -l -c`: 34 lines, 2,817 B | REPRODUCED |
| 3 | Combined 5,635 B | 2,818 + 2,817 = 5,635 | REPRODUCED |
| 4 | Both present, tracked, clean | `ls-files --error-unmatch` succeeds; `git status --porcelain` empty | REPRODUCED |
| 5 | 19 documented header fields, lines 1-33, L34 trailing | 34 lines; L1-33 carry the documented fields, L34 is the continuation of the skip-policy text (not a blank line) | FIELD COUNT REPRODUCED; L34 DESCRIPTION INCORRECT (L34 is `# skipped" rule does not trigger; this evidence file stands as PASS.`, not a blank line) |
| 6 | L1 file header (Phase 5 criterion 4, LOCAL evidence, USE_RUST marker) | L1 matches, USE_RUST=0 vs 1 | REPRODUCED |
| 7 | L2 evidence path | L2 matches per file | REPRODUCED |
| 8 | L3-4 criterion reference, 2 lines | L3-4 present, identical in both files | REPRODUCED |
| 9 | L5 recorded timestamp 2026-12-17T04:35:06Z | L5 matches, identical in both | REPRODUCED |
| 10 | L6 working directory | L6 matches | REPRODUCED |
| 11 | L7 command header | L7 matches | REPRODUCED |
| 12 | L8 exact command | L8 matches, MEMDIO_USE_RUST=0 vs 1 | REPRODUCED |
| 13 | L9 interpreter Python 3.11.2 | L9 matches | REPRODUCED |
| 14 | L10 pytest 9.2.0 | L10 matches | REPRODUCED |
| 15 | L11 host OS Debian 12 bookworm | L11 matches | REPRODUCED |
| 16 | L12 uname -a | L12 matches | REPRODUCED |
| 17 | L13-15 "Test Result Header": `# --- output ---` / blank / dots line | L13 is the kernel-string note, L14 the gate line, L15 `--- BEGIN FULL OUTPUT ---`; the dots line is L20 | **INCORRECT** |
| 18 | L16-19 "12 passed" test count | L16-19 are the pytest-asyncio warning text; the `12 passed` summary is L21 | **INCORRECT** |
| 19 | L20-21 result summary `# 12 passed` | L20 is the dots line, L21 is `12 passed in 14.66s` / `12 passed in 9.34s` (no `#` prefix) | **INCORRECT** (no `#` prefix; durations differ 14.66s vs 9.34s) |
| 20 | L23 exit code 0 | L23 `Exit code: 0` in both | REPRODUCED |
| 21 | L25 result/verdict `# CRITERION 4 RESULT: PASS (local: Debian bookworm)` | L25 is `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored - see the summary line above;` | **INCORRECT** (no such string in either file) |
| 22 | L27 required test set header `# --- required test set (criterion 4) ---` | L27 is `# Required-test set (12 collected via --collect-only -q, all executed and passed):` | **INCORRECT** |
| 23 | L28-32 six required-test lines | L28-32 are five test-name lines; the list spans L28-32 plus the first line of L33 (test_no_numeric_tolerance_predicates) | PARTIAL (6 names present, but "6 lines" at L28-32 INCORRECT) |
| 24 | L33 skip-policy verdict (one line) | L33-34 is the two-line skip-policy paragraph | PARTIAL (text starts at L33; it is 2 lines, L33-34) |
| 25 | L22 closing sub-marker | L22 is `--- END FULL OUTPUT ---` | REPRODUCED in position (description "closing sub-marker" is loose but not false) |
| 26 | Exit code 0, 12 passed, both legs | L23 `Exit code: 0`; L21 `12 passed` in both | REPRODUCED |
| 27 | Only L1, L2, L8, L21 differ between the files | byte comparison: exactly L1, L2, L8, L21 differ | REPRODUCED |
| 28 | "0 skips" | L25-26 say 0 skipped; the word `skipped` occurs 3 times per file (all in the statements about skips, none in pytest output) | REPRODUCED (with the note that the zero-skip claim is about the run, not about the string's absence from the file) |
| 29 | Criterion text: `plans/phase5-exit-criteria.md:8` says codec matrix passes, Local-only | L8: `4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py exits 0. **Local-only.**` | REPRODUCED (quote in the FIX report is close but reflowed: it inserts a period inside the quoted criterion) |

## Clause-level findings

- The file identities (sizes, lines, combined size, tracking, cleanliness, sha256 consistency with the snapshot manifest) are all correct.
- The header-field line map is correct for L1-14 and L23.
- The output-section line map is wrong: the report labels L13-15 as the output frame, L16-19 as `12 passed`, L20-21 as `# 12 passed`, L25 as `# CRITERION 4 RESULT: PASS`, L27 as a `# ---` header, and L28-32 as six test lines. The live file has the output frame at L15-22, the warning text at L16-19, the dots at L20, `12 passed in <duration>s` at L21, `Exit code: 0` at L23, the `# Result: PASS. ...` line at L25, the `# Required-test set (...)` line at L27, the test names at L28-32 and L33 (first name line), and the skip-policy text at L33-34.
- The durations differ between legs (14.66s vs 9.34s), which the FIX report's comparison table already concedes as "duration text differs".
- "Structurally consistent" is fair: exactly four lines differ (L1, L2, L8, L21).

## Verdict

**CHANGES_REQUESTED for the FIX report.** Its file-identity claims reproduce exactly, but at least six line-map claims (items 17-19, 21, 22, 23) do not match the live evidence files, and L34 is not blank. The C4 status caveat (G8 open, review binds RUST0 only) was not independently re-checked here, since it refers to other documents outside this task's scope.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-verify-fix-ah-s26.md` | created (this report) |

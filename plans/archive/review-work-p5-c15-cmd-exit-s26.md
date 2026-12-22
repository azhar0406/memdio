# Review — P5 C15 command exit markers (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

1. **Correct the claimed line-38 meaning.** The artifact's line 38 records the raw `grep` exit status as **1**, not the exit status of the whole C15 forbidden-wording check. Line 22 runs raw `grep -niE ...`; grep returns 1 for no matches. Per criterion 15, the intended pass condition is that no “approximate parity” wording is found; if reported as a shell command exit, the effective criterion command must account for the inverted/no-match condition (or explicitly say this is the raw grep status). Do not call line 38 an “expected failure” that itself confirms criterion PASS without making this distinction. The report's summary should identify it as the raw grep result, not a complete criterion command exit marker.

## Verified

- `phase5-results/c15-parity-doc-set-equality.txt` is tracked, clean, 2,342 bytes / 41 lines, SHA-256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`.
- Line 34 is exactly `Exit code 1: 0`; in context it reports command 1's exit code as 0. Line 33 is `SET EQUALITY: PASS`.
- Line 38 is exactly `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`. The preceding line 22 is the raw grep command without `!`; line 37 records no output. Thus its raw grep exit 1 accurately means no forbidden phrase matched, but the label is not the criterion command's effective exit status.
- Criterion 15 at `plans/phase5-exit-criteria.md:19` requires set equality and absence of “approximate parity” wording. The evidence file itself is incomplete-header per the index, but that is outside this narrow marker review.
- No source, evidence, or Git state was changed; no test, build, benchmark, or network call was run. Only this review file was written.

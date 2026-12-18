# P5-C15-FULL-FACTS-AZ-FIX-S26 (FIX of `work-p5-c15-full-facts-az-s26.md`)

**Task:** Re-issue `plans/work-p5-c15-full-facts-az-s26.md` with the three changes required by
`plans/review-work-p5-c15-full-facts-az-s26.md`: (1) the plain `git status --porcelain` claim,
(2) the "No file was created" statement, (3) the C15 PASS interpretation.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file was
edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…f3df`, Git blob `2adfcc8e…`, tracked and clean.
Lines 30-41 are the file's final 12 lines: the set-equality result (`SET EQUALITY: PASS`), the two command
exit codes, the forbidden-wording grep output (empty, raw grep exit 1), and the final wrapped
`Verdict: PASS` line. Em dashes (U+2014) appear on lines 37 and 40.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size (bytes) | 2,342 |
| Lines (`wc -l`) | 41 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked / clean | yes / no changes to this file |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c15-parity-doc-set-equality.txt` | 41 |
| Bytes | `wc -c c15-parity-doc-set-equality.txt` | 2,342 |
| SHA-256 | `sha256sum c15-parity-doc-set-equality.txt` | `5d62a968…f3df` |
| Blob | `git hash-object c15-parity-doc-set-equality.txt` | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |

## Lines 30-41 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 30 | `    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']` |
| 31 | `    missing (actual - listed): []` |
| 32 | `    extra (listed_parity - actual): []` |
| 33 | `    SET EQUALITY: PASS` |
| 34 | `Exit code 1: 0` |
| 35 | *(blank)* |
| 36 | `Forbidden-wording grep output:` |
| 37 | `    (no output — empty match set)` |
| 38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| 39 | *(blank)* |
| 40 | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` |
| 41 | `files in both directions; no "approximate parity" wording in PARITY.md.` |

Raw verbatim (no prefix):

```
    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
    missing (actual - listed): []
    extra (listed_parity - actual): []
    SET EQUALITY: PASS
Exit code 1: 0

Forbidden-wording grep output:
    (no output — empty match set)
Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)

Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
files in both directions; no "approximate parity" wording in PARITY.md.
```

## Notes on the window

- **Lines 30-32** - the set-equality comparison: `actual`, `missing` (empty `[]`), and `extra` (empty `[]`).
- **Line 33** - `SET EQUALITY: PASS` (both lists identical).
- **Line 34** - `Exit code 1: 0` (command 1, the set-equality script, exited 0).
- **Line 36** - the forbidden-wording grep header.
- **Line 37** - `(no output - empty match set)` (em dash U+2014); no forbidden wording was found.
- **Line 38** - `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`.
- **Line 40-41** - the final verdict, wrapped across two lines (em dash U+2014 on line 40).

## C15 PASS interpretation (corrected)

Line 38 records the **raw exit status of the `grep` command itself**: exit 1, which for `grep` means "no
lines matched". It is **not** the successful exit code of a gate command: a gate that is written as an
inverted check (`! grep ...`) or as a combined command would exit 0 on success. So:

- raw `grep` exit 1 = no forbidden wording found = the *condition* the gate wants is satisfied;
- that is different from saying "the command passed with exit 1".

The overall criterion result is a separate claim from the raw grep status. The evidence's own final
`Verdict: PASS` label (L40-41) covers the set-equality check and the absence of forbidden wording. The
criterion-15 check convention - how the phase's checker treats the raw grep status - is its own convention,
and I did not re-run that checker here; this report only states that L38's `1` is a raw no-match status.

## Read-only confirmation (corrected)

Scoped to **tracked** changes, `git status --porcelain` shows exactly two entries in the shared worktree:
` M memdio-issues.md` and ` M status.md`. Both were already modified before this task and were not touched by
it.

The full, unscoped `git status --porcelain` also contains untracked files: at this capture it printed
**3,812 entries** in total - the 2 tracked modifications above plus **3,810** untracked files (`^??`) - from
the shared worktree's many untracked plan files. (The review of the prior version measured 3,776 entries /
3,774 untracked at its own capture; the count grows as other workers add files, so it is pinned to a capture,
not a constant.) None of the untracked entries is an edit to an existing tracked file by this task.

This task created only this report file, `plans/work-p5-c15-full-facts-az-fix-s26.md`. **No other
workspace file was created, moved, deleted or modified**; no Git-mutating command was run; no benchmark was
executed.

## Conclusion

`c15-parity-doc-set-equality.txt` is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…f3df`, blob `2adfcc8e…`,
tracked and clean. Its final 12 lines (L30-41) are quoted verbatim above. The filename sets match in both
directions (`missing` and `extra` empty, `SET EQUALITY: PASS`) and no "approximate parity" wording is
present; the raw forbidden-wording `grep` exit 1 means no match, while the evidence's final PASS label and
the criterion-15 pass/check convention are separate claims.

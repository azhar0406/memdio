# P5-C4-FOOTER-J-S26 — Verify footer lines 22-34 in both C4 evidence files (live)

**Task:** Verify the footer (lines 22–34) of both C4 codec-matrix evidence files live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `nl`, `sed`, `grep`, `wc`, `sha256sum`, `diff`, and
`git ls-files/--error-unmatch/status/rev-parse` only. No test or benchmark was executed.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The footer (lines 22–34) of **both** C4 evidence files was read live from disk and verified. The two
footers are **byte-identical** and each file **ends at line 34** (the footer is the file tail). Both
carry the expected footer fields: an output-end marker (`--- END FULL OUTPUT ---`), `Exit code: 0`,
a `PASS` result line (`12 passed / 0 failed / 0 skipped / 0 errored`), the 12 required-test names, and
the skip-policy verdict. The "12 passed" claim matches the **12 distinct** test names enumerated in
lines 28–32. Neither file was modified.

## Evidence files (identity)

| File | Size (bytes) | Lines | SHA-256 | Git blob | Tracked / clean |
|---|---:|---:|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | 34 | `8787971e…748b` | `46270b04…` | yes / 0 |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | 34 | `8d94c63b…f246` | `0b56d602…` | yes / 0 |

## Footer lines 22–34 (identical in both files)

| Line | Content |
|---:|---|
| 22 | `--- END FULL OUTPUT ---` |
| 23 | `Exit code: 0` |
| 24 | *(blank)* |
| 25 | `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` |
| 26 | `# the string "skipped" does not appear anywhere in the run output.` |
| 27 | `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| 28 | `#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,` |
| 29 | `#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,` |
| 30 | `#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,` |
| 31 | `#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,` |
| 32 | `#   test_no_numeric_tolerance_predicates` |
| 33 | `# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is` |
| 34 | `# skipped" rule does not trigger; this evidence file stands as PASS.` |

`diff` of lines 22–34 across the two files is empty → the footers are **byte-identical**. Both files
end at line 34, so line 34 is the final line of each.

## Consistency checks

- **Output-end marker:** `--- END FULL OUTPUT ---` present at line 22 in both (footer begins here).
- **Exit code:** `Exit code: 0` at line 23 in both.
- **Result / PASS:** line 25 states `PASS. 12 passed / 0 failed / 0 skipped / 0 errored` in both; line
  34 restates `…stands as PASS.` in both.
- **"skipped" absence (line 26):** the footer asserts the word "skipped" appears nowhere in the run
  output; line 34 re-confirms the skip-policy verdict. (This is the footer's own claim; the run output
  itself is not re-executed here — see Read-only confirmation.)
- **Required-test count:** lines 28–32 list exactly **12 distinct** test names (`grep -oE 'test_…' |
  sort -u | wc -l` → 12), matching the "12 passed" and "12 collected via `--collect-only -q`" claims
  on lines 25 and 27.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No evidence file was modified; no Git-mutating command was run;
**no test or benchmark was executed** — the footer was read live from disk and cross-checked for
internal consistency and cross-file equality, not re-derived by re-running the codec-matrix suite.
The only new artifact is this report.

## Conclusion

The footer (lines 22–34) of both C4 evidence files is present, accurate, and byte-identical, and each
file ends at line 34. Both carry the `--- END FULL OUTPUT ---` marker (L22), `Exit code: 0` (L23), the
`PASS. 12 passed / 0 failed / 0 skipped / 0 errored` line (L25), 12 distinct required-test names (L28–
32, consistent with the "12" claim), and the skip-policy verdict (L33–34). Neither file was changed.

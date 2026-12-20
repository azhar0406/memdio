# P5-C4-L25-34-BZ-S26 — Lines 25–34 (verbatim) of both C4 codec-matrix evidence files

**Task:** Quote lines 25–34 verbatim of **both** C4 evidence files:
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both files are 34-line codec-matrix evidence records. `USE_RUST0` is **34 lines / 2,818 bytes**
(SHA-256 `8787971e…748b`, HEAD blob `46270b04…`); `USE_RUST1` is **34 lines / 2,817 bytes**
(SHA-256 `8d94c63b…f246`, HEAD blob `0b56d602…`). Both are tracked and clean (0 changes each).

Lines 25–34 (10 lines) are the **tail** of each file — the PASS summary, the skip-policy rationale,
the enumerated required-test set (12 tests), and the skip-policy verdict. The L25–34 window is
**byte-identical** across `USE_RUST0` and `USE_RUST1` (`diff` reports no difference), even though the
two files differ by 1 byte overall — that single-byte difference sits in the earlier matrix region,
not in this window. The window is **not pure ASCII**: line 25 carries an em dash (—, U+2014) in the
phrase `… errored — see the summary line above;` (rendered `M-bM-^@M-^T` under `cat -A`).

## File identity

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Size (bytes) | 2,818 | 2,817 |
| Lines (`wc -l`) | 34 | 34 |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | yes / 0 changes | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | USE_RUST0 | USE_RUST1 |
|---|---|---|---|
| Lines | `wc -l …USE_RUST0.txt` | 34 | — |
| Lines | `wc -l …USE_RUST1.txt` | — | 34 |
| Bytes | `wc -c …USE_RUST0.txt` | 2,818 | — |
| Bytes | `wc -c …USE_RUST1.txt` | — | 2,817 |
| SHA-256 | `sha256sum …USE_RUST0.txt` | `8787971e…748b` | — |
| SHA-256 | `sha256sum …USE_RUST1.txt` | — | `8d94c63b…f246` |

## Lines 25–34 (verbatim, with line numbers)

| Line | Content |
|---:|---|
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

Raw verbatim (no prefix) — identical for both `USE_RUST0` and `USE_RUST1`:

```
# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
# the string "skipped" does not appear anywhere in the run output.
# Required-test set (12 collected via --collect-only -q, all executed and passed):
#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

## Notes on the window

- **Line 25** — PASS summary: `12 passed / 0 failed / 0 skipped / 0 errored`; carries the em dash
  (U+2014, shown `M-bM-^@M-^T` under `cat -A`) before `see the summary line above;`.
- **Line 26** — confirms the literal string `skipped` does not appear anywhere in the run output.
- **Line 27** — opens the required-test set: 12 tests collected via `--collect-only -q`, all executed
  and passed.
- **Lines 28–32** — the 12 required tests, wrapped across five comment lines:
  `test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`,
  `test_p_c04_c3_random`, `test_p_c05_c4_clean`, `test_p_c06_c4_corruption`,
  `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib`,
  `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`,
  `test_no_numeric_tolerance_predicates`.
- **Lines 33–34** — the skip-policy verdict: with 0 skips, the "fail the evidence if any required
  test is skipped" rule does not trigger, so the file stands as PASS.
- Every line in the window begins with `# ` (comment marker) and the window has no trailing
  whitespace (confirmed via `cat -A`).

## Non-ASCII inventory (window L25–34)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 25 |

The em dash is on file line **25** — the `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored
— see the summary line above;` line — and is the sole non-ASCII character in the window. Under
`cat -A` it renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 25–34 of both C4 codec-matrix evidence files are quoted verbatim above. The window is the
identical 10-line tail of `…USE_RUST0.txt` (2,818 B / 34 L, SHA-256 `8787971e…`) and
`…USE_RUST1.txt` (2,817 B / 34 L, SHA-256 `8d94c63b…`) — the PASS summary, the skip-policy rationale,
the 12-test required-set enumeration, and the skip-policy verdict — and is byte-identical across the
two files. The only non-ASCII character in the window is an em dash (U+2014) on the `# Result: PASS …`
line.

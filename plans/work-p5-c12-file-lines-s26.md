# P5-C12-FILE-LINES-S26 — line count + byte size of c12-rust-verification-loop.txt (live)

**Task:** Verify, live and read-only, the line count and byte size of
`phase5-results/c12-rust-verification-loop.txt` (the C12 canonical file; the self-consistency
detail of line 27 was not re-verified because that byte-line was not requested).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file was edited; no Git mutation; no network; no cargo/pytest/benchmark run.
**Capture:** 2026-12-17T14:09Z (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Live measurements

| Metric | Value | Method |
|---|---:|---|
| Bytes | **6,875** | `stat -c %s` |
| Newlines (`\x0a` count in bytes) | **107** | byte scan |
| `splitlines()` | **107** | byte scan |
| `wc -lc` (wc = lines, c = bytes) | `107 6875` | `wc -lc` |
| Trailing final newline? | **yes** (file ends with `\n`) | byte scan |
| Ends with | `# C12-VERDICT=PASS` + newline (`$` in `tail -1 cat -A`) | tail |
| Non-blank lines | 107 / 107 (no blank lines) | `grep -c .` |

All four independent line measurements agree: the file is exactly **107 lines / 6,875 bytes**,
fully newline-terminated, no trailing blank line.

## 2. SHA-256 and identity

| Fact | Value |
|---|---|
| Live SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git index | `100644 4bc8a7848e1deeb4cfcd0bd2844f841de187ffee 0` (tracked, unmodified — `git ls-files --error-unmatch` clean) |
| File mtime | 2026-12-17 07:46:33 |

## 3. Cross-references (all consistent)

| Source | c12-rust-verification-loop.txt | Match vs live |
|---|---|---|
| `source-snapshot-final-s24/manifest.json` (`files[]`) | 6,875 B, `743c2444…` | ✓ identical |
| `source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt` (snapshotted copy) | 6,875 B, `743c2444…` | ✓ byte-identical (sha256 compared) |
| `c12-rust-verification-loop.txt` self-line 27 | self-record: `wc -l` 107; `wc -c` 6875; `sha256sum` 743c2444…e79 (truncated in display) | ✓ 107/6875 consistent; 64-hex sha identical |
| Prior canonical `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (line-101 cross-ref) | 531 lines / 23,812 B, `d32760b8…` | ✓ exists, tracked, manifest-consistent |

## 4. Content summary (for orientation; not requested)

- 7-command loop per `plans/phase5-ci-capture-recipe.md` recipe: 5 `cargo` (fmt/clippy/test/
  machete/deny) + `maturin develop --locked` + `pytest` on `test_native_python_byte_parity.py`,
  all exit 0 (RESULT lines 63–69); loop verdict `C12-VERDICT=PASS` (final line).
- The s24 canonical lineage: this file supersedes
  `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (531 L / 23,812 B), per its line 101.

## Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **6,875 bytes** and **107 lines**, fully
newline-terminated, ending on `# C12-VERDICT=PASS`. SHA-256 `743c2444edc7f215…76fe79`. All
measurements (stat, byte-scan, wc, splitlines) agree; the final-snapshot tree copy and the
manifest entry both reproduce the identical 6,875 B / `743c2444…` identity; the file is tracked
and unmodified at HEAD `e1b9066`. The requested self-consistency detail — line 27's own
`wc -l`/`wc -c`/`sha256sum` self-reference (107/6875/`743c2444…`) — matches these live values.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no cargo/pytest/benchmark run.*
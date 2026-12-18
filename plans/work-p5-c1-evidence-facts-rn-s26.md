# P5 C1 golden evidence facts (s26)

**Task:** Verify the live C1 `goldens-check.txt` and final evidence artifacts' sizes and line counts.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** Both live evidence files match the requested sizes and line counts and are tracked with no scoped working-tree changes.

| Evidence file | Bytes | Lines | SHA-256 | Git blob |
|---|---:|---:|---|---|
| `phase5-results/c1-goldens-check.txt` | **3,003** | **51** | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` |
| `phase5-results/c1-goldens-check-final-s24.txt` | **5,093** | **80** | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |

Checked using `wc -lc`, `sha256sum`, independent byte/newline counts, `git ls-files --stage`, and scoped `git status --short`. Both files are newline-terminated and contain no CR bytes. The first file labels its evidence “GOLDEN VECTORS STABLE (no drift)”; the final-freeze file ends `C1-VERDICT=PASS`. This verifies current artifact identities and boundary text only; no historical check was rerun.

## Scope compliance

Only `plans/work-p5-c1-evidence-facts-rn-s26.md` was created. The evidence files and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.

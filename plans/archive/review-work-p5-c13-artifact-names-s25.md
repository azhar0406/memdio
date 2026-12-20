# REVIEW — plans/work-p5-c13-artifact-names-s25.md (session 25)

**Reviewed:** 2026-12-17 (~12:55Z), reviewer terminal, read-only. Live repo `/home/node/work/memdio`, HEAD `e1b9066`.
**Method:** every matrix value, artifact pattern, path, retention and trigger condition was checked line-by-line against the live `.github/workflows/parity.yml` (217 lines) and the cited snapshot copy `phase5-results/source-snapshot-final-s24/tree/.github/workflows/parity.yml` (verified byte-identical via `diff` → IDENTICAL). No files were modified by this review; no git mutations; no benchmarks.

## Verdict: CHANGES_REQUESTED

The workflow quotes (artifact names, paths, retention, triggers) are accurate, but the plan's cell arithmetic and its summary table are internally contradictory and contradict the live workflow.

## Required changes

1. **Cell count is wrong: 8 → 16.** §Matrix states "Total matrix rows = **8** combinations (2 OS × 4 Python × 2 Rust modes)". 2 × 4 × 2 = **16**, and the live matrix is `os: [ubuntu-latest, macos-latest]`, `python-version: ["3.11","3.12","3.13","3.14"]`, `rust: ["0","1"]` — 16 cells. Fix the count in the §Matrix heading sentence.
2. **Summary table header:** "## Summary table of all 8 cells" → the table already has 16 rows; retitle to "all 16 cells".
3. **`matrix.rust` column is wrong in 8 of 16 rows.** Every row currently shows rust `0`, but the artifact-name column of rows 2, 4, 6, 8, 10, 12, 14, 16 says `…-rust1`, which requires `matrix.rust = 1`. Set the rust column to `1` in those rows.
4. **Footnote contradiction:** "*"(Rows 9–16 repeat the same pattern for `rust=1`.)"* — rows 9–16 are the macos-latest rows and cover rust 0 *and* 1 (rows 1–8 are the ubuntu rows). Delete or rewrite the footnote to match the corrected table.
5. **Both "Example values (one per cell)" lists:** "… (all 8 cells)" → "… (all 16 cells)" (two places: failure artifact and junit artifact).
6. **Garbled `Source` line.** "branch `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/...`" is not a branch — the repo's only branch is `phase5-parity` (local and origin). Reword Source to cite file paths only, e.g. the snapshot copy `phase5-results/source-snapshot-final-s24/tree/.github/workflows/parity.yml` and the live `.github/workflows/parity.yml` (byte-identical).

## Claims verified against live files (all pass)

| Claim | Result |
|---|---|
| Workflow `name: Parity` | ✓ parity.yml:1 |
| Matrix values (os / python-version / rust) as tabulated | ✓ parity.yml:35–38 |
| Failure artifact `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` | ✓ parity.yml:203 |
| Failure paths `tests/parity_vectors/` + `pytest-logs/`; `retention-days: 7`; `if: failure()` | ✓ parity.yml:199–208 |
| Junit artifact `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`; paths `junit.xml` + `pytest-logs/`; `retention-days: 7`; `if: always()` | ✓ parity.yml:209–218 |
| `actions/upload-artifact@v4`, exactly two upload steps, no additional artifact uploads | ✓ grep count = 2 |
| `MEMDIO_USE_RUST` driven by the rust cell | ✓ parity.yml:108 `MEMDIO_USE_RUST: ${{ matrix.rust }}` |
| `MEMDIO_PARITY_REQUIRE=1` triggers the native-required gate (red leg) | ✓ parity.yml:107 + red-leg steps |
| Snapshot copy `phase5-results/source-snapshot-final-s24/tree/.github/workflows/parity.yml` exists | ✓ and is byte-identical to live |

## Non-blocking observations

- `status.md:1273–1275` repeats the same "8 cells total" in the developer's completion log; after fixing the plan, a short correcting status entry would keep the record consistent (outside this file).
- The `phase5-results/source-snapshot-s24` directory referenced in the garbled chain does exist; only the "branch" framing is wrong.

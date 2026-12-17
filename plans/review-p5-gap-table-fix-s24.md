# Review — P5 gap-table fix (s24)

**Verdict: CHANGES_REQUESTED.** No `plans/review-p5-gap-table-s24.md` exists, so this is a
self-directed revision of `plans/work-p5-gap-table-s24.md`. The fix improves one real defect
(§3.1 "Entirely Missing" 5 → 2: c5/c6/c7 now correctly recognised as present under their s24
names) and trims the table, but it repeats a stale header claim, adds two wrong naming-mismatch
rows, contradicts its own summary arithmetic, and drops several accurate details the original had.

## Verified live against criterion 1–16 evidence (the factual base is mostly sound)

- c1 `--check OK: no drift`, `EXIT=0`; c2 `72 passed`; c3 `11 passed`; c4 both legs `12 passed`;
  c5 `4 passed`; c6 `12 passed`; c7 `16 passed`; c8 red leg `exit: 1` (nonzero, as required);
  c9 inverted grep no matches, exit 0; c12 five steps all `exit 0` with 29+72+5+8+1 = 115 tests;
  c14 four fixtures × 7 checks, all `PASS`, per-fixture verdicts `PASS`; c15 `SET EQUALITY: PASS`
  + empty forbidden-wording grep; c16 exists (243 lines, D1–D5 with per-deviation verdicts).
- The §2 "Exists" column and the pass/fail marks for rows 1–12, 14, 15 match the live files.

## Defects

1. **§3.2 / §2 rows 10, 11, 15 — stale "missing header" claim (repeated from the original).**
   The fix says C10/C11/C15 are "Missing tool version, host OS, UTC timestamp". All three carry
   the full header: `Exact command` + `Tool version: grep 3.8` + `Host OS: Debian 12` +
   `UTC timestamp: 2026-12-16T18:45:09Z` (c10 L1–7, c11 L1–7) and `Tool version`/`Host OS`/`UTC`
   at c15 L23–25, with exit codes. Their mtimes (12-16 18:45) predate **both** tables, so the
   claim was already stale in the original and the fix did not correct it. The "Present But
   Incomplete Header (3)" bucket should be empty (or re-scoped to a genuinely missing field).

2. **§3.4 / §2 rows 8, 12 / §4 table — C8 and C12 are not naming mismatches.** The fix lists
   five "naming inconsistencies" including `c8-red-leg-scratch-venv.txt` and
   `c12-rust-verification-loop.txt`. Per `phase5-ci-evidence-plan.md` S3 (L31, L35) those are
   exactly the expected names. The real mismatches are only **c5/c6/c7** (matrix names vs the
   `-s24` local-only files). Rows 8/12's "Gap: File naming does not match exit criteria pattern"
   and the §4 table's "⚠️ Naming mismatch" for 8/12 should go; the exit criteria name no evidence
   files at all, so "exit criteria pattern" is the wrong referent even for c5–c7 (S3 is).

3. **§4 "Overall: 13/16 criteria pass" contradicts the table's own 14 ✅ rows.** Either the
   summary or one of the ✅ marks is wrong; as written the count is unreproducible from the table
   (14 rows show ✅ in "Passes Verified"; rows 13 and 16 do not).

4. **§3.1 "Entirely Missing (2)" includes C16, which is not missing.** `c16-divergence-review.md`
   exists (243 lines, 15,496 B) with D1–D5 analysis and per-deviation verdicts (D2 APPROVED N1,
   D3/D4 severe, D5 intentional). The correct framing is "Missing (1): c13" + "Pending status (1):
   c16" — and the fix drops the original's accurate nuance ("Manual review completed with
   deviation register"), making c16 look emptier than it is.

5. **§4 table row 10 has a mojibake replacement character** () in the "Fails" column where every
   other row uses ❌ — a rendering artifact that should be fixed.

6. **Information loss vs the original (fix-forward):**
   - c12's "3 non-fatal license warnings" (0BSD/Unlicense/Zlib) is dropped from §2 row 12 and
     §3.3, making c12 look fully green when the deny step carries warnings (verified: L83).
   - c4's "0 skipped" and the c5/c6/c7 pass counts (4/12/16) are dropped from §2 (c7's "16 passed"
     survives only in the row note).
   - c9's scope-exclusion note (excludes `test_rust_dsp_cross_language.py` per the 2026-12-13
     supervisor decision) is dropped.
   - c14's seven-check detail is reduced to "All 7 checks PASS" (the fixture list and the exact
     asserted fields are gone).
   - The §5 "Evidence Header Compliance" section and the §8 "Grounding" section are dropped
     entirely — the grounding list (exit-criteria source, evidence source, INDEX source, s24
     decision source, supervisor decisions) is what made the table auditable.

## Recommended fix-forward

- Correct the c10/c11/c15 header claim (headers exist; bucket empty or re-scoped).
- Reduce §3.4 to the three real mismatches (c5/c6/c7) and drop the 8/12 naming rows from §2/§4.
- Make §4's overall count reproducible from the table (14 ✅ → "14/16 pass, 1 CI-only, 1 pending"
  or adjust the marks).
- Split §3.1 into "Missing (1): c13" and "Pending (1): c16 (review exists, D1–D5 verdicts)".
- Fix the row-10 mojibake; restore the c12 license-warning note, the c4/c5/c6/c7 counts, the c9
  scope note, the c14 check detail, and the grounding section.

*Read-only review; no edits, no Git mutations, no benchmarks; evidence files re-read live.*

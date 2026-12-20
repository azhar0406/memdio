# P5 final evidence citation check (s24) — criteria 1–16

**Task:** for criteria 1–16, verify every evidence path cited in
`plans/work-p5-gap-table-fix*.md` (the original `work-p5-gap-table-s24.md`, `...-fix-s24.md`, and
`...-fix2-s24.md`) and in `plans/phase5-exit-criteria.md` exists on disk, that each cited exit
code/claim is consistent with file content, and note stale citations.

**Mode:** READ-ONLY. No evidence, plan, source, or Git file was modified. Only this report file was
written. No benchmark, no network, no Git-mutating command.

**Verdict:** **All 16 rows' primary evidence paths exist and their exit-code/claims are consistent
with file content.** Two citation classes need noting: (a) `c13-parity-ci-run.json` is cited as
absent and is genuinely absent (CI-only, correctly marked ❌); (b) several citations are stale or
non-existent plan references / superseded generic evidence names (§5). `phase5-exit-criteria.md`
cites **no** evidence filenames at all — it specifies commands, which is consistent and not a gap.

---

## 1. Method

- Extracted every `\bc\d+…\.(txt|json|md)\b` token from the three gap-table variants and from
  `phase5-exit-criteria.md`.
- For each candidate, checked existence under `phase5-results/` (evidence) and `plans/` (referenced
  plans), then read the file to confirm the exit code / verdict / counts cited in the gap table.
- Distinguished **primary evidence citations** (the "Evidence File" column of each row) from
  **cross-reference citations** (e.g. `See plans/work-p5-c13-access-s23.md`) and from
  **proposed-rename names** (the `-local-debian-s24` variants, which are intentionally not on disk).

---

## 2. Primary evidence path verification (gap-table "Evidence File" column)

| # | Cited evidence path(s) | On disk? | Exit code / claim in file | Consistent with gap table? |
|---|---|---|---|---|
| 1 | `phase5-results/c1-goldens-check.txt` | ✅ | `Exit code: 0 → PASS`; `EXIT=0` (`--check OK: no drift`) | ✅ Yes |
| 2 | `phase5-results/c2-byte_parity-ubuntu.txt` | ✅ | `Exit code: 0 → PASS`; `72 passed; 0 failed` | ✅ Yes (macOS file correctly marked missing) |
| 3 | `phase5-results/c3-native-python-byte-parity.txt` | ✅ | `Exit code: 0`; `11 passed, 0 failed` | ✅ Yes |
| 4 | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` + `…USE_RUST1.txt` | ✅ both | each `Exit code: 0`, `12 passed / 0 failed / 0 skipped / 0 errored` | ✅ Yes |
| 5 | `phase5-results/c5-codec-determinism-s24.txt` | ✅ | `exit_code=0`; `4 passed`, `skip_or_failure_check=PASS` | ✅ Yes |
| 6 | `phase5-results/c6-loader-pipeline-parity-s24.txt` | ✅ | `Exit code: 0`; `12 passed` | ✅ Yes |
| 7 | `phase5-results/c7-optout-leg-s24.txt` | ✅ | `Exit Code: 0`; `16 passed` | ✅ Yes |
| 8 | `phase5-results/c8-red-leg-scratch-venv.txt` | ✅ | red leg `# exit: 1 (red_single_rc=1; nonzero as required)` + paired green control exit 0 | ✅ Yes (nonzero red leg as required) |
| 9 | `phase5-results/c9-no-tolerance-grep.txt` | ✅ | `Exit code: 0 (expected: inverted grep found no matches)`; scope-exclusion note present | ✅ Yes |
| 10 | `phase5-results/c10-no-pymc-grep.txt` | ✅ | `Exit code: 0`; full header present | ✅ Yes (fix2 correctly dropped "missing header") |
| 11 | `phase5-results/c11-no-conditional-ecc-grep.txt` | ✅ | `Exit code: 0`; full header present | ✅ Yes |
| 12 | `phase5-results/c12-rust-verification-loop.txt` | ✅ | `C12-VERDICT=PASS`; five steps exit 0, 115 tests; `deny` has 3 non-fatal license warnings | ✅ Yes (fix2 records warning caveat) |
| 13 | `phase5-results/c13-parity-ci-run.json` | ❌ **absent** | no file to read | ✅ Consistent — cited as missing/CI-only (❌) in every variant |
| 14 | `phase5-results/c14-phase4-schema-fixture.json` | ✅ | 4 fixtures × 7 checks all `PASS`; `cli_subcommand_check` PASS; 9,403 B | ✅ Yes |
| 15 | `phase5-results/c15-parity-doc-set-equality.txt` | ✅ | `SET EQUALITY: PASS`; `Verdict: PASS`; full header present | ✅ Yes |
| 16 | `phase5-results/c16-divergence-review.md` | ✅ | 243 lines / 15,496 B; D1–D5 per-deviation verdicts; manual review complete, rerun pending | ✅ Yes (fix2 correctly "pending", not "missing") |

**Result:** 15 of 16 primary evidence files exist and match their cited claims; criterion 13's file
is the one intentional absence and is consistently labelled CI-only/missing throughout. No primary
evidence citation was found to claim an exit code or verdict that contradicts file content.

---

## 3. Cross-reference plan citations

| cited path | on disk? | note |
|---|---|---|
| `plans/work-p5-c13-access-s23.md` (gap-table rows 13 / action item) | ✅ present | Valid cross-reference; correctly spelled |
| `plans/work-p5-c4-evidence-s24.md` (row 4 / grounding) | ✅ present | Valid cross-reference; correctly spelled |
| `plans/work-p5-c2-macos-run-s23.md` (**original** gap-table macOS recommendation/action) | ❌ **absent** | Stale/broken citation — no file with this path exists; see §5 |
| `plans/phase5-exit-criteria.md` | ✅ present | Source of the 16 criteria; cites no evidence filenames (commands only) |

`work-p5-c13-access-s23.md` and `work-p5-c4-evidence-s24.md` appear verbatim in the cited docs and
resolve correctly. The c2-macOS plan path appears only in the **original** `work-p5-gap-table-s24.md`
(L111, L177) and does not resolve; both the fix and fix2 variants dropped that broken reference.

---

## 4. `phase5-exit-criteria.md` citation check

Criterion 1–16 definitions in `plans/phase5-exit-criteria.md` were scanned for evidence filenames:
**zero** `cN-*.txt/.json/.md` tokens found. The criteria specify *commands and expected behavior*
(e.g. criterion 14 at L18 describes the `run_repeats.py` proof and names no evidence file). This is
consistent with the gap-table framing that evidence file names come from
`plans/phase5-ci-evidence-plan.md` S3, not from the exit criteria. There are therefore **no stale or
broken evidence-path citations in `phase5-exit-criteria.md`** to report.

---

## 5. Stale / non-resolving / superseded citations (explicit list)

1. **`plans/work-p5-c2-macos-run-s23.md`** — cited in the original gap table (L111, L177); **does
   not exist**. macOS run is also still outstanding, so this is both a broken pointer and an open
   action. Removed from fix/fix2.
2. **`c13-parity-ci-run.json`** — cited in all three variants; **does not exist** because criterion
   13 is CI-only. Correctly marked ❌/missing; this is an acknowledged gap, not an error to fix by
   editing a citation.
3. **Generic `-local-debian-s24` proposed names** (`c5-codec-determinism-local-debian-s24.txt`,
   `c6-loader-pipeline-parity-local-debian-s24.txt`, `c7-optout-leg-local-debian-s24.txt`,
   `c12-rust-verification-loop-local-debian-s24.txt`, `c8-red-leg-scratch-venv-local-debian-s24.txt`)
   — cited as *proposed renames* in the original gap table and in fix2's action item/§3.4; **not on
   disk by design** (they are recommendations, not claimed evidence). Not stale — do not treat as
   broken evidence citations.
4. **Supersession nuance — final vs generic evidence.** Newer `*-final-s24.txt` copies exist for
   c1 (`c1-goldens-check-final-s24.txt`, 07:52:11Z), c2 (`c2-byte-parity-final-s24.txt`, 07:52:13Z),
   and c3 (`c3-native-python-byte-parity-final-s24.txt`, 07:52:14Z). The gap tables cite the older
   generic names (`c1-goldens-check.txt`, `c2-byte_parity-ubuntu.txt`,
   `c3-native-python-byte-parity.txt`), which **still exist**, are earlier (03:27–03:46Z), and do
   **not** cite the final snapshot manifest (`b3944c7e…`) or `source-snapshot-final-s24`. The
   generic-name citations are valid (files present, exit codes consistent) but point to pre-freeze
   captures; if the gap table is meant to reflect the final frozen evidence, these three citations
   should be updated to the `-final-s24` names. This is the main **staleness** finding of this check.
5. **Header-claim staleness already corrected in fix2.** The original and fix variants cite
   c10/c11/c15 as having "missing headers"; fix2 corrected this (headers verified present). No file
   path is stale there — only the claim, already addressed in `plans/work-p5-gap-table-fix2-s24.md`.

---

## 6. Exit-code/claim consistency — summary

- Every existing evidence file's recorded exit code / verdict matches how the gap table characterises
  it (PASS for criteria 1–12, 14, 15; nonzero red leg for 8; exit-0-with-warnings for 12;
  manual-review-pending for 16).
- The only "absent" file (c13) is consistently cited as absent.
- Two known caveats are recorded elsewhere, not defects of citation: (a) c12's 3 non-fatal license
  warnings (recorded in fix2 §2/§3.3); (b) the c14 fixture SHA mismatch between
  `phase5-results/c14-phase4-schema-fixture.json` (actual `8828a0f0…`) and
  `plans/work-p5-rerun-checklist-s23.md` (recorded `1b37e275…`) — a checklist-coverage gap, not a
  path-citation issue.

---

## 7. Conclusion

For criteria 1–16, every evidence path cited in the gap-table variants and exit criteria either
exists on disk with an exit code/claim consistent with its content, or is an intentional, correctly
labelled absence (c13). `phase5-exit-criteria.md` cites no evidence filenames, so it contributes no
stale citations. Stale/non-resolving items are confined to: one broken plan reference
(`work-p5-c2-macos-run-s23.md`, original only), the intended CI-only gap (c13), proposed-rename names
(not real citations), and the three pre-freeze generic c1/c2/c3 citations that coexist with newer
`-final-s24` copies. Read-only: nothing was changed.

---

*Prepared for P5-FINAL-EVIDENCE-CITATION-CHECK (s24). Read-only; no benchmark.*

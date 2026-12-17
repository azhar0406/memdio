# Review - P5 CI capture filenames cross-check (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/work-p5-ci-capture-filenames-s24.md` (filename inventory of the C13 capture recipe vs `parity.yml` upload paths and criteria 4/13). Read-only; no workflow, recipe, evidence or source changes.

## Spot-checked claims (all reproduced)

- **Matrix artifact names:** `parity.yml:203` uploads `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` under `if: failure()`; `:213` uploads `junit-...` under `if: always()`. Matrix is `os: [ubuntu-latest, macos-latest]` x `python-version: [3.11-3.14]` x `rust: [0,1]` = 16 cells (`:30-33`); job id `parity`, display name template `:28-29`. The recipe's `junit-<os>-py<version>-rust<mode>` patterns and 16-name expectation match exactly.
- **Upload paths are workspace source paths, not evidence filenames:** `junit.xml` + `pytest-logs/` (`:214-216`), `tests/parity_vectors/` + `pytest-logs/` (`:204-206`). The recipe's extracted-directory and `_archives/<name>.zip` layout is consistent.
- **Retention:** both uploads set `retention-days: 7` (`:207,217`); the evidence plan expects 90 (`phase5-ci-evidence-plan.md:10-13,83-84`). The work correctly classifies this as a retention-policy gap, not a filename mismatch, and the recipe flags it as unresolved (`recipe:34,371`).
- **C13 evidence-of-record:** `c13-parity-ci-run.json` matches the evidence plan (`:36,66`). `ci/<run-id>/matrix-jobs.json` matches (`:36`). The `.txt` sidecar (`recipe:38,74,364`) and `artifact-inventory.json` (`recipe:221-266,347`) are correctly identified as extra supporting records not individually named in the C13 row/naming summary - real documentation gaps, correctly flagged rather than renamed.
- **Producer method:** evidence plan describes `gh run view <id> --json jobs,conclusion` (`:36,85-87`); the recipe stores the raw REST jobs response (`recipe:142-168,198`). The work correctly notes this is an equivalent-source difference to document, not a filename mismatch.
- **Criterion 4 is local-only:** `phase5-exit-criteria.md:8` names the local pytest command only; expected local evidence `c4-codec-matrix-...txt` (`phase5-ci-evidence-plan.md:27,57`) is not produced by the C13 recipe. The workflow does run `tests/test_codec_parity_matrix.py` (`parity.yml:107`), but the work correctly warns the CI junit/log artifacts must not be counted as the C4 evidence-of-record.
- **Criterion 13:** `phase5-exit-criteria.md:17` requires a successful run with all matrix targets present, no silent drop - matching the recipe's 16 unique completed-success jobs + raw jobs list + run JSON purpose.

## Notes

- The work is an audit/documentation file and made no mutations; the retention gap and the two unlisted supporting files are honest follow-ups, not defects in this document.
- Counts are point-in-time; no CI run was triggered and no artifact availability is asserted (correctly out of scope).

No required changes. Approved.

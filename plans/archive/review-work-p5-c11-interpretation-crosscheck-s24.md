# Review — P5 C11 interpretation cross-check (s24)

**Verdict: CHANGES_REQUESTED.** The conditional status and G1–G6 summary agree with the approved inventory, but the supposedly exact c8 pass/fail triggers do not.

## Required changes

1. **Correct the c8 green trigger and cited artifact** (`plans/work-p5-c11-interpretation-crosscheck-s24.md:31–33`). The approved inventory's G5 requires a frozen-state green run of `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`, expecting **11 passed / exit 0**, retained with a nonzero scratch red run. `phase5-results/c8-native-green-run.txt` is instead an older **five-file, 81-passed** capture dated 03:34:42Z and is explicitly PENDING/pre-C12 in the approved inventory. Do not present that old artifact or 81-pass count as the final c8 green requirement; an old or different-count capture is an evidence/provenance gap, not automatically a test failure.
2. **Separate observed c8 failure from missing evidence and do not invent a marker-only failure** (`:32–36`). A completed frozen-state green run that fails, or a completed red run that exits 0, is an observed gate failure. An absent, stale, unprovenanced or unconfirmed red/green capture remains **CONDITIONAL / UNVERIFIED**, as §2's conditional row and the note correctly state. Criterion 8 and G5 require the red command to be nonzero; the historical capture's 53 `NativeExtensionRequired` occurrences verify, but the approved criterion/inventory does not make absence of that string alone an independent FAIL trigger. Either cite an approved additional requirement or qualify the marker as supporting failure-signature evidence, not a standalone gate.

## What verifies

- Criterion 11 is quoted verbatim; the note's **CONDITIONAL / UNVERIFIED — NOT PASS** wording, 11(a) content PASS, C1–C3 frozen-state proof, and outstanding C4–C8 plus G6 scope match the approved inventory review.
- Live `memdio/core/encoder.py` SHA-256 `d55326501666599d5b5c3b6ca9618853fcda0ac736c58f44202e76d33cdeaa40` matches the final manifest; the raw grep has no match (rc 1), so the inverted grep succeeds.
- The historical c8 evidence does contain 81 green passes in the broad run, 53 `NativeExtensionRequired` occurrences, red exits 1, and the paired 11-pass green control; those facts do not make it frozen-state G5 evidence.

Read-only review; no tests, benchmarks, source/evidence edits, or Git mutations.

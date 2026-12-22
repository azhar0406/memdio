# Review — Phase 5 refreeze evidence C1/C9/C10/C11/C15 (s27)

**Overall verdict: APPROVED**
**Per criterion:** C1 **APPROVED**; C9 **APPROVED**; C10 **APPROVED**; C11 **APPROVED**; C15 **APPROVED**.

Read-only review captured 2026-12-18T14:56:41Z at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`, dirty worktree). Each artifact was read in full, its sha256 was recalculated after the live checks, and its proof was re-run. For the recorded grep searches, the live checks below use `rg` with equivalent match/inversion semantics; no evidence file was edited.

## Evidence identity and verdicts

| Criterion | Evidence path | Live sha256 | Verdict |
|---|---|---|---|
| C1 | `phase5-results/c1-goldens-check-refreeze-s27.txt` | `b172ce12280fa86a860b26422975b05cc90695217ea8bd991201150f44d38960` | **APPROVED** |
| C9 | `phase5-results/c9-no-tolerance-grep-refreeze-s27.txt` | `61a57a572cf61ffe38ec236b3e5a596febb033c62922438f5fec7b892a9b7af4` | **APPROVED** |
| C10 | `phase5-results/c10-no-pymc-grep-refreeze-s27.txt` | `2cce23872b558ad3a7593b6d817da81e26ec6ba2431627714e2f3788b98540a0` | **APPROVED** |
| C11 | `phase5-results/c11-no-conditional-ecc-grep-refreeze-s27.txt` | `bc8278b38bb1b88f02f466d1db7b5ec412a0936cffee94d1c1bcbf71f0ce6b51` | **APPROVED** |
| C15 | `phase5-results/c15-parity-doc-set-equality-refreeze-s27.txt` | `d70bd4df5a1a454895f47ef55c31520cbb33a5e33768ca38a67256c547ca3d88` | **APPROVED** |

## Live re-run evidence

### C1 — APPROVED

- Ran `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` (the evidence documents why the venv interpreter replaces unavailable bare `python`).
- Live result: exit **0**, output `--check OK: no drift`, matching artifact lines 18 and 24-26.

### C9 — APPROVED

- Ran the criterion's tolerance search over exactly `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, and `memdio-rs/tests/byte_parity.rs` using `rg -n 'pytest\.approx|max_diff *<|1e-[0-9]'`.
- Live result: raw search exit **1**, zero output bytes; negated search exit **0**. This reproduces the recorded no-match/inverted-grep result at artifact lines 18-22.

### C10 — APPROVED

- Ran the `_PyMC` search over exactly `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, and `PARITY.md`, then applied the `DSP` exclusion with `rg -v`.
- Live result: first search exit **0** with exactly **2** matches, both the recorded DSP-only `PARITY.md:20` and `:46` lines; filtered search exit **1** with zero output bytes; negated pipeline exit **0**. This reproduces artifact lines 18-25 and the corrected first-search versus filtered-pipeline semantics.

### C11 — APPROVED

- Ran `rg -n 'except ImportError' memdio/core/encoder.py`: raw exit **1**, zero output bytes; negated search exit **0**, reproducing artifact lines 18 and 24-26.
- The exit criterion also requires the parity evidence above it. The current top-level refreeze set is present and was inspected: C3 records `11 passed`/PASS; both C4 legs record `12 passed`, zero failed/skipped/errors; both C5 legs record `4 passed`, exit 0; both C6 legs record `12 passed`, exit 0; C7 records `16 passed`, exit 0; C8 green records `81 passed`, exit 0 and its scratch red leg records the required nonzero exit. Thus the former missing-parity-evidence condition is satisfied by the current C3-C8 refreeze artifacts. Those dependent commands were not re-run in this five-artifact review.

### C15 — APPROVED

- Re-ran the artifact's verbatim seven-file set-equality program. Live result: listed **7**, actual **7**, `missing: []`, `extra: []`, `SET EQUALITY: PASS`, script exit **0**, matching artifact lines 43-50.
- Also checked the original criterion's parity-glob semantics independently: actual parity-glob files **4**, listed parity-glob files **4**, `missing=[]`, `extra=[]`. The expanded seven-file check therefore does not hide a parity-glob mismatch.
- Ran the forbidden-wording search for `approximate[[:space:]]+parity` against `PARITY.md`: raw no-match exit **1**, zero output bytes, matching artifact lines 51-54.

## Scope

Only `plans/review-work-p5-refreeze-c1-c9-c10-c11-c15-s27.md` was written by this review. No source, test, evidence, index, decision, or Git state was edited; no benchmark or network command was run.

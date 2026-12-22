# Review — Phase 5 criteria 1–3 evidence, session 23

**Verdict: CHANGES_REQUESTED.** The recorded commands and setup are disclosed, but the PASS results cannot currently establish the gate on the checked-out source. The shared worktree changed after the runs.

## Required changes

1. **Re-establish criterion 1 on the source revision to be accepted.** The c1 record explicitly used an uncommitted generator with `stable_document()`, but the current `memdio-rs/tests/gen_parity_goldens.py` no longer has that fix and matches HEAD. Independent recheck on 2026-12-16: `uv run python memdio-rs/tests/gen_parity_goldens.py --check` exits **1** with `DRIFT: tests/parity_vectors/codec_vectors.json`. File mtimes show the generator and other scoped files changed at 18:50:04Z, after the recorded 18:47–18:48 runs. Treat the old PASS as historical only, not a current Phase 5 criterion-1 PASS. Restore/land the reviewed golden fix as appropriate, then rerun on the intended final source and record the output and exit status.
2. **Make all three results reproducible against one identifiable, stable source state.** C1, C2 and C3 ran against different uncommitted edits in a shared worktree; these edits are no longer present, and `64fae9b` alone does not identify them. Capture and preserve the exact source snapshot (prefer an isolated clean checkout of the intended commit) and run all three commands against it, without concurrent edits; record full commit SHA, clean status or a recoverable patch and relevant untracked inputs, and ensure the state remains unchanged through all runs. Rebuild the native extension from that same snapshot and record the actual extension path selected by `tests._parity_native.find_extension()` (plus its hash/build provenance) so c3 cannot accidentally attest a stale binary. Preserve full command output and exits and label results for the exact state tested; retain the original records as historical evidence if useful.

## Assessment

- The criterion-2 output records 72 passed, and the criterion-3 output records 11 passed with `MEMDIO_PARITY_REQUIRE=1`. Building with `maturin develop --locked` and installing pytest before c3 are reasonable, disclosed prerequisites; the initial missing-pytest failure is not hidden.
- Current c2 file is named and headed “Ubuntu” but identifies the host as Debian 12; correct the heading/name or clearly label it Debian/Linux to avoid claiming Ubuntu-host evidence. Criterion 2 itself is local-only and does not mandate Ubuntu.
- `phase5-results/INDEX.md` still marks all three files MISSING. Refresh its status only after the replacement evidence has been checked; do not infer Phase 5 completion from these three criteria. The separate c8 red leg remains independently required.
- No benchmark was run. The independent check did not edit source.

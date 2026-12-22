# Review — Phase 5 C7 mapping verification S23

**Verdict: APPROVED for the narrow collection, selector, naming, and provenance verification.**
This is not approval of Phase 5 criterion 7 as satisfied, nor approval of the overall C4–C7 evidence mapping.

**Review time:** 2026-12-17T04:26:37Z  
**Reviewed HEAD:** `64fae9be3e4e729893fcbe87dc66d3e42e71062e`  
**Tool used for fresh checks:** `.venv/bin/python -m pytest`, pytest 9.2.0

## Independently reproduced

Fresh `--collect-only -q` checks used `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`.
HEAD was read through a new `git archive HEAD` extraction under `/tmp/opencode/`; the repository and Git state were not changed.

| State and scope | Native | Matrix | Determinism | Loader | Total |
|---|---:|---:|---:|---:|---:|
| Current worktree, four workflow files, `-k "not test_c6_1mib"`, rust=0 | 11 | 12 | 4 | 12 | **39** |
| HEAD `64fae9b`, same files/selector/environment | 11 | 12 | 4 | 11 | **38** |
| Current worktree, criterion-7 pair only, rust=0 | — | 12 | 4 | — | **16** |
| HEAD `64fae9b`, criterion-7 pair only, rust=0 | — | 12 | 4 | — | **16** |

All four commands exited 0. The worktree and HEAD criterion-7 ID sets were identical (SHA-256 prefix
`274d248cd35ddafa`). The four-file ID-set comparison found exactly one worktree-only ID and no HEAD-only ID:

`tests/test_loader_pipeline_parity.py::test_native_present_opt_in_selects_rust_and_frames_match`

This independently confirms the report's central 38-versus-39 explanation. `git diff` shows that test in the
unstaged +111-line loader-file addition; HEAD has 11 top-level loader test functions and the worktree has 12.
`git diff --cached --quiet` exited 0, so these are unstaged working-tree edits, not staged or committed content.
The modified workflow is likewise uncommitted. The other modified test files do not change the collected ID sets.

Additional checks agree with `plans/work-p5-c7-mapping-verify-s23.md`:

- Removing `-k "not test_c6_1mib"` leaves the same 39 worktree IDs and the same 38 HEAD IDs. The selector is a
  no-op in both states.
- The two collected 1 MiB IDs are `test_zlib_stream_c6_1mib` and `test_p_c08_c6_1mib`; neither contains the exact
  substring `test_c6_1mib`. A selector that actually excluded both would reduce the current 39 to 37.
- The current four-file worktree collection with `MEMDIO_USE_RUST=1` has the same 39 IDs as rust=0.
- The modified workflow has 2 OS × 4 Python × 2 rust cells, includes the criterion-7 pair in its single four-file
  pytest step, and therefore configures that pair in the eight rust=0 cells. This is configuration verification,
  not an observation of a CI run.
- The mapping table has 16 unique cells, job names, and artifact names; c4/c5/c6 each have 16 unique filenames,
  c7 has eight unique filenames only on rust=0 rows, and all generated names match the current templates. The
  56-name arithmetic is correct. No top-level `phase5-results/c4-*`, `c5-*`, `c6-*`, or `c7-*` files exist now.
- The report is also correct that the source evidence plan's parenthetical “16 total across criteria 4/5/6/7”
  conflicts with its own 16+16+16+8 naming expansion; the mapping's 56-file count is the consistent one.

## Safety and scope qualifications

1. **Collection is not parity acceptance.** Criterion 7 still requires the exact local
   `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
   command to exit 0 from an actual test run. These checks executed no tests or benchmarks and establish no pass,
   skip, failure, native-backend, fresh-process-hash, or CI-success claim. The work report appropriately limits its
   bottom line to mapping and selector semantics.
2. **“The one material discrepancy” is scope-limited.** At lines 157–160 this must mean the one material
   count/provenance discrepancy found by this C7 verification, not the only open issue in the whole mapping.
   `plans/review-p5-c4-c7-mapping-s23.md` remains `CHANGES_REQUESTED`, including its extraction, local-evidence,
   provenance, retention, locator, and selector-disposition findings. This approval does not close that review.
3. **The provenance note is not a complete dirty-tree inventory.** At review time additional tracked files are
   modified, including `tests/_parity_native.py` and Rust sources/tests. That omission does not alter the measured
   ID difference: the fresh HEAD archive and direct worktree comparison isolate exactly the one added loader ID.
   Nevertheless, the report's listed modifications must not be reused as an exhaustive clean-room manifest.
4. **Pin the eventual committed candidate.** The current 39/12-loader workflow expectation applies to the reviewed
   working tree. A future evidence bundle must identify and validate its actual committed SHA and regenerate exact
   IDs/counts rather than attributing 39 to `64fae9b`.

No unsafe acceptance claim was found when the report is read within these stated limits. No source, test, workflow,
or existing plan file was modified during review; only this review was written. No network or Git-mutating command
was used.

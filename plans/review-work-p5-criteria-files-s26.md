# Review — Phase 5 exit-criteria file inventory (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-criteria-files-s26.md` against `plans/phase5-exit-criteria.md` and the live tree at `phase5-parity` / HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. The literal repository paths it marks EXISTS are present in HEAD. However, the inventory's main 16/22 and six-absent totals, glob classification/expansion, command availability, and criterion 7 classification are inaccurate.

## Required changes

1. **Recalculate and define the denominator.** The stated 22 referenced paths, 16 existing, 6 absent, and 72.7% do not follow from the rows or the live tree. Of the 15 unique literal file paths listed in the criteria, all 15 exist at HEAD. `memdio-rs/bench` is an existing directory, not an absent file. The `tests/test_*parity*.py` pattern expands to four existing files. `gh` is a command, not a repository path, and is currently not installed/on PATH (`command -v gh` returns no path). Report these categories separately (file paths, directory, expanded glob members, external command), state whether repeated references count, and remove the unsupported 16/22 success rate.

2. **Correct glob findings and expansion.** Criteria 9, 10 and 15 use the same `tests/test_*parity*.py` shell glob. It is not an absent path: it expands to `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`, and `tests/test_parity_native_locator.py`; each exists at HEAD. The “actual files” list at L220 is wrong: it omits `test_parity_native_locator.py` and includes `test_codec_determinism.py`, which does not match the glob (though that file exists as a separate explicit operand in C9). Correct all three criterion rows, statuses and conclusion; do not recommend replacing the valid glob with explicit paths on the basis of alleged non-matches.

3. **Correct criterion 7’s “no file reference.”** C7's test command explicitly names `tests/test_codec_parity_matrix.py` and `tests/test_codec_determinism.py` (`plans/phase5-exit-criteria.md:11`); both exist at HEAD. List them as command operands rather than classifying the criterion as having no referenced files.

4. **Separate criterion 13’s command from repository-file status.** `.github/workflows/parity.yml` exists at HEAD, as reported. `gh` is not a file/path and is not installed in the current environment, contrary to L228's “Installed command-line tool.” Mark it as an external command unavailable here; do not include it in filesystem path counts. This doesn't itself establish CI criterion status.

5. **Correct criterion 14’s related-file detail and counts.** The four named aggregate fixtures and the `memdio-rs/bench` directory exist. The claim that each fixture carries five round files is correct, but the report specifically names only the mac2/short round paths at L220 (and criteria source L18 names those), while its summary counts all six “paths” as present; clarify the type and scope of each counted item. Do not mix the directory with absent files. If retaining a full round-document inventory, list the five actual paths for each fixture/cell, not just the mac2/short subset.

6. **Correct methodology language.** L10 says all 22 paths were checked “against HEAD,” but the methodology says it used `ls` and `os.path.exists()`, which checks the worktree, not the committed tree. State whether each assertion is worktree existence or HEAD-tree presence and use a HEAD-aware check for the latter. The live check here confirms every listed literal path and glob member also exists in HEAD; this finding does not validate the inventory’s inconsistent counts.

## Verification record

- Criteria source is present at `plans/phase5-exit-criteria.md`; the 16 criterion lines explicitly include paths, shell globs, directories, and a CLI command, so these must not be conflated into one “file path” total.
- Independently checked unique literal paths and the four glob expansions against both the worktree and `git cat-file`/`git ls-tree` at the stated HEAD. All repository files and the directory are present.
- `gh` is absent from PATH in the current environment. No tests, builds, benchmarks, source edits, or Git mutations were performed; only this review file was written.

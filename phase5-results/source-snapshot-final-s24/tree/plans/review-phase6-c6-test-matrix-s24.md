# Review — Phase 6 C6 test matrix, session 24

**Verdict: CHANGES_REQUESTED.** The prep's historical arithmetic is internally consistent (218−85=133; 132 OK + 85 skipped + one repaired typo = 133 OK), and all 25 live checker tests pass. The work matrix nevertheless misstates the proposed skip semantics, supplies broken diagnostics/output assertions, names no actual checker tests, and mixes in unrelated Rust commands.

## Required changes

1. **Correct skipped-target semantics and the diagnostic calls** (`plans/work-phase6-c6-test-matrix-s23.md` C2/C4, §3.2, §3.5, and expected-outcomes table).
   - Patch A `continue`s before `total_targets += 1`: a `.cao-tasks` target is omitted, not WARN. It creates no `result.warnings` entry and cannot cause strict exit 2. The negative-control comment “skipped (warn)” and C2's `WARN=1`/exit-2 expectation are therefore wrong.
   - `is_skipped_target` checks only `SKIP_TARGET_DIRS=(".cao-tasks",)`; it does not return true for `docs/history/legacy-plans/`, whose separate behavior remains WARN.
   - §3.2 passes `plans/e6-verify-completion.md` itself to the helper while expecting `.cao-tasks` to return True, so the advertised diagnostic fails. Pass the resolved `.cao-tasks/...` target and an absolute resolved root; also fix the incorrectly constructed `plans/docs/releases/...` path. Cover both root-level and post-C3 nested `plans/.cao-tasks/...` shapes and an outside-root false case.

2. **Repair the count and output assertions** (§1 C5, §3.1, §3.3).
   - After A+B, `total_targets` is **133**, not the 218 shown in §3.1. Patch A/B adds no Markdown file, so scanned-file count must remain unchanged; the prep explicitly says “same” and notes that it drifts with the live tree.
   - `render_human()` prints `Scanned N Markdown files, M relative link(s).`, not a literal `total_targets` field; consequently §3.3's `grep 'total_targets'` produces no value. On a clean scan it prints neither empty `BROKEN:`/`WARN:` sections nor `EXIT=0`.
   - Treat 132/86 and 218 as the captured pre-patch snapshot, not permanent live-repo expectations. This review's live scan had already drifted to 436 targets and FAIL=172. Freeze the compared tree and assert skipped `(path,line,target)` identities; the 85-count delta alone does not prove that exactly the intended links were skipped.

3. **Map the matrix to real pytest tests and add Patch-A regression tests** (§2 and §4).
   - C1–C7 are report labels, not test names, and the report never references any of the 25 tests in `tests/test_check_relative_links.py`. Existing relevant names include `test_skipped_directories_are_not_scanned`, `test_legacy_plans_link_warns_not_fails`, `test_strict_promotes_warning_to_failure`, `test_exit_zero_when_clean`, `test_exit_two_when_broken`, `test_usage_error_exit_three`, `test_missing_root_dir_exit_three`, and `test_json_output`.
   - Add named tmp-path tests for root and nested `.cao-tasks` target skipping (existing and missing targets), exclusion from `total_targets`/findings/JSON, preservation of ordinary missing-link FAIL, outside-root non-skipping, unchanged legacy WARN/strict behavior, and the post-C3 move shape. State the expected assertions for each. No live test currently covers the new helper or target-side skip.

4. **Make each case isolated and remove unrelated/fabricated results** (C1/C3/C6/C7 and §4).
   - A full repository scan after A+B is expected clean and cannot simultaneously be the C1/C3 always-broken negative controls. Use tmp-path fixtures for those controls; the typo is repaired by C3, not “until CI creates” a generated artifact. Do not declare the overall matrix PASS while Patch A is unapplied and its tests do not exist.
   - Remove the unrelated cargo fmt/clippy/test/machete/deny cases and their unverified exit predictions from this checker matrix, including the erroneous `cargo check_relative_links.py` command.
   - For a nonexistent root, exit 3 is correct, but the actual diagnostic is `check_relative_links.py: error: root is not a directory: ...`, not the claimed argparse `argument --root` message.

## Verification performed (read-only)

- `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_check_relative_links.py`: **25 passed**.
- Enumerated all 25 live `test_*` functions; none is a target-side `.cao-tasks` skip/helper regression test.
- Confirmed the captured historical JSON artifacts contain 218 targets with OK=132/FAIL=86 and a patched simulation contains 133 targets with OK=132/FAIL=1. Current live-tree counts drift and must not replace a frozen comparison.
- Confirmed nonexistent-root behavior is exit 3 with the message cited above.

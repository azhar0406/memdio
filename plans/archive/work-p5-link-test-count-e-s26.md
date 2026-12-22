# WORK — Relative-links checker test-function count, live (s26-E)

**Task:** count the test functions in `tests/test_check_relative_links.py` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`, `sha256sum` and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test was run
and no `pytest --collect-only` was invoked; no benchmark.

**Capture:** 2026-12-17T15:04:29Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

**Counting method:** a test function = a `def test…` (or `async def test…`), whether top-level or a
class method. Counted three independent ways, all in agreement: Python `ast.parse` with `ast.walk`
(25), `grep -c '^def test'` (25), and `grep -cE '^[[:space:]]*def test_|^[[:space:]]*async def test_'`
(25). The file has **no test classes** (0 `class Test…`), no `async` tests, no
`@pytest.mark.parametrize`, and no `@pytest.mark.*` decorators at all, so each test function is one
case (1:1). There are 2 helper functions (`write` L17, `statuses` L24) that are not counted.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_check_relative_links.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Lines / size | 231 lines / 6,937 B |
| SHA-256 | `e6eb3f7d8f682dfb64330394263b052d72afadf81ff1f155585741d11c0b4632` |
| Commit / mtime | `ad91c42` / 2026-12-16T12:27:45Z |
| Top-level functions | 27 (25 tests + 2 helpers) |
| Test classes | 0 |
| **Test functions** | **25** |

### The 25 test functions (all top-level)

| Line | Function | Line | Function |
|---:|---|---:|---|
| L32 | `test_target_only_strips_title` | L129 | `test_links_inside_code_blocks_are_ignored` |
| L36 | `test_target_only_strips_angle_brackets` | L143 | `test_skipped_directories_are_not_scanned` |
| L43 | `test_valid_link_is_ok` | L157 | `test_legacy_plans_link_warns_not_fails` |
| L53 | `test_broken_link_is_fail` | L165 | `test_existing_legacy_plans_link_is_ok` |
| L61 | `test_anchor_only_is_ignored` | L176 | `test_strict_promotes_warning_to_failure` |
| L68 | `test_absolute_url_is_ignored` | L182 | `test_exit_zero_when_clean` |
| L75 | `test_mailto_and_tel_are_ignored` | L188 | `test_exit_two_when_broken` |
| L81 | `test_image_link_resolved` | L193 | `test_usage_error_exit_three` |
| L89 | `test_broken_image_is_fail` | L199 | `test_missing_root_dir_exit_three` |
| L96 | `test_encoded_and_spaced_target` | L205 | `test_json_output` |
| L104 | `test_nested_and_parent_dirs` | L218 | `test_main_returns_clean_result_object` |
| L113 | `test_reference_definition_counts` | L226 | `test_real_repo_checker_runs` |
| L122 | `test_broken_reference_definition_fails` | | |

## Consistency with existing reports

The count **25** matches every prior record: `plans/work-p5-c1-diff-tests-d-s26.md:11`,
`plans/work-p5-c8-status-check2-s26.md:36`, `plans/work-p5-c8-status-facts-s26.md:75`,
`plans/work-p5-c8-status-verify-s26.md:96`, `plans/review-work-p5-c8-status-s25.md:14`,
`plans/phase6-c6-execution-checklist-fix-s24.md:329,729`, and
`plans/review-phase6-c6-test-matrix-fix-s24.md:38` (which also records "25 passed" for a real
run of this module). No conflicting count claim found.

## Verdict

Live count: **25 test functions** in `tests/test_check_relative_links.py` (L32–L226), with 2 helper
functions (`write`, `statuses`) excluded. The count is stable across AST inspection and two grep
formulations and agrees with all cited reports. This was a read-only static count — no test run and
no pytest collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-link-test-count-e-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.

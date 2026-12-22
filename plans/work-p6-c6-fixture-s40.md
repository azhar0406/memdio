# C6 — validator fixture drift repair (s40): fixtures relocated out of scanned scope

UTC 2026-12-20T17:46Z · developer 3d3fc688 (rev 2: corrects the rev-1 header time — report first authored
17:33:43Z, not 17:40Z; all timestamps below are filesystem-derived or reviewer-independent-measured).
Authority: closed vote **v1797787142 B** (relocate generated fixture repos to an external temp scope; tests
updated/reviewed). **No checker-policy change; validator.py byte-identical; no moves/commits.** Files changed
by this task: `plans/phase6-c5-validator/tests/build_fixtures.py` (one hunk: fixture root) + this report; plus
removal of the untracked generated directory `plans/phase6-c5-validator/tests/fixtures/` (0 tracked paths).

## 1. Before state (evidence)

| UTC (evidence source) | Command | rc / result |
|---|---|---:|
| 17:30:46Z (file mtime) | `python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c6-fixture-before.json` | 2 — 8 findings under `plans/phase6-c5-validator/tests/fixtures/**` (v3_exact_ok/repo/plans/archive/test-a.md ×2, v4_old_present ×1, v4_unlisted ×1, v4_unresolved ×1, v6_broken_link/summary.md ×1, v6_valid/repo/plans/test-a.md ×2) |
| 17:30:46–17:31Z (session ordering) | `git ls-files plans/phase6-c5-validator/tests/fixtures/ \| wc -l` | **0 tracked paths** → removal safe |
| 17:30:46–17:31Z (session ordering) | `sha256sum plans/phase6-c5-validator/validator.py` | baseline `dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632` |

## 2. Change (test helper only)

`build_fixtures.py` rev 4 replaced `FIXTURES = Path(__file__).parent / "fixtures"` with `_fixture_root()`:
base = `C5_FIXTURE_ROOT` → else `TMPDIR` → else default **`/home/node/tmp/opencode`**; tree lands in
`<base>/c5-validator-fixtures-s40`. `_repo_root()` walks ancestors for `.git`; a resolved root inside the
repository raises fail-closed at import (never re-scanned). Isolated copies (no `.git`) skip the guard and
keep using the external base — determinism and isolation unchanged (`git init` fixtures, hermetic).
`run_tests.py` unchanged (imports `FIXTURES`; `fx()` resolves to the same external tree). Two transient
failures during bring-up were this file's own edit artifacts (a mangled ternary; an over-broad initial
guard), not suite defects — final file verified by the run below.

## 3. Command-time ledger (fs-derived; all 2026-12-20 UTC)

| UTC (source) | Event | rc / result |
|---|---|---:|
| 17:30:46Z (mtime) | before-checker JSON written | 2 — 8 fixture findings |
| 17:31Z (ordering) | first `build_fixtures.py` edit (external root); `rm -r plans/phase6-c5-validator/tests/fixtures` (0 tracked confirmed); first isolated run showed an over-broad guard false-positive; interim after-JSON written (overwritten at 17:33:23Z) | — |
| 17:32:52Z (mtime) | final `build_fixtures.py` state (guard = `.git`-walk; clean one-line base) | — |
| 17:33:20Z (mtime) | isolated copy created: `cp -r plans/phase6-c5-validator /home/node/tmp/opencode/isolated-validator-s40` | 0 |
| 17:33:21Z (mtime of isolated `results-s40.*`) | `python3 tests/run_tests.py` in isolated copy | **0 — `Total: 94 Passed: 94 Failed: 0`** |
| 17:33:23Z (mtime) | `python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c6-fixture-after.json` | 2 — total **290**; **0** under `tests/fixtures/**`; remainder G2 snapshot **258** + G3 `.pytest-tmp` **32** (other streams) |
| 17:33:23Z (same run) | `sha256sum …/validator.py`; `git diff --check`; `git status --porcelain -- plans/phase6-c5-validator`; `git diff --name-only` on `results-s40.*` | sha **unchanged** `dd53cb10…026632`; diff-check **0**; only ` M tests/build_fixtures.py`; results files untouched |
| 17:33:43Z (birth) | rev-1 report authored (its `17:40Z` header false — corrected in this rev) | — |
| 17:38:16Z / 17:40:08Z / 17:42:01Z (reviewer §2/§4) | reviewer independent `git diff --check`; isolated 94/94 re-run 17:39:36–37Z; final fresh checker 17:41:29–31Z rc 2 / 290, fixtures 0, added 0 | 0 / 0 / 2 |
| 17:46Z (session) | this correction edit (report-only) | — |

## 4. Finding counts before → after

Fixture findings: **8 → 0** (directories removed; regenerated fixtures live only under the external root).
Suite: **94/94 PASS** (identical before and after the move). Strict-gate total 298 → 290; remaining RED
belongs exclusively to G2 (retirement pending) and G3 (retirement pending) — absolute gate stays correctly
RED until those streams land.

**Only-allowed-files statement:** changed by this task = `tests/build_fixtures.py` + this report; removed =
untracked `tests/fixtures/**`. No commit/push/tag; no checker/validator/prep/manifest/summary edits.

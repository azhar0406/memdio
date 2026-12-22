# Review — C6 validator fixture relocation (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Authority:** closed vote **v1797787142 B**  
**Report reviewed:** `plans/work-p6-c6-fixture-s40.md`

Read-only implementation review. This review file is the new repository output for this task; generated
fixtures, isolated copies, and checker logs are external under `/home/node/tmp/opencode/`. One broken example
link in this reviewer's earlier `plans/review-p6-c6-g1-s40.md` was corrected by the reviewer during freshness
testing; that is not developer or stream scope and is explained below. The fixture implementation, guard,
isolated suite, removal safety, checker closure, and scope all pass. The sole required correction is the
report's inaccurate UTC evidence.

## 1. Fixture relocation and fail-closed guard PASS

`plans/phase6-c5-validator/tests/build_fixtures.py` now resolves the base in the approved order:
`C5_FIXTURE_ROOT` → `TMPDIR` → `/home/node/tmp/opencode`, with the generated tree at
`<base>/c5-validator-fixtures-s40`. `_repo_root()` walks ancestors for `.git`; `_fixture_root()` resolves the
candidate and raises `RuntimeError` at import when it equals or lies under the repository root.

Independent file-path import at **17:39:36Z**, with `C5_FIXTURE_ROOT` set to an in-repository review path,
returned the expected nonzero exit and exact failure:

```text
RuntimeError: fixture root /home/node/work/memdio/.review-c6-fixture-inside/c5-validator-fixtures-s40
is inside repository scope /home/node/work/memdio
inside_guard2_exit=1
inside_root_not_created=0
```

The root was not created. An external-root import at 17:39:04Z returned 0, resolved outside the repository,
and did not generate anything merely on import. During the isolated suite, the actual generated tree was
`/home/node/tmp/opencode/review-p6-c6-fixture-tmp.gRnbqH/c5-validator-fixtures-s40`, external to the scanned
repository. The repository path `plans/phase6-c5-validator/tests/fixtures/` remained absent afterward.

The report's `/home/node/tmp/c5-validator-fixtures-s40` statement is also consistent with the developer
environment's `TMPDIR=/home/node/tmp`; that external directory exists with birth/mtime around 17:33:20Z.

## 2. Unchanged runner/validator and isolated suite PASS

`run_tests.py` is unchanged (`git diff --quiet` rc 0), SHA-256
`67b2a0dbcba95693aee12f6c4a878a0ba01494c5ac75c6cc6aa567f5cf9f7083`. It still imports `FIXTURES` and
uses the relocated tree without runner edits. `validator.py` is byte-identical at the required hash:

```text
dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632  plans/phase6-c5-validator/validator.py
```

A fresh copy was made at `/home/node/tmp/opencode/review-p6-c6-fixture-iso.6uxdTr`; ancestor probing returned
`nearest_parent_git=none`. The copied validator and runner hashes match the repository. With `TMPDIR` set to
the fresh external directory above, the actual run at **17:39:36–17:39:37Z** produced:

```text
Total: 94  Passed: 94  Failed: 0
All tests PASSED
suite_exit=0
external_fixtures_created=0
repo_fixtures_still_absent=0
fixtures_external_to_repo=0
```

## 3. Removal safety, checker closure, and scope PASS

Both `git ls-files plans/phase6-c5-validator/tests/fixtures/` and `git ls-tree -r HEAD` over that path return
**0 paths**. Thus the removed generated tree was untracked only; no tracked deletion occurred. The tracked
`results-s40.json` and `results-s40.md` files also have no diff.

The report's before/after JSON files parse with the unchanged checker parser:

- before: **298 findings**, exactly **8** under `plans/phase6-c5-validator/tests/fixtures/**`;
- after: **290 findings**, **0 fixture findings**, with 258 G2 + 32 G3 residuals;
- after versus before: **8 removed / 0 added**.

The final independent checker command at **17:41:29–17:41:31Z** was:

```text
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_relative_links.py --root . \
  --json /home/node/tmp/opencode/review-p6-c6-fixture-fresh2.json
OK=597  WARN=0  FAIL=290
fresh2_checker_exit=2
```

Final JSON SHA-256 is `fb0ca4070aebce0de31f83add43ddff6b9f8d018a6f207aff06d38b1110c1cf3`. Its raw
broken set is exactly equal to the report's after set, has **0 fixture findings**, and versus before has
**8 removed / 0 added**. Residuals are only **G2=258 + G3=32**, so rc 2 remains truthful RED.

An intermediate fresh run at 17:40:08Z found one additional `target` link at line 54 of this reviewer's
previous G1 review, caused by an inline-code example that used insufficient backtick fencing. Correcting only
that prior review artifact removed the reviewer-introduced finding; the final run above then matched the
developer's after JSON exactly. No developer file was changed to obtain closure.

Scoped status for this stream is exactly:

```text
 M plans/phase6-c5-validator/tests/build_fixtures.py
?? plans/work-p6-c6-fixture-s40.md
```

The helper has one normal-context diff hunk, as reported. `run_tests.py`, `validator.py`, checker, signed
manifest, summary, and approved prep remain unchanged; current prep SHA is still `bcdf9ea9…9794`.
`git diff --check` returned **0** at 17:38:16Z, 17:40:08Z, and 17:42:01Z.

## 4. Required change — correct the report's UTC evidence

The substantive command results and exit codes are accurate, but the report's UTC statements are not:

- Report line 3 declares **UTC 2026-12-20T17:40Z**.
- Filesystem birth and modification timestamps both place report creation at **2026-12-20
  17:33:43.912Z**. It could not have been authored at its declared 17:40Z time.
- Supporting artifacts agree with a roughly 17:30:46–17:33:43Z execution window: before JSON 17:30:46Z,
  external generated fixtures 17:33:20Z, after JSON 17:33:23Z, and report 17:33:43Z.
- The command tables are headed “UTC-step” but use labels such as `capture`, `cleanup`, `isolated suite`,
  and `after-check` instead of actual UTC values, so they do not repair the inaccurate header.

Correct the header to a truthful report time and replace the non-UTC step labels with accurate timestamps
(or clearly label them as ordering-only and supply a separate accurate command-time ledger). No change to
`build_fixtures.py`, `run_tests.py`, `validator.py`, generated fixture placement, or checker policy is needed.

## 5. Independent evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| external root import and initial guard setup | 17:39:04Z | 0 | external root accepted; no import-time generation |
| corrected file-path in-repo guard probe | 17:39:36Z | expected 1 | RuntimeError at import; inside root not created |
| isolated suite `/home/node/tmp/opencode/review-p6-c6-fixture-iso.6uxdTr` | 17:39:36–17:39:37Z | 0 | 94/94 PASS; no parent `.git`; external fixtures generated |
| before/after report JSON parser and identity comparison | 17:40Z | 0 | 298→290; fixture 8→0; added 0 |
| intermediate fresh checker | 17:40:08–17:40:10Z | 2 | 291; extra finding isolated to reviewer-owned prior G1 review, then corrected there |
| final fresh checker and identity comparison | 17:41:29–17:41:31Z | 2 / identity probe 0 | 290; fixtures 0; added 0; exact after-set match |
| tracked fixture inventory, scoped status, protected diffs | 17:38–17:42Z | 0 | 0 tracked fixtures; only helper + report; runner/validator/checker unchanged |
| report birth/mtime versus declared UTC | 17:42:01Z | 0 | actual 17:33:43Z versus declared 17:40Z — correction required |
| `git diff --check` | 17:38:16Z / 17:40:08Z / 17:42:01Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED.** The relocation implementation is correct and fully verified: external fixture
creation, fail-closed in-repo guard, unchanged runner and validator, isolated 94/94 PASS, untracked-only
removal, zero fixture findings, zero new broken triples, narrow scope, and clean diff. The only blocker is the
report's false 17:40Z header and non-UTC command-step labels. Correct that report evidence; no implementation
changes are required.

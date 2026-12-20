# Review — Phase 6 C3 link checker v2 (s34)

**Verdict: CHANGES_REQUESTED.** Reviewed `scripts/c3_link_gate.py`, `tests/test_c3_link_gate.py`, and
`plans/report-p6-c3-link-checker-s34.md` against `plans/work-p6-c3-link-checker-v2-s34.md`.
Only this review and external temporary test outputs were added; no deliverable was edited and no move
is authorized.

## Verified passes

- The wrapper imports `scripts/check_relative_links.py` and calls its `check_root`; it does not fork the
  parser/resolver. The sanctioned parser and its existing tests have no tracked diff.
- Script SHA-256 matches the report:
  `400e3352e1a8f2f716a321b9f5096f892f0d2362801cdfbf1755fce5ffd578c7`. `py_compile` passes; `--help`
  documents both modes and exit codes; invalid root and invalid mode independently return 3.
- With a root-owned temporary directory, the test suite gives **9 passed in 0.04s**. Covered behavior
  includes strict FAIL/WARN rejection, archive-candidate downgrade, live FAIL rejection, physical
  `plans/archive/` precedence, and absent-manifest live handling.
- Fresh acceptance reruns reproduce the reported result (only the drifting scan count changes):
  - strict: exit **2**, 7,612 scanned, 986 links, OK=594, WARN=0, FAIL=392;
  - archive-warn: exit **2**, OK=594, WARN=6, FAIL=386, live_fail=386,
    archive_downgraded_warn=6, manifest_rows=6009.
  JSON totals and broken-list partitions are internally consistent. Two immediate strict runs were
  byte-identical. The original strict/archive JSON SHA prefixes in the report match the full hashes.
- A custom precedence fixture confirms physical `plans/archive/` overrides a contradictory KEEP LIVE
  manifest row; a nonexistent manifest leaves a broken root document as live_fail=1/exit 2.
- The report correctly says the repository gate is red; making it green or reclassifying documents is
  outside this task. `git status --porcelain -- plans | rg -v '^\?\?'`, tracked diffs, and the staged
  diff are empty. HEAD remains `ef144c1a…`; `plans/archive/` still contains only
  `CONSOLIDATION-SUMMARY.md`. No move/stage/commit was found.

## Required changes

### 1. Fix native-WARN source attribution in archive-warn mode

`scripts/c3_link_gate.py:149-151` initializes `live_warn = result.warn` without checking each finding's
source. Only FAIL findings are subsequently classified by `is_archive_source` (`:156-169`). Therefore a
sanctioned native WARN from an archived source is falsely reported as a live warning.

Independent fixture:

```text
plans/archive/x.md: [warn](/docs/history/legacy-plans/missing.md)
```

In archive-warn mode this returned exit 0 and total WARN=1 (both correct), but
`live_warn=1, archive_downgraded_warn=0` (incorrect attribution). A root `README.md` native WARN returns
the same live_warn value, demonstrating that archive and live native WARNs are not distinguished.

In archive-warn mode, classify native WARN findings by source too: `live_warn` must count only
non-archive sources, while native archive WARNs and downgraded archive FAILs must be represented as
archive warnings. Preserve the documented exit rule (live WARN alone does not fail archive-warn), total
WARN accounting, and physical-path precedence. Add tests for both native archive-source WARN and native
live-source WARN; include manifest-classified archive coverage if a separate archive-native count is
introduced.

### 2. Record the actual pytest environment needed for the claimed command

Report `:19` records only
`PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q tests/test_c3_link_gate.py` -> 9 passed.
Running exactly that command in this environment returned **9 errors before test execution**:
`TMPDIR=/home/node/tmp`, and pytest rejected `/home/node/tmp/pytest-of-root` because it is owned by
`node:node` while the current user is root. No test failed on its assertions.

The following independently passed all 9 tests:

```bash
mkdir -p /home/node/tmp/opencode/c3-link-gate-review-s34/tmp
TMPDIR=/home/node/tmp/opencode/c3-link-gate-review-s34/tmp \
  PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q tests/test_c3_link_gate.py
```

Update the report with the actual environment override used for the claimed 9-pass run (or record both
the environment error and corrected command). Keep the acceptance evidence reproducible rather than
silently omitting a required environment input.

### 3. Resolve the report's contradictory `--manifest` contract

Report `:16` says `--manifest` defaults off and `:23` includes absent-manifest behavior, but `:37` says
it is “required for archive-warn.” The implementation makes it optional, and
`test_manifest_absent_treats_all_as_live` relies on that. Correct the report to state one contract:
`--manifest` is optional but needed for manifest-based ARCHIVE CANDIDATE downgrades; without it (or when
it cannot be read), those rows are not downgraded and broken non-physical-archive links remain live
FAILs. Physical `plans/archive/` handling still applies. No CLI tightening is requested by this review.

## Gate after fixes

Re-run `py_compile`, the documented 9+ tests with the recorded temporary-directory environment, both
acceptance commands, and no-move checks. The existing red repository-wide gate is expected and is not a
reason for this requested change; the blockers are incorrect WARN attribution and inaccurate evidence.

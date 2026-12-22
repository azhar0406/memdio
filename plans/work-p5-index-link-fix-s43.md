# Work: index link-syntax neutralization (document + verify) — s43

Phase: s43 — document & verify a **pre-existing, uncommitted** 9-line change to
`plans/work-p5-master-evidence-index-s24.md`. Did NOT author or modify it.
Only new file written: `plans/work-p5-index-link-fix-s43.md`.

## What changed and why
9 index excerpt rows carried markdown links `[Label](URL)` whose targets live
in a missing/excluded archive dir
`.cao-tasks/20261205-phase0-resume/...`. Under the strict link gate these
targets are unresolved, so the index fails (FAIL=15). The working-tree change
neutralizes the markdown link syntax on those cells — converting
`[Label](URL)` to `` `Label` (`URL`, transient session artifact) `` (code
spans + a trailing note), so the relative-link gate no longer follows them
(OK=556 FAIL=0). All other columns — Path, Size, MTime, Header, Exit, ID/Hash —
and all prose are byte-identical.

## Exact 9 changed line numbers (new side, 1:1 `c` in-place changes)
769, 776, 874, 1155, 1162, 1279, 1968, 1975, 2073

## Transformation (one representative cell per kind)
- `[Pull and archive](../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#...)` → `` `Pull and archive` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#...`, transient session artifact) ``
- `[E3 ruling](...) · [Harness recheck](...) · [Phase-plan threshold](phase-plan.md#L61) · [Runbook verdict](...)` → all `.cao-tasks/...` links code-spanned; `[Phase-plan threshold](phase-plan.md#L61)` (link to a *present* file) kept as a real markdown link.

## Mechanical proof (old via `git show HEAD:...`, new = working copy)
- `diff` (byte-exact): 9 `<` / 9 `>`, hunk map `769c769, 776c776, 874c874, 1155c1155, 1162c1162, 1279c1279, 1968c1968, 1975c1975, 2073c2073`.
- For each of the 9 lines, common-prefix AND common-suffix are byte-identical
  (`prefix-identical=True, suffix-identical=True` for all 9), so the only
  differing region is the link cell. Size/hash/timestamp/other columns/text
  unchanged.
- Link-token scan: OLD cells carry `../.cao-tasks/20261205-phase0-resume/...`;
  NEW cells drop the `[...](...)` syntax; `[Phase-plan threshold](phase-plan.md#L61)` survives.

## Commands / UTC / exit codes
- `bash scripts/phase5_verify.sh` (default run) START 2026-12-21T04:44:19Z
  END 2026-12-21T04:45:08Z, EXIT=0, `RESULT: PASS` (1 criterion NOT PROVEN).
- `python3 scripts/check_relative_links.py --root . --strict` → rc=0
  `Scanned 7647 Markdown files, 556 relative link(s). OK=556 WARN=0 FAIL=0`
- `python3 scripts/c3_link_gate.py --mode archive-warn` → rc=0
  `OK=556 FAIL=0` (live_fail=0 live_warn=0 archive_downgraded_warn=0).
- `git diff --numstat -- plans/work-p5-master-evidence-index-s24.md` → `9 9`
- `git diff --check` → rc=0

## Pre-existing diff preserved
The 9-line index change was already present when this work started (it is what
makes the strict gate green). It was left byte-for-byte unchanged.
`git diff --numstat` = `9 9` confirmed before and after.

## Files changed by this work
- Added: `plans/work-p5-index-link-fix-s43.md` (this file).
Pre-existing entries untouched (not authored by this work): `plans/work-p5-master-evidence-index-s24.md`
(the 9/9 change, preserved), `memdio-issues.md`, `status.md`,
`plans/release-readiness-s42.md`, `plans/review-release-readiness-s42.md`,
`plans/work-p5-c15-rerun-s27.txt`, `plans/work-p6-c7-release-cut-read-s34.md`,
`plans/work-p6-c7-release-cut-task-s34.md`, `tmp/`.

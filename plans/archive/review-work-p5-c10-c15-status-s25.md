# Review — P5 criteria 10 and 15 status refresh (session 25)

**Verdict: CHANGES_REQUESTED**

**Review capture:** 2026-12-17, branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Reviewed plan SHA-256:
`dc4a5dbe4d3204c50c22079b4de9fb4ec38eba170aeb7973e5f7c0d783a5d1e4`.
The review used read-only file/Git inspections and the stated grep/diff/Python checks. No test suite,
build, benchmark, network call, or Git mutation was run. This review file is the only file written by
this review.

## Required change

### RC-1 — Correct the `PARITY.md` provenance and narrow the unchanged-since-capture claim

Affected text: plan lines 11–12 and 43–44.

The plan says that `PARITY.md` and `tests/` were last changed by `dfdef82`, and repeats that
`dfdef82` is the last commit touching both. That is not true for `PARITY.md` when the paths are
checked independently:

- `git log -1 -- PARITY.md` returns `df4d6f96a9e5918fc728aa2c8a31012bd7d2c1d7`
  (`2026-12-13T01:03:19+05:30`, `ci(parity): 16-cell parity workflow, byte_parity step and local verify script`).
- `git log -1 -- tests` returns `dfdef82edec067880cca8b6592adbfaa01eddc3f`
  (`2026-12-17T08:28:07+00:00`). `dfdef82` is only the latest commit for the combined path set, not the
  last change to each path.

The heading-level assertion “Inputs unchanged since the evidence capture” is also not established by
the cited Git facts. Both evidence timestamps are from 2026-12-16, while `dfdef82` is from
2026-12-17 and its diff modifies the in-scope files `tests/test_loader_pipeline_parity.py`,
`tests/test_native_python_byte_parity.py`, and `tests/test_parity_native_locator.py`. This does not
invalidate the fresh reruns, but it does not prove identity with the December 16 input contents.

**Required correction:** report the two last-commit IDs independently, remove or appropriately narrow
“unchanged since the evidence capture,” and replace the line 43–44 parenthetical with a true statement.
A supported formulation is that the current `PARITY.md`/`tests/` worktree is clean, the current checks
were rerun successfully at `e1b9066`, and `git diff --quiet dfdef82 -- PARITY.md tests` exits 0. Do not
infer historical byte identity with the evidence-capture inputs from the combined `git log` result.
Line 79's narrower “unchanged since `dfdef82`” assertion is supported by that empty diff and need not
be retracted.

## Independently reproduced checks and verdicts

### Criterion 10

- The exact criterion command at `plans/phase5-exit-criteria.md:14` matches the quoted contract and is
  marked **Local-only**.
- The full inverted pipeline exits **0**. The pre-filter grep exits **0** with exactly the two quoted
  matches, at `PARITY.md:20` and `PARITY.md:46`; both contain `DSP`. There are no matches in the scoped
  parity test files or `tests/test_codec_parity_matrix.py`.
- The four expanded `tests/test_*parity*.py` files are exactly those listed in the plan.
- `phase5-results/c10-no-pymc-grep.txt` is **447 bytes**, is clean in the worktree, and was added by
  `dfdef82`. Its command, grep/bash versions, host/timestamp fields, exit 0, and empty-output record
  match the plan's description.
- The cross-reference to `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §2 is correct and agrees with
  this result.

Accordingly, **PASS (local)** for C10 remains correct; only its provenance wording requires correction.

### Criterion 15

- The criterion at `plans/phase5-exit-criteria.md:19` requires filename set equality and no
  “approximate parity” wording, and is marked **Local-only**.
- The quoted shell `diff` command exits **0**, with four names on each side. The evidence-file Python
  form prints `missing ... []`, `extra ... []`, and `SET EQUALITY: PASS`.
- The forbidden-wording grep exits **1**; the stricter `approximate|approx` grep also exits **1**.
- Both sets contain exactly `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
  `test_native_python_byte_parity.py`, and `test_parity_native_locator.py` under `tests/`.
- `phase5-results/c15-parity-doc-set-equality.txt` is **2,342 bytes**, is clean in the worktree, and was
  added by `dfdef82`. Its commands, Python/grep versions, timestamp, set output, exit codes, and PASS
  verdict match the plan's description.
- The cross-reference to `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §4 is correct and agrees with
  this result.

Accordingly, **PASS (local)** for C15 remains correct; no command or set-equality correction is needed.

## Remaining claims checked

- The branch, full HEAD, clean `git status --short -- PARITY.md tests`, evidence sizes, evidence commit,
  evidence timestamps, and current tool versions were checked against live files/commands.
- The summary exits accurately reflect the reproduced C10/C15 checks.
- The statement that this local refresh does not evidence C13 or C16 is correct. The parenthetical C13
  status is consistent with `plans/work-p5-c13-ci-status-s25.md:95-105`, whose time-scoped verdict is
  **NO** green Parity run. Nothing in the reviewed plan waives a gate.
- Historical statements about which read-only commands the author ran and which file was the author's
  sole write are attestations rather than independently reconstructible file facts. Current Git status
  is consistent with no edits to the scoped inputs or evidence files; this review found no additional
  correction arising from those attestations.

Approval is blocked only by RC-1. The C10 and C15 local PASS verdicts themselves are supported.

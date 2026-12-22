# Review — P5 C13 CI evidence (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct authorization and closing conditions (`plans/work-p5-c13-ci-evidence-s26.md:137–152,194–196`). The current tip is not established as the approved capture SHA: `plans/work-p5-c13-blockers-s26.md:42` records A1 unmet, and the recipe requires a separately approved full SHA (`plans/work-p5-c13-capture-recipe-s24.md:24`). A green run alone does not make complete capture possible: include or explicitly cross-reference the credential, complete matrix/step and artifact checks, real logs, independent validation and other acceptance gates at recipe `:107–124`.
2. Fix the artifact names at `:97`: the workflow uses `ubuntu-latest` and `macos-latest`, not `ubuntu` and `macos` (`.github/workflows/parity.yml:35,213`).
3. Correct the capture window (`:10,61,84,185,201–203`): the saved all-runs response supporting the 31-row branch claim is timestamped 13:43:09Z, after the stated 13:42:07Z cutoff. Expand the window or separately timestamp that observation. Describe the 30-versus-31 discrepancy as unexplained; the data do not establish a GitHub filter artifact as its cause.
4. Bound the absence claims (`:27–30,99–110,199–200`). The searches establish absence of the specified names and capture paths in the searched scopes, not all conceivable differently named C13 records. History/object searches use particular path patterns, not every possible file or archive identity. Worktree absence can change through untracked files without a later commit; distinguish it from the immutable HEAD tree.

## Verified

The saved API responses support zero successful runs, two completed failures and a queued HEAD run with eight successful Ubuntu and eight queued macOS jobs at capture. The specified local evidence paths and capture directory are absent in the current worktree and HEAD. No source or Git state was changed; no CI dispatch or benchmark was run.

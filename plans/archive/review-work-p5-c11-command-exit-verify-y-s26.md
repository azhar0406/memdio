# Review — P5 C11 command/exit verify Y (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c11-command-exit-verify-y-s26.md` (4,383 B / 104 lines; SHA-256
`5f55ee0ecce6b500cdf4acddf81562374e1d7a2ba2b441e075dcb501310cec4f`) against the live evidence,
criterion text, Git metadata, and direct read-only shell/grep behavior. The requested quotations are
exact, but three explanatory/status claims require correction.

## Required changes

1. **Correct the L9 description at report `:25`.** Evidence L9 is the nonblank result line
   `    (no output — empty match set)`, not a “trailing empty line.” The file ends with one LF after
   that text, not two. The report's own count at `:74` is correct: the sole blank line is L6.

2. **Remove or correct the exit-code “Factual note” at report `:83–88` and its caveat at `:103–104`.**
   The recorded command begins with shell `!`, which negates the pipeline status; it does not need
   grep's `-v`. With the pattern absent, plain `grep -n 'except ImportError' memdio/core/encoder.py`
   returns 1, while the actual `! grep …` command returns **0** with no output. Thus the evidence's
   recorded exit 0 is consistent, and this also matches `plans/phase5-exit-criteria.md:15` verbatim.

3. **Correct the workspace-wide status assertion at report `:92–95`.** Raw `git status --porcelain`
   could not show only ` M status.md`: this report itself is untracked, and `memdio-issues.md` was
   modified at 16:03:02Z, before this report's 16:05:27Z capture. Use a scoped statement that the C11
   evidence file remained tracked/clean and was not edited by this task, without claiming the whole
   shared worktree had only one modification.

## Independently verified

The evidence is tracked and clean, **399 B / 9 LF-terminated lines**, SHA-256
`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, Git blob
`004f8a83f6d800016d71de4d8e8e76616075dcbd`. The full nine-line quotation and all three requested
fragment blocks reproduce the evidence exactly after removing line-number prefixes. Counts of one
command, one exit line, one output header plus one result, and one blank L6 are correct. The current
encoder has no `except ImportError` match, consistent with the empty output.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.

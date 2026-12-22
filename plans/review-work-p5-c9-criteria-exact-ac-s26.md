# Review — P5 C9 criteria exact AC (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c9-criteria-exact-ac-s26.md` (4,476 B / 80 lines; SHA-256
`91de8edaae5080e5f3b2252a5aa602092d7a15fe314c2e8fad2a8fc3d360e823`) against the live criterion,
proof command, scope records, C11 evidence, and Git metadata. This supersedes the prior approval, which
checked only that the C11 file existed and missed its unrelated command.

## Required changes

1. **Remove or correct the cross-reference at report `:62–63`.** Task
   P5-C11-COMMAND-EXIT-VERIFY-Y-S26 does **not** reference this numeric-tolerance grep. Its evidence L2
   is `! grep -n 'except ImportError' memdio/core/encoder.py`, the criterion-11 ECC guard. Do not describe
   it as the same criterion-9 command; cite a genuine criterion-9 reference or omit the note.

2. **Rewrite the status/read-only paragraph at `:67–70`.** Raw `git status --porcelain` also lists
   untracked files, including this report, so it does not show “only” the two tracked modifications.
   “No file was created” also contradicts “The only new artifact is this report.” Scope the status claim
   to tracked files and state that no pre-existing file was modified; only the report was created.

## Independently verified

Criterion 9 is exactly the quoted L13. It has **580 characters / 582 UTF-8 bytes excluding LF** and 583
bytes including LF, with exactly one em dash and no trailing whitespace; unlike criteria ending in bold
scope tags, this line really does end in `.` then LF. The source is **6,116 B / 29 lines**, tracked and
clean, SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, blob
`b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`.

The verbatim negated proof command returns **0 with no output** on the current file set.
`tests/test_rust_dsp_cross_language.py:237` contains the stated divide-by-zero guard, and
`decisions.md:162` records precisely this criterion-9 exclusion and rationale. The structural summary and
all numeric/encoding claims are otherwise accurate.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was replaced. `memdio search` succeeded.

# Review — P5 INDEX C15 row (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-index-c15-row-s26.md` (5,909 B; SHA-256
`415989935758c57ee6a55d5d4c4540388870198543e5b02b592485cef1d44908`) against the live INDEX,
C15/C8/C10 artifacts, evidence plan, and Git metadata.

## Required changes

1. **State the complete plan contract at report `:47–55` (and the conclusion's reference to it).**
   `plans/phase5-ci-evidence-plan.md:73–75` requires **four** opening items: exact command, tool
   version, host OS, and UTC timestamp. The report's table lists only the latter three and then says
   “All three plan-S3 header fields.” Add the exact commands at evidence `:1–22` (including the
   run-from directory) and describe all four fields. The conclusion that the header is complete is
   still correct; the INDEX's specific tool/host/UTC complaint is false.

2. **Remove C8 as an example of the same stale labeling at `:78–81`.** `INDEX.md:18` says C8 is
   **PRESENT**, paired with C3, and has a **“Proper evidence header”**. It does not say `Untracked` or
   `INCOMPLETE HEADER`, and the live C8 file indeed carries commands, UTC, host, and versions. C10 at
   `INDEX.md:20` is a valid example of the stale untracked/incomplete-header pattern; C8 is not.

3. **Correct the status-output claim at `:85–86`.** Raw `git status --porcelain` includes untracked
   reports, so it cannot accurately be described as showing only ` M status.md`. Use the qualified
   tracked-only statement, e.g. `git status --porcelain --untracked-files=no` showed only
   ` M status.md` at capture, and state that **this task** wrote only this report. The later
   `memdio-issues.md` modification (16:03Z) postdates capture and is not a required retroactive edit.

## Independently verified

- INDEX `:25` is quoted exactly. The C15 artifact is **2,342 B / 41 lines**, SHA-256
  `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, tracked as blob
  `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, clean, with last commit `dfdef82` at 08:28:07Z and the
  stated subject.
- Tool version, host, and UTC appear exactly at evidence `:23–25`; exact commands appear at `:1–22`.
  Both-direction `missing`/`extra` outputs are empty at `:31–32`, PASS is at `:33`, and the
  forbidden-wording output/exit at `:36–38` is accurately described.
- The two primary mismatches are therefore correct: INDEX's **Untracked** and **INCOMPLETE HEADER /
  missing tool-host-UTC** labels are stale. The filename and content assertions need no correction,
  and changing the row to `PRESENT` is a reasonable out-of-scope follow-up.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations
were performed. Only this review file was written.

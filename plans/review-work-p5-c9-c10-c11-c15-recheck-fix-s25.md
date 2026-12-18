# Review — P5 C9/C10/C11/C15 recheck fix (s25)

**Verdict: CHANGES_REQUESTED**

## Required change

- **Make the C15 set check error-aware** (`plans/work-p5-c9-c10-c11-c15-recheck-fix-s25.md:67–70,224–241,280–286`). `diff` sees only its process-substitution outputs; its exit 0 does not establish that `ls`, `grep`, `xargs` or `sort` succeeded. For example, with both inputs missing, the displayed diff can compare two empty streams and exit 0. The block also contains no readability check despite reporting one. Supply executable input/readability and nonempty glob checks and independently capture/check the producer statuses before using `diff`; or explicitly describe the existing command as comparing outputs only and provide a separately validated proof. This does not invalidate the observed four-name comparison when inputs are present.

## Verified

The prior review's command-escaping, C10 pipeline, C15 raw-record, and C11 conditional-status corrections are substantially addressed. The C9 raw exit 1, C10 pipeline statuses 0/1, C11 raw exit 1, nine C15 records, filtered diff exit 0 and wording grep exit 1 reproduce. Both cited report sizes and SHA-256 hashes match. No tests, builds, benchmarks, source edits or Git mutations were performed.

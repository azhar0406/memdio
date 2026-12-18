# Review — P5 C10 evidence lines 1–9 (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

Correct `plans/work-p5-c10-l1-9-bm-s26.md:52,74–75`: distinguish the first grep from the filtered pipeline. In a live check, the first grep returns 0 with two DSP matches; `grep -v` returns 1 and the unnegated pipeline exits 1, making the negated command exit 0. The evidence records the latter result, not a first-grep exit of 1.

## Verified

All nine numbered lines match the evidence, including whitespace and the em dash; file size, hashes and snapshot copies match. No source or Git state was changed; no tests or benchmarks were run. Memdio search worked, but saving the review note failed twice because its database was locked.

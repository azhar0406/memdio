# Review — P5 C7 manifest diff AB (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct or define the “other c7 matches” counts and shared-plan claim.** The report gives 4 and 15 and says those are plans. Live manifest matching on `c7` finds 5 paths in s24 and 14 in final-s24: the four named C7/C4-C7 plan files plus `plans/work-p5-evidence-c7891015-s23.md` (and its nested copy in final-s24). If the intended filter is specifically filenames matching `*c7*.md` while excluding the broader `c789` evidence-plan name, state that filter and avoid the unqualified total-match counts. The current counts are reversed relative to the live token matches.
2. **Remove the causal “before the file existed” timing assertion or support it with creation evidence.** The manifests establish absence/presence at their respective captures, and the live file mtime falls between them; mtime alone does not establish when the file first came into existence. Rephrase as a temporal observation, not proof of creation after the s24 freeze.

## Verified

- C7 evidence counts are 0 in s24 and 1 in final-s24; the final manifest entry records the reported path, size (1,256), SHA-256, origin and mode. Its live file and final tree copy are byte-identical; no copy exists under the s24 tree.
- Both manifests contain 691 and 1,542 total entries respectively; their capture timestamps match the report. The four specifically named shared plan files have identical size/hash values across manifests.
- `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.

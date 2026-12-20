# Review — P5 C13 expected evidence K (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c13-expected-k-s26.md` (5,358 B / 91 lines; SHA-256
`688f9a984dea8e753e5e7572a14716a74728a8b717d6a059f57029ac866b2b7a`) against both cited plans.
The expected artifact inventory is correct; three quotation/citation statements need correction.

## Required changes

1. **Make the criterion quotation exact at report `:27–33`.** Live
   `plans/phase5-exit-criteria.md:17` begins `13. **CI parity matrix ...**`; it does **not** contain
   `**13.**`. The report adds bold markers around the criterion number while saying the full text is
   quoted above. Remove those added markers (line wrapping alone is fine) or label the excerpt as
   reformatted rather than a full verbatim quotation.

2. **Correct the gap-note citation at report `:61`.** The quoted gap note spans
   `plans/phase5-ci-evidence-plan.md:85–87`: the job-list requirement is L85–86, but the concluding
   `c13-parity-ci-run.json is the evidence` clause is L87. Cite **85–87**, not 85–86.

3. **Qualify “sole CI evidence filename” at report `:68–69`.** The plan also names CI artifact paths
   for other criteria (`ci/<run-id>/byte_parity-<os>.log`, native parity logs, and the generic raw-log
   shape). What is unique is that C13 is the only **CI-produced criterion**, and
   `c13-parity-ci-run.json` is its sole criterion-named primary evidence file in the naming summary.
   Use that narrower wording; the current broad phrase also sits awkwardly beside the report's own
   three-artifact list.

## Independently verified

- Criterion 13 is at exit-criteria L17, names the parity workflow and latest-run command, and itself
  names no evidence filename. The evidence plan marks 15 other criteria Local-only and C13 as the one
  CI-produced criterion at L36/L43–48.
- The three expected shapes are correctly identified:
  `phase5-results/c13-parity-ci-run.json` (L36/L66),
  `phase5-results/ci/<run-id>/matrix-jobs.json` (L36), and
  `phase5-results/ci/<run-id>/*.log` (L18/L70, 90-day artifact convention). The workflow-authorship
  caveat at plan L3–4 and the job-list evidentiary role are also accurately described.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.

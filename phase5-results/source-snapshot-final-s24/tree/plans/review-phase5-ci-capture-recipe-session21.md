# Criterion 13 CI capture recipe review

**CHANGES_REQUESTED**

1. **Pin the intended new run and commit before declaring success.** `plans/phase5-ci-capture-recipe.md:98-109,256-258` deliberately skips newer in-progress runs and accepts the latest older completed success, with no check of `head_sha`, push/run ID, or requested minimum creation time. This can record stale pre-fix CI as evidence for the next run. Require an explicit expected pushed SHA (and/or run ID or capture baseline) and fail until its run has completed successfully; verify the SHA and selected attempt in the saved evidence. Synthetic reproduction: an old completed successful run plus a newer in-progress run exits 0 and selects the old run.

2. **Validate actual parity step execution per job.** `plans/phase5-ci-capture-recipe.md:125-150` checks job names and overall conclusions only. A job can succeed with `Parity pytest` skipped; all 16 can then satisfy the recipe without running parity. The audit requires that step to run (`plans/phase5-ci-workflow-audit.md:190-194`). Require a completed, successful `Parity pytest` step in every matrix job (and the red-leg step in its designated cell), and record these checks in the evidence. Synthetic reproduction: 16 successful job objects with skipped `Parity pytest` steps produce PASS.

3. **Prevent stale/partial evidence being mistaken for a new capture.** `plans/phase5-ci-capture-recipe.md:197-209,228-230` writes directly to the final path before the final verification; on a failure before writing, an older successful file also remains in place. Write to a unique temporary file, validate it fully and atomically rename on success; clearly remove or mark prior evidence stale at start (or require a new run-specific filename), so a failed invocation cannot leave a seemingly current artifact.

Verification: extracted copy-paste block passes `bash -n`; ran the actual selection and job-validation Python blocks with isolated synthetic data demonstrating both false-positive cases above. No source edits, pushes, benchmarks or network actions were performed in this review.

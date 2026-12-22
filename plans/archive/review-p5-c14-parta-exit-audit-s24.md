# Review — P5 C14 Part A exit audit (s24)

**Verdict: CHANGES_REQUESTED.** The audit correctly identifies the original fail-open defect and its proposed `sys.exit(1)` closes the assertion-to-process-status gap. One inconsistency remains in the proposed snippet's evidence-path claim.

## Verified

- `plans/work-p5-c14-repro-recheck-s24.md:47–59` computes a PASS/FAIL JSON verdict but ends without a nonzero exit when `fail` is nonempty; therefore `PART_A_EXIT=$?` can be 0 with a FAIL verdict.
- The Part A audit names that exact weakness and documents both a real PASS and controlled synthetic-failure path. The saved fixed/failure scripts include `sys.exit(1)` after writing the JSON.
- The live CLI values are accurately stated: help returns 0; `aggregate` is rejected with exit 2 and the expected message.

## Required change

1. **Make the proposed evidence destination match the durability claim** (`plans/work-p5-c14-parta-exit-audit-s24.md:64–74, 96–114`). The prose says the snippet writes to an approved durable evidence path and that the artifact survives both paths. But the snippet redirects stdout to `/tmp/opencode/c14_cli.json`; `EVIDENCE` is assigned but never used, and the JSON-verifier hard-codes the same scratch path. Either wire one explicitly approved durable destination through the redirection/write and verifier, or label this strictly as a scratch-only fail-closed demonstration and remove the durable-evidence claims. Keep the PASS/failure exit behavior as implemented.

Read-only review. No source or evidence file changed; no benchmark was run.

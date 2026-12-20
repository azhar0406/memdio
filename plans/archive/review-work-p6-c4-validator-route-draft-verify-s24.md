# Review — P6 C4 validator-route draft verification (s24)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the Route 3 source and authorization assertions** (`plans/work-p6-c4-validator-route-draft-verify-s24.md:31–34,62`). The options note is expressly neutral; it sets out a fully specified and formally authorized supplement as an alternative, but does not rank it least recommended (`plans/work-p6-c4-validator-options-s24.md:2–6`). The draft's claim that the supplement is valid on plan-owner approval alone (`plans/phase6-c4-validator-route-draft-s24.md:73–79`) does not establish that the acceptance authority has approved the altered signoff rule. Report the note's actual conditional option and require the appropriate acceptance-criterion authority, formal reconciliation, and documented approval before substitution. Do not conclude the draft is wholly accurate or consistent without addressing this.

2. **Correct Route 2 write-scope and gate reporting** (`:25–29,38–43,58–62`). The two paths are proposals, not currently authorized; the draft itself requires explicit scope approval and permits other paths only if separately authorized (`phase6-c4-validator-route-draft-s24.md:61–71`). A0 assignment alone is not enough: path authorization, preparation and fixture evidence, independent review, acceptance, and the necessary plan amendment remain outstanding. Identify the draft's contradictory comparison-table wording “2 authorized paths” and “none beyond A0” / “A0” (`:83–89`) as a defect to reconcile, rather than declaring no drift and full factual accuracy.

3. **Distinguish HEAD from frozen working-tree bytes** (`:45–48`). The draft says the inputs are byte-exact “at the capture HEAD” while requiring current input hashes (`phase6-c4-validator-route-draft-s24.md:43–45`). In a shared worktree HEAD does not identify uncommitted content. Require captured actual working-tree hashes and input identity (including dirty state), preserve the exact bytes used by fixture/acceptance runs, and re-run when any relevant input, validator, authorization or fixture changes. Do not endorse HEAD alone as freezing inputs.

4. **Time-bound the missing-source claim** (`:11–14,54–56`). `plans/work-p6-c4-consolidated-fix2-s24.md` now exists as an untracked 177-line planning note; it was created after the verifier's 10:31 capture. Preserve the historical absence claim only as of that capture and explicitly reconcile the newer note's proposed corrected-validator-only route without treating that unreviewed note as authorization.

## Verified

- The approved intermediate checklist embeds the validator at `:161–231`; later rewrite reviews are CHANGES_REQUESTED. The consolidated-fix review requires choosing a consistent validator path, recorded role holders, independent review and authorized scope. The route draft expressly says no implementation or role assignment is authorized.
- The options note is present; both proposed standalone paths are currently absent. The validator and C4 gate remain blocked pending the relevant authorization, preparation, review, acceptance and other delivery gates.

No source, evidence or Git state was modified; no benchmark was run.

# Review — Phase 6 C4 execution checklist rewrite fix, session 24

**Verdict: CHANGES_REQUESTED.** The previous sequencing, validator limitations and full C4 scope are substantially better, but the new delivery gate leaves a dependency cycle and an unassigned validator prerequisite.

## Required changes

1. **Resolve link-remediation ownership without a C4/C6 cycle** (`plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142`). The checklist blocks C4 signoff on the strict link gate but says “link-fix plan/C6 owns remediation.” `plans/phase6-execution-plan.md:179–183,191` makes C6 read-only and dependent on C4 and C5; it cannot execute the checker/link fix needed to unblock C4 under the current DAG. Name an independent authorized pre-C4 owner and explicit scope, or require an approved plan/dependency/ownership change as a pre-execution gate; otherwise mark the gate blocked. Do not imply that C6 already has implementation authority.
2. **Make validator preparation and acceptance consistent and owned** (`:45–51,80–94,126–130`). The final gate requires a *corrected* validator, but §3 says modifying the validator is conditional and the original may be retained with manual checks. Choose an explicitly approved, non-circular path: assign an owner to produce, review and test the corrected validator before relying on it, or define the exact supplemental independent checks and fixtures under which the unmodified script can be used. State where the validator and fixture evidence may be written and require any ownership/scope authorization before edits. The positive/negative/access-error tests must precede using its result for C4 acceptance.

## Verified

E4 decisions/plan amendments now precede E1; the E3 owner is not presumed to be C5. The report correctly distinguishes P1–P8 limitations, enumerates the remaining ACTIVE items and requires a green link gate or authorized change, and records the corrected D5 simulation counts and historical authorization gap. No source edits, Git mutations or benchmarks were performed.

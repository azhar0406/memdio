# Review — Phase 5 exit-claims audit (developer 252f3df8)

Date: 2026-12-17  
Branch reviewed: `phase5-parity` at `64fae9b`  
Verdict: **CHANGES_REQUESTED**

## Blockers

1. **The assigned audit deliverable is absent.** The task required `plans/phase5-exit-claims-audit.md`; no such file exists. The worker's own delivery list names only `memdio-rs/tests/gen_parity_goldens.py` and `plans/work-golden-drift-fix.md` (`plans/work-golden-drift-fix.md:59-62`). Create the required audit and cross-check both requested documents against current tests, source files, and workflows, with a verdict and file:line support.

2. **The source edit is outside the task's read-only scope.** `memdio-rs/tests/gen_parity_goldens.py:457-482` adds stable-document/token comparison helpers and `memdio-rs/tests/gen_parity_goldens.py:494-516` changes `--check` semantics. The assignment allowed the audit report only, otherwise read-only. Revert this edit for the audit task or move it to a separately authorized generator-fix task; it cannot substitute for the missing audit.

3. **No exit-claims cross-check was delivered.** `plans/work-golden-drift-fix.md:19-57` records generator syntax/check runs only. It does not audit `phase5-report.md` or `phase5-results/local-evidence.md`. The required report must enumerate confirmed, inconsistent, stale, and unproven claims rather than only validating goldens. Examples that remain unaudited:
   - `phase5-report.md:3` says `main @ a4712d0`, while the reviewed branch is `phase5-parity @ 64fae9b`; the audit should classify this as a point-in-time/stale identification claim.
   - `phase5-report.md:31-34` omits local-only criterion 16, and `phase5-report.md:42` says only criteria 12/13 are unproven; compare this with `plans/phase5-exit-criteria.md:20`.
   - `phase5-results/local-evidence.md:284-293` still presents criterion-9 scope as needing an owner decision, although `decisions.md:161-162` supplies the amended ruling and `scripts/phase5_verify.sh:85-89` implements it.

## Technical verification of the out-of-scope golden patch

The golden change itself was independently checked and no technical blocker was found: two `--check` runs passed without changing the three golden artifacts; volatile host metadata and rustfmt-only differences were ignored; stable JSON/Rust mutations were detected; and the signal sidecar remained byte-exact. This does not cure the task-scope and missing-deliverable blockers above.

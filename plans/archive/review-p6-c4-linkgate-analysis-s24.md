# Review - P6 C4 link-gate/validator ownership analysis (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/work-p6-c4-linkgate-analysis-s24.md` (300 lines) against the two required changes in `plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` (CHANGES_REQUESTED) and the live tree. Read-only.

## RC1 - link-remediation ownership without a C4/C6 cycle: MET

- L1: checklist `:136-142` does say "link-fix plan/C6 owns remediation", while plan `:181` gives C6 "file set: none - read-only" and `:191` has `C4 -> C5 -> C6` - the cycle is real and exactly located.
- L2: `plans/phase6-link-fix-plan-s23.md:78-92` actually assigns every broken target to **C3**, not C6 ("single coordinated effort by C3") - the misattribution claim reproduces.
- L4: plan `:263` assigns a checker-config tweak (add `"venv"` to `SKIP_DIRS`) to C6, contradicting `:181` - reproduced.
- L3 (measured, not just cited): I reran the checker: 359 broken = 101 live + 258 snapshot; of the 101 live, **100** target `.cao-tasks/20261205-phase0-resume/*` (21 distinct) and **1** is the `phase3-wheel极matrix.md` typo at `plans/phase3-linux-targets.md:320` - matching the analysis exactly. `SKIP_DIRS` contains `.cao-tasks` (checker L29), so the walker skips a directory links still point into; the gate is unreachable by owned-doc edits alone.
- Resolutions R-L1 (named pre-C4 owner + scope) and R-L2 (authorized waiver) are options, not decisions - the analysis explicitly approves nothing (§4, §6.1).

## RC2 - validator preparation and acceptance consistent and owned: MET

- V1: checklist `:126-130` requires the corrected validator's exit 0, while `:88-94` makes modification conditional and permits retaining the original with manual checks - reproduced.
- V2: plan `:161-188` shows no chunk may write `scripts/`; I confirmed `scripts/` has only `check_relative_links.py`, `phase5_verify.sh`, `test_mac_runner_refusals.sh` - no validator file exists (it is embedded in `plans/phase6-c4-prep-s23.md`).
- V5: prep `:245` states P1/P2 use `lexists` and uncaught errors elsewhere may exit non-contract - the fail-open concern is grounded.
- The three-scenario self-test (`prep :252-270`: unapplied exit 1, applied exit 0, two drift injections exit 1) is correctly described as not covering positive/negative/access-error fixtures, so an exit 0 is insufficient.
- Resolutions R-V1 (named validator owner outside C4) and R-V2 (pinned embedded validator + enumerated manual checks) keep preparation and acceptance consistent; again proposed, not decided.

## Addendum

- `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` (22,112 B, 08:58:53Z) did exist at the analysis capture. The analysis's "unreviewed as of 09:03:06Z" was true then; a review has since appeared (09:27Z) - expected drift, and the addendum is explicitly a spot-check mapping, not a review. Its `WARN=100` reference matches fix2 `:126` (`FAIL=0`, `WARN=100` all `.cao-tasks` targets) and fix2's capture `531/0/359` matches `:78`.

## Notes

- Counts drift; the analysis stamps its measurement and treats the policy decisions as out of scope. No required changes.

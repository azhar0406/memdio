# P6 C4 Strict-Link Gate Audit (s24)

**Mode:** Read-only audit. No checker, plan, source, or evidence was changed; no checker run,
test, benchmark, or Git mutation was performed for this audit.

## Scope and source identity

The requested path `plans/work-p6-c4-consolidated-fix2-s24.md` does **not** exist. The existing
consolidated note is `plans/work-p6-c4-consolidated-fix-s24.md` (170 lines); this audit uses that
file, as well as the approved checklist and the later link-gate review materials. The consolidated
note itself is a recommendation, not authorization or an execution order (`:1–3`), and says C4
remains blocked (`:16–20,153–164`).

The directly approved checklist is `plans/phase6-c4-execution-checklist-fix-s24.md` (approved by
`plans/review-phase6-c4-execution-checklist-fix-s24.md:3–6`). It supersedes the initial checklist,
whose review was CHANGES_REQUESTED. The approved checklist §4 (`:~273–290`) asks for a fresh
strict checker run and recording, but explicitly says not to claim green and contains an old
capture-era `FAIL=359` baseline; its approval did not approve a waiver or an alternate gate. The
consolidated note strengthens and controls the final delivery condition over that initial
record-only wording (`work-p6-c4-consolidated-fix-s24.md:14,147–155,163`).

## Strict versus non-strict semantics

The live checker contract is explicit in `scripts/check_relative_links.py:13–16,224,274–276`:

| Mode | Exit success condition | Effect of warnings |
|---|---|---|
| Non-strict: `python3 scripts/check_relative_links.py --root .` | Exit 0 if there are no broken links (`FAIL=0`). | Warnings are reported but do not cause a nonzero exit. |
| Strict: `python3 scripts/check_relative_links.py --root . --strict` | Exit 0 only if there are no broken links **and** no warnings (`FAIL=0, WARN=0`). | Any warning causes exit 2, just like broken links. |

Both modes exit 2 when broken links are present; usage errors exit 3. A fresh run that exits 2 is
evidence of a failed gate, not a pass. Recording its output or obtaining validator exit 0 cannot
substitute for the link-gate acceptance condition.

The approved checklist's Step 3/Final Delivery Gate requires running the strict command and says
only that its result is recorded, not claimed green (`phase6-c4-execution-checklist-fix-s24.md:~273–290`).
That captures execution evidence; it is not a relaxation of the acceptance criterion. The
consolidated note states the governing delivery condition as **zero broken relative links and no
warnings**, says a fresh-but-red run does not pass, and requires a passing exact strict command or
a separately authorized waiver (`work-p6-c4-consolidated-fix-s24.md:147–155,163`). Thus “ran
strict” and “passed strict” must remain separate claims.

### Why L1's proposed non-strict result is not automatically acceptable

The later proposed L1 policy would produce `FAIL=0, WARN=100`; that exits 0 only in non-strict
mode. With `WARN=100`, the exact strict invocation exits 2. Replacing `--strict` by non-strict
therefore changes the acceptance gate, even if a plan amendment makes the command text match the
execution plan's older non-strict form. The C4 rewrite-fix2 review explicitly CHANGES_REQUESTED
that point and requires an explicit decision by the **acceptance-criterion owner** before a
WARN-tolerant non-strict gate can replace the existing strict zero-broken/no-warnings criterion
(`review-phase6-c4-execution-checklist-rewrite-fix2-s24.md:3,12–14`). A plan-owner amendment,
checker-policy owner, or named remediation owner alone is insufficient.

The older measurement `OK=531 WARN=0 FAIL=359`, exit 2, was capture-time evidence, not a current
expected value; the consolidated note records later counts too and directs contemporaneous
capture (`work-p6-c4-consolidated-fix-s24.md:153`). No counts in this audit are asserted current.

## Outstanding decisions and gates

1. **Resolve the link-gate owner/scope and the criterion before C4 starts.** Record either an
   independently owned, authorized pre-C4 remediation/policy route with exact file scope and plan
   amendment, or an explicit alternative that is approved by the authority owning the acceptance
   criterion. C6 is read-only and downstream and is not an implementation owner. The consolidated
   note says link remediation ownership is unresolved and C4 remains blocked until that resolution
   is approved (`:153,163`).
2. **Choose and record the acceptance rule.** Default remains strict `FAIL=0, WARN=0`. If the
   proposed non-strict `FAIL=0, WARN=100` outcome is to count as pass, the acceptance-criterion
   owner must explicitly approve that WARN-tolerant condition and its scope in the designated
   decision record; do not infer approval from L1 being “recommended,” a plan edit, or a non-strict
   exit 0. Otherwise L1 remains blocked until its policy results satisfy the unchanged strict
   condition.
3. **Keep L3 distinct as a gate relaxation.** The baseline-relative/exclusion proposal changes
   the accepted scope and needs an explicit criterion-owner decision (and a recorded plan/waiver
   amendment). A strict checker run over an altered scope is not equivalent to the original
   whole-root strict run unless that scope change has been approved.
4. **Do not use L2 or L3 by implication.** The rewrite-fix2 checklist labels L2 historical-link
   rewriting non-viable because it would modify frozen historical plans and still leave snapshot
   links; rewriting evidence snapshots is rejected (`phase6-c4-execution-checklist-rewrite-fix2-s24.md:133–137`).
   L3 is an explicitly authorized gate change, not routine remediation. The link-gate approved
   note's “APPROVED” status applies to its underlying analysis/measurement, not to an owner,
   policy, waiver, or remediation (`work-p6-c4-linkgate-approved-note-s24.md:16–21,47–63`).
5. **Only after a decision, execute and preserve fresh evidence.** Capture exact command and
   flags, root/cwd, UTC, checker version, stdout/stderr, exit code and counts. Under the unchanged
   strict rule require `FAIL=0, WARN=0` / exit 0. If an authorized replacement rule is chosen,
   record its decision ID and test that exact approved scope/command; report the outcome as
   policy-qualified rather than calling a non-strict exit 0 a strict pass. Until ownership,
   criterion and resulting gate are satisfied, C4/phase signoff remains blocked.

## Audit conclusion

The approved checklist's strict invocation and the consolidated note's zero-failure/zero-warning
delivery criterion are consistent. The non-strict `FAIL=0, WARN=100` L1 proposal is **not** a
pass under that criterion; treating it as acceptable requires a recorded acceptance-criterion
owner decision. L3 likewise requires an explicit criterion-owner decision because it relaxes the
gate. No such decision or route is established by the reviewed planning documents; C4 remains
blocked. This audit grants no authority and makes no gate change.

# Phase 6 C4 execution checklist — corrected rewrite (s24)

**Task:** correct `plans/phase6-c4-execution-checklist-rewrite-s24.md` against
`plans/review-phase6-c4-execution-checklist-rewrite-s24.md` (CHANGES_REQUESTED).  
**Additional grounding:** `plans/work-p6-c4-d5-line-recheck-fix2-s24.md` and
`plans/review-p6-c4-d5-line-recheck-fix-s24.md` (fix2 corrects the earlier review's post-insertion
count/command deficiencies).  
**Mode:** read-only planning correction. This file proposes a safe execution order, validator
qualification, and complete C4 gates; it does not approve or perform C4 edits, create a decision,
or change source/planning documents. No benchmarks were run.

## 1. Decision and readiness status

**Do not execute the phase-plan insertion yet.** The review found the sequencing and validation
contract unsafe/incomplete. In addition, the required D5-specific authorization-record gap remains:
the existing `user-only` classification at `plans/phase-plan.md:63` states who may authorize a
destructive action; it is not proof that authorization was actually given. The prep records no D5
authorization entry in `decisions.md` (`plans/phase6-c4-prep-s23.md:310–323`). D-006
(`decisions.md:44–47`) establishes a move-not-delete precedent only; it does **not** authorize the
historic D5 deletion. `status.md:159` is a supervisor record of the completed state, not a substitute
for a D5-specific authorization record.

Before any E1 edit, the supervisor/decision owner must record the D5-specific authorization (or
explicitly resolve what evidence constitutes it), approve the dated-addendum mechanism instead of
the row-9 rewrite, and approve the widened boundary “D5 row + adjacent dated addendum block.” The
execution plan must be amended to match. The dated addendum must accurately preserve the historic
record and disclose the authorization-record gap; do not assert that a `user-only` label, D-006, or
the existence of `status.md:159` independently proves prior authorization.

The approved prep's addendum text (`plans/phase6-c4-prep-s23.md:68–82`) includes the phrase
“user's authorisation is the deletion authority,” but contains no D5-specific decision ID. Its
validator P6 alternative (“mapping decision”) also is not present as a marker in that verbatim block.
Therefore **neither the existing verbatim addendum nor a separate undocumented note satisfies a
verified authorization/mapping gate**. The decision owner must approve an exact resolution and its
record location; if that changes the addendum, the revised exact text must be approved before use.

## 2. Corrected ordered sequence and ownership

Treat the execution-plan amendment and decision record as a **pre-execution gate**, not a final
step after E1. The order below avoids circular C4/C5 ownership and respects C4's dependencies
(`plans/phase6-execution-plan.md:167–177`).

| Order | Step / accountable role | Required action and gate |
|---:|---|---|
| 0 | **Supervisor / decision owner — blocking authorization gate** | Record D5-specific authorization evidence/decision, addendum mechanism approval, widened C4 scope approval, and explicit disposition of the missing authorization record. Do not infer authorization from `user-only`, D-006, or `status.md:159`. Assign an independent owner for the stale-claims recheck amendment. |
| 1 | **Plan owner — pre-execution plan amendments** | Amend `plans/phase6-execution-plan.md` before C4 work: row 9 to dated-addendum resolution (not rewrite); §3 check 2 to “resolved by dated supersession addendum or archived”; row 10 owner `C4/C3` → `C3`. Review/approve the exact amendment. These are prerequisites, not post-edit cleanup. |
| 2 | **C1, C2, C3 owners; then C4 preflight** | Confirm dependencies are complete as required by the execution plan. C3 owns the row-10 document/archive operation. Re-grep the live files, verify the actual D5 lines/addendum absence and paths, capture current hashes/status, and stop to re-map if any expected content or ownership differs. Never rely on stale line coordinates alone. |
| 3 | **E1 — C4** | Only after steps 0–2, insert the approved dated block after the Phase 0 table's last row (prep pre-insertion L57), before the blocked heading (L59); do not rewrite historic D5 lines. This is C4's only edit in the narrow row-9/10 prep scope; the broader C4 contract may require other kept-live stale-claim corrections, but only within approved scope and not in `README.md` or archived files. |
| 4 | **E3 — independent plan owner / explicitly assigned non-C5 owner** | Amend `plans/stale-claims-recheck.md` §4's stale corrected sentence using the approved resolution text. C4 must not amend its own verification source. Do **not** assign this to C5 by default: C5 depends on C4 (`phase6-execution-plan.md:173–177`), which would make C4 completion depend on a downstream C5 task. The plan owner may take it only after explicitly accepting ownership; otherwise an independent non-C5 owner must be assigned. |
| 5 | **E2 — C4 records the no-op; C3 owns the file** | After C3's dependency/ownership disposition, run the prep §4.3 row-10 BUMP verification against the correct live/archive path and record its exact output. Do not edit `review-phase-plan-r4-staleness-20261212.md`; C3 owns it. |
| 6 | **C4 / independent verifier** | Run the corrected canonical checks and independent positive, negative, and access-error tests; then run every applicable ACTIVE stale-claim check in kept-live documents, record assignments/deferments for all other ACTIVE entries, narrative check, and strict link check. No final C4 or phase signoff until all required gates pass or a separately authorized change/waiver is recorded. |

Capture the actual execution date/time and contemporaneous hashes/output for each gate. The
rewrite's `2026-12-17T08:1xZ` placeholder is not acceptable evidence. The D5 recheck fix2 was
captured 2026-12-17T08:18–08:22Z (`plans/work-p6-c4-d5-line-recheck-fix2-s24.md`); it corrects
post-insertion whole-word matches to `[55,58,59,60,77,89,100]`, with the four non-quoted historic
lines `[55,77,89,100]` and quoted addendum matches `[58,59,60]`. P5's `not l.startswith(">")`
filter intentionally excludes quoted addendum lines. Plain `grep D5` also matches MD5 at L64/L87;
use whole-word matching. Matching line coordinates do not alone establish unchanged bytes since
prep.

For reproducibility, use the exact absence paths and simulation source in
`plans/work-p6-c4-d5-line-recheck-fix2-s24.md` (its §2.4 five literal paths and §3.2 runnable
simulation), not `(...)` or an unspecified `/tmp` script. State that `grep -n 'D5 supersession'`
exit 1 proves absence of that exact marker only; it does not prove no differently worded
supersession exists. The fix2 evidence records current bytes matching HEAD and recorded digests at
04:22Z/04:34Z/final; do not upgrade that to a claim that bytes were continuously unchanged since
prep.

## 3. Validator: describe what P1–P8 actually prove; do not rely on fail-open assumptions

The prep validator (`plans/phase6-c4-prep-s23.md:160–239`) is a useful predicate script but its
comments/labels overstate several guarantees. On the unchanged tree it was reported to exit 1
(expected P4/P6/P8 failures); a simulated applied tree passed, but that self-test did not establish
all the edge cases below (`:249–270`). Until corrected or independently supplemented and tested, its
exit 0 is **not** sufficient evidence of correct authorization, byte preservation, a valid date,
or complete stale-claim cleanup.

| Predicate | Actual behavior / limitation | Required correction or independent check before relying on it |
|---|---|---|
| P1/P2 path absence | `not os.path.lexists(path)` tests existence only; `lexists` may return false on some inaccessible-parent conditions and is not a general access-error/absence discriminator. The current script catches `OSError` only while reading two documents, not for every path probe. | Check every parent/path with an operation that distinguishes `ENOENT` from permission/other errors; report an inaccessible path as ERROR, not absent. Add unreadable-parent/access-error fixtures. Preserve separate checks for all three root files and the task directory. |
| P3 historical assertion | `plan.count("**READY, NOT DELETED**") == 1` preserves one fragment, not the full historical line or bytes. | Verify exact full historical line(s), occurrence counts and byte-level preservation against an approved baseline/digest or frozen line bytes. The review notes only L55 contains this fragment; P5 is responsible for all four D5-bearing historical statements. |
| P4 addendum/date | Looks for a line prefix, required substrings, and regex `\d{4}-\d{2}-\d{2}`. That accepts impossible dates and dates unrelated to actual execution; substring checks do not verify the full approved block. | Validate a real calendar date and require the date to equal the captured execution date. Compare the entire contiguous addendum byte-for-byte with the approved block, including required attribution and authorization treatment. Test malformed date, stale date, missing/altered line, duplicate and misplaced blocks. |
| P5 D5 preservation | Whole-word filter excludes every `>` line (quoted addendum) and checks four fragments once. It does not prove the four complete historical lines are unchanged. It also must be described as historic/non-quoted lines, not total post-insertion D5 hits. | Preserve and compare the exact four full lines; explicitly filter only the approved addendum block, not arbitrary quoted content. Verify the raw total and filtered sets against the fix2 model: raw matches `[55,58,59,60,77,89,100]`, historic `[55,77,89,100]`, addendum `[58,59,60]` for the reviewed simulated insertion; recalculate rather than freezing line numbers after drift. |
| P6 recheck/mapping | `"supersession addendum" in recheck and "Resolved by dated supersession" in recheck` is a broad text-presence test, not verification that the correct §4 entry was actually amended. Its alternative accepts `mapping-decision` substring anywhere in the addendum but does not verify an actual recorded, approved decision. The verbatim addendum has no such marker. | Prefer verify exact replacement at the correct titled §4 entry and compare approved text; OR parse a concrete decision ID/reference and confirm it exists in the designated decision record with required authorization. A detached note is not enough unless the approved marker explicitly points to it. Test neither, either valid route, malformed/missing ID, wrong section, and unrelated substring. |
| P7 stale phrase | Rejects the exact substring `"copies remain"` anywhere in `phase-plan.md`; it does not detect all unqualified claims about copies/presence. | Search for the set of unqualified claims and validate context against the approved addendum; independently review matches in all kept-live docs. Do not describe it as a complete semantic detector. |
| P8 filenames | Checks that each filename string occurs somewhere in the flattened block; it does not prove the files are absent, that the names are accurate, or that the relevant claims are qualified. | Keep P1's actual filesystem/path checks separate. Compare the full addendum to approved text and validate each filename's required context/qualification, then inspect actual absence results. |
| Exit/error semantics | The script exits 0/1 for predicate outcomes and catches read `OSError` as 2, but uncaught errors elsewhere may produce a traceback/non-contract exit. Current P1/P2 can misclassify access limitations. | Wrap every filesystem read/stat operation, classify missing as absent only on `ENOENT`, classify permission/IO errors as error, and document exact exit behavior for all paths. Exercise positive, negative, missing-path and access-error fixtures before C4 execution. |

The prep's simulated PASS is useful but not enough: add tests for the failure modes identified in
the table and demonstrate that each fails closed. If the validator is modified, rerun its positive
and negative simulations and preserve exact source, inputs, stdout, stderr and exit codes. An
independent manual comparison against the approved addendum and frozen full historical lines is
required even if the current validator is retained.

## 4. Full C4 scope and delivery gates

The prep's two-row E1/E2 work is only the **narrow row-9/10 prep subset**, not complete C4. C4's
actual contract includes the D5 row and any kept-live document whose re-grep finds stale claims,
excludes `README.md` (C2-owned) and archived files, depends on **C1, C2, C3**, and requires the §3
checks (`plans/phase6-c4-prep-s23.md:329–358`; `plans/phase6-execution-plan.md:167–171`). The remaining
ACTIVE entries must not be silently treated as resolved. Carry this explicit disposition forward:

| ACTIVE item(s) in `stale-claims-recheck.md` other than D5 | Required handling / owner from prep §6.2 | Gate treatment |
|---|---|---|
| 1 Branch State SHA | C4 verifies after C3; if historical, no edit | C4 check |
| 2 E5 status | C4 checks kept-live docs only; archive-resident text exempt | Record result; no edit unless current kept-live stale claim |
| 3 E6 partial status; 8 E2 matrix caveat | Defer to C7 (ops docs) | Track as C7; not asserted solved by C4 addendum |
| 5 D4 commit status | C4 verifies the kept-live D4 row in `phase-plan.md` | C4 check |
| 6 local test pass rate; 7 Python CI red | Defer to C6 / CI work | Track with C6; not asserted solved by C4 |
| 9 fleet status; 11 Agent37 deletion | Defer to ops/host-state owner | Not documentary resolution; record as deferred/outside C4 |
| 12 E5 runbook path match | C4 checks only if the document remains kept-live; otherwise historical | Record keep-live/archive determination and result |
| 14–19 packet/audit claims | Historical unless file is kept-live and claim is presented as current | Inspect kept-live instances; explicitly record historical exemptions |

The addendum does not resolve these items. The complete C4 record must enumerate applicable
kept-live checks, record each result/owner or reasoned deferment, and report failures as failures.

### Required C4 delivery gate (all must be satisfied)

1. **Dependencies and authority:** C1/C2/C3 complete; D5-specific authorization and mechanism/scope
   decisions recorded; execution-plan row 9/check 2 and row-10 owner amended and approved; independent
   E3 owner explicitly assigned.
2. **Scope/conformance:** approved E1 addendum only (and any separately approved kept-live fixes);
   historic D5 lines byte-preserved; no edit to README or archived material; row-10 BUMP/no-op logged
   with C3 ownership verified.
3. **Stale-claim verification:** corrected validator exits 0 with recorded diagnostics, and
   independent checks confirm required paths absent (not inaccessible), exact approved addendum/date,
   full historic-line preservation, and correct §4 mapping/recheck resolution. All applicable ACTIVE
   checks in the kept-live set have recorded pass/fail/owner disposition; no unresolved check is
   called green.
4. **Narrative and evidence:** run the duplicate-narrative check specified by the execution plan;
   capture actual commands, working directory, UTC time, hashes, tool versions where applicable,
   stdout/stderr and exits. Compare an explicitly frozen baseline with actual outputs; do not require
   a link/file count to remain numerically unchanged amid concurrent work.
5. **Strict link gate:** C4's governing verification requires **zero broken relative links**; the
   strict checker additionally rejects warnings. Record a contemporaneous run of
   `python3 scripts/check_relative_links.py --root . --strict`. The rewrite/review cited a red
   baseline (`OK=528 WARN=0 FAIL=344`, exit 2 at review capture); prep §6.3 contains an older red
   baseline (`OK=132 WARN=0 FAIL=86`, exit 2). These are time-specific measurements, not interchangeable
   fixed expectations. Reporting RED or recording the result is not passing the gate. The link-fix
   plan/C6 owns remediation; keep C4/phase signoff blocked until the applicable strict gate passes or
   a separately authorized waiver changes the gate.
6. **Final disposition:** sign off C4 only when gates 1–5 pass or have explicit authorized
   dispositions that the governing criteria permit. A validator PASS, row-10 BUMP, or no-op on one
   document alone does not equal complete C4 delivery.

The C2 install dry-run is a dependent C2 gate, not a substitute for C4 stale-claim or link gates.
Likewise, the narrative grep is informational unless the execution plan makes it a gate; it cannot
replace strict link verification.

## 5. D5 evidence details to retain in the rewritten checklist

- Live whole-word `D5` lines at the reviewed capture: `phase-plan.md` L55/L63/L75/L86; plain grep
  also sees `MD5` at L64/L87. After the 14-line addendum insertion, expected simulation separates
  all whole-word matches `[55,58,59,60,77,89,100]` from historic non-quoted matches `[55,77,89,100]`.
- Use the fix2 literal five-path absence check and full runnable simulation, not ellipses or an
  unavailable temporary script. `grep -n 'D5 supersession'` returning 1 means only “exact marker
  absent”; fix2 also finds an unrelated L1 `SUPERSEDED` banner. Do not claim a general absence of all
  differently worded supersession notices from a negative grep.
- The D5 line recheck fix2 captured 2026-12-17T08:18–08:22Z. Its hash evidence supports equality of
  the current file to recorded HEAD/snapshot/live-map digests at those captures; do not infer
  continuous byte invariance since the earlier prep from line positions or mtime alone.
- Historical D5 deletion authority remains a separate, explicit decision gap. Do not cite D-006 as
  authority for deletion; it supports a move-not-delete default. `status.md:159` documents a
  historical supervisor-verified state, not the missing user authorization event.

## 6. Review closure map

| Review request | Correction recorded here |
|---|---|
| Sequence E4 prerequisites before E1; eliminate C4→C5 cycle | §2: decisions/plan changes are gate 0–1; C1–C3 precede E1; E3 goes to an explicitly assigned independent non-C5 owner; C3 owns row 10. |
| Add D5-specific authorization gap; user-only does not prove approval | §§1–2 and §5: execution blocked until actual authorization record and scope/mechanism approvals exist; D-006/status are not substituted. |
| P1–P8 accuracy and fail-open gaps | §3 gives actual limitations and required corrections/tests, with honest exit qualifications. |
| Full C4 scope and delivery/link gates | §4 distinguishes two-row subset from C4's broader kept-live checks, lists all other ACTIVE dispositions, and blocks final signoff on red strict links. |
| Recheck fix, post-insertion counts and command precision | §§2,5 cite fix2 capture, correct raw/history/addendum sets, require literal paths/simulation, narrow marker claim, and avoid unsupported continuous-byte claim. |

---

*Read-only corrected checklist. No approval was created, no D5 decision was inferred, and no C4
execution or source/planning edit was performed.*

# WORK — P6 C4 validator-route / consolidated-fix2 verification — FIX (s26)

**Task:** revise `plans/work-p6-c4-route-verify-s26.md` per the three required changes in
`plans/review-work-p6-c4-route-verify-s26.md` (CHANGES_REQUESTED): flag the link-gate authority
conflict as unresolved, distinguish proposed precedence/route from operative authority, and
correct the addendum approval-status wording.

**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no `git add`/`mv`/
`commit` or other Git mutation; no validator, tests or benchmarks were run. The only write is
this report.
**Capture:** 2026-12-17T13:38–13:39Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). The only tracked modification is
the pre-existing `M status.md`; the worktree is shared and counts are capture-scoped.

**Documents of record:**
- Governing review: `plans/review-work-p6-c4-route-verify-s26.md` — CHANGES_REQUESTED.
- Report under fix: `plans/work-p6-c4-route-verify-s26.md` (117 L / 8,573 B /
  `e44eee062c71ff7ccb7204b27c44868887e2512a95e82371c12f6f1edee78e8e`).

## 0. Review-change closure map

| Review required change | Correction in this fix |
|---|---|
| **1 — Link-gate authority conflict** | §2: the strict zero-warning "governing delivery condition" in `work-p6-c4-consolidated-fix2-s24.md:160,170` is **not** a verified fact or approved criterion. It conflicts with the approved intermediate checklist (strict run + recording, not strict pass: `phase6-c4-execution-checklist-fix-s24.md:273–290`) and the execution plan (zero broken links via the non-strict command: `phase6-execution-plan.md:134–136,167–170`). No acceptance-authority decision resolves the conflict; C4 stays BLOCKED. The blanket "every load-bearing factual claim reproduces" conclusion is withdrawn. |
| **2 — Proposed precedence/route vs authority** | §3: fix-3 precedence (`consolidated-fix2:19–21`) and "sole/only accepted route" language (`:100,115,162,177`) are inconsistent recommendations in an unreviewed note, not established approvals or formal supersession. Neither route is selected or authorized; explicit acceptance-owner decision, reconciled controlling plan, specified scope and independent review are required first. |
| **3 — Addendum approval status** | §4: the 1,360-byte block reproduces in bytes and hash, but it is the **previously reviewed/proposed** historical block, not an "Approved addendum block". A recorded D5-specific decision and approval of the actual insertion bytes remain prerequisites (`consolidated-fix2:25–27,33–41,89`). |

## 1. Verified factual state (capture 13:38:44–13:38:49Z)

### 1.1 Input identities and tracked state

All six identities from the FIX note (§1.1 of the prior report) reproduce at capture:

| Input | Live state | Size | SHA-256 |
|---|---|---:|---|
| `plans/phase6-c4-validator-route-draft-s24.md` | tracked | 6,038 B | `7df94d9f0b10dd9d45689145d3c2a0cc8fc8f91aec3b99f873789817bb01ff2f` |
| `plans/work-p6-c4-validator-options-s24.md` | tracked | 1,063 B | `797db1f6817b3c9baac9f89c811dd048e29b899a6d21ff55dafcc62ecd6c5276` |
| `plans/work-p6-c4-consolidated-fix2-s24.md` | untracked, 177 L | 24,091 B | `83681699eeb93f8c0a0c981849496d95af3f6ac82af62a794b53adec5b84f360` |
| `plans/work-p6-c4-consolidated-fix-s24.md` | tracked, 170 L | 20,228 B | `666c9cf1f7252fa7fe2934db4e78c0cc9fb5254a604513935289e93feeff7c89` |
| `plans/phase6-c4-execution-checklist-fix-s24.md` | tracked | 18,034 B | `e7ade60d3552d350b7aeab06d8595f7b507d4dafbbdfb8db5f6bc03a8897d8f2` |
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | tracked | 15,250 B | `b16ce472a8cb5332114b757b921028d39a757ea07cb6969cf0738289af9e2fac` |

### 1.2 Absent paths

At capture all of these are **ABSENT** (tested with `[ -e ]` / `[ -L ]`):

- Route 2 proposed paths: `plans/phase6-c4-validator/validator.py`, `plans/phase6-c4-validator/tests/`.
- Five preflight paths: `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`,
  `manifest-pending-recheck.md`, `.cao-tasks/20261205-phase0-resume`,
  `d5-deletion-readiness-20261211.md`.

### 1.3 Preflight anchors and historical records

- `grep -n 'READY, NOT DELETED' plans/phase-plan.md` → L55 only.
- `grep -nw 'D5' plans/phase-plan.md` → `{55,63,75,86}`; `MD5` lines are L64/L87.
- `grep -n 'D5 Deletion Status' plans/stale-claims-recheck.md` → L76.
- `grep -n 'D5 supersession' plans/phase-plan.md` → no match (exit 1; pre-insertion).
- Insertion anchors remain: L57 is the last Phase 0 table row; L59 is the
  `## Blocked on explicit user authorization` heading (verified at capture).
- `status.md:159` remains the D5 row marked `✅ DONE — supervisor-verified`; per
  `consolidated-fix2:25`, it is a historical supervisor state record, not a D5 authorization event.

### 1.4 Review disposition at capture

| Review | Live verdict |
|---|---|
| `plans/review-phase6-c4-execution-checklist-fix-s24.md` | **APPROVED**, limited scope (`:3–6`; eight initial-review items only) |
| `plans/review-phase6-c4-execution-checklist-rewrite-s24.md` | CHANGES_REQUESTED |
| `plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` | CHANGES_REQUESTED |
| `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` | CHANGES_REQUESTED |
| `plans/review-p6-c4-consolidated-fix-s24.md` | CHANGES_REQUESTED |
| `plans/review-work-p6-c4-validator-route-draft-verify-s24.md` | CHANGES_REQUESTED |
| `plans/review-work-p6-c4-route-verify-s26.md` | CHANGES_REQUESTED (this revision's governing review) |

No review of `phase6-c4-execution-checklist-rewrite-fix3-s24.md` itself was found at capture:
`ls plans/review-*rewrite-fix3*` listed only `review-work-p6-c4-rewrite-fix3-prep-note-s24.md`
(a prep-note review). No review of `work-p6-c4-consolidated-fix2-s24.md` was found either:
`ls plans/review-*consolidated-fix2*` returned no match.

### 1.5 Time-bound link-checker captures

- Fresh capture `2026-12-17T13:38:49Z`:
  - `python3 scripts/check_relative_links.py --root . --strict` → `Scanned 2681 Markdown files,
    890 relative link(s). OK=531 WARN=0 FAIL=359`, **exit 2**.
  - Non-strict `python3 scripts/check_relative_links.py` produced the same counts, **exit 2**.
  - Outputs kept outside the repo at `/home/node/tmp/opencode/p6-c4-route-verify-fix-s26/`.
- Historical captures cited in the notes remain time-specific: the approved intermediate fix
  recorded 2,028 files / 890 links / 531 OK / 0 WARN / 359 FAIL / exit 2 at 2026-12-17T08:24:06Z
  (`phase6-c4-execution-checklist-fix-s24.md:263–266`); the rewrite review recorded
  `OK=528 WARN=0 FAIL=344`, exit 2; the rewrite-fix recorded an older `132/0/86`, exit 2
  (`phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142`). These are not interchangeable
  current expectations.

## 2. Material issue — link-gate authority conflict is unresolved (RC1)

The prior report treated consolidated-fix2's link-gate account as reproduced fact. Corrected
finding:

1. **What `work-p6-c4-consolidated-fix2-s24.md` asserts.**
   - `:21` recommends taking controlling readiness/ownership/delivery rules from
     `phase6-c4-execution-checklist-rewrite-fix3-s24.md` (and says the original checklist is
     superseded).
   - `:160` calls "zero broken relative links and no warnings" **the governing delivery
     condition**, says merely recording RED is not passing, requires a passing strict run (or
     separately authorized waiver), and says "This supersedes the weaker initial-fix wording
     that asked only to record the current link-check result (`checklist-fix:273–290`)".
   - `:170` repeats the strict-pass/signoff condition.
2. **Why it does not establish the acceptance rule.**
   - The **approved** intermediate checklist (`phase6-c4-execution-checklist-fix-s24.md`, reviewed
     APPROVED at `review-phase6-c4-execution-checklist-fix-s24.md:3–6`) specifies the strict
     command at `:259–261`, but its Gate rule at `:273–290` requires C4 to **run the checker
     immediately before its report, capture stdout/exit/UTC, and record all three**; it states the
     gate is red today and that C4 "does **not** claim it green, does **not** fix it, and does not
     waive it" (`:277–280`), and its final delivery gate says "Link checker run at report time;
     output, exit code and timestamp recorded, **not** claimed green" (`:290`). It requires a
     strict **run and recording**, not a strict **pass**.
   - The execution plan requires "**Zero broken relative links.** `python3
     scripts/check_relative_links.py` → `missing=0`" (`plans/phase6-execution-plan.md:134–136`),
     and its C4 verification command uses the same non-strict form (`:167–170`). It states no
     strict-pass/zero-warning criterion.
   - The later rewrite chain (`phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142`),
     `rewrite-fix3` (`:15–20`), and consolidated-fix2 impose a strict-pass condition, but those
     core documents are **CHANGES_REQUESTED or unreviewed** (see §1.4). They recommend a stricter
     rule; they do not establish that the acceptance authority approved superseding the approved
     intermediate checklist or execution-plan wording.
   - `plans/review-work-p6-c4-checklist-status-fix-s24.md:9` already required the strict-pass/
     zero-warning rule to be described as the later review's interpretation and the conflict as
     requiring an authorized precedence/acceptance-owner decision, not as an already-approved
     no-warning criterion.
3. **Consequence / required resolution.** The conflict between "strict run + record" (approved
   intermediate checklist), "non-strict `missing=0` zero broken links" (execution plan), and
   "strict pass / zero warnings" (later unreviewed recommendations) is **unresolved and
   material**. The acceptance authority (execution-plan/authorization owner) must record which
   criterion and command govern C4 signoff, and approve any amendment/supersession of the
   approved checklist/execution-plan text, before either a red recorded run or a strict pass is
   treated as deciding signoff. **C4 remains BLOCKED in the meantime.**

**Correction to the prior report's verdict:** its claim that "every load-bearing factual claim in
both notes reproduces" is withdrawn. The *measurements* (input hashes, statuses, absent paths,
anchors, review verdicts, time-bound checker captures) reproduce; the *authority* claim that the
strict zero-warning rule is "governing" and has superseded the approved checklist does **not**
reproduce as an operative fact.

## 3. Material issue — proposed precedence and route are not operative authority (RC2)

1. **Precedence is internally inconsistent and unapproved.**
   - `work-p6-c4-consolidated-fix2-s24.md:21` is headed "**Recommended precedence — not an
     approval**" yet directs that fix 3 be treated as controlling where it differs and states the
     original checklist "is superseded, not an alternate execution path". In the same paragraph
     it concedes "**No input is an approved executable checklist**", that no review of fix 3 was
     found, and that "this consolidated note remains subject to its own review and authorization"
     (`:3` likewise calls it "a read-only planning note, not an authorization, execution order,
     or claim that C4 is complete"). Its predecessor consolidated-fix review is
     CHANGES_REQUESTED (`review-p6-c4-consolidated-fix-s24.md:3`), and no review of fix 2 was
     found. A recommendation in an unreviewed note cannot formally supersede approved text or
     make fix 3 controlling.
2. **Route descriptions exceed the note's authority.**
   - `:100` calls the corrected validator "the sole acceptance path"; `:115` calls it "the only
     accepted route" and the embedded validator plus independent side checks "the rejected
     alternative"; `:162` and `:177` repeat the sole-route claim. Yet `:3` disclaims
     authorization, `:115` says the read-only note "does not itself grant write authority", and
     `:177` says the corrected-validator path remains **unassigned pending authorization**.
   - These statements are **aspirational/inconsistent recommendations**, not established
     approvals or formal supersession.
3. **What the cited sources actually permit.**
   - The neutral options note (`work-p6-c4-validator-options-s24.md:2–6`) lists two conditional
     options: (1) the corrected embedded validator used exclusively, or (2) an independent
     supplement that requires fully specifying it, reconciling all signoff language, and formal
     authorization. It ranks neither and authorizes neither.
   - `plans/review-p6-c4-consolidated-fix-s24.md:8` allowed either one consistent validator path
     or a fully specified and properly authorized alternative independent-supplement path with
     reconciled signoff language.
   - `work-p6-c4-validator-route-draft-verify-fix-s24.md:21–35` (especially `:30–35`) correctly
     states that the later consolidated-fix2 note is new, untracked and unreviewed, must be
     reconciled by the controlling decision owner and reviewed before being treated as authority,
     and that neither the options note nor the unreviewed planning note authorizes a route.
4. **Required before assigning authority to either route.** An explicit decision by the
   acceptance-criterion/decision owner; a reconciled controlling plan (including any needed
   amendment of the approved checklist); a fully specified scope, paths and signoff language;
   independent review; and a recorded authorization. Until all are recorded, **no route is
   selected or authorized**, and no operational selection may be inferred from the unreviewed
   consolidated-fix2 note. The prior report's endorsement of consolidated-fix2's validator
   conclusion as accurate is narrowed accordingly: it accurately reports what that note *says*,
   but the note's route claim has no established authority; the FIX note's no-authorization
   conclusion stands.

## 4. Material issue — addendum status was overstated (RC3)

1. **The bytes reproduce; the authorization does not.** The 14-line / 1,360-byte block has
   SHA-256 `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` at
   `phase6-c4-prep-s23.md:69–82` and `phase6-c4-execution-checklist-fix-s24.md:88–101`
   (re-verified at capture). It is the **previously reviewed/proposed historical block**.
2. **Why "Approved addendum block" is wrong.**
   - `work-p6-c4-consolidated-fix2-s24.md:25–27` states the execution gate remains closed, the
     prep has no D5-specific authorization entry, and before any E1 edit the supervisor/decision
     owner must record a D5-specific authorization decision or explicit disposition of the
     missing-record question, approve the dated-addendum mechanism instead of the row-9 rewrite,
     approve the widened boundary, approve exact language accurately describing the historic
     authorization gap, and record where the decision is evidenced; if the decision changes the
     addendum, the revised exact text must be approved before insertion.
   - `:33–41` (Gate 0) lists the required recorded approvals and ends "If any item is absent or
     contradictory, stop; no insertion is authorized."
   - `:89` says insertion occurs only after Gates 0–1 pass and directs: "Verify the actual
     approved block against the currently authorized text, not merely the old hash if the
     authorization decision requires revised wording."
   - The prior report's label and any parallel "approved block"/"approved addendum" wording
     therefore implied an authorization not established. This report calls it the **previously
     reviewed/proposed block** and requires, separately, (a) the recorded D5-specific
     authorization decision, (b) approval of the widened boundary/dated-addendum mechanism, and
     (c) approval of the actual bytes to be inserted (including any revision) before insertion.
     C4 remains blocked until those records exist.

## 5. Minor observations (not authority)

1. **Addendum citation endpoints include fence lines.** Canonical citations
   `phase6-c4-prep-s23.md:68–82` / `checklist-fix:87–102` include the opening ```` ``` ```` fence
   at L68/L87; the exact 14-line / 1,360-byte content is L69–82 / L88–101. Hash, length and
   content are correct; only the range endpoints include the fence.
2. **Review item-count wording.** The fix notes say the consolidated-fix review has "two" items;
   `review-p6-c4-consolidated-fix-s24.md:3` prose says "three requested corrections", but its
   "Required changes" section enumerates exactly two (`:7–8`). The notes follow the enumerated
   list, so the claim is defensible; the review prose is internally inconsistent.
3. **Transient facts.** Markdown-file counts are drifting in the shared worktree (2,028 at
   08:24:06Z → 2,681 at 13:38:49Z; link totals remain 890/531/0/359, exit 2). The stale-claims
   recheck title line is at L76. Capture-time values must be re-run at execution, not treated as
   fixed.

## 6. Scope / files

| Path | Status |
|---|---|
| `plans/work-p6-c4-route-verify-fix-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state, source, plan, decision or evidence file
was modified. No validator, test or benchmark was run.

**Final disposition:** both notes remain planning artifacts only. C4 remains **BLOCKED**; this
verification authorizes no execution, route, path, role assignment, precedence rule, or
acceptance-criterion change. The three open authority gaps in §§2–4 must be resolved and recorded
by their respective decision owners before any C4 work.

# Phase 6 — C7 deferred plan, fix 2 (session 24)

**Task:** repair the two required changes in `plans/review-phase6-c7-deferred-plan-fix2-s24.md`
(CHANGES_REQUESTED) against `plans/phase6-c7-deferred-plan-fix-s24.md`.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no commit, push, tag,
release, remote or credential action; no benchmark. Only this report file was written.
**Capture:** 2026-12-17T08:39Z, branch `phase5-parity`.
**HEAD at capture:** `b413cdf88b9412a5afdcad59d0c543b6a8515db1` (concurrent sessions moved HEAD
repeatedly this session; the facts below are repository content, not HEAD-dependent).

**Verdict:** C7 remains **DEFERRED**. The gate-1 statement is corrected from “Phase 1 release is
UNMET because `v0.2.0` is Phase 0” (which silently resolved a disputed label) to “the release record
is **UNRECONCILED**: the same E6/tag/release events are labelled Phase 0 in `status.md` and Phase 1
in the current plan, so the entry gate cannot be applied until an authorized reconciliation names the
authoritative record and the actual Phase 1 release evidence”. Every W1–W8 output outside C7’s
six-file set now has an explicit owner/assignment or a BLOCKED marker.

---

## 0. Review closure map

| Required change (review) | Closed in |
|---|---|
| 1. Separate Phase 1 release evidence from the completed Phase 0 E6/tag; flag the inherited numbering/entry-rule conflict for authorized reconciliation; require actual Phase 1 release proof; keep C7 deferred | **§1** (two records, conflict, corrected gate, reconciliation items, deferred status) and **§3** (replacement text for the plan’s gate row, checklist, trigger, conclusion) |
| 2. Make outside-C7 W-task outputs and ownership explicit: W1 `plans/phase6-runbook-merge-plan.md`, W4 manifest + reports, W7 `DELIVERABLES-INDEX.md` banner, W8 rehearsal/audit reports; name separate owner/task and approval or mark blocked; distinguish C7-owned from coordinated prerequisites; do not imply C7 can execute all W1–W8 or obtain the sweep result without the manifest owner | **§2** (per-W output/owner table, blocked markers, C7-vs-prerequisite split) |

---

## 1. Phase 1 release evidence vs the completed Phase 0 E6/tag

### 1.1 What the repository actually records (same events, two labels)

| Record | What it says | Lines |
|---|---|---|
| `status.md` §18 | RELEASE CUT DONE (2026-12-11 20:57): evidence commit `336714b`, plans commit `b2467ac`, both phase0 branches pushed, annotated tag `v0.2.0` at `b2467ac`, GitHub Release published (12 assets), no PyPI, `main` untouched; **“Phase 0 is released. Remaining work is Phase 1+ per `plans/phase-plan-r4.md`.”** | L400–409 |
| `status.md` §19 | **“Phase 0 RELEASED**: `v0.2.0` at `b2467ac` … GitHub Release published (12 assets)”; “E6: 4/4 accepted (mac/a37 × short/long)” | L411–415 |
| `status.md` session 5 | “Phase 0/1 are complete and released (v0.2.0). This round = Phase 1 exit audit + Phase 2 …”; later “Next session: Phase 1 exit review” | L10, L418 |
| `plans/phase-plan-r5.md` (current revision; supersedes r4) | **Phase 1 = “Gate execution (E6) and the separately authorized release cut”**, `Status (R5): COMPLETE`: E6 4/4 accepted under D-007, artifacts+provenance committed `336714b`, release cut executed under the 2026-12-11 USER “go” (plans commit `b2467ac`, tag `v0.2.0` pushed, GitHub Release 12 assets, no PyPI, `main` untouched); Phase 1 entry/exit **“Met (R5)”** | L6, L121–136 |
| `plans/phase-plan-r4.md` (superseded, but the file named in the USER approval) | Phase 1 = E6 + separately authorized release cut; exit = four artifacts present, judged under OQ-2/D-007, committed, nothing exit-1’d labelled PASS, release acts individually authorized; still carries “unapproved until the user accepts; Phases 1–6 remain INFERRED and unapproved” | L12, L116–129 |
| `plans/phase-plan.md` (frozen R1, pre-action) | Phase 1 = “Gate execution and the release cut”; exit = four gate artifacts present and PASS, **tag exists** | L79–92 |
| `plans/phase6-ops-docs.md` §6 entry 1 | “Phase 1 released per `plans/phase-plan.md` L151 — i.e., E6 four runs PASS, tag cut (P7 workflow executed under user authorization). Today E is HELD …” | L186 |
| `plans/phase6-execution-plan.md` C7 cell | “Dependencies: gated on **Phase 1 release** + D-001 resolved + plan approval + sibling inputs landed/reviewed + planning-only hold lifted; independent DAG branch” | L187–189 |
| `plans/phase1-exit-audit-20261212.md` | D-5 read-only audit of r4 Phase 1 acceptance criteria: **PASS 7/7**, with caveats C1–C3; an exit audit, not a user approval or a release record | L9–10 |
| `decisions.md` | D-009 authorizes the four E6 runs only (“Still NOT authorized: push, tag, release”); the separate USER APPROVAL — RELEASE CUT (“go”) authorizes evidence commit, both phase0 pushes, tag `v0.2.0`, GitHub Release, no `main` promotion, no PyPI | L73–76, L78–86 |

**Facts that are certain:** E6 was executed 4/4 and accepted; the evidence commit `336714b`, plans
commit `b2467ac`, annotated tag `v0.2.0` and a published GitHub Release with 12 assets exist and were
separately authorized; an independent Phase 1 exit audit says PASS 7/7. There is **no absence of an
E6/tag record**, and “no Phase 1 release proof” must never be written as if those records did not
exist.

### 1.2 The conflict is a numbering/entry-rule conflict, not a missing event

1. **Plan numbering vs status numbering.** The current plan defines E6 + the release cut as
   **Phase 1** work (r5 L121–136; r4 L116–129; frozen R1 L79–92), while `status.md` labels the same
   executed events **Phase 0 released** and says “Remaining work is Phase 1+” (L409, L418). Session 5
   then writes “Phase 0/1 are complete and released (v0.2.0)” (L10), collapsing both labels.
2. **Stale entry-rule citation.** ops-docs entry 1 cites `plans/phase-plan.md` **L151**; in today’s
   file L151 is a confidence line, Phase 6’s entry is L156 (“Phase 1 released”), and L151 does not
   define a release. The citation is stale/shifted, and the plan it points to is the frozen R1
   snapshot, not the approved/current r4/r5 line.
3. **Approval target vs plan caveat.** `decisions.md` L63 approves “Phases 1-6 … as written in
   `plans/phase-plan-r4.md`”, but r4 (and r5, L15) still say the document is **unapproved until the
   user accepts** and Phases 1–6 remain INFERRED. Which document and which label bind the C7 entry
   is therefore itself unresolved.
4. **Second inherited inconsistency (same family).** r5’s Phase 6 entry requires “Phase 1 ends at the
   release cut or the release scope is explicitly declined (OQ-7) **and Phase 5 complete**”
   (L259), while the C7 cell declares C7 independent of C1–C6 (C5 is Phase 5). This must be resolved
   by the same authorized reconciliation, not by the C7 owner.

None of this can be settled inside a deferred planning document: it changes a user-approved entry
rule and a status label, and the task explicitly forbids unilateral resolution.

### 1.3 Corrected gate-1 statement (replaces the fix’s “UNMET because v0.2.0 is Phase 0”)

**Gate 1 — Phase 1 release/evidence: UNRECONCILED — cannot be counted met; not declared unmet
either.** The executed E6/tag/release record exists (Phase 0-labelled in `status.md`, Phase 1-labelled
in r5); the authoritative label and the binding entry rule are disputed, so the gate is inapplicable
until an authorized record resolves them. Applying it either way today would be a unilateral waiver.

**Authorized reconciliation must record, at minimum:**

- (a) which plan revision governs the C7 entry — current `phase-plan-r5.md` (r4 superseded) vs the
      r4 file named in `decisions.md` L63 vs the frozen `phase-plan.md` cited by ops-docs;
- (b) whether the executed **E6 4/4 + `336714b` + `b2467ac` + tag `v0.2.0` + GitHub Release
      (12 assets)** **is** the Phase 1 release evidence (r5’s position) or **is not** (status.md’s
      “Phase 0 released” position);
- (c) correction of the losing record — either the `status.md` Phase 0 labels/“Remaining work is
      Phase 1+”/“Phase 1 exit review” lines, or the ops-docs entry-1 / execution-plan C7 wording —
      by a durable user/supervisor decision;
- (d) citation of the per-act approvals and proof in the evidence record: D-009 (E6), the RELEASE CUT
      “go” (L78–86), tag object `2e64101f…`/commit `b2467ac`, and
      `https://github.com/azhar0406/memdio/releases/tag/v0.2.0`;
- (e) resolution of the Phase 6 entry’s “and Phase 5 complete” clause (r5 L259) vs the C7 cell’s
      declared independence from C1–C6;
- (f) the durable record itself (`decisions.md` or equivalent) and the corresponding docs update.

If (b) is answered **yes**, the *actual Phase 1 release evidence* to attach is the existing record
(commit, tag/release URL, 12 assets, E6 4/4 acceptance under D-007, D-009 + release “go”). If (b) is
answered **no**, a **new, separately approved Phase 1 release act** is required, with its own
tag/release/commit, per-act approval and E6-equivalent artifacts; the `v0.2.0` record then cannot be
reused.

### 1.4 C7 stays deferred regardless of gate 1

Even if reconciliation answered (b) “yes”, C7 still could not run: gate 3 (approval/review gap),
gate 4 (“reviewed”, not merely present, P-inputs) and gate 5 (D-003 planning-only hold + per-action
authorizations for remote/credential/destructive acts, U1–U5) remain unmet, and no C7 owner
assignment is authorized. **Status: DEFERRED.**

---

## 2. Outside-C7 W-task outputs and ownership

### 2.1 C7’s write limit (unchanged)

C7 may edit **only** `docs/release/runbook.md`, `docs/release/release-state.md`,
`docs/release/ops.md`, `docs/release/README.md`, `docs/release/evidence-index.md`, and
`scripts/doc_drift_sweep.py` (execution plan L187). Everything else named by W1–W8 is a coordinated
prerequisite owned by a separate task.

### 2.2 Per-W output, ownership, approval/status

| W | Output(s) | In C7 six-file set? | Owner / assignment | Approval / status |
|---|---|---|---|---|
| W1 | `plans/phase6-runbook-merge-plan.md` (section mapping + R2 HEAD-pin decision brief) | **No** (`plans/` is not C7’s) | **Separate plan-author task** | **BLOCKED** — no assignment authorized; must be approved (including R2 user/supervisor HEAD-pin decision) before W2 |
| W2 | `docs/release/runbook.md` | **Yes** | C7 | After W1 is approved; requires the §3.3 semantic-preservation diff audit by a **separate reviewer** (audit file outside C7) |
| W3 | `docs/release/release-state.md`, `docs/release/README.md` | **Yes** (both) | C7 | After W2; split into W3a/W3b if the one-file-per-task rule applies |
| W4a | `scripts/doc_drift_sweep.py` | **Yes** | C7 | After W2 and P11; authoring/running only under the lifted hold |
| W4b | `docs/release/sweep-manifest.json` (canonical doc list, frozen-path→MD5, wheel SHA256s, HEAD-pin policy, HELD items) | **No** (not one of the five docs/one script) | **Separate manifest owner** | **BLOCKED** — no assignment authorized; C7 **cannot obtain the sweep result without this owner** |
| W4c | First full sweep report | **No** (report path is not in the C7 set) | **Separate report task** | **BLOCKED** — no assignment authorized |
| W5a | `docs/release/ops.md` | **Yes** | C7 | After Entry 5 + D-001 (CLOSED) locale input |
| W5b | `scripts/a37.py` promotion + registry schema | **No** | **Separate approved code task** (as already stated) | **BLOCKED** — needs its own authorization; not a C7 write |
| W6 | Root-scatter archive moves + supersession banners + archive manifest | **No** | **Separate owner**, user-approved D5 method (as already stated) | **BLOCKED** — destructive move requires user approval |
| W7a | `docs/release/evidence-index.md` | **Yes** | C7 | After W3 + P12 |
| W7b | `DELIVERABLES-INDEX.md` superseded banner | **No** | **Separate index owner** | **BLOCKED** — the file is not tracked and has no worktree copy today (`git ls-files` no match; `find` none); the canonical/archived copy must be located or its supersession recorded by that owner |
| W8a | Lifecycle rehearsal report (404 + empty `list`) | **No** | **Separate lifecycle owner** | **BLOCKED** — remote/credential act needs per-action user authorization (U1–U5 class) |
| W8b | Fresh independent final release-state audit | **No** | **Independent auditor (not C7)** | **BLOCKED** — no assignment; must remain independent of the author |

### 2.3 What this means operationally

- C7-owned work is limited to writing the five `docs/release/*` documents and the sweep script,
  only after the gates. W2’s audit, W4’s manifest and report, W6’s archive moves, W7’s banner and
  W8’s reports are **not** C7 actions.
- The sweep **cannot** be produced by C7 alone: the script (C7) consumes `sweep-manifest.json`
  (manifest owner) and P11 (separately reviewed). Without the manifest owner, there is no sweep
  result to accept — this is a hard prerequisite, not a formality.
- W5/W6 were already separate in the fix; the same treatment is now applied to W1, W4b/W4c, W7b and
  W8a/W8b. All separate assignments are **BLOCKED today** because no assignment or approval exists;
  the plan names the required owner role and the approval that would unblock it, without inventing a
  person.
- C7 may **consume** an approved prerequisite output (e.g. the approved W1 mapping, the new
  `DELIVERABLES-INDEX.md` banner state) but may not author it, and may not claim its completion as
  C7’s own.

---

## 3. Replacement text for the deferred plan

The fix’s gate row (L41), pre-execution checklist (L161), re-evaluation trigger (L199) and conclusion
(L213) must read as follows.

**Gate 1 (table row):**

> **Phase 1 release/evidence — UNRECONCILED, not counted met.** The E6 4/4 acceptance, evidence
> commit `336714b`, tag `v0.2.0` at `b2467ac` and the 12-asset GitHub Release are recorded as
> **Phase 0 released** in `status.md` (L400–415) but as **Phase 1 COMPLETE** in `phase-plan-r5.md`
> (L121–136); ops-docs entry 1 cites the frozen `phase-plan.md` L151 (stale) and `decisions.md` L63
> approves r4 while r4/r5 say unapproved. An authorized reconciliation must name the governing
> revision, rule whether this record is the Phase 1 release evidence, correct the losing label, and
> cite the per-act approvals (D-009; RELEASE CUT “go”). Until then the gate is **not applicable**;
> C7 stays deferred. Evidence: `status.md` L400–415; `phase-plan-r5.md` L6, L121–136;
> `phase-plan-r4.md` L12, L116–129; `phase-plan.md` L79–92; ops-docs L186; execution plan L189.

**Pre-execution checklist item (replaces “Phase 1 release event/evidence exists …”):**

> - [ ] Authorized reconciliation recorded in a durable decision: governing plan revision named;
>       whether the existing E6/tag/release (`336714b`/`b2467ac`/`v0.2.0`, 12 assets) **is** the
>       Phase 1 release evidence or a Phase 0 release; losing labels/citations corrected; approvals
>       and release URL cited. Actual Phase 1 release evidence identified before applying the gate.

**Re-evaluation trigger (replaces “Phase 1 release event/evidence is recorded …”):**

> - The Phase 1/Phase 0 numbering and entry-rule conflict is reconciled by an authorized durable
>   record, and the actual Phase 1 release evidence is identified (existing `v0.2.0` record if ruled
>   Phase 1, otherwise a new separately approved release act).

**Conclusion (replaces “the Phase 1 release event (v0.2.0 is Phase 0)”):**

> C7 stays DEFERRED on: an **unreconciled** Phase 1/Phase 0 release record (the E6/tag/`v0.2.0`
> record exists but its phase label and the binding entry rule are disputed), the gate-3
> approval/review gap, unconfirmed P-input review, and the D-003 planning-only hold plus per-action
> authorizations. The lack of a reconciled Phase 1 release proof is not a lack of any E6/tag record.

---

## 4. Preserved verified items

- **D-001** remains CLOSED (Mac locale ruling, `LC_ALL=C sort` run 2 GREEN) and is not a blocker; its
  locale rule is a drafting input for `runbook.md` §D / `ops.md`.
- The **D-003 planning-only hold** and the U1–U5 publication guards remain in force; push, tag,
  release and PyPI each need separate user approval (`decisions.md` L62, L78–86).
- The C7 gate family (P7/P8/P11/P12 sibling inputs, approval/review, hold) is unchanged; the
  P-input files exist, their “reviewed” status is still unconfirmed.
- The **eight exit criteria**, **Tier-1 = `docs/release/*` + root `README.md`**, the **six-file
  ownership** and the **U1–U5** guards are preserved.
- The sweep script (`scripts/doc_drift_sweep.py`), `docs/release/`, `plans/phase6-runbook-merge-plan.md`,
  `docs/release/sweep-manifest.json` and `DELIVERABLES-INDEX.md` are **absent today**; exit-0 sweep
  remains a future acceptance criterion, not a result.
- C7 is **not DONE**; completion still requires all eight exit criteria, an independent review and
  explicit user sign-off.

---

## 5. Status

**DEFERRED.** C7 is blocked by: the unreconciled Phase 1/Phase 0 release-record conflict (this fix),
the gate-3 approval/review gap, unconfirmed P-input review, the D-003 hold and missing per-action
authorizations, and — for most W1–W8 outputs — the absence of authorized owners for the separate
tasks. No execution, edit, commit, push/tag/release, remote/credential action or gate waiver is
authorized by this document.

---

## 6. Change map (review → this fix)

| Required change | Where addressed |
|---|---|
| RC1 separate Phase 1 release evidence from Phase 0 E6/tag; flag numbering/entry conflict; require authorized reconciliation + actual Phase 1 proof; keep deferred | §1.1–§1.4 (two records, conflict analysis, corrected gate + reconciliation items, deferred), §3 replacement text |
| RC2 explicit outside-C7 outputs/ownership for W1/W4/W7/W8; C7-owned vs prerequisites; no implication C7 can run all W1–W8 or sweep without manifest owner | §2.2 table, §2.3 operational consequences |

---

*Read-only fix 2 of `plans/phase6-c7-deferred-plan-fix-s24.md`; C7 remains deferred.*

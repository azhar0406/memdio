# Phase 6 — C7 deferred plan, fix 4 (session 24)

**Task:** resolve the three required changes in `plans/review-phase6-c7-deferred-plan-fix3-s24.md`
(CHANGES_REQUESTED), which restate the three operative requirements of
`plans/review-phase6-c7-deferred-plan-fix2-s24.md`, against `plans/phase6-c7-deferred-plan-fix3-s24.md`.
This document **fully supersedes** fix 1, fix 2 and fix 3 for every gate, checklist, trigger,
conclusion and residual-status statement; it does not amend selected lines.
**Mode:** READ-ONLY. No source, plan, decision, evidence, workflow or checker file was edited; no
commit, push, tag, release, workflow dispatch or credential action; no benchmark. Only this report
file was written. One network read: unauthenticated, read-only GitHub REST
(`actions/workflows/parity.yml/runs?branch=phase5-parity`) at 2026-12-17T09:35:53Z.
**Concurrent-session note:** a concurrent session's `wip(s24)` commit `a10cb34`
(2026-12-17T09:39:43Z) included this file byte-for-byte as written here (SHA256
`58bd5d52187e2636af6b36933c5c64769ece7cbed1fac52b3d80a498e9159427` for the 432-line version);
this task ran no `git add` or `commit`, and only this file was written by it.
**Capture:** 2026-12-17T09:35–09:38Z, branch `phase5-parity`, HEAD
`247412e387676cc0f71b90ed9de1ebdb94fe47e2` (HEAD moves under concurrent sessions; every fact below is
file content plus local read-only git objects, not HEAD-dependent).
**Provenance limit:** tag `v0.2.0` **was** re-verified locally in this task (`git cat-file -t` = `tag`;
object `2e64101f8aee52457fc71c81962aa1258fa443c4`; dereferences to commit
`b2467acacb42c05c4db637a75cd5ad9ef7b521b9`; tag message “memdio 0.2.0 — Phase 0 release”). Release
publication, asset count and remote tag state are **repository-recorded** (`status.md` L406–408,
`decisions.md` L84–85), not network-verified here.

**Verdict:** C7 remains **DEFERRED**. Gate 1 (Phase 1 release evidence) is restated as **UNRESOLVED —
not counted met**; the wording “inapplicable” used by fix 2 and fix 3 is withdrawn because it resolved
the dispute in the opposite direction. A second, previously conflated prerequisite is now visible on
its own: r5’s **Phase 5 (Rust/Python parity hardening) completion** condition, which is **not** Phase 6
chunk C5 (the audit-trail scribe) and is **not** evidenced as complete. Every inherited
gate/checklist/trigger/conclusion/status statement from fix 1–3 is withdrawn in §2.1 and replaced
wholesale by §3. Review provenance is repaired in §0: the review named `…-fix-s24.md` is
**APPROVED**; the operative review of fix 2 carries **three** requirements, and fix 3 answered a
superseded two-requirement revision of that pathname.

---

## 0. Review provenance and closure map (fix3 review RC3)

### 0.1 The review chain, by content and durable reference

| # | Path | Verdict at HEAD | What it reviewed | Durable form |
|---|---|---|---|---|
| 1 | `plans/review-phase6-c7-deferred-plan-s24.md` | CHANGES_REQUESTED (4 RCs) | the original deferred plan | tracked; 4,270 B |
| 2 | `plans/review-phase6-c7-deferred-plan-fix-s24.md` | **APPROVED** | fix 1 (236 lines) against the four RCs of #1 | tracked at HEAD |
| 3 | `plans/review-phase6-c7-deferred-plan-fix2-s24.md` — **revision A** | CHANGES_REQUESTED — **2 RCs** (RC1 Phase 1 release evidence vs the completed Phase 0 E6/tag; RC2 outside-C7 W outputs/ownership) | fix 1 | commit `2ec4c70`, file `plans/review-phase6-c7-deferred-plan-fix2-s24.md`; commit is reachable from HEAD (`merge-base --is-ancestor 2ec4c70 HEAD` = true; branch `phase5-parity`) |
| 4 | same path — **revision B (current)** | CHANGES_REQUESTED — **3 RCs** (1 Phase 5 prerequisite; 2 whole inherited gate; 3 review provenance) | fix 2 | commit `fba1087`; matches the working-tree file (mtime 08:56Z, 2,865 B) |
| 5 | `plans/review-phase6-c7-deferred-plan-fix3-s24.md` | CHANGES_REQUESTED — 3 RCs, same substance as #4 | fix 3 | committed `247412e`, 2026-12-17T09:33:19Z |

Consequences for provenance:

- **#2 is APPROVED and remains so.** It certifies that fix 1 resolved the four original RCs of #1.
  It does **not** clear #3, #4 or #5: those findings were raised after it, against later content.
- **fix 3 quoted revision A.** Its header (fix 3 L3–5) says “the two required changes in
  `plans/review-phase6-c7-deferred-plan-fix2-s24.md`” and it quotes RC1 (Phase 1 release evidence)
  and RC2 (outside-C7 W outputs) — exactly revision A’s two requirements. At fix 3’s 08:53Z capture
  that was the file’s content (revision A committed 08:35Z; revision B’s file mtime is 08:56Z and it
  was committed at 09:15Z), so the quotation is traceable; it is **not** the operative review today.
  Revision A is identified here **by content plus the durable `2ec4c70` reference**, so the trail
  survives the pathname being replaced.
- **The operative review is revision B (#4), restated by #5.** Its three requirements are the ones
  this fix must answer; fix 3 did not answer them.
- No review item is claimed closed by this document. Closure is the reviewer’s verdict.

### 0.2 Closure map — mapped, not claimed closed

| Requirement (#4 RC = #5 RC) | Where addressed here | What remains the reviewer’s call |
|---|---|---|
| **RC1** Phase 5 prerequisite: Phase 5 is the parity-hardening phase, not Phase 6 chunk C5; separate r5’s phase-level prerequisite from C7’s independence of C1–C6; request authorized clarification without inventing a C5 dependency or treating Phase 5 as complete; make the unresolved prerequisite visible in the operative gate/checklist/status with current evidence and capture time | §1.1–§1.5; §2.5 row **1b**; §3.3 bullets 1–2; §3.4–§3.6 | whether the separation and visibility are sufficient |
| **RC2** Replace the entire inherited gate consistently; supersede all prior fix1/fix2 gate, checklist, trigger, conclusion and residual-status language (including fix 1 :219); state E6 4/4 ACCEPTED under D-007 despite raw exit 1 / `gate.passed=false`, not raw PASS; flag ops-docs’ four-PASS requirement as stale; remove the asserted mandatory new release; preserve r5’s conditional release-scope-declined alternative; use “unresolved / not counted met”, not “inapplicable” | §2.1 (19 superseded locations), §2.2, §2.3, §2.4, §2.5, §3.1–§3.6 | acceptance of the complete supersession |
| **RC3** Repair review provenance and the closure map: the named `review-…-fix-s24.md` is APPROVED; the operative fix2 review has three different requirements; identify the predecessor by content or durable reference; map each of the three; avoid “already closed” claims | §0.1–§0.3, §6 | adequacy of the provenance record |

### 0.3 The fix3 review’s anchors, specifically

The fix3 review cites `:3–5,26–37,296–302`:

- `:3–5` — fix 3’s header cited “the two required changes in `review-phase6-c7-deferred-plan-fix2-s24.md`”;
  corrected by §0.1 (revision A vs revision B; the named fix review is APPROVED).
- `:26–37` — fix 3’s §0 asserted the two requirements were “closed”; replaced by §0.2’s
  mapped-not-closed table and by §6’s mapping of the three operative requirements.
- `:296–302` — fix 3’s change map repeated the two-RC framing; replaced by §6 below.

---

## 1. The Phase 5 prerequisite (Phase 5 ≠ Phase 6 C5)

### 1.1 Two unrelated things

| Item | What it is | Where | Dependencies |
|---|---|---|---|
| **Phase 5** | **Rust/Python parity hardening** — a *phase-level* prerequisite | `plans/phase-plan-r5.md` L230–250; exit criteria `plans/phase5-exit-criteria.md` L5–20 (16 items) | Phase 2 CI green (or an earlier harness start), not Phase 6 chunks |
| **Phase 6 chunk C5** | **Audit-trail scribe** — a *chunk-level* task | `plans/phase6-execution-plan.md` L173–177 (`plans/reference-manifest.txt`, `plans/archive/CONSOLIDATION-SUMMARY.md`) | C1, C2, C3, C4 |
| **C7 independence clause** | “independent DAG branch (does not depend on C1–C6, but never touches C1–C6 files)”; DAG `C1→C4`, `C2→C4`, `C3→C4`, `C4→C5→C6`, C7 branches separately | execution plan L189, L191 | C7’s own entry gate |

Two consequences, stated plainly:

1. Phase 5 has nothing to do with C5. The parenthetical claims “C5 is Phase 5” (fix 2 L68) and
   “C5 lives in Phase 5” (fix 3 L85) are **false and are withdrawn**.
2. C7’s declared independence from Phase 6 chunks C1–C6 says nothing about the **phase-level**
   Phase 5 condition in r5’s Phase 6 entry. Neither statement entails the other, in either direction;
   the earlier text treated them as the same thing.

### 1.2 The inherited clause

`plans/phase-plan-r5.md` L259 reads:

> **Entry (matching edge 9):** Phase 1 ends at the release cut **or the release scope is explicitly
> declined** (OQ-7) — **and** Phase 5 complete.

- This is an entry condition on **Phase 6 as a whole**, written in r5.
- It is separate from the C7 cell (execution plan L189: “Phase 1 release + D-001 resolved + plan
  approval + sibling inputs landed/reviewed + planning-only hold lifted; independent DAG branch”).
- Neither text may be rewritten by C7; the applicability question needs an authorized answer (§1.4).
- The clause also carries the **declined-release** alternative, which is preserved in §2.3.

### 1.3 Current Phase 5 position (evidence, with capture time)

- **Parity CI**, branch `phase5-parity` (unauthenticated REST, captured **2026-12-17T09:35:53Z**):
  `total_count = 10`, **0 successful**, 9 **queued** with no conclusion — `247412e3` 09:33:28Z,
  `fba10873` 09:15:53Z, `c53a2240` 08:51:36Z, `b413cdf8` 08:38:52Z, `e7c2381f` 08:36:45Z,
  `2ec4c702` 08:35:35Z, `387ac31f` 08:31:53Z, `d468cfc5` 08:30:25Z, `dfdef82e` 08:28:19Z — and 1
  completed **failure** `8a16bade` (2026-12-12T19:34:12–19:37:47Z). No green run exists in this
  workflow’s history on this branch. Queued is **not** failed and **not** green.
- **Criterion 13** (“CI parity matrix is green for every claimed target”: Ubuntu and macOS × Python
  3.11–3.14 × `MEMDIO_USE_RUST=0,1` = 16 jobs, no target silently dropped) — **BLOCKED / NOT GREEN**
  per `plans/work-p5-c13-status-fix-s24.md`, re-captured 2026-12-17T07:49:00Z.
- **Criterion 11 evidence** — **PARTIAL**: 3 of 8 parity tests have frozen-state evidence, 5 do not
  (`plans/work-p5-c11-test-evidence-s24.md`, 2026-12-17T07:59Z; the ECC grep itself passes).
- **r5’s own Phase 5 checklist is stale**: L245 still says “MSRV 1.79.0 per `rust-toolchain.toml`”,
  while the approved pin is **1.85.0** (vote `v1797491336`, decision A; `decisions.md` L190–206;
  `memdio-rs/rust-toolchain.toml` channel `1.85.0` at HEAD, committed `dfdef82` 08:28Z). Phase 5
  cannot be certified against an unamended r5 checklist.

**Therefore “Phase 5 complete” is not evidenced.** It must not be treated as satisfied and must not
be treated as failed: the 16-job matrix has never run to a conclusion in this workflow’s history.

### 1.4 What the authorized decision must determine (replaces fix 3’s item (e))

The durable reconciliation record must state:

- **(e1)** whether the r5 L259 phase-level “Phase 5 complete” condition **binds C7’s entry**, and if
  so how completion is evidenced — the 16 criteria of `plans/phase5-exit-criteria.md` (criterion 13
  green on the full matrix, criteria 11–16 evidenced) with the r5 L243–247 checklist corrected to the
  1.85.0 pin;
- **(e2)** or, if it does not bind C7, why not — whether C7’s declared independence from Phase 6
  chunks C1–C6 was intended to cover the phase-level clause. That must be a recorded decision, not an
  inference by C7 or by this document;
- **(e3)** the correction, if any, to r5 L259 or to the C7 cell, whichever the decision makes
  non-binding.

Constraints on that decision: it may **not** create a C5 dependency (C5 is a Phase 6 chunk; C7 does
not depend on it), and it may **not** declare Phase 5 complete without evidence. If the condition
binds C7, C7 waits until Phase 5’s exit is evidenced; if it does not, the durable record must say so.

### 1.5 Gate-1b statement (authoritative for this plan)

> **Phase 5 (Rust/Python parity) phase-level prerequisite — UNRESOLVED / NOT EVIDENCED COMPLETE.**
> r5 L259 makes “Phase 5 complete” an entry condition for Phase 6 *and* preserves the declined-release
> alternative. Phase 5 is the parity-hardening phase (r5 L230–250), **not** Phase 6 chunk C5
> (audit-trail scribe, execution plan L173–177); C7’s independence from Phase 6 chunks C1–C6
> (execution plan L189) does not decide the phase-level clause. As captured 2026-12-17T09:35:53Z,
> `parity.yml` on `phase5-parity` has 10 runs — **0 successful**, 9 queued, 1 failed (2026-12-12);
> criterion 13 is BLOCKED/NOT GREEN (07:49Z) and criterion 11 is PARTIAL 3/8 (07:59Z); r5’s checklist
> still cites MSRV 1.79.0 against the approved 1.85.0 pin. Whether this prerequisite binds C7, and how
> completion is evidenced, requires an authorized recorded decision; C7 may not assume either answer,
> may not invent a C5 dependency, and may not declare Phase 5 complete.

---

## 2. The whole inherited gate, replaced

### 2.1 Supersession declaration (every prior operative location)

| Document | Location | Prior operative content (quoted or paraphrased) | Disposition |
|---|---|---|---|
| fix 1 | L41 (gate-1 row) | “E6 four runs PASS … **UNMET** … `v0.2.0` is Phase 0” | **Superseded** |
| fix 1 | L161 (checklist) | “Phase 1 release event/evidence exists (E6 four runs PASS; P7 tag cut under user authorization)” | **Superseded** |
| fix 1 | L199 (trigger) | “Phase 1 release event/evidence is recorded (E6 four runs PASS + P7 tag under authorization)” | **Superseded** |
| fix 1 | L213–217 (conclusion) | “C7 stays **DEFERRED** on genuinely unmet gates: the Phase 1 release event (`v0.2.0` is Phase 0)…” | **Superseded** |
| fix 1 | **L219–220 (residual status)** | “**Status:** DEFERRED — awaiting Phase 1 release evidence + approval/review reconciliation + sibling input review + D-003 hold lift and per-action user authorizations. C7 is not DONE.” | **Superseded** — this is the residual status line the review names |
| fix 2 | §1.3 L76–79 (gate statement) | “UNRECONCILED — cannot be counted met; not declared unmet either … the gate is **inapplicable** until…” | **Superseded** |
| fix 2 | L98–102 | “If (b) is answered **no**, a **new, separately approved Phase 1 release act** is required … `v0.2.0` then cannot be reused” | **Superseded** (mandatory-new-release assertion removed; §2.3) |
| fix 2 | L165–173 (gate row) | “… Until then the gate is **not applicable** …” | **Superseded** |
| fix 2 | L177–180 (checklist) | single reconciliation item | **Superseded** |
| fix 2 | L184–186 (trigger) | “(existing `v0.2.0` record if ruled Phase 1, otherwise a new separately approved release act)” | **Superseded** |
| fix 2 | L190–193 (conclusion) | “C7 stays DEFERRED on: an **unreconciled** Phase 1/Phase 0 release record …” | **Superseded** |
| fix 2 | L217–221 (status) | “**DEFERRED.** C7 is blocked by: the unreconciled Phase 1/Phase 0 release-record conflict …” | **Superseded** |
| fix 3 | §1.5 L106–112 | “… The gate is **inapplicable** until an authorized reconciliation resolves §1.6…” | **Superseded** |
| fix 3 | §1.6(g) L137–140 | “if (b) = no, a **new, separately approved Phase 1 release act** is required … and `v0.2.0` cannot be reused” | **Superseded** (§2.3) |
| fix 3 | §3 L208–219 (gate row) | “… Until then the gate is inapplicable …” | **Superseded** |
| fix 3 | §3 L221–227 (checklist) | single reconciliation item | **Superseded** |
| fix 3 | §3 L229–233 (trigger) | “(the existing `v0.2.0` record if ruled Phase 1; otherwise a new separately approved release act)” | **Superseded** |
| fix 3 | §3 L235–240 (conclusion) | “C7 stays DEFERRED on: an **unreconciled** Phase 1/Phase 0 release record …” | **Superseded** |
| fix 3 | §5 L288–292 (status) | “**DEFERRED.** C7 is blocked by: the unreconciled Phase 1/Phase 0 release-record conflict …” | **Superseded** |

**Rule.** After this document, **§3 is the only operative gate/checklist/trigger/conclusion/status
text** for C7. Any sentence in the original deferred plan, fix 1, fix 2 or fix 3 that conflicts with
§3 is withdrawn — explicitly including fix 1 L219 and the `Status` paragraphs of fix 2 (L217–221) and
fix 3 (L288–292). No “partially amended” reading is permitted, and no earlier status line may be
copied forward.

The W-table and ownership text of fix 3 §2.1–§2.4 is **retained** as verified by review #4; it is
prerequisite/ownership material, not gate text, and §3.7 points to it.

### 2.2 E6 acceptance, stated exactly

- Raw result: **all four E6 runs exited 1 with `gate.passed == false`**, failures limited to the two
  deferred Rust-semantic items; **4/4 independently ACCEPTED** under the ratified OQ-2/D-007
  two-level contract (r5 L131 “raw exit 1 preserved, 4/4 ACCEPTED”; r5 L144 “all four runs exit 1 /
  `gate.passed == false` … separately ACCEPTED under E3=B; no PASS relabel”; `decisions.md` L60;
  `status.md` L397–398 “ACCEPTED, 4/4 E3=B stands”).
- Correct phrase: “E6 4/4 executed and independently ACCEPTED under D-007 (raw exit 1 /
  `gate.passed=false` preserved)”.
- **Stale phrase:** `plans/phase6-ops-docs.md` §6 entry 1, L186 — “Phase 1 released per
  `plans/phase-plan.md` L151 — i.e., **E6 four runs PASS**, tag cut …”. Both the citation (L151 is a
  Confidence line; Phase 6’s entry is L156) and the **four-PASS requirement** are stale: nothing may
  be labelled PASS where a run exit-1’d (r5 L136). This wording is a **reconciliation item** (§3.3),
  not a gate the C7 owner may reinterpret.
- No inherited text may state or imply “E6 four runs PASS” as a requirement or as a result. The only
  correct formulation is the D-007 acceptance, with the raw exit-1 fact attached.

### 2.3 The release branch: no asserted new-release mandate

The authorized decision determines (i) the applicable entry rule and (ii) acceptable evidence. This
document does not pre-decide either. The possible outcomes remain open and must include at least:

1. the existing E6 / `336714b` / `b2467ac` / `v0.2.0` / 12-asset record **is** the Phase 1 release
   evidence (r5’s position), with the `status.md` Phase 0 labels corrected; or
2. the record is **not** Phase 1 evidence, and the authority determines what evidence is acceptable —
   which may be a separately approved new act, **or may be nothing further** if the release scope is
   explicitly declined: r5 L146 (“If the user declines release scope entirely (OQ-7), Phase 1 ends at
   step 2 and edge 9 resolves as ‘release scope declined’”) and r5 L259 (“Phase 1 ends at the release
   cut **or the release scope is explicitly declined** (OQ-7)”). The declined branch satisfies the
   release half of the entry condition; it must not be presented as impossible or as forcing a new
   tag; or
3. another authorized form that the decision names.

**Removed assertions (superseded):** “a new, separately approved Phase 1 release act is required …
`v0.2.0` cannot be reused” (fix 2 L100–102; fix 3 L137–140) and the parallel parentheticals in the
triggers (fix 2 L184–186; fix 3 L229–233). A new act is **one permitted outcome**, never a mandated
one; this document does not authorize it. And no release outcome alone unblocks C7 (gate 1b, gate 3,
P-inputs and D-003 remain).

### 2.4 “Unresolved — not counted met” replaces “inapplicable”

Fix 2 and fix 3 called gate 1 “inapplicable”, which is itself a ruling on the dispute and therefore a
unilateral settlement. The correct status language is:

- **UNRESOLVED — not counted met.** This is a scheduling status only: C7 may not treat the gate as
  passed while the governing record is unreconciled.
- Not asserted **unmet**: the event set exists and is not denied.
- Not asserted **met**, and not “inapplicable”: neither side of the dispute is adopted.

The same wording applies to gate 1b, where it is the clause’s applicability that is unresolved.

### 2.5 Operative gate table (the complete gate, no inherited residue)

| # | Gate | Status | Evidence (captured 2026-12-17T09:35–09:38Z) |
|---|---|---|---|
| 1 | **Phase 1 release event/evidence** (ops-docs §6 entry 1; r5 L121–136; `status.md` L400–418) | **UNRESOLVED — not counted met** | E6 4/4 **ACCEPTED under D-007** with raw exit 1 / `gate.passed=false`; evidence commit `336714b`; plans commit `b2467ac`; annotated tag `v0.2.0` object `2e64101f…` → `b2467ac` (locally re-verified 09:37Z); 12-asset GitHub Release **as recorded** (`status.md` L406–408; `decisions.md` L84–85). Label dispute: “Phase 0 is released. Remaining work is Phase 1+” (`status.md` L400–409) and “Phase 1 exit review” (L418) vs “Phase 1 … COMPLETE … `Met (R5)`” (r5 L121–136), with r5 L15 still calling the plan unapproved and `decisions.md` L63 approving r4. ops-docs L186 “E6 four runs PASS” and its L151 citation are **stale**. |
| 1b | **Phase 5 (Rust/Python parity hardening) phase-level prerequisite** (r5 L259; **not** Phase 6 C5 = execution plan L173–177) | **UNRESOLVED / NOT EVIDENCED COMPLETE** | §1.3: 10 parity runs, **0 successful**, 9 queued, 1 failed `8a16bade` (2026-12-12), captured 09:35:53Z; criterion 13 BLOCKED/NOT GREEN (07:49Z); criterion 11 PARTIAL 3/8 (07:59Z); r5 L245 MSRV 1.79.0 stale vs the approved 1.85.0 pin. |
| 2 | **D-001 ruled by user** (ops-docs §6 entry 2) | **SATISFIED — CLOSED/ACCEPTED** | `decisions.md` L6–16, L59; its locale content is a drafting input for runbook §D / `ops.md`, not a blocker. |
| 3 | **Plan approval + this C7/ops-docs plan R4-reviewed** (ops-docs §6 entry 3) | **PARTIAL** | `decisions.md` L63 approves “Phases 1-6 … as written in `plans/phase-plan-r4.md`”; r4 L12 and r5 L15 still say unapproved / INFERRED; the specific C7/ops-docs R4 review is not confirmed (ops-docs L188; `backlog.md` L36). |
| 4 | **P-inputs landed and reviewed** (P7/P8/P11/P12) | **LANDED, REVIEW UNCONFIRMED** | Files exist; P12 (`plans/evidence-index.md`) was generated 2026-12-11 at `62096dd`, “0 tags”, headers only — predates the release cut; P7 last commit `b2467ac`, P8/P11/P12 `753805d`. |
| 5 | **D-003 hold lifted + per-action authorizations** (ops-docs §6 entry 5) | **UNMET** | `decisions.md` L26–30 (no source changes, remote access, benchmarks or commits); U1–U5 (`plans/phase6-user-gated-items.md` L5–13); `decisions.md` L62 default for new acts, L78–86 limited to the 2026-12-11 acts. |

All six rows are **conjunctive**; elapsed time never satisfies or relaxes any of them.

---

## 3. Operative replacement text (the only live version)

### 3.1 How to apply

Replace the gate table, pre-execution checklist, re-evaluation trigger, conclusion and status of the
deferred C7 plan — and every equivalent block in fix 1, fix 2 and fix 3 listed in §2.1 — with
§3.2–§3.6. Nothing else remains operative. The W-table/ownership text of fix 3 §2.1–§2.4 is retained
by reference (§3.7).

### 3.2 Gate table

> Use §2.5 verbatim (six rows: 1, 1b, 2, 3, 4, 5) with its captured evidence and dates. Gate 1 and
> gate 1b each carry “UNRESOLVED”, never “inapplicable”. Gate 1’s row must state the D-007 acceptance
> (raw exit 1 / `gate.passed=false` preserved) and list the stale ops-docs four-PASS wording as a
> reconciliation item.

### 3.3 Pre-execution checklist (all items, all conjunctive)

> - [ ] **Authorized reconciliation recorded** in a durable decision (`decisions.md` or equivalent)
>       that fixes: (a) the governing revision for C7’s entry (r5 vs r4 vs the frozen
>       `phase-plan.md`); (b) the event→phase mapping (is the E6 / `336714b` / `b2467ac` / `v0.2.0` /
>       12-asset set the Phase 1 release evidence, or not); (c) whether the r5 L259 “Phase 5
>       complete” **phase-level** condition binds C7 and how completion is evidenced — **without**
>       creating a C5 dependency and **without** declaring Phase 5 complete; (d) correction of the
>       losing records: `status.md` L409/L418 or r5 L123/L135–136; ops-docs L186 (stale L151 citation
>       **and** the stale four-PASS wording → D-007 acceptance wording); the C7 cell’s “D-001
>       resolved” (execution plan L189); the r5 Phase 5 checklist’s MSRV 1.79.0 line; (e) the
>       approval-chain statement (which revision is approved; whether the r4/r5 “unapproved until the
>       user accepts / INFERRED” caveat is lifted for Phases 1–6); (f) the acceptable release evidence
>       under the determined rule, **including** the r5 OQ-7 “release scope explicitly declined”
>       branch as a permitted outcome (r5 L146, L259); (g) fresh remote re-verification of the tag and
>       release assets at reconciliation time (D-009; RELEASE CUT “go”, `decisions.md` L78–86; tag
>       object `2e64101f…` → `b2467ac`;
>       `https://github.com/azhar0406/memdio/releases/tag/v0.2.0`).
> - [ ] **If the decision in (c) makes Phase 5 binding:** Phase 5 exit evidenced — the 16 criteria of
>       `plans/phase5-exit-criteria.md`, criterion 13 green on the full 16-job matrix, criteria 11–16
>       evidenced, checklist corrected to the 1.85.0 pin. **If it makes it non-binding:** the durable
>       record says so explicitly. **No C5 dependency is created either way.**
> - [ ] Gate 3 reconciled: approval target and the C7/ops-docs R4 review recorded.
> - [ ] P7/P8/P11/P12 **reviewed** (not merely present) and current at the point of use.
> - [ ] D-003 hold lifted and each remote/credential/destructive action separately user-authorized
>       (U1–U5 class).
> - [ ] C7 owner assigned by an authorized task (the plan names the role “Ops-docs owner (Dev G)”,
>       execution plan L186; no person is invented here).

### 3.4 Re-evaluation trigger

> Re-open for a **fresh evidence review** when **all** of the following exist, each with dated
> evidence:
> - a durable authorized reconciliation covering §3.3 (a)–(g), including the Phase 5 applicability
>   decision;
> - if Phase 5 is binding, Phase 5 exit evidenced (criterion 13 green on the claimed matrix; no
>   queued or missing jobs);
> - gate 3 reconciled and the C7/ops-docs plan review recorded;
> - P-inputs reviewed and current;
> - D-003 lifted with the needed per-action authorizations;
> - an explicit user authorization to execute C7 that names the owner.
>
> Elapsed time never relaxes, drops or auto-satisfies a gate; any change needs a durable explicit
> decision. Triggering a re-review is not gate satisfaction.

### 3.5 Conclusion

> C7 stays **DEFERRED** on: gate 1 **unresolved — not counted met** (the E6 / `336714b` / `b2467ac` /
> `v0.2.0` / 12-asset record exists and E6 4/4 was **ACCEPTED under D-007** with raw exit 1 /
> `gate.passed=false`; its phase label, governing revision and binding entry rule are disputed, and
> the ops-docs four-PASS wording is stale); gate 1b **unresolved / not evidenced complete** (Phase 5
> is the parity-hardening phase, not C5; 0 green parity runs, criterion 13 blocked, criterion 11
> partial); gate 3 partial; P-input review unconfirmed; and the D-003 hold with missing per-action
> authorizations. “No reconciled Phase 1 proof” is not “no E6/tag record”; “Phase 5 not evidenced
> complete” is not “Phase 5 failed”. D-001 is CLOSED and is not a blocker. C1–C6 are not a
> dependency. No execution, edit, commit, push/tag/release, remote/credential action or gate waiver is
> authorized here.

### 3.6 Status (the single residual status line)

> **Status:** DEFERRED — awaiting (1) an authorized reconciliation of the Phase 1 release
> evidence/label/entry rule, including the D-007 acceptance wording and the r5 OQ-7 declined-release
> alternative; (2) an authorized decision on whether the r5 L259 Phase 5-complete **phase-level**
> prerequisite binds C7, with Phase 5 exit evidenced if it does; (3) the gate-3 approval/review
> reconciliation; (4) P-input review and freshness; and (5) the D-003 lift plus per-action user
> authorizations. C7 is not DONE. No gate is waived or relaxed by elapsed time.

### 3.7 Retained (not superseded)

The W1–W8 output/dependency/owner table and the consume-never-author rule of fix 3 §2.1–§2.4 stand as
verified by review #4; they are prerequisite/ownership facts, not gate text. Where they reference the
§1 gate, they read with §3.2’s gate-1 wording.

---

## 4. Preserved verified facts and absences

### 4.1 Facts kept

- **D-001** is CLOSED/ACCEPTED (`decisions.md` L6–16, L59); its locale content is a drafting input
  for `runbook.md` §D / `ops.md`, not a blocker.
- **U1–U5** guards (`plans/phase6-user-gated-items.md` L5–13) remain; `decisions.md` L62 is the
  standing default for new acts, L78–86 authorized only the 2026-12-11 acts; neither contradicts the
  other and neither authorizes a future act.
- The **eight ops-docs §6 exit criteria**, **Tier-1 = `docs/release/*` + root `README.md`**, the
  **six-file C7 ownership** (execution plan L187) and C7’s independence from Phase 6 chunks C1–C6
  (L189, L191) are unchanged.
- Tag `v0.2.0`: annotated tag object `2e64101f…`, dereferences to `b2467ac…` (local verification
  09:37Z). Release publication and 12 assets: as recorded (`status.md` L406–408, `decisions.md`
  L84–85), not network-verified here.
- P12 is `plans/evidence-index.md`, generated 2026-12-11 at `62096dd` with “0 tags” and headers only —
  stale relative to the release cut.
- C7 is **not DONE**: all eight exit criteria, an independent review and explicit user sign-off
  remain.

### 4.2 Absences (re-checked 2026-12-17T09:37:40Z)

`docs/release/`, `docs/release/sweep-manifest.json`, `scripts/doc_drift_sweep.py`,
`plans/phase6-runbook-merge-plan.md` and `DELIVERABLES-INDEX.md` are absent from the worktree. The
sweep exit 0 remains a future acceptance criterion, not a result.

### 4.3 DELIVERABLES-INDEX.md, precisely (unchanged)

Not in the worktree and not tracked; no reachable commit contains a path matching `*DELIVERABLES*`;
the only occurrence is the name inside `plans/evidence-index.md` (L134). W7b’s banner has no in-repo
target; the index owner must locate the artifact or have the criterion re-scoped.

### 4.4 Limitations

Repository files and local git objects only, plus the one unauthenticated REST read of parity runs at
09:35:53Z. No build, test or benchmark was run; no sweep; no remote verification of release assets.
Parity-run conclusions are as the API returned (a queued run has no conclusion). C11/C13 figures are
quoted from those read-only reports at their stated capture times.

---

## 5. Unresolved and blocked (summary)

| Gate / item | Status |
|---|---|
| Gate 1 — Phase 1 release event/evidence | **UNRESOLVED — not counted met** |
| Gate 1b — Phase 5 (parity hardening) phase-level prerequisite (r5 L259; not C5) | **UNRESOLVED / NOT EVIDENCED COMPLETE** |
| Gate 3 — plan approval and C7/ops-docs review | **PARTIAL** |
| Gate 4 — P-input review and freshness | **UNCONFIRMED** |
| Gate 5 — D-003 hold and per-action authorizations | **UNMET** |
| W outputs outside the six-file set | **BLOCKED / unassigned** (fix 3 §2.2) |
| C7 execution | **NOT AUTHORIZED** (D-003 planning-only hold) |

No gate is waived, no owner is invented, and no C7 edit, commit, source change or remote action is
authorized here.

---

## 6. Change map (fix3 review → fix4)

| Review requirement (#5; identical to #4) | Where addressed |
|---|---|
| **RC1** Phase 5 prerequisite: Phase 5 ≠ C5; separate the phase-level prerequisite from C1–C6 independence; authorized clarification without a C5 dependency or an assumed completion; visible in gate/checklist/status with current evidence and capture time | §1.1 (two items + independence clause), §1.2 (r5 L259 quoted), §1.3 (10 parity runs / 0 green; criterion 13 blocked; criterion 11 partial; stale MSRV; 09:35:53Z), §1.4 (e1–e3 + constraints), §1.5 (gate-1b statement), §2.5 row 1b, §3.3 bullets 1–2, §3.6 |
| **RC2** Whole inherited gate: supersede all prior fix1/fix2 gate, checklist, trigger, conclusion and residual status (incl. fix 1 :219); E6 4/4 ACCEPTED under D-007 despite raw exit 1 / `gate.passed=false`, not PASS; ops-docs four-PASS stale; no asserted mandatory new release; preserve r5’s declined-release alternative; “unresolved / not counted met”, not “inapplicable” | §2.1 (19 superseded locations, incl. fix 1 L219–220), §2.2 (D-007 wording + stale ops-docs L186), §2.3 (three outcomes; declined branch at r5 L146/L259; removed mandate), §2.4 (status wording), §2.5 (complete six-row gate), §3.1–§3.6 |
| **RC3** Provenance and closure map: the named `review-…-fix-s24.md` is APPROVED; the operative fix2 review has three requirements; identify the predecessor by content/durable reference; map each of the three; no “already closed” claims | §0.1 (five-row chain; revision A at `2ec4c70`, revision B at `fba1087`/HEAD), §0.2 (mapped-not-closed table), §0.3 (fix3 anchors), §6 |

Verified items from the fix3 review are retained: r5 L259 carries the Phase 5 clause and the
declined-release route; r5 L131/L144 record E6 raw exit 1 with ACCEPTED; the local tag resolves to
`b2467ac`; D-003 and the authorization holds stand; no source, operational evidence or Git state was
changed and no benchmark was run.

---

*Read-only fix 4 of the C7 deferred plan; C7 remains deferred, gate 1 unresolved (not counted met),
the Phase 5 phase-level prerequisite visible and unevidenced, all prior gate text superseded, and no
gate waived or owner invented.*

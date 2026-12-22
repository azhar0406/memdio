# Phase 6 — Phase 2 Work-Item Outline Scaffold — fix 2 (s24)

**Task:** resolve the three required changes in `plans/review-p6-phase2-scaffold-s24.md`
(CHANGES_REQUESTED) against `plans/work-p6-phase2-scaffold-s24.md`. This file supersedes the
scaffold where they differ.
**Mode:** Read-only planning outline. It authorizes no edits, moves, tests, publication or remote
work, and decides no user question.
**Capture:** 2026-12-17T09:36Z–09:41Z, branch `phase5-parity`, HEAD `247412e` (HEAD moved during
this work; every live statement below is timestamped and none is a claim about review time).

**Bottom line:** the DAG, the project-Phase-2 separation and the planning-only hold are retained.
The three review findings are corrected: (1) C7's phase/release entry is presented as
**UNRECONCILED** — the events are recorded, but the phase label, binding revision and applicable rule
conflict across `status.md`, `backlog.md`, `phase-plan-r5.md` and `phase6-ops-docs.md` §6, and this
scaffold no longer asserts that separate Phase 1 evidence exists or must be produced; (2) the
`plans/README.md` C1/C3 ownership conflict, C7's exact five-file+script edit set, and C1's naming
amendment / C5's recorded hold are exposed verbatim as unresolved preconditions; (3) entry
preconditions are separated from chunk end gates and from C6's terminal gate, C6 must run all §3
acceptance checks, and D-006 is described as nine recorded moves rather than a general
archive-over-delete policy.

**Terminology guard:** “Phase 2” here means the requested planning/work-outline stage for Phase 6;
it is **not** the project roadmap’s “Phase 2 — Restore Python CI to green.” The P6 execution plan
calls its workstreams **chunks C1–C7**. No new P6 chunk or dependency is created by this scaffold.
“Phase 5” in §1.4 is the project roadmap’s parity-hardening phase, not P6 chunk C5.

---

## 0. Review closure map

| Required change (review) | Closed in |
|---|---|
| RC1 — reconcile, not decide, C7 release and phase entry (`:34–41,76–78,156–166,176–188,196–201`) | **§1.3–§1.4, work item H, §4, §5** — event facts separated from the disputed label/rule; ops-docs §6 marked stale and not applied; r5's declined-release branch preserved; r5:259 Phase 5 clause flagged unresolved; C7 stays HOLD |
| RC2 — expose exact ownership/review conflicts (`:82–91,107–116,156–159`) | **§1.5, work items B/D/H** — `plans/README.md` C1/C3 conflict and its approval chain; C7's exact edit set; C1's reviewed amendment and C5's recorded hold as named preconditions |
| RC3 — entry vs end gates and evidence accuracy (`:28–32,73–75,86–91,144–153,180–188`) | **§2.1, §3, §4** — entry precondition vs chunk end gate vs terminal gate defined and applied; C6 runs all six §3 checks; D-006 corrected; readiness states timestamped with required live recheck |

---

## 1. Grounding and current decision context

### 1.1 Capture and sources

Sources consulted at the capture time: `plans/phase6-execution-plan.md` (chunks, §3 checks, §5 user
decisions); `plans/phase6-ops-docs.md` (C7 source plan, §6 entry/exit); `plans/phase-plan-r5.md`
(project phase revisions and edges); `plans/phase-plan.md` (frozen R1 banner); `decisions.md`
(D-001, D-003, D-006, D-007, D-009, D-010/D-011, release block); `status.md` §§18–19 and the session-5
continue point; `backlog.md`; `plans/work-p6-readiness-gate-table-s24.md` and its review; the C1–C7
prep/checklist/review/work files named in the work items; `plans/phase6-c3-prep-fix-s24.md`;
`plans/phase6-c5-execution-checklist-fix3-s24.md`; `plans/work-p6-c4-linkgate-analysis-s24.md`.

All verdicts and counts below are a **snapshot at 09:36–09:41Z** on a shared, actively written
worktree. They must be re-derived before any execution; §1.2 names the successor files to recheck.

### 1.2 Recorded per-chunk state at capture (timestamped; recheck required)

The approved readiness table (`plans/work-p6-readiness-gate-table-s24.md`, reviewed APPROVED at
08:56) captured its own state at `2026-12-17T08:25:27Z` and recorded **0 READY, C1–C6 BLOCKED,
C7 HOLD**. It is already partly stale (examples: it lists the C6 test-matrix fix2 as unreviewed; that
fix2 was approved at 08:59; it predates the C7 fix3 review). Use it as a snapshot, not a source of
truth.

| Chunk | Governing artifact(s) at capture | Latest review state (UTC) | Newer/unreviewed successor to recheck |
|---|---|---|---|
| C1 | `phase6-c1-execution-checklist-s24.md`; `work-phase6-c1-readme-ref-inventory-fix2-s24.md` | checklist **APPROVED** 06:54 (kept blocked); inventory predecessor **CHANGES_REQUESTED** 04:38 | inventory fix2 (08:08) unreviewed at capture |
| C2 | Q1 note, Q2 options fix3, disposition final-table fix, vote-prep fix, Q5 perf-table fix | **APPROVED** 09:09, 08:54, 08:59, 07:51, 07:05 respectively | no Q1/Q2/Q5 USER ruling found in `decisions.md` (checked 09:36Z) |
| C3 | `phase6-c3-prep-fix-s24.md`, `phase6-c3-live-inventory-fix-s24.md` | **APPROVED** 07:49 and 07:50 | `work-p6-c3-prep-final-recheck-fix2-s24.md` (09:36) **unreviewed**; the 09:18 fix it supersedes is **CHANGES_REQUESTED** (review 09:33); final-inventory work review 08:52 **CHANGES_REQUESTED** |
| C4 | rewrite fix2, consolidated fix, addendum-verify fix2, linkgate analysis | fix2 review 09:27 **CHANGES**; consolidated-fix review 09:31 **CHANGES**; addendum-verify-fix review 09:35 **CHANGES**; linkgate analysis **APPROVED** 09:33 (analysis only) | no approved C4 checklist; D5 authorization absent |
| C5 | `phase6-c5-execution-checklist-fix3-s24.md`, `work-p6-c5-contingency-final-note-s24.md` | **APPROVED** 08:24 (checklist keeps **BLOCKED**/no execution authority) and 09:10 | none newer for those two artifacts |
| C6 | `work-phase6-c6-test-matrix-fix2-s24.md`, `phase6-c6-execution-checklist-fix2-s24.md` | matrix fix2 **APPROVED** 08:59 (specification only); checklist fix predecessor **CHANGES_REQUESTED** 07:57 | checklist fix2 (08:08) unreviewed; D1–D7 unrecorded |
| C7 | `phase6-c7-deferred-plan-fix3-s24.md` | review 09:17 **CHANGES_REQUESTED** (fix2 review 08:56 also **CHANGES**) | no fix4 at capture; C7 stays HOLD |

Recheck each row’s newest `review-*`/`work-*` successor immediately before use; do not copy these
verdicts forward as timeless facts.
### 1.3 C7 phase/release entry — UNRECONCILED, not decided by this scaffold

**The events are recorded; the label and the rule are disputed.**

| Recorded fact | Evidence |
|---|---|
| E6 executed 4/4; raw result exit 1 / `gate.passed == false`; accepted under the ratified D-007 two-level rule (FAIL-as-evidence with written report, correctness checks true, failures limited to the two deferred Rust-semantic items) | `status.md` L398, L414; `decisions.md` L60; `phase-plan-r5.md` L123, L131, L144 |
| Evidence commit `336714b`; plans commit `b2467ac`; both phase0 branches at `b2467ac`; annotated tag `v0.2.0` at `b2467ac`; GitHub Release with 12 assets; no PyPI; `main` untouched at `c1c4848` | `status.md` L402–408; `decisions.md` L78–86 |
| Every release act was individually authorized by the recorded user “go” | `decisions.md` release block; `status.md` L401 |

These acts are not in doubt. The disputed part is which **phase event** they constitute and which
**entry rule** C7 must satisfy:

1. **Label conflict.**
   - `status.md` §18–§19 (L400–415): “**Phase 0 is released**”, “**Phase 0 RELEASED**: `v0.2.0` at
     `b2467ac`”.
   - `backlog.md` L49–50: “**Phase 0** — released … **Phase 1** — complete. Release cut: annotated
     tag `v0.2.0` …”.
   - `phase-plan-r5.md` L121–123, L135–136: Phase 1 “**Status (R5): COMPLETE**”, with E6 + the
     separately authorized release cut as Phase 1 work.
   - `status.md` L10 (session-5 continue point): “Phase 0/1 are complete and released (v0.2.0)”.
   - `plans/work-p6-readiness-gate-table-s24.md` C7 row (08:25Z, reviewed 08:56): “Phase 1 release
     evidence unmet (**v0.2.0 is Phase 0**)”.
   The same event set is therefore labelled Phase 0 and Phase 1 complete in different records.
2. **Binding-revision conflict.** The frozen `plans/phase-plan.md` carries a supersession banner
   (L1–4) naming `plans/phase-plan-r5.md` as current. `phase6-ops-docs.md` §6 entry 1 cites
   “`plans/phase-plan.md` L151” for “Phase 1 released”; in the frozen file L151 is a blank line in
   the Phase 6 section (heading L148), so that citation does not identify the claimed rule. (The C7
   fix3 review independently calls the L151 citation stale.)
3. **Rule conflict.** `phase6-ops-docs.md` §6 entry 1 states “E6 four runs PASS, tag cut”. The
   “four runs PASS” wording contradicts the ratified D-007 contract: the four runs exited 1 /
   `gate.passed == false` and were accepted as evidence, with no PASS relabel. Applying §6 as written
   would require a raw PASS state the records say must not be asserted. §6 is therefore a **stale raw
   rule**, not an applicable current rule, until an authorized amendment or ruling says otherwise.
4. **Declined-release alternative preserved.** `phase-plan-r5.md` L146 states that if the user
   declines release scope entirely (OQ-7), Phase 1 ends at step 2 and edge 9 resolves as “release
   scope declined”. Any reconciliation must keep this branch available; the recorded “go” does not
   remove it from the plan.
5. **Phase-level gate.** `phase-plan-r5.md` L259 makes Phase 6 entry “Phase 1 ends at the release cut
   **or** the release scope is explicitly declined — **and** Phase 5 complete”. Its applicability to
   C7 is unresolved (§1.4); C7's independence from Phase 6 chunks C1–C6 does not waive a phase-level
   gate.

**What this scaffold does not assert.** It does not assert that a separate Phase 1 release
event/evidence necessarily exists or must be produced; it does not decide whether `v0.2.0` is a
Phase 0 or Phase 1 event; it does not declare `phase6-ops-docs.md` §6 applicable or inapplicable; and
it creates no waiver.

**Required authorized resolution (not performed here).** A supervisor/plan-owner decision recorded in
`decisions.md` or an approved plan amendment must settle, together: (i) the binding revision;
(ii) the event label for the E6/tag/Release set; (iii) the applicable C7 entry rule and the evidence it
requires; (iv) whether any separate Phase 1 evidence is required or already satisfied; (v) the
applicability of r5:259 (including its Phase 5 clause). Until that record exists, the C7 gate is
recorded as **UNRESOLVED / not counted met**, C7 stays **HOLD**, and every public act remains
separately authorized.

### 1.4 The r5:259 Phase 5 clause — unresolved for C7

`phase-plan-r5.md` L259 (and edge 9, L289) requires “Phase 5 complete” for Phase 6 entry. Phase 5 is
the project’s **Rust/Python parity hardening** phase (`phase-plan-r5.md` L230–250), not P6 chunk C5.
At capture, the Phase 5 acceptance boxes in r5 (L241–250) are unchecked, and Phase 5 evidence work is
itself open (for example C16 remains blocked in the Phase 5 record). This scaffold does not decide
that Phase 5 is complete, incomplete, or inapplicable: it records that (a) if r5:259 were held
applicable, C7 would be gated on a phase-level condition beyond its own plan, and (b) the C7 fix3
review (09:17Z, **CHANGES_REQUESTED**) explicitly asks for authorized clarification rather than a C5
dependency, because Phase 5 and chunk C5 are different things. Do not invent a Phase 5 → C5 link.

### 1.5 Ownership and review conflicts exposed

1. **`plans/README.md` — C1/C3 ownership is unreconciled.**
   - `plans/phase6-docs-merge-map.md:37` labels the path “`plans/README.md` (C1/C3 joint)”.
   - The s23 readiness audit assigned it jointly to C1/C3 (`review-phase6-readiness-s23.md:13`;
     `work-phase6-plan-gap-check-s23.md:131`), contradicting the plan’s disjoint-file rule.
   - `phase6-execution-plan.md:163` assigns it to C3 alone; the s24 readiness table’s C3 row lists it
     under C3.
   - `phase6-c3-prep-fix-s24.md:46–48` and `:79` (reviewed **APPROVED** 07:49) require “record one
     owner and disjoint scopes in the governing plan **before either chunk executes**”, and the C3
     reviewer must reconcile inbound references before approving the move list.
   - Consequences: this is a plan-level conflict blocking **both** C1 and C3 entry, even though C1
     never edits `plans/README.md` (C1 owns `docs/README.md`). This scaffold does not assign the file
     to C3 or anyone else; the plan owner must amend and re-review.
2. **C7 edit set is exact, not “ops/release docs generally”.**
   `phase6-execution-plan.md:187`: `docs/release/` — `runbook.md`, `release-state.md`, `ops.md`,
   `README.md`, `evidence-index.md` — **plus `scripts/doc_drift_sweep.py`**. No other file. Any
   deliverable outside those six paths (for example root `README.md`, `docs/README.md`, `plans/**`,
   consolidation documents) needs a separately authorized owner; C7 may not absorb it.
3. **C1 naming amendment and C5’s recorded hold.**
   - `phase6-execution-plan.md` §1c L59 and §2 row 3 L82 spell `docs/history/mepio-complete-plan.md`;
     the real file is `memdio-complete-plan.md` (confirmed live: `mepio-*` absent, `memdio-*`
     present and tracked). A `git mv` on the misspelled name would fail.
   - `phase6-c1-execution-checklist-s24.md` L100, L153, L179 lists the correction; its review
     (APPROVED 06:54) verifies the typo claim.
   - `phase6-c5-execution-checklist-fix3-s24.md` §0 (reviewed **APPROVED** 08:24) records: “**C1
     stays held**, pending the reviewed amendment resolving the `mepio-complete-plan.md` … naming
     discrepancy, plus owner/writable-set authority.” That hold is a C1 entry precondition, not a
     generic spelling check.
4. **C1 README-reference inventory is not approved.**
   `review-phase6-c1-readme-ref-inventory-s24.md` is **CHANGES_REQUESTED** (04:38Z);
   `work-phase6-c1-readme-ref-inventory-fix2-s24.md` (08:08Z) is unreviewed at capture. C1 may not
   treat the inventory as accepted until a review covers the fix2 (or a replacement).

---

## 2. Outline objective, boundaries and gate vocabulary

**Objective:** keep the P6 C1–C7 plan usable as a work queue by recording, per chunk, the exact
entry preconditions, the chunk’s own end gate, and the authorization needed — without converting any
downstream gate into a start condition or inferring an approval.

**Out of scope / do not infer:** the project Phase 2 Python CI line; any benchmark, remote action,
deletion, move, publication, push or release; any user ruling; any source-plan amendment. An approved
checklist, plan review or scaffold is **not** execution authorization.

### 2.1 Three different things, never merged

| Term | Meaning | Examples |
|---|---|---|
| **Entry precondition** | A decision or record that must exist before a chunk may begin work: ordering/ownership decision, frozen manifest/checklist review, recorded baseline, authorization. It does **not** require downstream gates to be green. | approved link-remediation ordering; C3 frozen manifest; C1 naming amendment; C2 user rulings |
| **Chunk end gate** | The chunk’s own verification, run after its changes, captured with outputs and exit codes. | C1: four targets present, `check_relative_links.py` missing=0, only its paths changed |
| **Terminal gate** | The phase-level acceptance run by C6 after C1–C5, including absolute link zero and identity checks. Never a precondition for starting C1–C5. | `--root . --strict` exit 0, FAIL=0, WARN=0, no new identities; all §3 checks |

**Link-gate rule for this scaffold.** The terminal strict-link acceptance (C6) is **not** a
clean-tree pre-start gate. What must precede C1 execution is (a) an **approved remediation/ownership
ordering decision** — who owns checker edits and link fixes, and in what order relative to C1’s own
run — and (b) a **recorded baseline** (time-stamped strict and non-strict runs, checker hash, file and
failure counts). The post-change absolute zero and identity gates stay where the plan puts them: at
C6’s terminal verification. C1’s own end gate is its plan verification (`missing=0` for its run); if
the ordering decision places link remediation after C1, C1’s run is recorded as not-yet-passing and
C1 does not sign off — that is a sequencing outcome, not a new start gate.

---

## 3. Proposed work-item outline (existing chunks only)

### Work item A — readiness and authority checkpoint (before execution rounds)

- **Recheck, with timestamps:** the §1.2 table against the newest `review-*`/`work-*` descendants; the
  approved readiness table (capture 08:25:27Z) is a snapshot only. Record, per chunk, the governing
  artifact, its latest verdict, and any successor that has no review.
- **Record the baseline:** strict and non-strict checker runs with UTC time, checker file hash, scan
  counts and exit codes. Counts drift; a baseline is a reference point, not a success criterion.
- **Secure the ordering decision:** an approved statement of link-remediation and checker ownership
  and order (unresolved at capture; the C4 link-gate analysis proposes two routes as options only).
  This is an entry precondition for C1 and C6; it is not a requirement that the tree be clean.
- **Correct the archive rule's provenance:** the operative move-not-delete instruction is
  `phase6-execution-plan.md` §5 item 3 (L199: “the default is move (archive), not delete; any deletion
  is user-gated”) and §3 item 6 (L141, no deletions of non-owned files). `decisions.md` D-006 records
  that **nine** superseded root artifacts were moved (not deleted) to
  `docs/history/artifacts-2026-12-11/` with an `INDEX.md`; it does not establish a general permanent
  archive-over-delete policy. Cite the plan for the rule and D-006 only as the recorded precedent.
- **Confirm approvals:** each user-only action (deletion, publication, push/tag/release, Q1/Q2/Q5)
  needs its own recorded authority; keep the round local-only per plan §5 item 4.
- **Exit:** a refreshed, time-stamped gate table with named evidence and no implied approvals. This
  checkpoint unblocks nothing by itself.

### Work item B — C1, docs archivist (first round; currently BLOCKED)

- **Planned scope (exact):** create `docs/README.md`; `git mv` the four named files from
  `docs/history/` into `docs/history/legacy-plans/` — `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`,
  `memdio-complete-plan.md`, `progress-checklist.md`. No other file (plan `:151`).
- **Entry preconditions (all):**
  1. approved link-remediation/ownership ordering decision and recorded baseline (§2.1);
  2. the reviewed plan amendment correcting `mepio-complete-plan.md` → `memdio-complete-plan.md` in
     plan §1c L59 and §2 row 3 L82, with owner/writable-set authority — as required by the approved
     C5 checklist fix3 §0 hold;
  3. a review covering the README-reference inventory fix2 (08:08Z) or an approved replacement;
  4. the plan owner’s recorded resolution of the `plans/README.md` C1/C3 ownership conflict (§1.5.1),
     which blocks both chunks even though C1 does not edit that path;
  5. execution authorization for the moves and any publication step.
- **End gate (`:152`):** `python3 scripts/check_relative_links.py` → `missing=0` for the captured run;
  `ls docs/history/legacy-plans/` lists all four; `git status --short` shows only the four moves plus
  the new `docs/README.md`; no deletion of non-owned files; full outputs and hashes recorded.
- **Not an entry condition:** the terminal strict `FAIL=0 WARN=0` gate (C6, work item G). Do not
  create/recreate `GEMINI.md`, and do not touch C2/C3/C4/C7-owned paths or `docs/releases/phase0/`.

### Work item C — C2, root-docs maintainer (first round; BLOCKED and user-gated)

- **Planned scope (exact):** approved dispositions only for `GEMINI.md` (absent/ignored — disposition
  only, never recreate), `memdio-issues.md` (376 B, present at root), and the `README.md` performance
  table at L18–26; plus their scoped references (plan `:157`).
- **Hard gate:** recorded Q1/Q2/Q5 USER rulings. At capture, no Q1/Q2/Q5 entry exists in
  `decisions.md`; approved option/analysis notes (Q1 final note 09:09, Q2 options fix3 08:54, Q2 final
  note 08:47, disposition final-table fix 08:59, vote-prep fix 07:51) are analyses and explicitly make
  no ruling. Do not infer a ruling from an approved analysis.
- **Other gates:** the latest verdicts on the option/analysis artifacts are Q1 options
  **CHANGES_REQUESTED** 07:50, disposition analysis fix3 **CHANGES_REQUESTED** 08:02, Q2 options fix2
  **CHANGES_REQUESTED** 08:16; later approved artifacts (Q1 final note 09:09, Q2 final note 08:47,
  disposition final-table fix 08:59) supersede parts of that chain but do not resolve the recorded
  changes. Also unresolved: the disposition's B2/B3 supersession rows (stale operative Q1/Q2 text in
  the plan, merge map, precheck and ops-docs) are **BLOCKED pending assignment** to a governing-plan
  owner and must be ordered after the B1/B3 rulings — C2 may not edit them itself.
- **End gate:** recorded rulings, reviewed dispositions, authorization for any non-owned deletion, and
  fresh captured results for the C2-specific checks (relative links, `uv pip install -e . --dry-run`,
  `GEMINI`/`memdio-issues` consistency). “Expected to pass” is not evidence.

### Work item D — C3, plans librarian (first round; currently BLOCKED)

- **Planned scope:** `plans/README.md` plus only the approved leaf moves into `plans/archive/`
  (plan `:163`). **Ownership of `plans/README.md` is unresolved** (§1.5.1); C3 must not be treated as
  its settled owner until the plan owner records one owner and disjoint scopes and the C3 reviewer
  reconciles inbound references. The path is absent today.
- **Entry preconditions:** the ownership amendment above; one reviewed, frozen, per-file manifest
  (source, destination, owner, scope/status, hash/revision evidence); the restructure-depth user
  decision (plan §5 item 6); a collision/untracked policy (untracked entries cannot be `git mv`'d);
  protected live controls excluded; reference-rewrite authorization; a reviewed merge map and
  execution checklist. At capture the merge map is **CHANGES_REQUESTED** (07:57), the C3 execution
  checklist (06:59) has no review, the final-inventory work review is **CHANGES_REQUESTED** (08:52),
  the prep final-recheck fix (09:18) is **CHANGES_REQUESTED** (review 09:33), and its fix2 (09:36) is
  unreviewed.
- **End gate:** manifest applied exactly (no extra or missing moves), captured pre/post checks, no
  deletions, and C3’s own `missing=0` run.

### Work item E — C4, claim corrector (second round; currently BLOCKED)

- **Dependency:** C1, C2 and C3 completed and accepted; C4 does not start from partial or inferred
  upstream completion.
- **Planned scope:** the D5 row through the explicitly approved supersession-addendum mechanism, and
  only authorized stale claims in kept-live docs; never `README.md` (C2) and never archived files.
- **Entry preconditions:** a recorded D5 authorization (absent at capture); the approved addendum and
  plan amendments; the stale-recheck predicate/validator and citation work; resolution of the
  C3/C4 ownership/no-op conflict; the independent E3-owner/supervisor gates named by current reviews;
  and an approved C4 checklist. At capture the rewrite fix2 review is **CHANGES_REQUESTED** (09:27),
  the consolidated-fix review **CHANGES_REQUESTED** (09:31), and the addendum-verify-fix review
  **CHANGES_REQUESTED** (09:35); the approved link-gate analysis (09:33) is analysis, not authority.
- **End gate:** exact approved edit boundary; occurrence-aware checks against the live tree; each
  active claim resolved or superseded with citations; validator tests recorded; no archived rewriting.

### Work item F — C5, audit-trail scribe (third round; currently BLOCKED)

- **Dependency:** C4 after C1–C3; C5 is not mechanically unblocked by C4 alone — its own approvals and
  validators must pass.
- **Recorded holds (from the approved checklist fix3 §0, 08:24Z):** C1 stays held on the naming
  amendment; the flat-vs-`phase0/` summary path is undecided; the C5/C6 remediation owner/order is
  unresolved; the absolute strict gate is unresolved. These are C5 entry preconditions, not generic
  cautions. Contingent C2 rows also require recorded C2 decisions (contingency note B7) and hold C5
  sign-off otherwise.
- **Required inputs:** C1/C3 (and, where contingent, C2) actuals; untracked-move dispositions;
  approved reference edits; exceptions; execution dates; destination/summary decision; executable,
  fixture-tested validators (the approved contingency final note, 09:10Z, is a note — not a run).
- **End gate:** consistent inventory/no-overlap and validator results over the complete actual record,
  with required reviews approved. Publication stays separately authorized.

### Work item G — C6, verification engineer (fourth round; currently BLOCKED)

- **Dependency:** C1–C5 accepted, plus the C6-specific D1–D7 decisions recorded and scope/order
  resolved. C6 is read-only (`:181`); it may write a verification note only if a check fails.
- **Entry preconditions:** D1–D7 recorded (unrecorded at capture; the checklist fix2 is unreviewed and
  its predecessor review is **CHANGES_REQUESTED** 07:57); the checker-edit/remediation ownership
  question resolved (a separate authorized owner must make any checker change; C6 may not); frozen
  authorized input set identified.
- **Terminal gate — all six §3 checks (`:136–141`), not only links:**
  1. `python3 scripts/check_relative_links.py` → `missing=0`, and the strict run
     `--root . --strict` exit 0 with `FAIL=0 WARN=0`; fresh counts and identity recorded, no new
     identities accepted.
  2. Re-run the `plans/stale-claims-recheck.md` ACTIVE checks against the live tree; the kept-live D5
     claim must be resolved or the file archived.
  3. `README.md` installation block executes (`uv pip install -e . --dry-run` exit 0, or the
     drop-`--dry-run` variant with exit 0).
  4. `grep -rIn "Phase [0-9]" …` shows one canonical narrative, no duplicated verbatim blocks.
  5. Audit trail: `plans/reference-manifest.txt` lists every `current → target` path **and**
     `CONSOLIDATION-SUMMARY.md` records decisions and the move log — at the authorized variant of the
     flat vs `plans/archive/phase0/` path (§F, still undecided).
  6. No deletions of non-owned files; every moved file present at target with history intact.
- **End gate:** commands, full outputs, exit codes and evidence paths preserved per check; each check
  reported pass/fail; partial checks are not a pass. The strict link result is one item of six.

### Work item H — C7, ops-docs owner (separate deferred branch; currently HOLD)

- **Planned scope (exact, `:187`):** `docs/release/runbook.md`, `docs/release/release-state.md`,
  `docs/release/ops.md`, `docs/release/README.md`, `docs/release/evidence-index.md`, and
  `scripts/doc_drift_sweep.py` — nothing else. Deliverables outside this set need a separately
  authorized owner (§1.5.2).
- **Entry gate — UNRESOLVED, not counted met:** the phase/release reconciliation in §1.3 must first be
  decided by an authorized record (binding revision, event label, applicable rule/evidence, r5:259
  applicability). Do not apply `phase6-ops-docs.md` §6 as written, and do not assert missing Phase 1
  evidence as a fact. Preserve r5’s declined-release alternative.
- **Other gates:** a specific C7 execution approval after the C7 plan review is accepted (fix3 is
  **CHANGES_REQUESTED** 09:17; fix2 also **CHANGES** 08:56); sibling inputs P7/P8/P11/P12 landed and
  reviewed; D-003 planning-only hold lifted by the proper authority; the user-only/publishing guards
  (U1–U5) and per-act release authorization satisfied.
- **Boundary:** C7 independence from C1–C6 does not waive a phase-level gate, and C7 completion would
  not authorize push/tag/release/PyPI.

---

## 4. Dependency order and gate summary (retained, corrected)

The DAG from the scaffold is retained unchanged: it matches `plans/phase6-execution-plan.md`.

```text
Readiness/authority checkpoint (work item A)
      ├── C1 ─┐
      ├── C2 ─┼──> C4 ──> C5 ──> C6
      └── C3 ─┘

C7: separate deferred branch. Its phase/release entry is UNRECONCILED (§1.3);
    r5:259's Phase 5 clause is UNRESOLVED for C7 (§1.4); C7 stays HOLD.
```

| Chunk | State at 09:36–09:41Z | Entry preconditions (not end gates) | Own end gate |
|---|---|---|---|
| A | n/a | none (this is the checkpoint itself) | timestamped gate table + baseline + ordering decision + corrected D-006 provenance |
| C1 | **BLOCKED** | ordering decision; naming amendment; inventory fix2 reviewed; `plans/README.md` C1/C3 ownership resolved; execution authorization | four targets present; `missing=0` for its run; only its paths changed |
| C2 | **BLOCKED** + user-gated | recorded Q1/Q2/Q5 rulings; option reviews cleared/superseded; authorization | recorded rulings; reviewed dispositions; fresh captured checks |
| C3 | **BLOCKED** | ownership amendment; frozen per-file manifest; restructure-depth decision; collision/untracked policy; reference-rewrite authorization; reviewed merge map + checklist | manifest applied exactly; captured pre/post; no deletions; `missing=0` |
| C4 | **BLOCKED** | C1–C3 accepted; D5 authorization; approved addendum/amendments; recheck predicate; approved C4 checklist | exact approved edit boundary; occurrence-aware checks; validator tests |
| C5 | **BLOCKED** | C4 accepted; C1/C3/C2 actuals; path/summary decision; remediation owner/order; executable fixture-tested validators | consistent inventory + validator results over complete record |
| C6 | **BLOCKED** | C1–C5 accepted; D1–D7 recorded; checker-edit ownership; frozen authorized input set | **all six §3 checks** (work item G) |
| C7 | **HOLD** | §1.3 phase/release reconciliation; specific C7 execution approval after review; reviewed siblings P7/P8/P11/P12; D-003 hold lifted; U1–U5 + per-act release authority | its own plan's acceptance, inside the exact six-path edit set |

**No execution authorization is implied by any verdict, count or row above.** Re-derive every row
against the live newest `review-*`/`work-*` successor immediately before use; the readiness table
(worked capture 08:25:27Z, reviewed 08:56Z) is a snapshot, not current truth.

### 4.1 What changed versus the scaffold's summary table

- The scaffold's C1 row listed “strict-link prerequisite” as if a clean tree were a start condition.
  Corrected: the precondition is the **ordering decision + recorded baseline**; the absolute zero /
  identity gate is C6's terminal gate.
- The scaffold's C7 row asserted “distinct Phase 1 release evidence” as the gate. Corrected: the
  event label and rule are **UNRECONCILED** and no assertion is made that separate Phase 1 evidence
  exists or must be produced.
- C6 now explicitly requires **all six** §3 checks, not strict links alone.
- D-006 is attributed correctly (nine recorded moves), with the archive rule grounded in plan
  §5 item 3 / §3 item 6.
- C1/C3 ownership, C1 naming amendment and C5 hold are explicit preconditions, not generic cautions.

## 5. Project Phase 1/2 plans — relevance and non-conflation (retained)

- **Project Phase 1 / release material** describes E6 and the release acts. The records disagree on
  whether the same event set is a Phase 0 release or a Phase 1 completion (§1.3). This scaffold
  therefore treats C7's phase prerequisite as an open reconciliation item and does not equate E6
  authorization, the `v0.2.0` release, project Phase 1 completion and C7 execution approval.
- **Project Phase 2 is Python CI green-up**, not this P6 work queue. `phase-plan-r5.md` entry is
  Phase 1 artifacts or explicit pull-forward; exit is full pytest green across the 3.11–3.13 CI
  matrix, zero collection errors without masking, Rust-workflow non-regression, the documented
  `Server.list_tools` fix, and per-push authorization. `phase2-python-ci.md` hypotheses are not
  authoritative over corrected r5 criteria; `phase2-failure-inventory.md`'s non-reproduction is a
  captured-environment result. None of these outcomes waive any P6 C1–C7 gate.
- **“Phase 2” vocabulary:** the requested P6 “Phase 2” planning outline is *not* the roadmap Phase 2
  above, and creates no new chunk or dependency. The P6 workstreams remain chunks C1–C7.

## 6. Read-only handoff checklist

- [ ] Re-verify §1.2's table against the newest `review-*`/`work-*` successors; record UTC capture.
- [ ] Record the strict and non-strict checker baseline (time, checker hash, counts, exit codes).
- [ ] Obtain the approved link-remediation/ownership ordering decision (entry precondition for C1/C6).
- [ ] Reconcile the C7 phase/release entry through an authorized `decisions.md` entry or approved plan
      amendment: binding revision, event label, applicable rule/evidence, r5:259 applicability — and
      keep the declined-release alternative available (§1.3).
- [ ] Resolve `plans/README.md` C1/C3 ownership to one owner with disjoint scopes and re-review it
      before C1 or C3 executes (§1.5.1).
- [ ] Record the reviewed C1 naming amendment (`mepio`→`memdio`) and the C5-recorded hold.
- [ ] Keep C7 inside its exact six-path edit set; any outside deliverable gets a separately
      authorized owner.
- [ ] Keep the project Phase 2 Python CI line separate; keep this round planning-only and local-only.
- [ ] Do not start work while a mandatory gate, user ruling, authorization or review is open.

---

## 7. Evidence and limits

- **Capture:** 2026-12-17T09:36Z–09:41Z, branch `phase5-parity`, HEAD `247412e` (moved during the
  work; earlier observed `fba1087`). Shared, actively written worktree.
- **Read-only:** this file is the only write. No source, plan, evidence or Git state was modified; no
  moves, builds, tests or benchmarks were run; `phase5-results/` and `INDEX.md` are untouched.
- **Verdicts/counts are snapshots** and must be re-derived at execution; every live claim is
  timestamped and none is asserted as review-time truth.
- **No user question is decided here**; every unresolved user-gated item is listed as a precondition
  with its named evidence.
- **Supersedes** `plans/work-p6-phase2-scaffold-s24.md` only where the two differ; retained sections
  (DAG, phase non-conflation, planning-only boundary) are stated above.

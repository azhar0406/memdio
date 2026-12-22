# P6 C4 consolidated status — checklists, validator routes and open items (session 26)

**Task:** P6-C4-CONSOLIDATED-S26 — consolidate the C4 validator routes, checklist chain and open
items into one status report.
**Mode:** READ-ONLY. Only this report file (`plans/work-p6-c4-consolidated-s26.md`) was written. No
source, plan, decision or evidence file was edited, moved or deleted; no Git-mutating command; no
validator, test, build or benchmark was run. One read-only strict link-checker run was made and
its output kept outside the repository under
`/home/node/tmp/opencode/p6-c4-consolidated-s26/`.
**Capture:** `2026-12-17T13:31–13:32Z` UTC · repo `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · index staged paths
**0** · tracked modification only `M status.md` · 255 untracked entries before this report (256
dirty entries total; this report adds one untracked file). All counts, hashes and verdicts are
point-in-time observations of a shared, concurrently edited worktree.

---

## 1. Bottom line

**C4 remains BLOCKED / NOT EXECUTABLE.** No open gate can be closed from the documents on disk,
and no document reviewed here is an execution order or an authorization. The only APPROVED
checklist artifact is a limited **content** approval of the intermediate fix
(`plans/phase6-c4-execution-checklist-fix-s24.md`, reviewed APPROVED by
`plans/review-phase6-c4-execution-checklist-fix-s24.md`); the later rewrite chain is
CHANGES_REQUESTED or unreviewed, and the latest checklist artifact
(`plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md`) has no located review and itself says
C4 is blocked.

| Dimension | Live status | Decisive evidence |
|---|---|---|
| Execution authority | **None** — planning-only hold; no approved executable checklist | checklist-fix review approves content only; rewrite-fix3 unreviewed; fix3 §4.2–4.3 says NOT AUTHORIZED |
| D5 authorization (G0) | **MISSING** — no D5-specific record anywhere | `grep -nw D5 decisions.md` → exit 1; `work-p6-c4-d5-auth-s26.md` |
| Addendum text (G0b) | Proposed/reviewed block exists, **not inserted**, exact text **not re-approved** | 14 L / 1,360 B / `d31c9dae…d562dd` at prep `:69–82`; no marker in target file |
| Execution-plan amendments (G1) | **Not applied** | `plans/phase-plan.md` still L55 "READY, NOT DELETED", L63 user-only; L55/63/75/86 whole-word D5 |
| Independent non-C5 E3 owner (G2) | **Unassigned** | C4 may not self-amend; C5 is downstream (`C4 → C5 → C6`) |
| Dependencies / preflight (G3) | **Not evidenced** | C1/C2/C3 completion unproven; P7/P8/P11/P12 unconfirmed; preflight only rehearsed |
| Validator (G4) | **BLOCKED, unassigned, route unselected** | `plans/phase6-c4-validator/` absent; options note neutral; no approved route |
| Link gate (G5) | **RED and criterion-contested** | 13:32Z strict run: 890 links, `OK=531 WARN=0 FAIL=359`, exit 2; no approved single criterion |
| Review closure | **Open** | 1 APPROVED content review, many CHANGES_REQUESTED, newest items unreviewed |

This report consolidates and extends `plans/work-p6-c4-open-s26.md` (unreviewed, untracked) with
the subsequent s26 files and reviews. Like every C4 status note, **this report is unreviewed and
authorizes nothing**.

---

## 2. Checklist chain — what is approved, what is not

| Artifact | Size / SHA-256 (prefix) | Tracked? | Review verdict | Role / limit |
|---|---|---|:---:|---|
| `plans/phase6-c4-execution-checklist-s24.md` | 86 L / 4,960 B / `c7d7655c…` | tracked | **CHANGES_REQUESTED** (`review-phase6-c4-execution-checklist-s24.md`) | initial checklist; stale link baseline, weak P7, missing Step 0 |
| `plans/phase6-c4-execution-checklist-rewrite-s24.md` | 182 L / 11,858 B / `34af1566…` | tracked | **CHANGES_REQUESTED** (`review-phase6-c4-execution-checklist-rewrite-s24.md`) | sequencing/ownership, validator gaps, gates |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | 180 L / 19,238 B / `40f8cb21…` | tracked | **CHANGES_REQUESTED** (`review-phase6-c4-execution-checklist-rewrite-fix-s24.md`) | C4/C6 remediation cycle; unowned validator |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` | 305 L / 22,112 B / `c8205f11…` | tracked | **CHANGES_REQUESTED** (`review-phase6-c4-execution-checklist-rewrite-fix2-s24.md`) | strict-pass waiver without acceptance-owner decision; RC1 overstated |
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | 234 L / 15,250 B / `b16ce472a8cb5332114b757b921028d39a757ea07cb6969cf0738289af9e2fac` | tracked | **UNREVIEWED** (no review found) | latest checklist; states **BLOCKED / not executable**; RC1 not closed; fix2 gate 3 retained |
| `plans/phase6-c4-execution-checklist-fix-s24.md` | 305 L / 18,034 B / `e7ade60d3552d350b7aeab06d8595f7b507d4dafbbdfb8db5f6bc03a8897d8f2` | tracked | **APPROVED** — content only (`review-phase6-c4-execution-checklist-fix-s24.md:3–6`) | approved intermediate fix; title says "fix 2" but content re-checks the fix; embedded validator `:161–231`; **not** an execution order |
| `plans/work-p6-c4-consolidated-s24.md` | 150 L / 16,514 B / `435a24dd…` | tracked | **CHANGES_REQUESTED** (`review-p6-c4-consolidated-s24.md`) | planning note only |
| `plans/work-p6-c4-consolidated-fix-s24.md` | 170 L / 20,228 B / `666c9cf1f7252fa7fe2934db4e78c0cc9fb5254a604513935289e93feeff7c89` | tracked | **CHANGES_REQUESTED** (`review-p6-c4-consolidated-fix-s24.md`) | planning note only |
| `plans/work-p6-c4-consolidated-fix2-s24.md` | 177 L / 24,091 B / `83681699eeb93f8c0a0c981849496d95af3f6ac82af62a794b53adec5b84f360` | untracked | **UNREVIEWED** (no review found) | planning note only; recommends fix3 controlling and corrected validator as sole route — recommendations, not authority |

**What the APPROVED checklist actually requires before any edit** (`phase6-c4-execution-checklist-fix-s24.md:33–53`):
C4 must not execute until the supervisor records in `decisions.md` and updates the execution plan
for all five blocking items — (1) mechanism approval (dated supersession addendum in place of
row 9's rewrite), (2) boundary approval (widened C4 boundary), (3) ownership assignment of the
`plans/stale-claims-recheck.md` §4 amendment to an independent owner (not C4), (4) execution-plan
amendment (row 9 replacement; check 2 wording; row 10 owner `C4/C3` → `C3`), (5) row-10
no-op/BUMP supervisor confirmation. **None is recorded**, so the checklist status stays **DRAFT**.
Its delivery rule for links (`:273–291`) is run the strict checker at report time and **record**
stdout, exit code and UTC timestamp — "not claimed green"; it does **not** require a strict pass.

**Latest proposals are not authority.** `work-p6-c4-consolidated-fix2-s24.md:19–21,100,115,162,177`
recommends treating the unreviewed rewrite-fix3 as controlling, the strict zero-warning rule as
governing, and the corrected validator as the "sole acceptance path". The s26 review of the
route/consolidated verification (`plans/review-work-p6-c4-route-verify-s26.md`, **CHANGES_REQUESTED**)
explicitly requires these to be reported as unapproved recommendations, not established
approvals or formal supersession (required changes 1–3). The neutral options note and
`plans/review-p6-c4-consolidated-fix-s24.md:8` leave an alternative route open if fully specified
and properly authorized.

---

## 3. Validator routes — all unselected and unauthorized

Sources: neutral options note `plans/work-p6-c4-validator-options-s24.md` (tracked, 7 L / 1,063 B
/ `797db1f6817b3c9baac9f89c811dd048e29b899a6d21ff55dafcc62ecd6c5276`); route draft
`plans/phase6-c4-validator-route-draft-s24.md` (tracked, 96 L / 6,038 B / `7df94d9f…01ff2f`),
itself reviewed **CHANGES_REQUESTED** (`review-phase6-c4-validator-route-draft-s24.md`); its
verification-FIX `plans/work-p6-c4-validator-route-draft-verify-fix-s24.md` (untracked, 133 L /
9,054 B / `9f2324f4…`), itself **UNREVIEWED**; and the route/consolidated verification
`plans/work-p6-c4-route-verify-s26.md` (untracked, 117 L / 8,573 B / `e44eee06…`), **CHANGES_REQUESTED**
by `plans/review-work-p6-c4-route-verify-s26.md` (13:30Z).

| Route | What it is | Write locations | Authorization state | Blocking conditions |
|---|---|---|---|---|
| **1 — corrected embedded validator** | Correct the validator inside the approved checklist; no standalone script | none new; edits the approved checklist | **Option only**; requires plan-owner/acceptance authorization **and re-approval of the edited checklist** | owner/role assignment (A0) + scope decision + re-approval |
| **2 — standalone package** | `plans/phase6-c4-validator/validator.py` + `plans/phase6-c4-validator/tests/` (fixtures/results) | exactly those two paths — **both ABSENT** | **Proposed, not authorized**; needs A0 role names **and** explicit path authorization | A0 + path authorization + controlling-plan amendment + preparation, fixtures, independent review, acceptance |
| **3 — independent supplement** | Fully specified supplement to the embedded validator | supplement document | **Unselected / unapproved**; requires the authority owning the C4 acceptance rule to approve changing signoff, reconciliation of conflicting signoff language, documented scope and a recorded decision | acceptance-owner decision + reconciliation + scope + record |

Common preconditions for every route: role-holders named by the C4 supervisor/plan owner in a
designated authorization record (A0); frozen input identities by captured **working-tree**
hashes, not HEAD alone; the full fixture set (positive, negative, missing-path, access-error,
malformed/stale date, altered/duplicate/misplaced addendum, wrong section/decision ID,
unrelated-substring); per-run evidence (command, tool/version/hash, inputs, stdout, stderr, exit).

Controller state:

- The options note is **neutral** (two conditional options; no ranking). The route draft's
  "least recommended" claim and plan-owner-only Route 3 authority were withdrawn/corrected by the
  FIX (§1).
- `work-p6-c4-consolidated-fix2-s24.md` Gate 4 declares the corrected validator the sole
  acceptance path and supplementary checks diagnostic only. That note is untracked and
  unreviewed; the s26 route-verify review calls this an inconsistent/aspirational recommendation,
  not an established approval. **No route is operationally selected.**
- `work-p6-c4-route-verify-s26.md`'s verdict that "every load-bearing factual claim reproduces"
  is superseded in part by its review: source identities and absences reproduce, but it failed to
  flag (1) the unapproved link-gate authority claim as a material issue, (2) proposed precedence
  versus operative authority, and (3) the addendum's "Approved" label. Its three required changes
  remain open.
- The route draft's known defects (do not reuse its table as authority): "2 authorized paths"
  (proposals), "none beyond A0" blockers incomplete, HEAD does not freeze dirty bytes, and the
  stale "consolidated-fix2 does not exist" claim.

---

## 4. Open items / gate register

The gate set below follows the G0–G5 register in `work-p6-c4-open-s26.md` §2 (itself built from
`work-p6-c4-consolidated-fix2-s24.md` §3, `work-p6-c4-addendum-gate-analysis-s24.md`, and the
approved checklist). **No gate is satisfied.**

### G0 — D5-specific authorization record (core blocker; MISSING)

`plans/work-p6-c4-d5-auth-s26.md` (untracked, unreviewed, 93 L / 6,550 B / `0b7c4c94…`, capture
13:27:59Z) searched `decisions.md` and `plans/` and found **no D5-specific authorization record**:

- `decisions.md` (206 L / 30,585 B / `e0b8fdf7…`) has **0 whole-word `D5` matches**
  (`grep -nw D5 decisions.md` → exit 1); no entry names C4's addendum or the three duplicate
  filenames.
- `D-006` (`decisions.md:44–47`) is the opposite policy: "9 superseded root artifacts **moved
  (not deleted)**". USER RULINGS (`:58–72` etc.) do not mention D5. `D-005` (`:41`) is worker
  recycling; Phase 5 C16's "D5" is unrelated.
- `plans/phase-plan.md:63` states *who may* authorize (`user-only`), not that authorization was
  given. `:55` "READY, NOT DELETED" reports an approved *readiness* review; the cited readiness
  file is absent. `:86` ("D5 deletion (user-authorized)") is an assertion in work-order text, not
  an approval event.
- `status.md:159` is a supervisor's historical "DONE — supervisor-verified" state record; it is
  not the user authorization event and post-dates the action.
- The draft addendum's assertion that "the user's authorisation is the deletion authority" is
  inside the text being validated (circularity). `plans/phase6-user-gated-items.md` U9 is generic
  deletion policy; no D5-specific approval or record ID.
- All five D5-related paths are **ABSENT** from this checkout: `e4-auth-runbook-path-consistency-review.md`,
  `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`,
  `.cao-tasks/20261205-phase0-resume`, `d5-deletion-readiness-20261211.md`. The d5-auth search
  also found no files with the three duplicate names anywhere in the checkout.

**Closes when:** the actual user/decision-owner authorization is recorded (or an explicit
decision states what evidence constitutes it), and the exact addendum treatment is approved.

### G0b — exact addendum text (proposed, not inserted, not textually re-approved)

- Canonical block: **14 lines / 1,360 B / SHA-256
  `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`**, identical at
  `plans/phase6-c4-prep-s23.md:69–82` and
  `plans/phase6-c4-execution-checklist-fix-s24.md:88–101` (some notes cite `:68–82`/`:87–102`,
  including the opening fence line; hash/length/content are correct).
- **Not inserted:** `grep -n 'D5 supersession' plans/phase-plan.md` → exit 1. The target file
  still has 4 whole-word `D5` occurrences at lines **55, 63, 75, 86** (`MD5` at 64/87 is a
  different token) and the L1 `SUPERSEDED (frozen history, R1)` banner pointing to
  `plans/phase-plan-r5.md`.
- **Scoping caveat:** `grep -rn 'D5 supersession' plans/` is non-zero because audit/checklist
  notes quote the marker string. Counts grew 52 (12:57Z) → 56 (13:05Z) → 67 lines / 29 files
  (13:19Z) and are time-scoped, not a baseline. The load-bearing fact is zero in the **target
  file**.
- Target files are unchanged from the s24 baseline: `plans/phase-plan.md` 185 L / 13,200 B /
  `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`;
  `plans/phase6-ops-docs.md` 252 L / 32,963 B /
  `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`. Policy: ops-docs L101
  (never rewrite historical docs; append dated addenda/supersession banners) and L126 (phase-plan
  needs a dated supersession addendum, not a rewrite).
- **Status label:** the block is previously reviewed/proposed text, **not** an "approved
  addendum" (s26 route-verify review RC3). If the authorization resolution changes wording, the
  revised bytes need their own approval.
- Target/supporting chain: `work-p6-c4-addendum-target-s25.md` (untracked, 31 L / 2,101 B /
  `aa33f34b…`) is **CHANGES_REQUESTED** by `review-work-p6-c4-addendum-target-s25.md` (4 RCs:
  scope marker search, verbatim label, substantiate s24 no-drift, narrow conclusion);
  `work-p6-c4-addendum-target-fix-s25.md` (untracked, 84 L / 5,682 B / `685d92b3…`),
  `work-p6-c4-addendum-targets-s26.md` (untracked, 36 L / 3,476 B / `f9b72af5…`),
  `work-p6-c4-addendum-targets-fix-s26.md` (untracked, 97 L / 6,139 B / `4ed9e33c…`) and
  `work-p6-c4-targets-s26.md` (untracked, 79 L / 5,259 B / `a82e0ad2…`) are **UNREVIEWED**.
  They agree on the target-line/hash facts and the scoped-marker correction; the fix-s25 and
  fix-s26 note the target-file-only wording. **None establishes C4 approval.**

### G1 — execution-plan amendments before E1 (NOT APPLIED)

Required before C4 work: row 9 → dated-addendum resolution; §3 check 2 → "resolved by dated
supersession addendum or archived"; row 10 owner `C4/C3` → `C3`; all reviewed/approved
**before** C4 work. Live: `plans/phase-plan.md` is still the hash above; L55 "READY, NOT
DELETED", L63 destructive/user-only. Ordering defect: the amendment is a precondition of C4 but
is also listed inside the C4 gate; treating it as a C4 deliverable makes C4 amend the plan that
authorizes C4.

### G2 — independent non-C5 owner for `plans/stale-claims-recheck.md` §4 (UNASSIGNED)

§4 "D5 Deletion Status — ACTIVE" still carries the stale "copies remain" clause (section title
live at L76; line drift is allowed). C4 may not own it (self-verification); C5 may not (C5
depends on C4 → circular: `plans/phase6-execution-plan.md` DAG `C1 → C4 → C5 → C6`). No
independent owner is named anywhere on disk.

### G3 — dependency confirmation and execution-time preflight (NOT EVIDENCED)

- C1/C2/C3 completion must be evidenced, not assumed (execution plan's C4 dependencies).
- P-input review P7/P8/P11/P12 is **unconfirmed** (P12 content predates the release cut).
- Preflight (re-grep of `READY, NOT DELETED`, whole-word `D5`, five-path absence check, `git
  status` baseline) has been rehearsed in planning notes but never captured as an execution-time
  record with UTC, hashes and exits; the five paths are absent today.
- Row-10 no-op/BUMP supervisor confirmation is unrecorded; C3 ownership of row 10 is unconfirmed.

### G4 — validator preparation, review, acceptance (BLOCKED, UNASSIGNED)

See §3. The approved checklist embeds a validator (`checklist-fix:161–231`) with known limits
(`lexists` access-error discrimination, fragment-not-whole-line checks, date-regex validity,
substring mapping authority, incomplete quoted-line coverage), and its self-test does not cover
access errors, exact bytes, real date, actual mapping authority or all quoted-line cases
(`checklist-fix:233–242`; `rewrite-fix:79–94`). The corrected validator is the stated sole path
in the unreviewed consolidated-fix2 note, but role-holders, path authorization, fixtures/tests,
independent review and an acceptance record do not exist. `plans/phase6-c4-validator/` and
`plans/phase6-c4-validator/tests/` are **ABSENT**.

### G5 — strict link gate, remediation ownership and acceptance criterion (RED + CONTESTED)

- **Fresh read-only strict run at 13:32Z:** `Scanned 2642 Markdown files, 890 relative link(s).`
  `OK=531  WARN=0  FAIL=359`, **exit 2**. Output kept at
  `/home/node/tmp/opencode/p6-c4-consolidated-s26/link_strict.txt`.
- **Time-bound drift:** scanned-file count moved 2,434 (11:44Z) → 2,478 (~12:15Z) → 2,504
  (13:01–13:03Z) → 2,642 (13:32Z), while link totals stayed 890/531/0/359. Not a baseline.
- **Checker semantics:** non-strict exits 2 only on broken links; strict additionally fails on
  warnings. Both modes agree today only because `FAIL=359 > 0` (proven with a synthetic
  WARN-only tree: non-strict exit 0, strict exit 2; usage error exit 3 —
  `work-p6-c4-linkgate-verify-s26.md` §2).
- **No single approved document states the C4 criterion:**
  - approved checklist (`phase6-c4-execution-checklist-fix-s24.md:273–291`) = run strict and
    **record** (no pass requirement; "not claimed green");
  - execution plan (`plans/phase6-execution-plan.md:134–136,167–170`) = zero broken links via the
    **non-strict** command;
  - strict zero-warning pass appears only in the CHANGES_REQUESTED/unreviewed
    rewrite/consolidated chain (`work-p6-c4-consolidated-fix-s24.md:147–155,163`).
  This conflict requires an authorized precedence/acceptance-owner decision; C4 remains blocked
  meanwhile (`review-work-p6-c4-checklist-status-fix-s24.md` RC2;
  `review-work-p6-c4-route-verify-s26.md` RC1).
- **Remediation ownership unresolved:** the cited "link-fix plan/C6" cannot execute (C6 is
  read-only and downstream of C4/C5). A separate owner/scope or approved dependency/ownership
  amendment is required before remediation; then a passing run or a separately authorized waiver.
- `plans/work-p6-c4-linkgate-verify-s26.md` (untracked, 122 L / 7,033 B / `9c26da4e…`,
  **UNREVIEWED**) verifies the s24 strict-link-gate audit fix and its conclusion; it authorizes
  nothing.

---

## 5. Supporting s26 verifications and review status

| Document | Size / SHA-256 (prefix) | Status | Note |
|---|---|---|---|
| `plans/work-p6-c4-open-s26.md` | 292 L / 20,239 B / `abdaf697…` | untracked, **UNREVIEWED** | gate register/validator routes/D5 status; base consolidated here |
| `plans/work-p6-c4-d5-auth-s26.md` | 93 L / 6,550 B / `0b7c4c94…` | untracked, **UNREVIEWED** | D5 authorization search; confirms G0 missing |
| `plans/work-p6-c4-route-verify-s26.md` | 117 L / 8,573 B / `e44eee06…` | untracked, **CHANGES_REQUESTED** (`review-work-p6-c4-route-verify-s26.md`, 13:30Z) | source identities verified; 3 authority/framing RCs open |
| `plans/work-p6-c4-linkgate-verify-s26.md` | 122 L / 7,033 B / `9c26da4e…` | untracked, **UNREVIEWED** | verifies s24 link-gate audit; time-bound counts |
| `plans/work-p6-c4-targets-s26.md` | 79 L / 5,259 B / `a82e0ad2…` | untracked, **UNREVIEWED** | target lines/hashes; scoped marker check; counts drift |
| `plans/work-p6-c4-addendum-targets-fix-s26.md` | 97 L / 6,139 B / `4ed9e33c…` | untracked, **UNREVIEWED** | corrects s25 marker scoping |
| `plans/work-p6-c4-addendum-target-fix-s25.md` | 84 L / 5,682 B / `685d92b3…` | untracked, **UNREVIEWED** | addresses 4 RCs of addendum-target-s25 review |
| `plans/work-p6-c4-addendum-target-s25.md` | 31 L / 2,101 B / `aa33f34b…` | untracked, **CHANGES_REQUESTED** (`review-work-p6-c4-addendum-target-s25.md`) | superseded as corrected by fix-s25/fix-s26 |

**Review census of the C4 chain at capture:**

- **APPROVED:** `review-phase6-c4-execution-checklist-fix-s24.md` (content/limited);
  `review-phase6-c4-prep-fix-s23.md`; `review-p6-c4-linkgate-analysis-s24.md`;
  `review-p6-c4-rewrite-followup-note-s24.md`; `review-p6-c4-d5-line-recheck-fix2-s24.md`.
- **CHANGES_REQUESTED:** checklist initial/rewrite/rewrite-fix/rewrite-fix2 reviews; consolidated
  and consolidated-fix reviews; addendum-verify (s24/work/fix) reviews; checklist-status and
  checklist-status-fix reviews; validator-route-draft and its verification reviews; strict-link-
  gate audit review; approved-checklist-diff review; rewrite-fix3-prep-note review; addendum-target
  s25 review; **route-verify-s26 review (13:30Z)**.
- **No review located for:** `phase6-c4-execution-checklist-rewrite-fix3-s24.md`,
  `work-p6-c4-consolidated-fix2-s24.md`,
  `work-p6-c4-validator-route-draft-verify-fix-s24.md`,
  `work-p6-c4-open-s26.md`, `work-p6-c4-d5-auth-s26.md`,
  `work-p6-c4-linkgate-verify-s26.md`, `work-p6-c4-targets-s26.md`,
  `work-p6-c4-addendum-targets-s26.md`, `work-p6-c4-addendum-targets-fix-s26.md`,
  `work-p6-c4-addendum-target-fix-s25.md`, and **this report**.

---

## 6. Non-circular unblock order (proposal only; no authorization)

1. **Record D5-specific authorization** in `decisions.md` (actual user/decision-owner record, or
   an explicit decision defining what evidence constitutes it). Until then G0 stays blocked and
   nothing downstream may proceed.
2. **Approve the exact addendum wording** (and widened boundary) after that resolution; the
   current 1,360-byte block is proposed text, not an approved insertion.
3. **Apply and review the execution-plan amendments** (row 9, check 2, row 10 owner → C3) before
   C4 work; avoid making C4 amend its own authorization.
4. **Assign an independent non-C5 owner** for the `plans/stale-claims-recheck.md` §4 amendment.
5. **Capture the execution-time preflight** (UTC, hashes, exits; five-path absence; git status);
   evidence C1/C2/C3 and P7/P8/P11/P12 confirmations; record row-10 no-op/BUMP.
6. **Decide the link criterion and remediation ownership** with the authority that owns the
   acceptance rule (approved checklist run-and-record vs execution-plan non-strict zero-broken vs
   unapproved strict zero-warning), and name an authorized pre-C4 remediation owner/scope or
   approve a dependency change.
7. **Select and authorize one validator route** (Roles/A0, exact paths, scope, controlling-plan
   amendment, fixtures, independent review, acceptance record), then prepare/test/review/accept it.
8. **Insert the approved 14-line block** after L57, perform the independent §4 amendment, run the
   full check set, and obtain a link-gate pass or separately authorized waiver.
9. Only then execute the checklist's E1+ sequence. The non-circular order proposed by the gate
   analysis is: record → amend plan (reviewed) → assign independent owner → preflight → insert
   block → independent §4 amendment → full check set.

---

## 7. Live source verification (captured 13:31–13:32Z, HEAD `e1b9066`)

| Path | Size | SHA-256 | Git state |
|---|---:|---|---|
| `plans/phase6-c4-execution-checklist-fix-s24.md` | 305 L / 18,034 B | `e7ade60d3552d350b7aeab06d8595f7b507d4dafbbdfb8db5f6bc03a8897d8f2` | tracked |
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | 234 L / 15,250 B | `b16ce472a8cb5332114b757b921028d39a757ea07cb6969cf0738289af9e2fac` | tracked |
| `plans/work-p6-c4-consolidated-fix2-s24.md` | 177 L / 24,091 B | `83681699eeb93f8c0a0c981849496d95af3f6ac82af62a794b53adec5b84f360` | untracked |
| `plans/work-p6-c4-validator-route-draft-verify-fix-s24.md` | 133 L / 9,054 B | `9f2324f4…` | untracked |
| `plans/phase6-c4-validator-route-draft-s24.md` | 96 L / 6,038 B | `7df94d9f0b10dd9d45689145d3c2a0cc8fc8f91aec3b99f873789817bb01ff2f` | tracked |
| `plans/work-p6-c4-validator-options-s24.md` | 7 L / 1,063 B | `797db1f6817b3c9baac9f89c811dd048e29b899a6d21ff55dafcc62ecd6c5276` | tracked |
| `plans/work-p6-c4-open-s26.md` | 292 L / 20,239 B | `abdaf697…` | untracked |
| `plans/work-p6-c4-d5-auth-s26.md` | 93 L / 6,550 B | `0b7c4c94…` | untracked |
| `plans/work-p6-c4-route-verify-s26.md` | 117 L / 8,573 B | `e44eee06…` | untracked |
| `plans/work-p6-c4-linkgate-verify-s26.md` | 122 L / 7,033 B | `9c26da4e…` | untracked |
| `plans/work-p6-c4-addendum-targets-fix-s26.md` | 97 L / 6,139 B | `4ed9e33c…` | untracked |
| `plans/work-p6-c4-targets-s26.md` | 79 L / 5,259 B | `a82e0ad2…` | untracked |
| `plans/phase-plan.md` | 185 L / 13,200 B | `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b` | tracked, clean |
| `plans/phase6-ops-docs.md` | 252 L / 32,963 B | `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630` | tracked, clean |
| `decisions.md` | 206 L / 30,585 B | `e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42` | tracked, clean |
| `plans/phase6-execution-plan.md` | 276 L / 22,875 B | `6ee16d972a12d09082b8b4f1c2537227e298abb8f47f1eada70ecb5077fc3860` | tracked, clean |

Also verified live absent: `plans/phase6-c4-validator/`, `plans/phase6-c4-validator/validator.py`,
`plans/phase6-c4-validator/tests/`, and the five D5 paths. `grep -nw D5 decisions.md` → exit 1;
`grep -n 'D5 supersession' plans/phase-plan.md` → exit 1. Index is empty
(`git diff --cached --name-only` → 0 paths).

---

## 8. Read-only statement

Only `plans/work-p6-c4-consolidated-s26.md` (this report) was created in the repository. No
source, plan, decision or evidence file was modified; no file was moved, renamed or deleted; no
`git add`, `commit`, `push`, tag, checkout, restore or other Git mutation; no validator, test,
build or benchmark was run. The strict link-checker was invoked read-only with output outside the
repository. All hashes, counts, verdicts and absences are point-in-time at the capture above; the
shared worktree is being edited concurrently by other workers, so any later run must recapture
them.

**File created:** `plans/work-p6-c4-consolidated-s26.md`.

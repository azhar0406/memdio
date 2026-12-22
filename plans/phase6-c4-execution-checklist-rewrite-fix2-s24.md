# Phase 6 C4 execution checklist — rewrite fix 2 (session 24)

**Task:** resolve the two required changes in
`plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` (CHANGES_REQUESTED) against
`plans/phase6-c4-execution-checklist-rewrite-fix-s24.md`, keeping every verified fact. This file
supersedes the fix where the two differ.
**Mode:** READ-ONLY. No source, plan, decision, checker or evidence file was edited; no commit, push,
tag or remote action; no benchmark. Only this report file was written (the link scan wrote its JSON
to `/tmp/opencode/`, outside the repository).
**Capture:** 2026-12-17T08:53–08:57Z, branch `phase5-parity`, HEAD
`c53a224015aa183161aeaf70db6a567ad420819e`.

**Verdict:** C4 remains **BLOCKED / not executable**. RC1 is closed by proving that the link gate
**cannot** be satisfied by C6 (read-only, downstream) or by C3 (its declared edit set contains neither
the checker nor the affected plan files), and by naming two independent pre-C4 roles with exact
scopes plus the plan amendment that must authorize the gate's actual form. RC2 is closed by choosing
one non-circular validator path (independent validator owner, corrected validator, fixtures first),
defining the write locations and the exact test matrix, and marking the validator gate blocked until
that owner and scope authorization exist.

---

## 0. Review closure map

| Review requirement | Closed in | Substance |
|---|---|---|
| RC1 — no C4/C6 cycle; name an independent authorized pre-C4 owner and explicit scope, or require an approved plan/DAG/ownership change; otherwise mark the gate blocked; do not imply C6 has implementation authority | §2.1–§2.5 | Measured link state; why C6/C3 cannot own it; three routes with owners/scopes/approvals; gate **BLOCKED** today; replacement gate-5 text |
| RC2 — consistent validator preparation/acceptance: choose an approved non-circular path (owner produces/reviews/tests before reliance), or define exact supplemental checks/fixtures for the unmodified script; state write locations; tests precede use | §3.1–§3.6 | Defect restated; path V1 chosen with owner, deliverables, paths, review, 13-case test matrix; V2 fallback with five exact checks; replacement gate-3 text |
| Keep verified facts | §1, §2.4, §4 | Ordering, E3 ownership, P1–P8 limitations, ACTIVE dispositions, D5 counts, authorization gap preserved |

---

## 1. Verified facts retained (unchanged)

1. **Ordering.** Decision/authorization and execution-plan amendments precede E1; C1–C3 precede C4;
   C3 owns row 10; E3 is amended by an explicitly assigned owner who is **not C5 by default** (C5
   depends on C4); C4 must not amend its own verification source.
2. **D5 authorization gap.** `plans/phase-plan.md:63` marks the deletion `user-only`, which states who
   may authorize, not that authorization was given; `decisions.md` has no D5-specific entry; D-006 is
   a move-not-delete precedent only; `status.md:159` records the completed state, not the approval
   event. The addendum text (`plans/phase6-c4-prep-s23.md:68–82`) carries no D5 decision ID and no
   `mapping-decision` marker.
3. **P1–P8 limitations** (condensed; full table in the fix §3 — unchanged):

   | Predicate | Limitation that survives | Required correction before reliance |
   |---|---|---|
   | P1/P2 absence | `not os.path.lexists()` cannot distinguish `ENOENT` from permission/IO failure; only two reads are wrapped | per-path `stat`/open with `ENOENT`→absent, `EACCES`/other→exit 2; unreadable-parent fixture |
   | P3 historical | one fragment, not the full line or bytes | byte-compare the four full historic lines to a frozen baseline |
   | P4 addendum/date | prefix + substrings + loose `\d{4}-\d{2}-\d{2}` accepts impossible/stale dates | real calendar date, must equal captured execution date; byte-compare the whole block |
   | P5 preservation | excludes all `>` lines, checks fragments once | exact four full lines; filter only the approved block; recompute sets |
   | P6 recheck/mapping | substring presence, not the correct §4 entry or a real decision | exact §4 replacement text or a parsed decision ID found in the named record |
   | P7 stale phrase | rejects one substring only | independent review of all unqualified copy/presence claims |
   | P8 filenames | string presence only | keep P1 filesystem checks; compare full block and contexts |
   | exit semantics | traceback risk outside the two wrapped reads | wrap every FS operation; document 0/1/2 for all paths |

4. **ACTIVE dispositions** (other than D5) remain: branch SHA → C4 verifies after C3; E5 status →
   kept-live only; E6 partial / E2 caveat → C7; D4 commit → C4 verifies the kept-live row; local test
   rate / Python CI → C6 / CI work; fleet and Agent37 deletion → ops/host owner; E5 runbook path →
   keep-live determination then check; packet/audit claims → historical unless kept-live. The addendum
   resolves none of them.
5. **D5 line model.** Live whole-word `D5` at pre-insertion L55/L63/L75/L86; plain `grep` also hits
   `MD5` at L64/L87. Post-insertion simulation (fix2): raw `[55,58,59,60,77,89,100]`, historic
   `[55,77,89,100]`, addendum `[58,59,60]`. Line positions alone never prove byte invariance; the
   fix2 captures (08:18–08:22Z) support equality to HEAD/snapshot digests at those times only.
6. **Placeholders are not evidence:** `2026-12-17T08:1xZ` must be replaced by the captured execution
   date/time.

---

## 2. RC1 — link gate: dependency, ownership, and the honest gate form

### 2.1 What the gate actually sees today (measured, not inherited)

Command and result at 2026-12-17T08:56Z:

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict --json /tmp/opencode/c4link.json
# exit 2;  Scanned 2111 Markdown files, 890 relative link(s).  OK=531  WARN=0  FAIL=359
```

Breakdown of the 359 failures (from the JSON, all paths repository-relative):

| Group | Failures | Detail |
|---|---:|---|
| Committed evidence snapshot trees | **258** | 86 in each of `phase5-results/source-snapshot-s24/tree/`, `phase5-results/source-snapshot-final-s24/tree/`, and a doubly nested `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/`; they are **committed copies** of live `plans/` files (`e6-verify-completion.md` 29, `release-cut-workflow.md` 25, `phase3-wheel-matrix.md` 14, `e6-acceptance-checklist.md` 9, `phase3-linux-targets.md` 4, `phase3-abi3-decision.md` 3, `phase3-remote-runbook-mac.md` 2 per tree) |
| Links to absent historical session artifacts | **100** | all `../.cao-tasks/20261205-phase0-resume/…`; `.cao-tasks/` is gitignored (`.gitignore:174`) and absent — 21 distinct targets, e.g. `e6-execution-runbook.md` ×26, `postfix-SOURCE_HASHES.txt` ×10 |
| One real broken link | **1** | `plans/phase3-linux-targets.md:320`: `phase3-wheel极matrix.md` (CJK character in the name; the real file is `phase3-wheel-matrix.md`) |

Concentration: the 101 live failures sit in **8 tracked files, all under `plans/`**
(`e6-verify-completion.md` 29, `release-cut-workflow.md` 25, `work-p5-master-evidence-index-s24.md`
15, `phase3-wheel-matrix.md` 14, `e6-acceptance-checklist.md` 9, `phase3-linux-targets.md` 4,
`phase3-abi3-decision.md` 3, `phase3-remote-runbook-mac.md` 2). **`README.md` 0, `docs/` 0,
`plans/phase-plan.md` 0, `plans/stale-claims-recheck.md` 0.** No C4-owned file is affected today.

Baselines drift because the checker walks every `*.md` under the root, including newly written
planning files: prep §6.3 recorded `OK=132 WARN=0 FAIL=86`; the review capture recorded
`OK=528 WARN=0 FAIL=344`; this capture records `531/0/359`. These are time-specific measurements and
must never be carried forward as fixed expectations.

### 2.2 Why C6 and C3 cannot own the fix

- **C6 is read-only and downstream.** Execution plan L181: “File set it may edit (disjoint): none —
  read-only runs of the §3 acceptance checks; may write a verification note **only** if a check
  fails”; L183: dependencies `C1, C2, C3, C4, C5`; L191: `C4 → C5 → C6`. Making C6 fix links before
  C4 would invert the edge `C4 → C5 → C6` into a cycle. C6 has **no implementation authority**, and
  nothing in this plan may imply it does.
- **C3's edit set excludes both ingredients.** L163: `plans/README.md` (new) + leaf moves into
  `plans/archive/`. `scripts/check_relative_links.py` and the eight failing plan files are outside
  that set. The s23 link-fix plan's grouping (“C3 owns the `.cao-tasks` target family”) is a mapping
  of move targets, **not** an edit right, and that plan is itself a read-only proposal with no
  assignment or approval (`plans/phase6-link-fix-plan-s23.md`).
- **C4 cannot own it either** without circularity: C4 is the chunk being gated, and two of its own
  scope files are among the frozen/edited set.

### 2.3 Three routes (one must be recorded before C4 executes)

**Route L1 — recommended: remediate the real defect, classify the historical/frozen ones, use the
execution plan's own command form.**

| Step | Owner role (independent, pre-C4) | Exact scope | Approval needed |
|---|---|---|---|
| L1a | **Link-remediation owner** (not C4, C5, C6; not C3 by default) | `plans/phase3-linux-targets.md` **line 320 only**: `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` | task assignment + explicit one-file scope authorization (the file is in no chunk's edit set) |
| L1b | **Checker-policy owner** (not C4, C5, C6) | `scripts/check_relative_links.py`: (i) skip committed evidence snapshot trees (`phase5-results/**/tree/**`), (ii) classify `../.cao-tasks/**` targets as `WARN` (same policy class as `docs/history/legacy-plans/`), (iii) add fixtures | task assignment + explicit authorization to edit the checker (outside every chunk's set) + plan-owner amendment of C4's verification command |
| L1c | Plan owner | Amend C4's verification command to the **exact** form actually used, and record the policy reference | supervisor/plan approval recorded **before** C4 |

Result under L1 after L1a+L1b: `FAIL=0`, `WARN=100` (all historical `.cao-tasks` targets), `OK` as
scanned; exit 0 **only in the non-strict form**. Consequence that must be stated in the plan: with
`WARN>0`, `--strict` can never pass, so C4's gate must be the execution-plan-faithful non-strict
command `python3 scripts/check_relative_links.py --root .` with `FAIL=0` and the WARN count recorded
against the policy decision. (Today WARN=0, so strict and non-strict are numerically identical; they
diverge the moment the historical-target policy is applied.)

**Route L2 — no checker change: rewrite links.** Fix the one typo and convert the 100
`../.cao-tasks/…` links in the 8 tracked historical plans to non-link text. This edits historical
plan content in eight files (frozen-history sensitivity) and **still fails** on the 258 committed
snapshot-tree links unless those are rewritten too. Rewriting committed evidence snapshots is
tampering with evidence and is rejected; L2 is therefore not viable on its own.

**Route L3 — authorized gate change instead of remediation.** Plan owner amends C4's verification to
a baseline-relative gate: `FAIL=0` over live docs excluding committed evidence trees, plus “no new
broken link vs a frozen baseline digest”, with the 100 historical `.cao-tasks` links recorded as
known-unavailable. This still requires an explicit exclusion of the snapshot trees; it is a gate
relaxation of an approved acceptance criterion and therefore needs a recorded decision from the
authority that owns that criterion (user for the acceptance rule, supervisor only for recording a
plan-owner amendment).

All three routes require a **plan amendment** (the command in execution plan L170 is not the command
the checklist proposes) and **file-scope authorization** for whoever edits the checker and/or the
plan files. None of them is a C4 or C6 action.

### 2.4 Gate status today: BLOCKED

No route is recorded, no owner is assigned, and the checker is red with `FAIL=359`. C4 must not run.
`phase-plan.md`, `stale-claims-recheck.md` and `README.md` are clean today (0 failures), so nothing in
the gate is blocked by C4's own target files; the block is entirely the repository-wide scope/policy
question above.

### 2.5 Replacement gate 5 text (replaces the fix's §4 gate 5, lines 135–142)

> **Link gate — BLOCKED on an authorized scope decision; governing command form must be recorded.**
> `python3 scripts/check_relative_links.py --root .` is red: at 2026-12-17T08:56Z, `OK=531 WARN=0
> FAIL=359` (2111 files scanned): 258 failures are committed evidence-snapshot copies under
> `phase5-results/**/tree/**`, 100 are `../.cao-tasks/20261205-phase0-resume/…` links to gitignored,
> absent session artifacts in 8 tracked `plans/` files, and **1** is a real typo
> (`plans/phase3-linux-targets.md:320`). `README.md`, `docs/`, `plans/phase-plan.md` and
> `plans/stale-claims-recheck.md` are clean. C6 cannot remediate (read-only; downstream of C4/C5),
> and C3's edit set excludes the checker and these files. Before C4 executes, one route must be
> recorded — (L1) an independent link-remediation owner fixes line 320 and a checker-policy owner adds
> the snapshot-skip and historical-target WARN policy with fixtures, with the plan amended to the
> non-strict `FAIL=0` form and WARN recorded; (L2, rejected) rewrite historical links and tamper with
> evidence; or (L3) an authorized baseline-relative gate change — together with explicit ownership and
> plan approval. No green link claim, and no C4/phase signoff, exists today.

---

## 3. RC2 — validator preparation and acceptance

### 3.1 The inconsistency being fixed

The fix says modifications are conditional (“Until corrected or independently supplemented”, §3
heading) and “If the validator is modified, rerun …” (L91), while its final gate requires the
**corrected** validator (L126: “corrected validator exits 0”). With no owner, no write location and no
mandatory test order, the gate could be satisfied by whoever happens to run the old script. That is
now replaced by one chosen path plus one explicitly approved fallback.

### 3.2 Chosen path V1 — independent validator owner, corrected validator, tests first

- **Owner:** *Validator owner* — a role explicitly assigned by the supervisor and **distinct from the
  C4 runner/owner**. C4 never authors, edits or repairs the validator; it only consumes its output
  after the validator is frozen by hash.
- **Deliverables (in this order):** (1) corrected validator implementing the §1.3/§1.4 column-3
  corrections (per-path `ENOENT` vs `EACCES`, full-line/byte comparison, real calendar date equal to
  the captured execution date, block byte-equality, exact §4 replacement or verified decision ID,
  fail-closed exit contract); (2) a fixture suite covering §3.3; (3) a review transcript by a second
  agent; (4) a frozen SHA256 of the validator source and of the approved addendum/date inputs.
- **Evidence retention:** exact source, fixtures, per-case stdout/stderr and exit codes, UTC
  timestamps, host and `python3 --version`, and the validator source hash. The C4 report cites the
  hash and the matrix results; a validator PASS is necessary, never sufficient — the independent
  byte-for-byte manual comparison of the addendum and the four historic lines remains authoritative.
- **Order:** validator owner finishes authoring, review and the negative/access-error tests **before**
  C4 inserts anything; C4 then runs the frozen validator as a consumer. A validator changed after C4
  edits invalidates the run.

### 3.3 Mandatory test matrix (all cases before the validator result may be used)

| # | Case | Expected |
|---:|---|---|
| 1 | live tree, addendum **not** applied | exit 1; P4/P6/P8 fail |
| 2 | simulated applied tree (addendum + §4 amendment) | exit 0, all predicates PASS |
| 3 | malformed date (`2026-13-45`) | exit 1 |
| 4 | stale but valid date (≠ captured execution date) | exit 1 |
| 5 | duplicate addendum block | exit 1 |
| 6 | misplaced block (outside the Phase 0 section) | exit 1 |
| 7 | one historic D5 line altered/missing | exit 1 |
| 8 | fifth D5-bearing non-quoted line | exit 1 |
| 9 | required path present, parent unreadable (`chmod 000` dir) | exit 2 (ERROR), not absent |
| 10 | required path genuinely missing | P1/P2 absent-PASS (exit 0 if nothing else fails) |
| 11 | §4 entry unchanged but “supersession addendum” appears elsewhere | exit 1 |
| 12 | addendum carries a decision ID absent from `decisions.md` | exit 1 |
| 13 | uncaught IO failure mid-run | exit 2 with a contract message, never a traceback |

Cases 3–8 and 11–12 are the fail-open gaps the fix identified; cases 9–10 are the absence/error
discrimination; case 13 is the exit-contract requirement.

### 3.4 Approved fallback V2 — unmodified script plus exact supplemental checks

Only with a recorded decision-owner approval, and only if the five checks below are executed and
retained by an independent verifier (C4 may not be their sole author or judge):

1. byte-compare the entire inserted block against the approved addendum text (SHA256 of the block and
   of the approved text must match);
2. byte-compare the four full historic D5 lines against the frozen baseline lines (not fragments);
3. prove the addendum date is a real calendar date **and** equals the captured execution date;
4. prove each required absent path is absent via `os.stat`/`open` with `ENOENT` classification, and
   that an unreadable parent yields ERROR (manual fixture, since P1/P2 cannot);
5. prove `plans/stale-claims-recheck.md` §4 contains the exact approved replacement (not a substring
   anywhere) and, if a decision ID is used, that the ID exists in the named decision record.

Under V2 the plan must state explicitly that the unmodified script does **not** prove P1 access
errors, P3/P4 full-block preservation, the date validity, or the §4 mapping — those five checks are
the substitute, and skipping any one makes the gate fail closed.

### 3.5 Where the validator and fixtures may be written (authorization required first)

| Location | Nature | Requirement |
|---|---|---|
| `.cao-tasks/20261205-phase6/c4-validator/` | gitignored working copy + fixtures + transcripts (no repository mutation) | task assignment; local-only evidence retained for audit |
| `scripts/verify_c4_addendum.py` | tracked, durable gate tool | approved code task under the D-003 planning-only hold; not a C4 edit |
| `phase6-results/c4-validator/` | tracked evidence directory (new) | approved evidence task; directory creation and its files reviewed |

**No write is authorized by this document.** Until an owner is assigned and the chosen location is
approved, the validator gate is **BLOCKED** (it cannot be satisfied by the live tree anyway: the
unapplied tree correctly fails P4/P6/P8).

### 3.6 Replacement gate 3 text (replaces the fix's §4 gate 3, lines 126–130)

> **Stale-claim verification — BLOCKED on validator ownership.** C4 acceptance requires a validator
> whose author/reviewer is independent of C4 and whose corrected behaviour passed the §3.3 matrix
> (positive, negative, malformed/stale date, duplicate/misplaced block, full-line preservation, wrong
> §4 entry/missing decision ID, unreadable-parent access error, exit-contract case) **before** it is
> used, with the frozen source hash recorded. If the decision owner instead approves the unmodified
> script, the five exact supplemental checks in §3.4 must be executed and retained, and the plan must
> state what the script does not prove. Either way, an independent manual byte comparison of the
> approved addendum and the four historic lines remains mandatory; validator exit 0 alone is not
> acceptance.

---

## 4. What remains blocked (summary of the pre-execution state)

| Gate | Status |
|---|---|
| D5-specific authorization + addendum mechanism/scope + amended execution plan | **BLOCKED** (unchanged; no decision recorded) |
| Independent E3 owner (row 10) and C3 ownership of row 10 | **UNASSIGNED**; C4 must not self-amend the recheck |
| P-input review (P7/P8/P11/P12) | **UNCONFIRMED** (P12 content predates the release cut) |
| Validator ownership/acceptance | **BLOCKED** (§3) |
| Link gate | **BLOCKED** (§2) |
| C4 execution itself | **NOT AUTHORIZED**; planning-only hold (D-003) stands |

No gate is waived, no owner is invented, and no C4 edit, commit, source change or remote action is
authorized here.

---

## 5. Status

**BLOCKED.** C4 cannot execute: the D5 authorization/mechanism decisions and plan amendment are
missing, E3's independent owner is unassigned, the validator gate has no owner or frozen tested
artifact, and the link gate is red with no authorized remediation/scope route — C6 cannot own it and
C3's file set does not cover it. Both review findings are resolved *as plans* (named roles, exact
scopes, gate forms, test matrix), and neither can be satisfied by assertion or by C4 itself.

---

## 6. Change map (review → fix 2)

| Required change | Where addressed |
|---|---|
| RC1 link-gate dependency: no C4/C6 cycle; independent authorized pre-C4 owner + scope, or approved plan/DAG/ownership change; otherwise blocked; no C6 implementation authority | §2.1 (measured 531/0/359, 258+100+1 breakdown), §2.2 (C6 read-only/downstream; C3 set excludes checker and files), §2.3 (L1 owner/scope/approval, L2 rejected, L3 authorized gate change; plan amendment required), §2.4 (BLOCKED), §2.5 (gate text) |
| RC2 validator consistency/ownership: non-circular approved path, owner produces/reviews/tests first, or exact supplemental checks; write locations; tests precede use | §3.1 (defect), §3.2 (V1 owner/deliverables/review/hash), §3.3 (13-case matrix), §3.4 (V2 five checks + stated gaps), §3.5 (locations + authorization), §3.6 (gate text) |
| Keep verified facts | §1 (ordering, D5 gap, P1–P8, ACTIVE, counts, provenance), §4 |

---

*Read-only fix 2 of the C4 checklist rewrite; C4 remains blocked, no gate waived, no owner invented.*

# P6 C4 validator-route draft — FIX (s27)

**Task:** revise `plans/phase6-c4-validator-route-draft-s24.md` (96 L, 6,038 B, sha256
`7df94d9f0b10dd9d45689145d3c2a0cc8fc8f91aec3b99f873789817bb01ff2f`) to resolve every
CHANGES_REQUESTED item in `plans/review-phase6-c4-validator-route-draft-s24.md` (22 L, 3,359 B,
sha256 `fbe68333a73a686316d898e05f7aa4aa579aa8303c9addc4e4d147d975088c17`) and every open C4
dimension listed at `plans/work-p6-readiness-s26.md:53`.

**Mode:** planning only. Read-only verification against the live tree; this file is the only write.
No source, plan, evidence, decision or Git state was modified; no validator, test, benchmark or C4
step was executed. This fix **is not authorization** and **selects no route**.

**Capture:** 2026-12-17 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (shared worktree under concurrent authoring).

## 0. Live-verified inputs (this capture)

| Input | State | Byte length / lines | SHA-256 |
|---|---|---|---|
| `plans/phase6-c4-validator-route-draft-s24.md` | tracked, unchanged since 10:25:57Z | 6,038 / 96 | `7df94d9f…1ff2f` |
| `plans/review-phase6-c4-validator-route-draft-s24.md` | tracked, CHANGES_REQUESTED (11:49:43Z) | 3,359 / 22 | `fbe68333…88c17` |
| `plans/phase6-c4-execution-checklist-fix-s24.md` (only APPROVED checklist) | tracked | 18,034 / 305 | `e7ade60d…7d8f2` |
| `plans/phase6-execution-plan.md` | tracked | 22,875 / 276 | `6ee16d97…c3860` |
| `plans/stale-claims-recheck.md` | tracked | 19,995 / 461 | `d8cb4063…70d7` |
| `plans/work-p6-c4-consolidated-fix2-s24.md` | **untracked**, 11:43:15Z, **no review** | 24,091 / 177 | `83681699…4f360` |

`plans/phase6-c4-validator/` does not exist (`ls` → `No such file or directory`), so Route 2's two
proposed paths are absent. No `*.py` C4 validator exists in `plans/`; the only validator logic is the
embedded script at `plans/phase6-c4-execution-checklist-fix-s24.md:161-231` (open fence `:161`,
close `:231`, `sys.exit(0 if not fail else 1)` at `:230`).

## 1. Review RC1 — corrected review-history census

The s24 draft's "Every later rewrite (fix2 08:58, fix3 09:42) is CHANGES_REQUESTED"
(`phase6-c4-validator-route-draft-s24.md:18-21`) is half false. Live census:

| Artifact | Time | Review file | Verdict |
|---|---|---|---|
| `phase6-c4-execution-checklist-s24.md` | 08:1x | `review-phase6-c4-execution-checklist-s24.md` | CHANGES_REQUESTED |
| `…-rewrite-s24.md` | 08:1x | `review-phase6-c4-execution-checklist-rewrite-s24.md` | CHANGES_REQUESTED |
| `…-fix-s24.md` | 08:30:46 | `review-phase6-c4-execution-checklist-fix-s24.md` | **APPROVED** |
| `…-rewrite-fix-s24.md` | 08:52:33 | `review-phase6-c4-execution-checklist-rewrite-fix-s24.md` | CHANGES_REQUESTED |
| `…-rewrite-fix2-s24.md` | 08:58:53 | `review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` (verdict at `:3`) | CHANGES_REQUESTED |
| `…-rewrite-fix3-s24.md` | 09:42:02 | **none** (`ls plans/review-*rewrite-fix3*` → nothing) | **UNREVIEWED** |

Correction: fix3 is *unreviewed*, not CHANGES_REQUESTED; absence of review is not a negative verdict.
No later rewrite supersedes the approved `-fix-s24` checklist; its review is the only APPROVED link
in the family.

## 2. Review RC2 — validator contract vs actual behavior

**Claimed contract** (`phase6-c4-execution-checklist-fix-s24.md:150-152`): exit 0 = all predicates
pass; 1 = predicate failure with a printed list; 2 = IO/usage error; "an `OSError` is exit 2".
**Actual script behavior** (same file):

- Only the two document reads are wrapped: `plan = PLAN.read_text(...)` at `:174`,
  `recheck = RECHECK.read_text(...)` at `:175`, `except OSError … sys.exit(2)` at `:176-177`.
- P1/P2 absence uses `os.path.lexists` (`:185`, `:188`). `lexists` returns `False` on a permission
  or IO failure, so an inaccessible file or parent is reported as **absent and PASSES** — the
  opposite of the stated exit-2 contract. Nothing else in the script catches `OSError`; an
  unexpected filesystem error elsewhere can surface as a traceback (non-contract exit).

Therefore the draft must not say access errors reliably produce exit 2. Full limitation set to be
corrected and tested before acceptance (from `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:70-94`,
condensed at `…-rewrite-fix2-s24.md:44-52`):

| Predicate | Surviving limitation | Required correction/test |
|---|---|---|
| P1/P2 absence | `lexists` conflates ENOENT with EACCES/IO | per-path `stat`/open: ENOENT→absent, EACCES/other→exit 2; unreadable-parent fixture |
| P3 historical row | one fragment (`**READY, NOT DELETED**`), not the full line | byte-compare all four full historic lines to a frozen baseline |
| P4 addendum | prefix + substring tokens + `\d{4}-\d{2}-\d{2}` (accepts impossible/stale dates) | real calendar date equal to the captured execution date; byte-compare the whole block |
| P5 preservation | excludes every `>` line, checks four fragments once | exact four lines; filter only the approved block; recompute sets |
| P6 recheck/mapping | substring presence, not the correct §4 entry or a real decision | exact §4 replacement text or a parsed decision ID that exists in the named record |
| P7 stale phrase | one substring only | review all unqualified copy/presence claims in kept-live docs |
| P8 filenames | string presence only | keep P1's FS checks; compare full block and contexts |
| exit semantics | traceback risk outside the two wrapped reads | wrap every FS operation; document 0/1/2 for every path |

Known coverage gap: the only recorded self-test is three scenarios — live tree (FAIL, exit 1),
simulated applied tree (27 PASS, exit 0), fifth-D5-line drift (exit 1)
(`phase6-c4-execution-checklist-fix-s24.md:233-239`). There is **no** access-error, malformed/stale
date, wrong-section, wrong-decision-ID, altered/duplicate/misplaced-addendum, or unrelated-substring
run recorded. Those are acceptance prerequisites, not nice-to-haves.

## 3. Review RC3 — route and gate claims corrected

- Route 2's two paths are **proposed, not authorized**. The draft's own no-write condition
  (`phase6-c4-validator-route-draft-s24.md:65-66`) contradicts the comparison table's "2 authorized
  paths" (`:86`); the paths are absent on disk (§0). Corrected wording: *proposed write locations,
  authorization pending*.
- A0 (recorded role-holder assignment, draft `:40-42`) is a **necessary but insufficient**
  prerequisite. Before preparation, the designated authority must also authorize the exact write
  paths (and any additional paths), after which preparation, fixtures, independent review, any
  controlling-plan amendment, and acceptance remain outstanding
  (`plans/work-p6-c4-validator-route-draft-verify-fix-s24.md:46-55`).
- Route 3 is a **conditional alternative in the neutral options note**, not "not recommended by the
  sources" (`route-draft:78-79`). It requires an explicit decision by the authority that owns the C4
  acceptance criterion, reconciliation of all signoff language in controlling plan text, a fully
  specified supplement with its evidence/validation obligations, and a recorded decision
  (`…validator-route-draft-verify-fix-s24.md:21-28`). Plan-owner scope approval alone is not enough,
  because it would change the acceptance rule.
- Missing from the forced choice: the s24 draft presents RC2's "correct or independently supplement"
  tension as if one path must now be chosen (`route-draft:32-34`). No acceptance authority has
  selected either; therefore **none is selected here** and all remain blocked.

Corrected comparison (replaces `route-draft:83-89`):

| | Route 1 — corrected embedded validator | Route 2 — standalone validator package | Route 3 — independent supplement |
|---|---|---|---|
| Source status | approved checklist text exists, validator must be corrected | consolidated-fix2 path; note untracked & unreviewed | neutral options note; not approved |
| Paths | none new; edit to an APPROVED checklist | 2 **proposed, not authorized** paths; absent today | supplement doc; unspecified |
| Remaining authorization | A0 + path/edit approval + re-approval of edited checklist + maintainer/reviewer/acceptance records | A0 + path authorization + plan amendment (gate must point at standalone script) + review + acceptance | A0 + acceptance-authority decision + full signoff reconciliation + specified scope + review + acceptance |
| Fixture evidence | in-plan only; access/date/placement matrix still absent | fixtures+report under `tests/`, plus same matrix | must be specified |
| Blocking today | not merely A0: every route needs §4 and §5 records | same | same, plus the criterion-change decision |

## 4. Review RC4 — executable frozen-evidence requirement

HEAD alone cannot freeze post-edit inputs (it does not identify dirty or untracked bytes). Replace
`route-draft:43-45` with a run-bundle requirement. Every preparation, fixture, review and acceptance
run must record:

1. repository root, branch, full HEAD, and the working-tree/index state — including dirty status and
   any staged/untracked inputs actually read;
2. for each input read: absolute path, byte length, SHA-256 (at minimum the two C4 inputs
   `plans/phase-plan.md` and `plans/stale-claims-recheck.md`, the controlling checklist/plan text, the
   authorization decision, the validator, and every fixture/test file);
3. the exact validator and fixture bytes preserved as immutable content-addressed evidence;
4. command, cwd, UTC start/end, tool/version, stdout, stderr, exit status;
5. filesystem absence/access state for every checked path, distinguishing ENOENT from EACCES;
6. invalidation rule: any change to an input, validator, fixture, authorization, controlling plan or
   acceptance rule invalidates prior results and requires a re-run — a later matching HEAD is not a
   substitute.

Required checks the current validator does not perform: byte-compare each of the four historical D5
lines (`plans/phase-plan.md:55,63,75,86`) against a frozen baseline; byte-compare the full addendum
block against the approved 14-line/1,360-byte text (sha256
`d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`,
`phase6-c4-execution-checklist-fix-s24.md:28-29`); independent manual comparison; and the complete
negative/access/date/placement/decision-mapping matrix (§2).

## 5. Review RC5 — source status without rewriting history

`route-draft:13-15` says `plans/work-p6-c4-consolidated-fix2-s24.md` does not exist. That statement
was true at the draft's 10:25:57Z capture and is now stale: the file exists, untracked, 24,091 B /
177 L, sha256 `83681699eeb93f8c0a0c981849496d95af3f6ac82af62a794b53adec5b84f360`, mtime 11:43:15Z,
with **no review file** (`ls plans/review-*consolidated-fix2*` → nothing). Its content (corrected
validator as the sole acceptance route; supplement "rejected"; strict LINK pass required) is a later
**planning recommendation only**: it assigns no role, authorizes no path, and supplies no validator
or fixtures (`…consolidated-fix2:100,115,162,170,177`). Neither its existence nor this fix is
implementation authority.

## 6. Open C4 dimensions (readiness `:53`)

`plans/work-p6-readiness-s26.md:53` records for C4: a D5-specific authorization record absent;
five pre-execution approval gates unrecorded (addendum mechanism, widened boundary, independent
E3 owner, execution-plan amendments, row-10 BUMP); the strict-link acceptance-criterion conflict
unresolved; the validator route/acceptance unresolved; and several later docs unapproved or
unreviewed. Each is addressed below; where the readiness row is stale it is corrected from the
live review files (§6.5).

### 6.1 D5 authorization record — absent

- `plans/phase-plan.md:63` marks the D5 row `destructive, local … irreversible → user-only`: that
  states *who may authorize*, not that authorization was given. `:55` is the "READY, NOT DELETED"
  readiness claim (review of readiness, not a deletion warrant); `:75` and `:86` are the completion
  gate and next-step list.
- `decisions.md` contains no D5-specific record; `grep -ni d5 decisions.md` returns only commit-hash
  substrings (`plans/work-p6-c4-d5-auth-s26.md:32`, APPROVED by
  `plans/review-work-p6-c4-d5-auth-s26.md:3`).
- `D-006` is not a D5 authorization: it records a *move-not-delete* cleanup (`decisions.md:44-47`;
  `d5-auth:46`). `status.md:159` is a state/completion record that post-dates the action
  (`d5-auth:51`). `plans/phase6-user-gated-items.md:17` is generic policy, not a D5 approval
  (`d5-auth:53`).
- Required before any route: a recorded user/decision-owner authorization carrying a D5 decision ID
  and approving (a) the dated supersession addendum mechanism (`plans/phase6-ops-docs.md:101,126`:
  historical docs are never rewritten, only dated addenda) and (b) the widened boundary "D5 row + its
  adjacent dated addendum block" (`phase6-c4-execution-checklist-fix-s24.md:38-44`), plus the
  execution-plan amendments. Absent that record the gate stays BLOCKED (`d5-auth:79-84`).

### 6.2 E3 independent owner — unassigned

- Gate item 3 requi res the `plans/stale-claims-recheck.md` §4 amendment be assigned to an
  **independent owner (not C4)** (`phase6-c4-execution-checklist-fix-s24.md:41-43`), and
  `plans/work-p6-c4-consolidated-fix-s24.md:88` states E3 is owned by the independent plan owner
  assigned at Gate 0, never C4 as verifier of its own source.
- Name collision to avoid: `decisions.md:44-50` (D-006) mentions "E3=B" — that is the Phase-0 gate
  contract, not the recheck E3 row. No C4 E3 owner is recorded anywhere; the row-10 owner must also
  move `C4/C3 → C3` (`phase6-c4-execution-checklist-fix-s24.md:42`) with the BUMP confirmation
  (`:43`).

### 6.3 Strict-link acceptance conflict — unresolved

Three controlling texts disagree:

- Approved checklist: the link gate is *recorded*, not waived or claimed green
  (`phase6-c4-execution-checklist-fix-s24.md:45-47`); report-time run must be captured "not claimed
  green" (`:284-290`).
- Execution plan: C4's verification commands use the **non-strict** checker and require
  `missing=0` (`plans/phase6-execution-plan.md:136`, `:170`).
- Later proposals: a **strict** run with `FAIL=0, WARN=0` is required, and recording red is not
  passing (`phase6-c4-execution-checklist-rewrite-fix3-s24.md:17-28`;
  `work-p6-c4-consolidated-fix2-s24.md:162`, `:170`), with C6 explicitly not an implementation
  owner (`consolidated-fix2:160`).

Only the authority that owns the C4 acceptance criterion can resolve this — either by approving the
strict-pass condition (a criterion change) or by authorizing a named non-strict waiver with scope and
expiry. Plan amendment alone cannot change the criterion
(`review-work-p6-c4-route-verify-s26.md:7-9`;
`review-work-p6-c4-strict-link-gate-audit-s24.md` CHANGES_REQUESTED). Link-remediation ownership
must be recorded in the same decision; a fresh red run is not evidence of completion.

### 6.4 Validator acceptance path — unselected

- `consolidated-fix2:100` calls the corrected validator the "sole acceptance path" and `:115` says
  the embedded-plus-side-checks alternative "is not available"; `:162` and `:177` repeat it. That
  document is untracked and unreviewed (§5), so it is not authority.
- The neutral options note (`work-p6-c4-validator-options-s24.md`, 7 L, sha256 `797db1f6…`) offers two
  conditional options and ranks neither; the route-verify FIX confirms neither is authorized
  (`…validator-route-draft-verify-fix-s24.md:21-35`).
- Therefore: **no acceptance path is selected by this fix**. Until the C4 acceptance authority
  records a decision, all three routes stay blocked; and whichever is chosen must itself satisfy §2's
  correction/test matrix plus independent review before signoff.

### 6.5 Unreviewed-artifact accounting

| Artifact | Status now | May it be relied on? |
|---|---|---|
| `phase6-c4-execution-checklist-fix-s24.md` | APPROVED (08:30:46) | only as approved content; DRAFT/gate closed, validator not accepted |
| `phase6-c4-execution-checklist-rewrite-fix3-s24.md` | tracked, **no review** | no |
| `work-p6-c4-consolidated-fix2-s24.md` | untracked, **no review** | no (planning recommendation only) |
| `work-p6-c4-validator-route-draft-verify-fix-s24.md` | **no review** | no |
| `work-p6-c4-strict-link-gate-audit-fix-s24.md` | **no review** | no |
| `work-p6-c4-checklist-status-fix-s24.md` | reviewed **CHANGES_REQUESTED** (11:47) | no |
| `work-p6-c4-addendum-target-s25.md` | reviewed **CHANGES_REQUESTED** | no |
| `work-p6-c4-route-verify-fix-s26.md` | APPROVED (`review-work-p6-c4-route-verify-fix-s26.md:3`) | yes, for its scope only |
| `work-p6-c4-d5-auth-s26.md` | APPROVED (`review-work-p6-c4-d5-auth-s26.md:3`) | yes, for its search result only |
| `work-p6-c4-d5-block-s26.md` | CHANGES_REQUESTED | no |

Rule: approval of one artifact never authorizes another, and none of the above authorizes execution.

## 7. Gate state (replaces `route-draft:94`)

| Gate | State |
|---|---|
| A0 role-holder assignment | not recorded |
| D5 authorization + addendum mechanism + widened boundary | not recorded (§6.1) |
| E3 independent owner / row-10 BUMP + C3 ownership | not recorded (§6.2) |
| Validator maintainer / reviewer / acceptance authority + serviceable write paths | not recorded; no route selected (§6.4) |
| Corrected validator + fail-closed fixtures/tests | absent; embedded validator has the gaps in §2 |
| Independent review / acceptance records | absent |
| Strict-link criterion resolution + remediation ownership | unresolved (§6.3) |
| Execution-plan amendments | not made (`phase6-c4-execution-checklist-fix-s24.md:42-43`) |

**C4 remains BLOCKED.** This fix does not assign roles, create directories, edit the checklist or plan,
authorize a validator, select a route, or clear any gate. Its only change is to make the route draft
accurate, self-consistent, and executable as a checklist of what must still be recorded.

*Read-only verification; the only write is this file.*
# P6 C7 fix 4 — reviewer prep note (session 24)

**Task:** read `plans/phase6-c7-deferred-plan-fix4-s24.md` and the required changes in
`plans/review-phase6-c7-deferred-plan-fix3-s24.md`; list facts a reviewer must verify and
self-consistency risks, read-only.

**Mode:** READ-ONLY. Only this prep note was written; no source, plan, review, decision,
record or evidence file was edited, and no Git mutation, benchmark or credential action was
performed. Facts below were re-read from the worktree/local Git objects; one existing
`/tmp/opencode/c13_runs.json` snapshot was consulted for parity-run corroboration.

**Captured:** 2026-12-17T09:42–09:45Z, branch `phase5-parity`. HEAD moved during the read:
`247412e` (fix4's stated capture HEAD) → `a10cb34` (09:39:43Z) → `0bd1886` (09:43:34Z).
At 09:45:31Z HEAD is `0bd188692aeb4c03c99bad0493457ae638bb4277`. Line references and
counts below are time-bound and must be re-checked at the reviewer's own capture.

This note does **not** give a verdict on fix4; it tells the reviewer what to verify and
where the document risks failing self-consistency or provenance checks.

---

## 1. The three required changes a reviewer must hold fix4 to

From `plans/review-phase6-c7-deferred-plan-fix3-s24.md` (CHANGES_REQUESTED, 13 lines):

| RC | Required change (review anchors) | Where fix4 claims to answer it | Reviewer's question |
|---|---|---|---|
| RC1 | Correct the Phase 5 prerequisite: Phase 5 is the Rust/Python parity phase, **not** Phase 6 chunk C5 (audit-trail scribe); separate r5's phase-level prerequisite from C7's independence of C1–C6; request authorized clarification without inventing a C5 dependency or treating Phase 5 as complete; make the unresolved prerequisite visible in the operative gate/checklist and status with current evidence and capture time (`fix3:84–85,131–132,217,288–292`). | §1.1–§1.5; §2.5 row 1b; §3.3 bullets 1–2; §3.4; §3.6; §6 | Does the corrected Phase 5/ C5 distinction hold on the cited lines, is gate 1b in the single operative gate table/checklist/status, and is it neither "complete" nor "failed" nor a C5 dependency? |
| RC2 | Replace the entire inherited gate consistently: explicitly supersede all prior fix1/fix2 gate, checklist, trigger, conclusion and residual-status language, including fix1 `:219`; state E6 4/4 **ACCEPTED under D-007** despite raw exit 1 / `gate.passed=false`, not raw PASS; identify ops-docs' four-PASS requirement as stale for authorized reconciliation; remove the asserted mandatory new release in §1.6(g) and §3; preserve r5's conditional release-scope-declined alternative; call the disputed gate unresolved/not counted met rather than categorically inapplicable (`fix3:47,104–112,137–140,202–233,286–292`). | §2.1 (19-row supersession list), §2.2–§2.4, §2.5, §3.1–§3.6 | Are **all** conflicting prior gate/status lines superseded, not just those listed; is any "mandatory new release" or wrong "PASS" wording left anywhere; is "inapplicable" fully withdrawn as operative status? |
| RC3 | Repair review provenance and closure map: named `review-phase6-c7-deferred-plan-fix-s24.md` is **APPROVED**; operative fix2 review has three different requirements; distinguish the approved review from the predecessor whose RC1/RC2 are quoted, identify the latter by content or durable archived reference; map each of the three actual fix2 requirements; avoid claiming review items are already closed (`fix3:3–5,26–37,296–302`). | §0.1–§0.3, §6; explicit "mapped, not claimed closed" at §0.2 | Do the verdicts/commits/content identification hold, and does fix4 avoid saying any review item is already closed? |

The review's verified observations to preserve: `phase-plan-r5.md:259` requires Phase 5
complete and permits the conditional declined-release route; `:131,144` records E6 raw
exit 1 and acceptance; local annotated tag `v0.2.0` resolves to `b2467ac`; publication/asset
details are repository-recorded, not independently network-verified; D-003 and other
authorization holds remain.

---

## 2. Facts a reviewer must verify (with current read-only observations)

### 2.1 Review-chain provenance (§0.1, §6)

| Fact claimed in fix4 | Current observation | Verify / note |
|---|---|---|
| `plans/review-phase6-c7-deferred-plan-s24.md`: CHANGES_REQUESTED, 4 RCs, tracked, 4,270 B | exists, 4,270 B, 29 lines; verdict line 3 CHANGES_REQUESTED | Confirm 4 RCs at its own lines. |
| `plans/review-phase6-c7-deferred-plan-fix-s24.md`: **APPROVED** | exists; line 3 `**Verdict: APPROVED**`; 34 lines | Confirm it reviewed fix 1 against the four original RCs and does not clear later reviews. |
| `review-phase6-c7-deferred-plan-fix2-s24.md` **revision A**: 2 RCs, fix 1, commit `2ec4c70` (08:35:29Z), reachable from HEAD (`merge-base --is-ancestor` true), branch `phase5-parity` | commit file hash `d2dcba27…`, 12 lines/1,935 B; its line 3 says two inconsistencies; ancestors check exit 0 | Verify the 2 RCs are the release-evidence and outside-C7 ownership ones; verify commit ancestry at review HEAD. |
| Same path **revision B (current)**: 3 RCs, fix 2, commit `fba1087` (09:15:46Z), matches worktree (mtime 08:56Z, 2,865 B) | commit hash `0bf1df1e…`, 13 lines/2,865 B = worktree current file (hash `0bf1df1e…`, mtime 08:56:24Z) | Verify revision B contains the three RCs in `review-phase6-c7-deferred-plan-fix3-s24.md`; verify "matches working tree" still true. |
| fix 3 (candidate under fix 3) quoted revision A at its 08:53Z capture | fix3 line 3 says "two required changes in review-…-fix2"; line 8 capture 08:53Z; fix3 file sha `ebf1e29b…` at `fba1087` and worktree (306 lines/23,559 B) | Confirm the quoted RC1/RC2 text is revision A's, not revision B's. |
| `review-phase6-c7-deferred-plan-fix3-s24.md` committed `247412e` at 09:33:19Z, 3 RCs | commit timestamp 09:33:19Z; worktree hash `c7acd63b…` matches `247412e`; 13 lines/2,489 B; mtime 09:17:50Z | Verify file identity and that the review's 3 RCs are the operative requirements. |
| fix3 review anchor lines `:3–5, :26–37, :296–302` | fix3:3 task cites two requirements; :26–37 mentions two closed checks; :296–302 change map has two RC rows | Confirm each anchor matches the claimed defect. |
| "No review item is claimed closed by this document" | fix4 §0.2 says "mapped, not claimed closed" and "reviewer's call" | Search fix4 for any "closed"/"resolved" claims about the three reviews. |

### 2.2 Phase 5 prerequisite and current evidence (§1, §2.5 row 1b, §3)

| Fact claimed | Current observation | Verify / note |
|---|---|---|
| Phase 5 = Rust/Python parity hardening; Phase 6 chunk C5 = Audit-trail scribe; C7 independent of C1–C6 | `plans/phase-plan-r5.md:230` "# Phase 5 — Rust/Python parity hardening"; `plans/phase6-execution-plan.md:173` "Chunk C5 — Audit-trail scribe"; `:189` independence clause; `:191` DAG | Confirm all four exact lines and that C5's file set is `plans/reference-manifest.txt` + `plans/archive/CONSOLIDATION-SUMMARY.md` (`:175`). |
| r5 L259 entry condition (Phase 1 cut or declined release **and** Phase 5 complete) | `r5:259` quoted text matches | Check `r5:230–250` and `:146` for the declined-release branch. |
| r5 still unapproved / INFERRED | `r5:15` says "unapproved until the user accepts it. Phases 1–6 remain INFERRED and unapproved." | Verify at review time; r4 `:12` says same. |
| `v0.2.0` annotated tag object `2e64101f…` → commit `b2467ac…`; tag message | `git cat-file -t v0.2.0` = `tag`; `rev-parse v0.2.0` = `2e64101f8aee52457fc71c81962aa1258fa443c4`; deref = `b2467acacb42c05c4db637a75cd5ad9ef7b521b9`; message "memdio 0.2.0 — Phase 0 release" | Re-run locally; note tag is local and remote state/publication is not network-verified by fix4. |
| Release 12 assets recorded; not network-verified | `status.md:407` (12 assets), `decisions.md:84` (12 assets); fix4 says repository-recorded | Verify no network claim; treat as record only. |
| Parity API at 09:35:53Z: `total_count=10`, 0 successful, 9 queued, 1 completed failure `8a16bade` | `/tmp/opencode/c13_runs.json` (from an independent 09:35:03–09:35:45Z read) has 10 rows: nine `queued` (SHAs/times exactly as fix4 lists) and `49016910869` `completed/failure` at `2026-12-12T19:34:12Z`; newest `50021707989`/`247412e3` queued 09:33:28Z | Re-query the live API at review time; runs will change. Check the listed SHAs/timestamps and whether `total_count` is complete (no next page). |
| "No green run exists in this workflow’s history on this branch" | Snapshot confirms 0 successful among 9 returned rows + 1 prior failure at that time | **Over-strong absolute claim** — see §3 risk 5. |
| Criterion 13 BLOCKED/NOT GREEN, re-captured 07:49Z | `plans/work-p5-c13-status-fix-s24.md` exists (11,672 B), line 3 re-captured 07:49:00Z, line 53 "BLOCKED, not green"; evidence paths absent | Verify current status doc and evidence paths; cite capture time. |
| Criterion 11 PARTIAL, 3/8 parity tests have frozen-state evidence, 5 do not; ECC grep passes; doc capture 07:59Z | `plans/work-p5-c11-test-evidence-s24.md` exists (14,451 B), lines 7–10 state PARTIAL / 3 of 8 / 5 do not; frozen-state comparison 07:59Z (line 57) | Verify exact criteria/test mapping and that "criterion 11" refers to the exit-criteria C11 (ECC wire-format) evidence implications, not a different C11. |
| r5 L245 stale MSRV 1.79.0; approved pin 1.85.0 (vote `v1797491336`, decision A; `decisions.md:190–206`; `memdio-rs/rust-toolchain.toml` committed `dfdef82` 08:28Z) | `r5:245` says "MSRV 1.79.0 per `rust-toolchain.toml`"; `memdio-rs/rust-toolchain.toml` channel "1.85.0"; last commit on path `dfdef82` 08:28:07Z; decisions L190–206 block | Confirm decision text/line range and that HEAD toolchain is still 1.85.0. |
| 16 Phase 5 exit criteria at `phase5-exit-criteria.md:5–20`; gate 1b decision fields e1–e3 | File has 29 lines; items 1–16 at lines 5–20 | Verify 16 items and constraints (no C5 dependency, no unsupported completion). |
| D-001 closed (`decisions.md:6–16,59`); D-007 E6 acceptance wording; ops-docs four-PASS stale (L186) and L188 citation | `decisions.md:59` D-001 CLOSED/ACCEPTED; `:60` D-007 RATIFIED; ops-docs `:186` says "E6 four runs PASS"; `:188` cites `backlog.md L36` | Verify `r5:131,144`, `status.md:397–398` for raw exit 1 / `gate.passed=false` acceptance; check ops-docs L151 citation is stale (see risk 2 for exact line). |

### 2.3 Whole-gate supersession (§2–§3)

- Verify the 19 rows in §2.1 against the actual prior files: fix 1 lines 41, 161, 199,
  213–217, **219–220**; fix 2 lines 76–79, 98–102, 165–173, 177–180, 184–186, 190–193,
  217–221; fix 3 lines 106–112, 137–140, 208–219, 221–227, 229–233, 235–240, 288–292.
  Current sampling confirms these ranges contain the quoted gate/checklist/trigger/
  conclusion/status material, including fix 1 `:219–220` residual status.
- **Residual-text scan required:** grep the original deferred plan, fix 1, fix 2 and fix 3
  for other operative gate/checklist/trigger/conclusion/status sentences not listed in the
  19 rows. The review requires the *entire* inherited gate replaced, not selected lines.
  Confirm no conflicting sentence survives in the original plan, in fix 2/fix 3 sections
  outside the listed rows, or in retained text.
- Verify fix4's own §2.4/§3 never uses "inapplicable" as an operative status. All
  occurrences found are withdraw/quote or "never 'inapplicable'" statements (lines 26,
  69, 180, 187, 189, 243–251, 282, 424).
- Verify no mandatory-new-release assertion remains: "new act" appears only as a possible
  outcome / superseded quote; §2.3 preserves r5 L146/L259 declined-release alternative.
- Verify the "six rows conjunctive" gate table (§2.5) has rows 1, 1b, 2, 3, 4, 5 and each
  status matches §5: gate 1 **UNRESOLVED — not counted met**, gate 1b **UNRESOLVED / NOT
  EVIDENCED COMPLETE**, gate 2 SATISFIED, gate 3 PARTIAL, gate 4 LANDED/REVIEW UNCONFIRMED,
  gate 5 UNMET; the table's "all six rows conjunctive" wording and §3.5/§3.6 must agree.
- Verify claimed counts: 19 superseded locations; 6 gate rows; 8 ops-docs exit criteria
  (`plans/phase6-ops-docs.md:192–200`); 16 Phase 5 exit criteria; 9 queued + 1 failed = 10
  parity runs; "all eight exit criteria" of C7 remain.

### 2.4 Retained facts and absences (§4)

| Fact | Current observation | Verify |
|---|---|---|
| D-001 closed; D-003 hold; U1–U5 guards | `decisions.md:6–16,59`; D-003 `:26–30`; `plans/phase6-user-gated-items.md:5–13` | Confirm no later decision lifts the hold/per-action rule. |
| `decisions.md:62` default and `:78–86` release-cut approval limited to 2026-12-11 acts | `:62` "Push/tag/release — NOT AUTHORIZED"; `:78–86` USER APPROVAL release cut block; D-009 at `:73–75` is E6 execution authorization | Check fix4 does not treat historical D-009/approval as future authorization. |
| P7 last commit `b2467ac`; P8/P11/P12 `753805d`; P12 generated 2026-12-11 at `62096dd`, "0 tags", headers only, stale | P7 = `plans/release-cut-workflow.md` last `b2467ac`; P8 = `plans/phase0-risk-register.md` last `753805d`; P11 = `plans/stale-claims-inventory.md` last `753805d`; P12 = `plans/evidence-index.md` last `753805d`, header says generated 2026-12-11 at `62096dd`, "0 tags", headers only | Confirm file identities and header lines; "stale relative to release cut" is judgment to check. |
| Absences: `docs/release/`, `docs/release/sweep-manifest.json`, `scripts/doc_drift_sweep.py`, `plans/phase6-runbook-merge-plan.md`, `DELIVERABLES-INDEX.md` (re-checked 09:37:40Z) | All five absent at 09:42–09:45Z | Re-check at review time; concurrent sessions may add files. |
| `DELIVERABLES-INDEX.md` not tracked; no reachable commit path matches `*DELIVERABLES*`; "only occurrence is the name inside `plans/evidence-index.md` (L134)" | `git log --all --name-only` has no DELIVERABLES path; **but** text occurrences exist in several files (see risk 4) | Scope/qualify the "only occurrence" sentence; verify `git log --all` scope. |
| W1–W8 table and consume-never-author rule retained from fix 3 §2.1–§2.4 ("verified by review #4") | fix3 §2.1–§2.4 exists (306-line file, relevant table/ownership text around §2); fix4 §3.7 refers to it | Verify review #4 actually verified that material and that its references to old gate wording now read consistently with §3.2. |
| Tag/release local vs remote; no network verification; no build/test/benchmark run | Tag local verified; no evidence of build/test/benchmark in fix4 | Verify no overclaim of network or execution; check read-only Git state. |
| C7 six-file ownership (execution plan L187), C7 owner role Ops-docs owner (Dev G) L186, execution plan L186–187 | `:186` "Ops-docs owner (Dev G)"; `:187` lists 6 files (`docs/release/` five docs + `scripts/doc_drift_sweep.py`); `ops-docs:150` Tier 1 = `docs/release/*`, README | Verify counts and role citation; fix4 does not invent a person. |

---

## 3. Self-consistency and provenance risks (reviewer should probe)

1. **Concurrent-session note is self-referential and no longer matches the initial commit.**
   Fix4 lines 12–15 claim commit `a10cb34` (09:39:43Z) "included this file byte-for-byte as
   written here (SHA256 `58bd5d52…` for the 432-line version)". Verified: `a10cb34`'s file is
   432 lines / 33,625 B with SHA256 `58bd5d52187e2636af6b36933c5c64769ece7cbed1fac52b3d80a498e9159427`;
   the **current working file** is 436 lines / 33,957 B with SHA256
   `5caa3143c9e417ccef79c394c9458d463148a0e44f5d551994ab1ef8388e1ad8`, and the only diff is
   the four-line concurrent-session note itself. A later concurrent commit `0bd1886`
   (09:43:34Z) now contains the 436-line file. Reviewer must review the current file at a
   pinned commit and should flag the "byte-for-byte as written here" wording as inaccurate
   (the note postdates `a10cb34`). Also note HEAD at capture vs review differs; line refs
   are time-bound.
2. **`ops-docs L186` citation line detail is slightly wrong.** Fix4 §2.2 says the stale
   citation `plans/phase-plan.md L151` "is a Confidence line; Phase 6’s entry is L156".
   Actual file: L150 is `**Confidence: LOW.** …`, L151 is blank, L156 is `**Entry:** Phase 1
   released.` Require correction or accept as "L151 is not the Entry line" (the key fact
   that the citation is stale still holds).
3. **`backlog.md L36` support is stale.** Fix4 §2.5 row 3 (and `ops-docs:188`) cite
   `backlog.md L36` for the specific C7/ops-docs R4 review. At current HEAD `backlog.md:36`
   is "3. **Phase 4 exit audit re-run** after 1 and 2 → expect 10 PASS / 0 PARTIAL / 0
   PENDING."; a search found no C7/ops-docs R4-review entry in `backlog.md`. The conclusion
   "review not confirmed" may still be correct, but the cited factual support is stale —
   reviewer should require re-grounding or removal of `backlog.md L36`.
4. **"Only occurrence" DELIVERABLES claim is too broad.** Fix4 §4.3 says "the only
   occurrence is the name inside `plans/evidence-index.md` (L134)". Verified text
   occurrences of `DELIVERABLES` exist in at least `plans/phase6-ops-docs.md` (L64, L88,
   L124), `plans/open-items-register.md` (L55), `plans/phase6-c4-d5-live-map-s23.md` (L77),
   `status.md` (L1041), prior C7 fix files, and evidence-snapshot trees, in addition to
   `plans/evidence-index.md` (L134). `git log --all --name-only` finds no tracked path
   containing DELIVERABLES (the path-level claim holds). Narrow the sentence to the
   intended path/index claim or correct it.
5. **Unqualified historical parity claim.** `phase6-c7-deferred-plan-fix4-s24.md:121`:
   "No green run exists in this workflow’s history on this branch." That is based on one
   unauthenticated API read at 09:35:53Z returning 10 runs (9 queued, 1 old failed), with
   no saved response in the repo. It is time-bound and "history" is stronger than "the 10
   runs returned by the endpoint at that time"; queued runs can change. Reviewer should
   require the snapshot-scoped wording (10 returned, 0 successful at capture time) and a
   fresh query before relying on it; avoid repeating the same unqualified claim that
   earlier reviews flagged.
6. **Historical authorizations must not be read as future remote permission.**
   §3.3(g) cites "D-009; RELEASE CUT 'go', decisions.md L78–86" next to "fresh remote
   re-verification". D-009 (`decisions.md:73–75`) authorized the four E6 runs and the
   release "go" (`:78–86`) authorized the executed 2026-12-11 acts; neither is a standing
   authorization for new remote access. Fix4 separately states D-003 hold/per-action
   authorizations (gate 5, §3.3 last bullet), so the reviewer should confirm (g) cannot be
   read as authorizing remote re-verification without the hold lift and per-action
   authorization.
7. **"Verified by review #4" for the retained W table.** Fix3's W1–W8/ownership table is
   retained by reference (§3.7). The review of fix 2 (revision B, `fba1087`) says the
   six-file ownership boundary is substantially improved; verify it supports the broader
   "verified by review #4" claim for all W1–W8/consume-never-author content, and check
   that retained W rows that mention the old §1 gate do not conflict with the replaced
   wording.
8. **Residual supersession gaps.** Because fix4 claims wholesale supersession, grep all
   prior versions for gate/status language beyond the 19 listed locations (original
   deferred plan, fix 1, fix 2, fix 3), including implicit status/trigger sentences and
   parentheticals. Also verify §2.1's quoted prior text matches actual line content and
   that no retained verified-facts section restates an old status.
9. **Line references and counts under concurrent edits.** Many cited files (`status.md`,
   `backlog.md`, `decisions.md`, plan docs) are modified by other sessions (at 09:42Z the
   worktree had several modified files outside this task). Re-read every cited line at the
   review commit; do not accept line anchors from a moving HEAD. Check fix4's capture-time
   HEAD (`247412e`) vs review HEAD (`0bd1886` at 09:45Z) and whether any fact is
   HEAD-dependent (fix4 claims its facts are file content + local git objects).
10. **Minor consistency to check:** gate 1 uses "UNRESOLVED — not counted met", while
    gate 1b uses "UNRESOLVED / NOT EVIDENCED COMPLETE"; §2.4 says the same wording applies
    to gate 1b where applicability is unresolved. Confirm the distinction is intentional
    and both are visible in §3.2/§3.3/§3.6 without calling either "inapplicable" or
    "failed".
11. **Read-only integrity:** fix4 says only its file was written and one network read was
    made; no raw response was retained. Reviewer can independently corroborate the parity
    snapshot (our read at 09:35:45Z matched) but should not treat the historical API claim
    as permanent; also confirm no evidence/source/plan edits or Git mutation by this task
    (the concurrent commits were separate sessions).

---

## 4. Suggested read-only review checks

```bash
# review chain identity and ancestry
git show -s --format='%H %cI %s' 2ec4c70 fba1087 247412e a10cb34 0bd1886 HEAD
git show 2ec4c70:plans/review-phase6-c7-deferred-plan-fix2-s24.md | sha256sum
git show fba1087:plans/review-phase6-c7-deferred-plan-fix2-s24.md | sha256sum
sha256sum plans/review-phase6-c7-deferred-plan-fix2-s24.md plans/phase6-c7-deferred-plan-fix4-s24.md
git show a10cb34:plans/phase6-c7-deferred-plan-fix4-s24.md | sha256sum
git diff a10cb34 -- plans/phase6-c7-deferred-plan-fix4-s24.md
git merge-base --is-ancestor 2ec4c70 HEAD; echo $?
git merge-base --is-ancestor fba1087 HEAD; echo $?

# key line anchors
sed -n '230,262p' plans/phase-plan-r5.md
sed -n '173,191p' plans/phase6-execution-plan.md
sed -n '183,200p' plans/phase6-ops-docs.md
sed -n '5,20p' plans/phase5-exit-criteria.md
sed -n '73,86p' decisions.md

# tag
git cat-file -t v0.2.0 && git rev-parse v0.2.0 'v0.2.0^{commit}'

# prior-gate residual scan (expect only quoted/superseded/withdrawn hits)
git grep -nE 'E6 four runs PASS|inapplicable|new, separately approved Phase 1 release|Status:|DEFERRED' \
  -- plans/phase6-c7-deferred-plan-s24.md plans/phase6-c7-deferred-plan-fix-s24.md \
     plans/phase6-c7-deferred-plan-fix2-s24.md plans/phase6-c7-deferred-plan-fix3-s24.md

# absence/claim checks
for p in docs/release docs/release/sweep-manifest.json scripts/doc_drift_sweep.py \
         plans/phase6-runbook-merge-plan.md DELIVERABLES-INDEX.md; do test -e "$p" && echo "PRESENT $p" || echo "absent $p"; done
git log --all --name-only --pretty=format: | grep -i DELIVERABLES || echo "no tracked DELIVERABLES path"
grep -rn 'DELIVERABLES' --exclude-dir=.git . | cut -d: -f1 | sort | uniq -c

# live parity-run recheck (read-only, unauthenticated)
curl -sS 'https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100'
```

---

## 5. Files read for this note

| Path | Role |
|---|---|
| `plans/phase6-c7-deferred-plan-fix4-s24.md` | Document under review prep (436 lines / 33,957 B at 09:45Z; commit `0bd1886`; earlier `a10cb34` version 432 lines) |
| `plans/review-phase6-c7-deferred-plan-fix3-s24.md` | Governing required changes (3 RCs) |
| `plans/review-phase6-c7-deferred-plan-fix2-s24.md` | Revision A at `2ec4c70` / revision B at `fba1087` |
| `plans/review-phase6-c7-deferred-plan-s24.md`, `review-phase6-c7-deferred-plan-fix-s24.md` | Chain provenance |
| `plans/phase-plan-r5.md`, `plans/phase-plan-r4.md`, `plans/phase-plan.md` | Phase 5 / entry / citations |
| `plans/phase6-execution-plan.md`, `plans/phase6-ops-docs.md`, `plans/phase6-user-gated-items.md` | C5/C7 ownership, ops-docs entries, U guards |
| `decisions.md`, `status.md`, `backlog.md`, `plans/evidence-index.md` | Decisions, status labels, backlog, P12 |
| `plans/phase5-exit-criteria.md`, `plans/work-p5-c13-status-fix-s24.md`, `plans/work-p5-c11-test-evidence-s24.md` | Phase 5 criteria and C11/C13 status inputs |
| `plans/phase6-c7-deferred-plan-fix-s24.md`, `...-fix2-s24.md`, `...-fix3-s24.md` | Superseded prior versions |
| `memdio-rs/rust-toolchain.toml` | 1.85.0 pin |
| `/tmp/opencode/c13_runs.json` | Independent read-only parity API snapshot for corroboration |

Read-only prep note; no verdict, no edits, no Git mutation, no benchmark.

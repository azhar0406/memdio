# P6-C7-FIX4-CHECK-S-S26 — claims in `plans/phase6-c7-deferred-plan-fix4-s24.md`

**Capture cutoff: 2026-12-17 16:46:15Z.** Read-only run: only this report file written. No source/plan/evidence
edits, no git mutations, no benchmarks. Repo `phase5-parity` @ `e1b90664…`; dirty tracked files: `memdio-issues.md`,
`status.md` only.

## 1. Target identity and review position

| Property | Value |
|---|---|
| Path | `plans/phase6-c7-deferred-plan-fix4-s24.md` |
| Size / lines | 33,957 B / **436 L** |
| mtime | 2026-12-17 **09:40:18Z**; tracked, clean vs HEAD |
| Review | **UNREVIEWED** — reviews exist for `-s24` (CR 06:56:44, 4 items), `-fix` (APPROVED 08:18:27), `-fix2` (CR 08:56:24, 3 items), `-fix3` (CR 09:17:50, 3 items, committed `247412e` 09:33:19Z). **No `review-…-fix4-s24` exists** → fix4 is the chain tip and its own §0.2 says closure is the reviewer's call |
| Self-declared | C7 remains **DEFERRED**; gate 1 restated **UNRESOLVED — not counted met**, the "inapplicable" wording of fix 2/fix 3 **withdrawn**; §2.1 supersedes fix 1–3 wholesale |

## 2. The self-describing header claims verify **exactly** (the strongest part)

| Claim | Independent re-check | Verdict |
|---|---|---|
| "a concurrent session's `wip(s24)` commit `a10cb34` (09:39:43Z) included this file byte-for-byte … SHA256 `58bd5d52187e2636af6b36933c5c6476…` for the **432-line** version" | `a10cb34` exists, 09:39:43Z; `git show a10cb34:…fix4…` = **432 lines**, sha256 = `58bd5d52187e2636af6b3693…` → **prefix-exact match** | **VERIFIED exact** |
| Consequence today | worktree copy is **436 L**, sha256 `5caa3143…` → the doc grew 4 lines *after* that commit; its own hash no longer names the live file | note, not an error (the claim was scoped to "the 432-line version") |
| "Capture … HEAD `247412e3…`" | real commit (09:33:19Z, "batch queue fixes for c7/c…"), **ancestor** of live `e1b90664` | **VERIFIED** (capture-scoped, as the doc itself states) |
| Tag re-verified locally: `git cat-file -t` = `tag`, object `2e64101f…`, dereferences to `b2467ac…`, message "memdio 0.2.0 — Phase 0 release" | type **tag**; `git rev-parse v0.2.0` = `2e64101f8aee52457fc71c81962aa1258fa443c4`; peels to `b2467acacb…`; subject line = "**memdio 0.2.0 — Phase 0 release**" | **VERIFIED exact** |
| Release/asset state only repository-recorded: `status.md` L406–408, `decisions.md` L84–85 | status.md:406 tag, :407 Release + 12 assets, :408 `main` = `c1c4848`; decisions.md:84 = "Release: …/releases/tag/v0.2.0 — published (not draft/prerelease), 12 assets: 3 wheels + 4 JSON + 4 MD", :85 "`main` untouched at `c1c4848`. No PyPI publish." | **VERIFIED exact** |
| "One network read: unauthenticated REST … at 09:35:53Z" | re-queried at 16:44:13Z: `total_count` **30**, **0 successful**, **24 queued**, **6 completed failures** | honest scope; now **capture-scoped-stale** — see §4 |

## 3. §0 review-provenance repair — every element verifies, including the revision archaeology

* Table row 1: `review-phase6-c7-deferred-plan-s24.md` CR with **4** required changes, 4,270 B → live: CR, **4**
  numbered items, **4,270 B** ✓ **VERIFIED exact**.
* Row 2: `review-…-fix-s24.md` **APPROVED**, reviewing "fix 1 (**236 lines**)" → live verdict APPROVED;
  `phase6-c7-deferred-plan-fix-s24.md` = **236 lines** ✓ **VERIFIED exact**.
* Row 3/4, the subtle one: "**revision A** … 2 RCs … revision A committed 08:35Z; revision B's file mtime is 08:56Z and
  it was committed at 09:15Z", identified by "the durable `2ec4c70` reference" → live: `2ec4c70` (08:35:29Z) holds a
  `review-…-fix2-s24.md` with exactly **2** numbered items; the current worktree copy has **3** items, mtime **08:56:24**,
  and the later commit touching it is `fba1087` at **09:15:46Z** ✓ **VERIFIED exact, all four coordinates**. The
  doc's claim that fix 3 answered revision A while the operative review is revision B is therefore *demonstrable*, not
  rhetorical.
* Row 5: `review-…-fix3-s24.md` CR, 3 RCs, committed `247412e` → **VERIFIED** (3 items; committed 09:33:19Z).
* §0.3 quotes the fix3 review's anchors `:3–5,26–37,296–302` → live review-fix3:9 cites exactly
  "`:3–5,26–37,296–302`" ✓; fix3 is 306 L so `:296–302` exists ✓.
* §0.2 maps RC1/RC2/RC3 to §1/§2–§3/§0 and states "No review item is claimed closed by this document" — consistent
  with §6's 3-row map. Unlike fix2 (which mapped only 2 of 3 items), fix4 answers **all three**, and §2.1's supersession
  table is the mechanism for RC2.

## 4. §1 Phase 5 ≠ Phase 6 C5 — the central correction is right; its CI census is now stale

* **Phase 5 = parity hardening**: `phase-plan-r5.md:230` = `# Phase 5 — Rust/Python parity hardening` ✓.
* **C5 = audit-trail scribe**: `phase6-execution-plan.md:173–177` = `Chunk C5 — Audit-trail scribe` (Dev E; may edit
  only `plans/reference-manifest.txt` + `plans/archive/CONSOLIDATION-SUMMARY.md`) ✓.
* The two withdrawn parentheticals are quoted faithfully: fix2 `:68` "**(C5 is Phase 5)**" and fix3 `:85`
  "**(C5 lives in Phase 5)**" — both verbatim ✓, and both **false** ✓.
* `r5:259` quoted verbatim ✓ ("…**and** Phase 5 complete"), and `execution plan:189` quoted verbatim ✓
  ("independent DAG branch (does not depend on C1–C6, but never touches C1–C6 files)"). The two are genuinely in
  conflict, and the doc correctly refuses to resolve it unilaterally.
* **Parity CI at 09:35:53Z**: doc says 10 runs, 0 successful, 9 queued, 1 completed failure (`8a16bade`,
  2026-12-12T19:34:12–19:37:47Z). Live 16:44:13Z: **30 runs, 0 successful, 24 queued, 6 completed failures** —
  `e7c2381f`, `2ec4c702`, `387ac31f`, `d468cfc5`, `dfdef82e` have all **concluded `failure`** since capture, plus
  `8a16bade` (run id `49016910869`, matching the C13 report's own row). So the numbers are **capture-scoped-stale**,
  but the load-bearing conclusion is **still exactly true**: **0 successful `parity.yml` runs ever on this branch**.
  Note the doc scoped "no green run" to *this workflow*: `rust.yml` *is* green at `8a16bade` (C13 report `:42`), which
  is why §1.3's scoping wording is correct rather than evasive. Its caution "Queued is **not** failed and **not**
  green" has now been vindicated the hard way — 5 of the 9 runs it listed as queued became failures.
* Criterion 13 "**BLOCKED / NOT GREEN**" per `work-p5-c13-status-fix-s24.md` re-captured 07:49Z → live: that file
  (11,672 B, mtime **07:49:34Z**) states "Criterion 13 disposition — **BLOCKED / NOT GREEN**" (`:18`) and "the only
  branch-head run of `parity.yml` concluded `failure`; 16/16 matrix cells failed before parity assertions" (`:55`) ✓.
* Criterion 11 "**PARTIAL**: 3 of 8 parity tests have frozen-state evidence, 5 do not" per
  `work-p5-c11-test-evidence-s24.md` (07:59Z) → live: file 14,451 B, mtime **07:59:58Z**, `:9` "have frozen-state
  evidence (criteria 1–3); **five** do not (criteria 4–8)", `:34` "(a) the ECC grep — exits 0" ✓ **VERIFIED**.
* "r5's own Phase 5 checklist is stale: **L245** still says 'MSRV 1.79.0 per `rust-toolchain.toml`', while the approved
  pin is **1.85.0** (vote `v1797491336`, decision A; `decisions.md` L190–206; `memdio-rs/rust-toolchain.toml` channel
  `1.85.0` at HEAD, committed `dfdef82` 08:28Z)" → **VERIFIED on all five points**: r5:245 verbatim;
  decisions.md:190–206 holds the vote block `v1797491336` with **Decision: A** (7 A vs 2 C) and the
  "Phase 5 C12 MSRV exception (approved 2026-12-17; vote v1797491336 Decision A)" section pinning **1.85.0**;
  `rust-toolchain.toml` has `channel = "1.85.0"`; that file's last commit is **`dfdef82` 08:28:07Z**.
* "16 criteria of `plans/phase5-exit-criteria.md`" → file present (6,116 B) and criterion **16** exists
  ("16. **No divergent shipped path or unapproved exception remains.**") ✓.

## 5. §2 E6 wording, supersession ranges and the gate table

* **§2.2 E6 stated exactly** — "all four E6 runs exited 1 with `gate.passed == false` … 4/4 independently **ACCEPTED**
  under the ratified OQ-2/D-007 two-level contract". Every cited anchor is verbatim: `r5:131` tail "raw exit 1
  preserved, 4/4 ACCEPTED"; `r5:144` tail "all four runs exit 1 / `gate.passed == false` … separately ACCEPTED under
  E3=B; **no PASS relabel**"; `decisions.md:60` "D-007 — CLOSED by USER: **RATIFIED**"; `status.md:397–398`
  "**ACCEPTED, 4/4 E3=B stands**" / "E6 = COMPLETE and independently accepted: 4/4 runs" → **VERIFIED exact**. This is
  the correction fix2/fix3 both lacked: they wrote "E6 4/4 accepted" without the raw-exit-1 fact.
* **Stale phrase** `ops-docs §6 entry 1, L186` ("Phase 1 released per `plans/phase-plan.md` L151 — i.e., **E6 four runs
  PASS**") → **VERIFIED verbatim** at `phase6-ops-docs.md:186`; the correction "L151 is a Confidence line; Phase 6's
  entry is L156" carries fix2's **one-line drift**: live `phase-plan.md:150` is the Confidence line, **:151 is blank**,
  :156 is the Entry line ✓ (substance right, cite one line off — and "four-PASS" does contradict r5:136's "nothing
  labelled PASS" clause, which the doc cites correctly).
* **§2.3 declined-release alternative**: `r5:146` contains exactly "If the user declines release scope entirely (OQ-7),
  Phase 1 ends at step 2 and edge 9 resolves as 'release scope declined'" ✓ **VERIFIED**; and §2.3's withdrawal of the
  fix2/fix3 mandate ("a new act is **one permitted outcome**, never a mandated one") is a legitimate reading of the
  OQ-7 alternative rather than an invention.
* **§2.1 supersession ranges**: fix1 `L41, L161, L199, L213–217, L219–220` all re-checked (residual status line at
  `:219–220` verbatim: "**Status:** DEFERRED — awaiting Phase 1 release evidence + approval/review reconciliation +
  sibling input review + D-003 hold lift and per-action user authorizations. C7 is not DONE.") ✓; fix2
  `L76–79, L98–102, L165–173, L177–180, L184–186, L190–193, L217–221` all land on the quoted text ✓ (the
  "inapplicable/not applicable" wording really is at fix2 `:79`/`:171`); fix3 `L106–112, L137–140, L208–219, L221–227,
  L229–233, L235–240, L288–292` land correctly ("inapplicable" live at fix3 `:111` and `:218`; `:140` = "cannot be
  reused") ✓. **Every supersession cite points at the text it claims to supersede.**
* **§2.5 gate table** — each row's evidence verifies: gate 2 D-001 CLOSED/ACCEPTED (`decisions.md:59`, and the L6–16
  ruling block); gate 3 PARTIAL (`decisions.md:63` approves "Phases 1-6 … as written in `plans/phase-plan-r4.md`" while
  r4:12/r5:15 say "remains **unapproved** until the user accepts"); gate 5 D-003 UNMET (`decisions.md:26–30` planning-only
  hold: "No source-code changes, no remote access, no benchmarks, no commits"); U1–U5 real at
  `phase6-user-gated-items.md:5–13` (U1 push, U2 merge, U3 tag push, U4 Release publish, U5 PyPI) with
  `decisions.md:62` as the "NOT authorized" line; **"eight ops-docs §6 exit criteria"** → exactly **8** bold-numbered
  criteria in `phase6-ops-docs.md` §6 ✓; **P12** = `plans/evidence-index.md` (84,978 B) whose `:5` reads "Repository
  state when generated: HEAD = `phase0-ci-verify` @ **`62096dd`**; origin still `6f7ba48`; **0 tags**" ✓ and `62096dd`
  is a real commit (2026-12-11 16:30:14 +0530) — the doc's "generated at `62096dd` with '0 tags' and headers only" is
  **VERIFIED exact**, which is how gate 4 gets "LANDED, REVIEW UNCONFIRMED" rather than "satisfied".

## 6. §4 preserved facts, §4.2 absences, §4.3 precision

* §4.2 "absent (re-checked 09:37:40Z)": `docs/release/`, `docs/release/sweep-manifest.json`,
  `scripts/doc_drift_sweep.py`, `plans/phase6-runbook-merge-plan.md`, `DELIVERABLES-INDEX.md` → **5/5 still ABSENT** ✓,
  so "sweep exit 0 is a future criterion, not a result" holds.
* §4.3 on `DELIVERABLES-INDEX.md`: "not in the worktree and not tracked; **no reachable commit** contains a path
  matching `*DELIVERABLES*`; the only occurrence is the name inside `plans/evidence-index.md` (**L134**)" →
  `git ls-files '*DELIVERABLES*'` = none; `git log --all -- '*DELIVERABLES*'` = **no commits**; and
  `plans/evidence-index.md:134` = "| `DELIVERABLES-INDEX.md` | 22,561 | DELIVERABLES INDEX — Phase" ✓
  **VERIFIED exact, including the line number.** This is the kind of precision the earlier fixes lacked.
* §4.4 limitations are honest (files + local git objects + one REST read; queued ≠ concluded; C11/C13 figures quoted
  from the two reports, not re-derived).

## 7. Verdict

**The best of the four, and still correctly DEFERRED — but unreviewed, and its one network census is already stale.**
Verified exact: the 432-line/SHA256/`a10cb34` self-description, the tag object + message, the review-chain table
(including the 2-RC `2ec4c70` "revision A" vs 3-RC `fba1087` "revision B" distinction, and review-fix3's own anchor
list), fix1's 236 lines and `:219–220` status line, every supersession range, the D-007/raw-exit-1 E6 formulation with
all four anchors, r5:259 vs execution-plan:189, r5:245's stale MSRV line against the 1.85.0 pin and `dfdef82`, the
criterion-13/11 dispositions, the 8 ops-docs criteria, the P12 "0 tags at `62096dd`" detail, and the
`DELIVERABLES-INDEX` non-existence. Cautions for the reviewer: (1) the §1.3 CI census (10 runs / 9 queued / 1 failure)
is now **30 / 24 / 6** and the conclusion it supported ("0 green, `parity.yml` never concluded success") is unchanged
but must be re-captured at ruling time; (2) `phase-plan.md:151` remains one line off (the Confidence line is `:150`,
`:151` is blank) — inherited from fix2 and the only citation defect found; (3) the doc's own hash names the 432-line
blob, not today's 436-line file, so quote it by path + HEAD, not by that hash; (4) §2.1/§3 replace "inapplicable" with
"UNRESOLVED", which is the right call but is exactly what review #4/#5 demanded, so only the reviewer can score it;
(5) no gate is waived and C7 stays **DEFERRED** — correct, since C1–C6 have not executed and `docs/release/` does not
exist.

# Review — P7-1 C7 deferred-plan fix5 re-issue (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Work reviewed:** `plans/phase6-c7-deferred-plan-fix5-s40.md`  
**Authority:** APPROVED Phase 7 plan, chunk P7-1

Read-only review except for this file. Both corrections required by
`plans/review-phase6-c7-latest-status-s27.md` are present and independently supported. The five gate rows remain
conjunctive, C7 remains DEFERRED, and the sibling-file sequencing condition is removed. Approval is withheld for two
other factual regressions: §3 falsely calls its changed gate table verbatim and drops the recorded release evidence,
while §6 falsely says the C7-listed drift-script path has not been created even though independent P7-2 created it
before this re-issue was written.

## 1. Exact artifact and primary hashes

At **20:07:51Z**, with the same proposal hash reconfirmed at **20:16:06Z**:

```text
b4acb0c611f957687d5e0962cfff9dafb32eb3851db44a44f957809de2b73468  plans/phase6-c7-deferred-plan-fix5-s40.md
78c5968be9836613265bfa3ab4c29909b62b83d18466d2f3a99b5b5b316e201a  plans/phase6-c7-deferred-plan-fix-s27.md
fc48389d908a2c8883ecbb3f926306a2d73de86768da8034503c796ad9d10b10  plans/review-phase6-c7-latest-status-s27.md
f3596bb5414707dbd2cd8af5517929ac1e203153ea81e06705f84ec6049c86b8  plans/work-p5-c13-ci-status-s26.md
4e5eac5ba971be48858050e6006538e2027bc59af9c5214378196b6edf4a0d50  plans/archive/work-p5-c13-poll-s27.md
```

The new plan is 134 lines, 10,780 bytes, mtime 20:04:11Z. The abbreviated hashes in its provenance/evidence sections
match these full values. Its review-chain status correctly identifies fix-s27 as CHANGES_REQUESTED with two required
changes and does not claim closure unilaterally.

## 2. Required RC1 correction — independent DAG PASS

The old fix-s27 §4 item 7 said `C7 runs only after C1–C6`. The re-issue removes that condition and instead states
that C7 is an independent DAG branch that may run before, with, or after sibling chunks, subject to its own gates and
without writing sibling-owned files.

Independent evidence:

- `plans/phase6-execution-plan.md:199-201` says C7 is an “independent DAG branch (does not depend on C1–C6, but
  never touches C1–C6 files)” and branches off the master schedule, gated separately.
- The re-issue preserves the distinct Phase 5 parity prerequisite and Phase 6 C5 scribe role; it does not invent a
  replacement dependency.
- Gate 1b remains **UNRESOLVED / NOT EVIDENCED COMPLETE**, and the authorized-clarification request remains open.
- Independent `rg -c 'C1[-–]C6' plans/phase6-c7-deferred-plan-fix5-s40.md` produced no matches and returned the
  expected no-match rc **1**. The plan's “0 matches” meaning is truthful; its prose quote uses “C1 through C6” only
  to identify the deleted condition.

§4 item 7's independence statement is therefore substantively correct, not merely token removal.

## 3. Required RC2 correction — parity evidence historicized PASS

The re-issue expressly labels the 2026-12-17T09:35:53Z ten-run capture historical/superseded and makes no fresh-live
verification claim. Independent primary-source reads confirmed:

- `work-p5-c13-ci-status-s26.md:128-147` records **30** phase5-parity runs at 12:56Z: **28 queued**, **2
  completed/failure**, **0 success**. The failures are runs 50010370782 (`dfdef82`) and 49016910869 (`8a16bad`).
- The same file `:174-185` records repo-wide successful Parity `total_count: 0`, criterion 13 NOT PROVEN/BLOCKED,
  and tip run 50034004995 still queued with 8/8 macOS jobs not started.
- `plans/archive/work-p5-c13-poll-s27.md:38-45` records the later **13:57:22Z** state: run 50034004995 queued,
  `updated == created == 10:41:32Z`, no scheduling movement for 3 h 16 m, eight queued jobs without runners, and
  repo-wide queued `total_count=50`.

The old non-archive poll path is absent and the archive path exists; the plan's drift note and full abbreviated hash
are accurate. The new gate 1b evidence and checklist item 4b appropriately require a fresher authorized read before
execution. Phase 5 remains unresolved rather than being declared failed or complete.

## 4. Required correction A — restore gate-1 evidence and stop claiming verbatim carriage

§3 is headed “carried verbatim from fix-s27 §3,” but it is not verbatim. Rows 1b and 5 intentionally change, and row
1 materially deletes most of the governing evidence. Fix-s27 row 1 records:

- E6 accepted under D-007 with **raw exit 1** and `gate.passed=false`;
- evidence commit `336714b`, plans `b2467ac`;
- annotated tag `v0.2.0` resolving to `b2467ac`;
- the recorded 12-asset GitHub Release and the disputed Phase 0/Phase 1 label.

The new row says only “E6 4/4 accepted under D-007 does not equal a release event.” That statement alone is true,
but it omits the actual recorded tag/Release and the reason its applicability remains disputed. It therefore weakens
the gate's provenance and can misleadingly read as though no release event exists.

Independent local evidence confirms `v0.2.0` tag object
`2e64101f8aee52457fc71c81962aa1258fa443c4`, dereferencing to
`b2467acacb42c05c4db637a75cd5ad9ef7b521b9`. `decisions.md:80-86` records the pushed annotated tag and published
12-asset Release. No fresh network claim is needed.

**Required correction:** restore the full fix-s27 gate-1 evidence or an equivalent complete statement, including the
raw E6 result, tag/Release record, and phase-label/applicability dispute. Keep gate 1 UNRESOLVED pending an authorized
decision; do not resolve it in either direction. Rename §3's heading/change map to describe the actual row updates
rather than “carried verbatim.” The other four gate statuses and the conjunctive sentence may remain unchanged.

## 5. Required correction B — account for the independently owned P7-2 script

§6 says `docs/release/` is absent, “so C7's disjoint file set … + `scripts/doc_drift_sweep.py` … is not yet created.”
The inference and current factual claim are false. Filesystem birth/mtime evidence is:

```text
scripts/doc_drift_sweep.py
  birth=2026-12-20 20:00:24.986639046 +0000
  mtime=2026-12-20 20:02:24.948644766 +0000
plans/phase6-c7-deferred-plan-fix5-s40.md
  birth=2026-12-20 20:03:16.441647222 +0000
  mtime=2026-12-20 20:04:11.995649871 +0000
```

The script existed before this plan was created. Independent `test -f` returned rc **0** at 20:16:06Z. It is the
independently approved P7-2 preparatory-tool deliverable, not evidence of C7 execution and not a file P7-1 may edit.

**Required correction:** retain the true statement that `docs/release/` and C7 ops-docs outputs are absent, but state
that the script path now exists under P7-2 ownership/handoff and remains outside C7 execution. Do not claim the whole
path set is absent, do not roll back or edit P7-2's file, and do not treat its existence as satisfying any C7 gate.
The disjoint-file boundary must reflect this handoff explicitly.

## 6. Planning-only scope, gates, and hygiene PASS

C7 remains DEFERRED with all five rows conjunctive and no elapsed-time waiver. `docs/release/` remains absent
(existence test for absence rc **0**). No release, remote, publish, benchmark, or Git mutation is proposed or
attributed to P7-1. HEAD remains `8b052b28375a1addfd6e1c9c9285cd720d6ca7d4`.

The only P7-1-owned new file is `plans/phase6-c7-deferred-plan-fix5-s40.md`; the independent review output is this
file. Concurrent P7-2's script/report, P7-3's `NEEDS_USER.md`, and their reviews are separate owner sets and are not
P7-1 scope violations. No `docs/release` output was created.

At **20:16:06Z**, fresh `python3 scripts/check_relative_links.py --root . --strict` returned rc **0**, scanned
7,629 Markdown files, and reported `OK=556 WARN=0 FAIL=0`. `git diff --check` returned rc **0** at 20:07:51Z and
20:16:06Z.

## 7. Independent evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| proposal/review/source hashes | 20:07:51Z, 20:16:06Z | 0 | stable `b4acb0c6…`; cited pins match |
| sequencing-token search | 20:14Z | 1 (no match) | zero C1–C6/C1-C6 tokens; independence prose correct |
| execution-plan DAG read | 20:14Z | 0 | independent C7 branch at :199-201 |
| 30-run parity source read | 20:08Z | 0 | 28 queued / 2 failure / 0 success; repo success 0 |
| later archived poll source read | 20:08Z | 0 | 13:57:22Z queued, 50 repo-wide queued |
| old/archive poll existence | 20:14Z | 1 / 0 | old absent, archive present |
| gate-table comparison | 20:14Z | 0 | not verbatim; gate-1 evidence omitted |
| local tag object/commit | 20:14Z | 0 | `2e64101f…` → `b2467ac…`; release record preserved in decisions |
| script and plan birth/mtime | 20:14Z | 0 | P7-2 script predates P7-1 plan |
| docs/release absence / script presence | 20:16:06Z | 0 / 0 | docs absent, script exists |
| strict link gate | 20:16:06Z | 0 | 7,629 files; OK=556 WARN=0 FAIL=0 |
| `git diff --check` | 20:07:51Z, 20:16:06Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED.** The two review-mandated P7-1 corrections are complete and need no rework. Before approval,
restore the complete gate-1 release/provenance evidence with an accurate non-verbatim change description, and correct
§6 to acknowledge the already-created independently owned P7-2 script without treating it as C7 execution. Keep C7
DEFERRED and all gates unchanged. No source edits, release operations, new vote, or user-only action is required.

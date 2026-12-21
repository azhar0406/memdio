# Review — P7-3 `NEEDS_USER.md` status synchronization (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Work reviewed:** `NEEDS_USER.md`  
**Authority:** APPROVED Phase 7 plan, chunk P7-3

Read-only review except for this file. The rewrite correctly removes stale Phase 6 blockers, records the approved
closeout, preserves all ten user-only actions without secret material, and passes the exact grep/count/gate checks.
One user-facing Phase 7 scope sentence remains inaccurate: it classifies the blocked P7-4 local commit as
census/list-only work and narrows P7-5's census to legacy docs. Correct that sentence; no other content rework is
needed.

## 1. Exact artifact and current Phase 6 facts PASS

At **20:18:48Z**, and unchanged at **20:19:46Z**:

```text
SHA-256 fbbc7d15e109407124612c56f6eb33b5f0575b2f08f5639f722fad483e0deb5c
path=NEEDS_USER.md; 30 lines; 2,028 bytes
mtime=2026-12-20 20:08:44.993662888 +0000
git status=?? NEEDS_USER.md (the planned pre-existing untracked owner file)
```

Independent facts match the rewrite:

- HEAD and `origin/phase6-archive` are both `8b052b28375a1addfd6e1c9c9285cd720d6ca7d4`.
- Phase 6 is complete, C5 acceptance is MET under vote v1797793091 A and approved review r3, and C6 streams are
  approved as stated in the approved Phase 7 plan and retained status ledger.
- The old C5 execution-blocked, C6 decision-blocked, and four-dirty-file recommendation text is gone.
- The replacement accurately directs the user to authorizations rather than the obsolete “go C5” instruction.

The requested acceptance grep was independently run:

```text
rg -n 'C5.*BLOCKED|C6: blocked' NEEDS_USER.md
exit=1 (no matches)
```

The mention at line 9 that those earlier lines were removed is not a stale claim match and is acceptable.

## 2. Complete U1–U10 menu PASS

`rg -c '^- U' NEEDS_USER.md` returned **10**. Independent row-by-row comparison with
`plans/phase6-user-gated-items.md:9-18` confirmed:

| ID | Current user-facing meaning | Assessment |
|---|---|---|
| U1 | push to origin | matches; explicit authorization retained |
| U2 | merge/fast-forward main | matches separate-promotion rule |
| U3 | annotated tag push | matches |
| U4 | GitHub Release publish | matches; new release requires new go |
| U5 | PyPI publish | matches |
| U6 / N1 | secret-like redaction of untracked evidence | matches; no actual value/pattern disclosed |
| U7 / N2 | intended mac-rerun-record reconciliation | matches human-intent decision |
| U8 / N3 | scoped local README/status/evidence commit | matches scope-approval requirement |
| U9 | legacy docs/gate/archive deletion | matches; archive-not-delete default retained |
| U10 | Agent37/stalled-worker lifecycle | matches destructive remote lifecycle gate |

No secret value, token, credential, redaction pattern, or protected Agent37 instance identifier is reproduced.
The recommendation asks the user to name specific authorizations and does not grant any itself.

## 3. Required correction — make the P7-4/P7-5 sentence truthful

`NEEDS_USER.md:13` currently says:

> “P7-4 (local unpushed commit) needs U8 scope approval; P7-5 (delete legacy docs) needs U9. Both stay
> census/list-only until then.”

This conflicts with the approved plan:

- **P7-4** is a local unpushed **commit** of `decisions.md`, `status.md`, and the master evidence index. It is
  **BLOCKED** on U8-shaped scope approval; it is not a census/list-only chunk and cannot be characterized as merely
  list work pending approval.
- **P7-5** is a timestamped census of **every** `git status --porcelain` `??` entry, classified as proposed deletion,
  retain-for-review, concurrently owned, or out-of-scope. Its **census is executable now**. Only deletion is blocked
  on U9. Its scope is untracked/scratch cleanup, not solely “legacy docs” (U9's separate legacy-doc wording).

**Required text correction:** keep P7-4 blocked pending U8 scope approval, state that P7-5 census/list work may run
now, and state that any deletion remains U9-blocked. For example:

> “P7-4 stays blocked pending U8 scope approval and remains unpushed (U1). P7-5's full untracked census/list may run
> now; every deletion remains blocked on U9.”

No change to the U1–U10 rows, Phase 6 summary, or recommendation is needed. This is a user-facing scope/truth fix,
not an execution expansion.

## 4. Gates, hygiene, and owner scope PASS

At **20:19:46Z**:

```text
python3 scripts/check_relative_links.py --root . --strict
Scanned 7630 Markdown files, 556 relative link(s).
OK=556  WARN=0  FAIL=0
strict_gate_exit=0

git diff --check
diff_check_exit=0
```

`git diff --check` also returned rc **0** at 20:18:48Z. The edited file is exactly the P7-3 owner file
`NEEDS_USER.md`; it was already untracked and retains that status. No tracked source/docs file was modified, no
commit/push/tag/release action occurred, and no other file is attributed to P7-3. Concurrent P7-1 and P7-2
plans/tools/reports and all review files belong to separate owner sets.

## 5. Independent evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| NEEDS_USER SHA/stat/status | 20:18:48Z, 20:19:46Z | 0 | stable `fbbc7d15…`, 30 lines, untracked owner file |
| stale C5/C6 blocker grep | 20:18:48Z | 1 (no match) | required empty result |
| U-row census | 20:18:48Z | 0 | exactly 10 rows |
| U1–U10 semantic comparison | 20:18–20:19Z | 0 | all governing actions preserved; no secrets/patterns |
| HEAD/origin | 20:19:46Z | 0 | both `8b052b2`; Phase 6 push claim true |
| P7-4/P7-5 scope comparison | 20:18–20:19Z | 0 | line 13 requires correction |
| strict link gate | 20:19:46Z | 0 | 7,630 files; OK=556 WARN=0 FAIL=0 |
| `git diff --check` | 20:18:48Z, 20:19:46Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED**, narrowly. Correct only the P7-4/P7-5 sentence in `NEEDS_USER.md`: P7-4 is a blocked local
commit, P7-5's full untracked census may run now, and deletion alone remains U9-blocked. The Phase 6 closeout,
U1–U10 menu, stale-claim removal, owner scope, strict gate, and diff-check all pass. No new vote or user-only action
is needed to prepare this correction.

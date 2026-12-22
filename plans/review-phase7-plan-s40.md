# Review — Phase 7 discovery proposal (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Proposal reviewed:** `plans/phase7-plan-s40.md`  
**Authority:** closed vote **v1797794409 A**

Read-only review except for this file. The proposal is concise, mostly well grounded, and does not execute any
Phase 7 or C7 work. However, its central P7-1 premise is falsified by an existing substantive review, and the
D-003/commit rules and two acceptance criteria are internally inconsistent. Correct the plan before approving or
dispatching any execution chunk.

## 1. Verified facts and safe boundaries

The following proposal claims independently verify:

- `decisions.md` records vote v1797794409 with three A ballots and closed decision A: bounded discovery/planning,
  execution only on reviewed approved chunks, and user-only actions excluded.
- Both roadmap files are explicitly Phase 0–6 documents and contain no `Phase 7` mention. Their phase headings run
  from Phase 0 through Phase 6; the original labels Phase 6 operational release/documentation consolidation.
- HEAD and `origin/phase6-archive` both equal `8b052b28375a1addfd6e1c9c9285cd720d6ca7d4`.
- The C7 fix-s27 file is 124 lines. Its §3 gates 1 and 1b are UNRESOLVED, gate 3 PARTIAL, gate 4 review
  unconfirmed, and gate 5 UNMET; all rows are conjunctive. `docs/release/` is absent. C7 execution must stay gated.
- `scripts/doc_drift_sweep.py` is absent. Root `NEEDS_USER.md` is an untracked 14-line file whose C5/C6-blocked and
  four-dirty-file statements are stale against the approved Phase 6 closeout.
- U1–U5 are exactly push, merge/tag-push, GitHub Release, and PyPI user authorizations as described. The proposal
  correctly prohibits release/publish actions, secret/credential access, protected Agent37 `a7yr9xquq7`, and
  destructive deletion without authorization.
- The current residual master-evidence-index diff is exactly 9 additions/9 deletions in 9 hunks. Four
  `phase5-results` files remain modified and are not owned by this proposal.
- At 19:32:29Z the strict link checker returned rc **0**, scanning 7,623 Markdown files with
  `OK=556 WARN=0 FAIL=0`.

The plan is 66 lines (within 120), states that ready local work is small, excludes benchmark/remote filler, names
risks and dependencies, and keeps deletion list-only. Its five proposed chunk owner sets do not overlap each other.
Those strengths should be retained.

## 2. Required change 1 — correct the existing C7 review status and P7-1

Proposal lines 28 and 60 say fix-s27 is “unreviewed” and that only fix-s24/plan-s24 reviews exist. That is false.
The current repository contains:

```text
plans/review-phase6-c7-latest-status-s27.md
SHA-256 fc48389d908a2c8883ecbb3f926306a2d73de86768da8034503c796ad9d10b10
11 lines; Verdict: CHANGES_REQUESTED
```

This review expressly evaluates `phase6-c7-deferred-plan-fix-s27.md` and gives two required changes:

1. Remove the newly invented `C1–C6 → C7` sequencing dependency at fix-s27 line 98, preserving C7's independent
   DAG branch and disjoint-file boundary.
2. Replace or accurately historicize the superseded 10-run parity snapshot using the retained newer evidence; the
   review cites a 30-run snapshot (28 queued, 2 failed, 0 successful) and a still later queued-state capture.

**Required correction:** replace P7-1's redundant “review the unreviewed plan” work with a bounded remediation
planning chunk that addresses those two existing findings, followed by independent review of that correction.
Cite the existing review and its verdict throughout the proposal. Keep C7 execution blocked on its own gates;
correcting its plan is not permission to create `docs/release/` or perform release operations. Update the claimed
ready-work inventory and user-facing C7 status accordingly.

## 3. Required change 2 — resolve D-003 and local-commit contradictions

Proposal §1 says D-003 still applies, but D-003 (`decisions.md:26-30`) says no source-code changes, no commits,
and exactly one new file under `plans/`. That conflicts with marking all of these executable:

- P7-2: a new Python script plus a second report file;
- P7-3: a root `NEEDS_USER.md` rewrite;
- P7-4: a commit.

State precisely how closed vote A scopes post-review Phase 7 execution. Either distinguish approved non-C7 Phase 7
work from the continuing C7/D-003 hold, or mark conflicting chunks blocked. Do not simultaneously invoke unchanged
D-003 as the working mode and approve work it expressly forbids.

P7-4's assertion that a local commit needs “a named user commit/push authorization” is also contrary to the cited
governing sources. `phase6-user-gated-items.md:22-23` contrasts allowed local commits with user-only pushes, and
`phase6-execution-plan.md:210` expressly describes a local docs-only commit, not pushed. Push remains U1/user-only;
a correctly scoped local commit is not automatically user-blocked.

Revise P7-4 to name its actual owned tracked paths (`decisions.md`, `status.md`, the master evidence index, and the
index as applicable), leave all four excluded `phase5-results` files untouched, and keep push blocked. Its current
acceptance, “`git status --porcelain` lists no tracked modifications,” is impossible while those four excluded
files remain dirty. Use path-scoped status/diff checks for the owned set plus an explicit assertion that the four
excluded files are unchanged by the chunk.

## 4. Required change 3 — separate P7-2 from gated C7 and define acceptance

Fix-s27 §6 names `scripts/doc_drift_sweep.py` as part of C7's own file set, while proposal §1 says C7 cannot execute
and §4 leaves Phase 7/C7 ownership for the reviewer to resolve. The plan must resolve this before dispatch:
explicitly designate P7-2 as independently approved, general Phase 7 preparatory tooling with no C7 execution and
no `docs/release/` work, or defer the script until C7 is unblocked. A reviewer should approve a stated disposition,
not invent one.

Define the inventory corpus exactly (which shipped docs/README roots, and whether root `NEEDS_USER.md` is included
as §4 recommends), and define JSON `rc=0` versus `rc=2` semantics rather than “2-as-listed.” Add a verifiable census
or independent cross-check so “full inventory” is testable. Retain the strict-link-gate guard and no-source-edit
boundary for the inventory report.

## 5. Required change 4 — make P7-5's full-inventory acceptance truthful

At 19:30Z independent `git status --porcelain` found **23 `??` entries** (and 7 ` M` entries). P7-5 lists only eight
scratch candidates but requires its inventory to match the whole `??` set. The omitted entries include
`NEEDS_USER.md`, this proposal, several `work-p5-*` and `work-p6-c7-*` artifacts, `tmp/`, `tmp_c4_*`,
`tmp_c8_red_60.txt`, and `verdict-tally-s26.txt`.

Require a timestamped census of every untracked entry at execution time, classifying each as proposed deletion,
retain/review, concurrently owned, or otherwise out of scope. The proposed-deletion subset need not equal the full
`??` set, but the inventory must account for all of it and must not include active owner files as deletion
candidates. Keep deletion blocked; no cleanup is authorized by this review.

## 6. Required change 5 — preserve all user gates and record runnable evidence

The governing user-gated file contains **U1–U10**, not only U1–U5: it also covers N1 secret redaction, N2 intent,
N3 scoped evidence commit, deletion, and remote/agent lifecycle. P7-3's user-facing rewrite and §4's decision list
must include these residual gates or prominently carry their status by explicit reference to the full governing
file; do not present U1–U5 plus commit/deletion as the complete outstanding decision set. Never reproduce secret
values or redaction patterns.

Finally, replace pseudo-command evidence such as `sed plans/phase6-user-gated-items.md:5-13` and the malformed
`git log --oneline`..`git log --oneline -3` notation with the actual runnable commands (for example,
`sed -n '5,13p' plans/phase6-user-gated-items.md` and `git log --oneline -3`), retaining UTC and exit/result data.
This is necessary for the evidence table to be independently replayable.

## 7. Scope, hygiene, and independent evidence ledger

At **19:32:29Z**, the reviewed proposal was:

```text
SHA-256 1f7275c341f290d1d45f2c6baa3401cd6c6764a12992c24c35137d21af1a7083
66 lines; mtime 2026-12-20 19:26:32Z; git status: ?? plans/phase7-plan-s40.md
```

No P7 execution artifact exists: the proposed fix-s27 review, drift script/report, and scratch inventory are all
absent. A filesystem inventory since 19:19Z under `plans`, `docs`, `scripts`, `memdio-rs`, and `phase5-results`
found only the proposal. Later root orchestration-ledger updates are not attributed to the developer.
`git diff --check` returned rc **0** at 19:29:39Z and 19:32:29Z.

| Independent probe | UTC | rc | Result |
|---|---|---:|---|
| proposal hash/line count/status | 19:29:39Z, 19:32:29Z | 0 | stable `1f7275c3…`, 66 lines, sole Phase 7 proposal |
| closed vote inspection | 19:30Z | 0 | A recorded; approved-chunk execution only |
| roadmap Phase 7 search | 19:30Z | 1 (no match) | both files define Phases 0–6 only |
| C7 gate/review inventory | 19:30–19:31Z | 0 | fix-s27 gated; existing latest-status review CHANGES_REQUESTED |
| drift-script and `docs/release` existence | 19:30–19:31Z | 1 (absent) | both absent |
| strict link gate | 19:32:29Z | 0 | 7,623 files; OK=556 WARN=0 FAIL=0 |
| Git HEAD/origin/status census | 19:30Z | 0 | `8b052b2` equal; 7 ` M`, 23 `??`; four phase5 modifications |
| master-index diff census | 19:30Z | 0 | 9+/9−, 9 hunks |
| post-discovery scoped-file inventory | 19:32:29Z | 0 | only `plans/phase7-plan-s40.md` |
| `git diff --check` | 19:29:39Z, 19:32:29Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED.** Do not dispatch P7-1–P7-5 from this revision. Correct the false “unreviewed fix-s27”
premise, resolve D-003/local-commit and C7-tool ownership, repair the P7-4/P7-5 acceptance criteria, preserve all
U1–U10 user gates, and make the evidence commands replayable. No source execution, commit, deletion, remote action,
or new vote is authorized by this review; the required work is limited to revising the proposal for re-review.

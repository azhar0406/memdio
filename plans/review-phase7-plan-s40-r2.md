# Review r2 — Phase 7 discovery proposal (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Proposal reviewed:** `plans/phase7-plan-s40.md` rev 2  
**Prior review:** `plans/review-phase7-plan-s40.md`

Read-only re-review except for this file. Rev 2 substantively closes every r1 execution/design finding: the true
C7 review state and two required corrections are now represented, D-003/vote A and U8 are distinguished, P7-2 has
an ownership disposition and testable corpus/rc semantics, P7-4/P7-5 have scoped acceptance, and U1–U10 are
preserved. Two narrow factual/evidence defects remain in the proposal text. No execution redesign or new vote is
needed.

## 1. Exact revision and r1 correction matrix

At **19:44:28Z**, the reviewed file was:

```text
SHA-256 6e57203bf29cf99b50136db43b8e92d141ecb7cc57eb7537db142c15538198b7
size=9828 bytes; mtime=2026-12-20 19:39:25.809579004 +0000
wc -l=71; git status=?? plans/phase7-plan-s40.md
```

The physical line count is 71, safely below the 120-line limit (long table rows account for the differing visual
count). The same hash remained present through the fresh checks at 19:45:34Z.

| R1 requirement | R2 result | Independent assessment |
|---|---|---|
| True C7 review status / P7-1 | **CLOSED** | §2 correctly cites `review-phase6-c7-latest-status-s27.md`, CHANGES_REQUESTED, the invented C1–C6 dependency, and superseded parity evidence; a fix5 successor plus independent review is planned, with C7 execution still gated. |
| D-003/vote A and local commits / P7-4 | **CLOSED** | §1.1 delimits Phase 7 chunk authority; §1.3 allows local unpushed commits while requiring U8-shaped scope approval; P7-4 stays blocked and push stays U1. Owned paths and four excluded phase5 files are exact. |
| P7-2 ownership, corpus, rc, census | **CLOSED** | Explicitly independent Phase 7 preparatory tooling, not C7 execution; handoff note required; exact README/docs/NEEDS_USER corpus; rc 0/1/2 defined; census and strict-link guards stated. |
| P7-4/P7-5 acceptance | **CLOSED** | P7-4 uses path-scoped clean status and byte-identical excluded phase5 status. P7-5 requires every same-minute `??` entry to be classified and deletion candidates to exclude active owners. |
| Full user gates / no unsafe actions | **CLOSED** | U1–U10 are all listed; U6/U7 data-handling caution is present; U8 scope and U9 deletion remain blocked; protected Agent37 and all release/remote actions remain prohibited. |

P7-2's planned census expression is coherent: independent `find README.md docs -name '*.md' | wc -l` returned
**11**, so the stated `+ 1 (NEEDS_USER.md)` yields a 12-file expected corpus. P7-4's master-index diff still measures
9 additions/9 deletions in 9 hunks. The four named phase5 files remain the only modified phase5 paths.

## 2. Required correction 1 — retain the roadmap's open user decisions

Proposal §4 line 52 says:

> “Complete user-only list: U1–U10 (§1.2) — nothing else is outstanding for Phase 7”

That contradicts the same proposal's §2 excluded-work row, which correctly defers roadmap renumbering pending user
answers to `phase-plan.md` open questions 1–4. Independent `sed -n '190,196p' plans/phase-plan.md` confirms an
**“Open questions for the user”** section with four unresolved questions: phase ordering/numbering, Phase 1 versus
Phase 0, Python CI pull-forward, and wheel-matrix scope.

**Required text fix:** describe U1–U10 as the complete *numbered authorization list*, while separately retaining
roadmap open questions 1–4 as user decisions, exactly as §2 already does. For example: “U1–U10 are the complete
numbered authorization list; roadmap open questions 1–4 separately remain user decisions.” Do not delete or expand
either list and do not execute the deferred roadmap work.

## 3. Required correction 2 — make the evidence table literally replayable and truthful

### 3a. Remove residual meta-notation

R1 required actual runnable commands. Rev 2 improves the paths and ranges, but evidence rows 61–63 still contain
revision-arrow notation and ellipses rather than only executable commands:

- `git log --oneline -3 → git log --oneline -3`
- `git status --porcelain → git status --porcelain | awk …`
- `sed … → sed … … + sed …`

Unicode `→` and `…` are not shell syntax, and duplicated before/after commands are not an evidence record.
Replace these cells with only the exact commands actually run, with full paths/ranges and their UTC and rc/result.
The other rows already demonstrate the desired style; no new investigative command is necessary.

### 3b. Correct the untracked-count explanation

Row 62's parenthetical “before this rev's file existed is not possible” is garbled and attributes the count change
incorrectly. The measured chronology is:

```text
19:30Z r1 reviewer:       23 ?? + 7  M
19:33:34Z r1 review file created (new untracked file)
19:37:36Z developer rev2: 24 ?? + 7  M
19:45Z r2 reviewer:       24 ?? + 7  M (before creating this r2 review)
```

Rev 2 modified the already-untracked proposal in place and did not change the untracked count. The increment from
23 to 24 is explained by the r1 review artifact, not by the rev2 proposal. Record that chronology plainly. This r2
review will itself add one later untracked review file and is not a developer scope violation.

These are proposal-only wording/evidence corrections. The chunk boundaries and execution permissions need no change.

## 4. Repository state, safety, and proposal-only scope PASS

Independent probes at **19:45Z** confirmed:

- HEAD and `origin/phase6-archive` remain `8b052b28375a1addfd6e1c9c9285cd720d6ca7d4`.
- Current pre-review-output status is **7 ` M` + 24 `??`**, with four modified phase5 files.
- Neither the planned fix5/review, drift script/report, nor scratch inventory exists; no Phase 7 execution started.
- A filesystem inventory newer than the r1 review under `plans`, `docs`, `scripts`, `memdio-rs`, and
  `phase5-results` found only `plans/phase7-plan-s40.md` (mtime 19:39:25Z). Root orchestration-ledger updates are
  not attributed to this developer revision.
- Fresh `python3 scripts/check_relative_links.py --root . --strict` at **19:45:34Z** returned rc **0**, scanned
  7,624 Markdown files, and reported `OK=556 WARN=0 FAIL=0`.
- `git diff --check` returned rc **0** at 19:44:28Z and 19:45:34Z.

No push, merge, tag, release, publish, deletion, secret access, protected-Agent37 action, or remote operation is
authorized by the proposal or this review. P7-4 remains U8-scope blocked and P7-5 deletion remains U9 blocked.

## 5. Independent r2 evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| proposal SHA/stat/line count | 19:44:28Z | 0 | `6e57203b…`, 9,828 B, 71 lines, mtime 19:39:25Z |
| r1 correction matrix versus primary files | 19:44–19:45Z | 0 | all five design findings closed |
| strict link gate | 19:45:34Z | 0 | 7,624 files; OK=556 WARN=0 FAIL=0 |
| HEAD/origin comparison | 19:45Z | 0 | both `8b052b2` |
| status and phase5 census | 19:45Z | 0 | 7 ` M`, 24 `??`; four phase5 modifications |
| master-index numstat/hunks | 19:45Z | 0 | 9+/9−, 9 hunks |
| P7-2 corpus count expression | 19:45Z | 0 | find count 11 + NEEDS_USER = 12 |
| Phase 7 execution artifact existence | 19:45Z | 1 each (absent) | no fix5/review/tool/report/inventory created |
| post-r1 scoped-file inventory | 19:45Z | 0 | only the revised proposal |
| roadmap open questions | 19:45Z | 0 | four user questions still present |
| `git diff --check` | 19:44:28Z, 19:45:34Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED**, narrowly. All r1 execution/design issues are resolved, but approval requires two truthful
report fixes: retain roadmap open questions 1–4 alongside the complete U1–U10 authorization list, and make the
evidence table literal/replayable while correcting the 23-to-24 untracked-count explanation. No chunk should be
dispatched until those text corrections are reviewed; no new vote, implementation work, or user-only action is
required to prepare the revision.

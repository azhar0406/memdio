# Phase 6 C3 execution plan — FIX (s27)

**Task:** revise `plans/phase6-c3-execution-plan-draft-s24.md` (230 L, 15,049 B) to resolve the four
CHANGES_REQUESTED items in `plans/review-phase6-c3-execution-plan-draft-s24.md` (21 L, 4,080 B,
`**Verdict: CHANGES_REQUESTED**` at `:3`).

**Mode:** planning only. Read-only verification against the live tree; this file is the only write.
**No** file was moved, renamed, deleted or edited; **no** `git mv`, stage, commit or other Git
mutation was performed; no build, test or benchmark was run. C3 is **not** executed and remains
**BLOCKED**.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · `git status --porcelain` = 4,893 entries
(6 `M`, 4,887 `??`) — a shared, actively writing worktree. The census below changed **during this
audit** (§0.2), which is itself a live instance of the drift the plan must survive.

**Inputs and hashes (this capture):**

| File | Lines / bytes | Role |
|---|---|---|
| `plans/phase6-c3-execution-plan-draft-s24.md` | 230 / 15,049 | draft being fixed |
| `plans/review-phase6-c3-execution-plan-draft-s24.md` | 21 / 4,080 | CHANGES_REQUESTED (4 RCs) |
| `plans/phase6-c3-prep-fix-s24.md` | 587 / 47,226 | **approved prep** (governing) |
| `plans/review-phase6-c3-prep-fix-s24.md` | 59 / 4,307 | **APPROVED** review of the prep |
| `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` | 425 / 27,550 | unapproved recheck proposal (evidence only) |
| `plans/phase6-execution-plan.md` | 276 / 22,875 | Phase 6 execution plan (conflicting gate wording) |
| `scripts/check_relative_links.py` | — | the only sanctioned link parser |

## 0. Live-verified facts this fix relies on

### 0.1 The nine historical leads and the archive

- All nine names in the draft's §2.2 table exist as regular files under `plans/`
  (`test -e plans/<name>` = yes for all nine).
- `plans/archive/` contains exactly **one** entry, `CONSOLIDATION-SUMMARY.md`; none of the nine
  basenames collides with an archive entry.
- `plans/README.md` **does not exist** (C1/C3 README overlap is still recorded, not materialized).
- These are inventory leads only; nothing here is approved.

### 0.2 Fresh census — the historical counts are now ~7.6× stale

Read-only counts at this capture:

```
find plans -maxdepth 1 -type f -name '*.md' | wc -l   -> 5,771 then 5,772 minutes later
git ls-files -- plans        (NF==2, *.md)            -> 901 tracked
git ls-files --others --exclude-standard -- plans     -> 4,871 untracked top-level *.md
git ls-files --others --ignored --exclude-standard    -> 0 ignored
ls -1 plans | wc -l                                   -> 5,779 entries
```

Compare fix3's time-bound 09:55:21Z capture at HEAD `6a8e587`: 756 Markdown regular files,
744/748 scopes, 132 pairs, 186/158 orphans, 0 collisions
(`work-p6-c3-prep-final-recheck-fix3-s24.md:13-20,60-98,129-135`). The live top-level count is
**~5,772**, of which **~4,871 are untracked**, and it grew by one file while this audit ran. Two
consequences the draft did not carry:

1. "Full current inventory and per-file classification" is now a **~5.7k-row** obligation, not a
   ~750-row one; the artifact design must state how the inventory is generated and reviewed at that
   scale, or the gate is not executable.
2. Any numeric count stated in a plan is worthless without its timestamp, HEAD and path-set hash;
   the earlier "756" figures must be labelled historical (as fix3 itself does).

Also live: `plans/phase6-c3-execution-checklist-s24.md` (182 L, 8,573 B) records a regenerated
**375-entry** `git mv` list (`:39-41`: "`wc -l` reports **375** lines — one entry per file") and
embeds example `git mv` commands (`:72-74`) — the actionable generated list the review warns
about (`review-…-execution-plan-draft-s24.md:18`: "the old checklist does contain an actionable
375-line generated list, which must not confer authority").

### 0.3 The checker's normalization boundary

`scripts/check_relative_links.py` stores only a **normalized** target: `Finding` is defined at
`:51`, `scan_file` at `:143`, and each finding is built as
`Finding(..., target=normalize(target_only(...)), kind="image"|"link"|"definition")` at `:150-151`,
`:155-156`, `:161-162`. The raw link spelling is **not** retained on the `Finding`. `check_root`
begins at `:181`. Therefore a before/after inventory cannot recover raw text from the checker output
alone — a fact the draft's Gate C ignored (review RC2, `:9`).

### 0.4 The authority conflict, restated from live text

- Approved prep: the artifact must be durable and versioned, contain the **full** current inventory
  and per-file classifications including the 203 historical rows and every later addition, and the
  reviewer/supervisor must approve the **exact artifact revision**, capturing hash/revision, census
  timestamp, reviewer and approval date (`plans/phase6-c3-prep-fix-s24.md:477-480`).
- Approved prep review: a **checked-in, versioned, hash/revision-signed** candidate artifact is
  required before C3 executes; exact-artifact sign-off with owner/rationale before moves
  (`plans/review-phase6-c3-prep-fix-s24.md:8-11,31-33`).
- Approved prep: strict exit 2 means broken links and/or strict warnings remain; **absolute strict
  acceptance remains blocked** until every failure is classified and the Phase 6 acceptance criterion
  is settled (`plans/phase6-c3-prep-fix-s24.md:500-504`).
- Phase 6 execution plan: C4/C3 verification says `python3 scripts/check_relative_links.py` →
  `missing=0` — the **non-strict** checker (`plans/phase6-execution-plan.md:136`).
- The `FAIL=0/WARN=0` strict formulation is the **later, unapproved** fix3 proposal
  (`work-p6-c3-prep-final-recheck-fix3-s24.md:17-28`), not governing text.
- fix3 itself keeps the block: "C3 remains **NOT READY / BLOCKED**" and "0 approved archive
  candidates and every held path remain held" (`:374`, `:361`).

## 1. RC1 — full-inventory, checked-in approval requirement

**Defect in the draft** (`phase6-c3-execution-plan-draft-s24.md:22-29,79-95,156-168`): it asks for a
"signed durable candidate artifact" with "immutable identity (hash/revision)" but never requires (a)
the **full** inventory + per-file classification, or (b) that the artifact be **checked in** at an
approved revision. "Proposed paths" plus a scratch-file hash permit a partial candidate-only artifact
and an unversioned file.

**Replacement text (for draft §1 item 2 and §2.3, and Gate A):**

> The approval artifact is a single document under version control in the repository at a path
> approved with it. It must contain:
> 1. the **complete** inventory of the execution scope at a stated capture (timestamp, root, branch,
>    HEAD, worktree status, and the sorted path-set SHA-256), including every historical row carried
>    from the approved prep (`plans/phase6-c3-prep-fix-s24.md:477-480`) and every later addition;
> 2. a per-file classification — exactly one of `KEEP LIVE`, `ARCHIVE CANDIDATE`,
>    `DEFER/USER-GATED` — with owner, rationale, source/destination, paired artifact, inbound and
>    outbound references, control/C7/other-phase holds, and content hash;
> 3. an explicit **exact-revision approval**: reviewer/supervisor names, approval date, and the
>    artifact's content hash plus the Git commit that contains it. A candidate-only subset, an
>    uncommitted working copy, or a hash of a file outside the repository does not satisfy this.
>
> The Git commit that checks the artifact in is itself a Git mutation and requires **separate,
> explicit authorization** under D-003 (`decisions.md:26-30`: while E is held, "No source-code
> changes, no remote access, no benchmarks, no commits"); approval of the document's content does
> not authorize the
> commit, and neither authorizes any move. Any change to the artifact bytes, to the census path set,
> or to the classification of any row voids the approval and requires re-review of the new exact
> revision. Individual holds and per-leaf move-list sign-off are retained unchanged.

Retained from the draft: the individual `HOLD / NOT APPROVED` default, the "no authorization by
precedent" rule (age/name/old-filter/link-audit/absence of inbound links), and §2.2's
historical-leads-only status.

## 2. RC2 — reproducible, occurrence-aware comparison

**Defect** (draft `:181-192,204-216`): it requests "an occurrence-aware full inventory" but omits the
prep's mapping rule and the matching identity, and implies raw and normalized targets are both
recoverable from `Finding`.

**Replacement text (Gates C and E):**

> **Mapping.** After a move, rewrite only the paths that were actually approved and executed:
> `plans/<name>` → `plans/archive/<name>`, one mapping per signed artifact row. No other path may be
> remapped, and no unmapped path may be silently dropped.
>
> **Identity.** Each record is keyed by `(mapped source path, occurrence index within the source,
> kind, target)` where kind ∈ {link, image, definition}. Duplicate occurrences of the same target in
> the same file are distinct records keyed by occurrence order; a set-based comparison is invalid.
>
> **Targets.** `Finding.target` is already normalized by the checker
> (`scripts/check_relative_links.py:150,155,161`); the raw source spelling is not stored. Before
> capture, either (a) record the raw link text from the same file/line/kind in a separate field of
> the inventory harness, or (b) extend the checker under a **separately reviewed** change. The plan
> must not claim raw and normalized targets are both derivable from `Finding`.
>
> **Classification.** Every before record gets exactly one after state: `unchanged`, `repaired`,
> `introduced`, `changed` (target or resolution changed while still resolving), or `explicitly
> disposed` with the disposition and its authority. Records whose source file was not moved are
> compared without remapping.
>
> **Scoped targeted checks and their limits.** For each proposed source, additionally grep the
> Markdown corpus for the source's relative path forms and list referencing files with line numbers.
> Limits to state in the evidence: the checker blanks fenced/inline code before scanning
> (`scripts/check_relative_links.py:114-120`) and `normalize` removes the `#fragment` and `?query`
> before resolution (`:103-107`), so anchor-only breakage is invisible to it; non-Markdown
> consumers, generated artifacts, external documents and runtime string references are not
> covered; the targeted grep is a cross-check, not a complete audit. Aggregate counts are never proof (`plans/phase6-c3-prep-fix-s24.md:520-525`).

## 3. RC3 — governing authority and gate status

**Defect** (draft `:8-12,209-213`): it names the unapproved fix3 as "Governing source" and states
`FAIL=0/WARN=0` as if it were the acceptance rule.

**Replacement text (header and Gate E):**

> **Governing sources:** the **approved** prep `plans/phase6-c3-prep-fix-s24.md` and its **APPROVED**
> review `plans/review-phase6-c3-prep-fix-s24.md` govern C3. `plans/work-p6-c3-prep-final-recheck-fix3-s24.md`
> is an **unapproved recheck proposal**: it supplies census method and evidence, not authority. No
> decision in `decisions.md` changes the approved prep (`grep -n C3 decisions.md` returns only
> hex-hash substrings at this capture); absent such a recorded decision, the prep and its review
> control.
>
> **Gate status:** the approved prep keeps absolute strict acceptance **blocked** until every failure
> is classified and the Phase 6 acceptance criterion is settled
> (`plans/phase6-c3-prep-fix-s24.md:500-504`). The Phase 6 execution plan's own C3/C4 verification
> command is the **non-strict** checker with `missing=0` (`plans/phase6-execution-plan.md:136`); the
> stricter `FAIL=0/WARN=0` wording comes from the later fix3 proposal
> (`work-p6-c3-prep-final-recheck-fix3-s24.md:17-28`). These disagree. **Surface the conflict
> explicitly and require a recorded authorized resolution** — either an acceptance-owner decision
> adopting a strict criterion (with its scope and effective revision), or a named waiver with scope
> and expiry. Until then C3 records both readings and claims neither.
>
> **No-regression check (always required):** the post-move run must show zero newly introduced
> failures and no unexplained changed resolutions relative to the pre-move baseline, with
> introduced/repaired/unchanged/changed reported per record. A fresh red run, or `delta = 0`, is not
> acceptance. The conservative block stays in force.

## 4. RC4 — census provenance and run scope

**Defect** (draft `:114-120,158-161`): it calls the fix3 census "recursive" without the filter
distinction, and does not warn that the script hardcodes the root.

**Replacement text (§3 and Gate A):**

> The fix3 census runs `git ls-files` **recursively** for index membership
> (`tracked`/`untracked`/`ignored` over `plans`, `:207-214`) but deliberately keeps only paths with
> **no slash** after `plans/` (`:215-218`, docstring "Return top-level plans/<name> paths only"),
> i.e. Git membership is recursive while the classified scope is immediate children of `plans/`.
> A future census must reproduce both properties and record the scope predicate it applied.
>
> The fix3 script hardcodes `root = Path('/home/node/work/memdio')`
> (`work-p6-c3-prep-final-recheck-fix3-s24.md:181`). Before relying on any output, an operator must
> verify the actual repository identity — `git rev-parse --show-toplevel` equals that path, the
> recorded HEAD/branch/worktree is the intended one, and no other worktree of the same repository is
> being measured — **or** use a reviewed root-parameterized version of the script. Unverified output
> is a lead, not evidence.

Live corroboration: at this capture `git rev-parse HEAD` = `e1b9066…`, while fix3 records
`6a8e587…`; a script bound to the wrong worktree would silently measure the wrong tree.

## 5. Retained from the draft (verified correct by the review)

The review reproduced and accepted these; the fix does not weaken them:

- control-file replacement + approved-and-executed reference-plan prerequisites before
  reclassification (draft §4);
- collision stop with **no filename workaround**;
- C7 hold and the C7 dependency on `release-cut-workflow.md`;
- D-003 hold: plan/review only, no source changes, remote access, benchmark, commit or execution;
- no content edits (link rewrites, typo repairs, renames, deletions) inside a move;
- individual sign-off and separate content-edit authorization;
- the nine-name table as **leads only**, and the archive-collision recheck before any move;
- "not executed" ≠ "passed"; C5 finalizes only from the executed move log;
- no inferred global guarantees; report only what was checked.

## 6. Change log (RC → location in this fix)

| RC | Review location | Draft location fixed | Fix section |
|---|---|---|---|
| RC1 full inventory + checked-in exact revision + separate Git-mutation authorization | `review-…:7` | `draft:22-29,79-95,156-168` | §1 |
| RC2 mapping + occurrence identity + normalized-vs-raw + scoped checks | `review-…:9` | `draft:181-192,204-216` | §2 |
| RC3 governing source + strict/non-strict conflict + recorded resolution | `review-…:11` | `draft:8-12,209-213` | §3 |
| RC4 recursive-index vs top-level-scope + hardcoded root | `review-…:13` | `draft:114-120,158-161` | §4 |

## 7. Disposition

**C3 remains NOT READY / BLOCKED.** No archive candidate is approved, no artifact exists, no
manifest revision is signed, no move is authorized and no Git mutation is authorized. This fix
changes only the plan text's accuracy and executability; it does not execute C3, move files, edit
docs/source, or alter any review status.

*Read-only verification; the only write is this file.*
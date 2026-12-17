# Phase 6 C3 Execution Plan — Draft (s24)

**Status: DRAFT / NOT AUTHORIZED FOR EXECUTION.** This is a planning artifact only. It records
what a future authorized C3 execution would need to establish; it does not select or approve files
for archiving. **No moves, renames, deletions, link edits, or Git operations were performed** while
drafting this plan.

**Governing source:** `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` (latest fix3; supersedes
conflicting fix2/recheck execution language), with the approved prep/review and current census
script read as inputs. Fix3 says C3 remains **NOT READY / BLOCKED**, with **0 approved archive
candidates**. The census script is diagnostic only; neither its old-filter result nor any earlier
move list grants authority.

## 1. Purpose and execution boundary

C3's eventual scope is a set of individually authorized, **flat leaf moves** from
`plans/<filename>` to `plans/archive/<filename>`, preserving each filename. It is not permission
to archive all files outside `LIVE_SET`, follow an old filter, apply a glob-generated list, or make
content edits. This draft defines the prerequisites and verification sequence; it is not a signed
move artifact and must not be passed to a command as an executable list.

The current status is blocked until all of the following exist and are reviewed:

1. a complete, fresh, per-file disposition of the proposed paths;
2. a signed durable candidate artifact with immutable identity (hash/revision) and explicit owner,
   rationale, reviewer sign-off, and source/destination for each leaf;
3. a fresh collision recheck against exactly that signed list;
4. the control-file and reference-plan prerequisites in §4; and
5. explicit later execution authorization consistent with D-003 and the governing plan.

Any missing/unclear disposition means **HOLD / NOT APPROVED**. A path's age, name, presence in
an earlier checklist, non-membership in `LIVE_SET`, old-filter classification, link-audit entry,
or current lack of inbound references is not approval.

## 2. Archive candidate source and known historical observations

### 2.1 Do not use census output as a move list

The fix3 census defines top-level regular Markdown files (not Markdown-named directories),
tracked/untracked/ignored states, exact pairing, a literal 12-file `LIVE_SET`, and a separate
legacy old-filter scope. It reports the 2026-12-17T09:55:21Z capture at HEAD `6a8e587` as
756 Markdown files, 744 in the live-exclusion scope and 748 in the old-filter scope, with 132
exact review/work pairs, 186 orphan reviews, 158 orphan works, and zero archive name collisions.
Those are **capture-time census counts**, not current counts and not per-file dispositions. Fix3
explicitly says all files still require individual classification and **zero archive candidates
are approved**.

The old `plans/phase6-c3-execution-checklist-s24.md` describes a 375-line move list and gives
actionable `git mv` examples. It predates the fix3 withdrawal. Do not execute or regenerate that
list as authority. Likewise, `all_md - LIVE_SET` and the legacy old-filter result are counting
scopes only.

### 2.2 Historical nine-file link-audit set — inventory leads only

The superseded `plans/work-p6-c3-prep-final-recheck-s24.md:82–101` labels the following nine
names “should be moved” and records 57 resolving `../` links across them (observed 2026-12-16).
Fix3 explicitly reclassifies this as a **historical link-audit observation, not an approved move
list** (`plans/work-p6-c3-prep-final-recheck-fix3-s24.md:332–334,345,355–361`). Preserve the names
only as leads for per-file review; no item below is approved by this draft:

| Historical name | Current source exists? | Archive basename collision at draft check? | Required treatment |
|---|---:|---:|---|
| `e6-acceptance-checklist.md` | yes | no | re-review purpose, references, owner, disposition |
| `e6-verify-completion.md` | yes | no | re-review purpose, references, owner, disposition |
| `phase3-abi3-decision.md` | yes | no | re-review purpose, references, owner, disposition |
| `phase3-linux-targets.md` | yes | no | re-review purpose, references, owner, disposition |
| `phase3-wheel-matrix.md` | yes | no | re-review purpose, references, owner, disposition |
| `phase4-orchestration-spec.md` | yes | no | re-review purpose, references, owner, disposition |
| `phase4-runbook-mac.md` | yes | no | re-review purpose, references, owner, disposition |
| `release-cut-workflow.md` | yes | no | sibling C7 input; do not presume archival; obtain C7/owner review |
| `review-phase3-ci-matrix-analysis-20261212.md` | yes | no | review/work pairing and inbound links require review |

The source-existence and archive-collision observations above are a fresh read-only check while
drafting: all nine source files existed under `plans/`, and `plans/archive/` contained only
`CONSOLIDATION-SUMMARY.md`, so none of the nine basenames currently collided. These observations
do not create candidacy or authorization and must be refreshed immediately before any future move.
The 57-link figure is historical and must be revalidated, not assumed current.

### 2.3 Candidate creation rule

A future candidate set must be generated from a fresh census only as an **inventory**, then
manually dispositioned path-by-path. For every proposed leaf, the approval artifact must record:

- exact source path and exact destination path;
- current existence, file type, tracked/untracked/ignored state, and content hash;
- purpose/status and documented owner;
- every inbound and outbound reference, including links and paired review/work artifacts;
- disposition exactly one of `KEEP LIVE`, `ARCHIVE CANDIDATE`, or `DEFER/USER-GATED`;
- rationale and named owner/reviewer sign-off; and
- whether C7 or another phase owner has a dependency/hold.

Only a separately reviewed and explicitly signed artifact may turn an individually reviewed
`ARCHIVE CANDIDATE` into a proposed execution path. This draft does not designate any files as
such. `plans/phase6-c2-rulings-brief.md`, current Phase 6 control/preparation documents, and any
other control file are not candidates unless the special control prerequisites below are met.

## 3. Pairing and inventory rules

Use the fix3 exact pairing rule, not substring matching:

- For `review-<stem>.md`, its exact partner is `work-<stem>.md`.
- For `work-<stem>.md`, its exact partner is `review-<stem>.md`.
- `<stem>` is byte-exact, case-sensitive text between the prefix and `.md`; no trimming,
  lowercasing, fuzzy containment, or suffix normalization.
- Pairing is scoped to the same inventory set. An exact partner in a different excluded scope is
  not silently counted as a pair for the current set.

The recheck baseline had 132 exact pairs, not the earlier substring heuristic's 148. A pairing is
an inventory relation only: moving one member requires explicit handling of its partner and of
every inbound/outbound reference. Do not automatically move both, leave one behind, or infer
archive status from whether a partner exists. If a pair's dispositions differ, record the reason
and have the reviewer resolve whether the surviving live reference remains correct.

The recheck census was recursive for Git index membership but its relevant C3 file scope is
immediate children of `plans/`; it distinguishes tracked, untracked and ignored, does not treat
all non-tracked files as untracked, excludes symlinks from regular Markdown files, and fails on
Git command errors rather than silently reporting false classifications. A future fresh census
must use these definitions and include exact path-set hashes. The approved 08:17:40Z baseline at
HEAD `64fae9b` recorded counts/samples but no full path set, so the comparison to current state is
net drift only—not proof of which individual files were added or removed.

## 4. Protected control files and preconditions

Fix3 requires control files to remain live at their present paths unless both prerequisites are
completed **before** reclassification:

1. a reviewed replacement has been authored; and
2. a formal reference-update plan has been approved and executed before any control is
   reclassified.

The named control group includes `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`,
`phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md`, and the current Phase 6
execution/ops/dry-run/readiness/C3–C6 preparation records. No control file in this group is
authorized for movement by this plan. Protect other plan/index/decision/README files unless their
owner and governing review explicitly classify them.

Additional protection constraints:

- **D-003 hold:** workers plan and review only while E is held. No source-code change, remote
  access, benchmark, commit, or execution action is authorized by this plan.
- **No content changes:** link rewrites, inbound-reference updates, typo repairs, renames,
  deletions, or directory restructuring are outside the leaf-move-only scope and require separate
  documented scope/ownership approval. Do not bundle them into a move.
- **No filename workaround:** if a destination collision exists at approval or execution time,
  stop. Do not rename the file to get around it.
- **No inferred global guarantees:** report only the state actually checked; do not claim that
  other owners made no edits or that no other move occurred outside this task.
- **No authorization by precedent:** do not cite the superseded old recheck, the 375-line
  checklist, its old-filter output, or this draft as a signed move list.

## 5. Conditional future execution sequence

This sequence is a gated checklist for a later separately authorized execution task. **Do not run
these actions now.** Every gate must pass in order; failure returns the task to review/hold.

### Gate A — Fresh baseline and signed scope

- [ ] Confirm current root, branch, HEAD, working-tree status and actual UTC; record a new census
      using fix3's regular-file and Git-state definitions.
- [ ] Compare current path sets to any retained baseline path sets if available; otherwise label
      numeric differences net-drift-only. Re-run exact partner counts and archive collision checks.
- [ ] Produce an explicit per-file disposition artifact. It must include owner, rationale,
      review/signature, hashes, source/destination, pairing and reference inventory. Resolve all
      held, control, and cross-phase files. No implicit glob expansion.
- [ ] Obtain independent review of the complete candidate artifact. Record immutable identity
      (content hash or immutable revision), approval scope and explicit execution authorization.
- [ ] If any exact candidate or approval changes, regenerate and re-review the signed artifact;
      stale approval must not be applied to changed bytes or a changed path set.

### Gate B — Collision and destination protection

- [ ] Immediately before execution, check each signed `plans/<name>` source exists and is the
      expected regular file with the approved hash.
- [ ] Check each `plans/archive/<name>` destination does not exist and is not a symlink or other
      occupied entry. Check names against all archive entries, not only regular Markdown files.
- [ ] Compare the fresh collision result with the signed artifact exactly. Any missing source,
      unexpected source hash/type, destination collision, additional candidate, or changed
      approval means **STOP**; no partial execution and no filename alteration.
- [ ] Verify the control prerequisites and all owner/reference approvals are still valid.

### Gate C — Reference-integrity baselines before the first move

- [ ] Capture the actual repository link check immediately before movement, with the same root,
      tool version and strict semantics; preserve stdout, exit code and JSON under a unique durable
      path outside the tree being moved:
      `python3 scripts/check_relative_links.py --root . --strict --json <unique-run>/before.json`.
- [ ] Save occurrence-aware full inventory from the checker's actual `check_root`/`Finding`
      results for every scanned relative link, image and reference definition. Record source path,
      line, kind, raw/normalized target, resolved path and status.
- [ ] Record targeted inbound-reference checks for every proposed moved source. Do not rely on
      aggregate counts or a custom regex as a complete link audit. Historical `FAIL=86`, the
      57-link observation and earlier checker counts are not current baselines.

### Gate D — Execute only the exact signed leaf list

- [ ] Use a separately approved, immutable move artifact with one explicit mapping per path:
      `plans/<name>` → `plans/archive/<name>`. Preserve the filename and use a non-overwriting
      operation that stops on the first unexpected state.
- [ ] Do not include globs, inferred partners, old-filter output, edits, deletes, or paths absent
      from the signed artifact. Record each operation and its actual result in an execution log.
- [ ] If any operation fails or a collision/state change is observed, stop immediately; preserve
      the partial-state record and return for review rather than improvising rollback or renaming.

### Gate E — Verify exact moves and references

- [ ] Compare the executed move log to the signed artifact path-for-path and hash-for-hash;
      confirm every approved source is absent from its old location and present at its exact
      destination with matching bytes, and no unapproved path changed.
- [ ] Re-run the strict checker and occurrence-aware inventory with the same root, tool version
      and normalization; preserve stdout, exit code, JSON and per-link diff.
- [ ] Require zero newly introduced failures and no unexplained changed resolutions; report
      introduced/repaired/unchanged references explicitly. The absolute strict gate remains blocked
      until `FAIL=0` and `WARN=0` or governing acceptance criteria explicitly authorize otherwise.
- [ ] Verify targeted inbound links and protected-control references point to the intended
      locations. Do not perform unapproved repairs; any link/content correction returns for
      separate approval.
- [ ] Reconcile archived path existence and the exact execution log against the signed artifact.
      C5 may finalize only after reconciliation. “Not executed” is not “passed,” and this draft
      does not mark any gate complete.

## 6. Current disposition and read-only boundary

**C3 remains NOT READY / BLOCKED.** No file has a disposition or sign-off in this draft; the
historical nine names are inventory leads only; there is no approved archive candidate set and no
execution authorization. The current census and source/destination observations are time-bounded
and must be refreshed before any future gate. This document is an unsigned planning checklist, not
an executable move manifest.

**Read-only:** only this draft was written. No file was moved, renamed, deleted, edited, staged,
committed, or tested. No `git mv` or benchmark was run.

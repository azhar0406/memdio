# Review: C7 gate 3 ops-docs/release findings — s49-G3-R

## Verdict: CHANGES_REQUESTED

The central version conclusion and the draft-only U2–U5 command texts are sound,
but the note contains stale gate state, a false command/exit-code record, an
inaccurate fast-forward rollback suggestion, and several ops-doc citation/scope
errors. Correct the five items below before approval.

Review UTC: 2026-12-21T10:30:52Z–10:34:01Z. HEAD:
`bb87c551153ff37b50249bf4b5ac05c26f1e8973` (`bb87c55`), branch `phase6-archive`.
The reviewer created only this review file; no commit, push, tag, merge,
deletion, release/PyPI action, or U-item was performed.

## Required changes

### RC1 — Replace the stale P11/gate-4 status (note lines 63–66)

The note says “P11 erratum pending.” That is false at HEAD `bb87c55`.
`plans/p11-stale-claims-erratum-s46.md` exists, and the r2 table at
`plans/review-c7-g4-p7-p8-p11-siblings-s46.md:107-115` records **P7 CONFIRMED via
addendum, P8 CONFIRMED in dated historical scope, and P11 CONFIRMED via erratum**.
`status.md:4239-4244` independently records the same chronology. Update the open-
decisions paragraph to the r2 state; do not cite only the superseded r1 lines
12/14 as current. This correction does not close gate 5 or any other C7 gate.

### RC2 — Correct the version-search and command-run claims

- Lines 20–23 say the displayed `rg` returns “only” the named dependency/crate
  noise. Reproduction also returns the already-discussed example at
  `plans/phase6-c7-deferred-plan-s24.md:81`, the “next release tag” placeholder
  at `plans/phase6-user-gated-items.md:11`, and additional non-candidate review/
  archive matches. Qualify the statement as excluding the already-cited
  placeholder/example, or accurately summarize all matches. The substantive
  conclusion—no definitive next-version candidate—remains supported.
- Line 105 records `find -maxdepth2 -iname *changelog*` with **rc 0**. Running
  that exact read-only form returned `find: unknown predicate '-maxdepth2'` and
  **rc 1**. The valid command `find . -maxdepth 2 -iname '*changelog*' -print`
  returned **rc 0** and only `plans/work-p5-low-changelog-lines-p-s26.md`.
  Correct the recorded command and exit code; retain the missing-CHANGELOG
  finding.

### RC3 — Fix the U2 rollback and readiness citation/current prerequisites

- Line 43 offers `git merge --abort` as rollback before push. After a successful
  `git merge --ff-only`, there is no merge in progress to abort; a non-ff merge
  is refused by `--ff-only`. Describe restoration to a recorded pre-merge SHA as
  the pre-push rollback instead. Keep it explicitly draft/user-authorized. The
  post-push force-with-lease warning and user-decision boundary must remain.
- Lines 36–37 cite `release-readiness-s42.md` “§7”; the order is actually in
  **§5**, lines 70–77, with the full sequence at line 72. Correct the citation.
  Also state the current prerequisite disposition rather than implying the old
  sequence is still pending: U8 local commits and U1 pushes are recorded at
  `status.md:4219-4250`, and the reviewed branch is now in sync with origin.
  Add the now-stale U8/uncommitted/unpushed wording at `NEEDS_USER.md:14-15`
  to the ops-doc stale-state findings.

### RC4 — Add the install finding and correct the README performance citation

- The release-accuracy list omits installation despite the task and C7 plan.
  Add `README.md:32-39` (currently editable-source installs `pip install -e .`
  and `pip install -e ".[search]"`) and the planned runbook Installation/Setup
  requirement at `plans/phase6-c7-deferred-plan-s24.md:95-102`, especially line
  98. Distinguish source-tree instructions from the release-artifact install
  instructions that must be written/verified; do not invent a package command.
- Lines 70–72 misstate the cited performance disposition. The values are table
  values, not “footnote values,” and `plans/work-p6-c2-q5-final-note-s24.md:26-31`
  recommends Option B, leaves all five rows and the footnote byte-identical,
  and expressly defers Option A median/IQR replacement to separately authorized
  benchmark work. Replace “reviewers required replacing” with that actual state;
  the UNVERIFIED banner at `README.md:20` and value at line 27 still merit
  release review.

### RC5 — Bound the README census and remove an unsupported ownership assertion

- The heading “README variants” at lines 74–77 presents six files but omits live
  variants including `memorybench-provider/README.md`,
  `experiments/atto_benchmark/README.md`, and
  `experiments/ced_audio_tagging/README.md`. Either make the list explicitly
  non-exhaustive/release-scoped with a reason for exclusions, or complete the
  census. Do not imply those six are every variant.
- Line 97 says `docs/releases/<new-phase>/` “will be created by C7 ops-docs
  work.” The cited C7 owned set is the five files under singular
  `docs/release/` (`phase6-c7-deferred-plan-fix5-s40.md:105-115` and
  `phase6-c7-deferred-plan-s24.md:95-120`); no cited C7 requirement assigns that
  plural-path directory. Recast it as a proposed/open docs decision or provide
  an actual governing citation.

## Independently verified acceptable evidence

### Version finding

`pyproject.toml:7` is `version = "0.2.0"`; `memdio-rs/Cargo.toml:3` is
`version = "0.1.0"`. Local `git tag -l` lists only `v0.2.0`, and read-only
`git ls-remote origin 'refs/tags/*'` lists that tag and its peeled target
`b2467acacb42c05c4db637a75cd5ad9ef7b521b9` (rc 0). D-020 at
`decisions.md:508-515` records the published GitHub Release, 12 assets, and
v0.2.0 as the Phase 1 event. The s34 conflict quote at note lines 24–27 is exact,
and the note correctly does **not** choose or recommend a next version.

### U2–U5 drafts and non-execution state

The four primary commands at note lines 40, 47, 51, and 58 match
`plans/phase6-user-gated-items.md:10-13` verbatim. Their relative order is
U2→U3→U4→U5, every item is marked DO NOT RUN, placeholders are retained, and
each has a rollback note. The U3 tag deletion, U4 release deletion/tag-retention
caveat, and U5 immutable-file/yank-or-delete guidance are reasonable drafts.
The release-matrix/build citations (`backlog.md:88`, rust.yml:115,
parity.yml:83) were also verified.

No U2–U5 command was run by this reviewer. Final-state checks are consistent
with the developer's no-execution report: `git status -sb` shows
`phase6-archive...origin/phase6-archive`; `git rev-list --left-right --count
origin/phase6-archive...HEAD` printed `0 0` (rc 0); local and remote `main`
remain `a4712d0bc0cc9008ef469a3d97b9d5e82de6e5d7`; the only local/remote tag
is the pre-existing v0.2.0; and `git log -1 --oneline` is the pre-existing
`bb87c55` ruling commit. Read-only `git ls-remote` for main, phase6-archive,
and tags returned rc 0. No new commit/tag/merge or contradictory release state
was found. No network-mutating or PyPI command was used for this check.

### Other ops-doc findings and scope

Verified as stated: README has no v0.2.0/release-notes match (rg rc 1);
`docs/README.md:11-12` describes `docs/releases/`; that directory contains only
`phase0`; `ls docs/release` returned rc 2; the five C7-owned files are absent;
`NEEDS_USER.md:4,9` has the stale `8b052b2` pin and line 25 the superseded U6
scrub item; `status.md:10,409` contains the two same-release formulations; and
P7's old v0.2.0 proposal is bounded by its addendum. The valid depth-two find
supports the missing-CHANGELOG statement.

Initial `git status --short` showed only pre-existing `memdio-issues.md` and
`status.md` modifications, established s45/s34/s27/tmp artifacts, and the new
s49 note. No existing tracked file was changed by the developer.
`git diff --check HEAD` returned **rc 0** before and after this review. Final
status added only `plans/review-c7-gate3-ops-docs-release-s49.md` to the initial
state; the pre-existing tracked edits and untracked artifacts were untouched.

## r2 addendum — Verdict: APPROVED

The r1 CHANGES_REQUESTED verdict and all five required changes above are
preserved as history. RC1–RC5 are resolved; no further change is required.

Re-review UTC: 2026-12-21T10:42:25Z–10:43:00Z. HEAD remained
`bb87c551153ff37b50249bf4b5ac05c26f1e8973`. The revised developer note is
**133 lines/10619 B**, mtime 10:39:19.598153628Z (within the 200-line limit).
Only this review file was appended by the reviewer; no U-command, commit, push,
tag, merge, deletion, or other repository edit was performed.

### RC1 — resolved

Note lines 70–76 now cite the actual r2 sibling-review table at lines 107–115
and `status.md:4239-4244`: P7 CONFIRMED via addendum, P8 CONFIRMED in dated
historical scope, and P11 CONFIRMED via erratum. The old r1 lines are expressly
historical, and gate 5 remains UNMET with the conjunctive rule intact. The r2
table and status chronology were independently re-read and match.

### RC2 — resolved

- Note lines 20–26 now exclude the already-cited placeholder/example and group
  remaining matches as dependency/crate/non-candidate material. Re-running the
  displayed search (excluding the note itself to avoid self-matches) found 13
  matches and no definitive next-version candidate. The revised summary is
  accurate and still makes no version recommendation.
- Note lines 103–105 and 132 now record the valid command
  `find . -maxdepth 2 -iname '*changelog*' -print`. Independent execution
  returned **rc 0** and exactly `plans/work-p5-low-changelog-lines-p-s26.md`.
  The missing-CHANGELOG finding is correctly retained.

### RC3 — resolved

- Note lines 48–52 correctly explain that a completed ff-only merge leaves no
  merge to abort and that non-ff merges are refused. Pre-push rollback is now
  restoration of `main` to a recorded pre-merge SHA, explicitly draft/user-
  authorized; the post-push force-with-lease/user-decision warning remains.
- Lines 38–42 correctly cite readiness **§5**, lines 70–77/full sequence at 72,
  and record U8/U1 disposition using `status.md:4219-4250`. The stale U8/
  uncommitted/unpushed wording at `NEEDS_USER.md:14-15` is now listed at note
  lines 112–114. Independent `git status -sb` has no ahead/behind markers and
  `git rev-list --left-right --count origin/phase6-archive...HEAD` printed
  `0 0` (rc 0).

### RC4 — resolved

- Note lines 86–91 add `README.md:32-39`, identify both commands as editable-
  source installs, cite the C7 Installation/Setup requirement at
  `phase6-c7-deferred-plan-s24.md:95-102` (especially line 98), distinguish
  release-artifact instructions, and invent no package-install command.
- Lines 80–85 now accurately describe Option B: the five rows and footnote were
  left byte-identical and Option A median/IQR work is separately authorized and
  deferred, per `work-p6-c2-q5-final-note-s24.md:26-31`. The UNVERIFIED banner
  at README line 20 and semantic-search table value at line 27 remain flagged.

### RC5 — resolved

Note lines 92–98 explicitly bound the six-file README list as release-scoped
and non-exhaustive, name the three omitted live tooling/experiment variants,
and give the exclusion reason. Lines 120–124 retain the five singular
`docs/release/` C7-owned paths and recast plural `docs/releases/<new-phase>/`
as an open docs decision with no governing requirement found. This removes the
unsupported ownership assertion without dropping the actual C7 file set.

### Commands, scope, and non-execution evidence

Programmatic comparison confirmed all four primary U2–U5 commands still occur
exactly once in both the note and `phase6-user-gated-items.md:10-13`; the note
has sections 1/2/3, five DO-NOT-RUN markers (heading plus four items), and four
rollback notes. No next version is selected. The corrected find returned rc 0;
read-only rg and citation reads completed successfully.

`git status --short` shows the developer's revised s49 note, this review file,
and only the established pre-existing `status.md`/`memdio-issues.md` edits and
s45/s34/s27/tmp artifacts. No existing tracked file was changed by the
developer. `git log -1 --oneline` remains `bb87c55`; `git tag -l` remains only
`v0.2.0`; local and remote `main` remain `a4712d0`. Read-only `git ls-remote`
for main, phase6-archive, and tags returned **rc 0**, with phase6-archive still
`bb87c55` and v0.2.0 still peeled to `b2467ac`. Thus repo/tag/remote state is
unchanged and no U2–U5 execution is indicated. `git diff --check HEAD` returned
**rc 0** before and after this addendum.

This approval covers the revised s49 findings note only. It does not execute C7,
close gate 5, or authorize U2–U5, U9, or U10.

# Phase 0 release-cut Git workflow

**Proposed workflow for user review.** Gate E is held. This plan authorizes no staging, commit, branch movement, tag, push, or publication. The user owns the tag, push, and release operations. The later-phase plan is still unapproved. [Current planning scope](../decisions.md#L26) · [Blocked actions](../backlog.md#L38) · [Phase-plan confidence](phase-plan.md#L24)

## Branch model and starting checks

| Ref | Baseline | Proposed role |
|---|---|---|
| `main` and `origin/main` | `c1c4848` | Preserve as the existing integration baseline. Promotion to `main`, if wanted, requires an explicit decision on target and strategy. |
| `phase0-commit` | `62096dd` | Create the approved evidence and documentation commits here. |
| `phase0-ci-verify` | `62096dd`, currently checked out | Fast-forward to the reviewed candidate on `phase0-commit` so both names point to the same commit. |
| `origin/phase0-commit` and `origin/phase0-ci-verify` | `6f7ba48` | Local tracking refs only. The user must verify the live remote refs before any authorized publication. |

Read-only local Git checks confirmed those refs, an empty index and clean tracked tree, and that `main` is an ancestor of `62096dd`. `62096dd` has parent `6f7ba48` and changes only `.gitignore`. The user accepted how D4 landed and directed that `62096dd` be preserved. The phase plan's `6f7ba48` local branch row predates D4. `Handoff Git section` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L24`, transient session artifact) · [D4 record](../status.md#L133) · `Tracking refs` (`../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L13`, transient session artifact) · [Older branch row](phase-plan.md#L39)

## Evidence required before preparing a candidate

1. Record the user's D-001 ruling and explicit E6 go. The recorded E5 result is GREEN on both hosts, with the Mac locale deviation still awaiting the user's decision. If the user requires re-verification, record its result before proceeding. [D-001](../decisions.md#L6) · `E5 and E6 status` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L47`, transient session artifact) · [Explicit go](../backlog.md#L38)
2. Resolve which executable gate the user authorizes. The recorded E3=B decision defers semantic speedup ≥1.3× and retains codec correctness and proxy rejection. The reviewed frozen harness still requires real semantic measurements and ≥1.3×. The phase plan repeats that threshold. If applying B requires a harness change or a different result contract, pause for a separately authorized and reviewed procedure, then verify its provenance. Under the current runbook, any nonzero exit or missing report is a failure. Preserve the output and record its actual verdict. `E3 ruling` (`../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md#L28`, transient session artifact) · `Harness recheck` (`../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md#L22`, transient session artifact) · [Phase-plan threshold](phase-plan.md#L61) · `Runbook verdict` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L60`, transient session artifact)
3. Collect all four JSON/Markdown pairs for Mac cp312 and Agent37 cp311, short and long. Under the current contract require exit `0` and `gate.passed == true` for each of the four runs. Record the interpreter, workload, explicit `0.25` tolerance, exit status, contract used, tested source revision and input fingerprints, and the relevant preflight evidence. Record SHA-256 and byte size for the archived reports and release wheels. Distinguish the historical manifest from the authoritative §C build-tree lock and record the actual tested source SHA separately from the final docs-only Git candidate SHA. Timing from the four runs is descriptive. `Runbook artifacts and completion record` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L51`, transient session artifact) · `Manifest addendum` (`../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md#L31`, transient session artifact) · `Recorded wheel fingerprints` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L73`, transient session artifact)
4. Include CI evidence by commit SHA. The recorded Rust workflow is 12/12 green at `6f7ba48`. Python CI was red there, and whether to fix it before cutting the release is pending. Ask the user to decide that sequencing in the release approval. If the user requires CI at the candidate SHA, get separate approval for any branch push required to run it, then inspect the result before requesting tag or publication approval. `CI report` (`../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L8`, transient session artifact) · [Pending Python CI decision](../decisions.md#L32) · [Push gate](../backlog.md#L41)

## Prepare the local candidate after staging and commit approval

1. Present an exact path allowlist and request explicit approval to stage and commit it. Proposed tracked archive is `docs/releases/phase0/`, holding the eight reviewed reports and one provenance/checksum record. Copy reviewed, secret-free evidence out of the ignored task directory. Compare copies to the originals and check for credentials, private data, and host output that should stay local before staging. Keep raw task captures and wheel binaries out of Git. Approve plan docs by filename and include only the versions the user has reviewed. `status.md`, `backlog.md`, and `decisions.md` are session records and require their own selection if the user wants them included. `Handoff staging rule` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L34`, transient session artifact) · [Ignore rules](../.gitignore#L173) · `Evidence provenance and credentials rule` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L66`, transient session artifact) · [State file roles](../backlog.md#L5)
2. Recheck the expected refs, clean tracked tree and empty index. Switch to `phase0-commit`. Stage exact paths and create a dedicated evidence commit. For an approved plan batch, repeat the same review and commit pattern with explicit filenames. The plan-doc command below illustrates two candidate paths and assumes approval for both. Use one batch at a time with an empty index. Compare full staged names and content against the exact allowlist before each commit. [Branch ordering and prior D4 deviation](../status.md#L133) · `Prior broad-staging warning` (`../.cao-tasks/20261205-phase0-resume/final-release-state-audit.md#L24`, transient session artifact)

   ```sh
   git switch phase0-commit
   git add -- \
     docs/releases/phase0/postfix-gate-mac-short.json docs/releases/phase0/postfix-gate-mac-short.md \
     docs/releases/phase0/postfix-gate-mac-long.json docs/releases/phase0/postfix-gate-mac-long.md \
     docs/releases/phase0/postfix-gate-a37-short.json docs/releases/phase0/postfix-gate-a37-short.md \
     docs/releases/phase0/postfix-gate-a37-long.json docs/releases/phase0/postfix-gate-a37-long.md \
     docs/releases/phase0/provenance.md
   git diff --cached --name-status
   git diff --cached --check
   git diff --cached
   # After explicit review of this staged diff
   git commit -m 'docs(release): archive Phase 0 E6 evidence'

   # Example only, with both plan files approved and the index empty
   git add -- plans/release-cut-workflow.md plans/phase-plan.md
   git diff --cached --name-status
   git diff --cached --check
   git diff --cached
   # After explicit review of this staged diff
   git commit -m 'docs(release): record approved Phase 0 release plans'
   ```

3. Verify the full candidate SHA and inspect `git diff --name-status 62096dd HEAD` and `git log --oneline 62096dd..HEAD`. All changes must match the approved documentation and evidence paths. Check that the index and tracked worktree are clean and that the tested source inputs still match the evidence. With both local refs at their expected positions and the user-approved branch movement in scope, update the verification ref via `git switch phase0-ci-verify` followed by `git merge --ff-only phase0-commit`. Verify both refs equal the approved full candidate SHA. Leave `main` at its recorded baseline unless the user explicitly selects a promotion. `Expected branch invariant` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L24`, transient session artifact) · `Frozen-source prerequisites` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L5`, transient session artifact)

## Exact user approval gate and proposed tag

Proposed annotated repository tag is `v0.2.0`, inferred from the root `memdio` package version. The companion Rust crate and native wheels carry `0.1.0`. The tag must point to the full approved candidate SHA containing the evidence and approved plans. An illustrative user-only command is `git tag -a v0.2.0 <approved-full-candidate-sha> -m 'memdio 0.2.0 — Phase 0 release'`. Ask the user to confirm the tag name, any signing requirement, and local and live remote name availability before creating it. [Root package version](../pyproject.toml#L5) · `Wheel versions` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L77`, transient session artifact) · `User authorization rule` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L94`, transient session artifact)

**Stop before each user-only operation until the user explicitly approves it.** The proposed approval record should state the operation (`push branch refs`, `create tag`, `push tag`, or `publish release`), exact candidate SHA, tag name where applicable, expected old and intended new refs and remote for pushes, and publication destination and wheel SHA-256/size list when applicable. Include the E6/Python CI disposition and exact CI evidence SHA in the release request. Specify `main` by name if promotion is intended. One written approval can cover several operations if it names each one explicitly. An E6 go, a docs commit approval, or approval to push branch refs by itself does not authorize tagging or publishing. If SHA, refs, artifacts, or acceptance evidence change, return with the revised approval record. The user performs the approved operations. [Blocked actions](../backlog.md#L38) · `User hard rules` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L94`, transient session artifact) · [Proposed release contents](phase-plan.md#L84)

## Rollback

- **Before commit.** Stop, unstage only this batch with `git restore --staged -- <exact-staged-paths>`, and keep the worktree copies and raw evidence for reconciliation. If a source change appears, stop and identify its owner before acting on it. `Staging approval rule` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L34`, transient session artifact) · `Preserve prior evidence` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L66`, transient session artifact)
- **After local commit, before publication.** Hold the candidate. After approval, either commit a documentation correction or use `git revert <candidate-doc-commit>` for each rejected commit, newest first, on `phase0-commit`. Review the resulting diff, record the replacement SHA, and fast-forward `phase0-ci-verify` after review if it is behind. Preserve `62096dd`. If a source or gate defect caused the rollback, hold release until the separately approved correction and needed verification finish. [Preserve D4](../backlog.md#L48) · `Runbook prerequisites` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L5`, transient session artifact)
- **After a push, tag, or publication.** Record the affected refs, SHA, tag, and published artifact fingerprints. Pause any remaining publication steps and obtain a user decision on correction. Prefer a new revert or correction commit and a new approved tag for a previously published version. The user owns any local tag deletion, remote ref change, release withdrawal, or replacement publication. `User release authority and preservation of D4` (`../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md#L94`, transient session artifact)

## Verification limits

The local refs and empty index were checked without network access. The task evidence directory contained no `postfix-gate-*` reports. E6 outcomes, a runnable contract implementing E3=B, the live remote state, candidate-SHA CI, tag availability on the remote, final wheel bytes, and publication destination could not be verified. `docs/releases/phase0/`, `v0.2.0`, and the separate evidence and plan commits are proposals. The known immediate blocker is D-001 plus the user's explicit E6 go. [E6 hold](../decisions.md#L6) · `E6 execution status` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#L3`, transient session artifact) · `Harness contract evidence` (`../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md#L22`, transient session artifact) · `Recorded CI scope` (`../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L8`, transient session artifact)

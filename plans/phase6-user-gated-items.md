# Phase 6 — User-gated items (prep, planning only)

**Date:** 2026-12-12 · **Mode:** PLANNING-ONLY (no source edits, no commit, no push, no tag, no release).
**Sources:** `decisions.md` (D-009, D-010, D-012–D-016, "RELEASE CUT" approval, Pending list), `plans/phase6-execution-plan.md` §5 items 3–4, `.cao-tasks/20261212-phase4/residual-disposition.md` (N1, N2, N3).
**Rule:** Per `decisions.md` D-009 and the RELEASE CUT approval, push, tag, release and PyPI publish are NOT authorized unless the user approves each one explicitly. Residual items N1/N2/N3 are user-gated per `plans/phase6-execution-plan.md` §5 and the residual disposition. No secret values appear in this file.

| # | Item | Why it is user-only | Exact command run once approved |
|---|---|---|---|
| U1 | Push commits to `origin` (any branch) | `decisions.md` D-010/D-011: publishing is local-only until the user authorizes; `plans/phase6-execution-plan.md` §5.4. | `git push origin <branch>` (branch named in the approval) |
| U2 | Merge to `main` / fast-forward push | D-012 and D-014 show each `main` promotion was a separate explicit user instruction. Not implied by any phase exit. | `git checkout main && git merge --ff-only <branch> && git push origin main` |
| U3 | Annotated tag push (e.g. next release tag) | D-009 RELEASE CUT: tag is authorized per release only; "Push / tag / release — NOT AUTHORIZED" by default (`decisions.md` line 62). | `git tag -a <vX.Y.Z> -m "<msg>" <commit> && git push origin <vX.Y.Z>` |
| U4 | GitHub Release publish | D-009 RELEASE CUT authorized the v0.2.0 release only; any new release needs a new user "go". | `gh release create <vX.Y.Z> <assets...> --title "<title>" --notes-file <notes.md>` |
| U5 | PyPI publish | D-009 RELEASE CUT explicitly: "no PyPI publish". Any publish needs its own approval. | `python -m twine upload dist/*` (only after explicit approval; not run by default) |
| U6 | N1 — scrub/redact secret-like token in untracked docs/evidence | Deleting or rewriting evidence and choosing redaction scope is a user decision. The token is never reproduced in this file. Residual disposition marks it deferred to Phase 6 docs cleanup; `decisions.md` Pending list requires user approval for destructive actions. | `git grep -n -I -E '<pattern-id>'` to locate, then user-approved redaction edit to the listed files; re-run grep to prove zero hits. Pattern text held in the user-approved redaction list, not here. |
| U7 | N2 — intent reconciliation of rewritten `.cao-tasks/20261212-phase4/mac-rerun-record.md` (untracked) | Residual disposition: "requires a human decision on intent". The agent cannot know which content is the intended record. | `cp <user-chosen-source> .cao-tasks/20261212-phase4/mac-rerun-record.md` (source named by user), then `git status --short .cao-tasks/20261212-phase4/` to confirm. |
| U8 | N3 — authorized commit of `README.md` + `status.md` fixes and untracked a37/composed2/mac2 evidence | Residual disposition: "one authorized commit". Committing untracked evidence and choosing its scope is a user-authorized git action (D-010: commits are local, user decides). | `git add README.md status.md <approved evidence paths> && git commit -m "<approved message>"` (no push; push is U1) |
| U9 | Deletion of legacy docs / gate artifacts / `.cao-tasks/*` | `plans/phase6-execution-plan.md` §5.3: default is move (archive), any deletion is user-gated per D-006. | `git mv <path> docs/history/...` (move only); deletion `git rm <path>` only after explicit user approval |
| U10 | Remote/agent lifecycle: delete Agent37 instance, close stalled workers (D-005) | `decisions.md` Pending and D-005: destructive remote resources need USER approval. | `cao-ctl cleanup check` to inspect; deletion command only after explicit approval for the named instance |

## Not user-gated (for contrast)

- Local planning docs under `plans/`, `.cao-tasks/` evidence writes, and read-only checks (`scripts/check_relative_links.py --root . --strict`) run without approval.
- Local commits that stay on the branch and are not pushed are allowed by the local-only rule, but U8 still needs the user to approve the scope.

## Acceptance for this file

- One row per user-gated item: push, tag, release, PyPI, N1, N2, N3 (plus related destructive items).
- Each row names the rule that makes it user-only and one exact command for after approval.
- No secret values, tokens, or credentials are present.

# Phase 6 — release checklist (ordered steps, exact commands, gating rulings)

Scope: the ordered release steps for the Phase 6 window — merge, tag, release,
publish, cleanup — with the `decisions.md` ruling that gates each step. Sources:
`plans/phase6-execution-plan.md` (chunks C1–C6, §6 blocked-on-user list),
`decisions.md` (D-006, D-007, D-009, D-010, D-011, D-012, D-014, USER APPROVAL
RELEASE CUT 2026-12-11), `plans/release-cut-workflow.md` (approval-record shape).

## Standing gates (read first)

| Gate | Ruling | Effect |
|---|---|---|
| Publishing is local-only until user authorizes | **D-011** (push of a named branch authorized per-instance), **release-cut approval 2026-12-11** (that approval covered exactly: evidence commit, two phase0 branch pushes, annotated unsigned tag `v0.2.0`, no `main` promotion, GitHub Release, **no PyPI**) | Every step below ends at a user gate unless a fresh written "go" names the operation, SHA, and refs |
| E6 / runbook gate | **D-007 (RATIFIED)**: E3=B two-level acceptance (exit may be 1 if all correctness checks true, `semantic.python.proxy == false`, failures only in the two deferred Rust-semantic items) | C7 (`docs/release/runbook.md`, ops docs) stays **deferred** until E6 is re-run under this contract; C7 is not on this checklist's critical path |
| Move-not-delete | **D-006** | All cleanup steps archive (`git mv`), never delete project-created files; deletions are user-gated |
| No Claude docs | **D-010** | Release docs must not recreate `CLAUDE.md`/`WARP.md`/attribution files |
| `main` promotion is explicit | release-cut approval: "`main` untouched at `c1c4848`"; D-012/D-014 show each promotion is its own user "go" | Step 2 is user-gated |

## Step 1 — Merge the Phase 6 docs-consolidation work to the integration branch

**Gating ruling:** D-011/D-012 pattern — each push/merge needs an explicit user
"go" naming the branch (D-012: "merge phase2-python-ci to main" as precedent).

```bash
# local only, after C1–C6 chunks are reviewed and their local commit exists
git status --short                        # must be clean; index empty
git switch <integration-branch>           # e.g. phase0-ci-verify or a phase6 branch
git merge --ff-only <phase6-docs-commit>  # ff-only per D-012/D-014 precedent
git log --oneline -3
# user-gated push:
git push origin <integration-branch>
```

**Exit condition:** CI + Rust green on the pushed head (D-012/D-014 standard).

## Step 2 — Promote to `main` (user-gated)

**Gating ruling:** release-cut approval explicitly withheld `main` promotion
("`main` untouched"); D-012 and D-014 each required a separate "go".

```bash
git switch main
git merge --ff-only <integration-branch>
git push origin main
gh run list --branch main --limit 1      # verify green
```

**Blocked without:** a written user approval naming `main` and the exact SHA.

## Step 3 — Tag

**Gating ruling:** the 2026-12-11 release-cut approval authorized **one**
specific tag (`v0.2.0`, annotated, unsigned, at `b2467ac`). A **new** tag for
Phase 6 requires a fresh approval (release-cut-workflow.md: "one written
approval ... names each operation ... exact candidate SHA"; an E6 go or merge
approval alone does not authorize tagging).

```bash
git tag -a v<next> <approved-full-sha> -m 'memdio <version> — Phase 6 release'
git tag -v v<next> 2>/dev/null || git tag -l -n1 v<next>   # unsigned per precedent
git push origin v<next>
```

Tag name: derived from `pyproject.toml` `version` (`0.2.0` today — bump before
tagging if this release carries code changes).

## Step 4 — GitHub Release

**Gating ruling:** same fresh approval as Step 3 (publication is a separate
named operation). Precedent shape (2026-12-11): published, not
draft/prerelease; assets = wheels + gate JSON/MD reports + `provenance.md`;
no PyPI.

```bash
gh release create v<next> --verify --title "memdio <version>" --notes-file <notes.md> \
  dist/*.whl \
  phase5-results/c13-parity-ci-run.json \
  plans/archive/phase0/CONSOLIDATION-SUMMARY.md \
  docs/releases/phase0/provenance.md
```

Before creating: secret-scan the assets (`grep -riE 'token|password|secret'`
over the asset set); record every asset's SHA-256 + size in the approval record
(release-cut-workflow.md asset-fingerprint rule).

## Step 5 — PyPI publish (default: NOT done)

**Gating ruling:** the 2026-12-11 approval explicitly said "**no PyPI
publish**"; nothing since has changed that. PyPI requires its own user ruling.

```bash
# only after an explicit user authorization naming PyPI and the exact wheels:
.venv/bin/python -m pip install --upgrade twine
.venv/bin/python -m twine upload --repository pypi dist/*.whl
```

## Step 6 — Cleanup

**Gating ruling:** **D-006** (move-not-delete; deletions user-gated) + D-016
(remote scratch cleaned after runs; remote hosts are out of scope for Phase 6
local steps).

```bash
# local: archive consumed working records (move, never delete)
git mv plans/phase6-execution-plan.md plans/archive/phase0/ 2>/dev/null || true   # per C3's manifest
git mv .cao-tasks/20261212-phase5 .cao-tasks/archive-20261212-phase5              # or leave: .cao-tasks is ignored
python3 scripts/check_relative_links.py --root . --strict   # must stay FAIL=0 WARN=0 (exit 0)
# release branch/scratch cleanup — user-gated before any ref deletion:
# git push origin --delete <scratch-branch>   # requires explicit approval
```

Post-release verification (all green before declaring the release done):
`git tag -l` shows the tag at the approved SHA; `gh release view v<next>`
lists the approved assets; `gh run list --branch main` green; link check exit 0.

## Blocked-on summary (from phase6-execution-plan §5 + decisions.md)

1. Merge/push of the consolidation commit — user "go" per branch (D-011/D-012/D-014 pattern).
2. `main` promotion — explicit (release-cut approval withheld it).
3. New tag + push — fresh written approval naming SHA and tag name (release-cut-workflow approval record).
4. GitHub Release publication — same approval, asset SHA list attached.
5. PyPI — explicitly not authorized (2026-12-11); needs its own ruling.
6. Any file **deletion** in cleanup — user-gated (D-006); moves are free.
7. C7 ops runbook (docs/release/runbook.md, drift sweep, host lifecycle) — deferred until E6 re-runs under the D-007-ratified E3=B contract.

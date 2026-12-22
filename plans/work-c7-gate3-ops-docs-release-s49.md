# s49-G3 — C7 gate 3: ops-docs and release review (findings note)

Read-only review; this file is the only repo change. UTC 2026-12-21T10:25:00Z–10:26:47Z ·
branch `phase6-archive` · HEAD `bb87c55` · `git status -sb` → `## phase6-archive...origin/phase6-archive`
(in sync, ahead 0 / behind 0). U2–U5, U9, U10 NOT authorized; no U-command was run; nothing committed.

## 1. Version number for the NEXT release — FINDING: not fixed anywhere; open user decision

- `v0.2.0` cannot be reused: it exists as annotated tag → `b2467ac` and a published GitHub Release
  with 12 assets (`backlog.md:50`; re-confirmed by USER RULING D-020, `decisions.md:508-515`).
- Version-bearing files today: `pyproject.toml:7` `version = "0.2.0"`; `memdio-rs/Cargo.toml:3`
  `version = "0.1.0"` (crate is separately versioned — a bump decision therefore has TWO places, and
  the crate/file split is itself ambiguity to resolve at release).
- What plans/ says about the NEXT version: **nothing definitive.**
  - The gate table's release commands use placeholders only: `<vX.Y.Z>`
    (`plans/phase6-user-gated-items.md:11`, `:12`, `:13`).
  - The only forward-looking version-shaped string is an explicit example filename:
    "(e.g., `phase1-v1.0.0.md` or equivalent)" — `plans/phase6-c7-deferred-plan-s24.md:81` ("e.g."
    = illustrative, not a version decision).
  - `rg -i "v0\.3|v0\.2\.1|v1\.0\.0|next (release|version)|version bump"` across `plans/` — beyond
    the placeholder and example already cited above (`plans/phase6-user-gated-items.md:11` "next
    release tag"; `plans/phase6-c7-deferred-plan-s24.md:81` "e.g."), returns only dependency-bump
    material (`plans/work-golden-crossplatform-analysis.md:53,86`; `plans/phase3-linux-targets.md:103`;
    `plans/archive/work-p5-c12-l21-44-bu-s26.md:67-69`), crate-noise lines
    (`plans/phase5-zlib-evidence.md:81-83`) and non-candidate review/archive mentions. No definitive
    next-version candidate is named anywhere.
- **Conflict found:** `plans/work-p6-c7-release-cut-read-s34.md:4` — "C7 needs the user-created
  annotated tag `v0.2.0` on the approved candidate SHA" — assumes the C7 cut tag is `v0.2.0`, but
  `v0.2.0` was already published for Phase 1 (`backlog.md:50`) and D-020 (`decisions.md:511-512`)
  rules `v0.2.0` **is the Phase 1 release event**; it cannot double as the next release's tag.
  D-020 also declares "Phase 0 is released" (`status.md:409`) and "Phase 1 COMPLETE"
  (`plans/phase-plan-r5.md:6`) describe the **same** release.
- Net finding: next version = **user decision, not pinned in repo**; `pyproject.toml:7` must be
  bumped to whatever is chosen. No recommendation is made here.

## 2. Draft U2–U5 command list — DO NOT RUN (drafts only; U2–U5 NOT authorized)

Ordered; command texts are quoted from `plans/phase6-user-gated-items.md:10-13` (evidenced, not
invented). `plans/release-readiness-s42.md` §5 (U-steps, lines 70–77; full sequence at line 72) sets
the order U2→U3→U4→U5. Prerequisite disposition now: U6 closed by D-019; U8 local commits and U1
pushes are recorded at `status.md:4219-4250`; the reviewed branch is in sync with origin (re-verified
via `git status -sb` → no ahead/behind markers).

1. **U2 merge to `main` (fast-forward):**
   `git checkout main && git merge --ff-only <branch> && git push origin main`
   User values: `<branch>` (the promoted branch name is the user's choice). Each `main` promotion
   is a separate explicit instruction (D-012/D-014, cited on `plans/phase6-user-gated-items.md:10`).
   Rollback (draft): a successful `git merge --ff-only` — see below — leaves no merge in progress to
   abort (`--ff-only` refuses non-ff merges outright), so pre-push rollback is **restoration of `main`
   to the recorded pre-merge SHA** (branch-pointer move; draft only, user-authorized). After push,
   since ff-only leaves no merge commit to revert, rollback needs a forced `--force-with-lease` ref
   move (user decision) or a reverting commit chain. DO NOT RUN.
2. **U3 annotated tag:**
   `git tag -a <vX.Y.Z> -m "<msg>" <commit> && git push origin <vX.Y.Z>`
   User values: `<vX.Y.Z>` (§1 says this is undecided), message, target commit.
   Rollback (draft): `git tag -d <vX.Y.Z> && git push origin :refs/tags/<vX.Y.Z>`. DO NOT RUN.
3. **U4 GitHub Release:**
   `gh release create <vX.Y.Z> <assets...> --title "<title>" --notes-file <notes.md>`
   User values: assets (release matrix = "6 native + 1 pure", `backlog.md:88`; built via
   `maturin build --release`, `.github/workflows/rust.yml:115`, `.github/workflows/parity.yml:83`
   — capture step is CI/user work), title, notes file. Note `gh` is absent on this host (rc 127,
   `plans/work-c7-g4-p12-waiver-s46.md` §3). Rollback (draft): `gh release delete <vX.Y.Z>` (tag
   kept unless `--cleanup-tag`; deleting a published tag is itself a user decision). DO NOT RUN.
4. **U5 PyPI publish:**
   `python -m twine upload dist/*` — "(only after explicit approval; not run by default)"
   (`plans/phase6-user-gated-items.md:13`). User values: built `dist/*`, index credentials.
   Rollback caveat (draft): PyPI files are immutable per version — rollback is **yank** (or delete)
   plus a version bump, never overwrite. DO NOT RUN.

Open decisions before any of the above: gate 3 ops-docs half still needs the reviewer pass (this
note is its input; `plans/work-p6-c7-gate3-reconcile-s44.md` §3 says PARTIAL until re-verified);
gate-4 sibling status is now CLOSED at r2 — **P7 CONFIRMED via `plans/p7-release-workflow-addendum-s46.md`,
P8 CONFIRMED in dated historical scope, P11 CONFIRMED via `plans/p11-stale-claims-erratum-s46.md`**
(`plans/review-c7-g4-p7-p8-p11-siblings-s46.md:107-115`; same chronology independently at
`status.md:4239-4244`; the r1 NOT-CONFIRMED lines :12/:14 are superseded history, cited here only as
history); gate 5 UNMET. These closures touch no other C7 gate — gate 5 and the conjunctive rule stand.

## 3. Ops-docs that must be accurate at release — findings

- **README.md** (root) — user entry point; its perf table sits under the **UNVERIFIED banner at
  `README.md:20`**; the five rows and footnote were left **byte-identical** by the approved Option B
  disposition, with Option A (≥5-repeat median+IQR + cold-start evidence) **deferred to a separately
  authorized benchmark task** (`plans/work-p6-c2-q5-final-note-s24.md:26-31`). Row `README.md:27`
  "Semantic search | 150ms¹" is a table value still meriting release review. No release/version
  section exists in README (no `v0.2.0` hit) — a release-notes link will need adding at the cut.
- **Installation** — `README.md:32-39` currently documents **editable-source installs only**
  (`pip install -e .`, `pip install -e ".[search]"`): a source-tree workflow, not release-artifact
  install instructions. The C7 runbook must carry Installation/Setup for release artifacts —
  `plans/phase6-c7-deferred-plan-s24.md:95-102` ("Section B: Installation/Setup (reference Phase 1
  release notes)" at `:98`). No package-install command is invented here; the release channel
  (PyPI vs artifacts) is the §1/§2 open decision (U5).
- **README variants (release-scoped, NON-EXHAUSTIVE list — excludes tooling/experiment trees):**
  `memdio-rs/README.md` (native-module surface, already corrected in the D5/s27 round),
  `integrations/README.md`, `profiling/README.md`, `bench-results/README.md`, `docs/README.md`,
  `plans/README.md`. Excluded here (out of release scope) but live in the tree:
  `memorybench-provider/README.md`, `experiments/atto_benchmark/README.md`,
  `experiments/ced_audio_tagging/README.md`. `docs/README.md` maps `docs/releases/` as "Benchmark
  gate results & provenance, per phase" — currently `docs/releases/` contains **only `phase0/`**.
- **Release notes / ops-docs — MISSING (by plan):** C7-owned outputs
  `docs/release/{runbook,release-state,ops,README,evidence-index}.md` are not created
  (`plans/phase6-c7-deferred-plan-fix5-s40.md:105-106,112`; `ls docs/release` rc 2). They are the
  release-facing docs C7 must produce; nothing to correct yet, everything to write.
- **CHANGELOG — MISSING:** no changelog file anywhere at depth ≤2 (`find . -maxdepth 2 -iname
  '*changelog*' -print` → rc 0, only `plans/work-p5-low-changelog-lines-p-s26.md`; `ls | rg
  changelog` rc 1). Either create one
  at the cut or record the deliberate absence (v0.2.0 shipped without one — `backlog.md:50`).
- **Stale statements to fix in the same release commit:**
  - `NEEDS_USER.md:4` and `:9` — "HEAD is `8b052b2` and is pushed" — stale (HEAD is `bb87c55`,
    branch in sync at the newer tip).
  - `NEEDS_USER.md:25` — U6 still listed as pending scrub — closed as FALSE POSITIVE by D-019
    (`decisions.md:502-507`); the row and `plans/phase6-user-gated-items.md` U6 row are superseded.
  - `NEEDS_USER.md:14-15` — "P7-4 … remains unpushed" and "The Phase 7 artifacts are currently
    uncommitted / untracked (not yet pushed); committing them is a **U8** action" — stale: the U8
    local commits and U1 pushes are recorded at `status.md:4219-4250`.
  - "Phase 0 is released" (`status.md:409`) vs "Phase 0/1 are complete and released (v0.2.0)"
    (`status.md:10`) — reconciled by D-020 as the same release (`decisions.md:511-513`); any new
    ops-doc must use the single-release wording.
  - `plans/release-cut-workflow.md:55,67` still phrase `v0.2.0` as a proposal — already superseded
    by `plans/p7-release-workflow-addendum-s46.md` (P7 preserved, not edited).
- **Missing docs observed:** `CHANGELOG`, `docs/release/*` (all five — the only C7-owned path set,
  the singular `docs/release/`; `plans/phase6-c7-deferred-plan-fix5-s40.md:105-115`,
  `plans/phase6-c7-deferred-plan-s24.md:95-120`), release-notes page, version/upgrade policy doc
  (would absorb §1's decision). Whether a `docs/releases/<new-phase>/` directory is also created is
  an **open docs decision** — no governing requirement found; not asserted as C7-owned.

## 4. Commands run (all read-only; scratch log `/home/node/tmp/opencode/g3-ops-docs-s49.txt`)

`date -u +%FT%TZ` (rc 0); `git branch --show-current` rc 0; `git status -sb` rc 0 (in sync);
`rg` scans over `plans/`, `backlog.md`, `NEEDS_USER.md`, `status.md`, `README*`, `docs/`,
`.github/workflows/*.yml`, `pyproject.toml`, `memdio-rs/Cargo.toml` (rc 0/1 by section, no matches
noted inline); `ls docs/releases/` rc 0 (only `phase0`); `ls docs/release` rc 2 (absent);
`find . -maxdepth 2 -iname '*changelog*' -print` rc 0 (only `plans/work-p5-low-changelog-lines-p-s26.md`).
No U-command was run; no commit.

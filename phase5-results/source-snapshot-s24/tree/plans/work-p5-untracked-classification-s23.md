# PHASE5-UNTRACKED-FILE-CLASSIFICATION — session 23 (2026-12-17)

Read-only pass (`git status --porcelain`, `git check-ignore -v`, file stats,
redacted content sniff). Nothing deleted, staged, or committed; no
git-mutating commands. Inventory captured 2026-12-17 ~03:5x UTC from
`phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (ahead 1).

## 0. Totals
- Untracked entries: 114 — 1 root file (`deny.toml`), 18 files under
  `phase5-results/`, 95 paths under `plans/` (incl. `plans/archive/` as one
  directory). Nothing untracked anywhere else in the repo.
- Tracked-modified: 15 files (parity.yml, memdio-rs src/tests, 5 test files,
  scripts/phase5_verify.sh, status.md, 3 plans docs) — these belong to the
  staging set via plans/work-p5-commit-plan-s23.md, not to this untracked
  classification, but they are listed in § 1 for completeness.
- No secrets: no secret-like filenames (`.env`, `*.pem`, `*key*`, `*token*`)
  among untracked paths; a redacted content scan found 12 "key/token/secret"
  pattern hits, all prose in planning docs (no assignments of credential
  values). No `.env`/credentials file exists untracked.

## 1. STAGE for the Phase 5 commit (=20 entries)
- `deny.toml` — required by criterion 12 / cargo-deny gate. CAUTION: the
  `[licenses]` entry `"MIT/Apache-2.0"` is rejected by cargo-deny 0.22.3
  (invalid SPDX identifier `/`); apply the one-line fix before staging
  (verified fix in plans/work-p5-rust-warnings-reapply-s23.md).
- All 18 `phase5-results/` files, per the evidence plan §0 ("committed like
  the Phase 4 result bundles"): `INDEX.md`, `c1-goldens-check.txt`,
  `c2-byte_parity-ubuntu.txt`, `c3-native-python-byte-parity.txt`,
  `c8-red-leg-scratch-venv.txt`, `c8-native-green-run.txt`,
  `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`,
  `c11-no-conditional-ecc-grep.txt`, `c12-rust-verification-loop.txt`,
  `c12-raw-{clippy,extra,fmt,machete-deny,test,versions}.txt`,
  `c14-phase4-schema-fixture.json`, `c15-parity-doc-set-equality.txt`.
  Caveats flagged below (DECIDE items) — but none should be left untracked.

## 2. STAGE in the docs/audit-trail commit
- 35x `plans/work-p5-*-s23.md` + `plans/work-p5-commit-plan-s23.md`
  (session-23 worker reports, incl. this one).
- 6x `plans/review-p5-*-s23.md` and 6x `plans/review-phase5-*-s23.md` +
  4x session-21 records (`review-phase5-verify-scope-session21.md`,
  `review-phase5-ci-capture-recipe-session21.md`,
  `review-phase5-harness-chunks-session21.md`,
  `work-link-check-session21.md`) + undated session work records
  `work-c12-audit.md`, `work-golden-drift-fix.md`, `work-ruff-fix.md`.
- `plans/phase5-ci-capture-recipe.md`, `plans/phase5-ci-workflow-audit.md`,
  `plans/phase5-index-task-report.md`.

## 3. Stage in a SEPARATE Phase 6 commit (or defer — DECIDE)
- 33x `plans/phase6-*` / `plans/work-phase6-*` / `plans/review-phase6-*`
  prep, vote-prep, link-baseline, readiness docs. Not Phase 5 evidence;
  keeping them out of commit A avoids entangling the Phase 5 gate record.
- `plans/archive/CONSOLIDATION-SUMMARY.md` (the only file in the one
  untracked directory; additive — no tracked file deletions accompany it, so
  no `git mv` bookkeeping needed). Same separate-docs commit.

## 4. Leave untracked / ignored (do NOT stage)
- `memdio-rs/target/` — ignored (.gitignore:185).
- `.venv/` — ignored (.gitignore:113). The active interpreter; must never be
  committed.
- `.pytest_cache/` — ignored (.gitignore:59).
- `.ruff_cache/` — exists on disk and is NOT matched by the repo
  .gitignore; it escapes `git status` only because ruff writes its own
  `.ruff_cache/.gitignore` (`*`) inside. Recommend an explicit top-level
  `.gitignore` entry `/.ruff_cache/` (defense against a partial cache dir
  ever becoming committable). Read-only here: recommendation only.
- Scratch venv `.venv-scratch-crit8` (criterion-8 red leg) — correctly
  absent: `scripts/phase5_verify.sh` removes it on both success and failure
  paths. If a run were SIGKILLed mid-step, it would reappear untracked;
  recommend adding `/.venv-scratch-crit8/` to .gitignore (same commit as the
  ruff entry) so an interrupted run cannot leak it into staging.
- Build/scratch outside the repo: `/tmp/opencode/*` capture scripts and run
  logs (phase5_verify_run{1,2,3}.log, c3_capture.*, mkc3.py) — outside the
  work tree, nothing to do.
- No other build outputs: `memdio-rs/wheels/` and `dist/` do not exist on
  disk; `*.whl`/`*.so`/`*.dylib` are already globally ignored.

## 5. DECIDE items (risky — need user/reviewer call before staging commit A)
1. `phase5-results/c2-byte_parity-ubuntu.txt` — file name/heading claim
   "Ubuntu" but its own header records host Debian GNU/Linux 12 (bookworm)
   (flagged by review-p5-evidence-c123-s23.md). Rename/relabel before
   staging, or stage as-is with the misnomer documented.
2. `phase5-results/c12-rust-verification-loop.txt` — currently holds the
   run-3 live transcript with `C12-VERDICT: FAIL`: `cargo deny check` failed
   on the invalid `"MIT/Apache-2.0"` license entry and the clippy leg hit a
   transient compiler-daemon "Broken pipe" (no lint findings). Staging this
   would commit an honestly-FAIL c12 record. Preferred: apply the one-line
   deny.toml fix + rerun the verify script, then stage the regenerated
   transcript.
3. `phase5-results/c12-raw-*.{txt}` (6 files, 18:16-18:20 UTC Dec 16) —
   raw sub-outputs from the pre-reapply c12 audit (clippy BLOCKED, etc.);
   historical context, now partially superseded by the regenerated
   transcript. Stage (audit trail) or drop (regenerable) — reviewer call.
4. `phase5-results/INDEX.md` (mtime 03:50, actively edited by the
   evidence-index session) — snapshot its final content immediately before
   staging so the committed index matches the committed evidence files.
5. `c8-red-leg-scratch-venv.txt` (03:45) vs `c8-native-green-run.txt`
   (03:35) come from different runs; the criterion-8 "alongside" pairing is
   documented in the files, but a same-run re-capture is the cleanest
   record. Optional.
6. Phase 6 prep docs (§3) and `plans/archive/` — include in this push (own
   commit) or hold until the Phase 6 chunk starts.

## 6. Consistency with the commit plan
Matches plans/work-p5-commit-plan-s23.md (Commits A/B/C) with the added
explicit decisions above; deny.toml's SPDX defect must be fixed in Commit A
itself, otherwise `cargo deny check` (criterion 12 tool) rejects the
committed config on every future run.

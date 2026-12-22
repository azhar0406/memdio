# Release readiness — s42 (read-only planning; this file is the only change)

Ground truth (measured 2026-12-21): branch `phase6-archive`, HEAD `9f949b3` (s41 verify-logs fix), **ahead 1** of `origin/phase6-archive` (`d5e36ac`) → `9f949b3` unpushed. `main` == `origin/main` == `a4712d0` and is an ancestor of HEAD (`git merge-base --is-ancestor` ok → ff-only merge possible). Dirty tree: `M status.md`; untracked: `plans/work-p5-c15-rerun-s27.txt`, `plans/work-p6-c7-release-cut-read-s34.md`, `plans/work-p6-c7-release-cut-task-s34.md`, `tmp/` (+ this file). `gh` not installed (`gh auth status` rc 127).

## 1. Phase 5 exit status — all 16 criteria

Per-criterion verdicts from `plans/phase5-exit-audit-s30.md` (table lines 25–40; re-review APPROVED per `plans/review-phase5-exit-audit-s30.md`, status.md:3855 "15/16 APPROVED/MET"), each cross-checked against the pinned artifacts in `phase5-results/`:

| # | Status | Evidence / command |
|---|---|---|
| 1 | MET | `c1-goldens-check-refreeze-s27.txt`; `gen_parity_goldens.py --check` → "no drift", exit 0; review `review-work-p5-refreeze-c1-c9-c10-c11-c15-s27.md` APPROVED |
| 2 | MET | `c2-byte-parity-final-s24.txt`; `cargo test --locked --test byte_parity` → 72 passed; `review-p5-c2-byte-parity-frozen-s30.md` APPROVED |
| 3 | MET | `c3-native-python-byte-parity-refreeze-s27.txt`; pytest 11 passed exit 0; `review-work-p5-refreeze-c3-c4-s27.md` APPROVED |
| 4 | MET | `c4-…USE_RUST0/1-refreeze-s27.txt` (12 passed each, both legs); same c3/c4 review |
| 5 | MET | `c5-codec-determinism-…RUST0/1-refreeze-s27.txt`; 4 passed each; `review-work-p5-refreeze-c5-c6-c7-s27.md` APPROVED |
| 6 | MET | `c6-loader-pipeline-parity-…RUST0/1-refreeze-s27.txt`; 12 passed each; same review |
| 7 | MET | `c7-optout-leg-…-refreeze-s27.txt`; 16 passed exit 0; same review |
| 8 | MET | `c8-red-leg-scratch-venv-refreeze-s27.txt` (rc=1, 8 errors NativeExtensionRequired) + `c8-native-green-run-refreeze-s27.txt`; `review-work-p5-c8-red-leg-refreeze-s27.md` APPROVED |
| 9 | MET | `c9-no-tolerance-grep-refreeze-s27.txt`; verbatim zero-tolerance grep exit 0; refreeze review APPROVED |
| 10 | MET | `c10-no-pymc-grep-refreeze-s27.txt`; grep exit 0 after DSP filter; same review |
| 11 | MET | `c11-no-conditional-ecc-grep-refreeze-s27.txt`; `! grep 'except ImportError' memdio/core/encoder.py` exit 0 |
| 12 | MET | `c12-rust-verification-loop.txt` with `C12-VERDICT=PASS` (fmt/clippy/test/machete/deny); `review-p5-c12-frozen-s30.md` APPROVED |
| 13 | MET (user-accepted, D-018) | user verified via GitHub API: run 50462900723, attempt 1, completed, success, head_sha `161747cc944f5c0fe5433ec53ba77c6623f98fac`, `phase5-parity`, **16/16 jobs success** (`decisions.md:493-500`, D-018; see §1b); matches on-disk `phase5-results/c13-parity-ci-run.json`+`.txt` + `ci/50462900723/` (176 files) |
| 14 | MET | `c14-phase4-schema-fixture.json` `overall: PASS` — **28 fixture check records** (7 per fixture × 4 fixtures) plus a separate CLI-subcommand check; the current `scripts/phase5_verify.sh` generator reports 32 accuracy/re-aggregation checks for the same 4 fixtures; `review-p5-c14-repro-recheck-fix-s24.md` APPROVED |
| 15 | MET | `c15-parity-doc-set-equality-refreeze-s27.txt` SET EQUALITY PASS (7 files); refreeze review APPROVED |
| 16 | MET (APPROVED) | `c16-divergence-review.md` (`f8c77bdc…`, cites `decisions.md`) + pinned companion `c16-divergence-review-completion-s24.md` + sign-off `work-p5-c16-final-signoff-fix-s30.md`; `review-phase5-c16-final-signoff-s30.md` APPROVED |

Phase 5 exit approval: **GRANTED 2026-12-21** — USER RULING D-018 (`decisions.md:493-500`): criteria 1–12 and 14–16 were MET and the user accepted C13 as MET after verifying run 50462900723 through the GitHub API, and explicitly **approves Phase 5 exit**. The audit's durability clause (`phase5-exit-audit-s30.md:61-62`) is satisfied — the fix files are committed on `phase6-archive`. **Nothing remains for Phase 5 exit approval.**

## 1b. Criterion 13

Repo evidence first: `phase5-results/c13-parity-ci-run.json` records run **50462900723**, attempt 1, `head_sha 161747cc…` (== expected), branch `phase5-parity`, status completed/conclusion **success**, 16 matrix cells (ubuntu+macos × py3.11–3.14 × RUST 0/1), all jobs `success`, 16 junit artifacts, 0 failure artifacts; the sidecar `.txt` lists 16/16 cells with f=0 e=0. Session-33 reviews: `plans/review-c13-parity-ci-run-50462900723-s33.md:3` "**Verdict: APPROVED**" (staging capture) and `plans/review-c13-parity-ci-run-final-50462900723-s33.md:3` "**Verdict: APPROVED**", conclusion line :46: "Complete C13 evidence for run 50462900723: 16/16 jobs, 16 archives, 16 logs, 16 cells, no dropped target". `161747cc` is an ancestor of HEAD (verified). `gh` was absent on this host (rc 127) so no live gh check ran here; the gap closed from the user side — USER RULING D-018 (`decisions.md:493-500`, 2026-12-21) records the user's own **GitHub API verification**: run 50462900723, attempt 1, completed, success, head_sha `161747cc944f5c0fe5433ec53ba77c6623f98fac`, branch `phase5-parity`, **16/16 jobs success**, and **accepts C13 as MET**. **Criterion 13 = MET; Phase 5 exit APPROVED by user 2026-12-21** (explicit exit-approval instruction; C7 gate 1b satisfied). No token was requested at any point.

## 2. Release blockers (phase6-archive → first post-Phase-5 public release; v0.2.0 predates this line, backlog.md:49-50)

| Blocker | Who |
|---|---|
| C7 gate 1 — Phase 1 release-event/evidence **SATISFIED** per USER RULING D-020 (2026-12-21): v0.2.0 verified via GitHub API (draft=false, prerelease=false, 12 assets) and tag v0.2.0 -> b2467ac; v0.2.0 IS the Phase 1 release event; "Phase 0 is released" (status.md) and "Phase 1 COMPLETE" (r5) describe the same release; E6 acceptance stands as ratified in D-007 | user decision (D-020) |
| C7 **gate 1b — SATISFIED**: Phase 5 exit approved by the user 2026-12-21 (USER RULING `decisions.md:493-500`, D-018; C13 accepted MET after the user's GitHub-API verification of run 50462900723: completed, success, head_sha `161747cc…`, `phase5-parity`, 16/16 jobs) — clause `plans/phase-plan-r5.md:259` ("release cut … **and** Phase 5 complete") now satisfied on its Phase 5 half; the ruling does **not** touch gate 1, gate 5 or any U-item | user decision (recorded) |
| C7 **gate 3 — SATISFIED** per USER D-023 (2026-12-22): the plan-approval/review gap is closed by the user-executed release — U2–U5 done (merge `9ff871e`, tag `v0.3.0`, GitHub Release, PyPI 0.3.0), superseding the "unapproved" wording at r4:12/r5:15 (`decisions.md:63` approves r4; fix5-s40:77) | user decision (recorded) |
| C7 gate 4 — P-inputs (P7/P8/P11/P12) landed, **review UNCONFIRMED**; re-verify current (fix5-s40:78) | agent-can-do (review re-verification) |
| C7 **gate 5 — SATISFIED** per USER D-023 (2026-12-22): D-003 hold discharged by the published 0.3.0; the per-action authorizations were executed by the user — U1 push user-side, U2 merge `9ff871e`, U3 tag `v0.3.0` → `9ff871e` (tag object `304a896...`), U4 GitHub Release `v0.3.0` (`memdio-0.3.0-py3-none-any.whl`, `memdio-0.3.0.tar.gz`, `SHA256SUMS.txt`; wheel sha256 `ad2e1601...`, sdist sha256 `3eb66028...`), U5 PyPI 0.3.0; U9/U10 remain user-only (fix5-s40:79; `plans/phase6-user-gated-items.md:9-18`) | user-only **U1–U5** (executed 2026-12-22) |
| Commit dirty tree + untracked plans artifacts | user-only **U8** |
| Push `9f949b3` (branch ahead 1) | user-only **U1** |
| Scrub secret-like token in untracked docs/evidence (`phase4-exit-audit.md:78` N1 OPEN) | user-only **U6** |
| Reconcile `mac-rerun-record.md` intent (untracked `.cao-tasks/`) | user-only **U7** |
| Merge `phase6-archive` → `main` (`main` untouched since Phase 4, backlog.md:50) | user-only **U2** |
| Annotated release tag (C7 release cut; fix5 re-issue **APPROVED r2** `review-phase6-c7-deferred-plan-fix5-s40-r2.md:3` — **planning artifact only** (r2:89-99,129-133), C7 **execution** still DEFERRED behind all five conjunctive gates; "no gate is waived", fix5-s40 §6) | user-only **U3** |
| GitHub Release publish | user-only **U4** |
| PyPI publish (never done; "no PyPI publish" backlog.md:50) | user-only **U5** |
| Legacy-doc deletion / `.cao-tasks/*` cleanup (default archive, not blocking) | user-only **U9** |
| Agent37/worker lifecycle cleanup (not blocking) | user-only **U10** |

**agent-can-do**: gate 3 approval/review gap and gate 4 P-input re-verification (above) — review work, not relabeled U-items. Link-gate repair was **agent-can-do and is now committed**: `git show 3c8c4b2` neutralizes the 9 `.cao-tasks/20261205-phase0-resume/*` link targets in `plans/work-p5-master-evidence-index-s24.md` (details/evidence in `plans/work-p5-index-link-fix-s43.md` and `plans/review-p5-index-link-fix-s43.md`). Re-measured here at HEAD `3c8c4b2` (read-only): `python3 scripts/check_relative_links.py --root . --strict` → **rc=0, OK=556 WARN=0 FAIL=0**; before the repair it was rc=2, `OK=556 WARN=0 FAIL=15` (all 15 failures were the missing archive links). The `OK=556 WARN=0 FAIL=0` in `NEEDS_USER.md` remains **historical**; current HEAD/worktree is now green. No invented blockers.

## 3. Repo hygiene for a public release (measured)

- Tracked size: `git ls-files -z` + `du --files0-from=- -ch` → **108M total tracked**.
- `phase5-results/` on disk: **62M**; tracked there: **2542** files (`git ls-files 'phase5-results/**'`). The two nested source-snapshot trees, labelled separately: **tracked 2243** (`git ls-files phase5-results/source-snapshot-final-s24 phase5-results/source-snapshot-s24`) vs **on-disk 2245** (`find` count; the 2 extras are on-disk-only native `.so` binaries, untracked). Sizes: `source-snapshot-final-s24/` **34M** — nesting verified: it carries **696 tracked files** under `tree/phase5-results/source-snapshot-s24/` (duplicated copy) — and `source-snapshot-s24/` **21M**. Also `withdrawn-invalid-50458577521/` 3.4M, `ci/50462900723/` 3.2M.
- Markdown: tracked `*.md` = **7643** (`git ls-files '*.md'`); untracked `*.md` = 2 (pre-this-file); dirty entries = 5 pre-this-file. Single-file hotspots: `status.md` 1.36 MB, `decisions.md` 81 KB.
- **RECOMMENDATION only** (not executed): `main` should get a **curated clean tree** — source + docs + pinned criterion artifacts (c1–c16 files, `ci/50462900723/`, `INDEX.md`, `local-evidence.md`); move the two source-snapshot trees (~55M, ~2.2k files) and `withdrawn-invalid-*` out of the merge (docs/history or release assets), keeping the full evidence history on `phase6-archive`.
- U6 (user-only): repo deliberately records no token value/pattern; location stated only as "untracked docs/evidence" (`NEEDS_USER.md:25`, `plans/phase6-user-gated-items.md` U6 row); `plans/work-p5-untracked-classification-s23.md:16` reports no secret-like *filenames*; per-file location/count is not enumerated in-repo → inventory is part of U6 itself. No values or redaction patterns reproduced here.

## 4. Python-to-Rust scope (measured `wc -l`)

Python today (`memdio/` total **3811** LOC): storage `memdio/core/storage.py` **947**; preference 403; multichannel 297; encoder 297; retrieval_v4 195; llm 135; facts 93; rerank 76; validators 55; ecc 25 (core total **2523**); API `memdio/api/` **403** (server 239, lock 105, auth 59); MCP `memdio/mcp/` **581** (server 251, `__main__` 330); CLI `memdio/cli/main.py` **302** (`memdio/cli` package **304** incl. 2-line `__init__.py`). A separate top-level `integrations/bridge.py` exists outside `memdio/`; the `memdio_rs/` loader shim is a separate package, **1012** LOC (`__init__.py` 567) — kept distinct from the `memdio/` total.
Rust counterpart (`memdio-rs/src`, **2463** LOC: `lib.rs`, `dsp.rs`, `multichannel.rs`; tests 4899): covers the **codec/DSP/ECC/MC3M wire layer only** (counterpart of Python `encoder.py`/`multichannel.py`/`ecc.py` + native hot paths). **No Rust counterpart** for: storage/SQLite+FTS5, CLI, REST API, MCP server, embedding/semantic search, preference/facts/rerank/llm.
Semantic-search cold start: the ~78 s figure is **NOT PROVEN from repo** — no such measurement is recorded anywhere in `status.md`/`plans/`/`docs/` (searched); ops note says "about a minute per call, model loading"; my live probe today exited in 0 s with "sqlite-vector extension not available" on this host. Code path: `memdio/core/storage.py:412-421` lazy-imports `fastembed.TextEmbedding` (ONNX) on first use → the cost is **ONNX model weight loading per CLI process start**, not Python overhead; a Rust port (e.g. `ort`/`fastembed-rs`) would load the same weights and would NOT remove it — a resident service (`memdio serve`) or model cache would.

## 5. Recommended order of user-only steps (none executed here)

**U6 → U8 → U1 → U2 → U3 → U4 → U5** (U7/U9/U10 orthogonal, not on the release path). Reorder justification: U8 must precede U2 or the uncommitted Phase 5/7 artifacts never reach `main`; U1 must precede U2 because the reviewed tip `9f949b3` exists only locally.
- **U6** — before scrub: approved-pattern scan over tracked files → **0 hits** (token lives only in untracked scope, so no tracked history rewrite).
- **U8** — before commit: same scan over the staged file list → **0 hits** (U6 genuinely done).
- **U1** — before push: audit-pinned sha256 of the C13/C16 fix files match bytes at HEAD (clause `phase5-exit-audit-s30.md:61-62`) → byte-binding intact.
- **U2** — before merge: `git merge-base --is-ancestor` says `main` is an ancestor of `phase6-archive` → **ff-only possible** (verified today at `a4712d0`).
- **U3** — before tagging: strict link gate exits 0 at the to-be-tagged commit (already satisfied at HEAD `3c8c4b2` — the repair is committed as `3c8c4b2`; verified here rc=0, `OK=556 WARN=0 FAIL=0`. Before the repair it was rc=2, `OK=556 WARN=0 FAIL=15` measured in §2. NEEDS_USER's `OK=556 WARN=0 FAIL=0` is historical). Re-check the strict gate exits 0 at tag time.
- **U4** — before GitHub Release: `git ls-remote origin refs/tags/<vX.Y.Z>` returns the tag (tag published on the remote first).
- **U5** — before PyPI: `python -m twine check dist/*` exit 0 on artifacts built from the tagged commit.

## 6. CI evidence on release head `3cbf557` (user-verified 2026-12-22)

User check via the GitHub API (2026-12-22): on release head `3cbf557` the CI workflow run
`50858531048`, the Rust workflow, and the Parity run `50858530883` (attempt 3; attempts
1–2 had the macOS arm64 cells indicated as **cancelled due to GitHub runner capacity,
not code failures**) are all **completed/success**.

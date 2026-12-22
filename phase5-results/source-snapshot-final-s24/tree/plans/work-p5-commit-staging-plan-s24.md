# Phase 5 commit staging plan — s24 update (read-only)

**Measured:** 2026-12-17T07:01:13Z UTC. **HEAD:** `64fae9be3e4e729893fcbe87dc66d3e42e71062e` **branch:** `phase5-parity` **ahead of origin:** 1 (unpushed docs commit `64fae9b`).
**No `git add`, `git commit`, `git push`, tag or index mutation was run for this plan.** Read-only commands only (status, diff, sha256sum, file reads).
**Inputs read:** `plans/work-p5-commit-plan-s23.md`, `plans/work-p5-evidence-commit-manifest-s23.md`, the live worktree, `phase5-results/source-snapshot-s24/` (manifest, README, git-info), and all `plans/review-*s24*.md` verdict lines.

**Current tree at measurement:** 22 tracked-modified files, 235 untracked status entries (204 under `plans/`, 30 under `phase5-results/` (directories collapsed by `git status`), `deny.toml`). The worktree is shared with concurrent agents, so these lists move; **re-run the generator in §7 immediately before staging and stage only from the re-measured lists.**

## 1. Snapshot identity `07a76158` (review baseline) and drift

The s24 stable snapshot is a content-addressed copy of the reviewed tree, not a Git object (no ref/commit `07a76158` exists).

| Field | Value |
|---|---|
| Snapshot ID | `p5-stable-s24-20261217T043400Z-07a76158` |
| Identity digest | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |
| `manifest.json` sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Entries / files | 691 entries, 697 files on disk |
| Captured (UTC) | 2026-12-17T04:34:00Z |
| Base commit / branch | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` / `phase5-parity` |
| State at capture | 19 modified tracked, 163 untracked |
| Native `.so` recorded | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3`, 8983984 B |
| Native `.so` loaded now | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3`, 8983984 B — **equals the snapshot recording** |

**Drift:** of the 691 snapshot entries, 681 still match byte-for-byte, 10 differ (table below) and none are missing; 76 current status paths postdate the snapshot (and the number grows as concurrent agents add `plans/` files). The snapshot’s own `native.provenance_note` records that the extension was built at 03:38Z while `src/lib.rs` and `src/dsp.rs` were edited at 04:08Z, so the recorded binary is stale relative to the snapshot source. This plan stages the **current tree**; `07a76158` is the review baseline, not a claim that staged bytes equal it.

| Path | Snapshot bytes | Snapshot sha256 | Current bytes | Current sha256 |
|---|---|---|---|---|
| `decisions.md` | 24069 | `faba73de07cd455f…` | 27268 | `f7c419483a69a2bc…` |
| `memdio-rs/Cargo.lock` | 21749 | `710a5bee35b4ecf7…` | 21749 | `6baf1ed75090d73b…` |
| `memdio-rs/build.rs` | 8149 | `40087e8f8ddcf433…` | 8237 | `deab561bc6e48bc3…` |
| `memdio-rs/rust-toolchain.toml` | 726 | `ef01535af0aa12fe…` | 937 | `0ad3d912d60a9762…` |
| `memdio-rs/src/lib.rs` | 40551 | `9c63da14613b0ada…` | 40567 | `d670863078920ff0…` |
| `memdio-rs/src/multichannel.rs` | 46469 | `766263ba27f9e359…` | 46457 | `bfa3b2f15f1a8747…` |
| `memdio-rs/tests/byte_parity.rs` | 22450 | `1b9e82a6d5496b8a…` | 22391 | `970abedaeaee3280…` |
| `phase5-results/INDEX.md` | 7639 | `a33bee3232c9d4ad…` | 8095 | `d4801f33c4d9f9b9…` |
| `phase5-results/c12-rust-verification-loop.txt` | 10917 | `656002ca1a00ef21…` | 23812 | `d32760b87a10cf85…` |
| `status.md` | 132871 | `3f48bb5f1b949dfe…` | 142826 | `1d99aba0cbd210db…` |

New evidence produced after the snapshot (not in it): `phase5-results/c2-byte-parity-s24.txt`, `c3-native-python-byte-parity-s24.txt`, `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`, `c5-codec-determinism-s24.txt`, `c7-optout-leg-s24.txt`, `audit_index.py`, plus all s24 `plans/` records.

## 2. Commit buckets

### Commit A — Phase 5 code, policy, scripts and tests (tracked modified)

| # | Path | +/- | sha256 | Bucket |
|---|---|---|---|---|
| 1 | `.github/workflows/parity.yml` | +97/-13 | `cbe2e0fbfe61e18e5468870af6c0a624e08c5fba37728b4e0ab4236b8b376707` | A |
| 2 | `decisions.md` | +26/-0 | `f7c419483a69a2bc24a072d277b4a77c18fef07f2db3222b5b7d04c43b199067` | A |
| 3 | `memdio-rs/Cargo.lock` | +10/-38 | `6baf1ed75090d73bc4e2b6eb1a51d9b8d14f07b4a8b959218a1c2be31af306ba` | A-hold-C12 |
| 4 | `memdio-rs/Cargo.toml` | +2/-2 | `27b19b82692cde5deed4db93992e6e30b11ca9f0641c1707b0af326af3a8d1ed` | A-hold-C12 |
| 5 | `memdio-rs/build.rs` | +6/-6 | `deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` | A-hold-C12 |
| 6 | `memdio-rs/rust-toolchain.toml` | +7/-4 | `0ad3d912d60a97629d99b2ddce658960a1887302e5915bda1f9cd5ad91138851` | A-hold-C12 |
| 7 | `memdio-rs/src/dsp.rs` | +15/-16 | `114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` | A-hold-C12 |
| 8 | `memdio-rs/src/lib.rs` | +18/-19 | `d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` | A-hold-C12 |
| 9 | `memdio-rs/src/multichannel.rs` | +20/-16 | `bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a` | A-hold-C12 |
| 10 | `memdio-rs/tests/byte_parity.rs` | +5/-4 | `970abedaeaee3280cdf336f6bca8bd535201b2e1eb49e8efbc79f56aa5c8bcfa` | A-hold-C12 |
| 11 | `memdio-rs/tests/dsp_parity_and_ecc.rs` | +2/-2 | `36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85` | A |
| 12 | `memdio-rs/tests/gen_parity_goldens.py` | +128/-5 | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | A |
| 13 | `plans/phase5-test-mapping.md` | +16/-195 | `4bad6d0c4165e869bdd508161208eaf195a8e3a30236f15c8c21af51cfe56cd9` | A |
| 14 | `scripts/phase5_verify.sh` | +311/-24 | `ba9a9b638f1a54422167ac2cd616c5d0329fd95edd4c7da6230d03e793acfcd7` | A |
| 15 | `status.md` | +90/-0 | `1d99aba0cbd210db4f235144bce96aaadf6cb3735a490aea74c00f809de90281` | A |
| 16 | `tests/_parity_native.py` | +94/-37 | `01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa` | A |
| 17 | `tests/test_codec_determinism.py` | +0/-1 | `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` | A |
| 18 | `tests/test_loader_pipeline_parity.py` | +111/-0 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` | A |
| 19 | `tests/test_native_python_byte_parity.py` | +0/-3 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` | A |
| 20 | `tests/test_parity_native_locator.py` | +85/-0 | `558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22` | A |

`deny.toml` is untracked and belongs to Commit A: sha256 `65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8`. **Correction to s23:** the `"MIT/Apache-2.0"` entry it asked to remove is **not present** now; the file lists `MIT` and `Apache-2.0` separately and is SPDX-valid. Earlier c12 license findings must be re-observed, not copied.

### Commit A-hold — C12 Rust surface under CHANGES_REQUESTED

`plans/review-p5-c12-finish-fix-s24.md` (CHANGES_REQUESTED) blocks treating these as final: the 1.79 requirement vs `channel = "stable"` + PyO3 0.29, lock/advisory drift, and a native rebuild from the frozen snapshot are unresolved. **Do not stage this bucket as part of a completed Phase 5 until the C12 fix is re-reviewed and approved.**

- `memdio-rs/Cargo.lock` — sha256 `6baf1ed75090d73bc4e2b6eb1a51d9b8d14f07b4a8b959218a1c2be31af306ba`
- `memdio-rs/Cargo.toml` — sha256 `27b19b82692cde5deed4db93992e6e30b11ca9f0641c1707b0af326af3a8d1ed`
- `memdio-rs/build.rs` — sha256 `deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379`
- `memdio-rs/rust-toolchain.toml` — sha256 `0ad3d912d60a97629d99b2ddce658960a1887302e5915bda1f9cd5ad91138851`
- `memdio-rs/src/dsp.rs` — sha256 `114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10`
- `memdio-rs/src/lib.rs` — sha256 `d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461`
- `memdio-rs/src/multichannel.rs` — sha256 `bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a`
- `memdio-rs/tests/byte_parity.rs` — sha256 `970abedaeaee3280cdf336f6bca8bd535201b2e1eb49e8efbc79f56aa5c8bcfa`

### Commit A3 — Phase 5 evidence (`phase5-results/`)

50 files (49 untracked + `local-evidence.md` already tracked). Full sha256 manifest in §5. `c8-red-leg-scratch-venv.txt` is the criterion-8 negative-leg record and **is** staged despite its name; `audit_index.py` is the index-audit helper and is staged with the bundle.

### Commit B — Phase 5 plan/review records (untracked `plans/`)

114 entries (113 at the 07:01Z capture plus this plan file). Full list in Appendix A. Includes this plan file, all s23/s24 P5 work and review records, and `plans/archive/CONSOLIDATION-SUMMARY.md` (Phase 6 consolidation note — keep with B if you prefer a single docs commit).

### Commit C — Phase 6 prep (tracked modified + untracked `plans/`)

- Tracked modified: `plans/phase6-docs-merge-map.md` (+/- from `git diff --numstat`), `plans/phase6-execution-plan.md` — both changed since s23 and still under review (`review-phase6-merge-map-fix2-s24.md` CHANGES_REQUESTED).
- Untracked: 84 entries — full list in Appendix B. These are Phase 6 plans/reviews, several with CHANGES_REQUESTED; staging them records the state, it does not approve them.
- Other untracked plans not matching p5/p6 tokens (7): `plans/archive/`, `plans/review-golden-crossplatform-analysis.md`, `plans/work-c12-audit.md`, `plans/work-golden-crossplatform-analysis.md`, `plans/work-golden-drift-fix.md`, `plans/work-link-check-session21.md`, `plans/work-ruff-fix.md`.

Untracked outside `plans/`, `phase5-results/`, `deny.toml`: ['phase5-results/INDEX.md', 'phase5-results/audit_index.py', 'phase5-results/c1-goldens-check.txt', 'phase5-results/c10-no-pymc-grep.txt', 'phase5-results/c11-no-conditional-ecc-grep.txt', 'phase5-results/c12-raw-clippy.txt', 'phase5-results/c12-raw-extra.txt', 'phase5-results/c12-raw-final-s23-retry2/', 'phase5-results/c12-raw-final-s23/', 'phase5-results/c12-raw-final-s24/', 'phase5-results/c12-raw-fmt.txt', 'phase5-results/c12-raw-machete-deny.txt', 'phase5-results/c12-raw-test.txt', 'phase5-results/c12-raw-versions.txt', 'phase5-results/c12-rust-verification-loop.txt', 'phase5-results/c14-phase4-schema-fixture.json', 'phase5-results/c15-parity-doc-set-equality.txt', 'phase5-results/c16-divergence-review.md', 'phase5-results/c2-byte-parity-s24.txt', 'phase5-results/c2-byte_parity-ubuntu.txt', 'phase5-results/c3-native-python-byte-parity-s24.txt', 'phase5-results/c3-native-python-byte-parity.txt', 'phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt', 'phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt', 'phase5-results/c5-codec-determinism-s24.txt', 'phase5-results/c7-optout-leg-s24.txt', 'phase5-results/c8-native-green-run.txt', 'phase5-results/c8-red-leg-scratch-venv.txt', 'phase5-results/c9-no-tolerance-grep.txt', 'phase5-results/source-snapshot-s24/'] (verified `git status --porcelain`).

## 3. Exclusions (do not stage)

- Git-ignored: `.venv/`, `memdio-rs/target/`, `.cao-tasks/`, `.pytest_cache/`, `.ruff_cache/`, `**/__pycache__/` (confirmed via `git status --ignored`).
- `phase5-results/source-snapshot-s24/` — 697 files, 18.85 MB preserved byte archive. It duplicates source already in the tree, is not a build output consumers need, and is verifiable by `manifest.json` sha256; **keep it on disk but out of Git**. Record: identity digest `07a76158…`, manifest sha256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- Pre-fix C12 transcripts `phase5-results/c12-raw-*`, `c12-raw-final-s23/`, `c12-raw-final-s23-retry2/`: superseded; they belong to the CHANGES_REQUESTED C12 history. Stage only if you want the failed-attempt trail in history, never as current C12 evidence.
- `/tmp/opencode/*` capture scratch, outside the repo.
- `bench-results/`, `phase4-results/`: unchanged, not in `git status`.
- No `*.tmp` files exist in the worktree (checked).

## 4. Review holds before staging as "final"

Staging is not acceptance; several deliverables carry CHANGES_REQUESTED and the evidence they produced must not be described as green:

| Deliverable / evidence | Latest review | Effect on this plan |
|---|---|---|
| C12 Rust surface + `phase5-results/c12-*` | `review-p5-c12-finish-fix-s24.md` CHANGES_REQUESTED | Commit A-hold + c12 evidence held until toolchain/MSRV/advisory/rebuild is resolved and re-reviewed |
| `phase5-results/c3-*` | `review-p5-c3-snapshot-evidence-s24.md` CHANGES REQUESTED | c3 evidence not final; also stale relative to current Rust source/toolchain |
| c8 recipe `work-p5-c8-ready-check-fix2-s24.md` | CHANGES_REQUESTED | document/computation fix; does not change c8 test outcome |
| rerun checklist `work-p5-rerun-checklist-fix2-s24.md` | s24 review of the previous revision CHANGES_REQUESTED | procedure doc; review of the fix2 revision is pending |
| evidence header audit | `review-p5-evidence-header-audit-s24.md` CHANGES_REQUESTED | the inventory is not the final audit |
| Phase 6 plans (Commit C) | multiple CHANGES_REQUESTED | staging records state; do not claim Phase 6 readiness |

Also unchanged from s23: **criterion 13 is BLOCKED in this environment** (`gh` is not installed), so no CI evidence is in `phase5-results/`.

## 5. sha256 manifest of evidence files (`phase5-results/`, excluding the source-snapshot archive)

| # | File | Bytes | sha256 | Git |
|---|---|---|---|---|
| 1 | `phase5-results/INDEX.md` | 8095 | `d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb` | untracked |
| 2 | `phase5-results/audit_index.py` | 4472 | `9ae47b0ba61cb2c40840bf2d39cb779d2a2ff6231954765d836d7bf7e6a3d716` | untracked |
| 3 | `phase5-results/c1-goldens-check.txt` | 3003 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | untracked |
| 4 | `phase5-results/c10-no-pymc-grep.txt` | 447 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | untracked |
| 5 | `phase5-results/c11-no-conditional-ecc-grep.txt` | 399 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | untracked |
| 6 | `phase5-results/c12-raw-clippy.txt` | 299 | `2a77cbdc5a00acc6333d2c5d7c4bebdcbf2a9de8321cb05d971ef8e5c72aaca1` | untracked |
| 7 | `phase5-results/c12-raw-extra.txt` | 740 | `6c20a80e554161ec758756e6032153a1c5828cf6cea4d6d4ab49e98d7d5f6022` | untracked |
| 8 | `phase5-results/c12-raw-final-s23/clippy.log` | 15542 | `502fc85af097e0db5ffa3fd7dd6b5ea068f66f4723067774ff60a51b1053ca46` | untracked |
| 9 | `phase5-results/c12-raw-final-s23/deny.log` | 247 | `dbdb4f7184b06df6941154d84f64c3587168e24da8ca9759c38f8c217482c849` | untracked |
| 10 | `phase5-results/c12-raw-final-s23/fmt.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | untracked |
| 11 | `phase5-results/c12-raw-final-s23/machete.log` | 139 | `17df39991aecc87a6a60263e0759e8e8d09559c2e7e27fa29219b7bbb7f15a64` | untracked |
| 12 | `phase5-results/c12-raw-final-s23/results.tsv` | 41 | `348e71f1c9ee4a355aaeadb417db7cc06ae66c2c47412763ebc195c0337fca00` | untracked |
| 13 | `phase5-results/c12-raw-final-s23/test.log` | 6784 | `7b83fe7c507d02ba1360a65121560cef3bd5cf16872f12e96aed9b4adbd53e20` | untracked |
| 14 | `phase5-results/c12-raw-final-s23-retry2/clippy.log` | 15542 | `502fc85af097e0db5ffa3fd7dd6b5ea068f66f4723067774ff60a51b1053ca46` | untracked |
| 15 | `phase5-results/c12-raw-final-s23-retry2/deny.log` | 12870 | `5bc418263ab96b22f4fb9d198d0dbe39adf57b08cb41a966652dcb0fd1f27816` | untracked |
| 16 | `phase5-results/c12-raw-final-s23-retry2/fmt.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | untracked |
| 17 | `phase5-results/c12-raw-final-s23-retry2/machete.log` | 139 | `17df39991aecc87a6a60263e0759e8e8d09559c2e7e27fa29219b7bbb7f15a64` | untracked |
| 18 | `phase5-results/c12-raw-final-s23-retry2/results.tsv` | 41 | `348e71f1c9ee4a355aaeadb417db7cc06ae66c2c47412763ebc195c0337fca00` | untracked |
| 19 | `phase5-results/c12-raw-final-s23-retry2/test.log` | 6549 | `34d0c2f242023b322cdae8eb29078c6b56b5f77f90747bdf68b055b20c69d0b7` | untracked |
| 20 | `phase5-results/c12-raw-final-s24/chain.log` | 10217 | `22dbdfb3f9c72259088ace86bac3f4baf0d3875c0005085f89ddcd5e433320c8` | untracked |
| 21 | `phase5-results/c12-raw-final-s24/chain_meta.txt` | 65 | `01c8c382c93b126c3bd3ac9ae36ab6f0eda988fa5e99bb01952729fb5a6d8b15` | untracked |
| 22 | `phase5-results/c12-raw-final-s24/clippy.log` | 193 | `95bb6a8c67dc182ba455447a6b4256eb51c001533cffcbd47248b478d4f01c60` | untracked |
| 23 | `phase5-results/c12-raw-final-s24/deny.log` | 3200 | `748467c6627dca92afcbc55b5e76197c3c07dff3fb41814eba566cc467fd6b7a` | untracked |
| 24 | `phase5-results/c12-raw-final-s24/end_utc.txt` | 21 | `945901beaa01f3909da7ac855a151f8395563151221a64bef27d9f006236bcd3` | untracked |
| 25 | `phase5-results/c12-raw-final-s24/fmt.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | untracked |
| 26 | `phase5-results/c12-raw-final-s24/machete.log` | 139 | `17df39991aecc87a6a60263e0759e8e8d09559c2e7e27fa29219b7bbb7f15a64` | untracked |
| 27 | `phase5-results/c12-raw-final-s24/results.tsv` | 336 | `7a4bc8de32f36256b224dca99a41c2721fd18ae447c24a959c0884dc043dc1bb` | untracked |
| 28 | `phase5-results/c12-raw-final-s24/start_utc.txt` | 21 | `9a0b47db7c12c982e0057cc7f41be277b22b50bafbd0c1c0d566145907661ce7` | untracked |
| 29 | `phase5-results/c12-raw-final-s24/test.log` | 6925 | `eb7b0df80996d20022369e6dfb5fc5c2cf673aff7a44e0ec26e3d6a14ffc4276` | untracked |
| 30 | `phase5-results/c12-raw-final-s24/versions.txt` | 452 | `ebda38929d08c46f7689df5609b2fb85a0fcca97d7266868ea3a32c39a3e8548` | untracked |
| 31 | `phase5-results/c12-raw-fmt.txt` | 3601 | `486f7f6c99f54a3c129d784f40a6bd1be2b9ceab1d9e86b32985ee5d4af6e497` | untracked |
| 32 | `phase5-results/c12-raw-machete-deny.txt` | 442 | `515b1d942360819a1c88f3d9535270a3f77b1b53341bb674546fbae4eb8ed764` | untracked |
| 33 | `phase5-results/c12-raw-test.txt` | 25155 | `26d539178fb5dbf2b884f0ce8c18c63bc72a2a71543ef306168738fe30ac2ca6` | untracked |
| 34 | `phase5-results/c12-raw-versions.txt` | 835 | `797ff188bf786f137089a71e1d07421ba9fa00368f044f877f001ea480e73969` | untracked |
| 35 | `phase5-results/c12-rust-verification-loop.txt` | 23812 | `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0` | untracked |
| 36 | `phase5-results/c14-phase4-schema-fixture.json` | 9403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | untracked |
| 37 | `phase5-results/c15-parity-doc-set-equality.txt` | 2342 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | untracked |
| 38 | `phase5-results/c16-divergence-review.md` | 15496 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | untracked |
| 39 | `phase5-results/c2-byte-parity-s24.txt` | 4249 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | untracked |
| 40 | `phase5-results/c2-byte_parity-ubuntu.txt` | 4538 | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | untracked |
| 41 | `phase5-results/c3-native-python-byte-parity-s24.txt` | 2919 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | untracked |
| 42 | `phase5-results/c3-native-python-byte-parity.txt` | 4562 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | untracked |
| 43 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | untracked |
| 44 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | untracked |
| 45 | `phase5-results/c5-codec-determinism-s24.txt` | 858 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | untracked |
| 46 | `phase5-results/c7-optout-leg-s24.txt` | 1256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | untracked |
| 47 | `phase5-results/c8-native-green-run.txt` | 1212 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | untracked |
| 48 | `phase5-results/c8-red-leg-scratch-venv.txt` | 35134 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | untracked |
| 49 | `phase5-results/c9-no-tolerance-grep.txt` | 720 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | untracked |
| 50 | `phase5-results/local-evidence.md` | 17082 | `d9b40b0ddd52a4806bbf4b2fac08794d65549e2ad73f776ca86d0629c30bee86` | tracked |

Total: 50 files, 256169 bytes. The 697-file archive has its own per-file manifest: `phase5-results/source-snapshot-s24/manifest.json` sha256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (recorded only; excluded from staging).

## 6. Staging sequence (commands documented, not executed)

```bash
# 0) Re-measure: same generator as this document. Archive it, then diff against this plan.
git status --porcelain=v2 --untracked-files=all > /tmp/opencode/status-at-staging.txt
sha256sum deny.toml .github/workflows/parity.yml scripts/phase5_verify.sh \
  tests/_parity_native.py tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py \
  tests/test_native_python_byte_parity.py tests/test_parity_native_locator.py > /tmp/opencode/tracked-sha-at-staging.txt

# 1) Commit A (non-C12 Phase 5 surface) — paths from §2 table, excluding A-hold
#    plus deny.toml and the phase5-results files from §5 (excluding c12-* and c3-* while held)
# 2) Commit B: git add -- <Appendix A paths>
# 3) Commit C: git add -- <Appendix B paths> plans/phase6-docs-merge-map.md plans/phase6-execution-plan.md
# 4) Never: git add phase5-results/source-snapshot-s24 (see §3)
```

Messages (unchanged in intent from s23, updated for s24 evidence):

- A: `fix(parity): phase5 gates — advisory-clean Rust surface (held), ABI-aware native locator, metadata-stable goldens, s24 evidence bundle, scoped verify script`
- B: `docs(plans): phase5 session-23/24 work and review records`
- C: `docs(plans): phase6 prep and execution-plan sync`

Push boundary unchanged: `git push origin phase5-parity` (fast-forward, no force) only when authorized; no merge to main, no tags, no releases. Do not claim criterion 13 until a matching CI run is captured. Do not commit while Commit A-hold is unresolved and then describe Phase 5 as complete.

## 7. Regeneration recipe (read-only)

The lists/hashes above were produced by a read-only Python walk: `git status --porcelain=v1 -z` for the status set, `git ls-files` for trackedness, `sha256sum` for hashes, and `manifest.json` for the snapshot baseline. Re-run the same walk at staging time; if any hash in §2 or §5 differs, treat this plan as stale and update it rather than staging silently.

## Appendix A — Commit B paths (Phase 5 plans, untracked)

```
plans/phase5-ci-capture-recipe.md
plans/phase5-ci-workflow-audit.md
plans/phase5-index-task-report.md
plans/review-p5-c1-c2-rerun-s23.md
plans/review-p5-c10-c11-c15-verify-s23.md
plans/review-p5-c12-finish-fix-s24.md
plans/review-p5-c12-finish-s24.md
plans/review-p5-c13-script-draft-fix-s23.md
plans/review-p5-c13-script-draft-s23.md
plans/review-p5-c14-command-check-s24.md
plans/review-p5-c14-command-repro-s23.md
plans/review-p5-c2-snapshot-evidence-s24.md
plans/review-p5-c3-rerun-s23.md
plans/review-p5-c3-snapshot-evidence-s24.md
plans/review-p5-c4-c7-mapping-s23.md
plans/review-p5-c4-evidence-s24.md
plans/review-p5-c5-evidence-s24.md
plans/review-p5-c7-mapping-verify-s23.md
plans/review-p5-c8-ready-check-fix-s23.md
plans/review-p5-c8-ready-check-fix2-s24.md
plans/review-p5-c8-ready-check-s23.md
plans/review-p5-c8-rerun-s23.md
plans/review-p5-c9101115-audit-s23.md
plans/review-p5-ci-workflow-fix-s23.md
plans/review-p5-evidence-c123-s23.md
plans/review-p5-evidence-header-audit-s24.md
plans/review-p5-full-validation-rerun-s23.md
plans/review-p5-loader-native-test-s23.md
plans/review-p5-rerun-checklist-fix-s24.md
plans/review-p5-rerun-checklist-s23.md
plans/review-p5-untracked-classification-s23.md
plans/review-phase5-ci-audit-correction-s23.md
plans/review-phase5-ci-capture-recipe-s24.md
plans/review-phase5-ci-capture-recipe-session21.md
plans/review-phase5-ci-workflow-s23.md
plans/review-phase5-exit-claims-audit-252f3df8-session21.md
plans/review-phase5-golden-ruff-fix-s23.md
plans/review-phase5-harness-chunks-session21.md
plans/review-phase5-test-mapping-session21.md
plans/review-phase5-verify-scope-session21.md
plans/review-phase5-wording-s23.md
plans/work-p5-c1-c2-rerun-fix-s24.md
plans/work-p5-c1-c2-rerun-s23.md
plans/work-p5-c10-c11-c15-verify-s23.md
plans/work-p5-c12-advisory-disposition-s23.md
plans/work-p5-c12-evidence-review-s23.md
plans/work-p5-c12-finish-s24.md
plans/work-p5-c12-loop-final-s23.md
plans/work-p5-c12-source-s23.md
plans/work-p5-c12-tools-s23.md
plans/work-p5-c13-access-s23.md
plans/work-p5-c13-prep-s23.md
plans/work-p5-c13-script-draft-fix-s23.md
plans/work-p5-c13-script-draft-s23.md
plans/work-p5-c13-script-ready-check-s23.md
plans/work-p5-c13-status-s24.md
plans/work-p5-c14-acceptance-note-s23.md
plans/work-p5-c14-command-check-s23.md
plans/work-p5-c14-repro-fix-s23.md
plans/work-p5-c14-repro-fix2-s24.md
plans/work-p5-c14-revalidate-s23.md
plans/work-p5-c14-s23.md
plans/work-p5-c2-snapshot-evidence-s24.md
plans/work-p5-c3-rerun-s23.md
plans/work-p5-c3-snapshot-evidence-s24.md
plans/work-p5-c3-snapshot-rebuild-s24.md
plans/work-p5-c4-c7-mapping-s23.md
plans/work-p5-c4-evidence-audit-s23.md
plans/work-p5-c4-evidence-s24.md
plans/work-p5-c5-evidence-s24.md
plans/work-p5-c7-evidence-s24.md
plans/work-p5-c7-mapping-verify-s23.md
plans/work-p5-c8-ready-check-fix-s23.md
plans/work-p5-c8-ready-check-fix2-s24.md
plans/work-p5-c8-ready-check-s23.md
plans/work-p5-c8-rerun-s23.md
plans/work-p5-c8-s23.md
plans/work-p5-c9101115-audit-s23.md
plans/work-p5-ci-audit-correction-s23.md
plans/work-p5-ci-capture-recipe-audit-s24.md
plans/work-p5-ci-workflow-local-verification-s24.md
plans/work-p5-commit-plan-s23.md
plans/work-p5-commit-staging-plan-s24.md
plans/work-p5-deferrals-note-s24.md
plans/work-p5-evidence-c123-rerun-recipe-s24.md
plans/work-p5-evidence-c123-s23.md
plans/work-p5-evidence-c7891015-s23.md
plans/work-p5-evidence-commit-manifest-s23.md
plans/work-p5-evidence-freshness-s23.md
plans/work-p5-evidence-header-audit-s24.md
plans/work-p5-evidence-presence-s23.md
plans/work-p5-full-tests-s23.md
plans/work-p5-full-validation-rerun-s23.md
plans/work-p5-golden-crosscheck-s23.md
plans/work-p5-golden-reapply-s23.md
plans/work-p5-index-sync-current-s23.md
plans/work-p5-index-sync-s23.md
plans/work-p5-loader-native-test-s23.md
plans/work-p5-native-locator-s23.md
plans/work-p5-parity-collect-s24.md
plans/work-p5-parity-wording-check-s24.md
plans/work-p5-parity-workflow-s23.md
plans/work-p5-rerun-checklist-fix-s23.md
plans/work-p5-rerun-checklist-fix2-s24.md
plans/work-p5-rerun-checklist-s23.md
plans/work-p5-ruff-reapply-s23.md
plans/work-p5-rust-warnings-reapply-s23.md
plans/work-p5-source-snapshot-manifest-s23.md
plans/work-p5-stable-snapshot-s24.md
plans/work-p5-test-mapping-s23.md
plans/work-p5-tool-versions-audit-s24.md
plans/work-p5-untracked-classification-s23.md
plans/work-p5-verify-script-s23.md
plans/work-p5-wording-audit-s23.md
```

## Appendix B — Commit C paths (Phase 6 plans, untracked)

```
plans/phase6-archive-summary-prep-s23.md
plans/phase6-c1-execution-checklist-s24.md
plans/phase6-c1-prep-s23.md
plans/phase6-c2-disposition-analysis-fix-s24.md
plans/phase6-c2-disposition-analysis-fix2-s24.md
plans/phase6-c2-disposition-analysis-s23.md
plans/phase6-c2-gemini-ref-audit-s23.md
plans/phase6-c2-mem-dio-issues-ref-audit-s23.md
plans/phase6-c2-q1-gemini-options-s24.md
plans/phase6-c2-q2-memdio-issues-options-s24.md
plans/phase6-c2-q5-perf-table-options-s24.md
plans/phase6-c2-rulings-brief.md
plans/phase6-c2-vote-prep-fix-s24.md
plans/phase6-c2-vote-prep-s23-detail.md
plans/phase6-c2-vote-prep-s23.md
plans/phase6-c3-execution-checklist-s24.md
plans/phase6-c3-live-inventory-fix-s24.md
plans/phase6-c3-live-inventory-s23.md
plans/phase6-c3-prep-fix-s24.md
plans/phase6-c3-prep-s23.md
plans/phase6-c4-d5-live-map-s23.md
plans/phase6-c4-execution-checklist-s24.md
plans/phase6-c4-prep-s23.md
plans/phase6-c5-prep-s23.md
plans/phase6-c6-checker-fix-prep-s23.md
plans/phase6-c7-deferred-plan-s24.md
plans/phase6-dryrun-path-audit.md
plans/phase6-link-baseline-s23.md
plans/phase6-link-checker-audit-s23.md
plans/phase6-link-fix-plan-s23.md
plans/phase6-readiness-s23.md
plans/review-p6-c1-execution-checklist-s24.md
plans/review-phase6-archive-summary-prep-s23.md
plans/review-phase6-c1-prep-s23.md
plans/review-phase6-c1-readme-ref-inventory-s24.md
plans/review-phase6-c2-disposition-analysis-fix-s24.md
plans/review-phase6-c2-disposition-analysis-s23.md
plans/review-phase6-c2-live-check-s23.md
plans/review-phase6-c2-q5-perf-table-options-s24.md
plans/review-phase6-c2-vote-prep-s23.md
plans/review-phase6-c3-live-inventory-s23.md
plans/review-phase6-c3-prep-s23.md
plans/review-phase6-c4-d5-live-occurrence-map-s23.md
plans/review-phase6-c4-prep-fix-s23.md
plans/review-phase6-c4-prep-s23.md
plans/review-phase6-c5-contingency-audit-fix2-s24.md
plans/review-phase6-c5-contingency-audit-s24.md
plans/review-phase6-c5-prep-fix-s24.md
plans/review-phase6-c5-prep-s23.md
plans/review-phase6-c6-checker-fix-prep-s23.md
plans/review-phase6-c6-test-matrix-s24.md
plans/review-phase6-c7-deferred-plan-s24.md
plans/review-phase6-execution-plan-s23.md
plans/review-phase6-execution-sequence-s24.md
plans/review-phase6-link-baseline-fix-s23.md
plans/review-phase6-link-baseline-fix2-s23.md
plans/review-phase6-link-baseline-s23.md
plans/review-phase6-link-checker-audit-fix-s23.md
plans/review-phase6-link-checker-audit-fix2-s23.md
plans/review-phase6-link-checker-audit-s23.md
plans/review-phase6-merge-map-fix-s24.md
plans/review-phase6-merge-map-fix2-s24.md
plans/review-phase6-readiness-s23.md
plans/work-p6-c3-recount-s24.md
plans/work-p6-link-baseline-recheck-s24.md
plans/work-phase6-c1-readme-ref-inventory-fix-s24.md
plans/work-phase6-c1-readme-ref-inventory-s23.md
plans/work-phase6-c2-live-check-s23.md
plans/work-phase6-c4-addendum-draft-s23.md
plans/work-phase6-c4-d5-map-fix-s23.md
plans/work-phase6-c4-prep-fix-s23.md
plans/work-phase6-c5-contingency-audit-fix2-s24.md
plans/work-phase6-c5-contingency-audit-s23.md
plans/work-phase6-c5-prep-fix-s23.md
plans/work-phase6-c6-test-matrix-s23.md
plans/work-phase6-execution-sequence-fix-s24.md
plans/work-phase6-execution-sequence-s23.md
plans/work-phase6-link-baseline-fix-s23.md
plans/work-phase6-link-baseline-fix2-s23.md
plans/work-phase6-link-checker-audit-fix-s23.md
plans/work-phase6-link-checker-audit-fix2-s23.md
plans/work-phase6-merge-map-fix-s23.md
plans/work-phase6-merge-map-fix3-s24.md
plans/work-phase6-plan-gap-check-s23.md
```

**Status:** read-only staging plan; measured 2026-12-17T07:01:13Z UTC; no Git mutation performed.

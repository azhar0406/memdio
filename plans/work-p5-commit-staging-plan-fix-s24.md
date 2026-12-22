# Phase 5 commit staging plan — s24 fix (read-only)

**Measured:** 2026-12-17T07:12:53Z UTC. **HEAD:** `64fae9be3e4e729893fcbe87dc66d3e42e71062e` **branch:** `phase5-parity` **ahead of origin:** 1. **Git index:** 0 staged paths (empty).
**No `git add`, `git commit`, `git push`, tag or index mutation was performed.** This revision supersedes `plans/work-p5-commit-staging-plan-s24.md` and answers `plans/review-p5-commit-staging-plan-s24.md` (CHANGES_REQUESTED).

## 0. Review mapping

| Required change | Fixed in |
|---|---|
| 1. Preserve the referenced snapshot durably; a digest alone may not be the only copy | §1 (snapshot shipped in Commit A4; retrieval + verification commands; alternative only with authorization) |
| 2. Coherent staged bundle: index, c3/c12 holds, archive note, no green claim | §2, §3 (exact sets; held files listed; messages corrected) |
| 3. Executable generator and pre-staging verification with full path/hash coverage | §6, §7 (capture generator, approved hash manifest for all 253 intended files, preflight that stops on drift/index/additions, post-add check) |
| 4. Correct status classification | §8 (`outside roots: none` recomputed; unbucketed plans: 0, assigned explicitly; historical timestamped counts) |

## 1. Snapshot preservation (`07a76158`)

The s24 stable snapshot at `phase5-results/source-snapshot-s24/` is content-addressed evidence: 691 manifest entries / 697 files on disk, 18850739 payload bytes.

| Field | Value |
|---|---|
| Snapshot ID | `p5-stable-s24-20261217T043400Z-07a76158` |
| Identity digest | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |
| `manifest.json` sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Entries | 691 |
| Native `.so` recorded | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` (8,983,984 B) |

**Verification at capture (read-only):** `python3 phase5-results/source-snapshot-s24/verify_snapshot.py` printed `OK manifest.json sha256 dbaf5a1d…`, `OK identity_digest 07a76158…`, `OK snapshot p5-stable-s24-20261217T043400Z-07a76158: 691/691 files, 18850739 bytes`, `RESULT: PASS`.

**Decision — the snapshot is preserved in Git, not only on this disk.** Commit A4 stages the complete snapshot tree (697 files) from the manifest's explicit path list. A digest alone is not a copy: it cannot recover the manifest body, the differing source bytes, or the recorded binary on another machine. The durable location is therefore the committed tree path `phase5-results/source-snapshot-s24/` at the commit that carries it; retrieval and re-verification:

```bash
# retrieve from any clone/commit that contains it
git archive <commit> phase5-results/source-snapshot-s24 | tar -x -C /tmp/opencode/retrieved
python3 /tmp/opencode/retrieved/phase5-results/source-snapshot-s24/verify_snapshot.py
# expected: OK manifest.json sha256 dbaf5a1d…, OK identity_digest 07a76158…, 691/691 files, RESULT: PASS
sha256sum /tmp/opencode/retrieved/phase5-results/source-snapshot-s24/manifest.json
```

Alternative (not selected): if repository size policy forbids the 18.85 MB tree, create a deterministic archive `phase5-results/source-snapshot-s24.tar.zst`, record its sha256, verify extraction to scratch with the same verifier, and commit that file instead — **only under explicit authorization**. Until such an archive is created and verified, the snapshot tree and every evidence file that references it are **held**; no digest-only claim is allowed.

Evidence files that reference the snapshot: `phase5-results/c2-byte-parity-s24.txt`, `c5-codec-determinism-s24.txt`, `c7-optout-leg-s24.txt` (staged with A4 in the same commit, so their references resolve) and `c3-native-python-byte-parity-s24.txt` (held with the C3 review).

## 2. Exact commit sets

### Commit A — non-C12 Phase 5 source/tooling + coherent evidence subset + preserved snapshot (29 tracked/untracked paths + 697 snapshot files)

| Path | +/- | sha256 |
|---|---|---|
| `.github/workflows/parity.yml` | +97/-14 | `a9aa1f9c7a53d6bd32c3b1537d3bc5a0d9d4919bfc054b21524ee49ceb68c11c` |
| `decisions.md` | +26/-0 | `f1cc7b00a9c06d31f84ded95c24cfff6aac152db724229d79a114252e5b525f3` |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | +2/-2 | `36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85` |
| `memdio-rs/tests/gen_parity_goldens.py` | +128/-5 | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` |
| `plans/phase5-test-mapping.md` | +16/-195 | `4bad6d0c4165e869bdd508161208eaf195a8e3a30236f15c8c21af51cfe56cd9` |
| `scripts/phase5_verify.sh` | +311/-24 | `ba9a9b638f1a54422167ac2cd616c5d0329fd95edd4c7da6230d03e793acfcd7` |
| `status.md` | +100/-0 | `27ebfa32953f22a1f8bb87e89fd8360ecdf154bb8aa3f1f4b0eae0b582adf99f` |
| `tests/_parity_native.py` | +94/-37 | `01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa` |
| `tests/test_codec_determinism.py` | +0/-1 | `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` |
| `tests/test_loader_pipeline_parity.py` | +111/-0 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` |
| `tests/test_native_python_byte_parity.py` | +0/-3 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| `tests/test_parity_native_locator.py` | +85/-0 | `558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22` |
| `deny.toml` | new | `65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8` |

Evidence in A (16 of 50 files, §5): `audit_index.py`, `c1-goldens-check.txt`, `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt`, `c14-phase4-schema-fixture.json`, `c15-parity-doc-set-equality.txt`, `c16-divergence-review.md`, `c2-byte-parity-s24.txt`, `c2-byte_parity-ubuntu.txt`, `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`, `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`, `c5-codec-determinism-s24.txt`, `c7-optout-leg-s24.txt`, `c8-native-green-run.txt`, `c9-no-tolerance-grep.txt`, `local-evidence.md`.

Snapshot payload in A (697 files): staged from `phase5-results/source-snapshot-s24/manifest.json`; the manifest, `manifest.sha256`, `README.md`, `git-info.txt`, `git-status-porcelain.txt` and `verify_snapshot.py` are hashed in the approved manifest (§7.2), and the 691 `tree/`+`native/` copies are verified by `verify_snapshot.py` in preflight (§7.3).

### Commit B — Phase 5 plans records (124 untracked paths)

All s23/s24 Phase 5 work, review and audit records, including this plan's predecessor and the six previously "other" plans, now explicitly assigned here: `plans/review-golden-crossplatform-analysis.md`, `plans/work-c12-audit.md`, `plans/work-golden-crossplatform-analysis.md`, `plans/work-golden-drift-fix.md`, `plans/work-link-check-session21.md`, `plans/work-ruff-fix.md`. Full list Appendix B. **This fix plan (`plans/work-p5-commit-staging-plan-fix-s24.md`) is not in the approved manifest** because a file cannot contain its own hash; hash it after review and add it to B with that hash.

### Commit C — Phase 6 prep (94 paths: 92 untracked plans + 2 tracked)

Includes `plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`, and `plans/archive/CONSOLIDATION-SUMMARY.md` (correction: the previous plan claimed this file was in Appendix A; it was not. Its single authorized bucket is Commit C).

### Commit D — held records (authorization required; not in this staging)

42 held paths: 8 C12 Rust-surface files and 34 evidence files (all `c12-*`, both `c3-*`, `INDEX.md`, `c8-red-leg-scratch-venv.txt`). Commit D may stage them only after the C12 and C3 reviews are resolved and re-approved, or under explicit authorization as clearly labelled **historical failed-attempt** records. It must never describe C12 or Phase 5 as green.

## 3. Bundle coherence and hold policy

- `INDEX.md` is held because it indexes `c3-*` and `c12-*` files that are not in Commit A; staging it would describe absent files as present.
- `c8-red-leg-scratch-venv.txt` is held because it cites `phase5-results/c3-native-python-byte-parity.txt`, which is held.
- **All** `c12-*` files are excluded from A (single policy, no "optional failed-log" exception inside A). Their only path is Commit D above.
- Commit A stages only 16 of 50 evidence files; the commit message and any summary must say "partial evidence subset; c3/C12/INDEX held", never "evidence bundle complete" or "advisory-clean".
- Proposed messages: A `fix(parity): phase5 non-C12 tooling, tests and partial evidence subset + preserved s24 snapshot`; B `docs(plans): phase5 s23/s24 records`; C `docs(plans): phase6 prep`; D `docs(evidence): held c3/c12 historical records` (later only).

## 4. Review holds

| Deliverable | Latest review | Effect |
|---|---|---|
| C12 Rust surface + `phase5-results/c12-*` | `review-p5-c12-finish-fix-s24.md` CHANGES_REQUESTED | Commit A-hold + Commit D only; `rust-toolchain.toml` still `stable`, PyO3 0.29, workflows still 1.79 |
| `phase5-results/c3-*` | `review-p5-c3-snapshot-evidence-s24.md` CHANGES_REQUESTED | held; also stale relative to current Rust source |
| `INDEX.md`, c8 red leg | reference held files | held for coherence |
| rerun checklist / c8 recipe / header audit | s24 reviews CHANGES_REQUESTED | plan documents; no staging implication beyond Commit B recording them |

Vote `v1797491336` selected **A** (pin a supported compiler ≥1.83, e.g. 1.85.0, update toolchain/Cargo/CI and record the MSRV exception in `decisions.md`); `decisions.md` now records `Decision: A` for it. That authorizes the direction but is **not yet implemented or reviewed**, so the C12 files and evidence stay held in this plan.

## 5. Evidence manifest (50 files, status at capture)

| # | File | Bytes | sha256 | Status |
|---|---|---|---|---|
| 1 | `phase5-results/INDEX.md` | 8095 | `d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb` | HELD — indexes held c3/c12 records |
| 2 | `phase5-results/audit_index.py` | 4472 | `9ae47b0ba61cb2c40840bf2d39cb779d2a2ff6231954765d836d7bf7e6a3d716` | STAGE (A) |
| 3 | `phase5-results/c1-goldens-check.txt` | 3003 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | STAGE (A) |
| 4 | `phase5-results/c10-no-pymc-grep.txt` | 447 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | STAGE (A) |
| 5 | `phase5-results/c11-no-conditional-ecc-grep.txt` | 399 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | STAGE (A) |
| 6 | `phase5-results/c12-raw-clippy.txt` | 299 | `2a77cbdc5a00acc6333d2c5d7c4bebdcbf2a9de8321cb05d971ef8e5c72aaca1` | HELD — C12 review CHANGES_REQUESTED |
| 7 | `phase5-results/c12-raw-extra.txt` | 740 | `6c20a80e554161ec758756e6032153a1c5828cf6cea4d6d4ab49e98d7d5f6022` | HELD — C12 review CHANGES_REQUESTED |
| 8 | `phase5-results/c12-raw-final-s23-retry2/clippy.log` | 15542 | `502fc85af097e0db5ffa3fd7dd6b5ea068f66f4723067774ff60a51b1053ca46` | HELD — C12 review CHANGES_REQUESTED |
| 9 | `phase5-results/c12-raw-final-s23-retry2/deny.log` | 12870 | `5bc418263ab96b22f4fb9d198d0dbe39adf57b08cb41a966652dcb0fd1f27816` | HELD — C12 review CHANGES_REQUESTED |
| 10 | `phase5-results/c12-raw-final-s23-retry2/fmt.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | HELD — C12 review CHANGES_REQUESTED |
| 11 | `phase5-results/c12-raw-final-s23-retry2/machete.log` | 139 | `17df39991aecc87a6a60263e0759e8e8d09559c2e7e27fa29219b7bbb7f15a64` | HELD — C12 review CHANGES_REQUESTED |
| 12 | `phase5-results/c12-raw-final-s23-retry2/results.tsv` | 41 | `348e71f1c9ee4a355aaeadb417db7cc06ae66c2c47412763ebc195c0337fca00` | HELD — C12 review CHANGES_REQUESTED |
| 13 | `phase5-results/c12-raw-final-s23-retry2/test.log` | 6549 | `34d0c2f242023b322cdae8eb29078c6b56b5f77f90747bdf68b055b20c69d0b7` | HELD — C12 review CHANGES_REQUESTED |
| 14 | `phase5-results/c12-raw-final-s23/clippy.log` | 15542 | `502fc85af097e0db5ffa3fd7dd6b5ea068f66f4723067774ff60a51b1053ca46` | HELD — C12 review CHANGES_REQUESTED |
| 15 | `phase5-results/c12-raw-final-s23/deny.log` | 247 | `dbdb4f7184b06df6941154d84f64c3587168e24da8ca9759c38f8c217482c849` | HELD — C12 review CHANGES_REQUESTED |
| 16 | `phase5-results/c12-raw-final-s23/fmt.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | HELD — C12 review CHANGES_REQUESTED |
| 17 | `phase5-results/c12-raw-final-s23/machete.log` | 139 | `17df39991aecc87a6a60263e0759e8e8d09559c2e7e27fa29219b7bbb7f15a64` | HELD — C12 review CHANGES_REQUESTED |
| 18 | `phase5-results/c12-raw-final-s23/results.tsv` | 41 | `348e71f1c9ee4a355aaeadb417db7cc06ae66c2c47412763ebc195c0337fca00` | HELD — C12 review CHANGES_REQUESTED |
| 19 | `phase5-results/c12-raw-final-s23/test.log` | 6784 | `7b83fe7c507d02ba1360a65121560cef3bd5cf16872f12e96aed9b4adbd53e20` | HELD — C12 review CHANGES_REQUESTED |
| 20 | `phase5-results/c12-raw-final-s24/chain.log` | 10217 | `22dbdfb3f9c72259088ace86bac3f4baf0d3875c0005085f89ddcd5e433320c8` | HELD — C12 review CHANGES_REQUESTED |
| 21 | `phase5-results/c12-raw-final-s24/chain_meta.txt` | 65 | `01c8c382c93b126c3bd3ac9ae36ab6f0eda988fa5e99bb01952729fb5a6d8b15` | HELD — C12 review CHANGES_REQUESTED |
| 22 | `phase5-results/c12-raw-final-s24/clippy.log` | 193 | `95bb6a8c67dc182ba455447a6b4256eb51c001533cffcbd47248b478d4f01c60` | HELD — C12 review CHANGES_REQUESTED |
| 23 | `phase5-results/c12-raw-final-s24/deny.log` | 3200 | `748467c6627dca92afcbc55b5e76197c3c07dff3fb41814eba566cc467fd6b7a` | HELD — C12 review CHANGES_REQUESTED |
| 24 | `phase5-results/c12-raw-final-s24/end_utc.txt` | 21 | `945901beaa01f3909da7ac855a151f8395563151221a64bef27d9f006236bcd3` | HELD — C12 review CHANGES_REQUESTED |
| 25 | `phase5-results/c12-raw-final-s24/fmt.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | HELD — C12 review CHANGES_REQUESTED |
| 26 | `phase5-results/c12-raw-final-s24/machete.log` | 139 | `17df39991aecc87a6a60263e0759e8e8d09559c2e7e27fa29219b7bbb7f15a64` | HELD — C12 review CHANGES_REQUESTED |
| 27 | `phase5-results/c12-raw-final-s24/results.tsv` | 336 | `7a4bc8de32f36256b224dca99a41c2721fd18ae447c24a959c0884dc043dc1bb` | HELD — C12 review CHANGES_REQUESTED |
| 28 | `phase5-results/c12-raw-final-s24/start_utc.txt` | 21 | `9a0b47db7c12c982e0057cc7f41be277b22b50bafbd0c1c0d566145907661ce7` | HELD — C12 review CHANGES_REQUESTED |
| 29 | `phase5-results/c12-raw-final-s24/test.log` | 6925 | `eb7b0df80996d20022369e6dfb5fc5c2cf673aff7a44e0ec26e3d6a14ffc4276` | HELD — C12 review CHANGES_REQUESTED |
| 30 | `phase5-results/c12-raw-final-s24/versions.txt` | 452 | `ebda38929d08c46f7689df5609b2fb85a0fcca97d7266868ea3a32c39a3e8548` | HELD — C12 review CHANGES_REQUESTED |
| 31 | `phase5-results/c12-raw-fmt.txt` | 3601 | `486f7f6c99f54a3c129d784f40a6bd1be2b9ceab1d9e86b32985ee5d4af6e497` | HELD — C12 review CHANGES_REQUESTED |
| 32 | `phase5-results/c12-raw-machete-deny.txt` | 442 | `515b1d942360819a1c88f3d9535270a3f77b1b53341bb674546fbae4eb8ed764` | HELD — C12 review CHANGES_REQUESTED |
| 33 | `phase5-results/c12-raw-test.txt` | 25155 | `26d539178fb5dbf2b884f0ce8c18c63bc72a2a71543ef306168738fe30ac2ca6` | HELD — C12 review CHANGES_REQUESTED |
| 34 | `phase5-results/c12-raw-versions.txt` | 835 | `797ff188bf786f137089a71e1d07421ba9fa00368f044f877f001ea480e73969` | HELD — C12 review CHANGES_REQUESTED |
| 35 | `phase5-results/c12-rust-verification-loop.txt` | 23812 | `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0` | HELD — C12 review CHANGES_REQUESTED |
| 36 | `phase5-results/c14-phase4-schema-fixture.json` | 9403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | STAGE (A) |
| 37 | `phase5-results/c15-parity-doc-set-equality.txt` | 2342 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | STAGE (A) |
| 38 | `phase5-results/c16-divergence-review.md` | 15496 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | STAGE (A) |
| 39 | `phase5-results/c2-byte-parity-s24.txt` | 4249 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | STAGE (A) |
| 40 | `phase5-results/c2-byte_parity-ubuntu.txt` | 4538 | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | STAGE (A) |
| 41 | `phase5-results/c3-native-python-byte-parity-s24.txt` | 2919 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | HELD — c3 review CHANGES_REQUESTED |
| 42 | `phase5-results/c3-native-python-byte-parity.txt` | 4562 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | HELD — c3 review CHANGES_REQUESTED |
| 43 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | STAGE (A) |
| 44 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | STAGE (A) |
| 45 | `phase5-results/c5-codec-determinism-s24.txt` | 858 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | STAGE (A) |
| 46 | `phase5-results/c7-optout-leg-s24.txt` | 1256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | STAGE (A) |
| 47 | `phase5-results/c8-native-green-run.txt` | 1212 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | STAGE (A) |
| 48 | `phase5-results/c8-red-leg-scratch-venv.txt` | 35134 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | HELD — cites held c3 evidence |
| 49 | `phase5-results/c9-no-tolerance-grep.txt` | 720 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | STAGE (A) |
| 50 | `phase5-results/local-evidence.md` | 17082 | `d9b40b0ddd52a4806bbf4b2fac08794d65549e2ad73f776ca86d0629c30bee86` | tracked — unchanged, not restaged |

`phase5-results/local-evidence.md` is already tracked and unchanged; it is not restaged. The 697-file snapshot payload is excluded from this table and covered in §1/§7.

## 6. Status classification (corrected)

Previous paragraph wrongly listed `phase5-results/` paths under "outside the allowed roots". Corrected categories at capture:

```bash
git status --porcelain=v1 --untracked-files=all | grep '^??' | grep -vE '^(plans/|phase5-results/|deny\.toml$)'
# output: (empty)
```

- **Untracked outside `plans/`, `phase5-results/`, `deny.toml`: none.**
- **Explicitly unbucketed plans: 0.** The six files previously listed as "other" are assigned to Commit B in §2; `plans/archive/CONSOLIDATION-SUMMARY.md` is assigned to C.
- Every remaining untracked entry is bucketed: 29 A paths (including `deny.toml`), 124 B, 94 C, plus the 697-file snapshot payload.

Historical counts (the shared worktree moves; treat these as timestamps, not invariants):

| Capture | Modified tracked | Untracked status entries | A | B | C | Other |
|---|---|---|---|---|---|---|
| s24 plan 07:01Z | 22 | 235 | 20 tracked + 50 evidence (snapshot excluded) | 113 | 84 | 7 |
| this fix 2026-12-17T07:12:53Z | 22 | 247 | 29 | 124 | 94 | 0 |

## 7. Executable verification before staging

### 7.1 Capture generator (read-only; produced the numbers above)

```python
#!/usr/bin/env python3
"""Read-only capture of the s24-fix staging candidate set.
Writes: approved sha256sum block, per-commit path lists, and a JSON summary.
No git mutation, no repository writes."""
import hashlib, json, os, re, subprocess, sys

ROOT = "/home/node/work/memdio"
os.chdir(ROOT)
OUT = "/tmp/opencode/p5-fix"
os.makedirs(OUT, exist_ok=True)

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()

HEAD = git("rev-parse", "HEAD")
BRANCH = git("branch", "--show-current")
AHEAD = git("rev-list", "--count", "origin/phase5-parity..HEAD")
INDEX = [p for p in git("diff", "--cached", "--name-only").splitlines() if p]
now = subprocess.run(["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"], capture_output=True, text=True).stdout.strip()

raw = subprocess.run(["git", "status", "--porcelain=v1", "-z"], capture_output=True).stdout.decode()
parts = raw.split("\0"); i = 0; modified = []; untracked = []
while i < len(parts):
    p = parts[i]
    if not p:
        i += 1; continue
    xy, path = p[:2], p[3:]
    if "R" in xy or "C" in xy:
        i += 1
    elif xy == "??":
        untracked.append(path)
    else:
        modified.append((xy, path))
    i += 1
modified.sort(key=lambda x: x[1]); untracked.sort()

NUM = {}
for line in subprocess.run(["git", "diff", "--numstat"], capture_output=True, text=True).stdout.strip().splitlines():
    a, b, p = line.split("\t", 2); NUM[p] = (a, b)

tracked = {t for t in subprocess.run(["git", "ls-files", "-z"], capture_output=True).stdout.decode().split("\0") if t}

# ---- buckets -------------------------------------------------------------
PHASE6_TRACKED = {"plans/phase6-docs-merge-map.md", "plans/phase6-execution-plan.md"}
C12_HOLD = {
    "memdio-rs/Cargo.toml", "memdio-rs/Cargo.lock", "memdio-rs/build.rs",
    "memdio-rs/rust-toolchain.toml", "memdio-rs/src/lib.rs", "memdio-rs/src/dsp.rs",
    "memdio-rs/src/multichannel.rs", "memdio-rs/tests/byte_parity.rs",
}
HELD_EVIDENCE_PREFIX = (
    "phase5-results/c3-native-python-byte-parity",
    "phase5-results/c12-",
    "phase5-results/INDEX.md",
    "phase5-results/c8-red-leg-scratch-venv.txt",
)
A_TRACKED = [p for xy, p in modified if p not in PHASE6_TRACKED and p not in C12_HOLD]
A_DENY = ["deny.toml"]
A_C12_HOLD = sorted(C12_HOLD)
C_TRACKED = [p for xy, p in modified if p in PHASE6_TRACKED]

EVIDENCE = []
for p in sorted(os.listdir("phase5-results")):
    pass
ev_paths = []
for base, dirs, files in os.walk("phase5-results"):
    dirs.sort()
    for n in sorted(files):
        rel = os.path.join(base, n).replace(os.sep, "/")
        if rel.startswith("phase5-results/source-snapshot-s24/"):
            continue
        ev_paths.append(rel)
ev_paths.sort()
EVIDENCE_OK = [p for p in ev_paths if not p.startswith(HELD_EVIDENCE_PREFIX)]
EVIDENCE_HELD = [p for p in ev_paths if p.startswith(HELD_EVIDENCE_PREFIX)]

plans_unt = [p for p in untracked if p.startswith("plans/")]
def p6(p):
    n = p.rsplit("/", 1)[-1].lower()
    return bool(re.search(r"phase6|phase-6|p6[-_]", n))
B_PLANS, C_PLANS, OTHER = [], [], []
for p in plans_unt:
    if p == "plans/archive/":
        continue
    if p6(p):
        C_PLANS.append(p)
    elif re.search(r"phase5|phase-5|p5[-_]", p.rsplit("/", 1)[-1].lower()):
        B_PLANS.append(p)
    else:
        OTHER.append(p)
# single bucket for the consolidation summary; no unbucketed leftovers
CONSOLIDATION = "plans/archive/CONSOLIDATION-SUMMARY.md"
if CONSOLIDATION not in C_PLANS:
    C_PLANS.append(CONSOLIDATION)
OTHER = [p for p in OTHER if p != CONSOLIDATION]
# Every remaining unbucketed plans entry is explicitly assigned to Commit B (Phase 5 records).
B_PLANS = sorted(B_PLANS + OTHER); C_PLANS = sorted(C_PLANS)
OTHER = []

# self-referencing plan cannot appear with its own hash
SELF = "plans/work-p5-commit-staging-plan-fix-s24.md"
if SELF in B_PLANS:
    B_PLANS.remove(SELF)

SNAPSHOT_DIR = "phase5-results/source-snapshot-s24"
snap_manifest = os.path.join(SNAPSHOT_DIR, "manifest.json")
snap = json.load(open(snap_manifest))
snap_files = [SNAPSHOT_DIR + "/" + e["snapshot_path"] for e in snap["files"]]
snap_ids = [snap_manifest, SNAPSHOT_DIR + "/manifest.sha256", SNAPSHOT_DIR + "/README.md",
            SNAPSHOT_DIR + "/git-info.txt", SNAPSHOT_DIR + "/git-status-porcelain.txt",
            SNAPSHOT_DIR + "/verify_snapshot.py", SNAPSHOT_DIR + "/native"]

def block(paths):
    return [f"{sha(p)}  {p}" for p in paths if os.path.isfile(p)]

# stageable approved set = A tracked + deny + evidence + B + C + C tracked
SNAP_TOP = [SNAPSHOT_DIR + "/README.md", SNAPSHOT_DIR + "/git-info.txt",
            SNAPSHOT_DIR + "/git-status-porcelain.txt", SNAPSHOT_DIR + "/manifest.json",
            SNAPSHOT_DIR + "/manifest.sha256", SNAPSHOT_DIR + "/verify_snapshot.py"]
APPROVED = A_TRACKED + A_DENY + EVIDENCE_OK + SNAP_TOP + B_PLANS + C_PLANS + C_TRACKED
missing = [p for p in APPROVED if not os.path.isfile(p)]
if missing:
    print("MISSING:", missing, file=sys.stderr); sys.exit(2)

os.makedirs(OUT, exist_ok=True)
open(f"{OUT}/approved.sha256", "w").write("\n".join(block(APPROVED)) + "\n")
open(f"{OUT}/A.paths", "w").write("\n".join(A_TRACKED + A_DENY + EVIDENCE_OK) + "\n")
open(f"{OUT}/B.paths", "w").write("\n".join(B_PLANS) + "\n")
open(f"{OUT}/C.paths", "w").write("\n".join(C_PLANS + C_TRACKED) + "\n")
open(f"{OUT}/snapshot.paths", "w").write("\n".join(snap_files + [SNAPSHOT_DIR + "/manifest.json",
    SNAPSHOT_DIR + "/manifest.sha256", SNAPSHOT_DIR + "/README.md", SNAPSHOT_DIR + "/git-info.txt",
    SNAPSHOT_DIR + "/git-status-porcelain.txt", SNAPSHOT_DIR + "/verify_snapshot.py"]) + "\n")
open(f"{OUT}/held.paths", "w").write("\n".join(A_C12_HOLD + EVIDENCE_HELD) + "\n")

meta = {
    "captured_utc": now, "head": HEAD, "branch": BRANCH, "ahead": AHEAD,
    "staged_index_entries": INDEX,
    "modified_tracked": [{"xy": xy, "path": p, "numstat": NUM.get(p)} for xy, p in modified],
    "counts": {"modified": len(modified), "untracked_status_entries": len(untracked),
               "A_tracked": len(A_TRACKED), "A_deny": 1, "A_evidence": len(EVIDENCE_OK),
               "A_c12_hold": len(A_C12_HOLD), "evidence_total": len(ev_paths),
               "evidence_held": len(EVIDENCE_HELD), "B_plans": len(B_PLANS),
               "C_plans": len(C_PLANS), "C_tracked": len(C_TRACKED),
               "other_unbucketed": len(OTHER), "snapshot_files": len(snap_files),
               "approved_total": len(APPROVED), "snapshot_top": len(SNAP_TOP)},
    "other_unbucketed": OTHER,
    "snapshot": {"id": snap["snapshot_id"], "identity_digest": snap["identity_digest"],
                 "manifest_sha256": sha(snap_manifest), "entries": len(snap["files"]),
                 "total_bytes": sum(e["size"] for e in snap["files"])},
    "evidence_ok": EVIDENCE_OK, "evidence_held": EVIDENCE_HELD,
    "A_tracked": A_TRACKED, "B_plans": B_PLANS, "C_plans": C_PLANS,
}
json.dump(meta, open(f"{OUT}/meta.json", "w"), indent=1)
print(json.dumps(meta["counts"], indent=1))
print("captured", now, "HEAD", HEAD[:8], "index", len(INDEX), "approved", len(APPROVED))
print("other unbucketed:", OTHER)
```

### 7.2 Approved hash manifest (authoritative path list with hashes, 253 files)

Snapshot payload files (691) are not repeated here: their hashes live in `manifest.json` (approved below) and are verified by `verify_snapshot.py`.

<!-- BEGIN APPROVED MANIFEST -->
a9aa1f9c7a53d6bd32c3b1537d3bc5a0d9d4919bfc054b21524ee49ceb68c11c  .github/workflows/parity.yml
f1cc7b00a9c06d31f84ded95c24cfff6aac152db724229d79a114252e5b525f3  decisions.md
36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs
7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a  memdio-rs/tests/gen_parity_goldens.py
4bad6d0c4165e869bdd508161208eaf195a8e3a30236f15c8c21af51cfe56cd9  plans/phase5-test-mapping.md
ba9a9b638f1a54422167ac2cd616c5d0329fd95edd4c7da6230d03e793acfcd7  scripts/phase5_verify.sh
27ebfa32953f22a1f8bb87e89fd8360ecdf154bb8aa3f1f4b0eae0b582adf99f  status.md
01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa  tests/_parity_native.py
e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e  tests/test_codec_determinism.py
ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0  tests/test_loader_pipeline_parity.py
1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379  tests/test_native_python_byte_parity.py
558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22  tests/test_parity_native_locator.py
65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml
9ae47b0ba61cb2c40840bf2d39cb779d2a2ff6231954765d836d7bf7e6a3d716  phase5-results/audit_index.py
68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739  phase5-results/c1-goldens-check.txt
311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c  phase5-results/c10-no-pymc-grep.txt
8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e  phase5-results/c11-no-conditional-ecc-grep.txt
8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb  phase5-results/c14-phase4-schema-fixture.json
5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df  phase5-results/c15-parity-doc-set-equality.txt
f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da  phase5-results/c16-divergence-review.md
4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12  phase5-results/c2-byte-parity-s24.txt
f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd  phase5-results/c2-byte_parity-ubuntu.txt
8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b  phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246  phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41  phase5-results/c5-codec-determinism-s24.txt
7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58  phase5-results/c7-optout-leg-s24.txt
49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f  phase5-results/c8-native-green-run.txt
a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d  phase5-results/c9-no-tolerance-grep.txt
d9b40b0ddd52a4806bbf4b2fac08794d65549e2ad73f776ca86d0629c30bee86  phase5-results/local-evidence.md
f627d82b36ad75bb8bc0558137191f8e331bf379949c9ddade5e8e911dcc1100  phase5-results/source-snapshot-s24/README.md
0546323acb24d0825756b8d504993b923d8e676ff7c6298f18692d46a4f525b1  phase5-results/source-snapshot-s24/git-info.txt
84dcb8e3ea4815f98620717f145dab74dfd38da2c9a1e5a60a3abd85200ea264  phase5-results/source-snapshot-s24/git-status-porcelain.txt
dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91  phase5-results/source-snapshot-s24/manifest.json
59cb704ff6ea8f5b472f491889869a0e8574c735fa2991ab81a53ae3428d2619  phase5-results/source-snapshot-s24/manifest.sha256
674baa95ef296fce2bf5d4c139dfe9cbe556dc361714694d38ae35f774bd0eea  phase5-results/source-snapshot-s24/verify_snapshot.py
965f79fd54d6d43eba10c6ae73dc6ac35fc6c1850690d86d7355553d8fa15552  plans/phase5-ci-capture-recipe.md
d897c4b84555bc106c0b05ce3d494ddc373f88d4c408dd6d0beb455f3f8d2a00  plans/phase5-ci-workflow-audit.md
120e200a01b1de87468781a5b03600c8fb28efe8800eeb8c3e8b361dbda6eb45  plans/phase5-index-task-report.md
fd74ac272db6b5c1e0021b71e28877165dc3d9c1485afd4196ded0c0358da61b  plans/review-golden-crossplatform-analysis.md
94404add0f54239c08abfb8f2f2194f3a73817b8b5ab53fe8abf797b5ea8b263  plans/review-p5-c1-c2-rerun-s23.md
ebc5e3a1313b144ff66f777e0b4aae68efcfa0ee754171bcd51afac5234b3f09  plans/review-p5-c10-c11-c15-verify-s23.md
f5954ed4f00358f71efd32870da3f9b44513e8cbdc504ab75f8e611278e524c1  plans/review-p5-c12-finish-fix-s24.md
cce5a54eb772ce153fb6ef5142d41baffa6b68288f0d5670655deecfad6401f6  plans/review-p5-c12-finish-s24.md
693d6fa96774595a44f76949ba89701897b9bbeb5bd8e9c98e55165e9ec5b09f  plans/review-p5-c13-script-draft-fix-s23.md
9c0d32a631e00916d06faf74a21af0d1fc8fb7af0ed0c42b9533fd816e208447  plans/review-p5-c13-script-draft-s23.md
cfe086a6eba7451a23613defe517dc447474024f4a7558663e3b225305601013  plans/review-p5-c14-command-check-s24.md
8e05af1953f83e79cf9fdd5b14739b3ec93be380b66060bb2fc624cc4c01e634  plans/review-p5-c14-command-repro-s23.md
b47c008144e08060fca71cee962934420a5233a3152d86a6e45e5f5dec7e9ba5  plans/review-p5-c2-ci-cells-plan-s24.md
bd200c69a7c298c3101e8c0c12bb9796c6dea26ca8f73fef37209d0eee5ae5ab  plans/review-p5-c2-snapshot-evidence-s24.md
45a92d8534a74a2852d97b4bb08d0756abcafccec986038c715d3045d0b009fd  plans/review-p5-c3-rerun-s23.md
884169847178847d5d7fea5a158ecd64e2d6a6e899d1a3779d02b8d7ee362142  plans/review-p5-c3-snapshot-evidence-s24.md
fb242d34f2bcac1abf89b8f745b1188292d7335392770d43ec97ddacb09642f4  plans/review-p5-c4-c7-mapping-s23.md
9e7fa8e178e73e7a0219ea5fc4a2c0fab2e4a7fdbc58a142ea4c1a613fdf8ec9  plans/review-p5-c4-evidence-s24.md
8547027fbe49641970bc7ec0de48a604fbf6aebedb431d1ed09f2e5365fefda2  plans/review-p5-c5-evidence-s24.md
40ce6986ec1834f20dc6d6b0cd0f2a706e649ac6f0dfea99831343e65504ca03  plans/review-p5-c7-mapping-verify-s23.md
01d82ac2f00d163623d29135e7bde23d4ea61ceef501a1b6c0fc4ad12a486227  plans/review-p5-c8-ready-check-fix-s23.md
15ca95ab98435b64682b9d49bff985e19f2b71431ef29f8a629700809a0d4ce2  plans/review-p5-c8-ready-check-fix2-s24.md
7abe69012be1b13679401859cbbc1b3b6be81af0678a79a0f3760be92302b659  plans/review-p5-c8-ready-check-s23.md
c7804ffc2c13c20ef4abb39b64e7afb5e8d8d93dcd17576dc9dc33d2f4543abd  plans/review-p5-c8-rerun-s23.md
9c5d7cc46056f9217bf7991ad22b5615db0a7eb2741a594a2c30afabb91ac93c  plans/review-p5-c9101115-audit-s23.md
6e6df8ecf303880fcaf86146c405917dcb99298ee2a2f386ee62275160524fb1  plans/review-p5-ci-workflow-fix-s23.md
686f6117ab8a187d26afd94bde944ad3f587a97fa1dde20319e1757a455135a7  plans/review-p5-commit-staging-plan-s24.md
75ffd5ba7581e0b47cf28b052a42e0eece260cb9ac601617b0471dedfdf311ce  plans/review-p5-evidence-c123-s23.md
2c9f59cbddecb4f8e1d8d7fa0fcd1cca55b584ac5c701d80371eaac85278f53b  plans/review-p5-evidence-header-audit-s24.md
63a7d9281ecf24c1341e98d0e77b23b8f5cd69142565081a3dbf7ce7c71c6574  plans/review-p5-full-validation-rerun-s23.md
74e0c1e104eeb17914cfd116a803dc5e66bb91a6d3dbb3c8a44d9fb133ab2026  plans/review-p5-loader-native-test-s23.md
3683036039de63c73f7eb7e914c9450e223e830628c6b28e7f9363a7470c77d6  plans/review-p5-rerun-checklist-fix-s24.md
bb47384a9b48d6cb24ee1b78e0bb319bee7daec8915cd5555284346642393513  plans/review-p5-rerun-checklist-s23.md
ae7754005dbe047986b239bdfff2d980b033922be8b49e5ad7a0c04c01f69f0a  plans/review-p5-untracked-classification-s23.md
2465298d2c73468e63e761e87623d4a15f22fefa0eb6c3082af250a4e93a1cfe  plans/review-phase5-ci-audit-correction-s23.md
47f5becb61ae041373f6a90e52f6f700c61022d15f9cc5da827062ce3a2fd295  plans/review-phase5-ci-capture-recipe-s24.md
625325bf42e6387ca09a953dcfe1eae4e9403eb836f957b85d06dc9c8808ca25  plans/review-phase5-ci-capture-recipe-session21.md
0439a46c38fc9de0fb51f6040fc1ffbca692814640fce2affc2b08c53922e169  plans/review-phase5-ci-workflow-s23.md
5286e967f8d5df987d51aaaf06fa7fadb7b66d35f66530ea5931181ed1df4674  plans/review-phase5-exit-claims-audit-252f3df8-session21.md
e820b53ce319433e4b9435b735d27bf571e277b5464a95974b60834c2ea3ba0b  plans/review-phase5-golden-ruff-fix-s23.md
95fd72755c6a785d5d4fa3163d151722291343df36d364a4cfebc123a342817b  plans/review-phase5-harness-chunks-session21.md
8c21131e6d3a8d676007eafd27daf46456e1d8fac84d8e434fee6a8b071f8e75  plans/review-phase5-test-mapping-session21.md
0d3b49e8267f66d5494b9702d42a9bd4b19fe7b14ec561794a79bb36e3be8fd7  plans/review-phase5-verify-scope-session21.md
2a44fd7e4cc0cfcd189abcd3043c113db77698b44b515f333bdd7ee5c2bbdfcf  plans/review-phase5-wording-s23.md
cecc9ebafbf06ba7d2e245122a95b1c66f7d54ebbe9dff631d993c479131970d  plans/work-c12-audit.md
d0d29cb9a4aaf858b563ee907da2d89d7866bc559759a4e3b853c71ff3913b4d  plans/work-golden-crossplatform-analysis.md
24e45181e437091604d395073193c1636e95e5d17086fd246a8c4b2b1bbac103  plans/work-golden-drift-fix.md
80e2d8add1b1f7a965297d73755a12bc1631d06c36ea0e241edc801be3cfebb5  plans/work-link-check-session21.md
daf14da30daa3655256cc8f1a503cb4bcbc10ff513eb142955adbecbf0164e82  plans/work-p5-c1-c2-rerun-fix-s24.md
91af6f68413cbb7d2e74d81af5e9423812766abecb25e8d96ed224961fccf173  plans/work-p5-c1-c2-rerun-s23.md
a02b99e04ba42432460b885cdd20f3d21fa19a506eb2f9691e78f9c84c78fcf3  plans/work-p5-c10-c11-c15-verify-s23.md
460e6b0736b14f14cf9edf4adc26e1d98dcdff8b5d5d725c9249f6a4e6006c7e  plans/work-p5-c12-advisory-disposition-s23.md
9b61455e357f05c675c5cb411445ce9357662ea666aaa07c4eeccdebaae02d62  plans/work-p5-c12-evidence-review-s23.md
a942ecb7efbded4e0ba257aafcc2729f9f97dc9126e6d05bf84d1f0e1d643e0f  plans/work-p5-c12-finish-s24.md
6c00d661f5c1b18353d8ac328ef3a8b38d2bc573569ae0f9b8f7115a099c530f  plans/work-p5-c12-loop-final-s23.md
ab42e1d4f4abbf7fbc6d8a842a42a5706be30348ff90ea17f5cd0fdb11a75cd6  plans/work-p5-c12-source-s23.md
2f0b1b755632afe5cb4020cd4b29fb4cba06d4e48d4917d8b3d938861c2f2d3c  plans/work-p5-c12-tools-s23.md
82f5ec37453e19751cc7a956e0dcba902cb4b5f8cb923e524a583a3b7f2f6062  plans/work-p5-c13-access-s23.md
59b1be1d855e9c910ebe5e403708ad839461b8952de026bae7560829309ca7b2  plans/work-p5-c13-prep-s23.md
df10cf341f7072dfda986f7948e2f0c248f0a3bc937d48581dd20e6760c700ea  plans/work-p5-c13-script-draft-fix-s23.md
76d13c83349666a808554687bc1ace9e6910d19c8a7fc93dae922c86343ede1d  plans/work-p5-c13-script-draft-s23.md
e1a1c1053eab07cc14f8eb91402667dab9dbe6fca2a690f60712bcb89d518e02  plans/work-p5-c13-script-ready-check-s23.md
81fc1d44b9ba4ad88b89ec2be65e0550a7212e253f09e0bed1f9e6a7624e3fba  plans/work-p5-c13-status-s24.md
e64a1b72919899dafd46cba6190c93fd9100e078e090f0cbcc6ce2bc98d807e2  plans/work-p5-c14-acceptance-note-s23.md
6ada4565cbe325689338df4cc64f1e16fb64ac5805e4268b2f57461b60ce71b3  plans/work-p5-c14-command-check-s23.md
91abf5c6481891db408708926b43b71131a6943d16ff53e214952ec5755535e2  plans/work-p5-c14-repro-fix-s23.md
85a49711b222d19c0104969f57940c677f0e512f7ea43c47fecd9e77beaf3749  plans/work-p5-c14-repro-fix2-s24.md
404800cc78c50c8fce0f84a3ce0e47f5fca6a0af3985a993d26531a40a67355f  plans/work-p5-c14-revalidate-s23.md
1a42fcbdf67fd4d2df2d82bffdf4754a294b75626cba6422c712e563c364bdd4  plans/work-p5-c14-s23.md
ffdd7509321d11a64c0ea52f5be3b800e5455b3071c7063161ea8ecb5179b462  plans/work-p5-c2-ci-cells-plan-s24.md
8f5814b23abd8138a02797b210fc2b1391b16951e40e5346ff6bd80026bdddfd  plans/work-p5-c2-snapshot-evidence-s24.md
5b46415ad8e0cb269007f12e007590708d62c2e63ee0f9905615edb5cdea99c0  plans/work-p5-c3-rerun-s23.md
77b589f17877bafe0673d301beea7f9854716735870c806af240cfd4738f42c6  plans/work-p5-c3-snapshot-evidence-s24.md
9c67491912e68da9ab1d1b5a6722f8662d2833acf2650c5f7e8b9d3863a797df  plans/work-p5-c3-snapshot-rebuild-s24.md
38c2ef83d0393a17d1cbc99754f625ddc299c2ae76778ac479a5dc88d2e33a8e  plans/work-p5-c4-c7-mapping-s23.md
4ed47de9dcbc34d0a3a051bcbfd33f01fadc4901897c94164cbc9ba231791856  plans/work-p5-c4-evidence-audit-s23.md
97411c9b48a1a88b73282a787076e0e6aaa1110cafb2ce3dd966ccfec6858031  plans/work-p5-c4-evidence-s24.md
82acdfb36c8ac2c4b23af192cc154bdc1aa2eae14c8ac238704ae7e9e1f60023  plans/work-p5-c5-evidence-s24.md
08abd559019cd7e79f24eac82a163634f638c4d2e24285b99c49a06b0f8b78ec  plans/work-p5-c7-evidence-s24.md
b5204a93e94ca6b87d873b17e010f6e3eef23da909aad638d19e0fa18dc71189  plans/work-p5-c7-mapping-verify-s23.md
14c5f3a59c26f337d7dc0cfa507ba997b39546ec00d13b8af0079e992f27a8e9  plans/work-p5-c8-ready-check-fix-s23.md
14a335d152f06cb7f7e154c623b26250337b03b14a8d6ce96eb3629c342f4b93  plans/work-p5-c8-ready-check-fix2-s24.md
28e5a2fcaa97fda6a182e9553c35a52df2f509247d70ca58f9a2f78b849bc8e8  plans/work-p5-c8-ready-check-s23.md
68b32effb8e6c427cfcb9ae2963208973a95fd84dfb479e733770528ceb1b27b  plans/work-p5-c8-rerun-s23.md
e25e6073273a47a99d23e1c8557c3fbcb8a21d73fdc033e778070c0864055fd7  plans/work-p5-c8-s23.md
7d32e0b7cb815ec5370fb1ee952b0fe35e4c141385477de300238c4e50aa4c3f  plans/work-p5-c9101115-audit-s23.md
84ef42c3fda1484545cd3a3124b9298829b0dcf7c451fd0b68232f653aa633f2  plans/work-p5-ci-audit-correction-s23.md
9b9f88f3b63c9d0ac03b2035f8c6ef213a19a0db7d8bb017029a575ed43e74cb  plans/work-p5-ci-capture-recipe-audit-s24.md
d2212143c6161328cc96845ab0d3436eab2624d81cf90192078ce9eda8db5bee  plans/work-p5-ci-workflow-local-verification-s24.md
6b90861943b2552287161c5e21d863af850d840089e1f46fd6cbdc30716e0fba  plans/work-p5-ci-workflow-yaml-fix-s24.md
5a86c6753284d2f57f3eefa9a8c31265d408f11de692bed51118bd0b3c525963  plans/work-p5-commit-plan-s23.md
50e8883d4ff834a2050d527a17da7a953a7e35e978b72a27c35e10999153e055  plans/work-p5-commit-staging-plan-s24.md
b6280ea4c1ccc73849f65aaf1c798f58d6c7e2f8876ca875efaa4cb1d3204597  plans/work-p5-deferrals-note-s24.md
c926af6e35c9eba439da4ab8558592a7ef1ffc66d6616628722f9895736878ab  plans/work-p5-evidence-c123-rerun-recipe-s24.md
4d048f9c8ea6056c0c41d6f840a291f6fda62e523aaf563b5a8f255fc45a2df9  plans/work-p5-evidence-c123-s23.md
ea03d284a6347234f71d8428cc1eb58ae06340a0e70e77941c2ca3cf162123bb  plans/work-p5-evidence-c7891015-s23.md
38ecf1f5d90a51bbe197b096dfef6467fd8137003298c9bad376d987c3ad431d  plans/work-p5-evidence-commit-manifest-s23.md
5250b5df2d815f9f9f2c2bbbb76ce88173d80ca9264cd44b6e17e07656c64e10  plans/work-p5-evidence-freshness-s23.md
2b8235f90f24d70f3e7506b5d0512c74cbee4a63951055ed487f257140a55487  plans/work-p5-evidence-header-audit-s24.md
1079570c4f74bb023cf9f41f177eca8288a7226ee4405d988a6d993a9ff4f5de  plans/work-p5-evidence-presence-s23.md
a167ba6a9d686e56d250530846ca0bd0da5e0a4681f632da476f53a465602515  plans/work-p5-full-tests-s23.md
fc8c3749cbf2902b5673e6cd4cc35f9bdc0c7bb7344dba3314f52870afee9aba  plans/work-p5-full-validation-rerun-s23.md
540a7d99041c72610228dce015d50535250e24fe2baafc76b77fd58002087bb3  plans/work-p5-golden-crosscheck-s23.md
d2fc68807e41931dab04813f76156c17a52a0de7ef2798018ebf04358b7048c7  plans/work-p5-golden-reapply-s23.md
08df4f9cd0243cfcac036bd4871eef55ea1d9c0313d14f1ec978432fd6cadeef  plans/work-p5-index-sync-current-s23.md
4a617b599b808f7663513a1e25324ff725bd045080177aad0eb7fde63a7f5a70  plans/work-p5-index-sync-s23.md
b2207d1de2dd6166feb84266dd70447567fa6d769e513eb9dad0cdd3151b612f  plans/work-p5-loader-native-test-s23.md
72d5f8ab68328b19281bee6b7f0244f5e1815e091ad36bed309a787937c04af6  plans/work-p5-native-locator-s23.md
59306dd242c164dc7feff180210cf507c72d3909698f8f5d9473384ce657533f  plans/work-p5-parity-collect-s24.md
3b760072aedb5b58b2100311f2b25760198edd38fdb5bfe7823adfee152f060d  plans/work-p5-parity-wording-check-s24.md
7e92ddd0eb6c014f9af8d80dd35297ae2617787d990054d401d7a3d79d8cb137  plans/work-p5-parity-workflow-s23.md
22d97e7a18cb42cdf675188cfde71c4710f25e1024ad7f263afb70cd3c832d70  plans/work-p5-rerun-checklist-fix-s23.md
55f06f0516559c36b7b4947c89aed9bbd53a008853ac436c2c9a15a03be2c684  plans/work-p5-rerun-checklist-fix2-s24.md
1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7  plans/work-p5-rerun-checklist-s23.md
4860230473cee7ad495cc57b840970723edab0b5e8ddf2e7180bf596ff491661  plans/work-p5-ruff-reapply-s23.md
e977f82adbc8ba73c4074ea903a5d8707846479099537dec4aadaf6e8f95cdfa  plans/work-p5-rust-warnings-reapply-s23.md
38a04c8508b3def0f4073d83a3149721131476a8b3890ea54e3c027f6cd1c558  plans/work-p5-source-snapshot-manifest-s23.md
8f0c654897d3c74b8b1db0128ff73d264a5d8f705eb1ffff8c9737454facd951  plans/work-p5-stable-snapshot-s24.md
7ef619280a05bad6cbfdb2aad19e029caa3c5d81b2d990133c999bafa3dbb574  plans/work-p5-test-mapping-s23.md
8da261e6a10b04636f9dfa393e2009e708a78cdafb3dc78aebf81cbb5a4aed6c  plans/work-p5-tool-versions-audit-s24.md
56397318641786876c898c9f4009dddefd3deb467029a6284b55fad7808787d7  plans/work-p5-untracked-classification-s23.md
2a43aa0d1cd692d6d47d68798e7d6813486ba92095bb837a9dae349039e9621a  plans/work-p5-verify-script-s23.md
c219018bf8a1689dc4ba7e9a4e05a86ceda03f9d3f87e8d5f0484dc16bc1afbc  plans/work-p5-wording-audit-s23.md
bd3ea1409cc41ed2427e2c7060df720468f778cd6fe4ccc507205601205ac324  plans/work-ruff-fix.md
10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922  plans/archive/CONSOLIDATION-SUMMARY.md
152012a325f6510ba3f447933eca6dd9cb0807c1943ee593265742bfea2c99ee  plans/phase6-archive-summary-prep-s23.md
1c9c2d3c1c2adc8d57ffe4562856555ac99bcad824e35eef565146b3ff3265d5  plans/phase6-c1-execution-checklist-s24.md
73517adf16ebf3d74f35fd0159120dd059c659b411b50b2c55090433cd0d1e32  plans/phase6-c1-prep-s23.md
e3d54c6887b05c8e680f6410b53a72bb77b81805dae9ce535ae38fef5b08d000  plans/phase6-c2-disposition-analysis-fix-s24.md
d9a42a24b8eeb9ea05f3aa9097bbee000e3a1bca43db2a0ac4ec20a42956310e  plans/phase6-c2-disposition-analysis-fix2-s24.md
0954b13ba2ac81aef992c38e8576c6dd8858019c37836e84d214889def0ba6f6  plans/phase6-c2-disposition-analysis-s23.md
494238d3c33340f1ec607e886157ea961a357cb56106f9ed22d9631375933a14  plans/phase6-c2-gemini-ref-audit-s23.md
d75389634d20122e4e029619ff0b98b46155f2eb50449aa1aa2485a89fd7055c  plans/phase6-c2-mem-dio-issues-ref-audit-s23.md
439de0a6d94217df7ccdb47b7e430d9ae0f1b84fa7f3086ee7c0ad5745653545  plans/phase6-c2-q1-gemini-options-s24.md
7eae92316934dfe23498528263e0e120cfc9b20a538d5d75ed49eb3edbdce281  plans/phase6-c2-q2-memdio-issues-options-s24.md
dda8788f1649d213926c7517f28efb3f1bdff7b0017efb8d76671a68543a0071  plans/phase6-c2-q5-perf-table-options-fix-s24.md
5c30a5bf9807b77c41cabfa99a3c9491e299c68998afcf654b564122a2b3bb38  plans/phase6-c2-q5-perf-table-options-s24.md
43bbb12ec15cc83b3402514fb093270dfe3d947ba5892c1c6eb8529ec0273406  plans/phase6-c2-rulings-brief.md
74fec6a539424b26853b62bd0160391d6720f8aa703f0b68763bf507ce24b4f8  plans/phase6-c2-vote-prep-fix-s24.md
4e75419746f02f35990baf80a386f05f77383999f3c99d3fe14a38077d91d27d  plans/phase6-c2-vote-prep-s23-detail.md
6208ace47b50b9040972895fb46c8261c468b427000af6512ade24b5810c7a12  plans/phase6-c2-vote-prep-s23.md
add0875dc3f0313027982d3d0c47fd9421625761dbaf2dc119b34acaa30266da  plans/phase6-c3-execution-checklist-s24.md
513ca1e32286c0195328f7458213b7843ef8ad9bddc539c352a9c1dd17f053c3  plans/phase6-c3-live-inventory-fix-s24.md
90cb1f7d4e1fc22949ff3d66e9b74981bec7ed4cf20afa85b38d91dff2437371  plans/phase6-c3-live-inventory-s23.md
1e34c75d615649b1845330d807d02c743436baaba160cecc254b8dd4263142c8  plans/phase6-c3-prep-fix-s24.md
a7dba37963e0e881e2b78973e5c4bcc527f10f33caa146caf3bfe4c5ab0300cb  plans/phase6-c3-prep-s23.md
17d859ba603832c5e07fcc392d865b2a82a55de9799c6b235e172b2a31b199bb  plans/phase6-c4-d5-live-map-s23.md
c7d7655c4d21519b60d36b41016231ca75321574a84e80529c09fd0c96c736c2  plans/phase6-c4-execution-checklist-s24.md
2682c9694a13b1ec8b9b9df1913a51c03850991ba0cebabc6ff4c070f8528e94  plans/phase6-c4-prep-s23.md
6e382b84acb18d8921bbf286c0577f3fb5f19a8ee9dbed30b7e4cca863ee5d8f  plans/phase6-c5-execution-checklist-s24.md
409e11cdbba34285e2286429b67e2e20a2f834f221d1331b6aa2ea9ee0953b40  plans/phase6-c5-prep-s23.md
2f94b206999b6c4f6fd79702a4788cf5331d282d9a09e7eb3ccb2f606cd7228e  plans/phase6-c6-checker-fix-prep-s23.md
001cc3c83356a9169c678d7ec969ec2ca9d7566dad34cae7921621e505ff35d8  plans/phase6-c6-execution-checklist-s24.md
c9da6ba8669acc6438f7b670c21c002944796a93b737f31275f3f09e872b230b  plans/phase6-c7-deferred-plan-s24.md
87cf234e47a012942bd50b71170337b286746408536ba7e72a32d81ba6799774  plans/phase6-dryrun-path-audit.md
c05d3d7b26a6836084b4056b904d8e6d75e07931e558e2e5a9c67e980b8e7bd0  plans/phase6-link-baseline-s23.md
9f22f0c437644aee0fce0bc887c6bcf45abfb5d6abe611f81bf5a863918df2c2  plans/phase6-link-checker-audit-s23.md
c134fa4e47dbd85b032f5e56806bca151055dbf93a32d2919c04aeded86a2b41  plans/phase6-link-fix-plan-s23.md
fce8f25cf7a20adc7b4c2f71dee54b4a6f2eb95182753f4bc9d86003d96b8a5e  plans/phase6-readiness-s23.md
458abf2db3d67fbc8188339d7ed6f144e8310d57f4bcb0bc6afc54eba15fcead  plans/review-p6-c1-execution-checklist-s24.md
2d0406c41a4d5130d9dbd77291238a2b58ca8e0be82be8336add45b551b4ce10  plans/review-p6-c2-q5-perf-table-fix-s24.md
fffbd0293dfdaf9ecd9bb113a942f125393d50330ffc2ca37a5b086a30839353  plans/review-phase6-archive-summary-prep-s23.md
fb971ba07fd95def1228f34f43705bc0b7c960b5571af6c8083e8a76336f2c50  plans/review-phase6-c1-prep-s23.md
d49505dbc320042eb83509211759263652ecbef5164579994bf80e816c66dc3f  plans/review-phase6-c1-readme-ref-inventory-s24.md
d6263c57d6719c65e0e611db45a22be6f1f1a41af86860164f742acf18636fbc  plans/review-phase6-c2-disposition-analysis-fix-s24.md
619decba22fc06215725e4c7240ae536fce27aefaab811de0361b6d484f5ba55  plans/review-phase6-c2-disposition-analysis-s23.md
f8fb7cb84d7415ebf6adca7fee26e43c5db3610134d4d2a890eaafb62b41d2ba  plans/review-phase6-c2-live-check-s23.md
afc3b7761ab327023bfec8811f7aaf7e97bdc93f4eb520811852f93b07692392  plans/review-phase6-c2-q5-perf-table-options-s24.md
240224e5f6348d6eca4f3f63ed74380b8c45a085be0e5a6f4cf4d8c6a9bfa4b4  plans/review-phase6-c2-vote-prep-s23.md
b3e25c80faded121a2a444b9ac8025e31493468115434477b11d91da212bc713  plans/review-phase6-c3-live-inventory-s23.md
e26a291384a333a970af40a4bee2a6ba74298350ec3caa447e514f4d91a2624c  plans/review-phase6-c3-prep-s23.md
b6bef1d4a8ba18ff360f7de19ebbedfb4ef855a1fcd1e5e96d556df095351c73  plans/review-phase6-c4-d5-live-occurrence-map-s23.md
782a77ae258448ccbd503836519655172eceb94a4de8c5051847286a85a35952  plans/review-phase6-c4-prep-fix-s23.md
0c656577a79eb411f4427aed8820ff88f688caaf9af9cce4b1ad39f1aefbaf26  plans/review-phase6-c4-prep-s23.md
1650c96680654ea79f8ef37c50ff790cfccc99cbae3737e2089f2e71be603d9f  plans/review-phase6-c5-contingency-audit-fix2-s24.md
b3cea6b61eeed5f959113242a9eb39440c1f10a2653d0579cf914b440dbb3da7  plans/review-phase6-c5-contingency-audit-s24.md
385f9cba7f270f39e029d0d2fc1462675c0fd3421d6ed6324e42899af68dc2e9  plans/review-phase6-c5-execution-checklist-s24-findings.md
2f2f8c76363db49f8bc1a34a1a11f29d660f21971238896858ab1f928d34a353  plans/review-phase6-c5-prep-fix-s24.md
bd7bb32ef8b0b2e249dc02ea1ed00eb6de7214fc5842a558884a5a1ab0df2cf3  plans/review-phase6-c5-prep-s23.md
cced4d1b5daad9f67b09041bb6efd77df133754503f549951ad6672743a591d7  plans/review-phase6-c6-checker-fix-prep-s23.md
322ec6d2e6b7a76b1ae6f7354fce415eb563d0cca8ca285a7a0f9d3a90d73d36  plans/review-phase6-c6-execution-checklist-s24.md
5db18035f990757e6ea37b097c68866d6dc60e3c696be29830f3859872c41a18  plans/review-phase6-c6-test-matrix-s24.md
694479324a48e8d8e7bd1c1ee30c78c3f1fa260611b6dcd9c65e111ac1e34a7b  plans/review-phase6-c7-deferred-plan-s24.md
1e1e188bad0605bb7b7fe9e991bffb6964637b90ffea82eb9af13f24045a9290  plans/review-phase6-execution-plan-s23.md
8ab8fc0f257e419191d2bec8dc719cc35564964a5485a9f335f7672c10a29f0e  plans/review-phase6-execution-sequence-s24.md
599b6706e479c420799ae560a99ecf15f42ac43eaaf39444b4c4a8b34707613c  plans/review-phase6-link-baseline-fix-s23.md
f0da3bba817e521154df103f61436b546023de2ef1f09b6d140e26b23811a376  plans/review-phase6-link-baseline-fix2-s23.md
a885286ab545e41210eaa6cf6f6a4bd9062f88fa489fc037e0d9dfeb11171a86  plans/review-phase6-link-baseline-s23.md
4116cd0756f22594d6889c270ed64f66b155c3f9834a85062365224321700df3  plans/review-phase6-link-checker-audit-fix-s23.md
bc9a051bdc194f40ecf9d330d5c234b017c802b68abd6a6732187fcadf7b8177  plans/review-phase6-link-checker-audit-fix2-s23.md
0a7fee964c58ab41c38f35be8c4ff660f700ce86e586d050ca80c749cc0c4e61  plans/review-phase6-link-checker-audit-s23.md
ef9914005e6101b94ed3f6f7ba6ccefd18ecc033a2c78e8c00128d81d006f767  plans/review-phase6-merge-map-fix-s24.md
3f9163c0081b65c52fe95accced93f9267238866f245495e0cbedb5fa724c490  plans/review-phase6-merge-map-fix2-s24.md
7cb0aac4c42f009d08f28d49276b251d263f00c78c8e8af5c72a55d5604415ec  plans/review-phase6-merge-map-fix3-s24.md
92486bfd745c5cb2780e16bd07da5621fb7d1723918892b42a54a9914a0ce0a5  plans/review-phase6-readiness-s23.md
0c8d1ebf1383cbad05890668946416560f7f3d60b018ad560fd92ef58a115c75  plans/work-p6-c3-recount-s24.md
84b3454c0edf492b08df8072b6a5ee55dc22167830f046600d37e908f6490b21  plans/work-p6-link-baseline-recheck-s24.md
87dc8046ad1f1806880ae9756b1e99cf7a3f053395ca5bbf3e971e080c145d34  plans/work-phase6-c1-readme-ref-inventory-fix-s24.md
2a09acde38c7c2c8525b4b387bf411279a73ae926974b049417536fd5454666e  plans/work-phase6-c1-readme-ref-inventory-s23.md
3ef443bffb31a7026faf69f3280a0ff2fb8c8b7c18a989ff4fd407133068a446  plans/work-phase6-c2-live-check-s23.md
6bdbf579e7a9dbe00f8127d37aba3265829b2ea2bc2ff2bc78cf1326a4a18a73  plans/work-phase6-c4-addendum-draft-s23.md
cb64e487e3baea2e0720bf1e74823378cff5ca978c54c180e8f6355ee9515ab7  plans/work-phase6-c4-d5-map-fix-s23.md
d0d593442f319d0824f9eeadb944440e4598373824666d3da0fe297e3f8fe0dc  plans/work-phase6-c4-prep-fix-s23.md
4460294d88dad0af2d99d3791a4ccb98dde54185303c62717657c15acb60e141  plans/work-phase6-c5-contingency-audit-fix2-s24.md
2cc1574dee590da055c2ddbff569e33b777c6961d505966e0c4d649f5367ba95  plans/work-phase6-c5-contingency-audit-s23.md
6c1f211364a65fd7a81d952ef2de7ce9b4704490ca3b4f29839d8501d9007c38  plans/work-phase6-c5-prep-fix-s23.md
c13fb77fd2e8a43827d374549726c1b81a3cd1a7204e9ff93b063baa2a14a8b1  plans/work-phase6-c6-test-matrix-s23.md
ec429a157d193e4e9a8b340cc262935749664ae67e7ac6dbd2fbe443bd7bdf37  plans/work-phase6-execution-sequence-fix-s24.md
673012aff78ba57ce31f5813ebc1ae5db1d6a114b6e62b5d10ac814fe6ceb17c  plans/work-phase6-execution-sequence-s23.md
dc760efb1bf69a4241ee81ca4a507feb32656f6efbd600204046cb63991abe12  plans/work-phase6-link-baseline-fix-s23.md
d3b521c7f596d731da68fc6ad4fe704a0867d19f1694e53526393153aaa0c5d6  plans/work-phase6-link-baseline-fix2-s23.md
692c58f26d1b0a2324905d0833d196b32a9a459a25a55ce7d17d002097f629f2  plans/work-phase6-link-checker-audit-fix-s23.md
05db2a21c9e263022d70b97811d69b4a1f37fcca2e6b6a5a962b97bcd07f89b5  plans/work-phase6-link-checker-audit-fix2-s23.md
1acd2c437c86f0d5f30d52d3ec8e691bf827cd32d0a77899a21f2a12fc51e6ab  plans/work-phase6-merge-map-fix-s23.md
2eb77d979a8b9adde92f8a480040fcb3808bdb67dc5b357038f626a8444bec77  plans/work-phase6-merge-map-fix3-s24.md
1bed71b59b437597d4ba21a7f0df5ab46d0e5fc2f6670e4905e446c57f842827  plans/work-phase6-plan-gap-check-s23.md
aa7af490f222ec3ffcd33e7d04cb5d84831f6e3d27261cec129a2bb8f5b56626  plans/phase6-docs-merge-map.md
6ee16d972a12d09082b8b4f1c2537227e298abb8f47f1eada70ecb5077fc3860  plans/phase6-execution-plan.md
<!-- END APPROVED MANIFEST -->

### 7.3 Held manifest (must never intersect the approved set)

<!-- BEGIN HELD MANIFEST -->
memdio-rs/Cargo.lock
memdio-rs/Cargo.toml
memdio-rs/build.rs
memdio-rs/rust-toolchain.toml
memdio-rs/src/dsp.rs
memdio-rs/src/lib.rs
memdio-rs/src/multichannel.rs
memdio-rs/tests/byte_parity.rs
phase5-results/INDEX.md
phase5-results/c12-raw-clippy.txt
phase5-results/c12-raw-extra.txt
phase5-results/c12-raw-final-s23-retry2/clippy.log
phase5-results/c12-raw-final-s23-retry2/deny.log
phase5-results/c12-raw-final-s23-retry2/fmt.log
phase5-results/c12-raw-final-s23-retry2/machete.log
phase5-results/c12-raw-final-s23-retry2/results.tsv
phase5-results/c12-raw-final-s23-retry2/test.log
phase5-results/c12-raw-final-s23/clippy.log
phase5-results/c12-raw-final-s23/deny.log
phase5-results/c12-raw-final-s23/fmt.log
phase5-results/c12-raw-final-s23/machete.log
phase5-results/c12-raw-final-s23/results.tsv
phase5-results/c12-raw-final-s23/test.log
phase5-results/c12-raw-final-s24/chain.log
phase5-results/c12-raw-final-s24/chain_meta.txt
phase5-results/c12-raw-final-s24/clippy.log
phase5-results/c12-raw-final-s24/deny.log
phase5-results/c12-raw-final-s24/end_utc.txt
phase5-results/c12-raw-final-s24/fmt.log
phase5-results/c12-raw-final-s24/machete.log
phase5-results/c12-raw-final-s24/results.tsv
phase5-results/c12-raw-final-s24/start_utc.txt
phase5-results/c12-raw-final-s24/test.log
phase5-results/c12-raw-final-s24/versions.txt
phase5-results/c12-raw-fmt.txt
phase5-results/c12-raw-machete-deny.txt
phase5-results/c12-raw-test.txt
phase5-results/c12-raw-versions.txt
phase5-results/c12-rust-verification-loop.txt
phase5-results/c3-native-python-byte-parity-s24.txt
phase5-results/c3-native-python-byte-parity.txt
phase5-results/c8-red-leg-scratch-venv.txt
<!-- END HELD MANIFEST -->

### 7.4 Preflight (read-only; stops on any drift, index work, or addition)

```python
#!/usr/bin/env python3
"""Read-only pre-staging verification for plans/work-p5-commit-staging-plan-fix-s24.md.

Checks, in order, and stops on the first failing category:
  1. Git index is empty (no pre-staged work).
  2. HEAD and branch equal the reviewed values.
  3. Every path in the plan's APPROVED manifest block exists with the recorded sha256.
  4. No HELD path appears in the approved set (held = C12/C3 records under review).
  5. The preserved snapshot verifies: verify_snapshot.py PASS, identity digest and
     manifest sha256 equal the plan's recorded values.
  6. No untracked file and no modified-tracked file exists outside
     approved | held | snapshot payload | this plan file.
With --write-pathspecs DIR it writes NUL-separated pathspec files and prints the
exact `git add` commands; it never executes them (no git mutation).
"""
import argparse, hashlib, json, os, re, subprocess, sys

ROOT = "/home/node/work/memdio"
EXPECTED_HEAD = "64fae9be3e4e729893fcbe87dc66d3e42e71062e"
EXPECTED_BRANCH = "phase5-parity"
SNAP_DIR = "phase5-results/source-snapshot-s24"
SNAP_MANIFEST_SHA = "dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91"
SNAP_IDENTITY = "07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55"
SELF = "plans/work-p5-commit-staging-plan-fix-s24.md"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)

def block(text, name):
    m = re.search(r"<!-- BEGIN %s -->\n(.*?)<!-- END %s -->" % (name, name), text, re.S)
    if not m:
        sys.exit("FATAL: marker block %s not found in plan" % name)
    return [ln for ln in m.group(1).splitlines() if ln.strip()]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--write-pathspecs", default=None)
    args = ap.parse_args()
    os.chdir(ROOT)
    errors, notes = [], []
    text = open(args.plan, encoding="utf-8").read()

    # 1. index
    idx = [p for p in git("diff", "--cached", "--name-only").stdout.splitlines() if p]
    if idx:
        errors.append("index is not empty: %d staged path(s): %s" % (len(idx), idx[:10]))

    # 2. HEAD/branch
    head = git("rev-parse", "HEAD").stdout.strip()
    branch = git("branch", "--show-current").stdout.strip()
    if head != EXPECTED_HEAD: errors.append("HEAD %s != approved %s" % (head, EXPECTED_HEAD))
    if branch != EXPECTED_BRANCH: errors.append("branch %s != approved %s" % (branch, EXPECTED_BRANCH))

    # 3. approved hashes
    approved = {}
    for ln in block(text, "APPROVED MANIFEST"):
        m = re.match(r"^([0-9a-f]{64})  (.+)$", ln)
        if not m:
            errors.append("malformed approved line: %r" % ln); continue
        approved[m.group(2)] = m.group(1)
    missing = [p for p in approved if not os.path.isfile(p)]
    if missing: errors.append("approved paths missing: %s" % missing[:20])
    bad = [(p, approved[p], sha(p)) for p in approved if os.path.isfile(p) and sha(p) != approved[p]]
    if bad: errors.append("hash drift on %d approved path(s): %s" % (len(bad), [b[0] for b in bad][:20]))

    # 4. held separation
    held = block(text, "HELD MANIFEST")
    overlap = sorted(set(held) & set(approved))
    if overlap: errors.append("held paths present in approved set: %s" % overlap)
    notes.append("%d held path(s) remain under review (Commit D not stageable now)" % len(held))

    # 5. snapshot preservation
    mp = os.path.join(SNAP_DIR, "manifest.json")
    if not os.path.isfile(mp):
        errors.append("snapshot manifest missing: %s" % mp)
    else:
        actual = sha(mp)
        if actual != SNAP_MANIFEST_SHA:
            errors.append("snapshot manifest sha256 %s != %s" % (actual, SNAP_MANIFEST_SHA))
        v = subprocess.run([sys.executable, os.path.join(SNAP_DIR, "verify_snapshot.py")],
                           cwd=ROOT, capture_output=True, text=True)
        out = v.stdout + v.stderr
        if "RESULT: PASS" not in out or SNAP_IDENTITY not in out:
            errors.append("verify_snapshot.py did not PASS with identity %s:\n%s" % (SNAP_IDENTITY, out[-2000:]))
        else:
            notes.append("snapshot OK: identity %s, %s" % (SNAP_IDENTITY[:12], [l for l in out.splitlines() if l.startswith("OK   snapshot")][0]))

    # 6. filesystem movement
    st = subprocess.run(["git", "status", "--porcelain=v1", "-z", "--untracked-files=all"],
                        cwd=ROOT, capture_output=True).stdout.decode()
    parts = st.split("\0"); i = 0; untracked, modified = [], []
    while i < len(parts):
        p = parts[i]
        if not p: i += 1; continue
        xy, path = p[:2], p[3:]
        if "R" in xy or "C" in xy: i += 1
        elif xy == "??": untracked.append(path)
        else: modified.append(path)
        i += 1
    snap_payload = set()
    if os.path.isfile(mp):
        man = json.load(open(mp))
        snap_payload = {SNAP_DIR + "/" + e["snapshot_path"] for e in man["files"]}
    known = set(approved) | set(held) | snap_payload | {SELF}
    extra_u = sorted(p for p in untracked if p not in known and not p.startswith(SNAP_DIR + "/"))
    extra_m = sorted(p for p in modified if p not in known)
    if extra_u: errors.append("untracked files outside the reviewed sets: %s" % extra_u[:20])
    if extra_m: errors.append("modified tracked files outside the reviewed sets: %s" % extra_m[:20])
    notes.append("approved=%d held=%d untracked=%d modified=%d snapshot_payload=%d" %
                 (len(approved), len(held), len(untracked), len(modified), len(snap_payload)))

    # 7. optional pathspec files (no git mutation)
    if args.write_pathspecs:
        os.makedirs(args.write_pathspecs, exist_ok=True)
        apaths = [p for p in approved if p in set(block(text, "A PATHS"))]
        if os.path.isfile(mp):
            man = json.load(open(mp))
            apaths += [SNAP_DIR + "/" + e["snapshot_path"] for e in man["files"]]
            apaths += [SNAP_DIR + "/" + n for n in ("README.md", "git-info.txt", "git-status-porcelain.txt",
                                                   "manifest.json", "manifest.sha256", "verify_snapshot.py")]
        sets = {
            "A": sorted(set(apaths)),
            "B": [p for p in approved if p in set(block(text, "B PATHS"))],
            "C": [p for p in approved if p in set(block(text, "C PATHS"))],
        }
        for name, paths in sets.items():
            f = os.path.join(args.write_pathspecs, "stage-%s.pathspec" % name)
            with open(f, "wb") as fh:
                fh.write(b"\0".join(p.encode() for p in paths) + b"\0")
            with open(os.path.join(args.write_pathspecs, "%s.expected.txt" % name), "w") as fh:
                fh.write("\n".join(paths) + "\n")
            print("git add --pathspec-from-file=%s --pathspec-file-nul   # %d paths" % (f, len(paths)))

    for n in notes: print("NOTE:", n)
    if errors:
        print("\nSTOP:")
        for e in errors: print(" -", e)
        print("\nRESULT: FAIL (%d issue(s)); do not stage." % len(errors))
        return 1
    print("\nRESULT: PASS - reviewed bytes match; safe to stage with the printed pathspec commands.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

Run before staging:

```bash
python3 /tmp/opencode/preflight_p5_staging.py plans/work-p5-commit-staging-plan-fix-s24.md --write-pathspecs /tmp/opencode/p5-stage
# PASS prints the three `git add --pathspec-from-file=... --pathspec-file-nul` commands; it never runs them.
```

It stops on: non-empty index, wrong HEAD/branch, missing approved path, hash drift, held path inside the approved set, snapshot verification failure, untracked additions, or modified tracked files outside the reviewed sets. **Re-review any regenerated list before staging; a green preflight only proves the bytes match this reviewed plan, not that the holds are resolved.**

### 7.5 Post-add check (only after an authorized `git add`)

```bash
git diff --cached --name-only | sort > /tmp/opencode/p5-stage/staged.txt
sort /tmp/opencode/p5-stage/A.expected.txt > /tmp/opencode/p5-stage/A.expected.sorted.txt
diff -u /tmp/opencode/p5-stage/A.expected.sorted.txt /tmp/opencode/p5-stage/staged.txt
git diff --cached --check
```
`A.expected.txt` is written by preflight when `--write-pathspecs` is used; stage A, verify, commit, then repeat for B and C. Never stage by directory (`git add plans/archive/`, `git add phase5-results/`) in this shared worktree.

### 7.6 Verification actually performed during authoring

- Snapshot self-check: `RESULT: PASS`; identity `07a76158…`; 691/691 files, 18,850,739 bytes.
- Preflight against this plan at 07:14Z: `RESULT: PASS` (253 reviewed files, 42 held, index empty, HEAD/branch match).
- Earlier, the same preflight correctly **stopped** on `hash drift on 1 approved path(s): ['decisions.md']` because the shared worktree gained the `v1797491336` vote record after the first capture; the manifest was refreshed and re-verified, not bypassed.
- Immediately afterwards it **stopped** again on unreviewed additions: `plans/phase5-ci-capture-recipe-fix-s24.md`, then `plans/work-p5-evidence-header-audit-fix-s24.md`. These were written by other agents after capture. They are **not approved** by this plan: triage them into Commit B (adding their reviewed hashes) or exclude them, then re-run preflight. This is the intended behaviour in a shared worktree.
- Any drift after this capture must be re-reviewed the same way. A green preflight proves the bytes match this reviewed manifest only.

## 8. Exclusions (exact)

- Git-ignored: `.venv/`, `memdio-rs/target/`, `.cao-tasks/`, `.pytest_cache/`, `.ruff_cache/`, `**/__pycache__/`.
- `/tmp/opencode/*` scratch (outside the repo).
- No `*.tmp` files in the worktree (checked at capture).
- `bench-results/`, `phase4-results/`: unchanged, not in `git status`.
- The source snapshot is **not excluded** any more: it is Commit A4 (§1). The pre-fix plan's exclusion of it is withdrawn.

## Appendix A — Commit A paths (29; snapshot payload added from manifest)

```
<!-- BEGIN A PATHS -->
.github/workflows/parity.yml
decisions.md
memdio-rs/tests/dsp_parity_and_ecc.rs
memdio-rs/tests/gen_parity_goldens.py
plans/phase5-test-mapping.md
scripts/phase5_verify.sh
status.md
tests/_parity_native.py
tests/test_codec_determinism.py
tests/test_loader_pipeline_parity.py
tests/test_native_python_byte_parity.py
tests/test_parity_native_locator.py
deny.toml
phase5-results/audit_index.py
phase5-results/c1-goldens-check.txt
phase5-results/c10-no-pymc-grep.txt
phase5-results/c11-no-conditional-ecc-grep.txt
phase5-results/c14-phase4-schema-fixture.json
phase5-results/c15-parity-doc-set-equality.txt
phase5-results/c16-divergence-review.md
phase5-results/c2-byte-parity-s24.txt
phase5-results/c2-byte_parity-ubuntu.txt
phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
phase5-results/c5-codec-determinism-s24.txt
phase5-results/c7-optout-leg-s24.txt
phase5-results/c8-native-green-run.txt
phase5-results/c9-no-tolerance-grep.txt
phase5-results/local-evidence.md
<!-- END A PATHS -->
```

## Appendix B — Commit B paths (124)

```
<!-- BEGIN B PATHS -->
plans/phase5-ci-capture-recipe.md
plans/phase5-ci-workflow-audit.md
plans/phase5-index-task-report.md
plans/review-golden-crossplatform-analysis.md
plans/review-p5-c1-c2-rerun-s23.md
plans/review-p5-c10-c11-c15-verify-s23.md
plans/review-p5-c12-finish-fix-s24.md
plans/review-p5-c12-finish-s24.md
plans/review-p5-c13-script-draft-fix-s23.md
plans/review-p5-c13-script-draft-s23.md
plans/review-p5-c14-command-check-s24.md
plans/review-p5-c14-command-repro-s23.md
plans/review-p5-c2-ci-cells-plan-s24.md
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
plans/review-p5-commit-staging-plan-s24.md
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
plans/work-c12-audit.md
plans/work-golden-crossplatform-analysis.md
plans/work-golden-drift-fix.md
plans/work-link-check-session21.md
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
plans/work-p5-c2-ci-cells-plan-s24.md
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
plans/work-p5-ci-workflow-yaml-fix-s24.md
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
plans/work-ruff-fix.md
<!-- END B PATHS -->
```

## Appendix C — Commit C paths (94)

```
<!-- BEGIN C PATHS -->
plans/archive/CONSOLIDATION-SUMMARY.md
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
plans/phase6-c2-q5-perf-table-options-fix-s24.md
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
plans/phase6-c5-execution-checklist-s24.md
plans/phase6-c5-prep-s23.md
plans/phase6-c6-checker-fix-prep-s23.md
plans/phase6-c6-execution-checklist-s24.md
plans/phase6-c7-deferred-plan-s24.md
plans/phase6-dryrun-path-audit.md
plans/phase6-link-baseline-s23.md
plans/phase6-link-checker-audit-s23.md
plans/phase6-link-fix-plan-s23.md
plans/phase6-readiness-s23.md
plans/review-p6-c1-execution-checklist-s24.md
plans/review-p6-c2-q5-perf-table-fix-s24.md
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
plans/review-phase6-c5-execution-checklist-s24-findings.md
plans/review-phase6-c5-prep-fix-s24.md
plans/review-phase6-c5-prep-s23.md
plans/review-phase6-c6-checker-fix-prep-s23.md
plans/review-phase6-c6-execution-checklist-s24.md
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
plans/review-phase6-merge-map-fix3-s24.md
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
plans/phase6-docs-merge-map.md
plans/phase6-execution-plan.md
<!-- END C PATHS -->
```

**Status:** read-only staging plan, measured 2026-12-17T07:12:53Z UTC; no Git mutation performed; snapshot verification PASS at capture. The approved manifest was refreshed after the `v1797491336` decision was recorded in `decisions.md`; any later drift must be re-reviewed, never bypassed.

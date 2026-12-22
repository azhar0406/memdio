# P5 stable source snapshot s24 — content-addressed identity for the `phase5-parity` worktree

**Task:** create a *stable, content-addressed* snapshot of the current Phase 5 source state
(HEAD `64fae9b` plus all relevant uncommitted/untracked changes), correcting required change 3 of
`plans/review-p5-c8-ready-check-fix-s23.md` ("a list of modified paths does not identify their
content… require a content-addressed manifest plus preserved exact contents… with binary hash and
build provenance").
**Mode:** read-only on repo source and the venv binary. No git-mutating command, no benchmark, no
build/rebuild. Writes were limited to `phase5-results/source-snapshot-s24/**` and this plan file.
**Captured:** 2026-12-17T04:34:00Z · branch `phase5-parity` ·
HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.

---

## 0. Identity at a glance

| Field | Value |
|---|---|
| Snapshot ID | `p5-stable-s24-20261217T043400Z-07a76158` |
| Identity digest (label root) | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |
| Base commit / branch | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` / `phase5-parity` |
| Entries in manifest | **691** = 527 tracked + 163 untracked + 1 native `.so` |
| Tracked entries differing from HEAD | **19** (worktree content, verified against `git show HEAD:<path>`) |
| Total content bytes | 18,850,739 (21 MB on disk incl. metadata) |
| `manifest.json` sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Native `.so` sha256 | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` (8,983,984 B) |
| Verification | `verify_snapshot.py` → **PASS**, 691/691 files |

The snapshot directory is self-contained: `manifest.json` + preserved exact copies. Copying it to
another host preserves the identity; no reliance on the live worktree, `/tmp` scratch, or git state.

Per top-level path (manifest rolls-up): `plans/` 331 files/3.48 MB, `tests/` 43/3.37 MB,
`memdio-rs/` 31/0.91 MB, `experiments/` 15/0.71 MB, `phase4-results/` 153/0.52 MB,
`phase5-results/` 22/0.14 MB, `.venv` (single binary) 1/8.98 MB, plus root docs/configs.

---

## 1. Contents of `phase5-results/source-snapshot-s24/`

```
manifest.json                  authoritative entries: path, snapshot_path, origin, size, sha256, mode
manifest.sha256                sha256 of manifest.json (dbaf5a1d…cd91)
verify_snapshot.py             self-check + optional --repo live comparison
git-info.txt                   branch, HEAD, capture time, tracked count
git-status-porcelain.txt       git status at capture (read-only provenance)
tree/                          exact copies of 690 source/evidence files at repo-relative paths
native/                        exact copy of the in-venv extension .so
README.md                      operator-facing description and review recipe
```

`manifest.json` structure (schema_version 1):

- `snapshot_id`, `identity_digest`, `identity_recipe`, `captured_at_utc`
- `repo` (branch, HEAD, tracked count, modified/untracked counts, status summary)
- `contents` (entry counts, total bytes)
- `include_policy`, `exclusions`
- `drift_check` (live re-hash immediately after copy; `live_drift_paths` was **empty** during capture)
- `native` (repo_path, size, sha256, mtime, `file` output, dist-info, `build_provenance`)
- `files[]` sorted by `path` — 691 entries, each `{path, snapshot_path, origin, size, sha256, mode}`

**Included:** every git-tracked file (content from the worktree, so the 19 uncommitted Phase 5
edits are captured: parity workflow, `memdio-rs` Cargo.toml/Cargo.lock + `src/{lib,dsp,multichannel}.rs`
+ `tests/{byte_parity.rs,dsp_parity_and_ecc.rs,gen_parity_goldens.py}`, `scripts/phase5_verify.sh`,
`tests/_parity_native.py` and four parity test files, the three plan docs, `status.md`); every
untracked non-ignored file except the snapshot dir itself (all `plans/**` docs, all
`phase5-results/**` evidence, `deny.toml`); and the native extension copy.

**Excluded:** `.git/` (HEAD recorded instead), `.venv/` (272 MB; only the one relevant `.so`
preserved separately), `target/`/build artifacts (absent), `.pytest_cache/`, `.ruff_cache/`,
`__pycache__/`, `*.pyc`, `node_modules/`, `.cao-tasks/`, git-ignored files and huge binary bench
data (none in the relevant set; small tracked fixtures such as
`tests/parity_vectors/signals.bin` are included because they are tracked parity inputs), and the
snapshot directory itself (no self-reference).

---

## 2. Native extension — binary hash and build provenance

| Field | Value |
|---|---|
| Repo path | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| Preserved copy | `native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| Size / sha256 | 8,983,984 B / `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` |
| ELF identity | `ELF 64-bit LSB shared object, x86-64`, `BuildID[sha1]=7dea2b5975009d3c8ecb0eb4510f601bd4f7cfb9`, with debug_info |
| Built (mtime) | 2026-12-17T03:38:16Z |
| Package | `memdio-rs 0.1.0`, editable (`direct_url file:///home/node/work/memdio/memdio-rs`) |
| ABI | `cpython-311-x86_64-linux-gnu`; interpreter `/home/node/work/memdio/.venv/bin/python` (3.11.2) |
| Toolchain | maturin 1.16.0 · rustc 1.100.1 · cargo 1.100.1 · target `x86_64-unknown-linux-gnu` |
| **Exact build command** | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |

`native.build_provenance.source_inputs_at_snapshot` records sha256/size of `memdio-rs/Cargo.toml`
(`2de957b6…229c`), `Cargo.lock` (`d16308e2…d989`), `src/lib.rs` (`9c63da14…00ca`),
`src/dsp.rs` (`114e732a…2a10`), `src/multichannel.rs` at capture.

**Staleness — stated explicitly, not hidden.** The binary was built 03:38:16Z; `src/lib.rs` and
`src/dsp.rs` were edited at 04:08Z (before this capture) and `memdio-rs/build.rs` was edited at
~04:36Z (after capture). Therefore the preserved `.so` **does not correspond to the snapshot
source** and must not be used to claim native-binary parity for this content. Its hash does equal
the extension recorded by c3 and `plans/work-p5-c4-evidence-audit-s23.md`
(`9db3e059…`), so it remains identifiable historical evidence. A rebuild (which mutates `.venv`)
was intentionally not run here; byte-identical rebuild is not guaranteed (debug_info/toolchain
paths). Reviewers who need a matching binary must run the exact command above against a copy of
`tree/memdio-rs` in a throwaway venv and record the new hash.

---

## 3. How a reviewer verifies

```bash
cd /home/node/work/memdio

# (a) Self-contained check: manifest checksum, every size+sha256, extra-file scan, identity digest.
python3 phase5-results/source-snapshot-s24/verify_snapshot.py
```

Observed output:

```
OK   manifest.json sha256 dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
OK   identity_digest 07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55
OK   snapshot p5-stable-s24-20261217T043400Z-07a76158: 691/691 files, 18850739 bytes
RESULT: PASS
```

```bash
# (b) Compare the snapshot with the live worktree as well (set membership, all hashes, native .so).
python3 phase5-results/source-snapshot-s24/verify_snapshot.py --repo /home/node/work/memdio
```

Observed at 04:36Z (worktree kept moving after capture): snapshot PASS, tracked-file set matched
(527), native `.so` hash OK, and one expected `WARN live worktree differs … memdio-rs/build.rs`.
The script never fails because the shared worktree moved; it fails only on snapshot-internal
inconsistency (missing/extra copy, size/hash mismatch, manifest checksum, identity mismatch,
or tracked-set mismatch).

```bash
# (c) Independent spot checks.
sha256sum phase5-results/source-snapshot-s24/manifest.json               # dbaf5a1d…cd91
sha256sum phase5-results/source-snapshot-s24/tree/memdio-rs/src/lib.rs   # 9c63da14…00ca
sha256sum phase5-results/source-snapshot-s24/native/*.so                 # 9db3e059…78ce3
```

Restore without any git mutation:

```bash
TMP=$(mktemp -d)
git -C /home/node/work/memdio archive HEAD | tar -x -C "$TMP"
cp -a /home/node/work/memdio/phase5-results/source-snapshot-s24/tree/. "$TMP"/
```

The result equals the captured worktree byte-for-byte for all 690 source/evidence files.

---

## 4. What this fixes (required change 3) and what remains

- **Change 3 — satisfied.** The snapshot is a content-addressed identity: 691 per-file
  `{path,size,sha256}` entries, preserved exact contents, no dependence on the live tree, and a
  single recomputable identity digest. It replaces the s23 "15 modified paths + patch" identity
  (which omitted untracked content and submodule state; there are no submodules here) with complete
  content.
- **Binary hash + provenance — satisfied**, including the exact `maturin develop --locked` command,
  locked `Cargo.lock` hash, interpreter ABI tag, toolchain versions, and an explicit staleness
  finding.
- **Qualifications preserved.** This snapshot identifies *content*; it does not prove c8↔c3
  pairing or test outcomes. The c8/c3 artifacts remain historical observations, the final paired
  evidence must be regenerated against this snapshot, and the final gate still has to be run by an
  authorized reviewer. G1–G6 and the "unverified for final acceptance" pairing qualification stand.
  The snapshot also cannot vouch that a mid-flight shared worktree is a coherent buildable commit;
  it faithfully records the state at 04:34:00Z.
- This plan file itself is written **after** the capture and is therefore not in the manifest;
  the snapshot's own `README.md` is likewise an explanatory artifact, not captured source.

---

## 5. Constraint compliance

No `git add/commit/checkout/reset/stash`, no submodule changes, no benchmark, no test run, no
rebuild. The venv binary was only read and copied. All repo writes are inside
`phase5-results/source-snapshot-s24/` plus this plan file.

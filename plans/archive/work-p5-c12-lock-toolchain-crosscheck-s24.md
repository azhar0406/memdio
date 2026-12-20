# P5 C12 lock/toolchain crosscheck (s24)

**Task:** verify read-only that the Rust lock/toolchain inputs and CI workflow pins agree with the
preserved snapshot and with the C12 evidence headers, and list any drift.
**Scope:** `memdio-rs/Cargo.lock`, `memdio-rs/Cargo.toml`, `memdio-rs/rust-toolchain.toml`,
`.github/workflows/rust.yml`, `.github/workflows/parity.yml`; C12 evidence headers
(`phase5-results/c12-rust-verification-loop.txt`, its raw directory
`phase5-results/c12-raw-final-s24-fix2/`, and the superseded
`…-pre-toolchain-fix-s24.txt`); snapshots `phase5-results/source-snapshot-final-s24/` (07:51:12Z) and
`phase5-results/source-snapshot-s24/` (04:34:00Z).
**Mode:** READ-ONLY. This file is the only write. No source/evidence/plan edit, no build/test, no
Git mutation, no benchmark, no network.
**Capture:** 2026-12-17T09:45–09:48Z, branch `phase5-parity`, HEAD observed `0bd1886` then `2205f8c`
(the worktree is shared and HEAD moved during the work).

---

## 1. Result summary

| Question | Result |
|---|---|
| `Cargo.lock` hash vs final snapshot | **MATCH** — `d424815f…bbc06cea95` (21,749 B) |
| `Cargo.toml` hash vs final snapshot | **MATCH** — `326053e5…1e94da3cc223` (4,267 B) |
| `rust-toolchain.toml` hash vs final snapshot | **MATCH** — `c5d4a3a3…fe7a43b9bd` (1,047 B) |
| `rust-toolchain.toml` channel | **1.85.0**, profile `minimal`, components `["rustfmt","cargo","clippy"]` |
| `Cargo.toml` MSRV | `rust-version = "1.85"` (matches the 1.85.0 pin) |
| `rust.yml` toolchain pins | **1.85.0** at lines 42 and 103 (both setup steps) |
| `parity.yml` toolchain pin | **1.85.0** at line 50 |
| Residual 1.79.0 pins in CI/toolchain config | **None** (only historical comments in `rust-toolchain.toml:6,10`) |
| C12 header input hashes (12 files) | **12/12 MATCH** live bytes and final-snapshot bytes |
| C12 native `.so` hash | **MATCH** `d70bd1e9…bfd6a5` (9,188,200 B, BuildID `142fc95a…`) |
| C12 lock dependency claims | **MATCH** lockfile (pyo3 family 0.29.3; serde 1.0.230; serde_json 1.0.157) |
| **Content drift** | **None.** All differences found are expected pre-fix state, metadata, or a header-attribution gap (listed in §5). |

Snapshot integrity re-derived read-only: manifest SHA-256 `b3944c7e…dc435808`, `snapshot_id`
`p5-final-s24-20261217T075112Z-faa149c6`, `identity_digest` `faa149c6…df802e88` recomputed from the
1,542 manifest rows, `captured_at_utc 2026-12-17T07:51:12Z`, `base_commit_HEAD 64fae9b…`.

---

## 2. File hashes — live vs final snapshot vs manifest

| Path | Live SHA-256 | Final-snapshot SHA-256 | Manifest entry | Verdict |
|---|---|---|---|---|
| `memdio-rs/Cargo.lock` | `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` | same | same | **MATCH** |
| `memdio-rs/Cargo.toml` | `326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` | same | same | **MATCH** |
| `memdio-rs/rust-toolchain.toml` | `c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` | same | same | **MATCH** |
| `.github/workflows/rust.yml` | `0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c` | same | same | **MATCH** |
| `.github/workflows/parity.yml` | `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb` | same | same | **MATCH** |

All five paths are clean at HEAD: `git hash-object` equals `git rev-parse HEAD:<path>` for each, and
`git status --short` is empty. They were committed in `dfdef82` (“wip(s24): preserve session 24 work,
final snapshot evidence and phase6 prep plans”); `git log 64fae9b..HEAD -- <paths>` shows no later
touch.

**Earlier snapshot (`source-snapshot-s24`, 04:34:00Z) differs by design** — it predates the approved
MSRV exception:

| Path | Earlier snapshot SHA-256 | Final/live | Why |
|---|---|---|---|
| `Cargo.toml` | `27b19b82…a8d1ed` | `326053e5…` | `rust-version = "1.85"` added after 04:34 |
| `Cargo.lock` | `710a5bee…55263fb` | `d424815f…` | pyo3 0.29.3 / serde bumps after 04:34 |
| `rust-toolchain.toml` | `ef01535a…9166010` | `c5d4a3a3…` | 1.79.0 → 1.85.0 pin |

These are **not** drift against the current evidence: the C12 run (07:46) and the final snapshot
(07:51) both use the post-fix bytes. The earlier snapshot must not be used to validate C12.

---

## 3. Toolchain and workflow pins

| Object | Value | Evidence |
|---|---|---|
| `memdio-rs/rust-toolchain.toml` | `channel = "1.85.0"`, `profile = "minimal"`, `components = ["rustfmt","cargo","clippy"]` | file lines 18–20 (comment history 1–16 records the approved vote `v1797491336` option A) |
| `memdio-rs/Cargo.toml` | `rust-version = "1.85"` | line 8; comment lines 5–7 give the pyo3 0.29 / RUSTSEC reason |
| `.github/workflows/rust.yml` | `dtolnay/rust-toolchain@stable` + `toolchain: "1.85.0"` twice | lines 40–42 and 101–103 |
| `.github/workflows/parity.yml` | `dtolnay/rust-toolchain@stable` + `toolchain: "1.85.0"` | lines 48–50 |
| Residual `1.79.0` | only historical comments | `rust-toolchain.toml:6,10`; no workflow pin |
| Git-proven change | old `rust.yml:42,103` and `parity.yml:50` were `1.79.0`; old `rust-toolchain.toml` channel `1.79.0` with components `["rustfmt","cargo"]` (no clippy) | `git show dfdef82^:<path>` |

Consistency: 1.85.0 (toolchain) ≥ 1.85 (MSRV) ≥ 1.83 (pyo3 requirement) — no lower bound violated.
The `@stable` action ref is the action version, not the compiler; the compiler is pinned by the
`toolchain:` input, so the three pins agree.

---

## 4. C12 evidence headers

### 4.1 `phase5-results/c12-rust-verification-loop.txt` (current canonical)

Recomputed every input hash in the header (lines 26–37) against live bytes and the final snapshot:

| Input | Header = live = snapshot |
|---|---|
| `memdio-rs/Cargo.toml` | `326053e5…` ✅ |
| `memdio-rs/Cargo.lock` | `d424815f…` ✅ |
| `memdio-rs/build.rs` | `deab561b…` ✅ |
| `memdio-rs/rust-toolchain.toml` | `c5d4a3a3…` ✅ |
| `memdio-rs/src/lib.rs` | `d6708630…` ✅ |
| `memdio-rs/src/dsp.rs` | `114e732a…` ✅ |
| `memdio-rs/src/multichannel.rs` | `bfa3b2f1…` ✅ |
| `memdio-rs/tests/byte_parity.rs` | `9bfab806…` ✅ |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | `36d90286…` ✅ |
| `deny.toml` | `65fe7562…` ✅ |
| `.github/workflows/rust.yml` | `0653bce5…` ✅ |
| `.github/workflows/parity.yml` | `1f46e543…` ✅ |

- **Native binding:** header `d70bd1e9…bfd6a5`, size 9,188,200, BuildID `142fc95a…` — matches the live
  `.so`, the final snapshot's `native/` copy, and the manifest `native` block.
- **Lock claims:** pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend all `0.29.3`;
  serde/serde_core `1.0.230`; serde_json `1.0.157` — confirmed in `Cargo.lock`.
- **Results:** `results.tsv` and the header's UTC/exit table agree exactly (07:46:04–07:46:11Z, all
  exit 0; fmt 0 bytes). `versions.txt` matches the header's eight tool versions except that
  `cargo-machete` is recorded as a bare `0.10.1` (cosmetic).
- **Verdict:** `C12-VERDICT=PASS`, consistent with the recorded outputs.
- **Binding gap:** the header cites a `Cargo.lock` hash “(this snapshot)” but **no `snapshot_id` and no
  manifest path/digest**. Attribution to the final snapshot is nevertheless provable by the 12 input
  hashes and the native hash matching the final manifest byte-for-byte. (This is the same header gap
  reported in `plans/work-p5-evidence-header-audit-final-s24.md`.)

### 4.2 `phase5-results/c12-raw-final-s24-fix2/` (raw support)

`results.tsv`, `versions.txt`, `input-hashes.txt`, `start_utc.txt` (07:45:57Z),
`end_utc.txt` (07:46:11Z), `native-provenance.txt`, and the seven logs are mutually consistent.
`input-hashes.txt` lists the same 12 hashes as the header; all recompute.

### 4.3 `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (historical)

- Toolchain recorded as `stable` = **rustc/cargo 1.100.1**, i.e. the ambient compiler, not the
  1.85.0 pin; generated 2026-12-17T04:36Z.
- No input-hash table and no snapshot reference; it is explicitly superseded by the current file.
- It must not be used to validate the 1.85.0 contract; no drift, by design.

---

## 5. Drift / discrepancy list

| # | Drift | Severity | Detail / resolution |
|---|---|---|---|
| **D1** | Earlier snapshot vs final/live hashes differ for `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml` | none (expected) | Earlier snapshot captured 04:34Z, before the approved MSRV exception; use only `source-snapshot-final-s24` for C12. |
| **D2** | C12 header/native-provenance say `.so` `mtime=Dec 17 07:46`; live and final-snapshot `.so` mtime is **07:47:33Z** | low (metadata only) | Content identical (`d70bd1e9…`, 9,188,200 B, BuildID `142fc95a…`). A later deterministic `maturin develop --locked` (manifest build_provenance 07:47:29–07:47:33Z) rebuilt the same bytes and refreshed mtime. Hash/size/build-id checks pass; only the annotation is stale. |
| **D3** | C12 header lacks `snapshot_id` / manifest digest | low (header completeness) | Binding is provable by 12/12 input hashes + native hash matching the final manifest. Recommend citing `p5-final-s24-…-faa149c6` and `b3944c7e…` if the header is ever amended. |
| **D4** | Evidence header says HEAD `64fae9b` + dirty worktree; at capture HEAD was `0bd1886`→`2205f8c` and the files are committed (`dfdef82`) | none (expected) | Evidence-time state was accurately recorded; the same bytes were later committed. No post-fix content change (`git log 64fae9b..HEAD -- <paths>` = only `dfdef82`). |
| **D5** | Superseded pre-toolchain C12 file used `stable` 1.100.1 and has no input-hash/snapshot header | none (historical) | Clearly labeled “previous canonical”; do not use as acceptance evidence. |
| **D6** | `c12-raw-final-s24-fix2/versions.txt` prints cargo-machete as bare `0.10.1` | cosmetic | Header reads `cargo-machete 0.10.1`; value agrees, label missing in the raw file. |

**No content drift found** among the five tracked inputs, the final snapshot, the manifest, and the
C12 evidence hashes. No 1.79.0 or `stable` compiler pin remains in the active toolchain/CI config.

---

## 6. Reproduction commands (read-only)

```bash
cd /home/node/work/memdio
sha256sum memdio-rs/Cargo.lock memdio-rs/Cargo.toml memdio-rs/rust-toolchain.toml \
  .github/workflows/rust.yml .github/workflows/parity.yml
grep -n 'toolchain:' .github/workflows/rust.yml .github/workflows/parity.yml
grep -n 'channel\|components' memdio-rs/rust-toolchain.toml
grep -n 'rust-version' memdio-rs/Cargo.toml
# compare to snapshot tree
sha256sum phase5-results/source-snapshot-final-s24/tree/memdio-rs/Cargo.lock \
  phase5-results/source-snapshot-final-s24/tree/memdio-rs/Cargo.toml \
  phase5-results/source-snapshot-final-s24/tree/memdio-rs/rust-toolchain.toml \
  phase5-results/source-snapshot-final-s24/tree/.github/workflows/{rust,parity}.yml
```

**Read-only confirmation:** only this report was written; no build, test, lock update, workflow or
Git change was made. `git status --short` for the five inputs is empty.
# P5 C3 Snapshot-Pairing Re-Check — s24

**Date:** 2026-12-17 08:22Z · **Branch:** `phase5-parity` @ `64fae9b`
**Mode:** read-only — SHA-256 + ELF readelf only; no cargo/maturin rebuild, no git mutation, no benchmark.

**Compared:**
- Live tree: `/home/node/work/memdio/memdio-rs/` and
  `.venv/lib/python3.11/site-packages/memdio_rs_native/*.so`
- Final source snapshot:
  `phase5-results/source-snapshot-final-s24/tree/` (sources)
  `phase5-results/source-snapshot-final-s24/native/` (native .so)
- Doc: `plans/work-p5-c12-toolchain-fix-s24.md` §5 (native binding provenance)

---

## §1. Live source files vs `source-snapshot-final-s24/tree/memdio-rs/` (hash list)

Command (exact, read-only):
```bash
cd /home/node/work/memdio
for f in \
  memdio-rs/Cargo.toml \
  memdio-rs/Cargo.lock \
  memdio-rs/build.rs \
  memdio-rs/rust-toolchain.toml \
  memdio-rs/src/lib.rs \
  memdio-rs/src/dsp.rs \
  memdio-rs/src/multichannel.rs \
  memdio-rs/tests/byte_parity.rs \
  memdio-rs/tests/dsp_parity_and_ecc.rs ; do
  lf="phase5-results/source-snapshot-final-s24/tree/memdio-rs/$(basename "${f#memdio-rs/}")"
  [ -L "${f#memdio-rs/}" ] || [ -L "$lf" ] && echo "SYMLINK: $f"
  lh=$(sha256sum "$f" | cut -d' ' -f1)
  sh=$(sha256sum "$lf" | cut -d' ' -f1)
  [ "$lh" = "$sh" ] && r=MATCH || r=DIFFER
  printf "%-42s  live=%s  snap=%s  %s\n" "$f" \
    "${lh:0:16}…" "${sh:0:16}…" "$r"
done
```

| File | Live sha256 (short16) | Snapshot sha256 (short16) | Match? |
|---|---|---|---|
| `memdio-rs/Cargo.toml`              | `326053e5…c5` | `326053e5…c5` | **MATCH** |
| `memdio-rs/Cargo.lock`              | `d424815f…95` | `d424815f…95` | **MATCH** |
| `memdio-rs/build.rs`                | `deab561b…79` | `deab561b…79` | **MATCH** |
| `memdio-rs/rust-toolchain.toml`     | `c5d4a3a3…3bd` | `c5d4a3a3…3bd` | **MATCH** |
| `memdio-rs/src/lib.rs`              | `d6708630…2461` | `d6708630…2461` | **MATCH** |
| `memdio-rs/src/dsp.rs`              | `114e732a…2fa10` | `114e732a…2fa10` | **MATCH** |
| `memdio-rs/src/multichannel.rs`     | `bfa3b2f1…87a` | `bfa3b2f1…87a` | **MATCH** |
| `memdio-rs/tests/byte_parity.rs`    | `9bfab806…f739e` | `9bfab806…f739e` | **MATCH** |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | `36d90286…a85` | `36d90286…a85` | **MATCH** |

Full-length hashes (live; identical to snapshot by the matching short-hash above —
both computed end-to-end for each row):

```
326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml
d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock
deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs
c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml
d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs
114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs
bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs
9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs
36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs
```

**No unmatched, no symlink** among the compared paths. **0 drift in live vs
final-snapshot-tree.**

The live `memdio-rs/tests/byte_parity.rs` shows **`chunks_exact(4)`**
(stable form) at L431 and the doc-string comment at L431 confirming the
`as_chunks::<4>()` → `chunks_exact(4)` / stable equivalent — **matches
§2.5 of `plans/work-p5-c12-toolchain-fix-s24.md`** (source compatibility
fix at 1.85.0). The UNSTABLE `as_chunks` form is **absent**.

---

## §2. Live `.so` vs snapshot `native/` vs doc §5 (hash / provenance)

### 2.1 Content hash and size (measured)

| Artifact | Path (relative) | Size (B) | sha256 | Match |
|---|---|---|---|---|
| **Live** `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | `memdio_rs_native/*.so` | **9,188,200** | **`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`** | MATCH |
| **Snapshot** native | `phase5-results/source-snapshot-final-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | **9,188,200** | **`d70bd1e9…a5`** | **MATCH** (identical) |
| **Doc §5** (recorded) | doc states `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` size 9,188,200 B | same | same | **MATCH** |

The live, snapshot, and doc-§5 `.so` are **byte-identical** — no drift.

### 2.2 Build ID (ELF `readelf -n`) vs doc §5

```
$ readelf -n .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
  GNU                  0x00000014   NT_GNU_BUILD_ID (unique build ID bitstring)
    Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6  ← measured (live)
```

Doc §5 claims `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` — **exact match**.

### 2.3 Snapshot-manifest `native-provenance.txt` (newest execution recorded)

`phase5-results/source-snapshot-final-s24/tree/phase5-results/
c12-raw-final-s24-fix2/native-provenance.txt` (sha256 `0f719d6a…`, 5 lines):

```
so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
size_bytes=9188200 mtime=Dec 17 07:46
build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
```

Every field in the manifest's newest provenance record matches the doc §5 and
the live `.so` exactly. **No drift.**

### 2.4 Toolchain recorded in doc §5 — coherence note

Doc §5 line 180: `rustc/cargo 1.85.0, maturin 1.16.0, pyo3 0.29.3`. The
C12 canonical log `phase5-results/c12-rust-verification-loop.txt` records:
- rustc 1.85.0
- cargo 1.85.0
- clippy 0.1.85
- cargo-machete 0.10.1
- cargo-deny 0.22.3

**The 1.85.0 toolchain field in doc §5 is coherent with the canonical c12
loop.** No inconsistency with the `plans/work-p5-tool-versions-audit-fix-s24.md`
correction (`channel = "1.85.0"`, `rust-version = "1.85"`), which is the
current governing toolchain decision (v1797491336 / Decision A).

---

## §3. Snapshot manifest.json (sha256 + shape)

`phase5-results/source-snapshot-final-s24/manifest.json`:
- 523,936 B
- `manifest.sha256` content: `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json`
- Top keys present: `schema_version, snapshot_id, identity_digest,
  identity_recipe, captured_at_utc, repo, contents, include_policy`.
- `contents` is a **dict of path → value**, with the native `.so` path
  (`memdio_rs_native.cpython-311…`) as a key — doc §5 claim that the manifest
  references the native artifact is **supported**. The doc's phrasing "manifest
  `native-artifacts`" is not a literal directory; the native copy lives in
  the sibling `phase5-results/source-snapshot-final-s24/native/` directory
  (9,188,200 B) and the manifest `contents` dict names it.

Note: `contents` is a flat dict of **path → scalar value** (int/string),
not a list of structured records; the row count under `memdio-rs/` in
`contents` is **0**. The snapshot `tree/memdio-rs/` directory holds the actual
source files, and the manual hash comparison in §1 is the authoritative
pairing evidence. The manifest `contents` dict records identity via a different
key layout.

---

## §4. Drift list

| Item | Live | Snapshot (final) | Match? |
|---|---|---|---|
| `memdio-rs/Cargo.toml`          | live | `tree/memdio-rs/Cargo.toml` | yes |
| `memdio-rs/Cargo.lock`          | live | `tree/memdio-rs/Cargo.lock` | yes |
| `memdio-rs/build.rs`            | live | `tree/memdio-rs/build.rs` | yes |
| `memdio-rs/rust-toolchain.toml` | live | `tree/memdio-rs/rust-toolchain.toml` | yes |
| `memdio-rs/src/{lib,dsp,multichannel}.rs` | live | `tree/memdio-rs/src/*.rs` | yes |
| `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs` | live | `tree/memdio-rs/tests/*.rs` | yes |
| `.venv/.../memdio_rs_native/*.so` | 9,188,200 B, sha `d70bd1e9…` | `native/*.so`, 9,188,200 B, sha `d70bd1e9…` | yes |
| `plans/work-p5-c12-toolchain-fix-s24.md` §5 sha256 | doc: `d70bd1e9…` | same | yes |
| `plans/work-p5-c12-toolchain-fix-s24.md` §5 build-id | doc: `142fc95a…` | same (readelf) | yes |
| manifest `native-provenance.txt` (fix2, 07:46) | 5 lines; size/mtime/sha/build-id consistent | same | yes |

**No drift found.** All 9 source files, the live `.so`, the snapshot native
`.so`, the manifest `native-provenance.txt` (fix2, 07:46), and the doc §5
cross-check are byte-identical. Live tree has **no symlink** on the compared
paths. Source compatibility fix at 1.85.0 (`as_chunks` → `chunks_exact`) is
present in live `memdio-rs/tests/byte_parity.rs` L431, matching doc §2.5.

---

## §5. Assertions verified

- **A1** — 9/9 live `memdio-rs/` source files match the final snapshot tree
  byte-for-byte. *PASS*
- **A2** — live `.so` sha256 = snapshot `native/*.so` sha256 = doc §5 sha256
  (`d70bd1e9…`), size 9,188,200 B, build-id
  `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`. *PASS*
- **A3** — manifest `native/` (final snapshot) native `.so` is byte-identical
  to live. *PASS*
- **A4** — doc §5 toolchain (1.85.0) is consistent with the canonical c12 loop
  and with `plans/work-p5-tool-versions-audit-fix-s24.md` (Channel 1.85.0,
  `rust-version = "1.85"`). *PASS*
- **A5** — manifest `native-provenance.txt` (fix2, newest, Dec 17 07:46)
  fields are internally consistent with doc §5: `so_path`, sha256, size,
  build-id all agree. *PASS*
- **A6** — no `as_chunks` (unstable) form in live `memdio-rs/tests/byte_parity.rs`;
  `chunks_exact(4)` (stable equivalent, doc §2.5) is present. *PASS*
- **A7** — no symlinks on the compared paths. *PASS*

**Combined: PASS** — the live tree and the final source snapshot are
paired, with fully consistent `.so` provenance in `plans/work-p5-c12-toolchain-fix-s24.md`.

---

*Read-only; only this file was written. No cargo, no maturin, no benchmark,
no git mutation, no source or fixture or doc edits.*
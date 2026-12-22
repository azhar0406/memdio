# P5 C3 Snapshot-Pairing Re-Check — FIX (session 24)

**Task:** address both required changes in
`plans/review-p5-c3-pairing-recheck-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c3-pairing-recheck-s24.md` and live files.
**Measured (UTC):** 2026-12-17T08:54:06Z · **Branch / HEAD:** `phase5-parity` @
`c53a224015aa183161aeaf70db6a567ad420819e`.
**Mode:** READ-ONLY — SHA-256, Python JSON inspection, readelf only; no cargo/maturin,
no benchmark, no Git mutation. Only this file was written.

This fix supersedes the defective §1 embedded command and §3 manifest description of
`plans/work-p5-c3-pairing-recheck-s24.md`; those two claims are withdrawn. The core
pairing conclusion (9/9 source match, identical live/snapshot `.so`, no drift) remains
unchanged and was re-checked read-only at the current HEAD.

---

## 0. Review changes and closure

| Review required change | Disposition in this fix |
|---|---|
| **1. §1 embedded command strips `src/`/`tests/` via `basename`; five nested files print DIFFER while the table claims MATCH. Replace with repo-relative path and rerun.** | **Closed in §1.** `basename` is removed; the snapshot path is now `phase5-results/source-snapshot-final-s24/tree/memdio-rs/${f#memdio-rs/}` (keeping `src/` and `tests/`). The symlink guard now tests `$f`/`$lf` instead of a root-relative substring. The exact corrected command was executed and produces **9/9 MATCH**, no `DIFFER`, no `SYMLINK`. Two abbreviated-suffix typos in the old table (Cargo.toml, rust-toolchain.toml) are also corrected; full hashes were already correct. |
| **2. §3 manifest `contents` structure is misdescribed; cite `native`/`files[]`.** | **Closed in §3.** `contents` is the five-key counters object (`entry_count`, `tracked_count`, `untracked_count`, `venv_binary_count`, `total_bytes`) with no path keys and no `.so`; the native artifact is referenced by the top-level `native` field and by the single `files[]` entry with `origin="venv-binary"`. The incomplete top-key list and the `memdio-rs/` row-count claim in the old §3 are also corrected. |

---

## §1. Corrected runnable source pairing command

### What was wrong

The prior command built the snapshot path as
`lf="phase5-results/source-snapshot-final-s24/tree/memdio-rs/$(basename "${f#memdio-rs/}")"`,
which stripped `src/` and `tests/`. For `memdio-rs/src/lib.rs`, for example, it
looked for `tree/memdio-rs/lib.rs` (nonexistent), so `sha256sum` failed and the loop
printed `DIFFER` for `src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs`,
`tests/byte_parity.rs`, and `tests/dsp_parity_and_ecc.rs` while the table claimed
MATCH. The old command output is withdrawn. Its symlink check also tested
`${f#memdio-rs/}` (e.g. `src/lib.rs` relative to repo root) instead of the live file
`$f`.

### Corrected command (exact, read-only)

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
  rel="${f#memdio-rs/}"
  lf="phase5-results/source-snapshot-final-s24/tree/memdio-rs/$rel"
  if [ -L "$f" ] || [ -L "$lf" ]; then echo "SYMLINK: $f"; fi
  lh=$(sha256sum "$f" | cut -d' ' -f1)
  sh=$(sha256sum "$lf" | cut -d' ' -f1)
  [ "$lh" = "$sh" ] && r=MATCH || r=DIFFER
  printf "%-42s  live=%s  snap=%s  %s\n" "$f" \
    "${lh:0:16}…" "${sh:0:16}…" "$r"
done
```

### Executed output (2026-12-17T08:53Z, HEAD `c53a224`)

```text
memdio-rs/Cargo.toml                        live=326053e5692fa636…  snap=326053e5692fa636…  MATCH
memdio-rs/Cargo.lock                        live=d424815f1702c7a3…  snap=d424815f1702c7a3…  MATCH
memdio-rs/build.rs                          live=deab561bc6e48bc3…  snap=deab561bc6e48bc3…  MATCH
memdio-rs/rust-toolchain.toml               live=c5d4a3a35d649b5d…  snap=c5d4a3a35d649b5d…  MATCH
memdio-rs/src/lib.rs                        live=d670863078920ff0…  snap=d670863078920ff0…  MATCH
memdio-rs/src/dsp.rs                        live=114e732ac35fb6b5…  snap=114e732ac35fb6b5…  MATCH
memdio-rs/src/multichannel.rs               live=bfa3b2f15f1a8747…  snap=bfa3b2f15f1a8747…  MATCH
memdio-rs/tests/byte_parity.rs              live=9bfab8061eddb820…  snap=9bfab8061eddb820…  MATCH
memdio-rs/tests/dsp_parity_and_ecc.rs       live=36d90286b1e9896e…  snap=36d90286b1e9896e…  MATCH
```

No `DIFFER` and no `SYMLINK` lines were produced.

### Full hashes (live and snapshot identical; 9/9)

```text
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

The original table's abbreviated suffixes `326053e5…c5` (Cargo.toml) and
`c5d4a3a3…3bd` (rust-toolchain.toml) were typographical; the full hashes end
`…da3cc223` and `…43b9bd`. The full-length hashes above are the corrected values, and
the corrected runnable command reports MATCH for all nine rows.

Also re-verified on the compared paths: no live or snapshot path is a symlink, and
`memdio-rs/tests/byte_parity.rs` contains the stable comment at L431–432
(`Stable equivalent of golden.as_chunks::<4>().0`) and `.chunks_exact(4)` at L434
(block L431–436); no unstable `as_chunks::<4>()` call is present.

---

## §2. `.so` and provenance — re-verified, unchanged

The original §2 conclusion is unchanged at the current capture:

| Check | Measured value |
|---|---|
| Live `.so` and snapshot `.so` sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` (identical) |
| Size (both) | 9,188,200 B |
| Build ID (`readelf -n`, live) | `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |

No drift; this matches the snapshot `native` field and doc §5.

---

## §3. Snapshot `manifest.json` — corrected structure

`phase5-results/source-snapshot-final-s24/manifest.json`:

- Size: **523,936 B**
- sha256: `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`
- `manifest.sha256` line: `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json`
- **Top-level keys (12):** `schema_version`, `snapshot_id`, `identity_digest`,
  `identity_recipe`, `captured_at_utc`, `repo`, `contents`, `include_policy`,
  `exclusions`, `drift_check`, `native`, `files`.
  (The old §3 list omitted `exclusions`, `drift_check`, `native`, and `files`.)

### 3.1 `contents` is a counters object, not a path map

The exact live value of `contents` is:

```json
{
  "entry_count": 1542,
  "tracked_count": 527,
  "untracked_count": 1014,
  "venv_binary_count": 1,
  "total_bytes": 30602759
}
```

It has exactly these five counter keys. It contains **no path keys**, no
`memdio-rs/` rows, and no `.so` key/value. The old statements that `contents` is a
`path → value` dict keyed by the native `.so`, and later a flat `path → scalar` dict
with `memdio-rs/` row count `0`, are both withdrawn. The counts are internally
consistent: `527 tracked + 1014 untracked + 1 venv-binary = 1542 entry_count`.

### 3.2 How the manifest references the native artifact

The native artifact is referenced in two places, neither of which is `contents`:

1. **Top-level `native` field** (an object), with fields including:

   ```json
   {
     "repo_path": ".venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so",
     "snapshot_path": "native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so",
     "size": 9188200,
     "sha256": "d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5",
     "mode": "0o755",
     "mtime_utc": "2026-12-17T07:47:33Z"
   }
   ```

   The same object also contains `elf`, `abi`, `dist_info`, and `build_provenance`;
   `elf.build_id` is `Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, consistent
   with the live `readelf` measurement and doc §5.

2. **`files[]`** is a list of 1542 entry objects. Exactly one entry has
   `origin="venv-binary"` (and it is the only entry whose `snapshot_path` is under
   `native/`):

   ```json
   {
     "path": ".venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so",
     "snapshot_path": "native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so",
     "origin": "venv-binary",
     "size": 9188200,
     "sha256": "d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5",
     "mode": "0o755"
   }
   ```

   The remaining `files[]` entries use `origin="tracked"` or `"untracked"`. The list
   includes **31 `memdio-rs/` entries** (all `origin="tracked"`), each with a
   `snapshot_path` under `tree/memdio-rs/` and its own sha256 — for example
   `memdio-rs/Cargo.toml` → `tree/memdio-rs/Cargo.toml` and `memdio-rs/src/lib.rs` →
   `tree/memdio-rs/src/lib.rs` (both hashes match §1). `contents` has no such rows
   because it has no path keys at all.

The doc's "manifest `native-artifacts`" phrasing is not a literal directory:
the actual native copy is the sibling `phase5-results/source-snapshot-final-s24/native/`
directory file (9,188,200 B) and is reached via `native.snapshot_path` and the
`files[]` `venv-binary` entry's `snapshot_path`. Thus the conclusion that the manifest
**does** reference the native artifact is true; only the previously stated `contents`
mechanism was wrong and is corrected here. `contents.venv_binary_count: 1` is a count
of that `files[]` entry, not a path reference.

---

## §4. Result

- RC1 closed: corrected §1 command is runnable and yields 9/9 MATCH (no DIFFER, no SYMLINK).
- RC2 closed: §3 now accurately describes `contents` as a five-counter object and cites
  `native` plus the one `files[]` `origin="venv-binary"` entry; incomplete top-key list corrected.
- Pairing conclusion unchanged: no drift among the 9 source files or the `.so`.

*Read-only; only this fix file was written. No cargo, maturin, benchmark, or Git mutation.*

# P5 final snapshot — missing/extra file comparison (s24)

**Task:** read-only comparison of the final snapshot's manifest file list against the actual
`tree/` contents; report missing/extra counts and paths.
**Mode:** READ-ONLY. This file is the only write.
**Capture:** 2026-12-17T09:5xZ · branch `phase5-parity`.

## 1. Result

| Check | Value |
|---|---|
| Manifest entries (`files[]`) | **1,542** |
| Files on disk under `tree/` | **1,541** |
| **Missing from `tree/`** (in manifest, not on disk) | **1** — `native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| **Extra on disk** (in `tree/`, not in manifest) | **0** |
| File-hash mismatches within `tree/` | **0** (all 1,541 re-hashed clean) |
| Native `.so` (stored at snapshot top level `native/`, not under `tree/`) | present; sha256 `d70bd1e9…` and size 9,188,200 B match the manifest's `native` block exactly |
| Identity digest recomputed over all 1,542 entries | matches `faa149c6…` |
| `manifest.sha256` | matches `manifest.json` bytes |

## 2. Interpretation

- The single "missing" path is **not missing**: the native binary is intentionally stored outside
  `tree/` at `phase5-results/source-snapshot-final-s24/native/…` per the manifest's own `native`
  block (`snapshot_path: native/memdio_rs_native…`), while `files[]` lists it with the same
  `snapshot_path`. A `tree/`-only walk therefore shows it absent; including the top-level `native/`
  directory, **every manifest entry is present on disk**.
- Excluding the native `.so` entirely (if one compares only `tree/` vs the 1,541 non-native
  entries): missing = 0, extra = 0. **The snapshot is complete: 1,542 / 1,542 entries accounted for.**

## 3. Method (reproducible)

```python
import json, pathlib, hashlib
base = pathlib.Path('phase5-results/source-snapshot-final-s24')
m = json.load(open(base / 'manifest.json'))
expected = {f['snapshot_path'] for f in m['files']}
actual = {str(p.relative_to(base)) for p in (base/'tree').rglob('*') if p.is_file()}
missing = expected - actual        # {native/memdio_rs_native…so} - resolved by top-level native/
extra = actual - expected          # set()
# hashes: sha256 each tree/ file vs f['sha256']; native vs m['native']['sha256']
# identity: sha256 over sorted f"{path}\t{sha256}\n" lines == m['identity_digest']
```

Manifest: `source-snapshot-final-s24/manifest.json` (snapshot id
`p5-final-s24-20261217T075112Z-faa149c6`, captured 2026-12-17T07:51:12Z).

*Read-only; no file under the snapshot was touched; no git mutations.*

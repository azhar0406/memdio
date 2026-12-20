# P5 C8 red/green evidence facts (s26)

**Task:** Verify the live C8 red-leg and native-green evidence file identities, sizes, and line counts.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** Both requested live artifacts match their expected sizes, line counts, and SHA-256 prefixes; both are tracked with no scoped working-tree modifications.

| Evidence file | Bytes | Lines | SHA-256 | Git blob |
|---|---:|---:|---|---|
| `phase5-results/c8-red-leg-scratch-venv.txt` (red leg) | **35,134** | **634** | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| `phase5-results/c8-native-green-run.txt` (green run) | **1,212** | **11** | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | `441bd6c8e1c0a8465263fd37996988de96f41b47` |

Checked with `wc -lc`, `sha256sum`, independent byte/newline counts, `git ls-files --stage`, and scoped `git status --short`. Both files are newline-terminated and contain no CR bytes. This confirms current artifact identity only; neither historical C8 run was repeated.

## Scope compliance

Only `plans/work-p5-c8-evidence-facts-ss-s26.md` was created. The evidence files and Git state were left unchanged. No tests or benchmarks were run.

The memdio memory write timed out; no memory entry was confirmed. This does not affect the live-file verification.

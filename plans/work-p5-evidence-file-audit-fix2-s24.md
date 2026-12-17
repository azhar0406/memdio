# Phase 5 evidence-file audit — fix 2 (s24)

**Purpose:** address `plans/review-p5-evidence-file-audit-fix-s24.md` (CHANGES_REQUESTED) against `plans/work-p5-evidence-file-audit-fix-s24.md`.  
**Mode:** read-only. No evidence, snapshot, source, or prior audit file was modified; no tests/builds, Git mutations, or benchmarks were run.  
**Correction scope:** inventory timestamp and bounds; recorded-versus-inferred outcomes; snapshot/build provenance; C5/C7 header gaps; superseded C12 history.

## 1. Timestamped bounded inventory

The prior audit's file-set scope remains **top-level regular files directly under `phase5-results/`**, matching case-insensitive basename substring `s24` or `final`. It excludes nested directory contents (including snapshot trees and C12 raw logs); those support data are not silently counted as top-level evidence. The original inventory did not record when its mutable scan occurred. This fix therefore **recaptured** it and records the actual scan timestamp.

**Inventory capture:** `2026-12-17T08:52:27Z` (UTC, captured immediately before enumeration in the same shell invocation). The scan returned **13** files. Reproduction from repository root:

```bash
date -u +%Y-%m-%dT%H:%M:%SZ
python3 - <<'PY'
from pathlib import Path
root = Path('phase5-results')
matches = sorted(
    p for p in root.iterdir()
    if p.is_file() and ('s24' in p.name.lower() or 'final' in p.name.lower())
)
print(f'count={len(matches)}')
for p in matches:
    print(p.as_posix())
PY
```

The observed inventory, classified rather than conflated:

| Class | Count | Files |
|---|---:|---|
| C1/C2/C3 run evidence (three pre-freeze plus three final) | 6 | `c1-goldens-check-s24.txt`; `c1-goldens-check-final-s24.txt`; `c2-byte-parity-s24.txt`; `c2-byte-parity-final-s24.txt`; `c3-native-python-byte-parity-s24.txt`; `c3-native-python-byte-parity-final-s24.txt` |
| C5/C6/C7 run evidence | 3 | `c5-codec-determinism-s24.txt`; `c6-loader-pipeline-parity-s24.txt`; `c7-optout-leg-s24.txt` |
| Superseded C12 summary (not a current C12 result) | 1 | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` |
| Supporting provenance/integrity files (not run records) | 3 | `source-snapshot-s24-provenance-amendment-01.json`; `source-snapshot-s24-provenance-amendment-01.sha256`; `source-snapshot-s24-verify-v2.py` |
| **Total** | **13** | **9 run records + 1 superseded summary + 3 supporting files** |

This is a timestamped inventory of that bounded, nonrecursive filename scope, not a claim to inventory every file under `phase5-results/`, every nested run log, or every historical evidence artifact. Snapshot directories/manifests and C12 raw files are considered separately below; support artifacts remain separate from test/run evidence.

## 2. Snapshot pairing and identity — retained findings

Both snapshot manifests and their `.sha256` sidecars were read. Recomputed SHA-256 values match the sidecars:

| Snapshot | Snapshot ID | Manifest SHA-256 | Identity digest | Manifest entries / bytes |
|---|---|---|---|---:|
| Earlier stable: `phase5-results/source-snapshot-s24/` | `p5-stable-s24-20261217T043400Z-07a76158` | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` | 691 / 18,850,739 |
| Final: `phase5-results/source-snapshot-final-s24/` | `p5-final-s24-20261217T075112Z-faa149c6` | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | 1,542 / 30,602,759 |

The six pre-freeze C1/C2/C3/C5/C6/C7 records cite the earlier snapshot; the three final C1/C2/C3 records cite the final snapshot. Those are distinct, correctly paired manifests; do not compare an old record's digest against the final manifest. The superseded C12 summary has no snapshot path/digest/ID/identity and is not assigned one. A matching digest identifies the manifest named by a record; it does **not**, by itself, prove live source, interpreter/dependencies, binary, or execution inputs matched every snapshot entry.

## 3. Corrected run-result and provenance details

### C3 final output — literal result versus absent counters

`phase5-results/c3-native-python-byte-parity-final-s24.txt` records the command, working directory, timestamps, exit code 0, complete merged output and `C3-VERDICT=PASS`. Its literal pytest summary is:

```text
...........                                                              [100%]
11 passed in 1.29s
```

It does **not** explicitly print `0 skipped` or `0 errors` (nor a separate failure counter). Therefore the corrected inventory records **11 passed; exit 0; PASS verdict**, and explicitly marks skip/error/failure counters as **not separately reported in the captured summary**. Do not upgrade the compact output to explicit `0 skipped` / `0 errors` metadata. The prior audit row's explicit counters were overstated. The old C3 output may contain a more detailed summary, but it does not supply missing counters for this distinct final run.

The final C3 header identifies the final snapshot (`b3944c7e…`, ID `p5-final-s24-20261217T075112Z-faa149c6`) and the rebuilt native binary (`d70bd1e9…`, 9,188,200 bytes, BuildID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, mtime 07:47:33Z); it records the 1.85.0 / PyO3 0.29.3 build window. This is contemporaneous provenance, not an independently reproduced build.

### Superseded C12 pre-toolchain-fix summary — failed first attempt plus successful rerun

`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` is a superseded historical summary, not the later C12 contract/result. Its header says the required command sequence ran in `/home/node/work/memdio/memdio-rs`; it then explicitly records an earlier standalone `cargo deny check` from repository root `/home/node/work/memdio` that exited **1** because that directory contains no `Cargo.toml`. `cargo deny check` requires a Cargo project as its working directory; rerunning it from `memdio-rs` exited 0, with root `deny.toml` found by walking upward.

Keep the failed attempt distinct from the corrected sequence. The subsequent correctly scoped sequence reports fmt, clippy, tests (115 total), machete and deny each exit 0, and the exact chained command `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. The historical C12 record also has 1.100.1 tool versions and license-not-encountered warnings despite deny's exit 0. It does not have snapshot identity and cannot establish the later 1.85.0 C12 result. The audit's earlier shorthand “all five PASS / exit 0” described the corrected sequence but omitted the separately recorded root-level failed invocation; this fix includes both.

## 4. Corrected snapshot/build provenance amendment

`phase5-results/source-snapshot-s24-provenance-amendment-01.json` is a **supporting corrective interpretation record**, not a test. It applies only to earlier snapshot ID `p5-stable-s24-20261217T043400Z-07a76158`, identity `07a76158…`, manifest digest `dbaf5a1d…`; it does not apply to or replace final-snapshot/final-C12 provenance. Its `.sha256` sidecar matches the JSON bytes: `a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5`.

The amendment makes the following specific findings; do not reduce them to “build bytes unknown” alone:

- The earlier C3 native binary (`9db3e059…`, 8,983,984 bytes, BuildID `7dea2b5975009d3c8ecb0eb4510f601bd4f7cfb9`, mtime 03:38:16Z) is identifiable, but its build is not independently reproduced and no build log is retained. The recorded contemporaneous toolchain is rustc/cargo 1.79.0; 1.100.1 was the ambient rustup default captured at repository root, **not** established as the binary's compiler. Even 1.79.0 remains reported rather than independently proven for that binary.
- The snapshot records source hashes at capture time, 04:34Z, after the binary build at 03:38:16Z. The amendment states `memdio-rs/src/lib.rs` and `memdio-rs/src/dsp.rs` were modified at 04:08Z, after the build and before snapshot; consequently the historical build inputs differ from snapshot-time inputs in at least those two files. `build.rs` was modified around 04:36Z, also after the binary build (around and just after the snapshot capture). Exact build-time bytes for `lib.rs`, `dsp.rs`, `Cargo.lock`, and other unknowns were not preserved. Do not assert that the historical binary was built from the earlier snapshot as captured.
- The amendment also withdraws prior unsupported Cargo manifest/lock hashes and supplies the preserved snapshot-time values: `memdio-rs/Cargo.toml` `27b19b82692cde5deed4db93992e6e30b11ca9f0641c1707b0af326af3a8d1ed` (4,029 B); `memdio-rs/Cargo.lock` `710a5bee35b4ecf7085ca94d832f4d3828c6a5b021f4e4f08a6371cee55263fb` (21,749 B). These are verified snapshot-time values, **not** proof of build-time input identity.
- Other unresolved build provenance includes exact rustc 1.79.0 commit/host image, build environment variables, linker/system library versions and a retained build log or byte-identical rebuild. The amendment reports snapshot bytes unchanged (691/691 files, 18,850,739 bytes); it is interpretive and does not alter the snapshot.

Matching hashes, binary metadata and contemporaneous headers remain useful traceability evidence but cannot prove the live worktree or executable inputs matched all snapshot entries. The final C1/C2/C3 records describe a separate rebuilt binary from the earlier historical C3 binary. The final records were run after the final snapshot capture; snapshot self-check establishes snapshot integrity, not equality of all live/runtime inputs at test time. No live equality check or build was performed for this audit.

## 5. Per-file provenance gaps required by the review

- **C5 — `phase5-results/c5-codec-determinism-s24.txt`:** it records `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` and full manifest SHA-256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`. It does **not** record the snapshot ID or identity digest. The path and digest identify the manifest, but the missing ID/identity are header traceability gaps; do not fill them from adjacent evidence or call them present.
- **C7 — `phase5-results/c7-optout-leg-s24.txt`:** the recorded command is relative (`MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`) and the header gives no explicit current working directory. The captured result is exit 0 / 16 passed; the command's execution directory is **not explicitly established by this header**. Do not infer `/home/node/work/memdio` from other records. It also has only a single timestamp, no start/end interval, abbreviated HEAD `64fae9b`, a manifest digest but no snapshot path/ID/identity, and no Debian distribution label (uname alone is present).
- **Other older records:** C1-old and C6 carry a correct earlier-snapshot digest but omit path/ID/identity; C3-old has rounded start and no end; C12 pre-toolchain summary lacks all snapshot identity; C1/C2/C3 final pair to the final snapshot. These are completeness differences, not cross-snapshot mismatches. The host labels “Debian 12 userland” and Ubuntu-built Linux kernel uname are not contradictory.

## 6. Corrected compact inventory of run records

This table states the recorded outcomes at the level supported by each file and flags the fixes required by the review. It is not a re-run or an upgrade of any underlying verdict.

| File | Snapshot / provenance reference | Recorded outcome and material qualification |
|---|---|---|
| `c1-goldens-check-s24.txt` | Earlier digest `dbaf5a1d…`; header has no snapshot path/ID/identity. | Two checks exit 0. Earlier snapshot pairing is correct; header has less environment detail than final record. |
| `c1-goldens-check-final-s24.txt` | Final ID `p5-final-s24-20261217T075112Z-faa149c6`; digest `b3944c7e…`; identity `faa149c6…`. | Both checks exit 0; PASS. Header capture follows snapshot capture; digest is not live-input equivalence proof. |
| `c2-byte-parity-s24.txt` | Earlier snapshot ID `p5-stable-s24-20261217T043400Z-07a76158`; digest `dbaf5a1d…`; identity `07a76158…`. | Exit 0; 72 passed; Rust/Cargo 1.100.1 recorded for this pre-freeze run, not the final toolchain. |
| `c2-byte-parity-final-s24.txt` | Final ID/digest/identity as above. | Exit 0; 72 passed; PASS; after snapshot capture; identity citation does not prove live-input equality. |
| `c3-native-python-byte-parity-s24.txt` | Earlier snapshot; historical binary `9db3e059…`; amendment applies. | Exit 0; 11 passed in the older run record; timing rounded. Historical compiler/source provenance is qualified by amendment. |
| `c3-native-python-byte-parity-final-s24.txt` | Final snapshot; rebuilt binary `d70bd1e9…`, BuildID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`. | Literal final output: `11 passed in 1.29s`; exit 0; PASS. **No explicit skipped/error/failure counters in the captured summary.** |
| `c5-codec-determinism-s24.txt` | Earlier snapshot manifest path + full digest; no ID or identity digest. | Exit 0; 4 passed; 0 skipped/failed recorded; skip check PASS. CWD explicitly recorded. |
| `c6-loader-pipeline-parity-s24.txt` | Earlier digest `dbaf5a1d…`; no snapshot path/ID/identity in header. | Exit 0; 12 passed; 0 skipped/failed recorded. |
| `c7-optout-leg-s24.txt` | Earlier digest `dbaf5a1d…`; no path/ID/identity; no explicit CWD. | Exit 0; 16 passed. Relative command; single timestamp; short HEAD. Do not infer CWD. |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | No snapshot identity; superseded, actual Rust/Cargo 1.100.1. | Separate initial root `cargo deny check` exit 1 (no Cargo.toml); corrected invocation from `memdio-rs` exit 0; five-step correctly scoped chain exit 0. Historical, not evidence for later C12 contract. |

The provenance amendment JSON and hash sidecar, verifier script, manifests, manifest sidecars, and raw test logs are classified as supporting material rather than additional run records. The earlier audit's wider bounded set remains **nine current run-evidence text records + one superseded C12 summary + three support files**, not 13 equivalent test results.

## 7. Corrected conclusion

The 13 top-level matches were re-enumerated at `2026-12-17T08:52:27Z` under the declared nonrecursive basename rule and separated into nine current run records, one superseded C12 summary, and three supporting files. Earlier and final snapshot manifests remain correctly paired and digest-verified. The final C3 row now reports only the captured `11 passed` summary rather than inventing explicit skip/error counters; the superseded C12 record now includes its failed repository-root `cargo deny` attempt and the successful project-directory rerun/chain. Historical build provenance is qualified to state that at least `lib.rs` and `dsp.rs` changed after the old binary build and before snapshot capture; C5's absent ID/identity and C7's absent CWD are explicit gaps. Hashes identify cited snapshot manifests but do not prove execution against identical live inputs.

*Read-only audit correction; no evidence verdict was independently rerun or upgraded.*

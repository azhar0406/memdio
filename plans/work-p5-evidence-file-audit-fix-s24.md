# Phase 5 evidence-file audit — corrected full scope (s24)

**Review addressed:** `plans/review-p5-evidence-file-audit-s24.md` (CHANGES_REQUESTED).  
**Compared with:** `plans/work-p5-evidence-file-audit-s24.md` (two-file subset; its conclusion is
superseded here).  
**Mode:** read-only. No source/evidence/snapshot file was changed; no tests, builds, Git mutations,
or benchmarks were run. Hashes below were computed by read-only file reads.

## 1. Scope and counting rule

The audit scope is the **top-level regular files directly under `phase5-results/`** whose basename
contains `s24` or `final` (case-insensitive). This avoids counting preserved snapshot-tree copies
as fresh run evidence. The sweep finds:

- **9 current C1/C2/C3/C5/C6/C7 run-evidence text records**: six C1/C2/C3 records (three
  pre-freeze, three final) plus C5/C6/C7. This matches the review's “nine” test/verification
  evidence-file count.
- **1 additional matching text file**, `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`,
  is a superseded pre-toolchain-fix C12 summary, inventoried separately rather than counted as a
  current run-evidence file.
- **3 supporting artifacts**, not run records: the source-snapshot provenance amendment JSON, its
  SHA-256 sidecar, and the v2 snapshot-verifier Python script.
- Separate directories are present for `source-snapshot-s24/`, `source-snapshot-final-s24/`, and
  multiple C12 raw logs. They are not counted as top-level files. Snapshot manifests are checked
  separately below; raw output does not automatically constitute a separately headered record.

This explicit scope is broader than the previous report's two C1 files. It is not a claim that every
file throughout every nested `phase5-results/` directory or every historical C12 raw log was audited.
The matching top-level files and their header/results are enumerated individually in §3.

## 2. Snapshot identities: verified and correctly paired

Both `manifest.json` files exist. Their SHA-256 digests were recomputed and match each directory's
`manifest.sha256` sidecar:

| Snapshot | Snapshot ID | Manifest SHA-256 (recomputed) | Identity digest | Manifest entries / bytes |
|---|---|---|---|---:|
| `phase5-results/source-snapshot-s24/` (earlier stable snapshot) | `p5-stable-s24-20261217T043400Z-07a76158` | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` | 691 / 18,850,739 |
| `phase5-results/source-snapshot-final-s24/` | `p5-final-s24-20261217T075112Z-faa149c6` | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | 1,542 / 30,602,759 |

**Correct pairing:** `c1-goldens-check-s24.txt`, `c2-byte-parity-s24.txt`,
`c3-native-python-byte-parity-s24.txt`, `c5-codec-determinism-s24.txt`,
`c6-loader-pipeline-parity-s24.txt`, and `c7-optout-leg-s24.txt` cite the earlier `dbaf5a1d…`
snapshot. The three `*-final-s24.txt` records for C1/C2/C3 cite the final `b3944c7e…` snapshot.
In particular, the earlier C1 digest must **not** be validated against the final manifest: they
are different snapshots, both present and independently digest-verified. The C12 pre-toolchain-fix
report contains no snapshot manifest identity and is not assigned one here.

The earlier snapshot's `source-snapshot-s24-provenance-amendment-01.json` applies specifically to
snapshot ID `p5-stable-s24-20261217T043400Z-07a76158`, identity `07a76158…`, and manifest digest
`dbaf5a1d…`. Its sidecar hash reproduces as
`a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5`. The amendment retracts a
claim that Rust/Cargo 1.100.1 built the earlier native binary: that was ambient capture toolchain;
1.79.0 is reported by contemporaneous records but not independently proven. It also says the exact
build-time source inputs are unknown and no build log/reproducible rebuild is retained. It does not
apply to the final snapshot or replace the final C12 build record.

### What matching hashes establish—and do not establish

A cited matching digest establishes which manifest a record names and that the manifest bytes are
available with that digest. It is not proof that the live worktree, interpreter/dependencies, or
binary at test execution matched every snapshot entry. The pre-freeze C3 record identifies a native
binary with SHA-256 `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3`, size 8,983,984,
mtime 03:38:16Z; that is the historical binary recorded in the earlier snapshot/amendment. The
final C1/C2/C3 headers instead identify the rebuilt binary with SHA-256
`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, size 9,188,200, BuildID
`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, mtime 07:47:33Z, and record the 1.85.0 / PyO3 0.29.3
build at 07:47:29–07:47:33Z. These are distinct native builds and must not be conflated.

The final header's `source_matches_build_inputs: True` and listed hashes are contemporaneous
provenance evidence, not an independent reproducible-build result. Its cited raw build log is a live
path outside the final snapshot. The final-snapshot audit
(`plans/work-p5-final-freeze-audit-fix-s24.md`) further qualifies snapshot completeness, excluded
environment inputs, and provenance. Likewise, the snapshot verifier's default integrity PASS is not
live-tree equality; the in-snapshot verifier's checksum can fail open when `manifest.sha256` is
absent, and the v2 integrity-only verifier does not by itself establish a final-policy strict live
comparison. No live comparison or build was performed in this audit.

## 3. Per-file run-evidence header audit

`Versions` below lists what each record actually states, not an inferred complete environment.
`Snapshot` lists the exact manifest reference in the record; `—` means no snapshot reference was
found, not that it used the nearest snapshot. `Missing/inconsistent` identifies explicit header gaps
or cross-record differences relevant to provenance; fields not applicable to the command are marked
N/A. Exit/pass results are transcribed from files, not rerun.

| File (all under `phase5-results/`) | Command; stated versions | Host/uname; UTC | Exit / result | Snapshot reference | Missing or inconsistent fields / assessment |
|---|---|---|---|---|---|
| `c1-goldens-check-s24.txt` | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` twice; Python 3.11.2 | Debian 12; uname `a7yr9xquq7`, Linux 7.0.0-38-generic (Ubuntu kernel build), x86_64; 07:45:11–07:45:12Z | Both exit 0; “PASS (both checks exit 0)” | Digest `dbaf5a1d…`; earlier snapshot, confirmed against its manifest. No path, snapshot ID, or identity digest in header. | No Python executable/build/runtime dependency detail beyond version; no test-runner version needed for this script. Old snapshot reference is correct, but header is less complete than final capture. |
| `c1-goldens-check-final-s24.txt` | Absolute `.venv/bin/python …gen_parity_goldens.py --check` twice; Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0 recorded in environment block | uname as above; Debian 12; evidence-header capture 07:52:11Z; command runs 07:52:10–07:52:11Z | Both exit 0; `C1-VERDICT=PASS` | `source-snapshot-final-s24/`; ID `p5-final-s24-20261217T075112Z-faa149c6`; digest `b3944c7e…`; identity `faa149c6…`; self-check PASS | Correct final pairing. Header capture follows snapshot capture; final binary metadata is from the 07:47 build window. Manifest digest is not proof the live inputs at command time were identical. |
| `c2-byte-parity-s24.txt` | `cd memdio-rs && cargo test --locked --test byte_parity`; Cargo/rustc 1.100.1 | Host `a7yr9xquq7`; uname Linux 7.0.0-38-generic; pre-run 06:51:06Z, written 06:51:53Z | Exit 0; test output reports 72 passed, 0 failed | `source-snapshot-s24/`; ID `p5-stable-s24-20261217T043400Z-07a76158`; digest `dbaf5a1d…`; identity `07a76158…` | Correct earlier snapshot. Compiler versions are ambient 1.100.1 despite earlier snapshot's Rust pin/history; output does not claim these are the final 1.85.0 toolchain results. No separate Debian OS label in header. |
| `c2-byte-parity-final-s24.txt` | `cargo test --locked --test byte_parity`; Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0 recorded | uname as above; Debian 12; capture 07:52:13Z; run 07:52:11–07:52:13Z | Exit 0; 72 tests passed; `C2-VERDICT=PASS` | Final snapshot ID `p5-final-s24-20261217T075112Z-faa149c6`; digest `b3944c7e…`; identity `faa149c6…`; self-check PASS | Correct final pairing. Binary is final 07:47:33 build. Test was after freeze; hash linkage is an identity citation, not a live-input equivalence proof. |
| `c3-native-python-byte-parity-s24.txt` | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`; Python 3.11.2, pytest 9.2.0; native package versions memdio 0.2.0 / extension 0.1.0 | Debian userland 12; uname as above; rounded UTC start 06:51Z (no seconds/end) | Exit 0; 11 passed, 0 failed, 0 skipped, 0 errors | Earlier snapshot ID `p5-stable-s24-20261217T043400Z-07a76158`; digest `dbaf5a1d…`; identity `07a76158…` | Correct earlier pairing. Historical native `.so` hash `9db3e059…` / 8,983,984 B, built 03:38:16Z; provenance amendment applies and retracts exact build-tool/source claims as described above. Rounded time and absent end time reduce precision. |
| `c3-native-python-byte-parity-final-s24.txt` | Absolute `.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`; Python 3.11.2, pytest 9.2.0, rustc/cargo 1.85.0, maturin 1.16.0, PyO3 0.29.3 | uname as above; Debian 12; header 07:52:14Z; run 07:52:13–07:52:14Z | Exit 0; 11 passed, 0 failed, 0 skipped, 0 errors; `C3-VERDICT=PASS` | Final snapshot ID `p5-final-s24-20261217T075112Z-faa149c6`; digest `b3944c7e…`; identity `faa149c6…`; self-check PASS | Correct final pairing. Records rebuilt `.so` `d70bd1e9…` / 9,188,200 B and 07:47:33Z mtime, not the old C3 binary. Build provenance is strong but not an independently reproduced build; see §2. |
| `c5-codec-determinism-s24.txt` | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`; Python 3.11.2, pytest 9.2.0 | Host `a7yr9xquq7`; uname Linux 7.0.0-38-generic; 06:50:49–06:50:52Z | Exit 0; 4 passed, 0 skipped/failed; skip check PASS | `source-snapshot-s24/manifest.json`; digest `dbaf5a1d…` | Correct earlier snapshot. Explicit cwd and Python platform/glibc are recorded; no full distro label or native binary hash. No Rust toolchain is needed for command header. |
| `c6-loader-pipeline-parity-s24.txt` | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`; Python 3.11.2, pytest 9.2.0 | Debian 12; uname as above; 07:14:38–07:14:50Z | Exit 0; 12 passed, 0 skipped/failed | Digest `dbaf5a1d…`; earlier snapshot, verified against its manifest. No snapshot path/ID/identity in header. | Correct earlier digest. Header has full start/end and environment. Missing explicit snapshot path/ID/identity is a traceability gap, not a wrong digest. |
| `c7-optout-leg-s24.txt` | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`; Python 3.11.2, pytest 9.2.0 | Host `a7yr9xquq7`; uname Linux 7.0.0-38-generic; one UTC timestamp 06:51:07Z, no start/end interval | Exit 0; 16 passed | Digest `dbaf5a1d…`; earlier snapshot, verified. No path/ID/identity in header. | Correct earlier digest. Header has no Debian distribution label, no exact run end, and abbreviated HEAD `64fae9b`; it records Python/pytest. Do not infer missing precision. |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | Chained fmt/clippy/test/machete/deny verification; per-step commands/versions recorded, actual rustc/cargo 1.100.1; report text says toolchain “stable” | Debian 12; uname as above; individual times 04:35:18–04:35:43Z | Historical report says all five PASS / exit 0; 115 tests reported | **No snapshot path, digest, ID, or identity in this record.** | Superseded pre-toolchain-fix evidence. Its “stable” wording is not an exact pin; environment block reports 1.100.1. Do not use it as evidence for the later 1.85.0 C12 contract. It is included in this bounded filename scope but is not a current C12 result. |

### Header anomalies / limits across the ten run records

1. **Snapshot identity mismatch in the former audit, not in these correctly paired headers:** the
   earlier C1/C2/C3/C5/C6/C7 records use `dbaf5a1d…`; the final C1/C2/C3 records use `b3944c7e…`.
   C1/C6/C7 older records provide only a digest, not the full snapshot path/ID/identity; C5 and C2/C3
   older records provide more identifying fields. These are completeness differences, not evidence
   that the old digest belongs to the final snapshot.
2. **No uniform header schema:** fields naturally vary by command, but C1-old, C6, and C7 lack some
   snapshot-path/identity fields; C3-old and C7 give only rounded/single-point time rather than
   start/end; C12 has no snapshot identity at all. Do not fill these gaps from neighboring records.
3. **Host naming:** the host is Debian 12 userland while `uname` reports an Ubuntu-built Linux
   kernel. Some records state both; others provide only uname. This is not a host contradiction.
4. **Toolchain/build provenance differs between runs:** pre-freeze C2 explicitly used Rust/Cargo
   1.100.1; old C3 used a historical binary and its amendment retracts a definitive toolchain claim.
   Final C1/C2/C3 cite a separately rebuilt 1.85.0 / PyO3 0.29.3 binary. The pre-toolchain-fix C12
   summary is superseded and itself reports actual 1.100.1 despite calling it stable.
5. **Final-tree drift:** all final C1/C2/C3 tests were run after the final snapshot was captured; the
   header's snapshot self-check establishes snapshot integrity, not equality of current live source
   and runtime inputs during execution. Exact execution identity remains unproven by headers alone.

## 4. Supporting artifacts (separate from run evidence)

| File | Role and verified fields | Treatment |
|---|---|---|
| `source-snapshot-s24-provenance-amendment-01.json` | Corrective interpretation record, created `2026-12-17T07:52:00Z`, applies only to earlier stable snapshot `p5-stable-s24-20261217T043400Z-07a76158` / `dbaf5a1d…`; retracts ambient 1.100.1 as build compiler and states exact historical build inputs are unknown. | Supporting provenance amendment, not a test run. JSON `amendment_id`, `nature`, and target snapshot were read; sidecar hash independently verified. |
| `source-snapshot-s24-provenance-amendment-01.sha256` | `a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5  source-snapshot-s24-provenance-amendment-01.json` | Integrity sidecar only; not execution evidence. |
| `source-snapshot-s24-verify-v2.py` | Companion verifier supporting external expected-manifest digest and optional live modes. | Supporting executable script, not a run result. The final freeze audit notes its integrity-only PASS does not prove final-policy strict live equality; no live mode was run here. |

The manifest files and sidecars under each snapshot directory were also read and their digests
recomputed, as shown in §2. They are snapshot support records, not additional executed test files.

## 5. Corrected conclusion

The earlier two-file audit and its statement that the final snapshot could not be verified are
incorrect. Both snapshot manifests exist and hash correctly; each evidence record maps to its own
referenced snapshot as tabulated. The wider declared top-level filename scope contains nine current
run-evidence text records, one separately identified superseded C12 summary, and three supporting
artifacts. Their command/result metadata is now reported per file, including absent fields and
stale/inconsistent provenance. Cited digest agreement must be read as a
snapshot-identity link—not as proof that the live execution environment matched the snapshot. The
final C1/C2/C3 runs and rebuilt binary are distinct from the earlier C1/C2/C3 records and historical
native binary, and the older provenance amendment applies only to that earlier snapshot.

---

*Audit performed read-only. This report supersedes `plans/work-p5-evidence-file-audit-s24.md`; it
does not change or upgrade any underlying evidence verdict.*

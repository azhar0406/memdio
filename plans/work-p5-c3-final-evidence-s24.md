# P5 Criterion 3 — final evidence audit (session 24)

**Date:** 2026-12-17 UTC
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** Read-only inspection; no cargo/maturin run, no source edits, no Git mutations
**Verdict:** **C3 PASS (local-only), against the rebuilt native binding and the final frozen snapshot.** Non-blocking provenance gaps are listed in §6.

---

## 1. Inputs inspected

| Input | Status | Identity |
|---|---|---|
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` | PRESENT | 5,516 B; mtime `2026-12-17T07:52:14Z`; sha256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| `phase5-results/source-snapshot-final-s24/manifest.json` | PRESENT | sha256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| `phase5-results/source-snapshot-final-s24/manifest.sha256` | PRESENT | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json` |
| `phase5-results/source-snapshot-final-s24/verify_snapshot.py` | PRESENT | Snapshot verifier; self-check and `--repo` modes |
| `phase5-results/source-snapshot-final-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | PRESENT | sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | PRESENT | Same sha256; size 9,188,200 B; mtime `2026-12-17T07:47:33Z` |
| `plans/work-p5-c12-toolchain-fix-s24.md` | PRESENT | C12 record; same native hash/Build ID and build-input hashes |
| `plans/work-p5-c3-snapshot-evidence-s24.md` | PRESENT | Historical C3 snapshot report; prior stale-binding concern |

The final snapshot README records snapshot id
`p5-final-s24-20261217T075112Z-faa149c6`, captured at
`2026-12-17T07:51:12Z`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.

---

## 2. Snapshot self-verification (independent)

Commands run read-only from `/home/node/work/memdio`:

```bash
python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py
python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py --repo /home/node/work/memdio
```

Observed self-check:

```text
OK   manifest.json sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
OK   identity_digest faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
OK   snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes
RESULT: PASS
```

Observed live-check:

```text
OK   manifest.json sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
OK   identity_digest faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
OK   snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes
WARN live worktree differs from snapshot for 2 file(s):
       phase5-results/source-snapshot-s24-verify-v2.py (content changed)
       status.md (content changed)
OK   tracked-file set matches (527 files)
OK   native .so sha256 d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
RESULT: PASS
```

The two live-drift files are not C3 inputs or the native binding. The C3 evidence itself was
captured at `07:52:14Z`, after the snapshot; the live check was performed during this audit and the
native `.so` still matches.

---

## 3. Native rebuilt binding provenance

### 3.1 Binary identity

| Source | Hash / value |
|---|---|
| Live `.so` | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| Final snapshot `native/*.so` | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| C3 evidence header (line 17) | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| C12 record §5 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| Size | 9,188,200 B |
| mtime | `2026-12-17T07:47:33Z` |
| ELF Build ID | `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| ABI | `cpython-311-x86_64-linux-gnu` (CPython 3.11.2) |

The native hash is identical in all four locations. The C12 record records the same hash and Build
ID, and the final snapshot preserves the `.so` under `native/`.

### 3.2 Build command and toolchain

The C3 header and `manifest.json` native provenance record:

```text
exact_build_command:
  cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked
working_directory: memdio-rs (repo root /home/node/work/memdio)
build window: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z
build task: P5-C12-TOOLCHAIN-FIX (s24)
toolchain: maturin 1.16.0; rustc 1.85.0 (4d91de4e4 2025-02-17);
           cargo 1.85.0 (d73d2caf9 2024-12-31); pyo3 0.29.3; pin 1.85.0
rustup active: 1.85.0-x86_64-unknown-linux-gnu (overridden by rust-toolchain.toml)
raw log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log
raw provenance: phase5-results/c12-raw-final-s24-toolchain-fix/native-provenance.txt
```

This matches `plans/work-p5-c12-toolchain-fix-s24.md` §5 (same Build ID, size, hash, toolchain and
build-input list). The live raw build log exists (559 B, mtime `2026-12-17T07:47:33Z`) and records
`Installed memdio-rs-0.1.0`; the separate `native-provenance.txt` records the same `.so` hash,
Build ID, size, mtime, ABI and NEEDED libraries.

### 3.3 Build inputs vs final snapshot

The C12 `input-hashes-pre.txt` / `input-hashes-post.txt` list 15 files. I independently compared each
recorded hash with the corresponding final-snapshot `tree/` file. All **15/15** matched, including:

- `memdio-rs/Cargo.toml`, `Cargo.lock`, `build.rs`, `rust-toolchain.toml`
- `memdio-rs/src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs`
- `memdio-rs/tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`, `tests/gen_parity_goldens.py`
- `deny.toml`, `rust.yml`, `parity.yml`, `rust-ai-tooling.md`, `decisions.md`

The final snapshot manifest's `native.build_provenance.build_inputs_sha256` (8 files) also matches
the final-snapshot tree 8/8.

Conclusion: the rebuilt `.so` was built from the same source/toolchain bytes that the final snapshot
preserves. The build at 07:47:33Z predates the 07:51:12Z snapshot, but the recorded build inputs are
unchanged in the snapshot, so the binary/source pairing holds.

---

## 4. C3 evidence header completeness

`phase5-results/c3-native-python-byte-parity-final-s24.txt` contains:

| Header group | Present fields |
|---|---|
| Repository identity | Repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD full SHA and short SHA, host, OS, UTC header time |
| Snapshot identity | Snapshot path, `snapshot_id`, `manifest.json` sha256, `manifest.sha256 matches: True`, `identity_digest`, entry count, total bytes, self-verification result |
| Native binding | Path, sha256, size, mtime, ABI, ELF/build ID, NEEDED libraries, undefined CPython symbol count (81), exact build command, working directory, build window, build task, raw log path, toolchain, rustup active, `source_matches_build_inputs: True`, per-file build-input hashes |
| Environment | Python version/executable, rustc, cargo, rustup active toolchain, maturin, pytest |
| Execution | Command to run, `MEMDIO_PARITY_REQUIRE=1`, run 1 command, cwd, env extra, UTC start/end, exit code, complete merged stdout/stderr, 11 passed summary |
| Verdict | `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |

The header is complete for the stated evidence plan: criterion 3 is local-only and requires
`MEMDIO_PARITY_REQUIRE=1 pytest tests/test_native_python_byte_parity.py`. The evidence records the
exact command, environment, working directory, start/end UTC, exit code, and complete output.

---

## 5. Exit code and run result

The C3 file records:

```text
RUN 1
command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
cwd: /home/node/work/memdio
env_extra: MEMDIO_PARITY_REQUIRE=1
UTC start: 2026-12-17T07:52:13Z
UTC end: 2026-12-17T07:52:14Z
exit code: 0
...
...........                                                              [100%]
11 passed in 1.29s
```

`VERIFY SUMMARY: run 1: exit code 0; output_bytes=793; C3-VERDICT=PASS`.

The C3 test file also matches the final snapshot copy:

```text
live:     1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379
snapshot: 1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379
```

The test names cover zlib streams, CRC32, RS blocks, ECC, header surfaces, MEM3 frames, MC3M
framing/slots, normalized signals, R1 authority rows, and the PyMC non-authority guard.

---

## 6. Gaps and limits (non-blocking)

1. **The C3 evidence file is not inside the final snapshot.** It was written at
   `07:52:14Z`, after the snapshot capture at `07:51:12Z`. It cites the snapshot hash and its inputs
   match, but the evidence artifact itself is not part of the frozen tree. This is expected for a
   post-freeze run; it does not invalidate the result.

2. **The cited raw build log is not in the final snapshot.** The C3 header and README cite
   `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`; that live file exists (559 B)
   but is absent from the final snapshot tree/manifest. The durable
   `native-provenance.txt` and the `input-hashes-pre.txt` / `input-hashes-post.txt` files are in the
   snapshot and independently match the live files. The missing raw log weakens self-containedness
   but not the hash pairing.

3. **Only one C3 run is recorded.** The evidence contains run 1 only; no repeat run and no CI
   artifact. Criterion 3 is local-only per `phase5-ci-evidence-plan.md` L26, so a hosted CI log is
   not required. A second local run would strengthen determinism but is not part of the criterion
   command in the plan.

4. **Local-only scope.** This is not macOS/Ubuntu CI evidence, and no CI cell is claimed. The host
   is Debian GNU/Linux 12 with an Ubuntu kernel string; the run is local criterion 3 evidence.

5. **Live tree drift after snapshot.** The `--repo` verifier reports two post-capture changed files
   (`phase5-results/source-snapshot-s24-verify-v2.py`, `status.md`). Neither is a C3 input or the
   native binding; the `.so` still matches. This does not affect the frozen C3 result.

---

## 7. Acceptance statement

**C3-VERDICT=PASS** for the local-only criterion:

- The rebuilt native binding hash `d70bd1e9…` is identical in the live venv, final snapshot,
  C3 evidence header, and C12 record.
- The final snapshot self-verifies: 1542/1542 files, manifest sha256 `b3944c7e…`, identity
  `faa149c6…`.
- All C12 build-input hashes match the final snapshot tree (15/15 full set; 8/8 manifest subset).
- The C3 test file matches the final snapshot copy.
- The recorded command used the rebuilt native binding, `MEMDIO_PARITY_REQUIRE=1`, exited `0`, and
  produced `11 passed in 1.29s` with complete output.
- The raw build log is absent from the snapshot; this is recorded as a non-blocking provenance gap.

---

## 8. Exact commands used for this audit

```bash
cd /home/node/work/memdio
python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py
python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py --repo /home/node/work/memdio
sha256sum phase5-results/source-snapshot-final-s24/manifest.json \
          phase5-results/source-snapshot-final-s24/native/*.so \
          .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
sha256sum tests/test_native_python_byte_parity.py \
          phase5-results/source-snapshot-final-s24/tree/tests/test_native_python_byte_parity.py
python3 - <<'PY'
import hashlib, json, os
m = json.load(open('phase5-results/source-snapshot-final-s24/manifest.json'))
root = 'phase5-results/source-snapshot-final-s24/tree'
for p, want in m['native']['build_provenance']['build_inputs_sha256'].items():
    got = hashlib.sha256(open(os.path.join(root, p), 'rb').read()).hexdigest()
    print(('MATCH' if got == want else 'DIFF'), p)
PY
```

No cargo or maturin command was run. No source file or Git state was modified.
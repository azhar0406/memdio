# P5 stable source snapshot — fix (session 24)

**Answers:** `plans/review-p5-stable-snapshot-s24.md` (CHANGES_REQUESTED).
**Supersedes (interpretation only):** `plans/work-p5-stable-snapshot-s24.md` provenance/verification/completeness claims.
**Snapshot bytes: unchanged.** `manifest.json` sha256 is still `dbaf5a1d…cd91`, identity still `07a76158…15a55`, 691/691 files / 18,850,739 B, both verifiers report PASS (§5). Nothing under `phase5-results/source-snapshot-s24/` was edited; all three corrective actions are additive artifacts outside that directory.

Captured for this fix: 2026-12-17T07:52Z, branch `phase5-parity`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`. Read-only apart from writing this plan, the v2 verifier and the amendment record (§1.4); no Git mutation, no benchmark.

## 0. Review items → resolution

| Required change | Resolution |
|---|---|
| 1. Correct/qualify binary provenance; resolve the 1.79 vs 1.100.1 conflict and the wrong source hashes; mark unresolved fields unknown; amend rather than mutate | §1 + `phase5-results/source-snapshot-s24-provenance-amendment-01.json` (sha256 `a84a5cf7…18a5`) |
| 2. Fail-closed verification; separate integrity PASS from live comparison; validate missing checksum / altered / extra / drift; keep original verifier | §2 + `phase5-results/source-snapshot-s24-verify-v2.py` (sha256 `b092ede6…d97ba`, §2.2), 8 isolated fixtures, original retained |
| 3. Narrow completeness/restoration claims; document exclusions and restore/rebuild truthfully | §3 |

## 1. Binary provenance — corrected and qualified

### 1.1 The conflict

| Source | Toolchain claim for the same binary (`9db3e059…`) |
|---|---|
| `plans/work-p5-stable-snapshot-s24.md` §2 and snapshot `README.md` “Toolchain” row | “rustc 1.100.1 · cargo 1.100.1” |
| `manifest.json` → `native.build_provenance.toolchain` | `rustc 1.100.1 (20ddd0171 2026-11-25)`, `cargo 1.100.1` |
| `plans/work-p5-c3-rerun-s23.md:22–23` (contemporaneous build record) | “pinned toolchain rustc/cargo **1.79.0**” for the `maturin develop --locked` build that produced this hash |
| `phase5-results/c3-native-python-byte-parity.txt:12–13` (same) | “pinned toolchain rustc 1.79.0 / cargo 1.79.0” |
| Snapshot `tree/memdio-rs/rust-toolchain.toml` (sha256 `ef01535a…6010`) | `channel = "1.79.0"` |

**Cause of the discrepancy:** the build ran inside `memdio-rs/`, where `rust-toolchain.toml` selects 1.79.0. The capture sampled `rustc --version`/`cargo --version` at the repository root, outside that directory, where the rustup **default** toolchain (1.100.1) applies. Both statements are true about *different environments*; only 1.79.0 can be the build toolchain, and even that is a contemporaneous report, not a reproduced proof.

**Wrong source hashes retracted:** the work report’s `2de957b6…` (Cargo.toml) and `d16308e2…` (Cargo.lock) do not correspond to anything the manifest verifies. The preserved, verifier-checked values are:

| Path | sha256 | Size |
|---|---|---|
| `memdio-rs/Cargo.toml` | `27b19b82692cde5deed4db93992e6e30b11ca9f0641c1707b0af326af3a8d1ed` | 4029 |
| `memdio-rs/Cargo.lock` | `710a5bee35b4ecf7085ca94d832f4d3828c6a5b021f4e4f08a6371cee55263fb` | 21749 |
| `memdio-rs/src/lib.rs` | `9c63da14613b0ada5908d91f3654ccf55b311db578c809ba4ef4cd4f9cd200ca` | 40551 |
| `memdio-rs/src/dsp.rs` | `114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` | 18188 |
| `memdio-rs/src/multichannel.rs` | `766263ba27f9e3594dde464e9e9dbda4cd569d57b24f8b5f8d7a68062188c1c2` | 46469 |

### 1.2 Corrected field status (verified / reported / unknown)

| Field | Value | Status |
|---|---|---|
| Binary sha256 / size | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` / 8,983,984 B | **verified** (manifest + preserved copy + original verifier) |
| ELF Build ID | `7dea2b5975009d3c8ecb0eb4510f601bd4f7cfb9` | **verified** from the preserved file |
| ABI tag / interpreter | `cpython-311-x86_64-linux-gnu`, Python 3.11.2 | **verified** (tag and dist-info) |
| mtime | 2026-12-17T03:38:16Z | **verified metadata**, not proof of build time |
| mtime inside c3 capture window | 03:36:38Z–03:39:54Z | **consistent**, not proof |
| Build toolchain | rustc/cargo 1.79.0 | **reported only** (contemporaneous c3 record; consistent with captured `rust-toolchain.toml`); no retained build log |
| Ambient capture toolchain | rustc/cargo 1.100.1 | **verified observation** at that time, **not** the build toolchain |
| Build command | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` | **recorded**; c3 records the same command and the same resulting hash; **not independently reproduced** |
| Build-time source bytes | lib.rs, dsp.rs differ from the 04:34Z snapshot (edited 04:08Z); Cargo.lock later changed too | **unknown**; only snapshot-time bytes are preserved |
| Build env / linker / RUSTFLAGS | — | **unknown** |
| Byte-identical rebuild | not attempted (would mutate `.venv`) | **unknown** |

**Claim now supported:** this is an *identifiable historical binary* (stable hash + BuildID + mtime + contemporaneous c3 hash match). It is **not** a proven, reproducible build of the snapshot source, and no equality between binary and snapshot source is asserted.

### 1.3 Why the snapshot was not mutated

The manifest’s `build_provenance` block is factually wrong (toolchain label, implied build-time inputs). Per the review, correcting it in place would silently rewrite evidence. Instead:

- **Amendment record (additive):** `phase5-results/source-snapshot-s24-provenance-amendment-01.json`
  - 4,762 B, sha256 `a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5`
  - sidecar: `phase5-results/source-snapshot-s24-provenance-amendment-01.sha256`
  - binds to `snapshot_id`, `identity_digest` and `manifest_sha256 dbaf5a1d…`
  - contains the retractions, unresolved-unknown list, and the provenance summary above.
- Original `manifest.json`, `README.md`, `verify_snapshot.py` and all 691 preserved files: **byte-identical** (hashes in §5).

## 2. Fail-closed verification

### 2.1 Defects reproduced in the original `verify_snapshot.py`

| # | Defect | Reproduction | Observed |
|---|---|---|---|
| V1 | Missing `manifest.sha256` only warns; exit 0 | copy snapshot to `/tmp/opencode/origtest`, `rm manifest.sha256`, run verifier | `WARN manifest.sha256 missing (skipping manifest checksum)` … `RESULT: PASS`, exit 0 |
| V2 | `--repo` drift only warns; exit 0 | `verify_snapshot.py --repo /home/node/work/memdio` | 15 `WARN live worktree differs…`, `WARN native .so changed…`, `RESULT: PASS`, exit 0 |
| V3 | Native drift cannot fail | same run | `expected 9db3e059…, got d70bd1e9…` printed as WARN only |
| V4 | New untracked inputs are never considered | same run | only tracked-set equality is checked; untracked additions invisible |
| V5 | Top-level support files unhashed/self-referential | verifier is not in `files[]` | an edited `README.md`/`verify_snapshot.py` is undetectable by the verifier itself |

V1 was independently reproduced by the reviewer; V1–V5 were reproduced here (V1 on a disposable `/tmp` copy; the snapshot itself was never modified).

### 2.2 Replacement verifier (additive, fail-closed)

`phase5-results/source-snapshot-s24-verify-v2.py` — 9,933 B, sha256 `b092ede6f97d9f06983e81587a96baa636071a0faf7b4aa9b03823b89c4d97ba` (recorded here and re-checkable, not self-authoritative).

Contract:

1. **Trusted digest required:** `--expected-manifest-sha256 <hex>` must match `manifest.json`; mismatch → exit **3**. A missing or disagreeing `manifest.sha256` is an **error**, not a warning.
2. **Integrity always fails closed** (exit 1): missing manifest, duplicate/extra/missing entries, size or hash mismatch, identity-digest mismatch.
3. **Live modes are explicit:**
   - `--live-mode off` (default) — integrity only;
   - `--live-mode compare` — reports `live.live_match` (true/false) plus drift/missing/new-untracked/native counts; exit 0 when integrity passes, and the JSON **never** presents drift as equality;
   - `--live-mode strict` — exit **2** on any content drift, missing file, new untracked input, or native-binary mismatch.
4. **Support files hashed and reported:** `README.md`, `git-info.txt`, `git-status-porcelain.txt`, `manifest.sha256`, `verify_snapshot.py` (plus itself only if stored inside the snapshot).
5. **Machine-readable:** `--json` / `--json-out FILE` emit `{result, integrity{…}, live{…}, errors[], notes[]}`.

Run forms:

```bash
# integrity only (trusted digest supplied from outside the snapshot)
python3 phase5-results/source-snapshot-s24-verify-v2.py \
  --expected-manifest-sha256 dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91

# explicit live comparison (may report live_match=false)
python3 phase5-results/source-snapshot-s24-verify-v2.py \
  --expected-manifest-sha256 dbaf5a1d…cd91 --live /home/node/work/memdio --live-mode compare --json-out /tmp/p5-live.json

# strict live equality gate (must be zero drift)
python3 phase5-results/source-snapshot-s24-verify-v2.py \
  --expected-manifest-sha256 dbaf5a1d…cd91 --live /home/node/work/memdio --live-mode strict
```

### 2.3 Fixture validation (disposable `/tmp` copies)

| Fixture | Mutation | Exit | Verdict |
|---|---|---|---|
| F0 | none (real snapshot) | 0 | `PASS`, 691/691 files, 18,850,739 B |
| F1 | `manifest.sha256` deleted | 1 | `FAIL: manifest.sha256 missing (checksum file absent)` |
| F2 | one `files[].size` altered (+1), trusted digest = new hash | 1 | `FAIL`: checksum mismatch + `size mismatch tree/.dockerignore: expected 110 got 109` |
| F3 | `tree/README.md` deleted | 1 | `FAIL: missing tree/README.md` |
| F4 | `tree/EXTRA.txt` added | 1 | `FAIL: extra file tree/EXTRA.txt` |
| F5 | wrong trusted digest (64×`a`) | 3 | `FAIL: manifest.json sha256 dbaf5a1d… != trusted aaa…` |
| F6 | live compare against drifted worktree | 0 | `PASS`, `live_match: false`, drift 15, new untracked 1702, native false |
| F7 | live strict against the same | 2 | `FAIL`: live content drift 15, new untracked 1702, native mismatch |
| F8 | native `.so` hash differs (current live `d70bd1e9…` vs snapshot `9db3e059…`) | caught by F6/F7 | `native_match: false` |

F0–F7 executed here; F8 is the observed component of F6/F7. No fixture touched the real snapshot.

### 2.4 Current live-comparison result (explicitly not equality)

At 07:52Z, compare mode reports:

```json
{"result":"PASS","live":{"mode":"compare","live_match":false,
 "content_drift_count":15,"missing_count":0,"new_untracked_count":1702,"native_match":false}}
```

Meaning: the **preserved copies** are intact (integrity PASS); the **live worktree does not match** the snapshot and must never be described as equal. Drift includes the C12 toolchain fix (workflows, `Cargo.toml/lock`, `rust-toolchain.toml`, `byte_parity.rs`, `build.rs`), updated evidence files, `decisions.md`, `INDEX.md`, and the rebuilt native `.so` (`d70bd1e9…`, Build ID `142fc95a…`). Strict mode is intentionally red in this shared worktree until a clean checkout of the captured content is used.

### 2.5 Original verifier retained

`phase5-results/source-snapshot-s24/verify_snapshot.py` is unchanged (sha256 `674baa95ef296fce2bf5d4c139dfe9cbe556dc361714694d38ae35f774bd0eea`) and remains the in-snapshot record. It still reports integrity PASS for the preserved copies; its live comparison remains advisory. The v2 verifier is a separate, additive gate and does not replace or mutate it.

## 3. Narrowed completeness and restoration claims

### 3.1 What the snapshot is

A **preserved selected-file content snapshot** of the `phase5-parity` worktree at 2026-12-17T04:34:00Z (HEAD `64fae9be…`, 19 tracked modifications, 163 untracked files, one native `.so`): 691 files with per-file size/sha256/mode plus a recomputable identity digest. It is **not** a complete, reproducible execution environment.

### 3.2 Exclusions and relevance status

| Excluded | Question | Status |
|---|---|---|
| `.git/` (history; HEAD recorded instead) | needed to build/test? | not needed for content; needed for provenance/commit identity → commit SHA recorded |
| `.venv/` (272 MB) except the one `.so` | Python runtime + installed deps | **relevance unknown for arbitrary environments** — Python 3.11.2, pytest, numpy, reedsolo etc. are not preserved and must be re-created (versions partly recorded in c3 evidence only) |
| `target/`, Rust build artifacts | rebuild possible? | not needed if a toolchain is available; **build reproducibility not proven** |
| `.pytest_cache/`, `.ruff_cache/`, `__pycache__/`, `*.pyc`, `node_modules/`, `.cao-tasks/` | inputs? | not source inputs; agent state/caches |
| git-ignored files | unknown inputs? | **not enumerated**; absence of relevant ignored inputs was *not* established for all environments |
| external dependencies (crates, system libs, linker) | required? | **not preserved**; a rebuild needs network/registry access and a 1.79.0 toolchain matching the captured `rust-toolchain.toml` |
| huge binary bench data | absent | no such artifact was in the relevant set; small tracked fixtures (`signals.bin`, 829 KB) are included |
| snapshot directory itself | self-reference | excluded intentionally |

Not checked / unknown: whether any activity relied on ignored files; exact Python package set and versions at capture (only c3's partial tool list); system library versions; whether the toolchain 1.79.0 distribution was pristine.

### 3.3 Restore / rebuild runbook (correct semantics)

**(a) Restore the preserved files without Git (recommended for content inspection):**

```bash
TMP=$(mktemp -d)
cp -a /home/node/work/memdio/phase5-results/source-snapshot-s24/tree/. "$TMP"/
# 690 selected source/evidence files, byte-identical to the snapshot copies;
# no Git object database is required and no repo state is consulted.
```

**(b) Restore on top of the recorded commit (needs that commit object to exist):**

```bash
TMP=$(mktemp -d)
git -C /home/node/work/memdio archive 64fae9be3e4e729893fcbe87dc66d3e42e71062e | tar -x -C "$TMP"
cp -a /home/node/work/memdio/phase5-results/source-snapshot-s24/tree/. "$TMP"/
```

`git archive <sha>` depends on the object being present in a local clone (it is **not** independent of Git); without the commit, use (a). Equality holds only for the 690 selected files, not for excluded paths.

**(c) Rebuild a binary for the captured source (does not reproduce `9db3e059…` by construction):**

```bash
TMP=$(mktemp -d); cp -a phase5-results/source-snapshot-s24/tree/. "$TMP"/
cd "$TMP/memdio-rs" && python3 -m venv /tmp/p5-rebuild-venv
VIRTUAL_ENV=/tmp/p5-rebuild-venv /tmp/p5-rebuild-venv/bin/pip install maturin
VIRTUAL_ENV=/tmp/p5-rebuild-venv /tmp/p5-rebuild-venv/bin/maturin develop --locked
sha256sum /tmp/p5-rebuild-venv/lib/python3*/site-packages/memdio_rs_native/*.so
```

Use the snapshot's own `rust-toolchain.toml` pin (1.79.0) for comparison with the historical binary; the **current** repo pins 1.85.0 after the C12 MSRV decision (`decisions.md` v1797491336), so a rebuild from the current tree is *not* comparable to the snapshot binary. A rebuild is expected to differ (debug info, paths, toolchain), so record the new hash; do not assert byte identity.

## 4. Current state facts (07:52Z)

| Fact | Value |
|---|---|
| Snapshot integrity | PASS, 691/691 files, 18,850,739 B, manifest `dbaf5a1d…`, identity `07a76158…` |
| Snapshot top-level support hashes | `README.md f627d82b…`, `git-info.txt 0546323a…`, `git-status-porcelain.txt 84dcb8e3…`, `manifest.sha256 59cb704f…`, `verify_snapshot.py 674baa95…` |
| Live drift vs snapshot | 15 content-changed, 0 missing, 1702 new untracked, native mismatch |
| Live native `.so` | `d70bd1e9…`, Build ID `142fc95a…` (rebuilt during the C12 toolchain fix; not the snapshot binary) |
| Snapshot native `.so` | `9db3e059…`, Build ID `7dea2b59…` |

## 5. Verification commands

```bash
# integrity of the preserved copies (original, unchanged tool)
python3 phase5-results/source-snapshot-s24/verify_snapshot.py            # RESULT: PASS

# integrity with an externally supplied trusted digest, fail-closed
python3 phase5-results/source-snapshot-s24-verify-v2.py \
  --expected-manifest-sha256 dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91

# explicit live comparison, machine-readable (expects live_match=false here)
python3 phase5-results/source-snapshot-s24-verify-v2.py \
  --expected-manifest-sha256 dbaf5a1d…cd91 --live /home/node/work/memdio --live-mode compare \
  --json-out /tmp/p5-live.json

# amendment identity
sha256sum phase5-results/source-snapshot-s24-provenance-amendment-01.json  # a84a5cf7…18a5
```

## 6. Residual status

- Snapshot **content** is intact and now verifies fail-closed with an external trusted digest; live equality is explicitly false and reported as such.
- Binary provenance is now **qualified**: hash/BuildID/mtime/contemporaneous match verified; build toolchain, build-time inputs and reproducibility remain **unknown** (documented, not claimed).
- Completeness claims are narrowed to a selected-file content snapshot; excluded runtime/build/ignored inputs are documented as unknown relevance.
- The snapshot remains **historical evidence**: it still does not prove c8↔c3 pairing or test outcomes, and the native binary does not correspond to the snapshot source.

## Appendix A — v2 verifier: excerpt and pointer (`phase5-results/source-snapshot-s24-verify-v2.py`)

```python
#!/usr/bin/env python3
"""Strict verifier for the Phase 5 stable source snapshot (s24). ..."""
import argparse, hashlib, json, os, subprocess, sys

SNAP_DEFAULT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "phase5-results", "source-snapshot-s24")
SUPPORT_FILES = ("README.md", "git-info.txt", "git-status-porcelain.txt",
                 "manifest.sha256", "verify_snapshot.py")
SKIP_DIRS = {".git", ".venv", ".venv_d2test", "target", "node_modules",
             "__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache", "bench-results"}

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def die(msg, code=1):
    print(json.dumps({"result": "FAIL", "error": msg}))
    sys.exit(code)
# ... (full contract: trusted digest required; integrity errors exit 1;
#      --live-mode off|compare|strict; strict exits 2 on drift, missing files,
#      new untracked inputs or native mismatch; --json/--json-out machine output;
#      support files hashed). The complete executable source is the file itself;
#      its sha256 is recorded in §2.2 and must be re-checked before evidence use.
```

The authoritative copy is the file on disk; this appendix is a pointer, not a second implementation. Record its sha256 when citing results.

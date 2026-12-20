# P5 final-freeze snapshot — read-only audit (session 24)

**Task:** audit the Phase 5 final source snapshot: manifest hashes, `verify_snapshot.py`
fail-closed behavior, and binary provenance/checksum record.
**Scope selection:** `phase5-results/source-snapshot-final-s24/` **exists**, so it was audited
(the fallback `plans/work-p5-final-freeze-s24.md` does not exist).
**Mode:** READ-ONLY. No snapshot file, source file, or live `.so` was modified; no cargo/maturin
command was run. Destructive fail-closed probes ran only on throwaway copies under `/tmp/opencode`,
which were removed. Git-mutating commands: none.

---

## 0. Executive summary

| Area | Verdict |
|---|---|
| Manifest hashes (manifest checksum, 1542 per-file hashes/sizes, identity digest, native checksum) | **PASS** — self-check and independent recomputation agree |
| `verify_snapshot.py` fail-closed behavior | **PARTIAL** — fails closed on content/tamper, but **fail-open when `manifest.sha256` is absent** and has other gaps (see §2) |
| Binary provenance / checksum record | **PASS with caveats** — strong contemporaneous record, but the cited raw build log is not preserved in the snapshot and provenance is not an independently reproduced build (see §3) |

The snapshot is fit as a **content-integrity record** of the captured worktree. It is **not** a
tamper-proof ( adversarially trusted) artifact, and its own verifier is weaker than the hardened
verifier that exists for the *earlier* snapshot.

---

## 1. Manifest hash verification — PASS

Snapshot identity (`README.md` / `git-info.txt` / `manifest.json` agree):

| Field | Value |
|---|---|
| Snapshot ID | `p5-final-s24-20261217T075112Z-faa149c6` |
| Captured (UTC) | 2026-12-17T07:51:12Z |
| Branch / HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |
| Identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| `manifest.json` sha256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| Entries | 1542 = 527 tracked + 1014 untracked + 1 venv-binary |
| Total content bytes | 30,602,759 |
| Native `.so` sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` (9,188,200 B) |

Checks performed (all read-only):

1. `python3 …/verify_snapshot.py` (default mode) → **exit 0, RESULT: PASS**:
   `1542/1542 files, 30602759 bytes`, `manifest.json sha256 b3944c7e…`, `identity_digest
   faa149c6…`.
2. Independent `sha256sum` of `manifest.json` → `b3944c7e…` (matches `manifest.sha256`, whose
   recorded value is `b3944c7e…  manifest.json`).
3. Independent `sha256sum` of `native/*.so` → `d70bd1e9…` (matches both `manifest.native.sha256`
   and the single `origin="venv-binary"` entry in `files[]`; cross-match **True**).
4. Independent reimplementation of the identity recipe
   (`sha256 over sorted "path<TAB>sha256<LF>" lines`) → `faa149c6…`, matches
   `manifest.identity_digest`.
5. Manifest `contents` counters cross-checked against actual `files[]`: entry_count 1542,
   tracked 527, untracked 1014, venv_binary 1 — all consistent.
6. Corruption sensitivity (on temp copies): appending one byte to a tree file → FAIL/exit 1;
   deleting one tree file → FAIL/exit 1; adding an extra file under `tree/` → FAIL (EXTRA);
   tampering the native `.so` → FAIL (sha256 mismatch). The per-file integrity core is sound.
7. Cross-reference: the three final C-evidence files
   (`c1-goldens-check-final-s24.txt`, `c2-byte-parity-final-s24.txt`,
   `c3-native-python-byte-parity-final-s24.txt`) each cite `b3944c7e…`, tying them to this exact
   manifest. As the snapshot README notes, this proves content identity, not test outcome.

---

## 2. `verify_snapshot.py` fail-closed behavior — PARTIAL

The verifier (7344 B, inside the snapshot, itself part of the preserved bytes) has two modes.

### 2.1 Fails closed (confirmed)

- `manifest.json` missing → `fail()` hard error, exit 1.
- `manifest.sha256` **present but mismatching** → error, exit 1.
- Duplicate repo-relative paths, missing file, size mismatch, sha256 mismatch, extra file under
  `tree/`/`native/`, missing expected snapshot path, identity-digest mismatch → each increments
  `errors`, and `RESULT: FAIL` / exit 1 (verified by probes in §1.6).
- `--repo` mode: tracked-file set mismatch (new/deleted tracked file) → error, exit 1; live native
  `.so` missing → error, exit 1.

### 2.2 Fail-open / weak points (findings)

- **F1 — Missing `manifest.sha256` is fail-open (primary).** If the checksum file is deleted, the
  script prints `WARN manifest.sha256 missing (skipping manifest checksum)`, does **not** increment
  `errors`, and still returns **RESULT: PASS / exit 0** (demonstrated on a fresh temp copy with only
  that file removed: 1542/1542 files PASS). The manifest checksum is therefore optional, not a gate.
- **F2 — Checksum anchor is inside the trust boundary.** `manifest.sha256` lives in the same
  directory it checks. Anyone with write access to the snapshot can edit `manifest.json`, recompute
  `manifest.sha256`, and recompute the identity digest over the (also editable) `files[]`, and the
  self-check will PASS. Integrity is against **accidental corruption**, not **adversarial tampering**.
- **F3 — Top-level support files are not hashed.** Only `tree/`+`native/` contents and `manifest.json`
  are checked. `README.md`, `git-info.txt`, `git-status-porcelain.txt`, `verify_snapshot.py`, and
  `manifest.sha256` itself are outside `files[]` and unverified; edits to narrative/provenance
  claims there are invisible to the verifier.
- **F4 — `contents` counters not asserted by the verifier.** `entry_count`, `tracked_count`,
  `total_bytes`, etc. are written in the manifest but the script computes `total_bytes` locally and
  never compares it to `manifest.contents`; it also doesn't re-derive the origin counts. (They were
  verified independently here in §1.5, but the shipped verifier would not catch staleness.)
- **F5 — `native.sha256` field not cross-checked.** The verifier validates the native binary via
  the `files[]` venv-binary entry but never asserts `manifest.native.sha256 == that entry`. They match
  today (§1.3), but a divergence would not be flagged.
- **F6 — Malformed `manifest.json` crashes ungracefully.** A truncated JSON produces an uncaught
  `json.JSONDecodeError` traceback; exit is nonzero (so effectively fail-closed) but with no clean
  `FAIL:` message.
- **F7 — `--repo` drift is advisory, not a gate.** Live content changes and live native-`.so`
  changes are `WARN` only (exit 0 by design). Observed here: `--repo /home/node/work/memdio` →
  `RESULT: PASS` with `WARN live worktree differs from snapshot for 2 file(s)` (and tracked set,
  native hash OK). A `--repo` PASS must **not** be read as "the live tree still matches"; it only
  means snapshot integrity passed.
- **F8 — No hardened companion for this snapshot.** `phase5-results/source-snapshot-s24-verify-v2.py`
  is a strict, fail-closed verifier (requires an **external trusted** `--expected-manifest-sha256`,
  hard-errors on missing/mismatched `manifest.sha256`, hashes top-level support files, emits JSON,
  and has `--live-mode strict`), but it defaults to and targets the **earlier** snapshot
  `source-snapshot-s24` (ID `p5-stable-s24-…07a76158`, 691 files, manifest `dbaf5a1d…`, native
  `9db3e059…`). The final snapshot's README instructs reviewers to use the weaker in-snapshot
  verifier. A v2-style verifier with an externally recorded trusted digest for `b3944c7e…` is not
  present for `source-snapshot-final-s24`.

**Recommendation (non-blocking for this read-only audit):** for a reviewer who needs a real
integrity gate, use a v2-style verifier against an out-of-band trusted `b3944c7e…` and hash the
top-level support files; do not rely solely on `verify_snapshot.py` default mode.

---

## 3. Binary provenance / checksum record — PASS with caveats

### 3.1 Checksum (solid)

- Native `.so`: sha256 `d70bd1e9…`, size 9,188,200 B, mtime 2026-12-17T07:47:33Z — consistent
  across `manifest.native`, `files[]`, preserved `native-provenance.txt`, README, and the three
  final C-evidence files (§1).
- ELF BuildID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, ABI `cpython-311-x86_64-linux-gnu`,
  NEEDED libs and 81 undefined CPython symbols are recorded in `manifest.native.elf`/`.abi` and
  reproduced verbatim in the preserved `native-provenance.txt`.

### 3.2 Build provenance (contemporaneous, internally consistent)

`manifest.native.build_provenance` records: exact command
`cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked`;
build window 07:47:29Z–07:47:33Z; rebuild task `P5-C12-TOOLCHAIN-FIX (s24)`; maturin 1.16.0,
rustc/cargo 1.85.0, pyo3 0.29.3, pin 1.85.0.

Cross-checks performed:

- The 8 build-input hashes in `manifest.native.build_provenance.build_inputs_sha256` (Cargo.toml,
  Cargo.lock, build.rs, rust-toolchain.toml, deny.toml, src/dsp.rs, src/lib.rs,
  src/multichannel.rs) **all MATCH** both the preserved copies under the snapshot's `tree/` **and**
  the live C12 `input-hashes-pre.txt`.
- Live `input-hashes-pre.txt` and `input-hashes-post.txt` are **identical** (no input drift during
  the build), and all 8 files' mtimes predate the build window (latest: Cargo.toml 07:45:53Z).
- `maturin-build.log` (rc 0) and `results.tsv` (fmt/clippy/test/machete/deny/pytest_native all
  exit 0) exist in the live worktree and match the recorded window.

This is materially stronger than the *earlier* `source-snapshot-s24` provenance, which required a
corrective amendment (`source-snapshot-s24-provenance-amendment-01.json`, checksum verified
`a84a5cf7…`) retracting a wrong toolchain claim and unresolved build-time inputs.

### 3.3 Caveats (carry the same honesty class as that amendment)

- **C1 — Cited raw build log is not preserved in the snapshot.** `build_provenance.raw_build_log`
  points to `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`. That file exists in
  the **live** worktree but is **absent from the snapshot**: it is `*.log`, gitignored
  (`.gitignore:66`), so the snapshot's "all untracked non-ignored files" policy excluded it. Only
  the `native-provenance.txt` **summary** (itself a self-reported record) is preserved. A reviewer
  with the snapshot alone cannot inspect the raw maturin output the manifest cites.
- **C2 — `source_matches_build_inputs: true` is snapshot-time identity, not proof of build-time
  bytes or compiler.** The hashes match the contemporaneous C12 pre/post records and the preserved
  inputs, but there is no retained reproducible, byte-identical rebuild. The evidence supports
  "identifiable historical binary (hash + BuildID + mtime + contemporaneous hash match)", **not**
  "independently proven reproducible build of the snapshot source."
- **C3 — Provenance claims live partly in unverified top-level files.** Parts of the narrative are
  in README.md / manifest fields; per finding F3/F5 the shipped verifier does not hash README or
  cross-check the native field, so provenance integrity rests on the manifest checksum (§1.2) and
  external review.

---

## 4. Compliance / what was NOT done

- No snapshot file, source file, or live `.so` was edited; destructive probes used throwaway
  `/tmp/opencode` copies only (removed afterward).
- No `cargo`, `maturin`, benchmark, remote call, or workflow trigger was run.
- No git-mutating command was run. Pre-existing worktree modifications/untracked files seen in
  `git status` were already present (consistent with the snapshot's 24 modified tracked and 1014
  untracked files) and were not touched.
- This audit is read-only; its sole output is this file.

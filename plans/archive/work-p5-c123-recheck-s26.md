# P5 C1/C2/C3 final-evidence recheck (session 26)

**Task:** P5-C123-EVIDENCE-RECHECK-S26 — re-verify the C1, C2 and C3 final evidence files, their
hashes, and their snapshot pairings read-only at HEAD.
**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, decision or evidence
file was modified; no git mutation; no benchmark. The task ran: `sha256sum`, `git rev-parse`,
`git log`, `git show`, `git status`, `git diff`, `ls`, `stat`, `readelf`, Python hashing/JSON reads,
the snapshot verifier (read-only), and the criterion-1 generator with `--check` (read-only).
**Capture:** 2026-12-17T12:57-12:59Z. **Worktree:** `/home/node/work/memdio`.
**Branch / HEAD:** `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
Worktree state: 1 modified tracked file (`status.md`) + 97 untracked plan/review files; no
modification to `memdio/`, `memdio_rs/`, `tests/`, `memdio-rs/` or `phase5-results/`.
**Snapshot of record:** `phase5-results/source-snapshot-final-s24/` (details in §2).
**Reviews of record:** `plans/review-p5-c1-snapshot-evidence-fix-s24.md` APPROVED;
`plans/review-p5-c1-c2-rerun-fix2-s24.md` APPROVED; `plans/review-p5-c2-snapshot-evidence-s24.md`
APPROVED; `plans/review-p5-c3-final-evidence-s24.md` APPROVED (records the C3 hash and size);
`plans/review-p5-final-freeze-report-fix-s24.md` APPROVED (confirms the evidence files postdate the
snapshot and are not manifest entries; confirms the 8-path build-input cross-check).

---

## 1. Verdict

**PASS on evidence integrity, hashes and snapshot pairing for all three criteria.** No mismatch was
found between the three final evidence files, their recorded/committed hashes, the live inputs, the
snapshot copies, and the manifest entries.

This is a **file/hash/pairing** verdict, not a fresh acceptance of test execution: this task
re-executed only the C1 `--check` generator (twice, exit 0). C2 and C3 execution are corroborated
by the session-25 live reruns (unreviewed) and by the approved s24 evidence; see §5.

| # | Evidence file | Size (B) | SHA-256 (live = HEAD blob) | Tracked/clean | Snapshot | Result |
|---|---|---:|---|---|---|---|
| 1 | `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | yes / clean | post-snapshot evidence, not a manifest entry | **PASS** |
| 2 | `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | yes / clean | post-snapshot evidence, not a manifest entry | **PASS** |
| 3 | `phase5-results/c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` | yes / clean | post-snapshot evidence, not a manifest entry | **PASS** |

All three were committed by `dfdef82edec067880cca8b6592adbfaa01eddc3f` (2026-12-17 08:28:07Z,
"preserve session 24 work, final snapshot evidence …"); their live bytes equal
`git show HEAD:<path>` byte-for-byte. The C3 hash and 5,516 B size also match what
`plans/review-p5-c3-final-evidence-s24.md:10` records (`7dbc44e7…`, 5,516 B).

---

## 2. Snapshot of record

`phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | Value |
|---|---|
| snapshot_id | `p5-final-s24-20261217T075112Z-faa149c6` |
| captured_at_utc | 2026-12-17T07:51:12Z |
| repo.base_commit_HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| repo.branch | `phase5-parity` |
| entries | 1,542 (527 tracked + 1,014 untracked + 1 native `.so`) |
| total bytes | 30,602,759 |
| manifest.json SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` (matches `manifest.sha256`) |
| identity_digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |

Verifier run today (`phase5-results/source-snapshot-final-s24/verify_snapshot.py`, read-only):

```text
OK   manifest.json sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
OK   identity_digest faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
OK   snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes
RESULT: PASS
```

With `--repo /home/node/work/memdio` the same verifier reports:
- **no content drift among the 1,542 manifest entries except 3 documentation files**:
  `plans/phase5-ci-capture-recipe-fix-s24.md`, `phase5-results/source-snapshot-s24-verify-v2.py`,
  `status.md` (all changed after capture; none is a C1/C2/C3 input);
- **native `.so` OK** (`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`);
- `RESULT: FAIL (1 error(s))` **only** because the tracked-file set grew from 527 to 3,023:
  `FAIL tracked files absent from manifest (3023)`. That is the expected consequence of `dfdef82`
  committing the session-24 evidence/plan files after the snapshot capture; it is a tracked-set
  assertion, not a content mismatch. No manifest entry's bytes differ.

**Evidence-file vs snapshot timing:** the snapshot was captured at 07:51:12Z; the three final
evidence files have header timestamps 07:52:11Z / 07:52:13Z / 07:52:14Z (and filesystem mtimes
07:52:11 / 07:52:13 / 07:52:14). They are **not** among the 1,542 manifest entries and are not under
`tree/`; this matches `plans/review-p5-final-freeze-report-fix-s24.md` RC1 ("separate,
independently preservable evidence"). Their pairing to the snapshot is therefore by **inputs**, not
by self-membership.

---

## 3. C1 — golden vectors stable

**Evidence:** `phase5-results/c1-goldens-check-final-s24.txt` (5,093 B,
`0b8f76d4…`), committed clean at HEAD.

Header facts verified: branch `phase5-parity`, HEAD `64fae9b`, host Debian 12 / Linux 7.0.0-38,
UTC header 2026-12-17T07:52:11Z, frozen snapshot fields (§2), native `.so` path/sha256/size/build
ID, maturin 1.16.0 / rustc+cargo 1.85.0 / pin 1.85.0, and `source_matches_build_inputs: True`.
Body: two runs of `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check`, both exit 0,
complete output `--check OK: no drift` (21 bytes), `C1-VERDICT=PASS`.

**Live re-execution at HEAD (this task, 2026-12-17T12:57-12:58Z):**

| Run | Command | Exit | Output |
|---|---|---:|---|
| 1 | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` | **0** | `--check OK: no drift` |
| 2 | same | **0** | `--check OK: no drift` |

Goldens were hashed before and after the two runs — identical:

| Artifact | SHA-256 (before = after) | Size (B) |
|---|---|---:|
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | 324,897 |
| `tests/parity_vectors/codec_vectors.json` | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | 2,272,381 |
| `tests/parity_vectors/signals.bin` | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | 829,440 |

All three match their manifest entries and snapshot tree copies. The generator itself
(`memdio-rs/tests/gen_parity_goldens.py`, `7234676b…`, 24,047 B) also matches the manifest.

**Pairing result: PASS** — evidence byte-stable and approved; inputs and goldens pair to the
snapshot; live `--check` green at HEAD.

---

## 4. C2 — Rust byte parity

**Evidence:** `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B,
`b3edf050…`), committed clean at HEAD.

Header facts verified: same snapshot fields as §2; HEAD `64fae9b`; UTC 07:52:13Z; toolchain
1.85.0; `source_matches_build_inputs: True`. Body: `cargo test --locked --test byte_parity` in
`memdio-rs/`, exit 0, 72 tests, `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured;
0 filtered out`, `C2-VERDICT=PASS`.

**Input/test pairing at HEAD:**

| Path | SHA-256 (live = manifest = tree copy) | Size (B) |
|---|---|---:|
| `memdio-rs/tests/byte_parity.rs` | `9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e` | 22,600 |
| `memdio-rs/Cargo.toml` | `326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` | 4,267 |
| `memdio-rs/Cargo.lock` | `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` | 21,749 |
| `deny.toml` | `65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8` | 427 |
| `memdio-rs/build.rs` | `deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` | 8,237 |
| `memdio-rs/rust-toolchain.toml` | `c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` | 1,047 |
| `memdio-rs/src/dsp.rs` | `114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` | 18,188 |
| `memdio-rs/src/lib.rs` | `d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` | 40,567 |
| `memdio-rs/src/multichannel.rs` | `bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a` | 46,457 |

All nine equal the hashes recorded in the evidence header's `build_inputs_sha256` (the 8 listed
there) and the manifest entries, and the manifest tree copies re-hash to the same values.

**Not re-executed by this task** (read-only file/hash scope). Independent session-25 execution at
`e1b9066` — `plans/work-p5-c2-byte-parity-s25.md` — records `--locked`, 72 passed, 0 failed, 0
ignored, exit 0; that report is untracked/unreviewed.

**Pairing result: PASS.**

---

## 5. C3 — native-required Python byte parity / authority / ECC

**Evidence:** `phase5-results/c3-native-python-byte-parity-final-s24.txt` (5,516 B,
`7dbc44e7…`), committed clean at HEAD. This exact hash and size are recorded in the APPROVED
`plans/review-p5-c3-final-evidence-s24.md`.

Header facts verified: same snapshot fields as §2; HEAD `64fae9b`; UTC 07:52:14Z; native `.so`
path/sha256/size/build ID; `source_matches_build_inputs: True`. Body:
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`
→ 11 passed, exit 0, `C3-VERDICT=PASS`.

**Native artifact pairing (four-way):**

| Location | SHA-256 | Size (B) |
|---|---|---:|
| live `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | 9,188,200 |
| manifest `native.sha256` | same | 9,188,200 |
| snapshot copy `phase5-results/source-snapshot-final-s24/native/…so` | same (re-hashed) | 9,188,200 |
| evidence header (C1/C2/C3 preambles) | same | 9,188,200 |

Live ELF checks match the manifest `native.elf` block: Build ID
`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, "ELF 64-bit LSB shared object, x86-64 … with
debug_info, not stripped"; mtime 2026-12-17T07:47:33Z (inside the recorded build window
07:47:29-07:47:33Z).

**Test-file pairing:**

| Path | SHA-256 (live = manifest = tree copy) | Size (B) |
|---|---|---:|
| `tests/test_native_python_byte_parity.py` | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` | 17,529 |
| `tests/_parity_native.py` | `01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa` | 12,626 |

**Not re-executed by this task.** Independent session-25 execution at `e1b9066` —
`plans/work-p5-c3-native-parity-s25.md` — records 11/11 passed, 0 skipped, exit 0; that report is
untracked/unreviewed.

**Pairing result: PASS.**

---

## 6. HEAD-label reconciliation (why `HEAD 64fae9b` in the headers is not a discrepancy)

The three evidence headers record `HEAD: 64fae9be… (64fae9b)`. Current HEAD is `e1b9066`.

- `64fae9b` is an ancestor of `e1b9066`.
- The session-24 evidence was captured from the **working tree at base commit `64fae9b`**; those
  working-tree changes were committed unchanged in `dfdef82` (2026-12-17T08:28:07Z).
- `git diff --stat dfdef82..HEAD -- memdio memdio_rs tests memdio-rs deny.toml .github/workflows`
  is **empty**: no code/test/workflow change between the commit that preserved the evidence and
  HEAD.
- Every C1/C2/C3 input re-hashes to the manifest value (§3-§5), and `git status` is clean on those
  paths.

So the content the evidence describes is present byte-for-byte at `e1b9066`; only the commit label
in the header is historical. A reader should not treat `64fae9b` as the current HEAD and should not
infer re-execution at `e1b9066` from these files — that is what the s25 reruns and this task's C1
`--check` provide.

---

## 7. Findings and residuals

**No discrepancies.** Specifically:

| Check | Result |
|---|---|
| Three evidence files vs their HEAD blobs | identical (3/3) |
| Three evidence files vs their recorded sizes/hashes in reviews | identical (C3 hash+size explicitly; C1/C2 sizes consistent) |
| 8 recorded build inputs, live vs header vs manifest vs tree copies | identical (8/8 x 4) |
| Native `.so`, live vs manifest vs snapshot vs header | identical (hash, size, Build ID) |
| Goldens + generator + test files vs manifest/tree | identical (all matched) |
| Manifest self-verification (1,542 entries, identity digest) | PASS |
| Manifest content drift in live tree | none on C1/C2/C3 surfaces; only 3 post-capture docs changed |
| C1 live `--check` at HEAD (2 runs) | exit 0, no drift, goldens unchanged |
| Worktree modification of C1-C3 inputs/evidence | none |

**Residual caveats (recorded, not failures):**

1. **Evidence files postdate the snapshot** by 59-62 s and are not manifest entries; their pairing
   is by inputs plus their own committed blobs (RC1 of
   `plans/review-p5-final-freeze-report-fix-s24.md`). Nothing in this recheck changes that
   limitation: it verifies bytes, not that the recorded commands ran against the snapshot's exact
   bytes at 07:52Z.
2. **Tracked-set growth:** the verifier's `--repo` mode exits FAIL on 3,023 tracked files absent
   from the 527-entry tracked manifest subset. This is commit growth after capture, not evidence
   drift.
3. **C2/C3 were not re-executed here** (read-only scope). The s25 reruns are the only HEAD-time
   executions and are unreviewed; the approved execution evidence remains the 07:52Z runs.
4. The C1 `--check` protects golden drift only; it does not re-run the byte-parity/pytest proofs.

---

## 8. Read-only statement

Only `plans/work-p5-c123-recheck-s26.md` (this file) was created. Commands executed were read-only:
`git rev-parse/log/show/status/diff/ls-files`, `sha256sum`, `ls`, `stat`, `readelf -n`, a Python
hash/JSON reader, `phase5-results/source-snapshot-final-s24/verify_snapshot.py` (reads only), and
`memdio-rs/tests/gen_parity_goldens.py --check` (read-only drift check; goldens hashed before and
after and unchanged). No test suite, build, benchmark, network call, credential read or git mutation
was performed. Scratch comparisons were kept under `/home/node/tmp/opencode/` only.

**File created:** `plans/work-p5-c123-recheck-s26.md`.

# P5-EVIDENCE-STALENESS-S27 — `phase5-results/*.txt` header audit vs current HEAD and the s24 freeze

**Capture: 2026-12-18T08:34:18Z.** Read-only: only this report written; no evidence, source, plan,
index or Git edit; no test, build, benchmark or network call.
Repo `/home/node/work/memdio`, branch `phase5-parity`.

**Anchors (live):** current HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
`phase5-results/source-snapshot-final-s24/git-info.txt` → HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`), captured 2026-12-17T07:51:12Z,
`manifest_sha256 = b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`,
`identity_digest = faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`.
The earlier `source-snapshot-s24/manifest.json` hashes to
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (matches the header pins).

**Pending code change:** worktree has an uncommitted `memdio_rs/__init__.py` modification
(+198/−13 lines: GF division, polynomial multiply/eval, Berlekamp–Massey RS decoding for the
dependency-light Python fallback) plus `memdio-rs/README.md` edits (+12/−4). `memdio-rs/src/lib.rs` and
other Rust inputs are unchanged relative to the C12 evidence pins (below). The fix changes the
**fallback (USE_RUST=0 / no-wheel) decode path**, not the native `.so`.

## 0. Bottom line

* **28** top-level `.txt` evidence files; **zero** are pinned to current HEAD `e1b9066`. Headers pin
  `64fae9b` (17 files with an explicit HEAD) or pin nothing (11 files). 30 commits separate the two
  HEADs; Rust sources (`lib.rs`, `dsp.rs`, `multichannel.rs`, `Cargo.toml`, toolchain, `scripts/phase5_verify.sh`)
  changed in that interval, though C12's pinned input bytes still match today's files.
* **Class (a)** frozen s24 evidence: 11 files. **Class (b)** live / needs a new frozen re-run: 17 files
  (6 of them the INDEX-deprecated `c12-raw-*` set). **Class (c)** referenced evidence missing:
  C13 (`c13-parity-ci-run.json`, `ci/<run-id>/matrix-jobs.json`), the C2 macOS leg, and the C5/C6/C7
  matrix cells — no `.txt` file exists for these.
* The pending `memdio_rs` fallback fix invalidates the **fallback-path** evidence (§4); native-only
  bytes are still current and only need re-freezing if a new snapshot is cut.

## 1. Table — all `phase5-results/*.txt` (classes: a = frozen s24, b = live/needs new frozen run, c = referenced file missing)

Header reference column abbreviates: `H64` = `64fae9be…`, `MAN_s24` = `dbaf5a1d…`,
`MAN_final` = `b3944c7e…`, `SNAP_final` = `source-snapshot-final-s24`, `SNAP_s24` = `source-snapshot-s24`.

| C | File | Size / UTC | Header refs | Cls | One-line reason |
|---|---|---|---|---|---|
| 1 | `c1-goldens-check-final-s24.txt` | 5,093 B / 07:52:11Z | H64, MAN_final, SNAP_final | a | Final freeze of golden `--check` twice; references final snapshot. Written 07:52, after the 07:51:12 capture, so not itself inside the snapshot tree. |
| 1 | `c1-goldens-check-s24.txt` | 1,264 B / 07:45:11Z | H64, MAN_s24 | a | s24 golden check pinned to `64fae9b` and the earlier manifest; frozen. |
| 1 | `c1-goldens-check.txt` | 3,003 B / 03:23:47Z | H64; no snapshot/sha pin | b | INDEX row 1's current evidence; old HEAD, no freeze reference, exercises the fallback path the pending fix changes. |
| 2 | `c2-byte-parity-final-s24.txt` | 7,551 B / 07:52:13Z | H64, MAN_final, SNAP_final | a | Explicit final freeze of Rust byte parity; native `.so` sha `d70bd1e9…` still current. |
| 2 | `c2-byte-parity-s24.txt` | 4,249 B / 06:51:06Z | H64, MAN_s24, SNAP_s24 | a | s24 rerun of byte parity with manifest pin; frozen. |
| 2 | `c2-byte_parity-ubuntu.txt` | 4,538 B / 03:27:08Z | H64; no snapshot pin | b | INDEX row 2's current Ubuntu evidence at old HEAD; needs re-freeze for any new gate run. |
| 2 | (no file) `c2-byte_parity-macos.txt` | — | — | c | INDEX:12/39 — macOS leg **PENDING**; no `.txt` on disk. |
| 3 | `c3-native-python-byte-parity-final-s24.txt` | 5,516 B / 07:52:14Z | H64, MAN_final, SNAP_final | a | Final freeze of native-required parity/guards; frozen at `64fae9b`. |
| 3 | `c3-native-python-byte-parity-s24.txt` | 2,919 B / 06:51Z | H64, MAN_s24, native sha `9db3e059…` | a | s24 native parity with manifest + native hash pins; frozen. |
| 3 | `c3-native-python-byte-parity.txt` | 4,562 B / 03:36:38Z | H64 mentioned, dirty-state disclosure; no snapshot pin | b | INDEX row 3's current evidence from a dirty worktree; no freeze identity. |
| 4 | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B / 04:35:06Z | no HEAD/snapshot/sha pin | b | Local-only fallback leg; directly exercises the changed Python ECC — must be re-run and frozen. |
| 4 | `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B / 04:35:06Z | no HEAD/snapshot/sha pin | b | Companion native leg; captured with no HEAD pin, so not a reproducible freeze. |
| 5 | `c5-codec-determinism-s24.txt` | 858 B / 06:50:49Z | H64, MAN_s24 | a | s24 determinism snapshot pin; frozen, but only one local leg, not the 16-cell matrix. |
| 5 | (no files) `c5-determinism-*.txt` (16 cells) | — | — | c | INDEX:15 — expected 16-cell evidence absent; only the s24 local file exists. |
| 6 | `c6-loader-pipeline-parity-s24.txt` | 1,895 B / 07:14:38Z | H64, MAN_s24 | a | s24 loader contract pinned to HEAD + manifest; frozen. |
| 6 | (no files) `c6-loader-contract-*.txt` (16 cells) | — | — | c | INDEX:16 — expected 16-cell evidence absent. |
| 7 | `c7-optout-leg-s24.txt` | 1,256 B / 06:51:07Z | H64 (short), MAN_s24 | a | s24 USE_RUST=0 opt-out leg; frozen, but fallback code changed afterwards. |
| 7 | (no files) `c7-optout-leg-USE_RUST0-*.txt` (8 cells) | — | — | c | INDEX:17 — expected 8-cell evidence absent. |
| 8 | `c8-native-green-run.txt` | 1,212 B / 03:34:42Z | UTC + command only; no HEAD/sha/snapshot | b | Old native green run (81 passed) with no identity pin; paired red leg needs re-freeze after changes. |
| 8 | `c8-red-leg-scratch-venv.txt` | 35,134 B / 03:44:22Z | H64, source sha pins (`01aacb2c…`, `1b7c3a75…`, `a13ee10e…`, `67d66590…`) | b | Isolation probe; wheel path `memdio-rs/target/wheels` is **intentionally** absent. No snapshot pin; source hashes are pre-fix. |
| 9 | `c9-no-tolerance-grep.txt` | 720 B / 2026-12-16T18:45:09Z | UTC/host/tool only | b | INDEX:19/40 — present but **not acceptance-grade** (wrong grep/file set); rerun needed after source fixes. |
| 10 | `c10-no-pymc-grep.txt` | 447 B / 2026-12-16T18:45:09Z | UTC/host/tool only | b | INDEX:20/41 — incomplete header; empty-output grep, no HEAD pin. |
| 11 | `c11-no-conditional-ecc-grep.txt` | 399 B / 2026-12-16T18:45:09Z | UTC/host/tool only | b | Inverted grep of `memdio/core/encoder.py`; no HEAD pin, so not tied to current bytes. |
| 12 | `c12-rust-verification-loop.txt` | 6,875 B / (dirty worktree, session 24) | H64; 13 pinned input sha256 + native `.so` `d70bd1e9…` | a | Frozen at `64fae9b` with dirty MSRV/lock edits; **all 12 resolvable pins match current bytes** (§2). INDEX:22 shows clippy/machete/deny BLOCKED. |
| 12 | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 B / 04:35:18Z | no HEAD pin; refs `c12-raw-final-s24/*` | a | Historical pre-toolchain-fix generation, explicitly labelled; raw logs it cites still exist. |
| 12 | `c12-raw-clippy.txt` | 299 B / none | none | b | INDEX:30 — old raw output, "not to be used"; superseded by the loop file. |
| 12 | `c12-raw-extra.txt` | 740 B / none | none | b | INDEX:31 — deprecated raw output. |
| 12 | `c12-raw-fmt.txt` | 3,601 B / none | none | b | INDEX:32 — deprecated raw output. |
| 12 | `c12-raw-machete-deny.txt` | 442 B / none | none | b | INDEX:33 — deprecated raw output. |
| 12 | `c12-raw-test.txt` | 25,155 B / none | none | b | INDEX:34 — deprecated raw output. |
| 12 | `c12-raw-versions.txt` | 835 B / none | none | b | INDEX:35 — deprecated raw output. |
| 13 | (no file) `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | — | — | c | INDEX:23 — CI-only evidence **absent**; the only C1–C16 criterion with no local `.txt` at all. |
| 14 | (no `.txt`; JSON) `c14-phase4-schema-fixture.json` | present | — | a | INDEX:24 — JSON evidence exists; not a `.txt`, listed here for gate completeness. |
| 15 | `c15-parity-doc-set-equality.txt` | 2,342 B / 2026-12-16T18:45:12Z | UTC/host/tool only | b | INDEX:25/42 — incomplete header; no HEAD/snapshot pin. |
| 16 | (no `.txt`; `.md`) `c16-divergence-review.md` | 15,496 B / mtime 04:28:24Z | H64-era; sha `f8c77bdc…` | b | INDEX:26 — present but truncated (243 LF / unterminated L244); needs manual completion, not a header re-run. |

## 2. Cross-checks performed (not just header reading)

* **Snapshot copy hashes:** every `-s24` file with a copy inside `source-snapshot-final-s24/tree/`
  is byte-identical to the live file (verified by sha256). The three "final freeze" files
  (`c1…final`, `c2…final`, `c3…final`) have **no** copy inside the snapshot — expected, since they
  were written at 07:52, after the 07:51:12 capture; they reference its manifest instead.
* **Nested snapshot is older, not drift:** `source-snapshot-final-s24/…/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt`
  is 10,917 B / sha `656002ca…`, versus the live and direct-snapshot copy 6,875 B / `743c2444…`.
  That is the older s24 generation nested inside the final snapshot, not a changed file.
* **C12 pins still reproduce:** 13 sha256 pins in `c12-rust-verification-loop.txt`; all 12 real
  source/config pins match current bytes. The 13th is `../.venv/…/memdio_rs_native…so`, whose
  current hash `d70bd1e9…` also matches (path is relative to `memdio-rs/`).
* **Manifest pins reproduce:** `source-snapshot-s24/manifest.json` = `dbaf5a1d…`,
  `source-snapshot-final-s24/manifest.json` = `b3944c7e…` (git-info agrees).
* **"Missing" paths that are *not* defects:** `tests/byte_parity.rs` etc. in raw outputs are relative
  to `memdio-rs/`; the C8 red leg's absent wheel is the point of the isolation probe; the
  `target/debug/build/…/out/…` lines are historical Cargo build products.
* **INDEX contradiction retained:** `INDEX.md:26` marks C16 PENDING while `:50` lists c16 among
  "Entirely missing (5)"; the 15,496 B `.md` settles it as truncated, not missing.

## 3. Evidence needing regeneration after the pending `memdio_rs` fix (short list)

The uncommitted fix changes the pure-Python fallback RS/GF decode, so regenerate the **USE_RUST=0 /
no-wheel** evidence first:

1. **`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`** — direct fallback codec matrix; highest
   priority. Re-run and freeze with the new HEAD + manifest pin (and re-run the USE_RUST1 companion
   so the pair stays comparable).
2. **`c1-goldens-check.txt` / `c1-goldens-check-final-s24.txt`** — golden `--check` currently from
   the old code state; re-run after the fix before citing C1.
3. **`c7-optout-leg-s24.txt`** — the opt-out leg is exactly the fallback path being changed.
4. **`c5-codec-determinism-s24.txt` and `c6-loader-pipeline-parity-s24.txt`** — their local USE_RUST=0
   legs must be re-frozen; the 16-cell C5/C6 and 8-cell C7 evidence (class c) remains absent.
5. **`c8-native-green-run.txt` + `c8-red-leg-scratch-venv.txt`** — re-run as a pair if a new snapshot
   is cut, to keep C3's required green/red pairing valid, even though the native bytes themselves
   are unchanged.
6. **`c9` / `c10` / `c11` / `c15`** — unpinned grep/header checks; re-run to add HEAD/tool/host pins
   (C9 must also fix its command per INDEX:40).
7. **C13** cannot be regenerated locally: it needs the user-only CI run and evidence acquisition;
   **C16** needs manual review completion, not a command re-run. **C12's pinned inputs already match
   current bytes**, so it does not need regeneration solely because of this Python-side fix.

**Gate reading:** even if every (b) file were refreshed, Phase 5 still cannot exit while C13 (class c)
and C16 (truncated review) are open and C12 lacks criterion-level approval — consistent with
`plans/work-p5-exit-gate-state-s26.md:29–45` and `plans/work-p5-gate-decision-needs-s26.md:19–32`.

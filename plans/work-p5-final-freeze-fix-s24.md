# WORK — Phase 5 final freeze report (session 24, fix after review)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY documentation

**Task:** revise `plans/work-p5-final-freeze-s24.md` against
`plans/review-p5-final-freeze-s24.md` (CHANGES_REQUESTED).

**Inputs read:** `plans/review-p5-final-freeze-s24.md`,
`plans/work-p5-final-freeze-s24.md`, `plans/work-p5-final-freeze-audit-fix-s24.md`,
`phase5-results/source-snapshot-final-s24/` (`manifest.json`, `README.md`,
`git-info.txt`), and `phase5-results/c1-goldens-check-final-s24.txt`,
`phase5-results/c2-byte-parity-final-s24.txt`,
`phase5-results/c3-native-python-byte-parity-final-s24.txt` (read-only).
No cargo/maturin, no tests, no source/snapshot/evidence edits, no
Git-mutating commands.

**Supersedes:** `plans/work-p5-final-freeze-s24.md` for the live-run
attribution, verifier-scope, snapshot-scope and build-provenance statements;
the snapshot identity, hashes, and file counts are retained as factual.

**Review-change map:**

| Review required change | Addressed in |
|---|---|
| 1 — test-to-snapshot attribution; evidence files post-snapshot and separate; no digest authentication | §1.1, §4, §5.1 |
| 2 — verifier availability/scope; external trusted digest; support hashes reported not authenticated; strict live exclusions target older snapshot; selected-content scope and restore HEAD limitation | §2.1, §2.2, §2.3, §5.2, §5.4 |
| 3 — build provenance bounded to eight-file endpoint equality; raw log missing; pre/post hash records and `results.tsv` are in the snapshot | §3, §5.3 |

## 1. Snapshot identity and factual counts

| Field | Value |
|---|---|
| Snapshot ID | `p5-final-s24-20261217T075112Z-faa149c6` |
| Captured (UTC) | 2026-12-17T07:51:12Z |
| Branch / HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |
| Identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| `manifest.json` sha256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| `manifest.sha256` content | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json` |
| Entries | **1542** = 527 tracked (24 modified from HEAD) + 1014 untracked/non-ignored + 1 venv-binary; 1,541 source/evidence copies in `tree/` plus the separately stored native binary |
| Total content bytes | 30,602,759 |
| In-snapshot `verify_snapshot.py` default result (recorded) | **RESULT: PASS, exit 0** — 1542/1542 entries, 30,602,759 bytes (bounded meaning and fail-open caveat in §2) |

These are **manifest-scope counts for selected captured content**, not a count of
every runtime input or a complete reproducible environment (§2.3). The
independent checks recorded in the audit-fix/review agree on the manifest hash,
identity digest, listed entries, listed sizes/hashes, total bytes, and native
binary hash.

### 1.1 Evidence-to-snapshot attribution (corrected)

All three final C-evidence files cite manifest sha256 `b3944c7e…` in their
headers. That citation **identifies the intended snapshot reference; it does
not prove the commands ran against the snapshot's exact bytes, authenticate the
results, or prove test outcome.** The evidence headers also record the live
worktree `Repo: /home/node/work/memdio`, so the runs occurred in the live
worktree, not from the preserved `source-snapshot-final-s24/tree/` copies.

The three evidence files were created **after** the snapshot capture: their
header timestamps are 2026-12-17T07:52:11Z (C1), 07:52:13Z (C2), and
07:52:14Z (C3), versus snapshot capture 07:51:12Z. None of the three is among
the snapshot's 1,542 manifest entries or present under `tree/` (checked
read-only against `manifest.json`). They are **separate, independently
preservable evidence files**, not part of the snapshot, and must be preserved
and identified separately.

An exact "ran against the preserved contents" claim would require
contemporaneous comparison of the relevant source files, native binary,
runtime/dependency versions and other required inputs at test time against the
snapshot entries. That complete comparison was not established here. The
bounded statement is: the evidence headers identify the intended snapshot, and
the commands/results are recorded contemporaneously in separate post-snapshot
evidence files.

## 2. Verifier availability, scope, and fail-open caveat

### 2.1 In-snapshot verifier

The final snapshot's `verify_snapshot.py` passes in default mode and fails
closed on tested content/membership corruption (missing, extra or tampered
files; size or sha256 mismatch; identity-digest mismatch; a present-but-wrong
`manifest.sha256`). **It is not tamper-proof and has these bounds:**

- **F1 (primary, fail-open):** if `manifest.sha256` is **absent**, the script
  prints a warning and returns **PASS / exit 0**. The manifest checksum is
  optional, not a gate.
- **F2:** the checksum anchor lives inside the same directory it checks; a
  writer able to rewrite the snapshot could alter `manifest.json`, recompute
  the checksum and identity digest, and still PASS. Integrity is against
  accidental corruption, not adversarial tampering.
- **F3:** top-level support files (`README.md`, `git-info.txt`,
  `git-status-porcelain.txt`, `verify_snapshot.py`, `manifest.sha256`) are not
  hashed in `files[]` and are invisible to the per-entry verifier.
- **F4–F5:** the verifier does not assert the manifest's `contents` counters
  nor cross-check `native.sha256` against the `files[]` venv-binary entry.
  Those values were independently verified and match for this snapshot, but
  verifier success alone does not prove them.
- **F6:** malformed `manifest.json` crashes with a traceback (nonzero exit, but
  no clean `FAIL:` diagnostic).
- **F7:** `--repo` drift is advisory `WARN` only; a `--repo` PASS must not be
  read as "the live tree still matches".
- **F8:** stronger-verifier availability is corrected in §2.2.

### 2.2 Stronger companion verifier — availability and scope (corrected)

`phase5-results/source-snapshot-s24-verify-v2.py` defaults to the earlier
snapshot, but it accepts:

```bash
python3 phase5-results/source-snapshot-s24-verify-v2.py \
  --snapshot phase5-results/source-snapshot-final-s24 \
  --expected-manifest-sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808 \
  --json
```

Its integrity-only mode returned PASS for this final snapshot (recorded in the
audit-fix: JSON `PASS`, `files_checked == files_expected == 1542`, identity
`faa149c6…`, trusted manifest digest matched); no `--live` option was used.
Qualifications:

- The expected manifest digest must be retained/supplied from an **external
  trusted source**; copying it from the snapshot would not create an
  independent trust anchor.
- The verifier prints hashes for top-level support files; those hashes are
  **reported, not authenticated** against expected values unless separately
  trusted and compared.
- Its strict live exclusions (`SKIP_DIRS` policy) are hardcoded for the
  **earlier** snapshot; its strict live mode is not validated for the final
  snapshot's distinct exclusion inventory. Do not claim a validated
  final-specific strict live comparator. Do not use the integrity PASS to claim
  current live-tree equality.
- The in-snapshot verifier is itself a top-level support file, not covered by
  the final manifest's `files[]`.

**Caveat in one line:** a verifier PASS means the checks in the selected mode
passed for the preserved manifest scope; it does not prove the manifest itself
is authentic, the snapshot covers all inputs, or the live tree matches.

### 2.3 Snapshot scope, exclusions, and restore limits

The snapshot is **selected captured content, not a complete reproducible
environment** or an exact reconstruction of the test-time environment.

- Included: 527 tracked files copied from the worktree (24 differ from HEAD),
  1,014 untracked/non-ignored files selected at capture (excluding the snapshot
  directory itself), and the one native `.so` copied separately from `.venv`.
- Excluded or only partially represented: `.git/` (history, index and captured
  Git metadata beyond saved records are absent); `.venv/` (only the one relevant
  native `.so` is preserved; interpreter, installed packages, build frontend and
  other environment files are not); `target/` and `memdio-rs/target/`; Git-ignored
  files including `.cao-tasks/` and other ignored/cache paths; `*.log` ignored
  build output (the live `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`
  is absent from the snapshot); caches, `node_modules`, large benchmark data;
  and the final snapshot directory's support files, which are not all in
  `files[]`.
- It is **not established that the excluded venv/dependency files, ignored
  inputs, or `.git` content were irrelevant** to tests or the build. The
  exclusion description is per the snapshot README; this review did not inventory
  or prove the irrelevance of every excluded path.
- **Restore recipe:** the README sample runs
  `git -C /home/node/work/memdio archive HEAD | tar -x -C "$TMP"` and overlays
  `tree/`. That uses the **live `HEAD`**, not the captured commit
  `64fae9be3e4e729893fcbe87dc66d3e42e71062e`; if HEAD has moved, the result is
  not the captured state. A repository-based restoration must use that exact
  captured revision and reconcile its path set against the manifest (24 tracked
  files differed from HEAD and untracked/ignored paths are not all in the
  commit). A snapshot-only partial extraction (copy `tree/` into an empty dir
  plus the separately preserved native `.so`) recovers only the captured copies,
  not `.git`, `.venv`, dependencies, build outputs or ignored inputs; it is not
  a runnable or exact environment. No restore was performed in this task.

## 3. Native `.so` identity and build provenance (qualified)

| Field | Value |
|---|---|
| Snapshot copy | `phase5-results/source-snapshot-final-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| Size | 9,188,200 B · mtime 2026-12-17T07:47:33Z |
| Live `.venv` copy sha256 | `d70bd1e9…` — **identical to the snapshot copy** (verified in audit/review) |
| ELF BuildID | `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| ABI | `cpython-311-x86_64-linux-gnu` (CPython 3.11.2) |
| Exact build command | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |
| Build window | 2026-12-17T07:47:29Z .. 07:47:33Z |
| Build task | `P5-C12-TOOLCHAIN-FIX` (s24) |
| Toolchain | maturin 1.16.0; rustc 1.85.0; cargo 1.85.0; pyo3 0.29.3; pin 1.85.0 |

The manifest native field, the one `origin="venv-binary"` file entry, the
separately preserved binary, and the live `.venv` copy agree on the recorded
hash. This is a strong identity/checksum record for an identifiable historical
binary, not by itself proof of how that binary was produced.

**Bounded cross-check:** the eight recorded build-input paths (`Cargo.toml`,
`Cargo.lock`, `build.rs`, `rust-toolchain.toml`, `deny.toml`, `src/dsp.rs`,
`src/lib.rs`, `src/multichannel.rs`) have hashes that match the preserved
snapshot copies and the live C12 pre-build hash record; the live pre/post
records (`input-hashes-pre.txt` and `input-hashes-post.txt`) are equal for those
same eight paths, and recorded mtimes precede the build window.

**Qualification (build provenance):** equal pre/post hashes establish
**matching endpoints for the eight recorded files** at two observations. They do
**not** establish "no drift during the build" across all inputs, do not show
those eight files exhaust all build inputs, do not establish that every
environment variable/dependency/tool binary was captured, and are not
independent proof that the recorded compiler or source produced this binary.
They are not a clean independent rebuild or a byte-identical reproducibility
result. Use the bounded statement: **identifiable historical binary, with
matching recorded hash/BuildID/mtime and contemporaneous endpoint records for
eight listed inputs.** Do not state "built from the snapshot source" or
"reproducibly built from these inputs" without stronger contemporaneous linkage
and independent reproduction.

**Raw log caveat (corrected):** the cited
`phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` is gitignored
(`*.log`) and is **not preserved in the snapshot**. However, it is not true
that "only" the self-reported `native-provenance.txt` summary is preserved: the
snapshot's 1,542 entries also include the pre/post input hash records
(`input-hashes-pre.txt`, `input-hashes-post.txt`), `results.tsv`, and other
small C12 records (`build_start_utc.txt`, `build_end_utc.txt`, `end_utc.txt`,
`lock-versions.txt`, `versions.txt`, `maturin-build.rc`, `start_utc.txt`). The
raw build log is missing; the provenance is contemporaneous, internally
consistent evidence with a gap, not independently reproduced build proof. No
cargo/maturin rebuild was run for this correction.

## 4. Final C-evidence: exact commands and results

All three files carry the same header facts: HEAD `64fae9b`, host Debian 12 on
Linux `a7yr9xquq7` x86_64, live `Repo: /home/node/work/memdio`, snapshot
`p5-final-s24-…faa149c6` with manifest `b3944c7e…` and self-verification PASS,
native `.so` `d70bd1e9…`. Their header timestamps are 07:52:11Z–07:52:14Z,
after the 07:51:12Z snapshot capture (§1.1).

| Criterion | Exact command | Run(s) | Result |
|---|---|---|---|
| C1 | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` | 2 runs, each exit 0, 21 output bytes | each prints `--check OK: no drift` → **C1-VERDICT=PASS** |
| C2 | `cd memdio-rs && cargo test --locked --test byte_parity` | 1 run, exit 0, 3010 output bytes | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out` → **C2-VERDICT=PASS** |
| C3 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` | 1 run, exit 0, 793 output bytes | `11 passed in 1.29s` → **C3-VERDICT=PASS** |

C3's only other output is a `pytest_asyncio` deprecation warning (unset
`asyncio_default_fixture_loop_scope`); it is not a failure. No test was skipped
in any of the three runs.

**Attribution:** all three runs executed in the live worktree (header
`Repo: /home/node/work/memdio`), not inside the preserved `tree/`. The manifest
digest in the headers ties them to the intended snapshot reference only; it
does not authenticate the results or prove byte-identical live inputs. The
three evidence files were created after the snapshot and are not among its
1,542 entries; they are separate, independently preservable evidence. To claim
an exact match, contemporaneous test-time hashes of relevant source, native
binary, interpreter/dependencies and other inputs must be compared with the
snapshot; that comparison was not established.

## 5. Caveats

1. **Content reference, not test-execution proof.** The three evidence files
   cite manifest digest `b3944c7e…`, which identifies the intended snapshot
   reference. It does not prove the commands ran against the preserved bytes or
   authenticate results/test outcome. The files are separate post-snapshot
   evidence, not among the 1,542 manifest entries.
2. **Verifier is fail-open without `manifest.sha256`.** The local checksum is
   not an external trust anchor; top-level support hashes are reported but not
   authenticated. v2 supports final-snapshot integrity-only verification with an
   externally trusted expected digest; its strict live exclusions target the
   earlier snapshot and are not validated for this final snapshot. For a real
   integrity gate, check `b3944c7e…` against an out-of-band trusted copy and
   hash/authenticate top-level support files.
3. **Build provenance is contemporaneous and bounded, not reproduced.** Equal
   pre/post hashes cover only the eight recorded files' endpoints, not
   uninterrupted stability of all inputs or independent proof of compiler/source
   provenance. The raw maturin log is absent from the snapshot; the pre/post
   hash records, `results.tsv` and summary records are included. The `.so` was
   not rebuilt in this task (no cargo/maturin run).
4. **Snapshot scope is selected content, not a complete environment.** Excluded
   `.venv`/dependencies, ignored inputs, and `.git` are not established
   irrelevant. The README restore recipe uses current `HEAD`, not the captured
   commit `64fae9b`; use the captured commit or a partial tree-only extraction
   and never claim an exact runnable environment.
5. **Counts drift.** The snapshot is a census at 07:51:12Z; later writes to the
   shared worktree (including the three final evidence files) are not
   represented in its 1,542 entries.
6. **Environment.** Debian 12 userland on x86_64; no macOS or CI evidence is
   included here.

## 6. Files and read-only compliance

| Path | Status |
|---|---|
| `plans/work-p5-final-freeze-fix-s24.md` | This corrected report (new) |
| `plans/work-p5-final-freeze-s24.md` | Read only; superseded for corrected claims |
| `plans/review-p5-final-freeze-s24.md` | Read only |
| `plans/work-p5-final-freeze-audit-fix-s24.md` | Read only |
| `phase5-results/source-snapshot-final-s24/` | Read only |
| `phase5-results/c1-goldens-check-final-s24.txt`, `c2-byte-parity-final-s24.txt`, `c3-native-python-byte-parity-final-s24.txt` | Read only (separate post-snapshot evidence) |

Read-only documentation. No source, snapshot, evidence, workflow, or live native
binary files were changed; no Git-mutating command, build, cargo/maturin, test,
benchmark, or remote call was run. Only this file was written.

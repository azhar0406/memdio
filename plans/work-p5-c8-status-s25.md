# P5-C8-READY-STATUS-S25 (read-only)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `e1b9066`
**Mode:** READ-ONLY. No source edits, no test writes, no Git mutation, no benchmark, no network.
**Task:** refresh the C8 ready-check status from the approved fix docs against the live files as of
the current HEAD.

---

## 0. Document chain of record (s23 → s25)

| Version | Date / branch | Work | Review |
|---|---|---|---|
| s23 | 2026-12-16 | `work-p5-c8-ready-check-s23.md` | CHANGES_REQUESTED |
| s23 fix | — | `work-p5-c8-ready-check-fix-s23.md` | CHANGES_REQUESTED |
| s24 fix2 | 2026-12-17 | `work-p5-c8-ready-check-fix2-s24.md` | CHANGES_REQUESTED |
| s24 fix3 | 2026-12-17 | `work-p5-c8-ready-check-fix3-s24.md` | CHANGES_REQUESTED |
| **s24 fix4 — record** | 2026-12-17 @ `64fae9b` | **`work-p5-c8-ready-check-fix4-s24.md`** | **APPROVED** |
| s24 final note | 2026-12-17 | `work-p5-c8-ready-final-note-s24.md` | incorporation note pointing to fix4 |
| **s25 status — this doc** | 2026-12-17 @ `e1b9066` | `work-p5-c8-status-s25.md` | pending |

Verdict of record: `plans/review-p5-c8-ready-check-fix4-s24.md` → **APPROVED**. The fix4
report is the authoritative C8 ready-check source. This s25 document is the live-vs-record
refresh requested by the task.

---

## 1. Snapshot-of-record identity (approved)

From `work-p5-c8-ready-final-note-s24.md` §1 and re-read live from
`phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | Approved / recorded | Live `manifest.json` | Match? |
|---|---|---|---|
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` | `p5-final-s24-20261217T075112Z-faa149c6` | YES |
| `identity_digest` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | YES |
| `captured_at_utc` | 2026-12-17T07:51:12Z (per fix4 + final note) | 2026-12-17T07:51:12Z | YES |
| `repo.base_commit_HEAD` | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | YES |
| `repo.branch` | `phase5-parity` | `phase5-parity` | YES |
| `contents.entry_count` | 1542 | 1542 | YES |
| `tracked_count` | 527 | 527 | YES |
| `untracked_count` | 1014 | 1014 | YES |
| `total_bytes` | 30,602,759 | 30,602,759 | YES |
| `drift_check.live_drift_paths` at capture | `[]` (empty) | `[]` (empty) | YES |
| `drift_check.head_stable` | `True` | `True` | YES |
| `drift_check.branch_stable` | `True` | `True` | YES |

**Snapshot-of-record is internally consistent** and matches the approved fix4 + final note.

---

## 2. Live drift at current HEAD `e1b9066` (vs. `64fae9b` at capture)

### 2.1 `git status --porcelain`

51 lines: 1 modified, 50 untracked.
- Modified: `status.md` (tracked file, unstaged).
- Untracked: 50 new plan files. **None of the 50 untracked paths is a `memdio-rs/` source file.**
  All are `plans/work-*.md` (s25 status reports) or `plans/review-*.md` (s25 / s24 late
  reviews). The Rust tree is byte-identical to the capture HEAD.

### 2.2 Per-entry hash check `manifest.files` (1542 entries) vs. live tree

| Category | count | Notes |
|---|---|---|
| total entries | 1542 | |
| **missing live** | **0** | Every snapshot entry exists at its path in the live worktree. |
| **checksum match** | **1539** | |
| **checksum mismatch** | **3** | `phase5-results/source-snapshot-s24-verify-v2.py`, `plans/phase5-ci-capture-recipe-fix-s24.md`, `status.md` — all **plan/verify-script** paths, **no `memdio-rs/` path**. |

The 3 mismatches are edits made **after** the `p5-final-s24` capture (2026-12-17T07:51:12Z).
None touches Rust source, pytest surface, or the native artifact.

**C8-relevant conclusion: the live worktree still matches the final C8 acceptance snapshot in
every Rust / parity / test surface; the 3 post-capture mismatches are documentation-only and do
not change C8 criterion 8 readiness.**

---

## 3. Native extension (C8 red-leg dependency)

| Item | Value |
|---|---|
| Recorded in `manifest.json` §`native.snapshot_path` | `phase5-results/source-snapshot-final-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| Live sha256 of that file | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| Recorded sha256 (manifest) | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| **Match?** | **YES** |
| Live `memdio_rs_native` in `.venv` exists | YES, at `.venv/lib/python3.11/site-packages/memdio_rs_native/` |

The native artifact recorded in `phase5-results/c3-native-python-byte-parity-final-s24.txt`
and the current live `.venv` are the same binary.

---

## 4. Scripts / tests of record still present

| Approved surface | Status |
|---|---|
| `scripts/check_relative_links.py` | present, unmodified (25 test cases in `tests/test_check_relative_links.py`) |
| `scripts/phase5_verify.sh` | present; `run_criterion8_red` at lines 127–154 (B2, unchanged reference) |
| `tests/test_native_python_byte_parity.py` | present, unmodified (11 tests + 11-r1 + authority tests per s24 evidence) |
| `tests/_parity_native.py` | present, unmodified (gate semantics unchanged) |
| Rust crate `memdio-rs/` (lib.rs, multichannel.rs, dsp.rs, Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, byte_parity.rs) | present, unmodified vs. `p5-final-s24` |
| `.github/workflows/parity.yml` | present, unmodified vs. capture |

---

## 5. C8 acceptance read (read-only)

| Aspect | Record in approval (fix4 @ `64fae9b`) | Live at `e1b9066` |
|---|---|---|
| `run_criterion8_red` (B2) defined at lines 127–154 | YES, unchanged | YES, unchanged |
| `MEMDIO_PARITY_REQUIRE=1` contract | required (no skip) | same code, same contract |
| `require_native()` raises `NativeExtensionRequired` on absence | YES | YES (gate semantics intact) |
| **C8-critical Rust/parser change** since fix4 approval | **none** | n/a |

**C8 "ready" preserved since the s24 approval.** The B2 script still asserts that acceptance
is not yet closed per fix4 §3 (reproduction requirements): (1) scratch venv, (2) working repo
and venv paths, (3) the exact missing-extension diagnostic, (4) the collection/import-error
rejection path, (5) the flag-unset / native-present negative and positive controls — none of
which a s25 read-only pass can newly satisfy.

---

## 6. Outstanding (unchanged from approval)

- Review readiness is **not** acceptance. Criterion 8 is not certified; `phase5_verify.sh`
  has not been approved as a gate.
- c8 / c3 pairing: observed / **partial**. Shared-snapshot identity and binary identity are
  not yet jointly verified for final acceptance (fix4 §4 – "Stable paired snapshot
  requirement (retained)").
- B2's `run_criterion8_red` still accepts any non-zero pytest exit without asserting the
  `NativeExtensionRequired` diagnostic or rejecting unrelated collection / import failures.
  **Open concern, unchanged since fix4 approval.**

---

## 7. Status table (read this first)

| Aspect | Status | Detail |
|---|---|---|
| C8 "ready" at current HEAD | **PRESERVED / CONDITIONAL** | All code-path surfaces of the s24-approved readonly C8 remain byte-identical. Drift since capture is docs-only (`plans/`, `.md`, `status.md`, one verify-script). No Rust source or parity-test drift. |
| C8 "certified" / "accepted" at current HEAD | NOT VALID | fix4 §2 explicit: approved doc is still wait / evidence-only; native-absence scratch-venv leg remains un-run live. This s25 refresh does not change that. |
| c8 / c3 pairing | partial | unchanged from approval |
| B2 (`run_criterion8_red`) | unchanged | same script, same open concern about exit-code treatment |
| Snapshot of record `faa149c6` | LIVE, consistent, internally verified | 1542 entries, 0 missing, 3 doc-only mismatches, native sha intact |
| `phase5_verify.sh` gate | not approved | unchanged |

---

## 8. Method

- Read only. No source edits, no test edits, no git writes, no benchmark.
- `git rev-parse --short HEAD` → `e1b9066`.
- `git status --porcelain` → 1 M + 50 ??.
- `python3 -c 'import json,hashlib,pathlib; m=json.load(open("phase5-results/source-snapshot-final-s24/manifest.json")); ...'` to re-hash every `manifest.files[].sha256` against the live worktree (1542 entries, single pass).
- `sha256sum` equivalent via `hashlib` on the snapshot native `.so` and on the `.venv`-installed `.so`.

---

## 9. Files

| Path | Purpose |
|---|---|
| `plans/work-p5-c8-status-s25.md` | This document (new). |
| `plans/work-p5-c8-ready-check-fix4-s24.md` | Read-only, primary reference. |
| `plans/review-p5-c8-ready-check-fix4-s24.md` | Read-only, approval of record. |
| `plans/work-p5-c8-ready-final-note-s24.md` | Read-only, incorporation note. |
| `phase5-results/source-snapshot-final-s24/manifest.json` | Read-only, source of all live-vs-record facts. |
| `scripts/check_relative_links.py`, `scripts/phase5_verify.sh`, `tests/test_native_python_byte_parity.py` | Read-only, unchanged. |
| `memdio-rs/` | Read-only, byte-identical vs. capture. |

---

*Read-only: no checker edit, no test edit, no source edit, no git mutation, no untrusted file
write, no network, no benchmark. Single new file: `plans/work-p5-c8-status-s25.md`.*
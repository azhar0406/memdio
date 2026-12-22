# P5 C5 EVIDENCE EXISTS (s26, read-only)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ current HEAD `e1b9066` (file tracked at `dfdef82`)
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** List the C5 evidence file path and record its size.

---

## 1. Criterion 5

From `plans/phase5-exit-criteria.md` line 9:

> **5. Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**

Note (INDEX row 15, `phase5-results/INDEX.md`): the **CI matrix** for C5 — `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16 files) — is recorded as **PENDING**. The **local** evidence file is `c5-codec-determinism-s24.txt`, which exists on disk.

## 2. Verification (2026-12-17, read-only)

**Canonical local C5 evidence file:**

`phase5-results/c5-codec-determinism-s24.txt`

| Check | Result |
|---|---|
| File exists | ✅ present (`phase5-results/c5-codec-determinism-s24.txt`) |
| Size | **858 bytes** |
| Lines | 19 |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| mtime | 2026-12-17 06:50 (epoch 1797484657) |
| git status | clean (no short-status output) |
| git tracked | ✅ `git ls-files` lists the file |
| git log | `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` |

Contents (verbatim, abbreviated): header lines name the command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`, cwd `/home/node/work/memdio`, HEAD `64fae9b…` (historical, dirty worktree), `utc_start`/`utc_end` 2026-12-17T06:50:49Z→06:50:52Z, snapshot manifest `phase5-results/source-snapshot-s24/manifest.json` + its SHA-256, host `a7yr9xquq7`, Linux 7.0.0-38-generic, Python 3.11.2, pytest 9.2.0. Full pytest output: `.... [100%]`, **4 passed in 2.42s**, exit_code=0, `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.

## 3. Bottom line

The C5 local evidence file **exists and is on disk**: `phase5-results/c5-codec-determinism-s24.txt`, 858 bytes (19 lines), SHA-256 `9e2b1353…`, tracked and clean at `dfdef82`. Only one C5-matching file exists in `phase5-results/` (`grep -i c5|determinism`); the 16 CI-matrix variants listed in INDEX.md remain PENDING.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c5-evidence-ls-s26.md` (this file).*

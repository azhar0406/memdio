# P5 C4/C5/C6/C7 evidence recheck (session 26)

**Task:** P5-C4567-EVIDENCE-S26 — verify the C4, C5, C6 and C7 evidence files, hashes, headers and
exit codes read-only at HEAD.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no git mutation; no test suite, build, benchmark or network call was run. Commands used:
`git rev-parse/log/show/status/diff`, `sha256sum`, `wc`, `cat`, `grep`, Python hash/JSON reads.
**Capture:** 2026-12-17T13:05-13:07Z. **Worktree:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; only tracked edit is `M status.md`.
**Criteria source:** `plans/phase5-exit-criteria.md` criteria 4-7 (all **Local-only**; commands
quoted in §2).
**Approvals of record:** `plans/review-p5-c4-evidence-s24.md` APPROVED;
`plans/review-p5-c5-evidence-s24.md` APPROVED; `plans/review-p5-c6-evidence-s24.md` APPROVED;
C7 has **no evidence-file approval** — only the narrow
`plans/review-p5-c7-mapping-verify-s23.md` ("APPROVED for the narrow collection, selector, naming,
and provenance verification", which states it establishes no pass).

---

## 1. Verdict

**Evidence integrity PASS for all five files; approvals differ by criterion.**

| # | Evidence file | Exists | Size (B) | SHA-256 (live = HEAD blob) | Tracked / clean | Exit code | Result line | Evidence approval |
|---|---|---|:--:|---|:--:|:--:|---|---|
| 4a | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | ✓ | 2,818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | ✓ / ✓ | 0 | `12 passed` | **APPROVED** (`review-p5-c4-evidence-s24.md`) |
| 4b | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | ✓ | 2,817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | ✓ / ✓ | 0 | `12 passed` | same |
| 5 | `phase5-results/c5-codec-determinism-s24.txt` | ✓ | 858 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | ✓ / ✓ | 0 | `4 passed` | **APPROVED** (`review-p5-c5-evidence-s24.md`) |
| 6 | `phase5-results/c6-loader-pipeline-parity-s24.txt` | ✓ | 1,895 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | ✓ / ✓ | 0 | `12 passed` | **APPROVED** (`review-p5-c6-evidence-s24.md`) |
| 7 | `phase5-results/c7-optout-leg-s24.txt` | ✓ | 1,256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | ✓ / ✓ | 0 | `16 passed` | **NONE** (narrow mapping review only) |

- All five are committed in `dfdef82edec067880cca8b6592adbfaa01eddc3f` (2026-12-17T08:28:07Z) and
  their live bytes equal `git show HEAD:<path>` byte-for-byte.
- No evidence file has been modified since capture (`git status` clean on all five).
- No failing, skipped or errored test is recorded: C4 `12 passed` ×2, C5 `4 passed`, C6 `12 passed`,
  C7 `16 passed`; each file's own skip/failure line says 0 skipped / 0 failed where present.

---

## 2. Command and criterion conformance

| Criterion (verbatim proof, `plans/phase5-exit-criteria.md:8-11`) | Recorded command in evidence | Conforms |
|---|---|---|
| 4: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0 | `MEMDIO_USE_RUST=0/1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | ✓ same test file and gate; explicit interpreter + both USE_RUST legs |
| 5: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` | ✓ |
| 6: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` | ✓ |
| 7: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0 | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | ✓ same two files, same env gate, exit 0 |

Test-file integrity against the final s24 snapshot manifest: all four executed test files match
their manifest hashes exactly —

| Test file | Size | SHA-256 | Manifest match |
|---|---:|---|---:|
| `tests/test_codec_parity_matrix.py` | 22,337 | `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383` | ✓ |
| `tests/test_codec_determinism.py` | 7,668 | `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` | ✓ |
| `tests/test_loader_pipeline_parity.py` | 18,049 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` | ✓ |
| `tests/test_native_python_byte_parity.py` (not executed by C4-C7; context) | 17,529 | `1b7c3a75…8205379` | ✓ |

`git diff --stat dfdef82..HEAD -- tests memdio-rs` is empty, so the test and source bytes at
`e1b9066` are the bytes the evidence ran against.

---

## 3. Header element matrix

| Element | C4 (both) | C5 | C6 | C7 |
|---|:--:|:--:|:--:|:--:|
| Exact command verbatim | ✓ | ✓ | ✓ | ✓ |
| Working directory | ✓ | ✓ (`cwd=`) | ✓ | **absent** |
| UTC timestamp | ✓ (`Recorded (UTC)`) | ✓ start+end | ✓ start+end | ✓ single stamp |
| HEAD commit | **absent** | ✓ `64fae9b` | ✓ `64fae9b` | ✓ `64fae9b` |
| Snapshot manifest + SHA-256 | **absent** | ✓ (s24 manifest, `dbaf5a1d…`) | ✓ (same) | ✓ (same) |
| Python / pytest versions | ✓ 3.11.2 / 9.2.0 | ✓ | ✓ | ✓ |
| Host OS + uname | ✓ Debian 12 + uname | ✓ host/uname/platform | ✓ Debian + uname | ✓ uname only |
| Full output retained | ✓ | ✓ | ✓ | ✓ |
| Exit code | ✓ `Exit code: 0` | ✓ `exit_code=0` | ✓ `Exit code: 0` | ✓ `Exit Code: 0` |
| Skip/failure line | ✓ | ✓ | ✓ | implicit (`16 passed`) |

C4's header is **substantively complete against its own approved review standard**
(`review-p5-c4-evidence-s24.md` requires "exact command, Python 3.11.2, pytest 9.2.0, Debian 12
bookworm via /etc/os-release, UTC window, working dir" — all present), but it does **not** carry the
HEAD commit or snapshot-manifest pin that the C5/C6/C7 headers carry. That is a consistency gap
relative to the newer header convention, not a violation of the C4 review's stated criteria.

C5/C6/C7 reference the earlier `phase5-results/source-snapshot-s24/manifest.json`; that file exists
and hashes to `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`, matching the
recorded value exactly.

C7 is the thinnest header: no working directory, no separate Python/pytest path, and a single
human-formatted UTC stamp (`Thu Dec 17 06:51:07 UTC 2026`). Its command, versions, HEAD, snapshot
pin, full output (`16 passed`), and `Exit Code: 0` are present, so the run is identifiable, but it
is below the C5/C6 header standard.

---

## 4. HEAD-label reconciliation

All five evidence headers label `HEAD 64fae9b`. Current HEAD is `e1b9066`. The two commits differ
only by evidence/plan commits: `git diff --stat dfdef82..HEAD -- tests memdio-rs` is empty, and the
executed test files hash to their final-snapshot values (§2). Session-25 live checks at `e1b9066`:

| Criterion | s25 status at `e1b9066` | Nature |
|---|---|---|
| C4 | `plans/work-p5-c4-recheck-s25.md`: evidence intact, both legs 12/12 exit 0, reproducible; **no rerun** (collect-only) | read-only recheck |
| C5 | `plans/work-p5-c5-determinism-s25.md`: **4 passed, 0 skipped, exit 0** (11:43:12-15Z) | live rerun |
| C6 | `plans/work-p5-c6-loader-parity-s25.md`: **12 passed, exit 0** | live rerun |
| C7 | `plans/work-p5-c7-status-s25.md`: evidence re-read only, **no rerun** | read-only recheck |

So C5/C6 have HEAD-time execution; C4/C7 do not, and this task additionally did not execute them
(read-only evidence verification).

---

## 5. Findings

1. **C7 lacks a criterion-level evidence approval.** Only
   `plans/review-p5-c7-mapping-verify-s23.md` exists, and it explicitly approves the narrow
   collection/selector/naming/provenance check and states that it "establish[es] no pass". No
   review approves `phase5-results/c7-optout-leg-s24.txt` as criterion-7 evidence. Close with a
   review of the evidence file (command, 16 passed, exit 0).
2. **`phase5-results/INDEX.md` rows 5, 6 and 7 are stale.** They still say **PENDING** and name
   16/16/8-cell `{py}×{ubuntu,macos}` files, while the actual approved evidence is the single local
   files above (`c5-codec-determinism-s24.txt`, `c6-loader-pipeline-parity-s24.txt`,
   `c7-optout-leg-s24.txt`); lines 50, 55 and 79 repeat "c5, c6, c7 … missing/PENDING". This is an
   index-maintenance defect (not evidence drift) and should be corrected by an index-edit task.
3. **C4 header lacks HEAD and snapshot pin.** Its approved review did not require them, so this is a
   consistency note: a reader cannot tell from the C4 file itself which commit/manifest it paired
   to (the review records that separately). C5/C6/C7 carry the pin.
4. **C7 header lacks `cwd` and separate tool lines.** Command, versions, HEAD, snapshot hash, full
   output and exit code are present, so it is usable; it is not at the C5/C6 standard.
5. **C4's two files were untracked at review time** (`review-p5-c4-evidence-s24.md` says
   "Deliverables exist and are untracked (no git mutation)"). They are now tracked and committed in
   `dfdef82`; the review's provenance statement is historically accurate, not a current defect.
6. **No evidence-file hash is recorded in any of the four reviews.** The reviews verify content and
   commands (C5/C6 also independently reran), but none pins the evidence files' SHA-256. The hashes
   in §1 are computed by this task; they have no earlier published value to compare against.

Residual risk: C4 and C7 have no post-capture execution at `e1b9066`; their acceptance rests on the
approved s24 evidence (C7: no approval) plus byte-identity of the test/source surface. This is a
read-only verification, not a fresh test run.

---

## 6. Read-only statement

Only `plans/work-p5-c4567-recheck-s26.md` (this file) was created. No repository file was modified;
no git mutation; no test, build, benchmark, probe or network call was performed. All figures are
point-in-time at the capture above.

**File created:** `plans/work-p5-c4567-recheck-s26.md`.

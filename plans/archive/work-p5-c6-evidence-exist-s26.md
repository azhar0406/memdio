# P5-C6-EVIDENCE-EXIST-S26 — C6 evidence file exists: 1,895 bytes, 24 lines

**Task:** check the C6 evidence file exists and record its size and line count.
**Mode:** READ-ONLY. Only this report was written. No source, test, plan, decision or evidence file was
edited; no Git-mutating command; no benchmark and no pytest run.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`) · root `/home/node/work/memdio`.

**Verdict: the C6 evidence file exists and its metrics are recorded.** The evidence file of record is
`phase5-results/c6-loader-pipeline-parity-s24.txt`: **1,895 bytes**, **24 lines**, SHA-256
`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, Git blob
`cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, tracked and clean at `dfdef82`. One byte-identical copy
exists in the final snapshot tree, and the final manifest's entry (size 1,895, same SHA-256) matches.
Every independent record agrees with these values.

---

## 1. Requirement basis

| Source | What it establishes |
|---|---|
| `plans/phase5-exit-criteria.md:10` | **Criterion 6 — Loader contract**: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0; local-only |
| `phase5-results/INDEX.md:16` | Row 6 evidence: `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) — **PENDING** (CI matrix) |
| `plans/phase5-ci-evidence-plan.md:29,59` | Same 16-cell artifact naming for criterion 6 |
| `plans/phase5-ci-evidence-plan.md:73–75` | Every evidence file must begin with the exact command, tool version, host OS and UTC timestamp |
| `plans/work-p5-c6-files-s26.md:22–33` | Prior s26 record: 1,895 B, hash `f157e654…c08c0`, blob `cbcc1814…`, final-manifest entry |
| `plans/work-p5-c6-loader-content-s26.md:12–22` | Prior s26 record: 24 lines, 1,895 B, same SHA-256; exit marker and `12 passed` |
| `plans/work-p5-index-update-proposal-fix-s24.md:128` (U12) | 1,895 B · `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |

## 2. Existence and metrics (fresh)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Exists | **yes** (`ls -l` → `-rw-r--r-- 1 root root 1895 Dec 17 07:15`) |
| **Size** | **1,895 bytes** |
| **Lines** | **24** (see §3) |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Mode | `644` (`100644` in Git) |
| mtime | 2026-12-17 07:15:00Z |
| Tracked | **yes** (`git ls-files --error-unmatch` → 0) |
| Worktree status | clean (`git status --porcelain` → empty) |
| Last commit touching it | `dfdef82` 2026-12-17T08:28:07Z “wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans” |

## 3. Line count — three methods

| Method | Result |
|---|---|
| `wc -l phase5-results/c6-loader-pipeline-parity-s24.txt` | **24** |
| Byte scan: `data.count(b"\n")` | **24** |
| `str.splitlines()` of the UTF-8 text | **24** |
| Ends with `\n` | yes |
| CRLF count / non-ASCII bytes | 0 / 0 (pure ASCII) |

24 is the line count under every method; no missing-final-newline ambiguity.

## 4. Content the file records (for context)

- Line 4: `Command : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`
- Line 5: working directory `/home/node/work/memdio`; lines 6–7: UTC 2026-12-17T07:14:38Z → 07:14:50Z
- Line 8: `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e`
- Line 9: snapshot-manifest SHA-256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`
- Lines 10–13: Python 3.11.2, pytest 9.2.0, Debian 12 bookworm, uname line
- Lines 19–20: `............  [100%]` / `12 passed in 11.59s`
- Lines 23–24: `Exit code: 0` / `Skip/failure check : 0 skipped, 0 failed`

The required header fields (command, tool versions, host OS, UTC) are all present, plus HEAD and the
snapshot-manifest hash.

## 5. Copies, manifest and scope

| Item | Result |
|---|---|
| Copies outside `.git` | **2**: the live file and `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt`; both 24 lines / 1,895 B / `f157e654…` |
| Final manifest (`source-snapshot-final-s24/manifest.json`, 1,542 entries) | one matching entry: `size: 1895`, `sha256: f157e654…c08c0`, `origin: untracked`, `snapshot_path: tree/phase5-results/c6-loader-pipeline-parity-s24.txt` |
| s24 manifest (691 entries) | **no** entry (the file was written after that snapshot) |
| Other C6 evidence artifacts | none — `ls phase5-results/c6*` returns only this file; the 16 `c6-loader-contract-*` CI-cell files are absent (INDEX row 6 = PENDING) |

## 6. Cross-checks (all match)

| Record | Recorded | Measured | Match |
|---|---|---|---|
| U12 (`work-p5-index-update-proposal-fix-s24.md:128`) | 1,895 B · `f157e654…c08c0` | same | ✅ |
| `work-p5-c6-files-s26.md:22–33` | 1,895 B · `f157e654…c08c0` · blob `cbcc1814…` · final-manifest entry | same | ✅ |
| `work-p5-c6-loader-content-s26.md:12–22` | 24 lines · 1,895 B · same SHA-256 | same | ✅ |
| Final manifest entry | size 1,895 · `f157e654…c08c0` | same | ✅ |
| Evidence line 9 manifest hash | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | live `source-snapshot-s24/manifest.json` hashes to exactly that | ✅ |
| Evidence pass count `12 passed` | 12 | `tests/test_loader_pipeline_parity.py` currently defines 12 `test_` functions | ✅ |

## 7. Caveats

1. **Historic HEAD.** The evidence run records HEAD `64fae9b` (an ancestor of `e1b9066`); the file was
   committed later, in `dfdef82`. This report records the evidence-file metrics, not a fresh gate run.
2. **Test module grew after that HEAD.** `git show 64fae9b:tests/test_loader_pipeline_parity.py` is 374
   lines with 11 `test_` functions (SHA-256 `91067899…`); the current tracked module is 485 lines with
   12 tests (SHA-256 `ce94813c…`), the 111 added lines arriving in `dfdef82`
   (`test_native_present_opt_in_selects_rust_and_frames_match` + `_native_state`). The evidence’s
   `12 passed` therefore reflects the worktree state that was committed later — consistent with the
   independent s24 rerun recorded in `plans/review-p5-c6-evidence-s24.md`. The evidence file itself
   (1,895 B / 24 lines) is unaffected.
3. **Scope.** Only the local evidence file is covered; the 16 CI-cell `c6-loader-contract-*` files remain
   PENDING per `INDEX.md:16`.

## 8. Result

| Requested fact | Result |
|---|---|
| C6 evidence file exists | **yes** — `phase5-results/c6-loader-pipeline-parity-s24.txt`, tracked and clean |
| Size | **1,895 bytes** |
| Line count | **24** (three methods agree; ends with `\n`; ASCII, no CRLF) |
| SHA-256 (recorded) | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |

Read-only respected: only this report was written; no file was edited or run; no Git mutation; no
benchmark.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*
# P5-C6-EVIDENCE-FACTS-QV-S26 — live verification of C6 loader pipeline parity evidence

**Capture:** 2026-12-18T03:28:46Z (UTC, s26) · `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Scope:** read-only — only this report file was written; no source/plan/review/evidence edits, no
Git-mutating command, no test/build/benchmark, no re-run of the recorded pytest command, no network
call. **Baseline tracked changes** (untouched): ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Artifact: **`phase5-results/c6-loader-pipeline-parity-s24.txt`** (the only working-tree file matching
the requested size/line/digest triple):

| Check | Requested | Live at 03:28:46Z | Verdict |
|---|---|---|---|
| bytes | 1,895 B | `stat -c %s` = **1895**; Python `len(bytes)` = **1895**; `git cat-file -s HEAD:<path>` = **1895** | **VERIFIED** |
| lines | 24 | `wc -l` = **24**; LF count = **24**; Python `splitlines()` = **24**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `f157e654…` | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`; live file == `git show HEAD:<path>`; snapshot copy under `phase5-results/source-snapshot-final-s24/tree/…` has the identical digest | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:15:00Z** (`089089558` ns) | frozen |
| snapshot manifest | present | `manifest.json` L2831–2832 lists `path: phase5-results/c6-loader-pipeline-parity-s24.txt`, `snapshot_path: tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | listed |

Disambiguation: the only other 1,895-byte file outside `.git` is `plans/review-p5-c12-replayability-check-s24.md`
(an unrelated review); no second `c6` candidate exists.

## 2. Content and green markers — VERIFIED verbatim

All 24 lines are LF-terminated (0 CR); the stored text is:

```
1  ================================================================================
2  Criterion 6 evidence: loader pipeline parity passes in required native parity mode
3  ================================================================================
4  Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
5  Working directory        : /home/node/work/memdio
6  UTC start                : 2026-12-17T07:14:38Z
7  UTC end                  : 2026-12-17T07:14:50Z
8  HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
9  Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
10 Python                   : Python 3.11.2
11 Pytest                   : pytest 9.2.0
12 Host OS                  : Debian GNU/Linux 12 (bookworm)
13 Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
14 (blank)
15 ============================= FULL TEST OUTPUT =============================
16 /home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
17 The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".
18   warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
19 ............                                                             [100%]
20 12 passed in 11.59s
21 =========================== END FULL TEST OUTPUT ===========================
22 (blank)
23 Exit code: 0
24 Skip/failure check       : 0 skipped, 0 failed
```

Verified markers: title banner L1–L3; command line L4 carries `MEMDIO_PARITY_REQUIRE=1` and
`tests/test_loader_pipeline_parity.py`; UTC window L6–L7 is 12 s (07:14:38Z → 07:14:50Z); test
summary L20 **`12 passed in 11.59s`**; exit attestation L23 **`Exit code: 0`**; skip/failure attestation
L24 **`0 skipped, 0 failed`**. The pytest-asyncio deprecation warning at L16–L18 is part of the
captured output and is not a failure indication.

## 3. Provenance consistency

- L8 records HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`, which matches the record header
  of the co-dated s24 evidence batch; current checkout HEAD is `e1b9066` (later commits), so the file
  itself is unchanged relative to HEAD (`git diff` empty).
- L9 manifest digest `dbaf5a1d…a5cd91`; the snapshot directory holds an identical copy of this file
  (same 1,895 B and sha `f157e654…`).
- Host is `a7yr9xquq7` (protected instance, cited as data only); OS Debian 12; Python 3.11.2; pytest
  9.2.0.

## 4. Limits of this verification

This confirms the stored artifact (identity, Git state, snapshot copy, verbatim content and green
markers). It does not re-execute the pytest command and does not extend the scope of the recorded
single-host/snapshot run.

## Verdict

**VERIFIED.** `phase5-results/c6-loader-pipeline-parity-s24.txt` is live at **1,895 B / 24 LF lines**
(0 CR, fully terminated), sha256
**`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** (prefix `f157e654`), identical to
its HEAD blob and snapshot copy, tracked mode 100644 and clean, mtime frozen 2026-12-17 07:15:00Z;
content ends with `12 passed in 11.59s`, `Exit code: 0`, and `0 skipped, 0 failed`.

---

*Read-only capture 2026-12-18T03:28:46Z at HEAD `e1b9066`.*

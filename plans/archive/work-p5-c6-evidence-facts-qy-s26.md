# P5-C6-EVIDENCE-FACTS-QY-S26 — live check of C6 loader pipeline parity evidence

**Capture:** 2026-12-18T03:35:14Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only. Only this report file was written; no source, plan, review or evidence edited, no
Git mutation, no build/test/benchmark, no re-run of the recorded pytest command, no network call.
**Baseline tracked changes** (untouched): ` M memdio-issues.md`, ` M status.md`.

## 1. Identity — VERIFIED live

Target checked: **`phase5-results/c6-loader-pipeline-parity-s24.txt`** (the requested
1,895 B / 24 lines / sha `f157e654…` triple):

| Property | Requested | Live at 03:35:14Z | Verdict |
|---|---|---|---|
| bytes | 1,895 B | `stat -c %s` = **1895**; Python `len(bytes)` = **1895**; `git cat-file -s HEAD:<path>` = **1895** | **VERIFIED** |
| lines | 24 | `wc -l` = **24**; LF count = **24**; Python `splitlines()` = **24**; CR count = **0**; final byte is LF | **VERIFIED** |
| sha256 | `f157e654…` | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**; live file == `git show HEAD:<path>`; snapshot copy `…/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` == same digest | **VERIFIED** |
| Git | tracked | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD` empty | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:15:00Z** (`089089558` ns) | frozen |
| snapshot manifest | — | `manifest.json` L2831–2835: `size: 1895`, `sha256: f157e654…0c08c0`, `origin: untracked`, snapshot path `tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | consistent |

File-size scan (outside `.git`): only three 1,895-byte files exist — this artifact, its snapshot copy,
and the unrelated `plans/review-p5-c12-replayability-check-s24.md`. No second C6 candidate exists.

## 2. Content — VERIFIED verbatim (24 lines, 0 CR)

Header lines L1–L13 (live):

- L1–L3 banner: `Criterion 6 evidence: loader pipeline parity passes in required native parity mode`.
- L4 `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`.
- L5 `Working directory        : /home/node/work/memdio`.
- L6–L7 `UTC start : 2026-12-17T07:14:38Z`, `UTC end : 2026-12-17T07:14:50Z` (12 s window).
- L8 `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` (recorded run HEAD).
- L9 `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- L10–L13 `Python 3.11.2`, `pytest 9.2.0`, `Debian GNU/Linux 12 (bookworm)`, host `a7yr9xquq7`
  (protected instance, cited as data only).
- L14 blank; L15 `============================= FULL TEST OUTPUT =============================`.

Body and attestations:

- L16–L18 are the captured `pytest_asyncio` deprecation warning (not a failure).
- L19 `............                                                             [100%]`
- L20 **`12 passed in 11.59s`**
- L21 `=========================== END FULL TEST OUTPUT ===========================`
- L22 blank
- L23 **`Exit code: 0`**
- L24 **`Skip/failure check       : 0 skipped, 0 failed`**

Content ends at L24 with LF; no extra bytes after it.

## 3. Scope note

This verifies the artifact as stored and its snapshot/Git identity. It does not re-execute the pytest
command and does not widen the scope of the recorded run (single host `a7yr9xquq7`, recorded HEAD
`64fae9b`; current checkout is `e1b9066`).

## Verdict

**VERIFIED.** `phase5-results/c6-loader-pipeline-parity-s24.txt` is live at **1,895 B / 24 LF lines**
(0 CR, fully terminated), sha256
**`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** (prefix `f157e654`), equal to
its HEAD blob and snapshot copy, tracked mode 100644 and clean, mtime 2026-12-17 07:15:00Z; the
record carries `12 passed in 11.59s`, `Exit code: 0`, and `0 skipped, 0 failed`.

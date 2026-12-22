# P5-C5-EVIDENCE-FACTS-RI-S26 — live verification of the C5 codec determinism evidence

**Capture:** 2026-12-18T03:57:19Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded pytest command, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c5-codec-determinism-s24.txt`**:

| Property | Requested | Live at 03:57:19Z | Verdict |
|---|---|---|---|
| bytes | 858 B | `stat -c %s` = **858**; Python `len(bytes)` = **858**; `git cat-file -s HEAD:<path>` = **858** | **VERIFIED** |
| lines | 19 | `wc -l` = **19**; LF count = **19**; Python `splitlines()` = **19**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `9e2b1353…` | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-17 06:50:58Z** (`906020837` ns) | frozen |
| snapshot copy | — | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` exists, 858 B, sha `9e2b1353…17a41` (identical) | **VERIFIED** |
| manifest | — | final-s24 `manifest.json` L2823–2828: `size: 858`, `sha256: 9e2b1353…17a41`, `mode: 0o644`, `origin: untracked` | consistent |

**Snapshot nuance:** only the final-s24 snapshot contains this artifact. The older
`source-snapshot-s24/` tree (directory mtime 04:35:02Z) predates the evidence file (06:50:49Z–06:50:52Z run,
06:50:58Z mtime) and its manifest has no `c5-codec-determinism-s24.txt` entry; `source-snapshot-final-s24/`
(mtime 07:51:15Z) includes it. The file's own header L6–L7 references
`phase5-results/source-snapshot-s24/manifest.json` with sha256
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`; the live file has that exact
sha256 (211,935 B, mtime 04:34Z).

## 2. Content — VERIFIED verbatim (all 19 lines, 0 CR)

```
1  command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
2  cwd=/home/node/work/memdio
3  utc_start=2026-12-17T06:50:49Z
4  utc_end=2026-12-17T06:50:52Z
5  HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e
6  snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json
7  snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
8  host=a7yr9xquq7
9  uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
10 python_version=Python 3.11.2
11 pytest_version=pytest 9.2.0
12 python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36
13 (blank)
14 --- full pytest output ---
15 ....                                                                     [100%]
16 4 passed in 2.42s
17 --- end pytest output ---
18 exit_code=0
19 skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

Verified markers: L3–L4 3-second run window (06:50:49Z → 06:50:52Z); L5 recorded HEAD `64fae9b`;
L8–L9 protected host `a7yr9xquq7` cited as data only, kernel string Debian host; L14–L17 delimited
full output; L15 progress line `.... [100%]`; L16 **`4 passed in 2.42s`**; L18 **`exit_code=0`**;
L19 **`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`** (terminal line, file ends in LF).
The referenced test file `tests/test_codec_determinism.py` (7,668 B) exists live.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` (mtime 2026-12-17 04:36Z) L15 still lists criterion 5 as **PENDING** with
the older 16-file name pattern `c5-determinism-USE_RUST{0,1}-…`, and L50/L55/L79 say c5 is
"Entirely missing"/"PENDING rerun". Those lines predate the recorded `c5-codec-determinism-s24.txt`
(06:50Z) and are stale relative to the live tracked artifact. Flagged only; no file edited.

## 4. Limits

This verifies the stored artifact (identity, Git state, snapshot copy/manifest, verbatim content).
It does not re-execute the pytest command and does not adjudicate criterion-5 acceptance.

## Verdict

**VERIFIED.** `phase5-results/c5-codec-determinism-s24.txt` is live at **858 B / 19 LF lines** (0 CR,
fully terminated), sha256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (prefix `9e2b1353`), identical to
its HEAD blob and final-s24 snapshot copy, tracked mode 100644 and clean, mtime 2026-12-17 06:50:58Z;
content records `4 passed in 2.42s`, `exit_code=0`, and `PASS (4 passed, 0 skipped, 0 failed)`.

# P5-C5-EVIDENCE-FACTS-RN-S26 — live verification of the C5 codec determinism evidence

**Capture:** 2026-12-18T04:16:56Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded pytest command, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c5-codec-determinism-s24.txt`**:

| Property | Requested | Live at 04:16:56Z | Verdict |
|---|---|---|---|
| bytes | 858 B | `stat -c %s` = **858**; Python `len(bytes)` = **858**; `git cat-file -s HEAD:<path>` = **858** | **VERIFIED** |
| lines | 19 | `wc -l` = **19**; LF count = **19**; Python `splitlines()` = **19**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `9e2b1353…` | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty | **VERIFIED** |
| mtime | frozen | **2026-12-17 06:50:58Z** (`906020837` ns) | frozen |
| snapshot copy | present | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` exists, 858 B, sha `9e2b1353…17a41` (identical) | **VERIFIED** |
| manifest | — | final-s24 `manifest.json` L2823–2828: `size: 858`, `sha256: 9e2b1353…17a41`, `mode: 0o644`, `origin: untracked` | consistent |

**Snapshot nuance:** the final-s24 snapshot (mtime 07:51Z) contains the file; the older
`source-snapshot-s24/` snapshot (mtime 2026-12-17 04:35Z) predates the evidence record (run
06:50:49Z–06:50:52Z, mtime 06:50:58Z) and has no c5 entry. The file's header L6–L7 references
`source-snapshot-s24/manifest.json` with sha
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.

## 2. Content — VERIFIED verbatim (19 lines, 0 CR)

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
10  python_version=Python 3.11.2
11  pytest_version=pytest 9.2.0
12  python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36
13  (blank)
14  --- full pytest output ---
15  ....                                                                     [100%]
16  4 passed in 2.42s
17  --- end pytest output ---
18  exit_code=0
19  skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

Markers verified: L3–L4 3-second window; L5 recorded HEAD `64fae9b`; L8 protected host `a7yr9xquq7`
(data only); L14–L17 delimited output; L15 `.... [100%]`; L16 **`4 passed in 2.42s`**; L18
**`exit_code=0`**; L19 terminal **`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`**.
L13 is the only blank line; file ends with LF after L19.

## 3. Limits

Verifies the stored artifact (identity, Git state, snapshot copy/manifest, verbatim content); does
not re-execute the pytest command and does not adjudicate criterion-5 acceptance.

## Verdict

**VERIFIED.** `phase5-results/c5-codec-determinism-s24.txt` is live at **858 B / 19 LF lines** (0 CR,
fully terminated), sha256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (prefix `9e2b1353`), identical to
its HEAD blob and final-s24 snapshot copy, tracked mode 100644 and clean, mtime 2026-12-17 06:50:58Z;
content records `4 passed in 2.42s`, `exit_code=0`, `PASS (4 passed, 0 skipped, 0 failed)`.

# P5-C5-EVIDENCE-FACTS-SS-S26 — live verification of the C5 codec-determinism evidence

**Capture:** 2026-12-18T05:59:55Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded pytest command, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c5-codec-determinism-s24.txt`**:

| Property | Requested | Live at 05:59:55Z | Verdict |
|---|---|---|---|
| bytes | 858 B | `stat -c %s` = **858**; Python `len(bytes)` = **858**; `git cat-file -s HEAD:<path>` = **858** | **VERIFIED** |
| lines | 19 | `wc -l` = **19**; LF count = **19**; Python `splitlines()` = **19**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `9e2b1353…` | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**; live file == `git show HEAD:<path>`; snapshot copy `source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` == same digest | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644** (blob `45398588…0b8`); `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-17 06:50:58Z** (`906020837` ns) | frozen |
| snapshot manifest | — | final-s24 `manifest.json` L2823–2828: `size: 858`, `sha256: 9e2b1353…c17a41`, `mode: 0o644`, `origin: untracked`, snapshot path `tree/phase5-results/c5-codec-determinism-s24.txt`; older s24 `manifest.json` has **0** entries for this file | consistent |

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

Byte checks: L13 is the only blank line; every line ends LF; nothing follows L19. L1 records the
pytest command for `tests/test_codec_determinism.py` with `MEMDIO_PARITY_REQUIRE=1`; L3–L4 give a 3 s
window (`06:50:49Z`–`06:50:52Z`); L5 records artifact-time HEAD `64fae9be…`; L6–L7 reference the s24
snapshot manifest digest; L8–L12 record host `a7yr9xquq7` (data only; protected instance, never
contacted), Python 3.11.2, pytest 9.2.0 and platform; L15–L16 `4 passed in 2.42s`; L18 `exit_code=0`;
L19 `PASS (4 passed, 0 skipped, 0 failed)`.

## 3. Limits

Verifies the stored artifact (identity, Git state, snapshot copy/manifest, verbatim content); does not
re-execute the pytest command or widen the recorded single-host scope (`a7yr9xquq7`, recorded HEAD
`64fae9b`; current checkout `e1b9066`).

## Verdict

**VERIFIED.** `phase5-results/c5-codec-determinism-s24.txt` is live at **858 B / 19 LF lines** (0 CR,
fully terminated), sha256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (prefix `9e2b1353`), equal to
its HEAD blob and final-s24 snapshot copy, tracked mode 100644 and clean, mtime 2026-12-17 06:50:58Z;
content records `4 passed in 2.42s`, `exit_code=0`, and `PASS (4 passed, 0 skipped, 0 failed)`.

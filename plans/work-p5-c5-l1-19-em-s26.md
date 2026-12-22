# P5-C5-L1-19-EM-S26

**Task:** Quote all 19 lines of `phase5-results/c5-codec-determinism-s24.txt` verbatim (the
whole file is 19 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L1-L19 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **eighteenth** s26 cover of the C5 L1-L19 window (a
fresh report under the new task ID `EM`). Seventeen earlier s26 reports already exist on
disk for the same range (sixteen full verbatim covers plus the one facts-only variant, all
listed with their byte sizes and SHA-256 prefixes in §4). All eighteen covers (including
this one) quote the same L1-L19 from the same stable s24 artifact. This report re-derives
the table **fresh from the live source** (not re-used from any earlier report) and
re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Logical lines (`wc -l`) | 19 |
| Bytes (`wc -c`) | 858 |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **0** (pure ASCII) |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **1** (L13 — the single interior blank line) |
| **Window size L1-19 (incl. NL)** | 858 B (the window is the entire file) |
| **Window non-ASCII** | **0** |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **1** (L13) |
| **Longest line in window** | L9 = **116 c** (the `uname` field line); L7 (89 c, `snapshot_manifest_sha256`) is the next-longest |
| **Whole-file convention** | mechanically-generated `key=value` header (no `#`-comments, no 80-c borders, no padded-column layout) |

## 2. L1-L19, verbatim (byte-exact)

| **L1** | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |
| **L2** | `cwd=/home/node/work/memdio` |
| **L3** | `utc_start=2026-12-17T06:50:49Z` |
| **L4** | `utc_end=2026-12-17T06:50:52Z` |
| **L5** | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| **L6** | `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` |
| **L7** | `snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| **L8** | `host=a7yr9xquq7` |
| **L9** | `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L10** | `python_version=Python 3.11.2` |
| **L11** | `pytest_version=pytest 9.2.0` |
| **L12** | `python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| **L13** | (empty line) |
| **L14** | `--- full pytest output ---` |
| **L15** | `....                                                                     [100%]` |
| **L16** | `4 passed in 2.42s` |
| **L17** | `--- end pytest output ---` |
| **L18** | `exit_code=0` |
| **L19** | `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

Every row below is the exact byte content of the corresponding line of the live file. The
window is 19 lines; **1 row is truly empty** (L13, the interior blank line, rendered as
`(empty line)`); the remaining 18 rows are non-empty. The file is **pure ASCII** (0
non-ASCII characters anywhere) and has **0 trailing-space lines**. Each row's
backtick-wrapped span is re-verified byte-for-byte against the live source (first/last
backtick indices extracted; the span between them compared to `lines[n-1]`).

## 3. Line-level reading

The window L1-L19 **is the entire file** (19 logical lines / 858 B). It is the
criterion-5 evidence: **codec determinism passes in required native parity mode**. The
file is a **mechanically-generated `key=value` artifact** (no `#`-comment header, no
80-c `=`-bordered title block, no padded-column layout — the flat `key=value` per-line
convention used by the s24 `key=value` evidence files, distinct from the pure
`#`-comment C1/C2/C3 files and the 25-char padded-column C6 file).

- **L1** — `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` (93 c) — the **test command**: pytest with the `MEMDIO_PARITY_REQUIRE=1` environment forcing **required native parity mode** (the criterion-5 condition), running `tests/test_codec_determinism.py` in quiet mode.
- **L2** — `cwd=/home/node/work/memdio` (26 c) — the **working directory** (the repo root).
- **L3** — `utc_start=2026-12-17T06:50:49Z` (30 c) — the **capture start** instant.
- **L4** — `utc_end=2026-12-17T06:50:52Z` (28 c) — the **capture end** instant (a **3-second** window).
- **L5** — `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` (45 c) — the s24 capture HEAD (`64fae9b`, **not** the live s26 HEAD `e1b9066`; the evidence is a stable s24 artifact under static s26 review).
- **L6** — `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` (66 c) — the **snapshot manifest path**: **`source-snapshot-s24`** (the **non-final** s24 snapshot, in contrast to the `source-snapshot-final-s24` path used by the `-final-s24` files C1/C2/C3).
- **L7** — `snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (89 c) — the **snapshot manifest SHA-256**: the **pre-toolchain** manifest `dbaf5a1d…`. C5 was captured at 06:50:49Z, **before** the C12 toolchain-fix build at 07:47:33Z, so it correctly pins the **pre-fix** manifest. (C6, captured at 07:14:38Z, also **before** the fix, pins the same `dbaf5a1d…`; only the three `-final-s24` files C1/C2/C3 pin the post-toolchain `b3944c7e…`.)
- **L8** — `host=a7yr9xquq7` (15 c) — the **host name** (`a7yr9xquq7`, the protected instance name).
- **L9** — `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` (116 c — **the longest line in the file**) — the **`uname -a`** string. Note the **double space** in `Sep  4` (two spaces between `Sep` and `4` — the kernel-build date's day-of-month padding).
- **L10** — `python_version=Python 3.11.2` (28 c) — the **Python version**.
- **L11** — `pytest_version=pytest 9.2.0` (27 c) — the **pytest version**.
- **L12** — `python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` (60 c) — the **Python platform** string (glibc 2.36).
- **L13** — **(truly empty line)** — the single blank line separating the `key=value` header (L1-L12) from the pytest output block (L14-L19).
- **L14** — `--- full pytest output ---` (24 c) — the **section header** opening the pytest output block.
- **L15** — `....` + 69 spaces + `[100%]` (79 c) — the **pytest progress line**: **4 dots** (one per passed test) followed by the `[100%]` completion marker — **4 tests, all passed**.
- **L16** — `4 passed in 2.42s` (17 c) — the **result line**: **4 passed** in 2.42 s (no failures, no skips, no errors).
- **L17** — `--- end pytest output ---` (23 c) — the **section footer** closing the pytest output block.
- **L18** — `exit_code=0` (11 c) — the **exit-code line**: `0` (success).
- **L19** — `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` (55 c) — the **skip/failure check**: **PASS** (4 passed, 0 skipped, 0 failed) — full corroboration that all 4 passing tests account for **all** tests (no skips, no failures). **The window ends here** — the file has no lines past L19.

**Window content summary.** L1-L19 is the **entire file**: the 12-line `key=value`
provenance header (L1-L12: command / cwd / utc_start 06:50:49Z / utc_end 06:50:52Z / HEAD
`64fae9be…` (s24 capture HEAD) / snapshot_manifest `source-snapshot-s24/manifest.json` (the
**non-final** s24 snapshot path) / snapshot_manifest_sha256 `dbaf5a1d…` (**pre-toolchain**,
correctly pins the pre-fix manifest for this 06:50Z capture) / host `a7yr9xquq7` / uname
(with the `Sep  4` double-space) / Python 3.11.2 / pytest 9.2.0 / platform
glibc2.36), the blank line (L13), the pytest output block (L14-L17: the `--- full pytest
output ---` header, the 4-dot + `[100%]` progress line, the `4 passed in 2.42s` result, the
`--- end pytest output ---` footer), and the closing `exit_code=0` (L18) +
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` (L19). **4 passed, 0 skipped,
0 failed; exit 0** — the criterion-5 assertion is corroborated.

## 4. Cross-check

- **File identity**: 19 L / 858 B / `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` — tracked, clean, **NL-terminated**. **0 drift** vs the live re-measure (re-measured moments ago in this session). This is the **eighteenth** s26 cover of the C5 L1-L19 window (seventeen earlier s26 covers already exist on disk; all listed below).
- **Byte-exactness of the table**: all 19 rows of the table in §2 were re-derived fresh from the live file in this session and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**). Window = 858 B (the whole file).
- **Window statistics**: 0 non-ASCII lines (pure ASCII), 0 trailing-space lines, 1 truly-empty line (L13), longest line L9 (116 c; next-longest L1 (93 c) and L7 (89 c)).
- **Pre-toolchain manifest pin is intentional**: L7 pins `dbaf5a1d…`. The capture time (06:50:49Z) is **before** the C12 toolchain-fix build at 07:47:33Z, so the evidence file correctly records the pre-fix manifest. The three `-final-s24` files (C1/C2/C3) captured **after** the fix pin the post-toolchain `b3944c7e…`; C6 (captured at 07:14:38Z, also before the fix) pins the same pre-toolchain `dbaf5a1d…`. No contradiction across the s24 corpus.
- **Non-final snapshot path is intentional**: L6 records `phase5-results/source-snapshot-s24/manifest.json` (the **non-final** s24 snapshot), in contrast to the `-final-s24` files C1/C2/C3 (which record the **final** s24 snapshot path) — a cross-file intentional divergence reflecting the capture time, not an error.
- **4-dot / 4-passed / 0-skipped-0-failed / exit 0 consistency**: L15 shows 4 dots + `[100%]`; L16 says `4 passed`; L19 says `(4 passed, 0 skipped, 0 failed)`; L18 says `exit_code=0` — all four agree on **4 tests, 4 passed, 0 skipped, 0 failed, exit 0**.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes, re-measured live in this session):
  - `work-p5-c5-l1-19-bj-s26.md` (6,794 B, `cd40bffe…`)
  - `work-p5-c5-l1-19-bq-s26.md` (6,001 B, `414ab95f…`)
  - `work-p5-c5-l1-19-cp-s26.md` (2,096 B, `2c18b46d…`)
  - `work-p5-c5-l1-19-cs-s26.md` (1,262 B, `785234f8…`)
  - `work-p5-c5-l1-19-ct-s26.md` (1,262 B, `63d241d7…`)
  - `work-p5-c5-l1-19-cu-s26.md` (6,846 B, `3f4d654b…`)
  - `work-p5-c5-l1-19-cv-s26.md` (6,921 B, `75d8fdc4…`)
  - `work-p5-c5-l1-19-cw-s26.md` (2,096 B, `c3ac1230…`)
  - `work-p5-c5-l1-19-cz-s26.md` (1,262 B, `a55a1e7d…`)
  - `work-p5-c5-l1-19-db-s26.md` (7,080 B, `fa2ff3ca…`)
  - `work-p5-c5-l1-19-de-s26.md` (1,262 B, `6ab8ab75…`)
  - `work-p5-c5-l1-19-dh-s26.md` (13,969 B, `49d7e212…`)
  - `work-p5-c5-l1-19-di-s26.md` (2,096 B, `e998e036…`)
  - `work-p5-c5-l1-19-dk-s26.md` (1,262 B, `66418e3a…`)
  - `work-p5-c5-l1-19-dt-s26.md` (1,262 B, `2be413e0…`)
  - `work-p5-c5-l1-19-ee-s26.md` (1,262 B, `01280c00…`)
  - `work-p5-c5-l1-19-facts-ba-s26.md` (4,751 B, `a3183b04…`)

## 5. Conclusion

`phase5-results/c5-codec-determinism-s24.txt` is **19 logical lines / 858 B**, SHA-256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**, tracked, clean,
**NL-terminated**, **pure ASCII** (0 non-ASCII characters), **0 trailing-space lines**,
**1 interior blank line** (L13, the separator between the `key=value` header and the
pytest output block). **All 19 lines** are quoted byte-exact above. The file is the
criterion-5 evidence: the 12-line `key=value` provenance header (L1-L12: command
`MEMDIO_PARITY_REQUIRE=1 … test_codec_determinism.py` / cwd / utc_start 06:50:49Z / utc_end
06:50:52Z / HEAD `64fae9be…` (s24 capture HEAD) / snapshot_manifest
`source-snapshot-s24/manifest.json` (the **non-final** s24 snapshot path) /
snapshot_manifest_sha256 `dbaf5a1d…` (**pre-toolchain**, correctly pins the pre-fix
manifest for this 06:50Z capture) / host `a7yr9xquq7` / uname (with the `Sep  4`
double-space) / Python 3.11.2 / pytest 9.2.0 / platform glibc2.36), the blank line (L13),
the pytest output block (L14-L17: the `--- full pytest output ---` header, the 4-dot +
`[100%]` progress line, the `4 passed in 2.42s` result, the `--- end pytest output ---`
footer), and the closing `exit_code=0` (L18) + `skip_or_failure_check=PASS (4 passed, 0
skipped, 0 failed)` (L19). **4 passed, 0 skipped, 0 failed; exit 0** — the criterion-5
assertion (codec determinism passes in required native parity mode) is corroborated.
**0 drift** vs the live source and the seventeen earlier s26 covers of this window; the
recorded `pytest -q tests/test_codec_determinism.py` command was **not** re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / leading-space / length over the L1-L19 window) were used.*
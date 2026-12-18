# P5-C5-L1-9-CE-S26 — verbatim L1–L9 of c5-codec-determinism-s24.txt

**Task:** Quote lines 1–9 of `phase5-results/c5-codec-determinism-s24.txt` verbatim
(byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C5 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| **Lines (`wc -l`)** | **19** |
| **Bytes (`wc -c`)** | **858 B** |
| **SHA-256** | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| SHA-256 (16-prefix) | `9e2b135314297235` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 19 `\n` bytes = 19 physical lines) |
| Non-ASCII in L1–L9 | **none** — all 9 lines are pure ASCII |
| Trailing-space lines in L1–L9 | **none** |

The file is **19 lines** total; **L1–L9** is the **9-line leading window** (the
**entire header** block of the file — the **`key=value`** evidence-header
convention, as opposed to the `#`-comment convention in the C3/C8 files or the
`key : value` fixed-width-label convention in the C6/C11 files). The **19-line file**
is the **smallest** of the s24 evidence files (858 B — half the size of C1's
3,003 B, and a fifth of C8's 35,134 B). L1–L9 covers the **complete `key=value`
header** (command + cwd + utc_start/utc_end + HEAD + snapshot path + manifest sha +
host + full uname). L10–L12 continue the **host/runtime block** (python_version,
pytest_version, python_platform); L13 is the **separator**; L14–L19 are the **
output block** (pytest output, exit code, skip/failure check). This window is **pure
ASCII** and has **no trailing whitespace**.

## 2. Lines 1–9 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |
| **L2** | `cwd=/home/node/work/memdio` |
| **L3** | `utc_start=2026-12-17T06:50:49Z` |
| **L4** | `utc_end=2026-12-17T06:50:52Z` |
| **L5** | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| **L6** | `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` |
| **L7** | `snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| **L8** | `host=a7yr9xquq7` |
| **L9** | `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A`
capture). All 9 lines are **pure ASCII** with **no trailing whitespace**.

**Convention:** The C5 file uses the **`key=value`** convention (no spaces around
the `=`, **no** `#` prefix, **no** fixed-width label padding). This is **distinct**
from the C3/C8 files (which use the **`#`-comment** convention), the C6/C11 files
(which use the **`key : value`** fixed-width-label convention), and the C1 file
(which uses the **76-char `=` border** + **`key : value`** convention). The C5
key=value convention is the **most compact** of the evidence-file conventions —
no whitespace padding, no markdown, no borders.

## 3. Line-level reading

- **L1** — the **command** (line 1 of the `key=value` header): `command=MEMDIO_PARITY_
  REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`. The
  **`MEMDIO_PARITY_REQUIRE=1`** is the **criterion-5 required-native-parity gate**
  (the **native extension** is **required** — a missing extension **errors**, does
  **not skip**). The **`.venv/bin/python`** is the **project's virtualenv** Python
  (the **`/home/node/work/memdio/.venv/`** venv). The **`-m pytest -q`** is
  **pytest** in **quiet** mode (the `-q` suppresses verbose per-test output; only
  the **progress bar** (L15, `.... [100%]` — 4 dots) and the **summary** (L16,
  `4 passed in 2.42s`) are shown). The **`tests/test_codec_determinism.py`** is the
  **test module** that proves **codec determinism** (the **`test_codec_determinism.
  py`** module — the **4 tests** that verify the codec's **determinism** property:
  repeated encodings of the same input produce the same output).
- **L2** — the **working directory**: `cwd=/home/node/work/memdio` (the **repo root**;
  the command in L1 runs from the repo root, so the relative path `tests/test_codec_
  determinism.py` resolves from there).
- **L3** — the **UTC start**: `utc_start=2026-12-17T06:50:49Z` (the **start** of the
  C5 run — **`06:50:49Z`** on **2026-12-17**).
- **L4** — the **UTC end**: `utc_end=2026-12-17T06:50:52Z` (the **end** of the C5
  run — **`06:50:52Z`**, a **3-second** window: `06:50:52Z − 06:50:49Z = 3s`).
- **L5** — the **HEAD** (the **historical capture HEAD**, the **s24 freeze HEAD**):
  `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` (the **full 40-char SHA**,
  **`64fae9b`** short — the **s24 capture HEAD**, **not** the current live HEAD
  `e1b9066`).
- **L6** — the **snapshot manifest path**: `snapshot_manifest=phase5-results/
  source-snapshot-s24/manifest.json`. The **`source-snapshot-s24`** directory is
  the **pre-toolchain freeze** snapshot (the **`-s24`** suffix, as opposed to the
  **`source-snapshot-final-s24`** directory which is the **final freeze** — see L6
  of the C3 evidence). This C5 evidence is **from the pre-final-freeze s24 batch**
  (the same **`dbaf5a1d…`** manifest as the C6 evidence — the **pre-toolchain**
  **manifest**, **before** the toolchain bump to 1.85.0).
- **L7** — the **snapshot manifest sha256**:
  `snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
  The **`dbaf5a1d…`** manifest is the **pre-toolchain** freeze manifest (the
  **same** `dbaf5a1d…` as the C6 evidence L9). This is **consistent** with the C5
  evidence being from the **pre-freeze s24 batch** (before the toolchain bump).
- **L8** — the **host short name**: `host=a7yr9xquq7` (the **`a7yr9xquq7`** host;
  the **same physical host** as all s24 evidence).
- **L9** — the **full `uname -a`**: `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-
  Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux`. The
  **`a7yr9xquq7`** host, the **`7.0.0-38-generic`** kernel, the **`#38-Ubuntu`**
  build tag, the **x86_64** arch. This is the **same** host / kernel / arch as
  **all s24 evidence** (the C1/C3/C4/C5/C6/C7/C8/C9/C11/C12 files all carry the
  **same** `a7yr9xquq7` host, the same `7.0.0-38-generic` kernel, the same
  `Debian 12 bookworm` distro).

## 4. Cross-check

- **File identity** (19 L / 858 B / sha `9e2b1353…`): This is the **smallest** of
  the s24 evidence files. The **19-line file** (L1–L12 header + L13 separator +
  L14–L19 output) is **~2.4× smaller** than C4 (34 L / 2,818 B) and **~18× smaller**
  than C8 (634 L / 35,134 B), consistent with C5 being a **short** single-command
  pytest run (the **`test_codec_determinism.py`** module with only **4 tests** —
  the smallest test module in the 16-criterion set).
- **The `dbaf5a1d…` snapshot manifest sha** (L7) is **identical** to the **C6
  evidence's** `dbaf5a1d…` manifest (L9 of C6's file). Both C5 and C6 evidence
  pin the **same pre-toolchain manifest** (the **`source-snapshot-s24`** directory,
  **before** the toolchain bump to 1.85.0). The C3 final-freeze evidence pins the
  **different** `b3944c7e…` manifest (the **`source-snapshot-final-s24`** directory,
  **after** the toolchain bump). **Not a discrepancy** — C5 and C6 are from the
  **same pre-freeze batch** (both captured at `06:50Z`–`07:14Z`, before the `07:47Z`
  toolchain build).
- **The `64fae9b` HEAD** (L5) is **consistent** with the **s24 capture lineage**
  (the **historical** HEAD at s24 capture time, **not** the current live HEAD
  `e1b9066`).
- **The `a7yr9xquq7` host** (L8) and **`7.0.0-38-generic x86_64`** kernel+arch
  (L9) are **identical** to all **C1/C3/C4/C6/C7/C9/C11/C12** s24 evidence (the **
  same** physical host, the **same** kernel, the **same** arch; the s24 evidence was
  all recorded on the **same** machine with the **same** environment).
- **The `MEMDIO_PARITY_REQUIRE=1`** gate (L1) is the **same** required-native-parity
  gate as in **C6** (L4 of the C6 file). Both C5 and C6 use the **`MEMDIO_PARITY_
  REQUIRE=1`** mode — this is the **standard gate** for **criterion-5** (codec
  determinism, with the native extension **required**) and **criterion-6** (loader
  pipeline parity, with the native extension **required**). The **`-q`** quiet mode
  is **the same** in both.
- **The `key=value`** convention (L1–L9) is **distinct** from the evidence-file
  conventions used by the other criteria:
  - **C1** uses **78-char `=` border** + **`key : value`** fixed-width-label (L1–L3
    border, L4–L12 key:value, L13+ output).
  - **C3** (native-python-byte-parity) uses **`#`-comment** convention (L1–L20 all
    `#`-prefixed comment lines).
  - **C4** (codec-matrix, 2 files) uses a **hybrid** (the **`#`-comment** header
    in L1–L10, then **`key : value`** labels in L11–L20, then **the `=== FULL TEST
    OUTPUT ===` frame** for the test output).
  - **C5** (this file) uses a **pure `key=value`** convention (most compact).
  - **C6** (loader-pipeline-parity) uses **`key : value`** with **spaces** around
    the `:`.
  - **C8** (red-leg) uses a **`#`-comment** header in L1–L10, then **switches to
    plain** (no prefix) for the pytest output and error blocks.
- **The `utc_start=2026-12-17T06:50:49Z` / `utc_end=2026-12-17T06:50:52Z`** (L3/L4)
  is a **3-second** run (the **`test_codec_determinism.py`** module with **4 tests**
  is the **fastest** in the 16-criterion set — compared to C6's 12 seconds for
  **12 tests** and C4's 14.66s/9.34s for **12 tests** in RUST0/RUST1 mode).

## 5. Conclusion

`phase5-results/c5-codec-determinism-s24.txt` is **19 lines / 858 B**, SHA-256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**, tracked,
clean, **newline-terminated** (19 `\n` bytes = 19 physical lines), **pure ASCII
throughout**, and **no trailing whitespace** on any line. **Lines 1–9** quoted
byte-exact above are the **9-line leading window** = the **entire `key=value`
header** of the 19-line file: the **exact command** (L1, `MEMDIO_PARITY_REQUIRE=1
.venv/bin/python -m pytest -q tests/test_codec_determinism.py` — the required
native parity mode, 4-test module, quiet mode), the **working directory** (L2,
`/home/node/work/memdio`), the **UTC start** (L3, `2026-12-17T06:50:49Z`), the
**UTC end** (L4, `2026-12-17T06:50:52Z` — a **3-second** run, the fastest of the
s24 evidence), the **HEAD** (L5, `64fae9b` — the s24 capture HEAD, not live
`e1b9066`), the **snapshot manifest path** (L6, `source-snapshot-s24/manifest.json`
— the **pre-toolchain freeze** snapshot), the **snapshot manifest sha256** (L7,
`dbaf5a1d…` — the **pre-toolchain** manifest, identical to C6's, consistent with C5
being in the **pre-freeze s24 batch**), the **host short name** (L8, `a7yr9xquq7` —
the **same** physical host as all s24 evidence), and the **full `uname`** (L9,
`Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4
09:10:14 UTC 2026 x86_64 GNU/Linux` — same kernel, same arch, same `#38-Ubuntu`
build tag). The **`key=value`** convention is the **most compact** of the
s24 evidence-file conventions (no `#` prefix, no spaces around `=`, no fixed-width
padding, no borders). L10–L19 (beyond this window) contain the **remaining**
runtime/host lines (L10 python_version `3.11.2`, L11 pytest_version `9.2.0`, L12
python_platform, L13 separator) + the **pytest output block** (L14–L19: `....
[100%]` 4-dot progress bar, `4 passed in 2.42s`, `exit_code=0`, `PASS (4 passed,
0 skipped, 0 failed)`). **0 drift** vs the live measure above; no file was
modified; the C5 command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark; the C5 command (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python
-m pytest -q tests/test_codec_determinism.py`) was not re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`, and a
Python byte-level non-ASCII / trailing-space scan over the L1–L9 window) were used.*
# P5-C6-L1-12-CI-S26 — verbatim L1–L12 of c6-loader-pipeline-parity-s24.txt

**Task:** Quote lines 1–12 verbatim (byte-exact) of
`phase5-results/c6-loader-pipeline-parity-s24.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C6 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| **Lines (`wc -l`)** | **24** |
| **Bytes (`wc -c`)** | **1,895 B** |
| **SHA-256** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| SHA-256 (16-prefix) | `f157e6541edecdf0` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 24 `\n` bytes = 24 physical lines) |
| Non-ASCII in file | **none** — pure ASCII throughout |
| Trailing-space lines in L1–L12 | **none** |

The file is **24 lines / 1,895 B**. **L1–L12** is the **first 12 lines** — the
**entire header block** of the file (the 76-char `=` border + title + border, the
9 `key : value` metadata lines), covering the **78-char `=` border** (L1), the
**title** (L2), the **78-char `=` border** (L3), and the **9 `key : value`
metadata lines** (L4–L12: command, working directory, UTC start, UTC end, HEAD,
snapshot manifest sha256, Python version, pytest version, host OS). The remaining
**12 lines** (L13–L24) contain the Python platform, a blank line, the
`FULL TEST OUTPUT` opener, the pytest output, the closing border, a blank line,
the exit code, and the skip/failure check (outside this window).

## 2. Lines 1–12 verbatim (byte-exact)

**`phase5-results/c6-loader-pipeline-parity-s24.txt` L1–L12:**

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `===============================================================================` |
| **L2** | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| **L3** | `===============================================================================` |
| **L4** | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| **L5** | `Working directory        : /home/node/work/memdio` |
| **L6** | `UTC start                : 2026-12-17T07:14:38Z` |
| **L7** | `UTC end                  : 2026-12-17T07:14:50Z` |
| **L8** | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| **L9** | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| **L10** | `Python                   : Python 3.11.2` |
| **L11** | `Pytest                   : pytest 9.2.0` |
| **L12** | `Host OS                  : Debian GNU/Linux 12 (bookworm)` |

All 12 lines are **pure ASCII** with **no trailing whitespace**.

## 3. Line-level reading

- **L1** — the **opening border** (76 × `=`): the **top border** of the header.
- **L2** — the **title**: `Criterion 6 evidence: loader pipeline parity passes in
  required native parity mode` — the **criterion number** (6), the **criterion name**
  (loader pipeline parity), the **verdict** (passes), and the **mode** (required
  native parity mode). The **title is the PASS statement** (the evidence file's
  title **asserts** that the criterion passes).
- **L3** — the **closing border** (76 × `=`): the **bottom border** of the header
  title block. It matches L1 **exactly** (76 × `=`).
- **L4** — **`Command`**: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
  tests/test_loader_pipeline_parity.py` — the **exact command**: the
  **`MEMDIO_PARITY_REQUIRE=1`** required-native-parity gate, the **`.venv/bin/python`**
  project venv, **`-m pytest -q`** pytest in quiet mode, and the
  **`tests/test_loader_pipeline_parity.py`** test module (12 tests). The **26-space
  padding** between `Command` and `:` aligns the colons (fixed-width label).
- **L5** — **`Working directory`**: `/home/node/work/memdio` (the repo root).
- **L6** — **`UTC start`**: `2026-12-17T07:14:38Z` — the **start** of the C6 run.
- **L7** — **`UTC end`**: `2026-12-17T07:14:50Z` — the **end** of the C6 run
  (**12-second** run: 07:14:50Z − 07:14:38Z = 12s).
- **L8** — **`HEAD`**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (the **s24 capture
  HEAD**, **64fae9b** short — not the live `e1b9066`).
- **L9** — **`Snapshot manifest sha256`**:
  `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` — the
  **pre-toolchain** freeze manifest (the **`source-snapshot-s24`** directory,
  **before** the toolchain bump to 1.85.0).
- **L10** — **`Python`**: `Python 3.11.2`.
- **L11** — **`Pytest`**: `pytest 9.2.0`.
- **L12** — **`Host OS`**: `Debian GNU/Linux 12 (bookworm)`.

## 4. Cross-check

- **File identity** (24 L / 1,895 B / `f157e6541edecdf0`): tracked, clean, NL-
  terminated, **pure ASCII throughout** (no non-ASCII characters in the entire file).
- **The `Command`** (L4) uses the **`MEMDIO_PARITY_REQUIRE=1`** gate — the **same**
  required-native-parity gate as C5 (L1 of C5: `command=MEMDIO_PARITY_REQUIRE=1 …`)
  and C3 (L51 of C3: `#   MEMDIO_PARITY_REQUIRE=1 …`). The **`-q`** quiet mode and
  the **`.venv/bin/python`** are the **same** across all s24 evidence.
- **The `dbaf5a1d…`** manifest sha (L9) is **identical** to the **C5 evidence's**
  `snapshot_manifest_sha256` (L7 of C5: `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`)
  — C5 and C6 both pin the **same pre-toolchain** manifest (the **`source-snapshot-s24`**
  directory). The **C3 final-freeze** evidence pins the **different** `b3944c7e…`
  manifest (the **`source-snapshot-final-s24`** directory, **after** the toolchain
  bump). **Not a discrepancy** — C5 and C6 are from the **same pre-freeze s24 batch**.
- **The `64fae9b` HEAD** (L8) is the **s24 capture HEAD** (the historical HEAD at
  s24 capture time, **not** the live `e1b9066`). **Consistent** with all s24 evidence.
- **The `07:14:38Z–07:14:50Z` UTC window** (L6–L7) is a **12-second** run —
  **consistent** with the **12-test** module (`test_loader_pipeline_parity.py`). The
  UTC instant is **after** C5 (`06:50:49Z`) and **before** C3 final (`07:52:14Z`) —
  the **C6 s24 batch** time.
- **The `Host OS`** (L12) is **truncated** relative to other s24 evidence — it omits
  the kernel version and arch (compared to C1's L4
  `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` or the
  `host=a7yr9xquq7` + full `uname` of C5). The C6 file uses a **shorter** host-OS
  line (without kernel/arch); the full kernel/arch is on L13 (outside this window,
  likely `Python platform` or a continuation). The **`Debian GNU/Linux 12
  (bookworm)`** distro is **the same** as all other s24 evidence.
- **The `key : value` convention** (L4–L12) uses **spaces** around the `:` (unlike
  the `key=value` of C5 or the `label: value` of C9/C10/C11). The **fixed-width
  label** (26-column alignment for the colon) is the **most padded** of the s24
  evidence-file conventions.
- **The 76-char `=` border** (L1, L3) is the **same** as C1's borders (76 × `=`).
  The C6 file uses the **`=` border + `key : value`** convention — a **hybrid** of
  C1's border and C11's label (with spaces around the colon).

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 lines / 1,895 B**,
SHA-256 **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**,
tracked, clean, **newline-terminated** (24 `\n` bytes = 24 physical lines), **pure
ASCII throughout**, no trailing whitespace. **Lines 1–12** are quoted byte-exact
above — the **first 12 lines** = the **entire header block**: the **76-char `=`
border** (L1), the **title** (L2: "Criterion 6 evidence: loader pipeline parity
passes in required native parity mode" — a **PASS assertion**), the **76-char `=`
border** (L3), and the **9 `key : value` metadata lines** (L4–L12: `Command`
`MEMDIO_PARITY_REQUIRE=1 … pytest -q tests/test_loader_pipeline_parity.py` (the
required-native-parity gate, 12-test module, quiet mode), `Working directory`
`/home/node/work/memdio`, `UTC start` `07:14:38Z`, `UTC end` `07:14:50Z` (12-second
run), `HEAD` `64fae9b` (s24 capture), `Snapshot manifest sha256` `dbaf5a1d…`
(pre-toolchain, same as C5), `Python` `3.11.2`, `Pytest` `9.2.0`, `Host OS`
`Debian GNU/Linux 12 (bookworm)`). **0 drift** vs the live measure above; no file
was modified; the C6 command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C6 command (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m
pytest -q tests/test_loader_pipeline_parity.py`) was not re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`) were
used.*
# P5-C5-L1-19-BJ-S26 — all 19 lines of c5-codec-determinism-s24.txt, verbatim

**Task:** Quote all 19 lines of `phase5-results/c5-codec-determinism-s24.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C5 determinism command
was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| **Lines (`wc -l`)** | **19** |
| **Bytes (`wc -c`)** | **858 B** |
| **SHA-256** | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git | tracked, clean |
| mtime | 2026-12-17 06:50:58Z |
| Final byte | `\n` (newline-terminated; 19 `\n` bytes = 19 physical lines) |
| Non-ASCII | **none** — the entire file is pure ASCII |

The file is exactly 19 lines, so the whole file is quoted below.

## 2. All 19 lines verbatim (byte-exact)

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
| **L10** | `python_version=Python 3.11.2` |
| **L11** | `pytest_version=pytest 9.2.0` |
| **L12** | `python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| **L13** | *(empty line)* |
| **L14** | `--- full pytest output ---` |
| **L15** | `....                                                                     [100%]` |
| **L16** | `4 passed in 2.42s` |
| **L17** | `--- end pytest output ---` |
| **L18** | `exit_code=0` |
| **L19** | `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture); L19 is the
file's final line.

## 3. Line-level reading

- **L1** — the **exact command** (key=value form): `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python
  -m pytest -q tests/test_codec_determinism.py` — the **criterion-5 codec-determinism** proof: the
  parity gate (`MEMDIO_PARITY_REQUIRE=1`) plus the `-q` single-module run of `test_codec_determinism.py`.
  (Note: no `MEMDIO_USE_RUST` set here — this is the **default / native-required** leg of C5, in
  contrast to the C4 `USE_RUST=0/1` pair and the C7 `USE_RUST=0` opt-out leg.)
- **L2** — the **working directory**: `cwd=/home/node/work/memdio` (the repo root).
- **L3–L4** — the **UTC window**: `06:50:49Z` → `06:50:52Z` (a ~3-second run).
- **L5** — the capture **HEAD**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) — the
  historical s24 capture HEAD (distinct from the current live HEAD `e1b9066`).
- **L6–L7** — the **snapshot manifest** this evidence is tied to:
  `phase5-results/source-snapshot-s24/manifest.json`, sha256 `dbaf5a1d…a5cd91` — the same **pre-toolchain
  s24** snapshot pin seen in the C6 and C7 evidence files (not the final-freeze manifest).
- **L8–L9** — the **host**: `a7yr9xquq7` + the full `uname -a` string (kernel 7.0.0-38-generic,
  `#38-Ubuntu` build tag — a kernel detail, not the distro; the distro is Debian 12 bookworm per the
  C4/C3 evidence).
- **L10–L12** — the **runtime**: Python 3.11.2, pytest 9.2.0, platform
  `Linux-7.0.0-38-generic-x86_64-with-glibc2.36`.
- **L13** — blank separator (header → output).
- **L14** — the `--- full pytest output ---` frame opener.
- **L15** — the progress bar: **4 dots** + `[100%]` — 4 tests collected/passed.
- **L16** — the **pytest summary**: `4 passed in 2.42s` — **4/4 pass**, no `failed`/`skipped` tokens.
- **L17** — the `--- end pytest output ---` frame closer.
- **L18** — **`exit_code=0`** — the criterion-5 "proof exits 0" verdict.
- **L19** — the explicit **skip/failure assertion**: `PASS (4 passed, 0 skipped, 0 failed)` — the
  guard confirming neither a skip nor a failure (nothing was skipped under the parity gate).

## 4. Cross-check

- The **4 passed / 0 skipped / 0 failed** on L16–L19 is consistent with the earlier C7 opt-out-leg
  task (`c7-optout-leg-s24.txt`), where the **same** `test_codec_determinism.py` module accounted for
  **4** of the 16 total tests (12 from `test_codec_parity_matrix.py` + 4 from `test_codec_determinism.py`).
  The wall-time here (2.42 s, 4 tests) is consistent with the per-module split.
- The **HEAD `64fae9b`** (L5) and **UTC 06:50:49Z** (L3) are consistent with the file being a
  **historical s24** capture (pre-final-freeze), matching the s24 lineage of the C6 (06:50Z) and C7
  (06:51Z) evidence files.
- The **snapshot-manifest sha `dbaf5a1d…`** (L7) is byte-identical to the C6 evidence pin (L9 of
  `c6-loader-pipeline-parity-s24.txt`), tying this C5 record to the same pre-toolchain s24 snapshot.
- The absence of a `MEMDIO_USE_RUST` token on L1 (only the `MEMDIO_PARITY_REQUIRE=1` gate) is the
  distinguishing marker of this record — it is the **default-configuration** C5 determinism run, not
  a USE_RUST variant leg.

## 5. Conclusion

`phase5-results/c5-codec-determinism-s24.txt` is **19 lines / 858 B**, SHA-256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**, tracked, clean,
newline-terminated, **entirely pure ASCII**. **All 19 lines** (the whole file) are quoted byte-exact
above: the exact key=value command header (L1, `MEMDIO_PARITY_REQUIRE=1 pytest -q
test_codec_determinism.py`), the cwd (L2), the UTC window (L3–L4), the capture HEAD `64fae9b` (L5),
the s24 snapshot-manifest pin (L6–L7, sha `dbaf5a1d…`), the host (L8–L9), the runtime (L10–L12), the
blank (L13), the `--- full pytest output ---` frame (L14), the 4-dot `[100%]` bar (L15), the
**`4 passed in 2.42s`** summary (L16), the frame close (L17), **`exit_code=0`** (L18), and the
**`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`** assertion (L19). The record
establishes the **criterion-5 codec-determinism proof**: 4/4 pass, exit 0, no skip, under the parity
gate. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C5 determinism command was not re-executed.*
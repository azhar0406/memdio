# P5-C5-L10-19-BS-S26 — verbatim L10–L19 of c5-codec-determinism-s24.txt

**Task:** Quote lines 10–19 of `phase5-results/c5-codec-determinism-s24.txt` verbatim (byte-exact).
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
| Final byte | `\n` (newline-terminated; 19 `\n` bytes = 19 physical lines) |
| Non-ASCII | **none** — the entire file (L10–L19 in particular) is pure ASCII |

The file is exactly 19 lines; **L10–L19** is the **10-line trailing window** (the last 10 lines,
ending at L19, the file's final line). All 10 lines are pure ASCII.

## 2. Lines 10–19 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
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
file's final line. L13 is an empty line.

## 3. Line-level reading

- **L10** — the **Python interpreter version**: `Python 3.11.2` (the `.venv/bin/python` venv).
- **L11** — the **pytest version**: `pytest 9.2.0`.
- **L12** — the **Python platform** (the `platform.platform()` string): `Linux-7.0.0-38-generic-
  x86_64-with-glibc2.36` — kernel 7.0.0-38-generic, x86_64, glibc 2.36.
- **L13** — blank line (header → output separator).
- **L14** — the `--- full pytest output ---` frame opener.
- **L15** — the progress bar: **4 dots** + `[100%]` — 4 tests collected/passed, converged at 100 %
  of the suite.
- **L16** — the **pytest summary**: `4 passed in 2.42s` — **4/4 pass**, no `failed`/`skipped`
  tokens, wall-time 2.42 s.
- **L17** — the `--- end pytest output ---` frame closer.
- **L18** — **`exit_code=0`** — the criterion-5 "proof exits 0" verdict.
- **L19** — the explicit **skip/failure assertion**: `PASS (4 passed, 0 skipped, 0 failed)` — the
  guard confirming neither a skip nor a failure (nothing was skipped under the parity gate).

## 4. Cross-check

- Identity (19 L / 858 B / sha `9e2b1353…`) matches the earlier C5 tasks this session
  (`work-p5-c5-l1-19-bj-s26.md`, which quoted the **whole** 19-line file; `work-p5-c5-l10-19-bm-
  s26.md`, which quoted this same L10–L19 window) — **live re-measure confirms 0 drift**. This
  window (L10–L19) is a **verbatim subset** of the full L1–L19 window and is byte-identical to
  L10–L19 in the earlier C5 report.
- The **4 passed / 0 skipped / 0 failed** on L16–L19 (and the 4-dot `[100%]` bar on L15) is
  consistent with the C7 opt-out-leg record (`c7-optout-leg-s24.txt`), where the **same**
  `test_codec_determinism.py` module accounted for **4 of the 16 total** tests (12 from
  `test_codec_parity_matrix.py` + 4 from `test_codec_determinism.py`). The wall-time here (2.42 s,
  4 tests) is consistent with the per-module split.
- L12's **platform** (`glibc2.36`, `Linux-7.0.0-38-generic-x86_64`) is consistent with the host
  `uname` line recorded earlier (7.0.0-38-generic, x86_64); glibc 2.36 is a Debian 12 bookworm
  detail.
- **L18 `exit_code=0`** + **L19 `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`** are
  the two criterion-5 verdict lines that close the record (4/4 pass, exit 0, no skip).

## 5. Conclusion

`phase5-results/c5-codec-determinism-s24.txt` is **19 lines / 858 B**, SHA-256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**, tracked, clean,
newline-terminated, **entirely pure ASCII**. **Lines 10–19** (the 10-line trailing window, ending at
the final line) are quoted byte-exact above: the runtime versions (L10 Python 3.11.2 / L11 pytest
9.2.0), the platform (L12, `Linux-7.0.0-38-generic-x86_64-with-glibc2.36`), the blank separator (L13),
the `--- full pytest output ---`/`--- end pytest output ---` frame (L14/L17), the 4-dot `[100%]` bar
(L15), the **`4 passed in 2.42s`** summary (L16), **`exit_code=0`** (L18), and the
**`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`** assertion (L19). The window closes
the record: 4/4 pass, exit 0, no skip, under the parity gate. **0 discrepancies; no file was modified;
no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C5 determinism command was not re-executed.*
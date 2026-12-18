# P5-C6-HEADER-CHECK-AN-S26 — first 5 lines of c6-loader-pipeline-parity-s24.txt + identity

**Task:** Quote the first 5 lines verbatim of `phase5-results/c6-loader-pipeline-parity-s24.txt` and
record its SHA-256 and size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C6 command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| **Lines (`wc -l`)** | **24** |
| **Bytes (`wc -c`)** | **1,895 B** |
| **SHA-256 (full)** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| SHA-256 (16-prefix) | `f157e6541edecdf0` |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated) |

## 2. First 5 lines verbatim (byte-exact, `cat -A`)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `================================================================================` (80 `=` chars) |
| **L2** | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| **L3** | `================================================================================` (80 `=` chars) |
| **L4** | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| **L5** | `Working directory        : /home/node/work/memdio` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output).

## 3. Header structure

The C6 header layout is a banner/command-block style:
- **L1 & L3** — the **80-`=` border lines** (top frame of the evidence block), not a UTC timestamp
  (contrast with the C7/C8/C9 evidence files, which begin with a `#UTC …` comment line).
- **L2** — a **banner line** naming the criterion: "Criterion 6 evidence: loader pipeline parity
  passes in required native parity mode."
- **L4** — the **exact command** (with env-assignment prefix, verbatim): the `MEMDIO_PARITY_REQUIRE=1`
  parity gate + the project venv interpreter running the **loader-pipeline** parity test module
  (`tests/test_loader_pipeline_parity.py`).
- **L5** — the **working directory** (`/home/node/work/memdio`), i.e. the repo root.

## 4. Cross-check (vs. the C6 task already done this session)

The P5-C6 tasks earlier recorded the same identity (**1,895 B / 24 L / sha `f157e654…`**, mtime
07:15:00Z) — **live re-measure matches** (no drift). The C6 criteria task (`work-p5-c6-test-names-i-s26.md`)
also confirmed the same test file (12 test functions) that this command targets.

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 L / 1,895 B**, SHA-256
**`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**, tracked, clean. The **first 5
lines** are: a border of 80 `=`, the "Criterion 6 evidence: loader pipeline parity…" banner, the
second border line, the exact command (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_loader_pipeline_parity.py`), and the working-directory line. **0 discrepancies; command
not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C6 command was not re-executed.*
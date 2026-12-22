# WORK — C8 evidence-file headers (command / tool / host / UTC / exit), live (s26-B)

**Task:** verify the command, tool, host, UTC and exit lines in the headers of both C8 evidence
files, live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `sed`, in-memory Python and reads of `/etc/os-release` / `uname -a`. No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test run or
benchmark.

**Capture:** 2026-12-17T14:55:50Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`. Both evidence files are unchanged (mtime 03:45:28Z / 03:35:21Z).

## 1. Files verified

| File | Lines | Size |
|---|---:|---:|
| `phase5-results/c8-red-leg-scratch-venv.txt` | 634 | 35,134 B |
| `phase5-results/c8-native-green-run.txt` | 11 | 1,212 B |

## 2. `c8-red-leg-scratch-venv.txt` — requested fields all reproduce

| Field | Line(s) | Live content |
|---|---|---|
| **UTC** | L1 | `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)` |
| **Commands** | L4 | red leg, identified test: `MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` |
| | L5 | red leg, whole file: same prefix, `…test_native_python_byte_parity.py` |
| | L6 | negative control (flag unset): `/tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q …::test_zlib_stream_c0_c5` |
| | L7 | paired green control / c3: `MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q …test_native_python_byte_parity.py` |
| **Host OS** | L18 | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` |
| **Tool — Python** | L26 | `Python : 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` (interpreter L27 = scratch venv python) |
| **Tool — pytest** | L28 | `pytest : 9.2.0` (numpy 2.4.6 L29, reedsolo 1.7.0 L30) |
| **Exit lines** | L14 | `setup exit : 0 (venv rc=0, pip rc=0)` |
| | L107 | `# exit: 1 (red_single_rc=1; nonzero as required)` |
| | L421 | `# exit: 1 (red_full_rc=1; nonzero as required)` |
| | L437 | `# exit: 0 (neg_rc=0; 1 skipped)` |
| | L449 | `# exit: 0 (green_rc=0; 11 passed)` |

Supporting header context: scratch repo/venv/HOME L9–12, setup command L13, isolation environment
L15, working directory L16, repository + HEAD `64fae9b…` L19, source hashes L21–25. Result block
L617–621 restates `locator_probe_rc=0`, `red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0`
— consistent with the per-run exit lines above.

## 3. `c8-native-green-run.txt` — requested fields reproduce; host/tool absent by design

| Field | Line | Live content |
|---|---|---|
| **UTC** | L1 | `#UTC 2026-12-17T03:34:42Z` |
| **Command** | L2 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` (five parity files) |
| **Exit line** | L11 | `# exit: 0` (result L10 = `81 passed in 38.12s`) |

**Host and explicit tool-version lines are absent from this file.** It is an 11-line minimal green
control carrying only UTC, CMD, pytest output and exit (L3–9). This is a **documented, correct**
characteristic, not a defect: `review-p5-evidence-header-audit-fix-s24.md:18` states
"`c8-native-green-run.txt` correctly reported missing Ver+Host (it has UTC and CMD lines only)".
No host OS or Python/pytest version line should be expected here.

## 4. Host claim cross-checked against live environment

The red leg's L18 host marks (Debian GNU/Linux 12 "bookworm"; Linux 7.0.0-38-generic with
`#38-Ubuntu SMP`) match the live machine exactly:
`grep PRETTY_NAME /etc/os-release` → `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` and
`uname -a` → `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4
09:10:14 UTC 2026 x86_64 GNU/Linux`. No host-claim discrepancy.

## 5. Verdict

All requested command, tool, host, UTC and exit lines reproduce live:
- **Red leg**: UTC L1, four CMD lines L4–7, host L18, tools L26/L28, exit lines L14/L107/L421/L437/L449 — all exact, internally consistent with the L617–621 result block.
- **Green run**: UTC L1, CMD L2, exit L11 — all exact; host/tool lines are intentionally absent and previously documented as correct.

This was a read-only verification: no command was re-run, no test or criterion acceptance
performed, and no file modified.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-evidence-header-b-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.

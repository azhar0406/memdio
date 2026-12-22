# P5-C3-EVIDENCE-HEADER-B-S26 Verification Report (FIX)

**Task:** Verify header command/tool/host/UTC and exit line in `phase5-results/c3-native-python-byte-parity-final-s24.txt` live.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.
**Fix applied per:** `plans/review-work-p5-c3-evidence-header-b-s26.md` (Verdict
CHANGES_REQUESTED) — 1 required change: complete the command/tool and exit-line
verification.

## 1. Header Verification
The evidence file `phase5-results/c3-native-python-byte-parity-final-s24.txt` was audited for its header metadata.

| Field | live Value | Status |
| :--- | :--- | :---: |
| **Host** | `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` | ✅ Present |
| **OS** | `Debian GNU/Linux 12 (bookworm)` | ✅ Present |
| **UTC** | `2026-12-17T07:52:14Z` | ✅ Present |
| **HEAD** | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | ✅ Present |

### Tool and Command
The file provides detailed provenance for the native extension and the environment:
- **Native Extension**: `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
- **Extension SHA-256**: `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`
- **Python Version**: `3.11.2` (evidence `:43`)
- **Pytest Version**: `pytest 9.2.0` (evidence `:49`)
- **Header command** (evidence `:51`): `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` — the explicit-interpreter form of criterion 3 at `plans/phase5-exit-criteria.md:7` (`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0, Local-only), run here with the project venv's explicit `.venv/bin/python` interpreter.
- **Executed command** (evidence `:56`): `command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` — the same invocation recorded in the run block, using the **absolute** `.venv/bin/python` path.
- **Native-required environment** (evidence `:58`): `env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)` — the required-native gate, under which a missing native extension fails hard.

## 2. Exit Line Verification
The end of the file was audited for the result markers.

- **Actual run exit line** (evidence `:61`): `exit code: 0`
- **Pass Count**: The output records `11 passed in 1.29s` (eleven passing dots at evidence `:67`).
- **VERIFY SUMMARY** (evidence `:72`): `run 1: exit code 0; output_bytes=793`
- **Final Result** (evidence `:73`): `C3-VERDICT=PASS`

## Conclusion
The evidence file `phase5-results/c3-native-python-byte-parity-final-s24.txt` contains a comprehensive header including Host, OS, UTC, and HEAD, the full command/tool provenance (header command at `:51`, executed command at `:56`, native-required environment at `:58`, Python 3.11.2 and pytest 9.2.0), and correctly records a passing exit code (`0` — actual run line `:61` and summary `:72`) and the final `C3-VERDICT=PASS` (`:73`). The header command is the explicit-interpreter form of criterion 3 at `plans/phase5-exit-criteria.md:7`.

---

## What changed (fix annotation, quoting the review's required wording)

**Change 1 — complete the command/tool and exit-line verification (report `:16–26`):**
- Original (incomplete): the "Tool and Command" section listed only the native-extension path, extension SHA-256, and Python 3.11.2; it did **not** state either pytest command or the pytest version. The exit-line section cited only the summary `run 1: exit code 0` and `C3-VERDICT=PASS`, not the actual run exit line.
- Fixed: added the four missing items the review required:
  1. The **header command** at evidence `:51`: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`.
  2. The **executed command** at evidence `:56` using the absolute `.venv/bin/python` path, together with the native-required environment at `:58` (`env_extra: MEMDIO_PARITY_REQUIRE=1`).
  3. **`pytest 9.2.0`** from evidence `:49` (Python 3.11.2 was already reported; now cited to `:43`).
  4. The **actual run exit line** `exit code: 0` at evidence `:61`, alongside the already-cited summary `run 1: exit code 0` at `:72` and `C3-VERDICT=PASS` at `:73`.
- The report now makes **explicit** that the header command (evidence `:51`) is the
  **explicit-interpreter form of criterion 3** at `plans/phase5-exit-criteria.md:7`
  (`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0,
  Local-only), rather than leaving the command unreported.
- Rationale (review `:12–26`): the section titled "Tool and Command" did not state either
  pytest command or the pytest version, so it did not fulfill the assigned command
  verification. All cited values were verified live against the evidence file (5,516 B /
  73 lines; SHA-256 `7dbc44e7…`) and criterion 3.

All previously reported facts (Host, OS, UTC, HEAD, native-extension path, extension
SHA-256, Python 3.11.2, `11 passed in 1.29s`, summary exit 0, `C3-VERDICT=PASS`) are
unchanged.

*Read-only. No source, test, evidence, plan, decision or review file was edited beyond
the creation of this fix report; no Git mutation, no benchmark; no test command was
re-executed.*
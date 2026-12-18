# P5-C8-RED-HEADER-IDENTITY-W-S26 — first 10 lines of c8-red-leg-scratch-venv.txt + UTC/command verification

**Task:** Record the first 10 lines of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim and
verify its UTC and command fields.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the C8 red-leg command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Lines (`wc -l`) | **634** |
| Bytes (`wc -c`) | **35,134** |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| mtime | 2026-12-17 03:45:28Z |
| mode | 0644 |
| Git | tracked, clean |

These match the red-leg identity verified in this session (35,134 B / 634 L, sha `c2c29cfb…`).

## 2. First 10 lines verbatim (byte-exact)

| Line | Content |
|---:|---|
| 1 | `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)` |
| 2 | `# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)` |
| 3 | `# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt` |
| 4 | `# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` |
| 5 | `# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 6 | `# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` |
| 7 | `# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 8 | `# --- scratch venv setup ---` |
| 9 | `scratch repo            : /tmp/opencode/p5-c8-rerun-repo` |
| 10 | `scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)` |

## 3. Field verification

- **UTC (L1):** `2026-12-17T03:44:22Z` — the recorded capture time, with the controlled-run start
  `03:39:13Z` and setup+execution finish `03:44:23Z` in the same line. All three are consistent
  (start → finish spans the scratch-venv build + run).
- **Commands (L4–L7):** four command lines, each clearly labeled:
  - L4 — **red leg**, identified native-dependent test (`::test_zlib_stream_c0_c5`), flag
    `MEMDIO_PARITY_REQUIRE=1`, scratch venv `/tmp/opencode/p5-c8-rerun-venv/bin/python`.
  - L5 — **red leg**, whole-file (the verbatim criterion-8 test file), same flag + scratch venv.
  - L6 — **negative control** (flag *unset*), same scratch venv, same identified test.
  - L7 — **paired green control / c3**, flag set, but the *project* venv
    `/home/node/work/memdio/.venv/bin/python`.
- **Scratch setup (L8–L10):** the red leg ran against a **scratch repo** `/tmp/opencode/p5-c8-rerun-repo`
  whose contents (L10) explicitly exclude the native pieces: no `.venv`, no `memdio-rs/target`, no
  `*.so`, no `memdio_rs_native` package — the condition that makes a native-dependent test go red.

## 4. Conclusion

`c8-red-leg-scratch-venv.txt` (35,134 B / 634 L, tracked, clean, sha `c2c29cfb…`) has its first 10
lines recorded byte-exact above. The **UTC** field (L1) and the **four command** lines (L4–L7,
red-leg identified-test, red-leg whole-file, negative control, paired green/c3) are present, labeled
and internally consistent, and the scratch-repo setup (L8–L10) confirms the red leg ran without any
native `.so`/package. **0 defects; the red-leg command was not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C8 red-leg command was not re-executed.*
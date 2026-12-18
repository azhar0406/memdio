# P5-C8-GREEN-HEADER-E-S26 — verify header and exit line of `phase5-results/c8-native-green-run.txt`

**Task:** verify the header and exit line of `phase5-results/c8-native-green-run.txt` live.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file edited; no Git mutation; no benchmark; the test command was not re-run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `phase5-results/c8-native-green-run.txt` |
| Size / lines | 1,212 B / 11 lines |
| SHA-256 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |
| mtime | `2026-12-17 03:35:21Z` |

## Header (L1-L3)

| Field | Recorded | Present |
|---|---|:---:|
| UTC timestamp | `#UTC 2026-12-17T03:34:42Z` (L1) | ✓ |
| Command | `# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` (L2) | ✓ |
| Run label | `# --- successful native run (memdio_rs wheel installed) ---` (L3) | ✓ |

**No tool version and no host OS line.** Only UTC and command are present, unlike the C9/C10/C11 files, which carry all four fields. The header is therefore incomplete against the four-field recipe (command, tool version, host OS, UTC).

## Exit line and result

| Item | Live |
|---|---|
| Exit line (L11) | `# exit: 0` |
| Summary (L10) | `81 passed in 38.12s` |
| Progress (L8-L9) | 72 dots at 88 %, 9 more at 100 % → 81 |

The exit line is present, says 0, and is consistent with the 81-passed summary and the 81 progress marks.

## Criterion-8 context

`plans/phase5-exit-criteria.md:12` requires a **red leg** (scratch venv without the wheel, nonzero exit) *and* the successful native run. This file is the green half; the red half is `phase5-results/c8-red-leg-scratch-venv.txt`, which `INDEX.md:18` records as PRESENT with "Native-import failure AND exit ≠ 0; paired with c3 as the plan requires. Proper evidence header."

## Result

Header: UTC and command present; **tool version and host OS missing**. Exit line `# exit: 0` present and consistent with 81 passed. File identity tracked and clean.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-green-header-e-s26.md` | created (this report) |

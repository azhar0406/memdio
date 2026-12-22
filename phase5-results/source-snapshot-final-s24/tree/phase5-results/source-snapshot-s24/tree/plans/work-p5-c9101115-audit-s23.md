# PHASE5-C9-C10-C11-C15 evidence audit — session 23 (2026-12-17)

## Requirement baseline
- `plans/phase5-ci-evidence-plan.md` § 0 "Local retention": every criterion
  file carries the command output with command line, tool version and date.
- `plans/work-p5-evidence-c7891015-s23.md` (header rebuild report) promises
  per file: exact command line, tool version, host OS, UTC timestamp, exit
  codes, output, and verbatim criterion commands.
- `phase5-results/INDEX.md` (review of 2026-12-16) required: c9 must be the
  real inverted zero-tolerance grep over the amended file set; c10/c15 need
  command/version/host/time headers.

## Per-file audit — ALL FOUR CONFORM; no file needed fixing
| File | command | tool version | host OS | UTC | verdict |
|---|---|---|---|---|---|
| c9-no-tolerance-grep.txt | yes (verbatim `! grep -rnE ...` over the 4-file amended set) | grep 3.8, bash 5.2.15 | Debian 12, Linux 7.0.0-38 x86_64 | 2026-12-16T18:45:09Z | exit 0, empty match set, scope note present |
| c10-no-pymc-grep.txt | yes (`! grep -rn '_PyMC' ... | grep -v 'DSP'`) | grep 3.8, bash 5.2.15 | same | 2026-12-16T18:45:09Z | exit 0, empty match set |
| c11-no-conditional-ecc-grep.txt | yes (`! grep -n 'except ImportError' memdio/core/encoder.py`) | grep 3.8, bash 5.2.15 | same | 2026-12-16T18:45:09Z | exit 0, empty match set |
| c15-parity-doc-set-equality.txt | yes — two commands: Python set-equality block + `grep -niE 'approximate[[:space:]]+parity' PARITY.md` | Python 3.11.2 (.venv), grep 3.8, bash 5.2.15 | same | 2026-12-16T18:45:12Z | exit 1: 0 (SET EQUALITY: PASS), exit 2: 1 (no-match, expected); both-direction comm output printed |

## Independent re-verification (2026-12-17, same tree, read-only)
Exact commands run from the repo root and observed results:
1. `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
   tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
   memdio-rs/tests/byte_parity.rs` -> exit 0 (no matches) — matches c9.
2. `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py
   PARITY.md | grep -v 'DSP'` -> exit 0 — matches c10.
3. `! grep -n 'except ImportError' memdio/core/encoder.py` -> exit 0 —
   matches c11.
4. Set-equality snippet re-run: `missing: []`, `extra: []`,
   `SET EQUALITY: PASS`; `grep -niE 'approximate[[:space:]]+parity' PARITY.md`
   -> exit 1 (no forbidden wording) — matches c15.

The c15 recorded `actual` set already includes `tests/test_parity_native_locator.py`
(4 parity-glob files) and the listed set matches it; re-run confirms parity.

## Notes
- Criterion-9 scope honored: `tests/test_rust_dsp_cross_language.py` is not
  scanned (amended supervisor decision, decisions.md 2026-12-13); the file
  still contains its `1e-10` divide-guard and is correctly outside the gate.
- INDEX.md's earlier complaints (c9 wrong command; c10/c15 missing headers) are
  resolved by the 2026-12-16T18:45 rebuilds.
- No evidence file lacked required content, so no evidence file was modified.
- No git-mutating commands were run.

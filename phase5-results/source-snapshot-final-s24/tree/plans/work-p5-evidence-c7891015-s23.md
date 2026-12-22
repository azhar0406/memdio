# P5-EVIDENCE-C7891015 — evidence header rebuild report

Date: 2026-12-16 UTC. Task: rebuild the four evidence files so each begins with exact command line, tool version, host OS, and UTC timestamp per `plans/phase5-ci-evidence-plan.md` section 0, re-running the verbatim commands from `plans/phase5-exit-criteria.md` criteria 9, 10, 11, 15.

## Results

| Criterion | File | Command | Exit | Result |
|---|---|---|---|---|
| 9 | `phase5-results/c9-no-tolerance-grep.txt` | `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` | 0 | PASS, empty match set |
| 10 | `phase5-results/c10-no-pymc-grep.txt` | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | 0 | PASS, empty match set |
| 11 | `phase5-results/c11-no-conditional-ecc-grep.txt` | `! grep -n 'except ImportError' memdio/core/encoder.py` | 0 | PASS, empty match set |
| 15 | `phase5-results/c15-parity-doc-set-equality.txt` | Python set-equality check (PARITY.md listed vs `tests/test_*parity*.py`) + `grep -niE 'approximate[[:space:]]+parity' PARITY.md` | 0 / 1 (no-match) | PASS, missing=[] extra=[], no forbidden wording |

- Criterion 9 scope respected: verbatim file set only; `tests/test_rust_dsp_cross_language.py` was NOT grepped, per amended supervisor decision in `decisions.md` (2026-12-13).
- Every rebuilt evidence file begins with: exact command line, tool version (grep 3.8 / bash 5.2.15 / Python 3.11.2 as applicable), host OS (Debian GNU/Linux 12 bookworm, Linux 7.0.0-38-generic x86_64), and UTC timestamp.
- Files touched: only the four evidence files above plus this report. No tracked source files modified.

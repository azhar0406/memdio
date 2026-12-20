# P5-C7-TAIL-LINES-AI-S26 — last 5 lines + line count of c7-optout-leg-s24.txt

**Task:** Record the last 5 lines verbatim and the line count of `phase5-results/c7-optout-leg-s24.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C7 command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity

| Field | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| **Line count (`wc -l`)** | **16** |
| **Byte size (`wc -c`)** | **1,256 B** |
| SHA-256 (16-prefix) | `7cf065056d829720` |
| Full SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Git | tracked, clean |
| Final byte (trailing newline?) | yes — file ends with `\n` |
| File tail (last 2 lines) | `---` (L15) / `Exit Code: 0` (L16) |

## 2. Last 5 lines verbatim (byte-exact, `cat -A`)

| Line | Content |
|---:|---|
| L12 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (trailing `$`) |
| L13 | `................                                                         [100%]` |
| L14 | `16 passed in 14.72s` |
| L15 | `---` |
| L16 | `Exit Code: 0` |

### Notes on the tail

- **L12** — a pytest deprecation warning line about
  `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` (an instrumentation note emitted during the `16 passed` summary;
  unrelated to the parity outcome, informational only).
- **L13** — the progress bar with **16 dots** (16 tests collected/passed) and `[100%]` (converged at
  100 % of the suite).
- **L14** — the pytest summary line: **`16 passed in 14.72s`** — 16/16 pass, no `failed` or `skipped`
  tokens, wall-time 14.72 s.
- **L15** — the separator `---`.
- **L16** — the footer **`Exit Code: 0`** — the criterion-7 "proof exits 0" verdict.

The 16 passed = the 12 functions in `tests/test_codec_parity_matrix.py` (C4 matrix) plus the 4
functions in `tests/test_codec_determinism.py` (C5 determinism), matching the C7 criterion-7 opt-out
command (`MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py
tests/test_codec_determinism.py`, record in this file's L4 per the earlier C7 tasks).

## 3. Line count cross-checks

- `wc -l` → 16
- `tail -c 1` → final byte is `\n` (newline-terminated; `wc -l` counts 16 newlines = 16 physical lines)
- The earlier `C7-EVIDENCE-HEADER-B-S26` task recorded 16 lines / 1,256 B / sha `7cf06505…` — **matches
  live** (no change since then).

## 4. Conclusion

`phase5-results/c7-optout-leg-s24.txt` is **16 lines / 1,256 B**, tracked, clean, SHA-256
`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` (the same value confirmed in the
C7 header-B task and the C7 snapshot-copy / manifest-diff tasks this session). The **last 5 lines**
are L12 (a `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` deprecation warning), L13 (16 dots + `[100%]`), L14
(`16 passed in 14.72s`), L15 (`---`), L16 (`Exit Code: 0`), matching the evidence footer for
criterion-7 (16/16 opt-out pass at 14.72 s, exit 0). **0 discrepancies; command not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C7 command was not re-executed.*
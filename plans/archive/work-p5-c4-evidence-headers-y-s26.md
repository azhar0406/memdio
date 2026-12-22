# P5-C4-EVIDENCE-HEADERS-Y-S26 — first 5 lines of both C4 evidence files + commands

**Task:** Quote the first 5 lines of both C4 evidence files verbatim and record their commands.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The files were read
statically; the C4 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | USE_RUST=0 | USE_RUST=1 |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…/USE_RUST1.txt` |
| Lines (`wc -l`) | 34 | 34 |
| Bytes (`wc -c`) | 2,818 | 2,817 |
| SHA-256 (16-prefix) | `8787971e98844e41` | `8d94c63ba0a6a146` |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |
| Git | tracked, clean | tracked, clean |

## 2. First 5 lines — USE_RUST=0, verbatim (byte-exact)

| Line | Content |
|---:|---|
| 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` |
| 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| 3 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| 4 | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |

## 3. First 5 lines — USE_RUST=1, verbatim (byte-exact)

| Line | Content |
|---:|---|
| 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)` |
| 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| 3 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| 4 | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |

The two files' first 5 lines are **identical except** for the `USE_RUST=0` / `USE_RUST=1` marker on
L1 and the self-referencing filename on L2 (each points to its own evidence file). Both cite
criterion 4 of `plans/phase5-exit-criteria.md` (L3–L4) and record the same UTC capture
`2026-12-17T04:35:06Z` (L5).

## 4. Recorded commands (L7–L8, byte-exact)

| File | L7 (label) | L8 (command) |
|---|---|---|
| USE_RUST=0 | `# Exact command (env-assignment prefix included, verbatim as run):` | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| USE_RUST=1 | `# Exact command (env-assignment prefix included, verbatim as run):` | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |

(The USE_RUST=1 command is `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_codec_parity_matrix.py`; the only difference between the two commands is the
`USE_RUST=0` vs `USE_RUST=1` env value — the two legs of the C4 codec-matrix matrix.)

## 5. Conclusion

Both C4 evidence files (`USE_RUST0` 2,818 B / 34 L / sha `8787971e…`; `USE_RUST1` 2,817 B / 34 L /
sha `8d94c63b…`) have their first 5 lines quoted byte-exact above. The headers are structurally
identical (criterion-4 reference, UTC `2026-12-17T04:35:06Z`), differing only in the
`USE_RUST={0,1}` marker and the self-referencing filename. The recorded commands (L7–L8) are the
criterion-4 codec-matrix proof run with `MEMDIO_USE_RUST={0,1} MEMDIO_PARITY_REQUIRE=1` over
`tests/test_codec_parity_matrix.py`. **0 defects; the command was not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C4 command was not re-executed.*
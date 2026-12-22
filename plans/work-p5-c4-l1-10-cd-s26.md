# P5-C4-L1-10-CD-S26 — L1-10 of both C4 evidence files

**Task:** quote lines 1-10 verbatim of both C4 evidence files.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Path | Size / lines | SHA-256 |
|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B / 34 lines | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B / 34 lines | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

## `USE_RUST0.txt` L1-10 (verbatim)

```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
# Working directory: /home/node/work/memdio
# Exact command (env-assignment prefix included, verbatim as run):
#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
# pytest: pytest 9.2.0
```

## `USE_RUST1.txt` L1-10 (verbatim)

```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
# Working directory: /home/node/work/memdio
# Exact command (env-assignment prefix included, verbatim as run):
#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
# pytest: pytest 9.2.0
```

No line is empty. The two ranges differ only on L1 (`USE_RUST=0` vs `USE_RUST=1`), L2 (the evidence-file name) and L9 (`MEMDIO_USE_RUST=0` vs `MEMDIO_USE_RUST=1`). L1, L4 and L5 contain em dashes (`—`). All lines end with a single LF.

## Result

Both L1-10 ranges quoted above: the criterion-4 header, criterion text, UTC record time, working directory, exact command, interpreter and pytest version. Both files: 34 lines; 2,818 B / 2,817 B; SHA-256 `8787971e…748b` / `8d94c63b…f246`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-10-cd-s26.md` | created (this report) |

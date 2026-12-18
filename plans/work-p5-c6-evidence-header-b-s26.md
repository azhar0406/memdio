# P5-C6 Evidence Header B (s26)

**Task:** Verify header command/tool/host/UTC and exit line in `phase5-results/c6-loader-pipeline-parity-s24.txt` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T14:55:05Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity

`phase5-results/c6-loader-pipeline-parity-s24.txt` — 1,895 B, 24 lines, SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, tracked and unmodified.

## 2. Header fields (all in L4–L13, before the body at L15)

| Field | Line | Live value | Corroboration |
|---|---:|---|---|
| Command | L4 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` | matches the criterion-6 proof form (`plans/phase5-exit-criteria.md:10`) |
| Working directory | L5 | `/home/node/work/memdio` | — |
| UTC start / end | L6–7 | 2026-12-17T07:14:38Z / 07:14:50Z | — |
| HEAD | L8 | `64fae9be…1062e` | evidence commit of record |
| Snapshot manifest | L9 | `dbaf5a1d…5cd91` | = SHA-256 of `phase5-results/source-snapshot-s24/manifest.json` (live-verified) |
| Python | L10 | Python 3.11.2 | live `.venv/bin/python --version` = 3.11.2 |
| Pytest | L11 | pytest 9.2.0 | live `pytest --version` = 9.2.0 |
| Host OS | L12 | Debian GNU/Linux 12 (bookworm) | documented repo host |
| Host/uname | L13 | Linux a7yr9xquq7 7.0.0-38-generic … x86_64 | same kernel string as sibling evidence |

All four required fields (command, tool, host, UTC) are present and lead the file; snapshot identity is additionally recorded (the six-field style).

## 3. Body and exit line

- Body: FULL TEST OUTPUT L15–21 — 12 dots, `12 passed in 11.59s` (L20).
- Exit: **L23 `Exit code: 0`**; L24 `Skip/failure check: 0 skipped, 0 failed`.
- Corroboration: `tests/test_loader_pipeline_parity.py` has 12 `def test_` and collects 12 (read-only collect-only).

## 4. Verdict

Confirmed: command, tool versions, host and UTC all present at L4–L13 with the snapshot manifest pin, and the exit line L23 is `Exit code: 0` with 0 skipped/0 failed and 12 passed. No defect.

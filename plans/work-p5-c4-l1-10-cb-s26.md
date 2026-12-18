# P5-C4-L1-10-CB-S26 — Lines 1–10 (verbatim) of both C4 codec-matrix evidence files

**Task:** Quote lines 1–10 verbatim of **both** C4 evidence files:
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both files are 34-line codec-matrix evidence records. `USE_RUST0` is **10 lines / 2,818 bytes**
(SHA-256 `8787971e…748b`, HEAD blob `46270b04…`); `USE_RUST1` is **34 lines / 2,817 bytes**
(SHA-256 `8d94c63b…f246`, HEAD blob `0b56d602…`). Both are tracked and clean (0 changes each).

Lines 1–10 (10 lines) are the **header block** of each file: the title line (line 1, naming the
file, the `USE_RUST` mode, and the two em-dash separators), the evidence-file path (line 2), the
criterion quote from `plans/phase5-exit-criteria.md` criterion 4 (lines 3–4), the recorded UTC
timestamp (line 5), the working directory (line 6), the exact-command preamble (line 7), the exact
command line with its `MEMDIO_USE_RUST=…` env-assignment prefix (line 8), the interpreter line
(line 9), and the pytest version line (line 10).

The two windows are **near-identical** — they differ only in the `USE_RUST` token, which appears on
three lines: the title (line 1), the evidence-file path (line 2), and the command prefix
(line 8). Everywhere else (lines 3–7, 9–10) the two windows are byte-identical. The window is
**not pure ASCII**: each line-1 and line-4 carries em dashes (—, U+2014) — two on line 1 and one on
line 4 — for a total of **three** em dashes per file in this window.

## File identity

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Size (bytes) | 2,818 | 2,817 |
| Lines (`wc -l`) | 34 | 34 |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | yes / 0 changes | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | USE_RUST0 | USE_RUST1 |
|---|---|---|---|
| Lines | `wc -l …USE_RUST0.txt` | 34 | — |
| Lines | `wc -l …USE_RUST1.txt` | — | 34 |
| Bytes | `wc -c …USE_RUST0.txt` | 2,818 | — |
| Bytes | `wc -c …USE_RUST1.txt` | — | 2,817 |
| SHA-256 | `sha256sum …USE_RUST0.txt` | `8787971e…748b` | — |
| SHA-256 | `sha256sum …USE_RUST1.txt` | — | `8d94c63b…f246` |

## Lines 1–10 — `…USE_RUST0.txt` (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` |
| 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| 3 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| 4 | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| 6 | `# Working directory: /home/node/work/memdio` |
| 7 | `# Exact command (env-assignment prefix included, verbatim as run):` |
| 8 | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| 9 | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| 10 | `# pytest: pytest 9.2.0` |

Raw verbatim (no prefix) — USE_RUST0:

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

## Lines 1–10 — `…USE_RUST1.txt` (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)` |
| 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| 3 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| 4 | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| 6 | `# Working directory: /home/node/work/memdio` |
| 7 | `# Exact command (env-assignment prefix included, verbatim as run):` |
| 8 | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| 9 | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| 10 | `# pytest: pytest 9.2.0` |

Raw verbatim (no prefix) — USE_RUST1:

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

## Notes on the window

- **Line 1** — title: `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence
  (USE_RUST=N)`. Two em dashes (U+2014) appear: after `criterion 4` and after `(norm pin + MC3M)`.
- **Line 2** — evidence-file path; the `USE_RUST0`/`USE_RUST1` suffix differs between the two files.
- **Lines 3–4** — the criterion quote from `plans/phase5-exit-criteria.md` criterion 4,
  `"Codec matrix, including exact signal normalization and MC3M framing, passes."` with a trailing
  em dash (U+2014) before `Local-only`. Line 4 therefore carries **one** em dash.
- **Line 5** — recorded UTC timestamp: `2026-12-17T04:35:06Z` (runs minutes earlier, same UTC window).
- **Line 6** — working directory: `/home/node/work/memdio`.
- **Line 7** — preamble for the exact command (env-assignment prefix included, verbatim as run).
- **Line 8** — the exact command. It begins with the env-assignment prefix
  `MEMDIO_USE_RUST=N MEMDIO_PARITY_REQUIRE=1` followed by
  `.venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`. The `N` is `0` for
  USE_RUST0 and `1` for USE_RUST1.
- **Line 9** — interpreter: `Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)`.
- **Line 10** — pytest version: `pytest 9.2.0`.
- Every line in the window begins with `# ` and has no trailing whitespace (confirmed via `cat -A`).
- The only lines that differ between the two files are 1, 2, and 8 (the `USE_RUST` token); all other
  lines (3–7, 9–10) are byte-identical.

## Non-ASCII inventory (window L1–10)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 1 (×2), 4 (×1) — three per file |

Under `cat -A` each em dash renders as the UTF-8 byte sequence `M-bM-^@M-^T` (E2 80 94).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–10 of both C4 codec-matrix evidence files are quoted verbatim above. The header block names
the file and `USE_RUST` mode, cites `plans/phase5-exit-criteria.md` criterion 4, records the UTC
timestamp (`2026-12-17T04:35:06Z`), working directory, exact command with its `MEMDIO_USE_RUST=N`
env-assignment prefix, interpreter (Python 3.11.2), and pytest version (9.2.0). The two windows differ
only in the `USE_RUST` token (lines 1, 2, 8). The only non-ASCII characters are three em dashes
(U+2014) per file — two on line 1 and one on line 4.

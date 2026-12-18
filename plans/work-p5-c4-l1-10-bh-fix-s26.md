# WORK (REVISED) — L1–10 verbatim of both C4 codec-matrix evidence files (s26-BH-fix)

**Task (fix round):** Revise `plans/work-p5-c4-l1-10-bh-s26.md` per the two required changes
in `plans/review-work-p5-c4-l1-10-bh-s26.md` (verdict `CHANGES_REQUESTED`).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `wc`,
`sha256sum`, `git status/ls-files/rev-parse`, and in-memory Python (line splits, UTF-8 byte
and code-point counts). No source, test, evidence, plan, decision or review file was edited;
no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-18T04:41Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline
tracked changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## Changes made (vs. BH)

| # | Change | Where in BH | What was wrong |
|---|---|---|---|
| 1 | L1–L10 comparison now lists **three** differing lines: **L1, L2, L8** (was: L1 and L2 only, "L3–L10 byte-identical") | § "L1–10 content bytes" paragraph | L8 differs: `MEMDIO_USE_RUST=0` vs `MEMDIO_USE_RUST=1`; the claim "L3–L10 byte-identical" was false |
| 2 | Non-ASCII location statement now lists **all six whole-file em-dash locations**: L1 (two), L4, L11, L13, L25 (was: L1/L4 only in the identity-table parenthetical) | § identity table parenthetical | The parenthetical implied only L1/L4 carry non-ASCII bytes in the window; the other four are outside L1–L10 and were unlisted |

## Source identity (live, re-verified)

| Property | RUST0 file | RUST1 file |
|---|---|---|
| Size | 2,818 B | 2,817 B |
| Lines | 34 LF-terminated | 34 LF-terminated |
| SHA-256 | `8787971e…b748b` | `8d94c63b…5f246` |
| Git blob | `46270b04…` | `0b56d602…` |
| Tracked / clean | yes / yes | yes / yes |
| em dashes (whole file) | 6 on L1(2), L4, L11, L13, L25 → 18 non-ASCII bytes | same positions (L11/L13/L25 are identical in both files) |

## Per-line L1–L10 lengths (both files, identical)

L1 88 · L2 81 · L3 86 · L4 81 · L5 87 · L6 43 · L7 66 · L8 109 · L9 70 · L10 22 — **sum 733 B** per file.

## L1–L10 diff (corrected)

The two files' quoted L1–10 windows differ on **exactly three lines**:

- **L1** — `(USE_RUST=0)` vs `(USE_RUST=1)` (file-name suffix in the title)
- **L2** — `…USE_RUST0.txt` vs `…USE_RUST1.txt` (evidence-file name)
- **L8** — `MEMDIO_USE_RUST=0` vs `MEMDIO_USE_RUST=1` (the command's env var)

Lines **L3, L4, L5, L6, L7, L9, L10** are byte-identical between the two files.

Whole-file diff (1–34) adds **L21**: `12 passed in 14.66s` (RUST0) vs `12 passed in 9.34s`
(RUST1) — a 1-byte content difference from the run-timing string, not a structural difference.

## Non-ASCII (corrected)

Each whole file carries **18 non-ASCII bytes** from **six U+2014 em dashes**:

| Line | RUST0 | RUST1 | Bytes |
|---|---|---|---|
| L1  | yes (2) | yes (2) | 6 |
| L4  | yes (1) | yes (1) | 3 |
| L11 | yes (1) | yes (1) | 3 |
| L13 | yes (1) | yes (1) | 3 |
| L25 | yes (1) | yes (1) | 3 |
| **Total** | **6 em dashes / 18 B** | **6 em dashes / 18 B** | **18** |

Within the quoted L1–L10 window, only **L1 (2 em dashes, 6 B) and L4 (1 em dash, 3 B)** carry
non-ASCII bytes; L11, L13 and L25 are outside the window.

## Verbatim block — RUST0, L1–L10

```text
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

## Verbatim block — RUST1, L1–L10

```text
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

Both blocks were re-verified against the live source immediately before this fix report was
written: every line matches byte-for-byte (programmatic ordered comparison against
`open(path,'rb').read().decode('utf-8').split('\n')[:10]`, 10/10 per file).

## Statement of scope

This file revises `work-p5-c4-l1-10-bh-s26.md` only. The original BH file is left untouched on
disk; the review's § Verified section (identity, per-line lengths, 733-B subtotal, blob IDs,
tracked-clean status) was independently re-confirmed live as part of this revision.

*Read-only. No source, test, evidence, plan, decision or review file was edited; no Git mutation; no benchmark; no network.*

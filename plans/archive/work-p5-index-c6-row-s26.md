# P5 INDEX C6 Row vs Live Evidence (s26)

**Task:** Compare the `INDEX.md` row for criterion 6 against the live C6 evidence identity and report mismatches with citations, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:44:15Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. INDEX row (as written)

`phase5-results/INDEX.md:16`:

> `| 6 | Loader contract | c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt (16) | PENDING | |`

Related lines: `:50` lists c6 among "Entirely missing", `:55` and `:79` say c6 is "PENDING rerun after source fixes".

## 2. Live C6 evidence identity

| Fact | Value |
|---|---|
| Files matching `phase5-results/c6-*` | **exactly one**: `c6-loader-pipeline-parity-s24.txt` |
| Size / lines | 1,895 B / 24 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git | tracked, unmodified |
| Snapshot pin | YES in `source-snapshot-final-s24/manifest.json` (size/hash identical, `origin: untracked` at capture) |
| Recorded run | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`, 07:14:38–50Z, HEAD `64fae9b`, Python 3.11.2, pytest 9.2.0, Debian 12; **12 passed in 11.59s**, exit 0, 0 skipped, 0 failed |

This is the local-only proof form of `plans/phase5-exit-criteria.md:10` (criterion 6, exits 0).

## 3. Mismatches

| # | INDEX says | Live | Type |
|---|---|---|---|
| M1 | Evidence filename is `c6-loader-contract-USE_RUST{0,1}-py3{11..14}-{ubuntu,macos}.txt` (16 CI-matrix variants) | the only C6 file is `c6-loader-pipeline-parity-s24.txt` (one local file) | **name mismatch** — the row names the planned CI matrix naming, not the existing evidence |
| M2 | Status **PENDING** (and "entirely missing", "PENDING rerun") | a tracked, snapshot-pinned evidence file exists recording 12 passed / exit 0 | **status mismatch** — the criterion's local proof exists; only the CI matrix is genuinely pending |
| M3 | Row is empty in the notes column | a 1,895 B / 24-line local evidence exists with full header | **omission** |

## 4. Matches

The 16-variant CI matrix named by the row indeed does not exist (`c6-loader-contract-…` files: none), so the matrix portion of "PENDING" is accurate. The INDEX does not misstate any identity of the existing file; it simply does not mention it.

## 5. Verdict

**Mismatch confirmed.** The INDEX row for criterion 6 (and its "missing"/"PENDING" summaries) describes only the planned 16-variant CI matrix and marks C6 PENDING, while the live local evidence `phase5-results/c6-loader-pipeline-parity-s24.txt` (1,895 B, sha256 `f157e654…c08c0`, tracked, pinned, 12 passed, exit 0) exists and is not cited anywhere in the INDEX. The local-only criterion is satisfied by execution; the row is stale relative to it (the CI matrix part remains correct).

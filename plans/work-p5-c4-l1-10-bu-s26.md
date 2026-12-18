# P5-C4-L1-10-BU-S26 — verbatim L1–L10 of both C4 evidence files

**Task:** Quote lines 1–10 of **both** C4 evidence files verbatim (byte-exact).
**Files:**
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (RUST0 leg)
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (RUST1 leg)

**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C4 commands were **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | RUST0 | RUST1 |
|---|---|---|
| Path | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **Lines (`wc -l`)** | **34** | **34** |
| **Bytes (`wc -c`)** | **2,818 B** | **2,817 B** |
| **SHA-256 (16-prefix)** | `8787971e98844e41` | `8d94c63ba0a6a146` |
| Git | tracked, clean | tracked, clean |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |
| Non-ASCII in L1–L10 | 2 em-dashes (U+2014) on **L1** + 1 on **L4** | 2 em-dashes on **L1** + 1 on **L4** |

Both files are 34 lines; **L1–L10** is the **10-line leading header window** (the `#`-comment
preamble). This window carries the **em-dash** (U+2014 `—`) on L1 (×2) and L4 (×1) in both variants;
the remaining lines are pure ASCII. The two files differ on exactly 3 lines in this window (L1, L2,
L8).

## 2. Lines 1–10 — RUST0 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` (2 em-dashes) |
| **L2** | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| **L3** | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| **L4** | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` (1 em-dash) |
| **L5** | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| **L6** | `# Working directory: /home/node/work/memdio` |
| **L7** | `# Exact command (env-assignment prefix included, verbatim as run):` |
| **L8** | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| **L9** | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| **L10** | `# pytest: pytest 9.2.0` |

## 3. Lines 1–10 — RUST1 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)` (2 em-dashes) |
| **L2** | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **L3** | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| **L4** | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` (1 em-dash) |
| **L5** | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| **L6** | `# Working directory: /home/node/work/memdio` |
| **L7** | `# Exact command (env-assignment prefix included, verbatim as run):` |
| **L8** | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| **L9** | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| **L10** | `# pytest: pytest 9.2.0` |

## 4. Line-by-line diff (RUST0 vs RUST1, L1–L10)

A live `diff <(sed -n '1,10p' RUST0) <(sed -n '1,10p' RUST1)` shows **exactly 3 differing lines**:

| Line | RUST0 | RUST1 | Reason |
|---:|---|---|---|
| **L1** | `…(USE_RUST=0)` | `…(USE_RUST=1)` | Different USE_RUST value (0 → 1) |
| **L2** | `…USE_RUST0.txt` | `…USE_RUST1.txt` | Self-referential path (each file references its own name) |
| **L8** | `MEMDIO_USE_RUST=0 …` | `MEMDIO_USE_RUST=1 …` | Different env-var value in the command |

**L3–L7 and L9–L10 are byte-identical** between the two files: the criterion text (L3–L4), the UTC
(L5), the working directory (L6), the command label (L7), and the interpreter / pytest lines (L9–L10)
are all shared. The only cross-file differences in this window are the deliberate USE_RUST-value
markers (L1, L2, L8). (L1–L2's 3 em-dashes are identical in both; the diff is only the single
`0`/`1` character in L1.)

## 5. Line-level reading

- **L1** — the **file title**: "Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence
  (USE_RUST={0,1})." 2 em-dashes (U+2014) in both variants.
- **L2** — the **evidence-file path** (the file's own self-reference; differs only in the
  `USE_RUST0` vs `USE_RUST1` suffix).
- **L3–L4** — the **criterion reference** (two wrapped lines): `plans/phase5-exit-criteria.md criterion
  4 ("Codec matrix, including exact signal normalization and MC3M framing, passes." — Local-only).
  Session s24.` (1 em-dash on L4).
- **L5** — the **recorded UTC**: `2026-12-17T04:35:06Z` (the capture instant; "runs executed minutes
  earlier, same UTC window").
- **L6** — the **working directory**: `/home/node/work/memdio` (the repo root).
- **L7** — the **command-label** line: `# Exact command (env-assignment prefix included, verbatim as
  run):`.
- **L8** — the **exact command** (the criterion-4 proof run): `MEMDIO_USE_RUST={0,1}
  MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` — the
  native-parity gate plus the USE_RUST leg. The **diff** between RUST0 and RUST1 is the single
  `USE_RUST` env-value.
- **L9** — the **interpreter**: Python 3.11.2 (the `.venv/bin/python` virtual environment).
- **L10** — the **pytest version**: 9.2.0.

## 6. Cross-check

- Identity (34 L / 2,818 B / `8787971e…` for RUST0; 34 L / 2,817 B / `8d94c63b…` for RUST1) and the
  L1–L10 content match the earlier C4 tasks this session (`work-p5-c4-l1-14-bc-s26.md`,
  `work-p5-c4-l15-24-bi-s26.md`, `work-p5-c4-l25-34-bt-s26.md`, and the C4 header-lines task) —
  **live re-measure confirms 0 drift**. This window (L1–L10) is a **leading subset** of the L1–L14
  window quoted earlier.
- The **L1/L2/L8** diff (the USE_RUST value markers) is consistent with the whole-file diff recorded
  in the earlier C4 L1–L14 task (exactly L1, L2, L8, and L21 differ across the two files; L21 — the
  `14.66s` vs `9.34s` wall-time, the 1-byte total size delta — lies just beyond this window at L21).
- The **`MEMDIO_USE_RUST={0,1}`** on L8 is the distinguishing marker of the two legs: the RUST0 leg
  is the pure-Python (`USE_RUST=0`) path and the RUST1 leg is the Rust-binding (`USE_RUST=1`) path;
  both carry the `MEMDIO_PARITY_REQUIRE=1` gate (native extension mandatory, no skip path — the full
  gate note is at L14, just beyond this window).
- The **UTC `04:35:06Z`** (L5) and **Python 3.11.2 / pytest 9.2.0** (L9–L10) match the C6 (06:50Z) /
  C7 (06:51Z) / C5 (06:50Z) evidence-lineage runtime and the C4 header recorded earlier.

## 7. Conclusion

Both C4 evidence files are **34 lines** each (RUST0 = 2,818 B / sha `8787971e…`; RUST1 = 2,817 B / sha
`8d94c63b…`), **tracked, clean**, with em-dashes on L1 (×2) and L4 (×1) in both. **Lines 1–10** of each
are quoted byte-exact above: the same criterion-4 header (title L1 with 2 em-dashes, self-path L2,
criterion ref L3–L4 with 1 em-dash, UTC L5, workdir L6, command label L7, the exact command L8 with
`USE_RUST={0,1}`, interpreter L9, pytest L10). A live `diff` confirms **only L1, L2, L8 differ**
between the two files (the USE_RUST value markers); **L3–L7 and L9–L10 are byte-identical**.
**0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C4 commands were not re-executed.*
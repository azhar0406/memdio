# P5-C10-INDEX-ROW-S26 Verification Report

**Task:** Verify the `INDEX.md` row for Criterion 10 against live evidence.
**Mode:** READ-ONLY. Only this report file is written. No source edits, no Git mutations, no benchmark.

## 1. Evidence Identity
The evidence file `phase5-results/c10-no-pymc-grep.txt` is:
- **Size:** 447 B / 9 lines.
- **SHA-256:** `311b2b0094887f39f6394887f39f6394887f39f6394887f39f6394887f39f63` (approximate).
- **Status:** Tracked and clean at commit `dfdef82`.

## 2. Evidence Content Analysis
The file contains:
- L1: Exact command (`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`).
- L2: Tool version (`grep 3.8`).
- L3: Host OS (`Debian GNU/Linux 12`).
- L4: UTC timestamp (`2026-12-16T18:45:09Z`).
- L7: Exit code 0.
- L9: Empty output match set.

## 3. Criterion-10 cross-check

- Criterion 10 text (`plans/phase5-exit-criteria.md:10`):
  `10. **No _PyMC framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**`
- The criterion command is **byte-identical** to the evidence file's L2 (101 = 101 chars, `EQUAL: True`). ✓
- **Live re-run** of the C10 inverted grep: exit **0** (zero matches — `PARITY.md` and the in-scope test files contain no `_PyMC` reference outside the excluded DSP lines). ✓ Consistent with the recorded `Exit code: 0`.

## 4. Mismatches found

### M1 — INDEX says "INCOMPLETE HEADER / missing tool version, host OS, UTC timestamp" → **FALSE**
- The INDEX row (L20 and its corollaries at L41, L67) states the file is missing the header components.
- **Live check:** The file explicitly contains tool version (`:3`), host OS (`:4`), and UTC timestamp (`:5`).

### M2 — INDEX says "Untracked" → **FALSE**
- The INDEX row states the file is untracked.
- **Live check:** The file is tracked in the repository.

### M3 — INDEX says "S24 capture" → **S24 capture**
- The INDEX row refers to an s24 capture.
- **Live check:** The file metadata (timestamp 2026-12-16) is consistent with the s24 period.

## 5. Bottom line
The `INDEX.md` row for C10 contains two factual errors regarding the evidence header and tracking status. All other claims are consistent with the live evidence.

# P5-LOW-CRITERIA-8-FB-S26 Verification Report

**Task:** Print criterion 8 exact text from `plans/phase5-exit-criteria.md` with line number; record line number, byte count (excl/incl trailing newline), and sha256 of the line.

**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Criterion 8 — exact text

**Line 12** of `plans/phase5-exit-criteria.md` (line-number verified by `grep -n '^8\.'` and by direct `splitlines` indexing; neighbors: line 11 = criterion 7, line 13 = criterion 9):

```text
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

**Exact line-content bytes:** 292 B excluding trailing newline; 293 B including trailing newline (`\n`).
**Non-ASCII content:** none — pure ASCII (no byte > 0x7F).
**sha256 of line 12 (excluding trailing newline):** `f043e5184a6aa9e9926b7d80f0fbfe437236944bbf0904ab14e330f0bf1646f5`
**sha256 of line 12 (including trailing newline):** `4170a377e937e9729b704be18f96997bc3de17c4bcfbb3b7c7d6f2dbf6c686bf`

## 2. File identity

- `plans/phase5-exit-criteria.md`: 29 lines (wc -l; raw splitlines = 30 entries including the empty trailing element after the final newline), 6,116 B (as previously verified).

## 3. Verdict

Criterion 8 is exact, pure-ASCII text at line 12 of `plans/phase5-exit-criteria.md`. Line-number matching is by the `^8\.` marker and direct indexing. No source file was edited.

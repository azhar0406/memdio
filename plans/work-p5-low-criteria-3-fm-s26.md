# P5-LOW-CRITERIA-3-FM-S26 Verification Report

**Task:** Print criterion 3 exact text from `plans/phase5-exit-criteria.md` with line number; record line number, byte count (excl/incl trailing newline), and sha256 of the line.

**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Criterion 3 — exact text

**Line 7** of `plans/phase5-exit-criteria.md` (line-number verified by `grep -n '^3\.'` and by direct `splitlines` indexing; neighbors: line 6 = criterion 2, line 8 = criterion 4):

```text
3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**
```

**Exact line-content bytes:** 171 B excluding trailing newline; 172 B including trailing newline (`\n`).
**Non-ASCII content:** none — pure ASCII (no byte > 0x7F).
**sha256 of line 7 (excluding trailing newline):** `380cef9f5e6465af611acce3b351831873fb3706b0592a8e7127592941c6453f`
**sha256 of line 7 (including trailing newline):** `a2fe44f1cf06aa8e025aad039faba9daa4478ff929b4c3461d38679654b0f154`

## 2. File identity

- `plans/phase5-exit-criteria.md`: 29 lines (wc -l; raw splitlines = 30 entries including the empty trailing element after the final newline), 6,116 B (as previously verified).

## 3. Verdict

Criterion 3 is exact, pure-ASCII text at line 7 of `plans/phase5-exit-criteria.md`. Line-number matching is by the `^3\.` marker and direct indexing. No source file was edited.

# P5-LOW-CRITERIA-11-BF-S26 — Criterion 11 exact text

**Task:** Print criterion 11 exact text from `plans/phase5-exit-criteria.md` with line number.
**Read-only task:** no source edits, no git mutations, no benchmarks.

## Verdict

Criterion 11 (`11. **No conditional ECC wire-format path remains.**`) is on **line 15** of `plans/phase5-exit-criteria.md`.
Exact line content (165 bytes), pure ASCII, no leading or trailing spaces:

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

- **Line number:** 15 (line 14 is criterion 10, line 16 is criterion 12 — verified directly, not via grep line identity alone).
- **Line content, excluding trailing newline:** 165 bytes.
- **Line content, including trailing newline:** 166 bytes.
- **Non-ASCII bytes:** none (verified with `LC_ALL=C grep -P '[^\x00-\x7F]'` on line 15 and the whole file; the file's non-ASCII lines are 13, 17, 18, 19 and 24, none of which is line 15).
- **Trailing newline:** present (single `\n`; last byte of the line is `\n` per `od -c`).

## File identity

- **Path:** `plans/phase5-exit-criteria.md`
- **Size:** 6,116 bytes
- **Lines:** 29
- **sha256:** `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- **Tracked:** yes (`git ls-files plans/phase5-exit-criteria.md` lists it)
- **HEAD:** `e1b9066` (`wip(s24): final worker outputs and status before close`)

## Method

1. Read `plans/phase5-exit-criteria.md` (29 lines, 6,116 B, sha256 above).
2. Confirmed criterion 11 identity by printing line 15 directly (`sed -n '15p'`) and by checking the neighboring lines: line 14 is criterion 10, line 16 is criterion 12.
3. Byte-counted the line: `sed -n '15p' | wc -c` = 166 (with trailing newline); `sed -n '15p' | wc -L` = 165 (content length); `od -c` shows the line ends with `\n`.
4. Non-ASCII check: `LC_ALL=C grep -P '[^\x00-\x7F]' plans/phase5-exit-criteria.md` lists lines 13, 17, 18, 19 and 24 only — line 15 is pure ASCII.

Note: the grep pattern `^11\. \*\*` first surfaced line 15; the line was then printed directly to confirm it is criterion 11, not a different line that matched the pattern.

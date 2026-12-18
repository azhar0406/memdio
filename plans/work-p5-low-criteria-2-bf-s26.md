# P5-LOW-CRITERIA-2-BF-S26 — Criterion 2 exact text

**Task:** Print criterion 2 exact text from `plans/phase5-exit-criteria.md` with line number.
**Read-only task:** no source edits, no git mutations, no benchmarks.

## Verdict

Criterion 2 (`2. **Rust byte parity passes.**`) is on **line 6** of `plans/phase5-exit-criteria.md`.
Exact line content (122 bytes), pure ASCII, no leading or trailing spaces:

```
2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**
```

- **Line number:** 6 (line 5 is criterion 1, line 7 is criterion 3 — verified directly, not via grep line identity alone).
- **Line content, excluding trailing newline:** 122 bytes.
- **Line content, including trailing newline:** 123 bytes.
- **Non-ASCII bytes:** none (verified with `LC_ALL=C grep -nP '[^\x00-\x7F]'`; the file's non-ASCII lines are 13, 17, 18, 19 and 24, none of which is line 6).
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
2. Confirmed criterion 2 identity by printing line 6 directly (`sed -n '6p'`) and by checking the neighboring lines: line 5 is criterion 1, line 7 is criterion 3.
3. Byte-counted the line: `sed -n '6p' | wc -c` = 123 (with trailing newline); `wc -L` = 122 (content length); `od -c` shows the line ends with `\n`.
4. Non-ASCII check: `LC_ALL=C grep -nP '[^\x00-\x7F]' plans/phase5-exit-criteria.md` lists lines 13, 17, 18, 19 and 24 only — line 6 is pure ASCII.

Note: the grep pattern `2\. \*\*` first surfaced the line via the `6:` prefix; the line was then printed directly to confirm it is criterion 2, not a different line that matched the pattern (criteria 6/7/8 and the numbered criteria are the only `N. **`-shaped lines).

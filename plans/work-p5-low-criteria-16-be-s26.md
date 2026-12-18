# P5-LOW-CRITERIA-16-BE-S26 — Criterion 16 exact text

**Task:** Print criterion 16 exact text from `plans/phase5-exit-criteria.md` with line number.
**Read-only task:** no source edits, no git mutations, no benchmarks.

## Verdict

Criterion 16 (`16. **No divergent shipped path or unapproved exception remains.**`) is on **line 20** of `plans/phase5-exit-criteria.md`.
Exact line content (237 bytes), pure ASCII, no leading or trailing spaces:

```
16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

- **Line number:** 20 (line 19 is criterion 15, line 21 is a blank line followed by `## May be deferred` — verified directly, not via grep line identity alone).
- **Line content, excluding trailing newline:** 237 bytes.
- **Line content, including trailing newline:** 238 bytes.
- **Non-ASCII bytes:** none (verified with `LC_ALL=C grep -P '[^\x00-\x7F]'` on line 20 and the whole file; the file's non-ASCII lines are 13, 17, 18, 19 and 24, none of which is line 20).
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
2. Confirmed criterion 16 identity by printing line 20 directly (`sed -n '20p'`) and by checking the neighboring lines: line 19 is criterion 15, line 21 is blank.
3. Byte-counted the line: `sed -n '20p' | wc -c` = 238 (with trailing newline); `sed -n '20p' | wc -L` = 237 (content length); `od -c` shows the line ends with `\n`.
4. Non-ASCII check: `LC_ALL=C grep -P '[^\x00-\x7F]' plans/phase5-exit-criteria.md` lists lines 13, 17, 18, 19 and 24 only — line 20 is pure ASCII.

Note: the grep pattern `^16\. \*\*` first surfaced line 20; the line was then printed directly to confirm it is criterion 16, not a different line that matched the pattern.

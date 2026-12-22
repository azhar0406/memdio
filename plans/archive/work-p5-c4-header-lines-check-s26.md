# WORK — C4 header line numbers verified live (session 26, read-only)

**Task:** verify the header line numbers in `plans/work-p5-c4-header-lines-s26.md` against the live C4 evidence files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Line numbers L1–L14 (both files): all correct

Checked with `sed -n '1,15p' | cat -n` for each file: L1 title, L2 path, L3–4 criterion, L5 UTC, L6 working dir, L7 command label, L8 command, L9 interpreter, L10 pytest, L11 host OS, L12 uname, L13 OS note, L14 gate, L15 output separator. All 14 match the note exactly, in both files.

## 2. Line numbers L16–L33: partially wrong in the note

| Field | Note says | Live | Verdict |
|---|---|---|---|
| Output content | 16–22 | L16–21 output, **L22 `--- END FULL OUTPUT ---`** | ⚠ the note's range includes the closing marker but its section table calls L15 the separator only |
| Exit code | 23 | L23 `Exit code: 0` | ✅ |
| Result summary | 25 | L25 starts `# Result: PASS…` (L24 blank, L26 continuation) | ✅ start line |
| Required test set | 27–32 | L27 header + L28–31 names, **L32 blank** | ⚠ L32 is blank; the set is L27–31 |
| Skip-policy verdict | 33 | L33 starts it, **L34 is its continuation** | ⚠ it spans L33–34 |

## 3. Size and line-count claims: wrong

The note says each file is **2,835 B / 34 lines**, and "Both Files 5,670 B (11.4 KB) / 68 lines".

Live: `wc -l -c` → **34 lines, 2,818 B** (USE_RUST=0) and **34 lines, 2,817 B** (USE_RUST=1); together **5,635 B**. The line count is right; the byte sizes are not (they are 17–18 B too high). The earlier audit (`plans/work-p5-c4-header-missing-s26.md`) records the correct 2,818 / 2,817 B.

## 4. Internal arithmetic errors in the note

- "Total header fields | 18" (§Summary) vs "19" elsewhere; the table itself lists 19 rows.
- "Header Section 1–14 = 14 fields" is double-counted: the Command Section (7–10) and Environment Section (11–14) are **subsets** of 1–14, so the section counts sum to more than 19.
- The percentage column divides by overlapping sections (73.7 % + 21.1 % + 21.1 % + … ≫ 100 %).
- "Required Test Set 27–32 = 6 fields" counts lines, not fields (it is one field, 12 test names).
- "C4 criterion met: SATISFIED" rests on the header inventory only; the note's own method does not run the criterion's test command.

## 5. Correct claims

Both files exist, are 34 lines, have identical L1–L14 structure, exit 0, 12 passed, and the note is read-only. The `phase5-exit-criteria.md:8` quotation of criterion 4 is accurate.

## 6. Result

The L1–L14 header line numbers are correct in both files. Defects: byte sizes are wrong (2,818 / 2,817, not 2,835), L32 is blank and L34 continues the skip-policy verdict, the field totals (18 vs 19) contradict each other, and the section/percentage arithmetic double-counts. The "C4 satisfied" conclusion is not supported by the note's own read-only method.

## 7. Commands used (read-only)

```bash
for f in phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt; do wc -l -c "$f"; sed -n '1,15p' "$f" | cat -n; sed -n '23,26p;33,34p' "$f" | cat -A; done
```

## 8. Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-header-lines-check-s26.md` | created (this report) |

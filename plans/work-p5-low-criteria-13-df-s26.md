# P5-LOW-CRITERIA-13-DF-S26 — criterion 13 exact print (live)

**Task:** Print criterion 13 exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `grep`, `sed`, `wc`, `git`, and Python byte/UTF-8 accounting.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 13 is **line 17** of `plans/phase5-exit-criteria.md` (verified live; the line begins `13. `).
Neighbors confirmed: line 16 starts `12. ` (Rust verification loop), line 18 starts `14. `
(Phase 4 schema). The content is **not pure ASCII**: it contains 6 non-ASCII bytes (5 Unicode code
points), listed with offsets below.

## Exact text (1-based line 17)

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

(line printed here with a trailing newline in the file; the bytes shown are exactly the line content)

## Byte accounting

- Line 17 content bytes excluding the trailing newline: **340**
- Line 17 bytes including the trailing newline: **341** (`wc -c` on the line)
- Total file bytes (`plans/phase5-exit-criteria.md`): **6,116**; per `wc -l` the file is 29 newline-terminated lines
- SHA-256 of the file (live, this capture): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`

## Non-ASCII bytes (offsets are 0-based from the line start, within the 340-byte content)

| Offset | Bytes (hex) | UTF-8 sequence | Code point |
|---|---|---|---|
| 119 | 0xc3 0x97 | `0xC3 0x97` | U+00D7 (×) |
| 133 | 0xe2 0x80 0x93 | `0xE2 0x80 0x93` | U+2013 (–) |
| 141 | 0xc3 0x97 | `0xC3 0x97` | U+00D7 (×) |

(Note: offset 119/120 is one 2-byte sequence, offset 133–135 is one 3-byte sequence, offset 141/142 is one 2-byte sequence — 6 non-ASCII bytes total forming 3 typographic characters.)

## Independently verified

- `grep -n "^13\." plans/phase5-exit-criteria.md` → line 17 (only match for the `13.` marker).
- `sed -n '17p'` prints the line quoted above, with no leading/trailing blank lines.
- `wc -c` / `wc -m` on the line: 341 bytes (incl. newline) / 341 characters.
- Python byte-level parse confirms `lines[16]` (0-based) is exactly the quoted text, 340 bytes excl newline, 341 incl newline; non-ASCII bytes occur at offsets 119, 120, 133, 134, 135, 141, 142.
- ASCII-only check on the excl-NL line: zero bytes above 0x7F outside the listed offsets; no other offsets.
- `git ls-files plans/phase5-exit-criteria.md` → tracked; `git status --porcelain --untracked-files=no` → clean for the file; `git rev-parse HEAD` → `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

# P5-LOW-CRITERIA-11-DJ-S26 — criterion 11 exact print (live)

**Task:** Print criterion 11 exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `grep`, `sed`, `wc`, `git`, and Python byte accounting.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 11 is **line 15** of `plans/phase5-exit-criteria.md` (verified live; the line begins
`11. `). Neighbors confirmed: line 14 starts `10. ` (No `_PyMC` framing authority remains),
line 16 starts `12. ` (Rust verification loop passes). Criterion 11's content is **pure ASCII** —
every byte is 0x00–0x7F (none above 0x7F), so no offsets table is needed.

## Exact text (1-based line 15)

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

(line printed here with a trailing newline in the file; the bytes shown are exactly the line content)

## Byte accounting

- Line 15 content bytes excluding the trailing newline: **165**
- Line 15 bytes including the trailing newline: **166** (`wc -c` on the line)
- Total file bytes (`plans/phase5-exit-criteria.md`): **6,116**; 29 newline-terminated lines
- SHA-256 of the file (live, this capture): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`

## Non-ASCII bytes

None. All 165 content bytes are in the range 0x00–0x7F; no offsets or UTF-8 sequences to report.

## Independently verified

- `grep -n "^11\." plans/phase5-exit-criteria.md` → line 15 (only match for the `11.` marker;
  neighbors at line 14 and 16).
- `sed -n '15p'` prints the line quoted above, with no leading/trailing blank lines.
- Python byte-level parse confirms `lines[14]` (0-based) is exactly the quoted text, 165 bytes
  excl newline, 166 incl newline; zero bytes above 0x7F.
- `wc -c` on the line: 166 bytes (incl. newline).
- `git ls-files plans/phase5-exit-criteria.md` → tracked; `git status --porcelain --untracked-files=no`
  → clean for the file; `git rev-parse HEAD` → `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

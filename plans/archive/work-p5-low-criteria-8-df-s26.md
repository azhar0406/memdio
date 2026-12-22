# P5-LOW-CRITERIA-8-DF-S26 — criterion 8 exact print (live)

**Task:** Print criterion 8 exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `grep`, `sed`, `wc`, `git`, and Python byte accounting.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 8 is **line 12** of `plans/phase5-exit-criteria.md` (verified live; the line begins `8. `).
Neighbors confirmed: line 11 starts `7. ` (Opt-out/fallback leg), line 13 starts `9. `
(Parity acceptance has no numeric tolerance). Criterion 8's content is **pure ASCII** — every byte is
0x00–0x7F (none above 0x7F), so no offsets table is needed.

## Exact text (1-based line 12)

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

(line printed here with a trailing newline in the file; the bytes shown are exactly the line content)

## Byte accounting

- Line 12 content bytes excluding the trailing newline: **292**
- Line 12 bytes including the trailing newline: **293** (`wc -c` on the line)
- Total file bytes (`plans/phase5-exit-criteria.md`): **6,116**; 29 newline-terminated lines
- SHA-256 of the file (live, this capture): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`

## Non-ASCII bytes

None. All 292 content bytes are in the range 0x00–0x7F; no offsets or UTF-8 sequences to report.

## Independently verified

- `grep -n "^8\." plans/phase5-exit-criteria.md` → line 12 (only match for the `8.` marker; neighbors at line 11 and 13).
- `sed -n '12p'` prints the line quoted above, with no leading/trailing blank lines.
- Python byte-level parse confirms `lines[11]` (0-based) is exactly the quoted text, 292 bytes excl
  newline, 293 incl newline; zero bytes above 0x7F.
- `wc -c` on the line: 293 bytes (incl. newline).
- `git ls-files plans/phase5-exit-criteria.md` → tracked; `git status --porcelain --untracked-files=no`
  → clean for the file; `git rev-parse HEAD` → `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

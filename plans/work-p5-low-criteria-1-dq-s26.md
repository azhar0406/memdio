# P5-LOW-CRITERIA-1-DQ-S26 — criterion 1 exact print (live)

**Task:** Print criterion 1 exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `grep`, `sed`, `wc`, `git`, and Python byte accounting.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 1 is **line 5** of `plans/phase5-exit-criteria.md` (verified live; the line begins
`1. `). Neighbors confirmed: line 4 is a blank line (preceding the criterion block, which follows
the preamble), line 6 starts `2. ` (Rust byte parity passes). Criterion 1's content is **pure ASCII** —
every byte is 0x00–0x7F (none above 0x7F), so no offsets table is needed.

## Exact text (1-based line 5)

```
1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

(line printed here with a trailing newline in the file; the bytes shown are exactly the line content)

## Byte accounting

- Line 5 content bytes excluding the trailing newline: **120**
- Line 5 bytes including the trailing newline: **121** (`wc -c` on the line)
- Total file bytes (`plans/phase5-exit-criteria.md`): **6,116**; 29 newline-terminated lines
- SHA-256 of the file (live, this capture): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`

## Non-ASCII bytes

None. All 120 content bytes are in the range 0x00–0x7F; no offsets or UTF-8 sequences to report.

## Independently verified

- `grep -n "^1\." plans/phase5-exit-criteria.md` → line 5 (only match for the `1.` marker;
  neighbor at line 6).
- `sed -n '5p'` prints the line quoted above, with no leading/trailing blank lines.
- Python byte-level parse confirms `lines[4]` (0-based) is exactly the quoted text, 120 bytes
  excl newline, 121 incl newline; zero bytes above 0x7F.
- `wc -c` on the line: 121 bytes (incl. newline).
- `git ls-files plans/phase5-exit-criteria.md` → tracked; `git status --porcelain --untracked-files=no`
  → clean for the file; `git rev-parse HEAD` → `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

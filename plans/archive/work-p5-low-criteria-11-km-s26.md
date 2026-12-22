# P5-LOW-CRITERIA-11-KM-S26 — criterion 11 exact text

Task (read-only): print criterion 11 exact text from `plans/phase5-exit-criteria.md` with line number; report file only.

## Source file

- `plans/phase5-exit-criteria.md` (tracked, 29 lines / 6,116 bytes; SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`).
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); branch `phase5-parity`.
- Read-only tracked-file state: `git status --porcelain --untracked-files=no` shows only the pre-existing baseline modifications ` M memdio-issues.md` and ` M status.md` (both present before this task, untouched by it). No source, test, evidence, review, plan, index, decision or fixture file was modified; this report is the only new file created.

## Criterion 11

- Line number: **15** (`grep -n '^11\.'` on `plans/phase5-exit-criteria.md` → `15:11. **No conditional ECC wire-format path remains.** ...`).

- Exact line content (byte-for-byte, no trailing newline appended):

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

- Length: **165 bytes** excluding trailing newline; **166 bytes** including trailing newline.
- Non-ASCII bytes: **none** (pure ASCII; no bytes > 0x7F). 165 characters == 165 bytes.
- Trailing whitespace: none (line ends with `.**` — closing bold markers of `**Local-only.**` — followed directly by LF).
- sha256: **excluding trailing newline** `1450e8315735017131b0e1ed9d25e55ff5787e84c8dd7d8b4fb471196a55f3fc`; **including trailing newline** `75b71d5818786c0e3c6b8a89f09d6401035f58aa5846c10f9ef579986253b056`.
- Neighbors: line 14 (criterion 10) = `10. **No `_PyMC` framing authority remains.** Proof: ...`; line 16 (criterion 12) = `12. **Rust verification loop passes.** Proof: ...`.

## Method note

Line-number matching done by `grep -n "^11\."` on `plans/phase5-exit-criteria.md` (criterion 11 at line 15), then byte-level verification via Python (split on `\n`, inspect `lines[14]`; verify ASCII, length and SHA-256). This is a verification/print task, not a certification.

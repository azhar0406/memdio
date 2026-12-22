# P5-C13-CRITERIA-EXACT-MH-S26 Verification Report

**Task:** Quote Criterion 13 exact text from `plans/phase5-exit-criteria.md:17` (the
single line that is criterion 13), verbatim **including the inline backticks**, and
record the byte length.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report
file is written in the workspace.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source identity (live re-measure)

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Logical lines | 29 (NL-terminated; last byte `0x0a`) |
| Bytes | 6,116 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| git tracked | yes; status clean (0 drift vs HEAD) |
| Criterion 13 location | **line 17** (1-based) of the 29 lines |

## Criterion Extraction (verbatim, including backticks)

The exact text of Criterion 13 was extracted from `plans/phase5-exit-criteria.md` on
line 17 and is quoted below byte-for-byte (fenced so that the inline backticks that are
part of the line's own content are preserved, not stripped):

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

Note: the three inline code spans (`` `.github/workflows/parity.yml` ``,
`` `MEMDIO_USE_RUST=0,1` ``, `` `gh run list --workflow=parity.yml --limit 1` ``)
are part of the source line's own bytes and are included above exactly as in the file.

## Byte Length Verification

- **Character length**: 336 characters
- **Byte length (excluding LF)**: **340 bytes**
- Reconciliation: 336 characters = 333 pure-ASCII characters + 3 non-ASCII
  characters; the non-ASCII census for line 17 is **2 × `×` (multiplication sign,
  U+00D7, 2 UTF-8 bytes each)** and **1 × `–` (en dash, U+2013, 3 UTF-8 bytes)**.
  333×1 B + 2×2 B + 1×3 B = 333 + 4 + 3 = **340 bytes**. ✓
- The quoted line contains the substring `3.11–3.14` (en dash, **not** a hyphen-minus
  and **not** an em dash) and two `×` multiplication signs — matching the sibling
  covers' finding.

## Prior s26 covers of the same criterion line (all on disk; byte sizes + SHA-256
prefixes, re-measured live in this session)

- `work-p5-c13-criteria-exact-aa-s26.md` (3,825 B, `397dccec…`)
- `work-p5-c13-criteria-exact-aa-fix-s26.md` (3,825 B, `397dccec…`) — byte-identical
  to `aa` (same size and same SHA-256)
- `work-p5-c13-criteria-exact-ab-s26.md` (4,181 B, `062c04ac…`)
- `work-p5-c13-criteria-exact-ac-s26.md` (907 B, `a9225d5e…`)
- `work-p5-c13-criteria-exact-ad-s26.md` (13,169 B, `dc05a796…`)
- `work-p5-c13-criteria-exact-ae-s26.md` (904 B, `971058bd…`)
- `work-p5-c13-criteria-exact-ls-s26.md` (4,610 B, `75875cf3…`)

This is the **eighth** cover of criterion 13 line 17 (seven earlier on disk). The
earlier covers rendered the quote as an inline code span with the inline backticks
omitted (except `ls`, which already used a fenced block preserving them); this cover
again quotes the line **verbatim, backticks included**, in a fenced block. The line's
content itself is unchanged (340 B / 336 c) in all covers — 0 drift.

## Cross-check

- **File identity**: 29 L / 6,116 B / `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
  — tracked, clean, NL-terminated. **0 drift** vs the live re-measure.
- **Byte-exactness**: the fenced quote above was re-derived fresh from the live file
  (the exact line 17 bytes) and re-verified: 336 characters / 340 bytes; 2 × `×`
  (U+00D7) + 1 × `–` (U+2013) non-ASCII; 0 trailing spaces.
- **The quoted criterion text is quoted as-recorded and NOT re-executed** — no
  `gh run list`, no workflow re-run, no `gh` CLI call; read-only quoting task.

## Conclusion

Criterion 13 is on **line 17** of `plans/phase5-exit-criteria.md` (file 29 lines /
6,116 B, tracked clean, SHA-256 `3f72eb3b…08df`), a single line of **336 characters /
340 bytes** (2 × `×` U+00D7, 1 × `–` U+2013). It is quoted above verbatim, **inline
backticks included**, and its byte length is recorded (340 B). No source, test,
evidence, plan, decision, or review file was edited; no Git mutation; no network; no
benchmark or CI command re-executed. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `git status --porcelain`, and an in-memory Python
byte-level census of line 17) were used.

*Read-only.*
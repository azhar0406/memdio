# P5-C16-EVIDENCE-FACTS-AR-S26 — facts and last-line state of `c16-divergence-review.md`

**Task:** verify size, SHA-256, line count and last-line state of `phase5-results/c16-divergence-review.md`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | 15,496 B |
| Lines | `wc -l` = 243 (LF count); `awk NR` = 244 (includes the unterminated last line) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Tracked | yes; porcelain empty (clean) |

## Last-line state

| Item | Live value |
|---|---|
| Last line (L244) | `` `memdia-rs/src/lib.rs:641-735` (`#[ `` |
| Final byte | `[` — **no trailing newline** |

The file ends with an unterminated line: the last byte is `[`, not LF, and the line opens an unclosed code span (`` `#[ ``). It is cut off mid-content (in the D5 section), i.e. truncated.

## Result

15,496 B, SHA-256 `f8c77bdc…b9c1da`, 243 LF-terminated lines plus an unterminated 244th. **Last line is incomplete**: ends with `(`#[ `` and no newline. Tracked and clean.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-evidence-facts-ar-s26.md` | created (this report) |

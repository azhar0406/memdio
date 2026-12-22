# P5-C16-EVIDENCE-FACTS-AP-S26 — facts and truncation state of `c16-divergence-review.md`

**Task:** verify size, SHA-256, line count and truncation state of `phase5-results/c16-divergence-review.md`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | 15,496 B |
| Lines | 243 newline-terminated lines; the last (244th) line has **no** trailing LF |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Tracked | yes; porcelain empty (clean) |

`wc -l` reports 243 because it counts LFs; `awk END{NR}` reports 244 because it counts the unterminated final line. Size and SHA-256 match the final-s24 manifest and the snapshot copies.

## Truncation state: TRUNCATED

The file ends abruptly in the middle of the D5 section:

- Structure: sections `Governing rulings` (L12), `Deviation register` (L28), D1 (L38), D1′ (L76), D2 (L80), D3 (L110), D4 (L178), D5 (L242).
- The last line (L244) is `` `memdia-rs/src/lib.rs:641-735` (`#[ `` — an **unterminated code span** (opens `` `#[ `` with no closing backtick) and **no trailing newline** (last byte is `[`).
- D5 is the last register entry and is cut off right after citing `memdia-rs/src/lib.rs:641-735`; its body (the actual finding) is missing. D1′ similarly has a clipped heading at L76.
- The review has no closing summary after D5; the D4 verdict paragraph at L238-240 is present, but the D5 entry is incomplete.

So the file is not merely short: it is truncated mid-content, ending without a newline inside an open code span.

## Result

15,496 B, SHA-256 `f8c77bdc…b9c1da`, 244 lines where the last is unterminated (243 LFs). **TRUNCATED**: it ends mid-sentence in the D5 section with an unclosed code span and no final newline; the D5 finding is incomplete. Tracked and clean.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-evidence-facts-ap-s26.md` | created (this report) |

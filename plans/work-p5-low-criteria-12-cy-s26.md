# P5-LOW-CRITERIA-12-CY-S26 — criterion 12 exact text

**Task:** Print criterion 12 exact text from `plans/phase5-exit-criteria.md` with line number.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | 6,116 B / 29 lines |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |

## Criterion 12 — line 16

```
12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
```

(L16 in `plans/phase5-exit-criteria.md`, numbered with `grep -n`.)

## Result

Criterion 12 is at L16 and reads exactly as quoted: the Rust verification loop must pass, proven by the chained `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check` in `memdio-rs` exiting 0; it is marked **Local-only**. Whole file: 6,116 B, 29 lines, SHA-256 `3f72eb3b…608df`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-low-criteria-12-cy-s26.md` | created (this report) |

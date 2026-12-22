# P5-LOW-CRITERIA-5-CG-S26 — criterion 5 exact text

**Task:** Print criterion 5 exact text from `plans/phase5-exit-criteria.md` with line number.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | 6,116 B / 29 lines |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |

## Criterion 5 — line 9

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

(L9 in `plans/phase5-exit-criteria.md`, numbered with `grep -n`.)

## Result

Criterion 5 is at L9 and reads exactly as quoted: determinism must pass, proven by `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exiting 0, including fresh-process hashes and seed/order goldens; it is marked **Local-only**. Whole file: 6,116 B, 29 lines, SHA-256 `3f72eb3b…608df`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-low-criteria-5-cg-s26.md` | created (this report) |

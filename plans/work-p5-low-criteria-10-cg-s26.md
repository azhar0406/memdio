# P5-LOW-CRITERIA-10-CG-S26 — criterion 10 exact text

**Task:** Print criterion 10 exact text from `plans/phase5-exit-criteria.md` with line number.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | 6,116 B / 29 lines |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |

## Criterion 10 — line 14

```
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
```

(L14 in `plans/phase5-exit-criteria.md`, numbered with `grep -n`.)

## Result

Criterion 10 is at L14 and reads exactly as quoted: no `_PyMC` framing authority may remain, proven by the inverted `grep -rn '_PyMC'` over the parity test files and `PARITY.md` (DSP lines filtered) exiting 0; it is marked **Local-only**. Whole file: 6,116 B, 29 lines, SHA-256 `3f72eb3b…608df`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-low-criteria-10-cg-s26.md` | created (this report) |

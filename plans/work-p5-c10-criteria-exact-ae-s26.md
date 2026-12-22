# P5-C10-CRITERIA-EXACT-AE-S26 — criterion 10 exact text at line 14 with byte length

**Task:** quote the exact text of criterion 10 at `plans/phase5-exit-criteria.md:14` and record its byte length.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Criterion 10 (L14, verbatim)

```
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
```

## Byte length

| Measure | Bytes |
|---|---:|
| Without trailing LF | **181** |
| With trailing LF | 182 |

ASCII only, so bytes equal characters.

## Result

L14 confirmed as criterion 10, 181 bytes without LF (182 with): no `_PyMC` framing authority, proof the inverted grep over the C10 file set filtered by `grep -v 'DSP'` exits 0.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-criteria-exact-ae-s26.md` | created (this report) |

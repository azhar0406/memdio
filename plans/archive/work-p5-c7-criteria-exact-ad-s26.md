# P5-C7-CRITERIA-EXACT-AD-S26 — criterion 7 exact text at line 11 with byte length

**Task:** quote the exact text of criterion 7 at `plans/phase5-exit-criteria.md:11` with its byte length.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Criterion 7 (L11, verbatim)

```
7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
```

## Byte length

| Measure | Bytes |
|---|---:|
| Without trailing LF | **197** |
| With trailing LF | 198 |

ASCII only, so bytes equal characters.

## Result

L11 confirmed as criterion 7, 197 bytes without LF (198 with): opt-out/fallback parity, proof `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-criteria-exact-ad-s26.md` | created (this report) |

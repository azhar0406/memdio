# P5-C7-CRITERIA-EXACT-AC-S26 — criterion 7 exact text and byte length

**Task:** quote the exact text of criterion 7 from `plans/phase5-exit-criteria.md` with its line number and record its byte length.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source identity

| Item | Live value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | 6,116 B / 29 lines |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |

## Criterion 7 (line 11) — byte length

| Measure | Bytes |
|---|---:|
| Line content without the trailing LF | **197** |
| Line including its LF | 198 |

## Criterion 7 (line 11, verbatim)

```
7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
```

It is L11, between criterion 6 (L10) and criterion 8 (L12). The line is pure ASCII, so its byte length equals its character count.

## Result

Criterion 7 is at `plans/phase5-exit-criteria.md` L11, 197 bytes (without LF): the opt-out/fallback parity criterion whose proof is `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exiting 0.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-criteria-exact-ac-s26.md` | created (this report) |

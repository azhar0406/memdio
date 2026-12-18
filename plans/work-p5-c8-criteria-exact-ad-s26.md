# P5-C8-CRITERIA-EXACT-AD-S26 — criterion 8 exact text and byte length

**Task:** quote the exact text of criterion 8 from `plans/phase5-exit-criteria.md` with its line number and byte length.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source identity

| Item | Live value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | 6,116 B / 29 lines |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |

## Criterion 8 (line 12) — byte length

| Measure | Bytes |
|---|---:|
| Line content without the trailing LF | **292** |
| Line including its LF | 293 |

## Criterion 8 (line 12, verbatim)

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

It is L12, between criterion 7 (L11) and criterion 9 (L13). Pure ASCII, so byte length equals character count.

## Result

Criterion 8 is at `plans/phase5-exit-criteria.md` L12, 292 bytes (without LF): the native-required gate, which must fail in a scratch venv without the wheel and be retained alongside the successful native run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-criteria-exact-ad-s26.md` | created (this report) |

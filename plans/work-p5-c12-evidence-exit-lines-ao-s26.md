# P5-C12-EVIDENCE-EXIT-LINES-AO-S26 — exit-code and verdict lines of `c12-rust-verification-loop.txt`

**Task:** quote all exit-code/verdict lines of `phase5-results/c12-rust-verification-loop.txt` with line numbers.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size / lines | 6,875 B / 107 lines |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |

## Exit-code / verdict lines (verbatim)

```
62 # RESULTS (UTC window, exit code)
63 #   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0
64 #   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0
65 #   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0
66 #   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0
67 #   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0
68 #   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0
69 #   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0
93 #   11 passed in 1.38s  (exit 0)
107 # C12-VERDICT=PASS
```

## Summary

- 7 tool steps (fmt, clippy, test, machete, deny, maturin, pytest) at L63-69, **all exit 0**.
- L93: the native-parity pytest result, `11 passed in 1.38s (exit 0)`.
- L107: the final verdict `C12-VERDICT=PASS`.
- No nonzero exit appears anywhere in the file.

## Result

10 exit/verdict lines quoted above (L62 header, L63-69 seven tool exits, L93 pytest exit, L107 verdict); every exit is 0 and the verdict is PASS.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-evidence-exit-lines-ao-s26.md` | created (this report) |

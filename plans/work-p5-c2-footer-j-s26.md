# P5-C2-FOOTER-J-S26 — verify footer lines 140-148 of `c2-byte-parity-final-s24.txt`

**Task:** verify footer lines 140-148 of `phase5-results/c2-byte-parity-final-s24.txt` live.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file edited; no Git mutation; no benchmark; the recorded test command was not re-run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size / lines | 7,551 B / **148 lines** |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Lines 140-148 (live)

```
140 test s8_framed_outputs_match_goldens ... ok
141
142 test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
143
144
145 ================================================================================
146 VERIFY SUMMARY:
147   run 1: exit code 0; output_bytes=3010
148   C2-VERDICT=PASS
```

(The two leading spaces on L147-L148 are part of the file; the table above shows them omitted in the code block's wrapping.)

## Checks

| Item | Verdict |
|---|---|
| L140 is the last test line, `... ok` | ✓ |
| L142 summary: 72 passed, 0 failed | ✓ |
| L145 separator, L146 `VERIFY SUMMARY:` | ✓ |
| L147 `run 1: exit code 0; output_bytes=3010` | ✓ |
| L148 `C2-VERDICT=PASS` | ✓ |
| L148 is the file's last line (148 of 148) | ✓ |

The footer is intact and ends the file: a PASS verdict with exit code 0, consistent with the 72-passed summary at L142.

## Result

Lines 140-148 are present and match the described footer; the verdict line `C2-VERDICT=PASS` is the final line of the 148-line file.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-footer-j-s26.md` | created (this report) |

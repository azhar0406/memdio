# P5-C2-FINAL-EVIDENCE-S26 — c2-byte-parity-final-s24.txt line count, size, exit marker (live)

**Task:** Verify, live and read-only, the line count, size, and exit marker of
`phase5-results/c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this file was written. No source, plan, decision, or evidence file
edited; no Git mutation; no network; no cargo/pytest/benchmark run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. File identity (live, re-measured)

| Fact | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Lines | **148** |
| Bytes | **7,551** |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git | tracked (`git ls-files --error-unmatch` clean) |
| Uniqueness | the **only** `c2-byte-parity-final*` file in `phase5-results/` |

## 2. Exit marker (live, with line numbers)

The file records a single run with a green exit marker and a PASS verdict:

```
L14   #   snapshot self-verification: RESULT: PASS
L60   exit code: 0                              <- main cargo-test exit marker
L147      run 1: exit code 0; output_bytes=3010 <- VERIFY SUMMARY run line
L148      C2-VERDICT=PASS                       <- final verdict marker
```

Supporting lines:
- `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`
  (the full `cargo test --locked --test byte_parity` run, verbatim in the file).
- `run 1: exit code 0; output_bytes=3010` — exactly **one** run recorded in the VERIFY SUMMARY
  (`grep -cE '^  run [0-9]+:'` = 1), consistent with a single-run final-freeze capture.
- Two `exit code` occurrences total in the file: the main run line (L60) and the VERIFY SUMMARY
  line (L147). Both are `0`.

## 3. Verdict

**Exit marker confirmed live:** `C2-VERDICT=PASS` (L148) with `run 1: exit code 0;
output_bytes=3010` (L147) and the main run `exit code: 0` (L60). The 72-test `byte_parity` run is
`ok` (72 passed, 0 failed). The file is **148 lines / 7,551 bytes**, SHA-256
`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked, and is the only
C2 final evidence artifact.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no benchmark.*
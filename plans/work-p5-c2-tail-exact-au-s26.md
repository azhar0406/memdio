# P5-C2-TAIL-EXACT-AU-S26 — verbatim L140–L148 of c2-byte-parity-final-s24.txt

**Task:** Quote lines 140–148 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C2 command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| **Lines (`wc -l`)** | **148** |
| **Bytes (`wc -c`)** | **7,551 B** |
| **SHA-256** | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git | tracked, clean |
| mtime | 2026-12-17 07:52:13Z |
| Final byte | `\n` (newline-terminated; 148 `\n` bytes = 148 physical lines) |

This is the **post-final-freeze** C2 byte-parity evidence file (recorded 07:52:13Z, after the
final source-snapshot freeze at 07:51:12Z) — it is **not** in either snapshot manifest (live-only),
consistent with the earlier C2 tasks this session.

## 2. Lines 140–148 verbatim (byte-exact, `cat -A`)

| Line | Content (byte-exact) |
|---:|---|
| **L140** | `test s8_framed_outputs_match_goldens ... ok` |
| **L141** | *(empty line)* |
| **L142** | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| **L143** | *(empty line)* |
| **L144** | *(empty line)* |
| **L145** | `==============================================================================` (72 `=` chars) |
| **L146** | `VERIFY SUMMARY:` |
| **L147** | `  run 1: exit code 0; output_bytes=3010` |
| **L148** | `  C2-VERDICT=PASS` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output). L148 is the
file's final line.

### Reading of the tail

- **L140** — the final named Rust test in the crate's test suite:
  `s8_framed_outputs_match_goldens` → **ok** (the MC3M / goldens framing test).
- **L142** — the **`cargo test` summary line**: **`test result: ok. 72 passed; 0 failed; 0 ignored;
  0 measured; 0 filtered out; finished in 0.04s`** — the full 72-test Rust parity suite passed,
  wall-time 0.04 s.
- **L143–L144** — two blank separator lines.
- **L145** — a 72-`=` rule opening the **VERIFY SUMMARY** block.
- **L146** — the `VERIFY SUMMARY:` header.
- **L147** — the deterministic-replay check: **`run 1: exit code 0; output_bytes=3010`** — a replay
  run exited 0 and produced exactly **3,010 output bytes** (the byte-stability pin).
- **L148** — the final verdict: **`C2-VERDICT=PASS`** — criterion 2 (byte parity) is recorded as
  PASS for this final-s24 run.

## 3. Cross-check

- The file's identity (148 L / 7,551 B / sha `b3edf050…`) and its absence from both snapshot
  manifests were established by the earlier C2 tasks this session (evidence-copies U, manifest-diff
  AD/AG) — **live re-measure matches** (0 drift).
- The verdict line L148 (`C2-VERDICT=PASS`) is consistent with the crate suite on L142 (72 passed /
  0 failed) and the replay byte-pin on L147 (exit 0 / 3010 bytes).

## 4. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 lines / 7,551 B**, SHA-256
**`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**, tracked, clean,
newline-terminated. **Lines 140–148** are quoted byte-exact above: the last named Rust test
(`s8_framed_outputs_match_goldens … ok`), the `test result: ok. 72 passed; 0 failed; 0 ignored;
0 measured; 0 filtered out; finished in 0.04s` summary, the 72-`=` VERIFY-SUMMARY rule, and the two
summary rows `run 1: exit code 0; output_bytes=3010` and **`C2-VERDICT=PASS`**. **0 discrepancies; no
file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C2 command was not re-executed.*
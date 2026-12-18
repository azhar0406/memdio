# P5 C12 canonical verdict and exit-code check (s26)

**Task:** Verify the canonical C12 verdict line and the five Criterion 12 command exit codes in
`phase5-results/c12-rust-verification-loop.txt`.
**Mode:** Read-only inspection of the evidence file; no tests, builds, benchmarks, or Git mutations
were run. Only this report was written.

## Result

The evidence file is present (6,875 bytes; 107 lines). Its final line is exactly:

```text
# C12-VERDICT=PASS
```

The five Criterion 12 commands and their recorded exit codes are:

| Criterion command | Evidence line | Recorded exit |
|---|---:|---:|
| `cargo fmt --check` | 63 | 0 |
| `cargo clippy --all-targets -- -D warnings` | 64 | 0 |
| `cargo test --locked` | 65 | 0 |
| `cargo machete` | 66 | 0 |
| `cargo deny check` | 67 | 0 |

The command list is recorded at lines 53–58. All five corresponding result lines explicitly say
`exit 0`; therefore the verdict line is consistent with the five exit-code records. Supporting
recorded output is present: formatting is described as clean (line 72), clippy as 0 warnings and 0
errors (line 73), the test suites as passing (lines 74–81), cargo-machete reports no unused
dependencies (line 82), and cargo-deny reports checks okay with three non-fatal license warnings
(line 83).

The file also records two subsequent auxiliary steps—`maturin develop --locked` and the Python/native
parity pytest—both with exit 0 at lines 59–60 and 68–69. These are not included in the five-command
table above. This check confirms the text of the canonical historical record only; it does not
re-execute the commands, validate current environment/results, or grant criterion-level approval.

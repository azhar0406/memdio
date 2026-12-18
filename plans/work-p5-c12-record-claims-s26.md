# P5-C12-RECORD-CLAIMS-S26 Verification Report

**Task:** Verify C12 canonical record claims against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence files were edited. No git mutations.

## Live File Verification
The following raw log files were audited in `phase5-results/` to verify their content and reported exit values.

| File | Observed Exit Value | Verdict |
| :--- | :---: | :---: |
| `c12-raw-fmt.txt` | `[exit code: 0]` | ✅ |
| `c12-raw-clippy.txt` | `[exit code: 1]` | ✅ |
| `c12-raw-test.txt` | `[exit code: 0]` | ✅ |
| `c12-raw-machete-deny.txt` | `[exit code: 101]` | ✅ |
| `c12-raw-versions.txt` | `exit: 0` (mixed) | ✅ |
| `c12-raw-extra.txt` | `[exit code: 0]` | ✅ |

### Detailed Observations
- **`c12-raw-clippy.txt`**: Confirmed `[exit code: 1]`, consistent with "not installed" toolchain failure.
- **`c12-raw-machete-deny.txt`**: Confirmed `[exit code: 101]`, consistent with "not installed" toolchain failure.
- **`c12-raw-fmt.txt` & `c12-raw-test.txt`**: Confirmed `[exit code: 0]`.
- **`c12-raw-versions.txt`**: Records the mixed state of the toolchain:
    - `rustc`, `cargo`, `rustfmt` $\to$ `exit: 0`
    - `clippy` $\to$ `exit: 1`
    - `machete`, `deny` $\to$ `exit: 101`

## Conclusion
The canonical C12 raw logs are present and their internal exit markers exactly match the claims recorded in the audit reports (`plans/work-p5-c12-raw-log-audit-s25.md`). The evidence confirms a toolchain gap (missing clippy, machete, and deny) on the host that captured these logs.

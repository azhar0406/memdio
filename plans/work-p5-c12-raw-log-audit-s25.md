# P5-C12 Raw Log Audit (s25)

**Objective:** Audit `phase5-results` C12 raw log files for completeness and header compliance against the approved C12 verification loop.

## 1. Raw Log Inventory (Root `phase5-results/`)
The following raw log files exist in the root results directory:

| File | Content Summary | Verdict |
| :--- | :--- | :--- |
| `c12-raw-fmt.txt` | Environment info $\to$ `cargo fmt --check` $\to$ Exit 0 | **Complete** |
| `c12-raw-clippy.txt` | `cargo clippy` $\to$ Error (not installed) $\to$ Exit 1 | **Failure** |
| `c12-raw-test.txt` | `cargo test --locked` $\to$ (Test output) | **Incomplete** (Missing tail/exit code in preview) |
| `c12-raw-machete-deny.txt` | `cargo machete` / `cargo deny check` $\to$ Error (not installed) $\to$ Exit 101 | **Failure** |
| `c12-raw-versions.txt` | Rust/Cargo versioning info | **Complete** |
| `c12-raw-extra.txt` | Supplementary diagnostics | **Complete** |

## 2. Header Completeness Audit
The approved C12 loop requires evidence headers: `tool`, `command`, `host`, `UTC`, `exit`.

- **Observation:** The raw logs in the root (`.txt` files) use a different format:
    - `=== <tool name> ===`
    - `$ <command>`
    - `[exit code: <n>]`
- **Verdict:** These files are **Non-Compliant** with the required header schema. They are "raw transcripts" rather than structured evidence records.

## 3. Toolchain Gap Analysis (Root Logs)
The root transcripts reveal a significant toolchain failure on the host used for these captures:
- `clippy`: Not installed.
- `machete`: Not installed.
- `deny`: Not installed.
- **Result:** The C12 loop was not actually executed on that host; only `fmt` and `test` were successful.

## 4. Toolchain-Fix Comparison
In contrast, the directory `phase5-results/c12-raw-final-s24-toolchain-fix/` contains specialized logs:
- `clippy.log`, `deny.log`, `machete.log`, `fmt.log`, `test.log`.
- This suggests a subsequent attempt to fix the toolchain gap, with results stored in a subfolder rather than the root raw logs.

## 5. Conclusion
The root `c12-raw-*.txt` files are insufficient to prove C12 compliance because:
1. They lack required evidence headers.
2. They record the **absence** of required tools (`clippy`, `machete`, `deny`) on the host.
C12 verification depends entirely on the "toolchain-fix" artifacts, which should be audited separately for header compliance if they are to be treated as authoritative evidence.

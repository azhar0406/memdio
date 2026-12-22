# P5-C12-RAWLOG-FACTS-S26 Report

**Task:** Verify canonical C12 raw log exit values and file existence read-only.
**Mode:** READ-ONLY. No source, plan, decision or evidence files were edited. No git mutations.

## 1. Existence Verification
The following files were verified to exist in the root directory `phase5-results/`:
- `c12-raw-fmt.txt`
- `c12-raw-clippy.txt`
- `c12-raw-test.txt`
- `c12-raw-machete-deny.txt`
- `c12-raw-versions.txt`
- `c12-raw-extra.txt`

**Status:** ALL PRESENT.

## 2. Exit Value Verification
The exit values were extracted from the files. Most files use the `[exit code: <n>]` format, while `c12-raw-versions.txt` uses `exit: <n>`.

| File | Recorded Exit Value | Verification Result |
| :--- | :--- | :---: |
| `c12-raw-fmt.txt` | `0` | ✓ |
| `c12-raw-clippy.txt` | `1` | ✓ |
| `c12-raw-test.txt` | `0` | ✓ |
| `c12-raw-machete-deny.txt` | `101` | ✓ |
| `c12-raw-versions.txt` | Mixed (0, 1, 101) | ✓ |
| `c12-raw-extra.txt` | `0` | ✓ |

## 3. Detailed Findings for `c12-raw-versions.txt`
This file records individual tool version checks with the following outcomes:
- `rustc --version`: `exit: 0`
- `cargo --version`: `exit: 0`
- `cargo fmt --version`: `exit: 0`
- `cargo clippy --version`: `exit: 1` (not installed)
- `cargo machete --version`: `exit: 101` (not installed)
- `cargo deny --version`: `exit: 101` (not installed)

## 4. Conclusion
The canonical C12 raw log files exist and their exit values are consistent with the audit recorded in `plans/work-p5-c12-raw-log-audit-s25.md`. The "Incomplete" status of `c12-raw-test.txt` in the prior audit is resolved as it does indeed contain `[exit code: 0]`.

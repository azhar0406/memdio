# Review — P5 postfix parity run (s27)

**Verdict: CHANGES_REQUESTED**

The reported counts reproduce from the retained summary: run 1 = 5 failed / 97 passed / 1 skipped / 4 errors; run 1b = 5 failed / 101 passed / 1 skipped; run 2 = 1 failed / 17 passed; cargo = 115 passed / 0 failed. The five failures are confined to `test_rust_loader_optin.py`, and an independent targeted rerun reproduces `KeyError: 'memdio_rs._loader'` at line 63. `/home/node/tmp/pytest-of-root` is node-owned mode 700 while the run user is root, supporting the TMPDIR explanation. The retained ECC-fix pytest log independently contains the `-lpython3.14` linker failure. No listed failure is an ECC assertion.

## Required change

1. **Correct the raw-evidence claim and retain the diagnostics used for the classifications.** `plans/work-p5-postfix-parity-run-s27.md:5` calls `plans/work-p5-postfix-parity-run-s27.txt` the “Full command output,” but that file is only 50 lines / 2,938 B of commands, failed-test names, Rust result lines and exits. It contains no traceback, no `KeyError` text, no temporary-directory `OSError`, and no linker diagnostic. Replace the claim with an accurate filtered-summary description and attach/reference the actual full stdout/stderr for these runs (or rerun with full output retained), so the stated environmental causes are auditable from this run rather than inferred from failure names and other reports. Keep the parity gates red/blocked; the green cargo run and environmental explanations do not make the failed pytest suites pass.

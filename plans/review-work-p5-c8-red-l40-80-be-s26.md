# REVIEW - work-p5-c8-red-l40-80-be-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** `phase5-results/c8-red-leg-scratch-venv.txt` = 35,134 B / 634 lines, sha256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`. Exact.
- **The 37 quoted lines (L40-L76)** are byte-identical to live, and L40-43 are 2-space indented; L54, L62, L68 and L75 are empty.
- **Result summary:** the locator probe content, RED LEG A on `test_zlib_stream_c0_c5`, the `NativeExtensionRequired` traceback through `require_native()` / `load_native()` all describe live lines.

## Required changes
1. **The quote stops at L76 instead of L80.** The task is L40-L80 (41 lines); the block has 37. Missing: L77 (empty), L78 (`    def load_native(so: Optional[str] = None):`), L79 (the 81-byte docstring line) and L80 (`    `). Quote all 41 lines.
2. **The rule-line notes are wrong.** "L55 and L58-61 are 80-char `=` rules": live, L55 and L58 are 80 `=`, L59 is the 79-char `E ... [100%]` progress line, L60 is the mixed `= ERRORS =` header and L61 is an underscore separator. And "The underscore rules (L65, L71, L78)": L65 is a docstring, L71 a file:line label and L78 a function def; the actual underscore separator lines are **L70 and L74** (80 chars each).

## Why changes
Only 37 of the 41 assigned lines were quoted, and three of the structural line claims do not match the file.

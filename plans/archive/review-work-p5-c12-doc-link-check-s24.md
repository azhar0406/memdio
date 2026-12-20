# Review — P5 C12 doc link/citation check, s24

**Verdict: CHANGES_REQUESTED.** The sampled raw-file paths and digest reproduce, but scope and the claimed exhaustive link/path result are not reproducible, and the known command-path defect is obscured by the summary.

## Required changes

1. **Make the 22-document census reproducible** (`plans/work-p5-c12-doc-link-check-s24.md:6,10–14`). Give the exact capture time/window, enumerate the 22 unique input paths and identify any omissions or later additions. The final-check file is already included by the glob; the tree changed during `10:0x` and the report does not identify which files were actually scanned. Provide the extraction/classification command or script, tokenization and deduplication rules, and results sufficient to reproduce the 369/271/86/12 counts.
2. **Separate actual Markdown links from backticked citations and validate resolution in context** (`:12–22,51–54`). The described method scans backticks, not Markdown link syntax; independently scan Markdown links relative to each source document (and state if none were found). Do not treat a target as valid merely because it exists under any fallback directory: record the contextually justified base and ambiguous/unresolved cases, and qualify the zero-dead-path conclusion to the actual checked scope.
3. **Preserve the actual working-directory defect** (`:26–33,51–54`). The absent `memdio-rs/tests/test_native_python_byte_parity.py` is deliberately cited as a defect in the audit document, but the underlying recorded 07:46 command really specifies that nonexistent path when run from `memdio-rs/`. Explicitly distinguish the valid negative citation from that broken executable path; do not summarize it as simply no broken/dead paths. Keep presence distinct from successful replay.

## Verified

The listed fix2/toolchain raw files exist, the loop SHA-256 matches, and the 12 recorded input hashes pass read-only verification. A current scan found no inline Markdown links in the C12 glob and three named provenance documents; the current tree is larger than the reported capture. No source/evidence edits, Git mutation, tests or benchmarks were performed.

# REVIEW - work-p5-c12-l71-90-bm-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (branch phase5-parity). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** phase5-results/c12-rust-verification-loop.txt = 6,875 B / 107 LF-terminated lines (sha256 743c2444edc7f215...).
- **Lines 71-86 and 88-90:** the quoted text is byte-identical to live for those 19 lines (the output-detail block, the 7 test-result lines, machete, deny, the NATIVE BINDING header, the so_path line, size/mtime, build_id and wheel). Exact.

## Required change
1. **L87 is corrupted, not verbatim.** The report quotes #   d70bd1e9227e1c050398c1 lemmas: la biL deL lL la laLL deL l la lL l de l L la laSL deL la l l de la L la. Live L87 is #   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so - the full 64-hex sha256 and the .so path were replaced by a garbled 'lemmas:' fragment. Re-copy the line exactly (or read it in slices if a width limit truncates it).

## Why changes
One of the 20 quoted lines is not the file's content, so the block is not verbatim.

# REVIEW - work-p5-c16-l80-120-bd-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- The 33 quoted lines (L80-L112) are byte-identical to live, in order - the whole D2 entry and the start of D3 up to `memdio-rs/src/lib.rs:160-198 (ReedSolomonECC::decode):`.

## Required changes
1. **The quote stops at L112 instead of L120.** The task is L80-L120 (41 lines); the fenced block has 33. Missing are L113 (the `\u0060\u0060\u0060rust` fence) and L114-L120 (`let rest = data;`, `let mut out = Vec::with_capacity(rest.len());`, `let mut i = 0;`, `while rest.len() >= RS_NSYM {`, `    let block_end = if rest.len() >= RS_DATA_CHUNK + RS_NSYM {`, `        i + RS_DATA_CHUNK + RS_NSYM          // full 255-byte`, `    } else {`). Quote all 41 lines verbatim, nested fence included.
2. **The conclusion is therefore false as written.** "Lines 80-120 ... recorded verbatim" does not reproduce; correct it only after completing the quote.

## Why changes
Only 33 of the 41 assigned lines were quoted, so the deliverable is incomplete.

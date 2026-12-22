# Review — P5 C4 L1–14 BC (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c4-l1-14-bc-s26.md` (9,612 B; SHA-256
`7a2f4cb9b5ba29b97c9eddeaf906d932735c3f1e2a5d1f41e28cde126c0ca1ce`) against both raw evidence files,
all 28 quoted rows, and the complete per-line diff. The requested quotations are exact; four explanatory
statements need correction.

## Required changes

1. **Replace the incorrect size-delta explanation at `:25–27`.** Header differences on L1/L2/L8 are all
   byte-count-neutral (`0` → `1` at one character position). The one-byte whole-file delta comes from
   **L21**, as the report later states correctly at `:123–127`; it does not come from the command lines or
   self-referential L2 path. Remove the contradiction.

2. **Correct the L1 diff row at `:73` from `…(use_RUST=0)` to `…(USE_RUST=0)`.** Both source files use
   uppercase `USE_RUST`; only the final digit differs.

3. **Correct RUST1 L21's character count at `:121–122` from 17 to 18.** `12 passed in 9.34s` is **18
   characters**; RUST0's `12 passed in 14.66s` is 19. The stated one-character/one-byte difference remains
   correct.

4. **Restore the source spacing in the purported full kernel line at `:105–107`, or label it a paraphrase.**
   Live L12 contains `Fri Sep  4 09:10:14` with **two spaces between `Sep` and `4`**. The byte-exact L12
   table rows are correct; the later inline “full kernel line” currently drops one space.

## Independently verified

The RUST0/RUST1 files are respectively **2,818/2,817 B**, each **34 LF-terminated lines**, tracked and
clean, with the reported mtimes and SHA-256 prefixes `8787971e98844e41` / `8d94c63ba0a6a146`. Every L1–L14
table row in both sections matches source byte-for-byte. Em dashes occur on L1/L4/L11/L13, with two on L1.

The header differs only on L1/L2/L8, and L3–L7 plus L9–L14 are byte-identical. The whole files differ only
on those three header lines and L21. The duration strings explain the total size delta exactly. All other
command, interpreter, pytest, host, gate, and conclusion claims agree with the evidence.

No pytest/proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was written. `memdio search` succeeded.

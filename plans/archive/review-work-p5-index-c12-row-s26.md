# Review — P5 INDEX C12 row (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-index-c12-row-s26.md` (5,455 B; SHA-256
`c9dc7a552379bc18698c495256e71a07a10247e23d7cca5535fe822c5beab75f`) against the live INDEX,
canonical and predecessor C12 records, old raw logs, cited reviews, and Git state. The Rust project
guide was read first; no Rust command or test was run.

## Required changes

1. **Remove the false predecessor explanation at report `:65–68`.** The INDEX row does **not**
   describe the named 23,812-B `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` as a state
   “when those tools were unavailable.” That predecessor explicitly records fmt, clippy, test,
   machete, and deny all exiting 0 at `:10–15`, and has `C12-VERDICT=PASS` at `:27` and `:531`.
   The older tool-missing state is instead visible in `c12-raw-clippy.txt:3–5` and
   `c12-raw-machete-deny.txt:3–17`. Keep the correct finding that INDEX is stale relative to the
   current 07:46Z canonical record, but do not attribute its blocked status to the all-green
   predecessor.

2. **Correct the citation summary for `INDEX.md:52` at report `:21–22,:58–68` and the verdict
   recap.** Line 52 says **“Present but not green”** and lists **`fmt/clippy/machete/deny` tools not
   installed**; it does not literally say “BLOCKED,” and it includes fmt as well as the other three
   tools. Quote or paraphrase `:46` and `:52` separately/accurately, and include the stale fmt
   assertion when characterizing `:52`. This does not add a new mismatch category: current canonical
   `:63–69` still shows every required step passing.

## Independently verified

- INDEX `:22`, tracking `:5`, raw-file rows `:30–35`, `:46,:52,:63,:74,:82` match the cited text.
- The canonical artifact is **6,875 B / 107 lines**, SHA-256
  `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked and clean as blob
  `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`, mode 0644, mtime 07:46:33Z, last commit `dfdef82`.
  Both cited identity reviews agree at their stated lines.
- The 115-test arithmetic, separate 11-pass native parity result, header/version/host/command/UTC/
  exit citations, and all seven exit-0 rows reproduce. Current canonical `:73,:82–83,:107` supports
  the clippy/machete/deny details and final PASS.
- All six old raw-file sizes are exact: 299, 740, 3,601, 442, 25,155, and 835 bytes. The rerun
  checklist exists; the predecessor is 23,812 B as stated. The canonical file and all six raw files
  are tracked, so M2 is correct.

The two-mismatch conclusion remains sound after these citation corrections. No Cargo/Rustc
invocations, test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git
mutations were performed. Only this review file was written.

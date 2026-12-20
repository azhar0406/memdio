# Review — P5 C10 exit facts (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c10-exit-facts-s26.md` (SHA-256
`cf068b08c67ad0322ccc8386a98265102679cc637fb09fb47d8793e6640e0920`) against the live evidence,
input files, and shell behavior at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Required change

1. **Correct the Bash-versus-pipeline rationale (`:18`, and narrow the overbroad wording at `:38`).**
   Bash is required for the report's `PIPESTATUS`/array instrumentation, **not** because the proof
   command contains a pipeline. `/bin/sh` is dash here, and fresh direct dash checks reproduce
   `unnegated pipeline = 1` and `negated pipeline = 0`; pipelines and `!` work there. Dash instead
   rejects the array capture with status 2 and `Syntax error: "(" unexpected`, as the report correctly
   notes. Reword the heading/note to say that the **diagnostic status-capture block** needs Bash,
   while the criterion pipeline itself also runs under dash. The exit facts and conclusions otherwise
   remain unchanged.

## Independently verified

- `phase5-results/c10-no-pymc-grep.txt` is **447 B / 9 lines**, SHA-256
  `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, tracked and clean. Its
  command, tool version, exit marker, and output lines are accurately transcribed.
- The raw first `grep` exits **0** with exactly the two reported DSP-labelled matches at
  `PARITY.md:20` and `:46`. Filtering through `grep -v 'DSP'` produces no output with
  `PIPESTATUS = 0 1`; the negated proof pipeline exits **0**.
- Live `grep (GNU grep) 3.8` and `GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` match L3.
- The wording analysis is correct: the raw match set is nonempty, while the filtered match set is
  empty. The report properly treats L7's “found no matches” phrase as loose wording rather than an
  exit-code failure.

No other change is required. No source, evidence, plan input, or Git state was modified; no tests or
benchmarks ran. This review file is the only workspace file written by this review.

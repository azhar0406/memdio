# Review — P5 C10 last-line verification FIX (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c10-lastline-verify-fix-s26.md` (SHA-256
`7772f45ef6f8891f0b666924679c6d945f894c7819dcb738b122ed2695d773c5`) read-only against the live
 evidence, criterion, checklist, INDEX/proposed row, and prior C10 review at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- `phase5-results/c10-no-pymc-grep.txt` is the only top-level `c10*` evidence file: 447 B, nine
  newline-terminated lines, SHA-256
  `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, mtime
  2026-12-16T18:45:20Z. It is tracked, clean, committed in `dfdef82`, and the final snapshot manifest
  binds the same path/hash/size. Lines 1–5 contain the command/working directory, tool versions, host,
  and UTC timestamp; lines 7–9 contain exit 0 and the indented empty-output marker.
- I independently reproduced the command results without modifying files. The raw first grep exits 0
  and prints exactly the two cited DSP-only `PARITY.md` lines (20 and 46); the unnegated filtered
  pipeline exits 1 with no output; the criterion's negated pipeline exits 0 with no output/stderr.
  The glob expands to the four listed test files.
- `phase5-results/INDEX.md:20` remains stale about tracking and missing headers, while the proposed
  corrected row at `work-p5-index-update-proposal-fix-s24.md:252` and evidence-tree review RC-3 say
  the header is present. Withdrawing mandatory regeneration is supported.

## Required changes

1. **Remove or correct the reintroduced seven-field score** (`:35`, with `:28,73-87`). Command is
   already one of the four required fields, so “7/7 if command, exit code and output are also counted”
   is not a coherent extension of that four-field schema. The earlier expanded schema's additional
   fields were working directory, exit code, and output. D2 and the minimum fix set say to drop the
   invented seven-field score; simplest is to retain only the supported **4/4** result and delete the
   parenthetical.

2. **Narrow the false “every clause” INDEX assertion** (`:121-122`). In the live row, “Untracked” and
   “Missing tool version/host/UTC header” are stale, but “has command, empty output, exit 0” remains
   accurate. Say precisely which clauses are stale rather than declaring every clause after the status
   stale; this does not change the corrected PRESENT disposition.

3. **Substantiate or narrow the stdout/stderr compliance claim** (`:84-85`). Rerun-checklist §1 line
   42 requires capturing stdout **and stderr**. The evidence has one generic `Output:`/empty-output
   field and does not document that it represents a combined stdout/stderr capture. Recording exit and
   empty stdout alone does not prove that guidance was met. Either cite evidence that the output field
   is the combined capture or say that separate/combined stderr compliance is not established. Do not
   revive the withdrawn regeneration requirement merely to resolve this documentary overstatement.

4. **Carry forward the prior review's upstream-error qualification** (`:16-19,91-109,135-171`; prior
   `review-work-p5-c10-lastline-s26.md:8`). The report declares PASS without noting that shell `!`
   negates the whole pipeline and can mask an upstream grep error. Add that caveat and distinguish the
   historical recorded exit from the independently observed current result. The current observation
   can be stated precisely: raw grep exit 0/two DSP matches, filtered pipeline exit 1, no observed
   stderr, and negated criterion exit 0. Keep the conclusion scoped to the literal criterion and the
   DSP-filtered lines; do not infer a broader absence of every possible framing authority from `!`
   alone.

No source, evidence, decision, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.

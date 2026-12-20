# Review — P5 C9/C10/C11 grep re-run (session 26)

**Verdict: CHANGES_REQUESTED**

Read-only review of `plans/work-p5-greps-s26.md` against the live tree at `phase5-parity` / HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. I independently reran the three prescribed raw grep commands. Their reported raw exit codes (1), negated proof exits (0), and final outputs (empty) are correct at this HEAD. C11 is correctly marked partial because the parity-test half was not run.

## Required corrections

1. **Fix the criteria-source line citation.** The header says the source is `plans/phase5-exit-criteria.md` lines 9, 10, 11. Those physical lines specify criteria 5–7; C9, C10 and C11 are at lines 13–15. Correct the citation. The report's later direct C11 citation to line 15 is accurate.

2. **Correct the explanation of the C10 raw output.** In § “Criterion 10 — no `_PyMC` authority”, lines 45–46 say the first grep “finds nothing.” It does not: it outputs two `_PyMC` matches in `PARITY.md` (lines 20 and 46), both containing `DSP`; the second `grep -v 'DSP'` filters both, leaving empty output and raw pipeline exit 1. The proof command and final empty result are correct, but state the actual pipeline stages and output so the evidence does not falsely imply `_PyMC` is absent from the searched inputs.

3. **Substantiate the operand-resolution claim.** § Scope note says raw exits 1 (never 2) confirm every referenced file exists. Exit 1 alone means no matching lines, not proof of operand existence. Record the separate path/glob check (or list the glob expansion and existence checks) as the basis. I verified live that the four `tests/test_*parity*.py` paths and all explicit operands exist; this is a reporting/evidence correction, not a failing grep.

4. **Remove or substantiate “Environment (matches s25).”** The session-25 comparison report `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` does not record the grep, Bash, Debian, or kernel versions, so it cannot support the claim of a match. Either cite contemporaneous session-25 environment evidence or label the § header as the current session-26 environment only. The reported current GNU grep 3.8, Bash 5.2.15, Debian 12 and kernel data are consistent with this live environment.

5. **Correct the claim that all three checks reproduce s25 unchanged.** Existing s25 report records C10 raw *pipeline* exit 1 and empty filtered output, but does not state that the inner `_PyMC` grep found no matches; current output has two matches. If “unchanged” refers only to the same final pipeline result, say so explicitly and don't claim the inner-stage behavior was reproduced. C9/C11 exits and C10 final filtered result otherwise agree.

## Verification record

- Criteria authority: `plans/phase5-exit-criteria.md` lines 13–15; scope decision for C9 is `decisions.md` lines 161–162.
- C9 command: four glob-expanded parity test files plus the explicit files all exist; raw grep exit 1, no matches; `! grep` exit 0.
- C10 command: raw first grep emits two `PARITY.md` lines (20, 46); filtered pipeline emits no output and exits 1; `!` pipeline exits 0. No `pipefail` is enabled in the invoked shell. This result proves no remaining non-DSP `_PyMC` line under the specified pipeline, not absence of `_PyMC` from all searched files.
- C11 command: raw grep exit 1, no matches; `! grep` exit 0. This verifies only the grep half; no tests/build/benchmark was run.
- Branch and HEAD match the report. Relevant grep operands and criteria files are unmodified; no source or Git mutations and no benchmarks were performed. Only this review file was written.

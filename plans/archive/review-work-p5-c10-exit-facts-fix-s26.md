# Review — P5 C10 exit facts fix (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct or provide the exact invocation for the dash parameter-expansion claim at `plans/work-p5-c10-exit-facts-fix-s26.md:45`. `dash -c 'echo "${PIPESTATUS[0]}"'` fails with `Bad substitution`, exit 2; a literal is printed only if expansion is suppressed, for example by single quoting.
2. Make the command record reproducible (`:22–26,38–47,59–72`). The listed Bash commands contain literal ellipses, and the listed dash commands search only `PARITY.md`, not the full criterion operand set. Supply the actual complete commands or label the examples as abbreviated; substantiate the claim that the full criterion command was checked under dash.

## Verified

The prior review's Bash-versus-pipeline correction is addressed. Independent checks of the full operand set produced Bash stage statuses 0/1 and dash pipeline/proof exits 1/0. No source or Git state was changed; no tests or benchmarks were run.

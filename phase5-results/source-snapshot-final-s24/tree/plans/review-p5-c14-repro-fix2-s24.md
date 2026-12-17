# Review — P5 C14 repro fix 2 (s24)

**Verdict: APPROVED.** Dev addressed both required changes of
`plans/review-p5-c14-command-repro-s23.md`: the authoritative check now has an honest two-part
scope with durable, self-contained reproduction, and the checklist CLI-assertion gap is accurately
characterized and covered by the new Part A.

## Required changes — verified

1. **Reproducible check with accurate scope.** The report splits the check into Part A (CLI
   contract) and Part B (four fixtures + independent re-aggregation), each with its own recorded
   exit and an explicit conjunction verdict — no longer one script's exit pretending to cover both.
   Both scripts are embedded in full in the report, so nothing depends on a `/tmp` file surviving.
   `python`-not-found is labelled an environment fact (exit 127) rather than a fixture failure;
   re-checked live: `python` absent, `python … --help` → rc 127, `python3` → rc 0.
2. **Checklist CLI assertion.** Finding 2's remaining gap (option list + `aggregate` rejection)
   is asserted in Part A: exactly the ten documented options (verified live — help lists precisely
   `--host --workload --rounds --seed --gate-dir --workdir --attestation --out --dry-run
   --selftest` plus `--help`, no extras), and `aggregate` is rejected with rc 2 and
   `unrecognized arguments: aggregate` (re-checked live). The report honestly states the checklist
   file itself was **not** edited (different owner) and flags the hard-coded `uv run python`
   command-label metadata caveat. Checklist sha256 `1b37e275…` / 268 lines match the recorded
   values.

## Independently rerun (read-only, extracted from the report)

- Part A as written: `PART_A_EXIT=0`; JSON shows `help_exit 0`, `aggregate_exit 2`,
  `missing []`, `unexpected []`, `verdict PASS`, executable `.venv/bin/python`.
- Part B as written: `PART_B_EXIT=0`; 4/4 fixtures, `round_docs: 5` each, 8/8 checks true each
  (including `regenerated == committed`), `failures []`, `verdict PASS`.
- Part B is genuinely independent: it re-reads the five per-round docs and recomputes
  `run_repeats.aggregate(...)["workloads"][wl]["accuracy"]`, comparing with `==` to the committed
  block — matching the report's description.
- The report's "eight checks" wording counts the flat-field absence plus the seven criterion-14
  predicates; criterion 14 text ("seven checks to PASS") is satisfied by the seven field checks
  with the flat-absence assertion as an extra. Consistent, not a discrepancy.

## Scope compliance

Read-only outside the report; no benchmark; no source/fixture/checklist/evidence edit; no git
mutation. Forward-fix style (S23 reports preserved) is appropriate.

*Minor observation (non-blocking): Part A's `> /tmp/opencode/c14_cli.json` redirect still writes a
temp file, but it is an output capture, not a dependency of the reproduction — the script itself
is durable.*

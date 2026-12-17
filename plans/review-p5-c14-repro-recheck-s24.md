# Review — P5 C14 repro re-check (session 24)

**Verdict: CHANGES_REQUESTED.** The live fixture data still satisfies criterion 14 when checked against the actual five round documents, and the CLI outputs match expected values. However, the re-check does not currently provide the claimed runnable/authoritative reproduction: its embedded Part B uses literal placeholder paths that crash, and Part A can report exit 0 even if its own assertions fail.

## Required changes

1. **Make Part B runnable and fail closed** (§2, lines 87–135). The `rpaths` arrays contain one real `r01` path followed by literal strings `".../r02.json"` through `".../r05.json"`. These resolve as `/home/node/work/memdio/.../r02.json`, which do not exist. I ran the embedded code verbatim: it exits 1 with `FileNotFoundError` before producing the claimed JSON or `PART_B_EXIT=0`. Replace the placeholders with actual round paths or generate them with a glob, assert exactly five distinct round docs per fixture, then execute the corrected full script and record its actual result. Do not retain the current successful Part B claim until that reproduction succeeds.

2. **Make Part A's process exit reflect the assertions** (§1, lines 29–60). The script accumulates failures and prints `verdict: FAIL` when an assertion fails, but it never calls `sys.exit(1)` for that state. Therefore the following `echo "PART_A_EXIT=$?"` can report 0 despite a failing verdict. Add an explicit nonzero exit when `fail` is nonempty, and verify both the real PASS path and, if practical, a controlled assertion-failure path. The current live values themselves match expectations (`--help` rc 0; `aggregate` rc 2 with the expected rejection; no missing/unexpected options), but the exit is not a trustworthy gate as written.

## Independent verification

- Read `plans/phase5-exit-criteria.md:18`: criterion 14 requires all seven specified accuracy predicates, the nested field shape/no flat `decode_errors_total`, and exact equality of regenerated and committed accuracy for all four aggregates; each has five round files.
- Independently checked the four live aggregates against their actual five round documents using `run_repeats.aggregate`: all four have 8/8 true (seven criterion checks plus flat-field absence), and regenerated accuracy equals committed accuracy.
- The CLI contract currently measures correctly with `/usr/bin/python3`: help rc 0; aggregate rc 2; no missing or unexpected documented flags; expected `unrecognized arguments: aggregate` is present.
- `phase5-results/c14-phase4-schema-fixture.json` exists at 9,403 bytes. The rerun checklist currently has the recorded SHA-256 `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`; checklist CLI coverage remains a separate known gap, not fixed by this recheck.
- The prior `plans/review-p5-c14-repro-fix2-s24.md` approval remains valid for the fix2 report as reviewed. It does not validate the new, defective embedded re-check scripts.

Read-only review; no fixture, source, checklist, or evidence files were changed. No benchmark was run.

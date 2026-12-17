# R2 review — promotion-command validation fixes (developer 902911fe)

Verdict: **CHANGES_REQUESTED** — C1 and C2 are correctly fixed in the body, but the
retracted C1 constraint survives verbatim in the Findings summary (line 94), so the
document still contradicts itself on the one point C1 was raised to remove.

Reviewed: `.cao-tasks/20261212-phase4/promotion-commands-check.md`
Prior review: `plans/review-phase4-promotion-commands-902911fe-20261212.md`
Method: independent re-execution in a temp shadow under the approved temp dir,
removed afterwards. No source or artifact was modified by this review.

## C1 — fixed in the body, confirmed by re-execution

- Line 35 now reads: "No `PYTHONPATH` or particular working directory is required:
  `compose_parity.helpers()` adds the script directory to `sys.path` before importing
  `run_repeats.py`." The false "run from `memdio-rs/bench` or set `PYTHONPATH=…`"
  sentence is gone, and the `PYTHONPATH=` prefix is gone from the command block
  (lines 40–45).
- Line 56 records "No `PYTHONPATH` was set for the composer."
- Independently reproduced from the repo root with `env -u PYTHONPATH`: exit **0**,
  exactly 4 `wrote …` lines, both Markdown files carrying
  `- hosts shown as MISSING: a37`. Matches the report's rerun outputs (lines 79–83).

## C2 — fixed, and the layout claim is accurate

- The report now states the outputs land at `<out-dir>/results/<workload>/`
  (`postfix-parity-summary.md`, `postfix-parity-crosshost.json`).
- It correctly draws the consequence: `--out-dir phase4-results/composed` produces
  `phase4-results/composed/results/{short,long}/`, which does **not** match P6's
  evidence location `phase4-results/composed/{short,long}/`, and no `--out-dir`
  value removes the literal `results/` component.
  Verified against the tool: `compose_parity.py:427` builds
  `Path(args.out_dir) / "results" / wl`; the docstring (line 25) and `--cell` help
  (line 375) say the same. My run produced exactly
  `<stage>/results/{short,long}/{postfix-parity-summary.md,postfix-parity-crosshost.json}`.
- It prescribes the staging + copy step and ties it to the existing convention in
  `phase4-results/compose-run.md`, and explicitly notes the copy was not performed
  in this read-only check. That closes C2.

## N1 — adopted

Findings summary line 92 now says long "only becomes clean after **all seven**
`results/long/` paths are regenerated", and the rerun section (lines 64–67) labels the
long manifest as all-seven-regenerated. Re-verified: short `7 OK, 0 FAIL, 7 total`
exit 0; long with all 7 entries rewritten `7 OK, 0 FAIL, 7 total` exit 0.

## Required change

### R2-C1. Delete the leftover import constraint in the Findings summary (line 94)

Line 94 still reads:

> P6: … use explicit four-cell `--cell HOST:WORKLOAD:FILE` args, required `--out-dir`,
> **and ensure `run_repeats.py` is importable**. …

This is the retracted C1 requirement restated as an action item, and it directly
contradicts line 35 of the same file. Because the Findings summary is the section a
reader lifts into the promotion plan, leaving it here re-introduces exactly the false
constraint C1 removed.

Fix: drop the clause, or replace it with a statement that needs no operator action,
e.g. "`run_repeats.py` is located automatically by `helpers()`; no `PYTHONPATH` or
cwd setup is needed". No other change is required for C1/C2 — the body is correct.

## Non-blocking nits (fix opportunistically, not gating)

- N2. Line 40 has a stray leading space before `.venv/bin/python` inside the fenced
  block. Harmless (I extracted lines 40–45 verbatim, substituted the placeholders and
  ran them: exit 0, 4 outputs), but it should be flush-left like the sibling block at
  line 71.
- N3. Shadow-directory naming is inconsistent: line 5 says everything lived under
  `.cao-tasks/20261212-phase4/.promotion-shadow/`, while the rerun transcripts
  (lines 61, 67, 80–83) show `.../.promotion-review-shadow/…`. Neither directory
  exists now (cleanup confirmed, no leftovers anywhere in the repo), so this is a
  provenance-wording mismatch only — pick one name and use it in both places.

## Integrity

- `phase4-results/mac`: 57 files, sha256 identical before and after my re-execution.
- No writes to `phase4-results/composed/`; the report's decision not to run the copy
  step is respected and correct for a read-only check.
- All shadows I created were deleted; none remain.
- memdio: findings stored as `fc3969a4-622b-404f-864e-3870a86073bb`.

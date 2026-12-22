# P5-C14 REPRO FIX (session 23)

**Task:** apply the required changes from `plans/review-p5-c14-command-repro-s23.md`
to `plans/work-p5-c14-command-check-s23.md` only. Read-only otherwise. No git
mutating commands. HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, branch
`phase5-parity`. Date 2026-12-17 (UTC).

## Required change 1 - durable, accurately scoped reproduction

- The report's row 6 used to call `/tmp/opencode/c14_check.py` "CLI + four
  fixtures". That script never ran the CLI. The row now says "fixture/reaggregation
  script", with a scope note, and its measured result is unchanged (exit 0).
- Added §A: a complete, self-contained heredoc (also saved as
  `/tmp/opencode/c14_repro.py`, sha256 `03570d9f…f49df`) that runs the CLI
  steps and the four fixtures in one script and records each subprocess exit
  inside its JSON.
- Exact invocation: `PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'` from the repo
  root. Measured: shell exit **0**, empty stderr, output JSON sha256
  `62da509f…435c`, `verdict PASS`, `failures []`.
- Recorded exits: `--help` 0; `run_repeats.py aggregate` 2 with
  `error: unrecognized arguments: aggregate`; option contract missing `[]`,
  unexpected `[]`; 4/4 fixtures PASS (5 round docs each, all 8 assertions true,
  including exact re-aggregation equality).

## Required change 2 - checklist CLI assertion

`plans/work-p5-rerun-checklist-s23.md` (sha256 `1b37e275…acd7`) §7:
- Fixed already: fixture path is `workloads.<short|long>.accuracy` and the flat
  field absence is checked.
- Still missing: assertion of the ten-option list and the rejection of an
  `aggregate` invocation. Both are verified in §A of the report. §B of the
  report records the gap. The checklist file itself was not edited (outside
  this task's file scope; it is owned by another task).
- Metadata caveat recorded: the §7 JSON `command` label is hard-coded as
  `uv run python …`. When the body runs under `python3`, the `executable` field
  (`/usr/bin/python3`) and `cli_contract.command` record the actual invocation.
  Both variants were run: literal `uv run python` (exit 0,
  `executable` `.venv/bin/python`) and `python3` (exit 0, `/usr/bin/python3`).

## Preserved environment-specific observation

`python` is not on PATH here (exit 127, `/usr/bin/sh: python: not found`), so
the fixture's recorded `python memdio-rs/bench/run_repeats.py --help` string is
not literally reproducible on this host. `python3` reproduces it with exit 0.
This is an environment fact, not a fixture-assertion failure.

## Files changed

- `plans/work-p5-c14-command-check-s23.md` (edited: rows 6-9 plus scope note,
  verdict item 4, new §A and §B).
- `plans/work-p5-c14-repro-fix-s23.md` (this report).

No source, fixture, or evidence file was edited.

# Work — Phase 6 C3 link checker with strict and archive-warn modes (s34, developer B)

**User ruling (2026-12-19, final):** keep cited evidence in place; archive the rest with `git mv`; `FAIL=0` on live docs; `WARN` allowed into the archive; C3 creates `plans/README.md`; **nothing moves until the user signs the manifest**. No `git mv`, rename, delete, stage, commit, push.

**Goal:** build the C3 link checker with two modes, `strict` and `archive-warn`, plus tests and a recorded test run.

**Output files (create/edit only these):**
- `scripts/c3_link_gate.py` (new script, Python 3 stdlib only, executable/CLI)
- `tests/test_c3_link_gate.py` (new tests)
- `plans/work-p6-c3-link-checker-s34.md` (short report, <=80 lines: commands, outputs, exit codes, limitations)
- Test-run JSON/log output under `/home/node/tmp/opencode/c3-link-gate-s34/` (outside repo; e.g. `strict.json`, `archive-warn.json`).

## Requirements
1. **Root/reuse:** `--root` parameter defaulting to `git rev-parse --show-toplevel`; deterministic; read-only over repo. Reuse the repo's sanctioned parser/resolution semantics in `scripts/check_relative_links.py` (import/call its parsing; do not duplicate a divergent resolver, and do not edit the existing script/tests unless strictly required and reported).
2. **Modes:**
   - `--mode strict`: strict gate — exit 0 only when there are no FAIL and no WARN entries; nonzero (documented code, e.g. 2) otherwise; report OK/WARN/FAIL counts. This preserves the strict absolute gate.
   - `--mode archive-warn`: apply the user's ruling — non-archive/live docs must have **FAIL=0** (any live FAIL => nonzero exit); broken/archive warnings in files classified `ARCHIVE CANDIDATE` (or under `plans/archive/`) are reported as allowed archive WARNs, not failures; exit 0 when live FAIL=0. Determine archive membership from `--manifest plans/c3-archive-manifest.json` (disposition `ARCHIVE CANDIDATE`; KEEP LIVE/DEFER are live) when supplied, and also accept already-archived paths under `plans/archive/`; document precedence. Print separate counts: live FAIL, archive issues downgraded to WARN, total OK/WARN/FAIL.
   - Optional `--json <path>` writes machine-readable results (mode, root, totals, live/archive split, finding list summary); `--help` documents both modes and exit codes. Keep exit semantics explicit.
3. **Tests:** cover with temp fixtures: strict fails on WARN; strict fails on FAIL; archive-warn exits 0 when only archive-doc links are broken (downgraded WARN); archive-warn exits nonzero when a live doc has a FAIL; manifest-based classification works; already-archived path handled. Tests must not touch repo files.
4. **Acceptance test run (record full commands + outputs/exit codes in report):**
   - `python3 -m py_compile scripts/c3_link_gate.py`
   - `PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q tests/test_c3_link_gate.py`
   - `python3 scripts/c3_link_gate.py --root . --mode strict --json /home/node/tmp/opencode/c3-link-gate-s34/strict.json; echo "exit=$?"` (record truthful exit maybe nonzero due baseline; do not force exit 0)
   - `python3 scripts/c3_link_gate.py --root . --mode archive-warn --manifest plans/c3-archive-manifest.json --json /home/node/tmp/opencode/c3-link-gate-s34/archive-warn.json; echo "exit=$?"` (record exit and counts; should show live FAIL=0 with archive issues allowed; report any discrepancy precisely)
   - Confirm no moves: `git status --porcelain -- plans | rg -v '^\\?\\?' | head` empty / no renames/deletes; `plans/README.md` untouched by you.

**Report:** `plans/work-p6-c3-link-checker-s34.md` with script/tests paths, mode semantics, commands+exit codes+counts, file hashes, limitations, confirmation no moves/edits to other files. Reply done with one-line summary + report path (or blocked with predicate).

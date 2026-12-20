# Work v2 — Phase 6 C3 link checker with strict and archive-warn modes (s34, developer B)

(Supersedes/continues `plans/work-p6-c3-link-checker-s34.md`; the earlier attempt produced no script.)

**User ruling (2026-12-19):** keep cited evidence in place; archive rest with `git mv`; `FAIL=0` on live docs;
`WARN` allowed into archive; **nothing moves until the user signs the manifest.** No `git mv`, rename, delete,
stage, commit, push.

**Outputs (only these; report path is distinct from this task):**
- `scripts/c3_link_gate.py` (new, Python 3 stdlib only, CLI)
- `tests/test_c3_link_gate.py` (new tests)
- `plans/report-p6-c3-link-checker-s34.md` (short report <=80 lines: commands, outputs, exit codes, hashes, limitations)
- Test-run outputs under `/home/node/tmp/opencode/c3-link-gate-s34/` (outside repo): `strict.json`, `archive-warn.json`.

## Requirements
1. `--root` defaulting to `git rev-parse --show-toplevel`; deterministic, read-only. Reuse the repo's sanctioned
   parser/resolution semantics from `scripts/check_relative_links.py` (import it; do not create a divergent resolver;
   do not edit the existing script/tests).
2. Modes:
   - `--mode strict`: exit 0 only if no FAIL and no WARN; nonzero otherwise (document code, e.g. 2); print OK/WARN/FAIL.
   - `--mode archive-warn` per user ruling: live/non-archive docs must have **FAIL=0** (any live FAIL => nonzero exit);
     broken links in files classified `ARCHIVE CANDIDATE` by `--manifest plans/c3-archive-manifest.json` (and any path
     under `plans/archive/`) are reported as allowed archive WARNs, not failures; exit 0 when live FAIL=0. Document
     precedence (manifest disposition vs archive path); print separate live FAIL and archive-downgraded WARN counts;
     totals OK/WARN/FAIL.
   - Optional `--json <path>`; `--help` documents both modes and exit codes.
3. Tests (temp fixtures only, do not touch repo files): strict fails on WARN; strict fails on FAIL; archive-warn exits 0
   when only archive-doc links are broken (downgraded WARN); archive-warn exits nonzero when a live doc has FAIL;
   manifest-based classification works; already-archived path handled.
4. Acceptance run (record truthful commands + exit codes + counts; do NOT force exit 0):
   - `python3 -m py_compile scripts/c3_link_gate.py`
   - `PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q tests/test_c3_link_gate.py`
   - `python3 scripts/c3_link_gate.py --root . --mode strict --json /home/node/tmp/opencode/c3-link-gate-s34/strict.json; echo "exit=$?"`
     (script is `scripts/c3_link_gate.py`)
   - `python3 scripts/c3_link_gate.py --root . --mode archive-warn --manifest plans/c3-archive-manifest.json --json /home/node/tmp/opencode/c3-link-gate-s34/archive-warn.json; echo "exit=$?"`
   - Confirm no moves: `git status --porcelain -- plans | rg -v '^\?\?' | head` empty / no renames/deletes; `plans/archive/` unchanged.

Reply done with summary + report path (or blocked with failing predicate). No secrets.

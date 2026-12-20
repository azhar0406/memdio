# Fix — Phase 6 C3 link checker reviewer CHANGES_REQUESTED (s34, developer B)

Reviewer `bc2c64bc` returned CHANGES_REQUESTED in `plans/review-p6-c3-link-checker-v2-s34.md`. Only edit
`scripts/c3_link_gate.py`, `tests/test_c3_link_gate.py`, and the report `plans/report-p6-c3-link-checker-s34.md`.
Do NOT edit manifest/other plans/source. No moves/renames/deletes/stage/commit/push.

**Required changes:**
1. **Fix native-WARN source attribution in archive-warn mode** (`scripts/c3_link_gate.py:149-151`). Currently
   `live_warn = result.warn` counts all native warnings, including archived sources. Classify native WARN
   findings by source like FAILs: `live_warn` counts only non-archive sources; native archive WARNs and
   downgraded archive FAILs are represented as archive warnings (add separate archive-native count if needed);
   preserve exit rule (live WARN alone does not fail archive-warn), total WARN accounting, physical-path
   precedence. Add tests for native archive-source WARN and native live-source WARN (plus manifest-classified
   archive coverage if a separate archive-native count is introduced).
2. **Record actual pytest environment** in report: the claimed command failed in reviewer's env (9 errors;
   pytest tmp dir owned node:node vs root). Use/record the working environment:
   ```bash
   mkdir -p /home/node/tmp/opencode/c3-link-gate-review-s34/tmp
   TMPDIR=/home/node/tmp/opencode/c3-link-gate-review-s34/tmp PATH="$PWD/.venv/bin:$PATH" \
     .venv/bin/python -m pytest -q tests/test_c3_link_gate.py
   ```
   Update report with the actual override/command and truthful results (or record both error and corrected command).
3. **Resolve contradictory `--manifest` contract** in report: `--manifest` is optional but needed for
   manifest-based `ARCHIVE CANDIDATE` downgrades; without it (or unreadable) those rows are not downgraded and
   broken non-physical-archive links remain live FAILs; physical `plans/archive/` handling still applies.
   Remove "required for archive-warn" contradiction; no CLI tightening requested.

**Acceptance:** `python3 -m py_compile scripts/c3_link_gate.py`; run tests with recorded TMPDIR env (all pass);
re-run both acceptance commands with truthful outputs/exit codes/counts and update `plans/report-p6-c3-link-checker-s34.md`
(hashes/commands/env); no moves/renames/deletes (`git status --porcelain -- plans` excluding `??` empty;
`plans/archive/` unchanged). Reply done with summary + report path (or blocked with predicate). No secrets.

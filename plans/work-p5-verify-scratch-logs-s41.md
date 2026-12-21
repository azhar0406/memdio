# Work: phase5_verify.sh default logs to scratch dir outside repo

Phase: s41 — maintenance. Only `scripts/phase5_verify.sh` edited; new report
`plans/work-p5-verify-scratch-logs-s41.md`. No commits/push/tag. Nothing under
`phase5-results/` touched.

## Summary of change
The script wrote its four produced evidence files into `phase5-results/` on
every run. Added an optional `--update-evidence` flag plus an `OUT_EVID`
destination variable:
- **Default (no flag):** the four produced logs go to a scratch dir outside the
  repo, `${TMPDIR:-/tmp}/phase5-verify-logs` (created if missing). Nothing under
  `phase5-results/` is written/modified/deleted.
- **`--update-evidence`:** the four logs go into `phase5-results/` with the
  exact original filenames.
- **Unknown flags:** ignored with a stderr warning; never trigger an update.

## Edit (minimal, consistent with existing style)
1. After `EVID=phase5-results`, parse `"$@"`: set `UPDATE_EVIDENCE=1` only for
   `--update-evidence`; warn+ignore anything else. Then set
   `OUT_EVID="$EVID"` if updating, else `OUT_EVID="${TMPDIR:-/tmp}/phase5-verify-logs"`.
   `mkdir -p "$EVID"` and `mkdir -p "$OUT_EVID"` both run.
2. Rewired the four *written* artifacts from `$EVID/...` to `$OUT_EVID/...`:
   `c8-native-green-run.txt`, `c8-red-leg-scratch-venv.txt`,
   `c12-rust-verification-loop.txt`, `c14-phase4-schema-fixture.json`.
   The two *read-only* artifacts `c13-parity-ci-run.json` and
   `c16-divergence-review.md` keep referencing `$EVID` unchanged.

## Default log dir / filenames (scratch, outside repo)
`$OUT_EVID = ${TMPDIR:-/tmp}/phase5-verify-logs`
- c8-native-green-run.txt
- c8-red-leg-scratch-venv.txt
- c12-rust-verification-loop.txt
- c14-phase4-schema-fixture.json

## --update-evidence mapping (into phase5-results/ with original names)
- c8-native-green-run.txt
- c8-red-leg-scratch-venv.txt
- c12-rust-verification-loop.txt
- c14-phase4-schema-fixture.json

## Steps 1–16 preserved
Unchanged. Same commands, same order, same PASS/FAIL logic, same exit/result
behavior. Only the log destination changed. Default run still ends with
`RESULT: PASS` on the verified path (criterion 13 remains EXTERNAL-PENDING, as
before).

## Acceptance evidence (UTC, exit codes)
- `bash -n scripts/phase5_verify.sh` → rc 0.
- Default run (no flag):
  `bash scripts/phase5_verify.sh`  START 2026-12-21T03:48:15Z END 2026-12-21T03:48:57Z, EXIT 0.
  Final line: `RESULT: PASS (all executed steps green; 1 exit criteria NOT PROVEN, see list)`.
  Four logs written to `/home/node/tmp/phase5-verify-logs/` (TMPDIR set on host).
- `--update-evidence` path: not run against the repo. Verified by inspection of
  the edited artifact definitions and an isolated probe (`awk`-extract of the
  arg-parse block run under `set --` with each arg set, in temp dirs outside the
  repo). Result: default → scratch; `--update-evidence` → `phase5-results/<orig
  names>`; `--bogus` → scratch + warning.
- `git diff --check` → rc 0.
- `git status --short -- phase5-results/` → empty (unchanged/clean).

## Files changed by this work
- `scripts/phase5_verify.sh` (modified — the only repo file changed).
- `plans/work-p5-verify-scratch-logs-s41.md` (new report).
Pre-existing unrelated entries remain untouched: `status.md` (modified), and
untracked `tmp/`, `plans/work-p5-c15-rerun-s27.txt`,
`plans/work-p6-c7-release-cut-read-s34.md`, `plans/work-p6-c7-release-cut-task-s34.md`.

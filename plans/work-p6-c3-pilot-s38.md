# Work — C3 archive move PILOT-100 on local branch phase6-archive (s38, developer)

Signed manifest: `plans/c3-archive-manifest.json` SHA-256
`bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`
(6034 rows; KEEP LIVE 2717 / ARCHIVE CANDIDATE 3308 / DEFER 9).
User order (decisions.md s35): pre-move held rows NOT moved; then move remaining
ARCHIVE candidates on LOCAL branch `phase6-archive`; pilot 100 first, then
`scripts/phase5_verify.sh` + link checker FAIL=0 on live docs; NO PUSH until user
sees diff stat.

PRECONDITIONS (verify and record; stop and report BLOCKED if any fails):
- Reviewer verdicts APPROVED for external-refs hold search and archive mover.
- Pre-move gate APPROVED; manifest SHA still equals the signed hash above.
- Current branch `phase5-parity` @ `ef144c1`; `phase6-archive` absent;
  `plans/archive/` contains only `CONSOLIDATION-SUMMARY.md`; no moves yet.

TASK (pilot only; DO NOT run `--apply --all`, do NOT commit or push):
1. Create local branch: `git checkout -b phase6-archive` (keep existing
   modified/untracked files; do not stash/discard anything). Record branch+HEAD.
2. Run mover dry-run and record summary JSON:
   `python3 scripts/c3_archive_move.py --dry-run --hold-json plans/c3-external-refs-s35.json`
   Confirm rows_archive=3308, held_skipped=279, eligible=3029, planned=3029, executed=0.
3. Run pilot: `python3 scripts/c3_archive_move.py --apply --limit 100 --hold-json plans/c3-external-refs-s35.json --log /home/node/tmp/opencode/c3-pilot-s38-log.json`
   (verify exact flags with `--help` first). Must exit 0; executed=100; errors=[].
4. Verify: `plans/archive/` has CONSOLIDATION-SUMMARY.md + 100 moved destinations;
   0 held rows moved; no source missing; `git status --short -- plans` + `git diff --stat HEAD`.
5. Run post-move checks in this order, recording exact exit codes and summary lines:
   - `bash scripts/phase5_verify.sh`
   - `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root . --json plans/after-pilot-link-report.json`
     (exit 0, live FAIL=0)
   - `python3 scripts/check_relative_links.py --root .`
   - the executed-move reconciliation snippet from `plans/work-p6-c3-postmove-checks-s38.md`
     (must report executed_dests=100 and exit 0)
6. Write `plans/work-p6-c3-pilot-s38-result.md` (<=80 lines, English): branch/HEAD,
   dry-run and apply JSON summaries, counts, check outputs/exit codes, diff stat,
   confirmation no commit/push and no held row moved.

SCOPE: only pilot-100 moves plus verification. Do NOT run `--apply --all`.
NO commit, NO push, NO tag. Do not edit manifest or existing plans/ files.
Report done with `cao-ctl report done`, one-line summary, and this result file as detail.

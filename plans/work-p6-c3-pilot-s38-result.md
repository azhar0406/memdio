# Work result — C3 archive move PILOT-100 (s38) — NO COMMIT/PUSH
Date: 2026-12-19 | Developer | Pilot-100 only; --apply --all NOT run.

## Preconditions (all PASS)
- Reviews APPROVED: external-refs (s38), archive-mover (s38-r2), pre-move gate (s35 result).
- Manifest SHA bfa34125…f1ab matches signed hash (unchanged).
- Started: phase5-parity @ ef144c1; phase6-archive absent; plans/archive/ only CONSOLIDATION-SUMMARY.md.

## Step 1 — Branch
- `git checkout -b phase6-archive` -> Switched to new branch phase6-archive.
- Branch: phase6-archive; HEAD: ef144c1a474c4feeef9eb176a3a04ad9555e45e9 (no commit).

## Step 2 — Dry-run
- `python3 scripts/c3_archive_move.py --dry-run --hold-json plans/c3-external-refs-s35.json`
- JSON: {"rows_archive":3308,"held_skipped":279,"eligible":3029,"planned":3029,"already_moved":0,"executed":0,"first_path":"plans/phase5-c16-truncation-companion-draft-s24.md","last_path":"plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md","errors":[]} exit=0.

## Step 3 — Pilot apply
- `python3 scripts/c3_archive_move.py --apply --limit 100 --hold-json plans/c3-external-refs-s35.json --log /home/node/tmp/opencode/c3-pilot-s38-log.json`
- JSON: {"rows_archive":3308,"held_skipped":279,"eligible":3029,"planned":100,"already_moved":0,"executed":100,"first_path":"plans/phase5-c16-truncation-companion-draft-s24.md","last_path":"plans/review-phase6-c6-execution-checklist-fix-s24.md","errors":[]} exit=0.
- Log: /home/node/tmp/opencode/c3-pilot-s38-log.json (executed=100).

## Step 4 — Verify moves
- plans/archive/ file count = 101 (100 moved + CONSOLIDATION-SUMMARY.md).
- 0 held rows moved; 0 sources still exist; 100/100 verified (src gone + dest exists).
- Breakdown: 96 tracked (staged R100 renames via git mv) + 4 untracked (mv).
- diff --stat HEAD -- plans: 96 files changed, 0 insertions(+), 0 deletions(-).

## Step 5 — Post-move checks (exact exit codes)
1. `bash scripts/phase5_verify.sh` (TMPDIR=/home/node/tmp/opencode/pytest-root for root-owned tmp):
   exit=0; RESULT: PASS (all executed steps green; criterion 13 CI evidence external-pending).
   (Initial exit=1 was environmental: pytest tmp_path /home/node/tmp/pytest-of-root owned by node not root; unrelated to moves.)
2. `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root . --json plans/after-pilot-link-report.json`:
   exit=2; OK=594 WARN=6 FAIL=386 live_fail=386 archive_downgraded_warn=6.
   Live-doc FAIL=0 on the 7 root live docs (README.md, docs/README.md, status.md, backlog.md,
   decisions.md, memdio-issues.md, rust-ai-tooling.md): 0 FAIL lines. The 386 LIVE FAILs are
   pre-existing (plans/ scratch docs + .pytest-tmp fixtures + .cao-tasks links); 0 moved files
   appear in the LIVE FAIL set -> pilot introduced NO new live failures.
3. `python3 scripts/check_relative_links.py --root .`: exit=2; OK=594 WARN=0 FAIL=392
   — IDENTICAL to pre-move baseline (exit=2 OK=594 WARN=0 FAIL=392). 0 moved files are FAIL sources.
4. Reconciliation snippet (manifest + mover log): `reconcile_ok executed_dests= 100` exit=0.

## No commit/push/tag
- HEAD unchanged (ef144c1); git log shows no new commit; phase6-archive has no upstream (no push).
- Manifest unedited; no existing plans file edited; only new report + plans/after-pilot-link-report.json written.

## Verdict
Pilot-100 complete: executed=100, errors=[], 0 held moved, live-doc FAIL=0, checks at/better
than baseline, reconcile executed_dests=100 exit0. NO --apply --all, NO commit/push/tag.

# Work — C3 archive move REMAINDER on local branch phase6-archive (s38, developer)

Signed manifest: `plans/c3-archive-manifest.json` SHA-256
`bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`.
User order (decisions.md s35): pilot 100 first, then `scripts/phase5_verify.sh` +
link checker FAIL=0 on live docs, then move the remainder on LOCAL branch
`phase6-archive`; NO PUSH until user sees diff stat.

PRECONDITIONS (verify and record; stop and report BLOCKED if any fails):
- Pilot-100 result `plans/work-p6-c3-pilot-s38-result.md` exists and pilot review APPROVED.
- Branch `phase6-archive` @ HEAD `ef144c1` (no commit); 100 pilot moves executed
  (`plans/archive/` has 101 files incl. CONSOLIDATION-SUMMARY.md);
  mover log `/home/node/tmp/opencode/c3-pilot-s38-log.json` has entry executed=100.
- Signed manifest SHA unchanged; no held row moved; no commit/push/tag yet.

TASK (remainder only; NO commit/push/tag):
1. Run remainder with the SAME log path (append):
   `python3 scripts/c3_archive_move.py --apply --all --hold-json plans/c3-external-refs-s35.json --log /home/node/tmp/opencode/c3-pilot-s38-log.json`
   Expect exit 0; summary: rows_archive=3308, held_skipped=279, eligible=3029,
   already_moved=100, executed=2929, errors=[]. Stop on any error and report.
2. Verify final tree: `plans/archive/` has 1 + 3029 = 3030 files
   (CONSOLIDATION-SUMMARY.md + 3029 moved); 279 held rows remain at their
   original paths; 0 archive sources missing unexpectedly; no dest collisions;
   no held row in plans/archive. Record `git diff --stat HEAD -- plans`
   (and `git status --short -- plans | head`) and archive file count.
3. Run post-move checks in this order, recording exact exit codes/output lines:
   - `TMPDIR=/home/node/tmp/opencode/pytest-root bash scripts/phase5_verify.sh`
   - `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root . --json plans/after-final-link-report.json`
     (record exit code, OK/WARN/FAIL/live_fail counts, and confirm FAIL=0 on the manifest live_docs: README.md, docs/README.md, status.md, backlog.md, decisions.md, memdio-issues.md, rust-ai-tooling.md)
   - `python3 scripts/check_relative_links.py --root .`
   - reconciliation snippet from the latest `plans/work-p6-c3-postmove-checks-s38.md`
     using manifest + mover log (expect cumulative executed_dests=3029, exit 0;
     already_moved=100 must not create a mismatch).
4. Write `plans/work-p6-c3-remainder-s38-result.md` (<=90 lines, English): branch/HEAD,
   remainder JSON summary, counts (archive files, held remaining, moved total),
   exact check outputs/exit codes, diff stat, confirmation no commit/push/tag,
   no held row moved, and list/path of held rows summary (plans/c3-external-hold-list-s35.md).

SCOPE: remainder moves + verification only. NO commit, NO push, NO tag, no manifest edits.
Report done with one-line summary and result file as detail.

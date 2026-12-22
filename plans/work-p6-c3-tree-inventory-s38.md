# C3 tree inventory — untracked/modified vs signed manifest `plans/c3-archive-manifest.json`

Note: the signed manifest census recorded `untracked_count=50`; `git status` now shows **69 untracked + 2 modified** (12 files added after the manifest capture) → the manifest is slightly stale. No files were modified or deleted.

`M   decisions.md`                stray temp — working notes, not a manifest artifact
`M   status.md`                   stray temp — working notes, not a manifest artifact
`?? plans/c3-archive-manifest.json`  **manifest artifact** — the signed manifest itself (untracked, not yet committed)
`?? scripts/c3_classify_plans.py, scripts/c3_link_gate.py, tests/test_c3_link_gate.py`  plan — new C3 classifier/link-gate tooling & tests
`?? plans/work-p6-c3-* (22)`       plan — s34 C3 work tasks
`?? plans/review-p6-c3-* (12)`     plan — s34 C3 review artifacts
`?? plans/report-p6-c3-* (2)`      plan — s34 C3 report/readme drafts
`?? plans/work-p5-* (12)`          stray temp — earlier s27 scratch probes/runs
`?? plans/s33-worker-test.txt, plans/temp_c8_lines.txt, plans/verdict-tally-s26.txt`  stray temp — scratch output
`?? plans/work-p6-c7-*.md (2)`     plan — s34 release-cut tasks (C7, adjacent to C3)
`?? tmp_c4_*.txt, tmp_c8_red_60.txt` (root, 5)  stray temp — scratch text
`?? .memq-batch2.sh, .memq-pending.sh, .pytest-tmp/, memdio-rs-*head.*, "2026-12-18 09:30:44"`  stray temp — session/tmp cruft

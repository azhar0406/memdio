# Review — P6 link-check baseline live re-run 2 (s24)

**Verdict: CHANGES_REQUESTED** — one arithmetic error in the §3 per-class table. Everything else,
including the headline totals and the saved raw output, reproduces exactly.

## Verified

- **Headline totals reproduce.** The saved 08:21Z output
  (`/tmp/opencode/link-strict-live2.txt`, 102,772 B) begins
  `Scanned 2016 Markdown files, 872 relative link(s).` / `OK=528  WARN=0  FAIL=344`, exit **2** —
  exactly the report's §1 block. (My re-run minutes later gives 2039/890/531/0/359, exit 2: the
  +23 files / +18 links / +15 FAILs are new `plans/` files written after 08:21Z, e.g.
  `work-p5-master-evidence-index-s24.md` with 15 broken links — consistent drift, not a
  contradiction.)
- **§2 history table reproduces.** s23 baseline `392/218/132/0/86` exit 2
  (`phase6-link-baseline-s23.md:12`); s24 recheck `892/436/264/0/172` exit 2
  (`work-p6-link-baseline-recheck-s24.md:18–19`). The doubling explanation (snapshot trees nested
  inside each other) is confirmed: the final snapshot's `tree/` contains a full nested copy of the
  s24 snapshot.
- **§3 second table reproduces.** 85 `.cao-tasks` + 1 typo (`phase3-wheel极matrix.md`) = 86 per
  tree copy; **88 unique missing targets** overall — both match the saved output.
- **§4 per-file table reproduces.** `e6-verify-completion` 29, `release-cut-workflow` 25,
  `phase3-wheel-matrix` 14, `e6-acceptance-checklist` 9, `phase3-linux-targets` 4,
  `phase3-abi3-decision` 3, `phase3-remote-runbook-mac` 2 — total **86**, every value matching the
  live strict run.
- **§2 file-split claim reproduces.** `find phase5-results -name '*.md' | wc -l` = **1394** (the
  report's figure); `plans/` was 532 at 08:21Z (558 now). 1394 + 532 + root/other ≈ 2016 ✓.
- **§5 interpretation is sound:** the gate stays blocked (exit 0 needs FAIL=0), the snapshot
  failures are copies of the same historical failures, and no document was edited.

## Required change

1. **§3 per-class table, first row is wrong.** It says
   "inside `phase5-results/source-snapshot-final-s24/tree/…` — **258**". The final snapshot's tree
   contains **two** `plans/` directories (`tree/plans` and the nested
   `tree/phase5-results/source-snapshot-s24/tree/plans`), 86 failures each → **172**, not 258.
   The table's own rows then sum to 258 + 86 + 86 = **430 ≠ 344**, whereas 172 + 86 + 86 = **344**
   closes exactly. Fix the row to 172, or — better — show the four 86-failure locations
   explicitly (live `plans/`, `source-snapshot-s24/tree/plans`,
   `source-snapshot-final-s24/tree/plans`, and the nested
   `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans`), which also
   makes §2's nesting point concrete instead of implicit.

## Minor notes

- The report's §1 command (`.venv/bin/python scripts/check_relative_links.py …`) differs from the
  baseline's documented `python3 scripts/check_relative_links.py …`; both run the same script, but
  naming one canonical invocation would keep the baseline chain consistent.
- "…(344 BROKEN lines)…" elision in §1 is fine given the saved file, but the saved file is in
  `/tmp` (non-durable by the report's own admission); a one-line note that the durable copy is the
  report itself would close the loop.

*Read-only review; the checker was re-run once and the saved 08:21Z output re-parsed.*

# P5 evidence INDEX refresh — corrected command (s25)

**Purpose:** Correct the reproducible root-file tracking count command in
`plans/work-p5-index-refresh-s25.md` per `plans/review-work-p5-index-refresh-s25.md`.

**Mode:** Read-only correction note. Only this report file is written; no INDEX, source, evidence,
or other plan file is modified. No Git mutation, benchmark, or test is run. The review found the
underlying fact (37 tracked root files) correct; the defect was solely the command used to
reproduce it.

## Corrected command

Replace the incorrect command:

```bash
git ls-files phase5-results | grep -v '/' | wc -l      # 37 root files tracked
```

with this command, run from the repository root:

```bash
git ls-files phase5-results | sed 's|^phase5-results/||' | grep -v '/' | wc -l  # 37 root files tracked
```

`git ls-files phase5-results` emits repository-relative paths prefixed with `phase5-results/`.
The original `grep -v '/'` therefore removed every path and returned 0. The corrected `sed` first
strips that directory prefix; the following `grep -v '/'` then retains only direct children (no
remaining slash), which are the 37 tracked root files. Nested snapshot-tree paths still contain a
slash and are excluded.

## Verification basis and scope

The command correction follows the review's expressly accepted form
(`plans/review-work-p5-index-refresh-s25.md:18–20`). The review verified that the actual census is
37 root files, all tracked, alongside 8 directories and 2,310 tracked paths in total
(`:9–16`). This note does not execute Git commands or change the original report; the reviewed
root census and all other findings in `work-p5-index-refresh-s25.md` remain unchanged.

**Result:** One command-only correction supplied. The INDEX remains untouched; no other report
claim is changed by this fix.

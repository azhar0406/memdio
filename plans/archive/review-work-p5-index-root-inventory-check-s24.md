# Review — P5 INDEX root inventory check, s24

**Verdict: CHANGES_REQUESTED.** The report does not provide a reliable inventory or distinguish stale INDEX assertions from the actual evidence state.

## Required changes

1. **Replace the inventory with a reproducible, unique, timestamped root census** (`plans/work-p5-index-root-inventory-check-s24.md:5–129,162–166`). A directory cannot contain repeated identical child names; the repeated C12 rows and explanation are false, and most actual root entries are omitted. Record one row per entry, type and consistent stat size, with exact UTC/HEAD and concurrent-write caveats. At this review the root has 45 entries (37 files, 8 directories), not ~80; directory `stat` sizes are 4096 B, not recursive `du` sizes. Correct the MB/byte conversion: 35,134 B and 23,812 B are not 35.134 MB and 23.812 MB. Verify actual snapshot/amendment paths instead of claiming both snapshot directories contain the amendment or that the stable snapshot root directly contains the C12 raw directory.
2. **Recompute Git tracking and ignore status** (`:131–137,166–167`). `grep .gitignore phase5-results` is not an ignore check and `git ls-files` must be run and captured. At review all 37 root files are tracked; nested `.log` files include ignored entries. Distinguish top-level directory status from nested files, use `git ls-files` and `git check-ignore`/`git status --ignored` with precise scope, and avoid treating the older INDEX's historical tracked/untracked text as the present tree.
3. **Actually compare INDEX rows with live evidence** (`:139–160,168`). Explicitly quote or summarize each stale INDEX claim alongside current file presence and recorded evidence: C5/C6/C7 and the truncated C16 review exist; C13 JSON is absent; C9/C10/C15 have command/tool/host/UTC fields; current C12 raw results record zero exits for all five required tools. Presence is not criterion acceptance, and the historic 1.100.1 logs must remain immutable historical evidence rather than being rewritten to show 1.85.0. Distinguish absent expected macOS file from a missing header, retain C16 and C13 holds, and give concrete missing/extra INDEX paths rather than repeating INDEX assertions as facts.
4. **Remove the leaked tool-call fragment and unsafe action language** (`:171–174`). Deliver a complete read-only report; do not recommend deletion or mutation of historical evidence as an immediate action. Any INDEX update must be separately authorized and evidence-aware.

## Verified

At review, current root sizes, tracked files and ignored nested logs were checked read-only. The current C12 results TSV contains five required zero exits; C9/C10/C15 evidence files have the cited headers. No source/evidence edits, Git mutation, tests or benchmarks were performed.

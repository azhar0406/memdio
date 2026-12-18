# P6-README-LINK-COUNT-S25 — s25 (relative links count in README.md and docs/README.md)

**Mode:** READ-ONLY. Only this file was written. No source or evidence files edited, no git mutations.

## Files checked

| File | Path | Present at HEAD? | Tracked by git? | Relative markdown links found |
|---|---|---|---|---|
| Root README | `README.md` | Yes | Yes (`git ls-files README.md`) | 1 |
| docs/README.md | `docs/README.md` | **No** (not found anywhere under `.`, not a git-tracked file) | No | 0 |

## Counts of relative links (markdown `[text](url)` syntax)

- **`README.md`**: **1** occurrence.
  - Line 129: `Evaluated on [LongMemEval](https://github.com/xiaowu0162/LongMemEval) — 500 questions across 6 task types.`
  - URL: `https://github.com/xiaowu0162/LongMemEval`.
- **`docs/README.md`**: **0** (file absent; therefore no link references to count).

## Method
Parsed each file for lines matching the markdown link pattern `\[...\]\(URL...)`. For `README.md` only line 129 matched. `docs/README.md` does not exist at current HEAD, so zero links could be counted.

## Summary

- Total relative links across both files: **1**.
- The single link lives in the root `README.md` (Security → LongMemEval benchmark).
- `docs/README.md` is planned but not yet created; its creation would introduce the relative links it is meant to contain.

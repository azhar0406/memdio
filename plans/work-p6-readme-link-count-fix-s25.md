# P6-README-LINK-COUNT-S25 (FIX) — s25

**Task:** Address the four CHANGES_REQUESTED items in `plans/review-work-p6-readme-link-count-s25.md` against `plans/work-p6-readme-link-count-s25.md`.
**Mode:** Read-only. Only this report was written; no source, plan or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17T13:30Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## Files checked

| File | Path | Present at HEAD `e1b9066`? | Tracked by git? | Markdown links | Relative links |
|---|---|---|---|---|---|
| Root README | `README.md` | Yes | Yes | 1 | **0** |
| docs/README.md | `docs/README.md` | **No** | No | **n/a (file absent)** | **n/a (file absent)** |

Exact commands:
```bash
git rev-parse HEAD                                    # e1b9066412d4eb7e9ed3dc483d6f527803f186cb
git ls-files --error-unmatch README.md                 # succeeds
git ls-files --error-unmatch docs/README.md            # error: pathspec ... did not match
test -e docs/README.md                                 # fails (absent)
find . -name README.md -path '*docs*' -not -path './.git/*'   # no output
```

## Link count (corrected)

- **`README.md`: 1 Markdown link total, 0 relative links.**
  - Line 129 (section `## LongMemEval Benchmark`, heading at line 127): `Evaluated on [LongMemEval](https://github.com/xiaowu0162/LongMemEval) — 500 questions across 6 task types.`
  - Target `https://github.com/xiaowu0162/LongMemEval` is **external** (`https:` scheme), so `scripts/check_relative_links.py` skips it (`EXTERNAL_RE`). No other inline Markdown link exists in the file (`grep -nE '\[[^]]*\]\([^)]*\)' README.md` returns only line 129).
- **`docs/README.md`: not applicable — file absent.** There is no file to scan, which is different from scanning an existing empty file.

## Method (exact parser)

The repository checker's own parser was used: `scripts/check_relative_links.py` (inline-link regex plus `EXTERNAL_RE` skipping `https?:`/`mailto:`/etc.). It reports no relative target in the root README and no `README.md` finding at all. A direct `grep -nE '\[[^]]*\]\([^)]*\)' README.md` confirms the single link at line 129.

## Planned future content for `docs/README.md`

`docs/README.md` does not exist yet; it is **planned** content, not current. Per `plans/phase6-c1-execution-plan-draft-s24.md` §4 item 2 and Step 6/Step 7 (`:186–240`), its exact draft would add **6 relative Markdown links**: four into `docs/history/legacy-plans/` (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`) plus `../plans/phase-plan.md` and `../status.md`. These are described as planned, and depend on the planned C1 moves.

## Summary

- Root `README.md`: one Markdown link, external, in the LongMemEval Benchmark section; **zero relative links**.
- `docs/README.md`: absent, so link count is not applicable; its planned six relative links come from the C1 execution-plan draft.

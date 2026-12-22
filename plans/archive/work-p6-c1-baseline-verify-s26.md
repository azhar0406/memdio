# WORK — P6-C1 link-checker baseline verification (s26)

**Task:** verify the link-checker baseline counts in `plans/work-p6-c1-baseline-s26.md` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. The checker script
`scripts/check_relative_links.py` was executed with its default arguments; inspection of `main()`
(`:245–276`) confirms it writes only when `--json` is supplied, so this run had no side effect.
`PYTHONDONTWRITEBYTECODE=1` was set, so no bytecode was written. Output was captured under
`/tmp/opencode/` only. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark.

**Capture:** 2026-12-17T13:58:43Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Command and live output

Exact command from the source report (`:8`), run from the repo root:

```
python3 scripts/check_relative_links.py
```

Live stdout (first two lines, verbatim):

```
Scanned 2777 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
```

The script then printed `BROKEN:` and **359** detail lines (all `kind=link`); exit code **2**, which
is the documented result when broken links exist (`:274–275`). stderr was empty. The checker is
non-strict by default, so `WARN=0` would not by itself force exit 2 — the 359 FAILs do.

## 2. Count-by-count comparison

| Count | Source report (`work-p6-c1-baseline-s26.md:11–16`) | Live re-check | Result |
|---|---:|---:|---|
| Files Scanned | 2,634 | **2,777** | ⚠ **+143** (environment change, explained below) |
| Relative Links Found | 890 | **890** | ✅ exact |
| OK | 531 | **531** | ✅ exact |
| WARN | 0 | **0** | ✅ exact |
| FAIL | 359 | **359** | ✅ exact (359 `BROKEN:` detail lines confirm) |

Internal consistency holds: `531 + 0 + 359 = 890`.

**Explanation of the scanned-file delta.** The checker scans all Markdown files under the repo
root, including untracked files. The worktree currently contains **391 untracked `plans/*.md`**
files (concurrent agents' reports) versus far fewer when the baseline was captured; that growth
accounts for the +143 scanned files. Crucially, none of the newly added files contributed relative
link targets: the link total and all three status counts are unchanged. The delta is therefore a
change in the scanned population, **not** a change in link-checker results.

## 3. Scope and limits

- This re-ran the read-only checker; it did not fix links, edit files, or assess criterion
  acceptance. The 359 broken links remain outstanding (predominantly repeated snapshot copies of
  `plans/e6-verify-completion.md`, `plans/release-cut-workflow.md`,
  `plans/work-p5-master-evidence-index-s24.md`, etc. — 29 distinct source files).
- The counts are time-scoped to this worktree snapshot; the "Files Scanned" figure will keep moving
  as untracked reports are added, while the link-status counts are the stable baseline.
- Only tracked modification observed is the pre-existing `M status.md`; no Git state changed.

## 4. Verdict

**The baseline link counts reproduce exactly**: 890 relative links, OK 531 / WARN 0 / FAIL 359,
with exit 2 and 359 broken-link detail lines. Only the ancillary "Files Scanned" count differs
(2,634 → 2,777) due to newly added untracked Markdown files, which added no link targets. No
defect in the recorded link-checker results.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p6-c1-baseline-verify-s26.md` | created (this report) |

No other workspace file was created or changed.

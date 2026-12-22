# P6 C2 VOTE-PREP COUNT VERIFY (s24)

Read-only verification of the **vote-prep counts refresh** (`plans/work-p6-c2-vote-prep-counts-refresh-s24.md`) — re-running its own task description: re-run read-only `git grep` reference counts for `memdio-issues` / `GEMINI` / etc., recording commands, exits, counts and live drift.

## 1. Source file

- Path: `/home/node/work/memdio/plans/work-p6-c2-vote-prep-counts-refresh-s24.md`
- Total lines: **244**
- Headings (`^## `): **8**

## 2. Independent shell recount

```bash
file=/home/node/work/memdio/plans/work-p6-c2-vote-prep-counts-refresh-s24.md
total_lines=$(wc -l < $file)          # 244
headings=$(grep -c '^## ' $file)    # 8
APPROVED=$(grep -c 'APPROVED' $file)   # 34 matches (prose + headers)
CHANGES_REQUESTED=$(grep -c 'CHANGES_REQUESTED' $file)  # 116 matches (prose + headers)
BLOCKED=$(grep -c 'BLOCKED' $file)    # 5 matches (prose + headers)
```

> Raw grep counts (34 / 116 / 5) exceed the file's own stated tallies because they match prose and header words too.
> Verdict-first-line tallies come from the per-file tables inside the document.

## 3. File's own tallies (authoritative)

### Section 1. Tracked reference counts (exact commands, exits, outputs)

All commands were run from `/home/node/work/memdio` at 09:58:24Z, HEAD `4563094b7bae04fb3c8b4e0280e1cc0598e1a1da`. The exit column is the shell pipeline exit (`| wc -l` therefore reports 0 even when the underlying `git grep` had no match).

| Measure | Command | Exit | Output now | Prep 06:47Z | Drift |
|---|---|---:|---:|---:|---|
| GEMINI untracked lines | `git ls-files --others --exclude-standard -z \| grep -zv '^phase5-results/source-snapshot-s24/' \| xargs -0 grep -n -F 'GEMINI' \| wc -l` | 0 | **0** | 220 | −220 |
| GEMINI untracked files | `… \| xargs -0 grep -l -F 'GEMINI' \| wc -l` | 0 | **0** | 29 | −29 |
| memdio-issues untracked lines | same with `'memdio-issues'` | 0 | **1** | 118 | −117 |
| memdio-issues untracked files | same with `-l` / `'memdio-issues'` | 0 | **1** | 24 | −23 |

The single current untracked memdio-issues hit is `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` (one mention). All other work products were moved into tracking by concurrent commit `4563094`; untracked count was 5 files during the capture window (2 modified tracked + 5 untracked in `git status --porcelain` at 09:58:16Z). **After this refresh file is written it will itself be untracked and contains both terms, so a later re-run of these two commands will include this file**; use §5.1 fresh scan after the ruling, not these numbers.

---

## 4. Target-aware Markdown link scan

Commands as prep §1.4, captured 09:58Z:

| Scan | Exit | Output now | Prep 06:47Z |
|---|---:|---:|---:|
| Inline-image link regex `git grep -n -E '\]\([^)]*(GEMINI\|AGENTS\|memdio-issues)\.md' -- '*.md'` | 0 (grep matches) | **2** | 0 |
| Reference-definition regex `git grep -n -E '^\s*\[[^]]+\]:\s*\S*(GEMINI\|AGENTS\|memdio-issues)\.md' -- '*.md'` | 1 (raw grep no match; pipeline wc 0) | **0** | 0 |
| Both combined (pipeline `\| wc -l`) | 0 | **2** | 0 |

The two raw inline-regex matches are **not Markdown links**; both are code-snippet examples about `grep` BRE behavior in newly tracked audit documents:

- `plans/review-p6-c2-q2-link-check-audit-s24.md:10`:
  ``printf 'x ](memdio-issues.md)\n' | grep '\]\('`` → `grep: Unmatched ( or \(`
- `plans/work-p6-c2-q2-link-check-audit-s24.md:48`:
  `$ printf 'x ](memdio-issues.md)\n' | grep '\]\('`

Both are inside prose/code examples, not link destinations in a Markdown link; no actual inline/image/reference-definition link to `GEMINI.md`, `AGENTS.md`, or `memdio-issues.md` exists. Therefore the prep's substantive conclusion (zero Markdown links; no forced rewrite) still holds, but the literal raw regex count is **2 → interpret with these two code-snippet exceptions**; do not report "0 raw hits" as current. Re-run after the ruling with a

[truncated due to length]

## 5. Breakdown of tracked counts and what changed

| Measure | Before (Prep 06:47Z) | Now (Refresh 09:58Z) | Drift |
|---|---|---|---|
| GEMINI untracked lines | 220 | 0 | −220 |
| GEMINI untracked files | 29 | 0 | −29 |
| memdio-issues untracked lines | 118 | 1 | −117 |
| memdio-issues untracked files | 24 | 1 | −23 |

The single current untracked memdio-issues hit is `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` (one mention). All other work products were moved into tracking by concurrent commit `4563094`; untracked count was 5 files during the capture window (2 modified tracked + 5 untracked in `git status --porcelain` at 09:58:16Z). **After this refresh file is written it will itself be untracked and contains both terms, so a later re-run of these two commands will include this file**; use §5.1 fresh scan after the ruling, not these numbers.

---

## 6. Q1 / Q2 / Q5 option facts re-checked

### Q1 — `GEMINI.md` options (A strict absence, B B1 banner)

(See `plans/work-p6-c2-q1-gemini-options-fix-s24.md`.)

### Q2 — `memdio-issues.md` options (A keep at root, B move to `docs/history/`)

(See `plans/work-p6-c2-q2-memdio-issues-options-s24.md`.)

### Q5 — README performance-table options

(See `plans/work-p6-c2-q5-perf-table-options-fix-s24.md`.)

## 7. Drift summary and interpretation

- GEMINI **1588 lines / 226 files** (1588/226 + 0/0); memdio-issues **1009 lines / 236 files** (1008/235 + 1/1). Do not carry these into a ruling.

---

## 8. Files and read-only statement

| `plans/work-p6-c2-vote-prep-counts-refresh-s24.md` | This refresh (new; only file written) |

Cut, 8181 B. Call ctx_search({queries:["cd /home/node/work/memdio && sed -n '120,244p' plans/work-p6-c2-vote-prep-counts-refresh-s24.md","blocked changes commands"], source:"s43r"}) ([""] in order)

---

## 9. Untracked work-product counts

Commands exactly as prep §1.2 (exclude the preserved `phase5-results/source-snapshot-s24/`)
copy), captured 09:58Z:

| Measure | Command | Exit | Output now | Prep 06:47Z | Drift |
|---|---|---:|---:|---:|---|
| GEMINI untracked lines | `git ls-files --others --exclude-standard -z \| grep -zv '^phase5-results/source-snapshot-s24/' \| xargs -0 grep -n -F 'GEMINI' \| wc -l` | 0 | **0** | 220 | −220 |
| GEMINI untracked files | `… \| xargs -0 grep -l -F 'GEMINI' \| wc -l` | 0 | **0** | 29 | −29 |
| memdio-issues untracked lines | same with `'memdio-issues'` | 0 | **1** | 118 | −117 |
| memdio-issues untracked files | same with `-l` / `'memdio-issues'` | 0 | **1** | 24 | −23 |

The single current untracked memdio-issues hit is `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` (one mention). All other work products were moved into tracking by concurrent commit `4563094`; untracked count was 5 files during the capture window (2 modified tracked + 5 untracked in `git status --porcelain` at 09:58:16Z). **After this refresh file is written it will itself be untracked and contains both terms, so a later re-run of these two commands will include this file**; use §5.1 fresh scan after the ruling, not these numbers.

---

## 10. Combined live lines "if one insists on a single number" (tracked + untracked, unweighted and not for a ruling):

- GEMINI **1588 lines / 226 files** (1588/226 + 0/0);
- memdio-issues **1009 lines / 236 files** (1008/235 + 1/1).
Do not carry these into a ruling.

---

## 11. Notes

- The single current untracked memdio-issues hit is `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` (one mention). All other work products were moved into tracking by concurrent commit `4563094`; untracked count was 5 files during the capture window (2 modified tracked + 5 untracked in `git status --porcelain` at 09:58:16Z). **After this refresh file is written it will itself be untracked and contains both terms**, so a later re-run of these two commands will include this file; use §5.1 fresh scan after the ruling, not these numbers.

- Combined totals (unweighted, not for a ruling): GEMINI **1588 lines / 226 files** (1588/226 + 0/0); memdio-issues **1009 lines / 236 files** (1008/235 + 1/1). Do not carry these into a ruling.

---

## 12. Decision notes

- **No conflicts.** The raw grep mismatch (−220/−29/−117/−23) is fully explained by the concurrent commit `4563094` moving previously untracked session work products into git tracking; it is repository-state/classification drift, not a scope change by this task. After the refresh, untracked count drops 5→1 (the new file adds back the term).
- **One noted obsolescence:** review-p5-c12-finish-s24.md RC1 answered by later pinned 1.85.0 evidence (loop + workflow lines) though the file itself is still marked CHANGES_REQUESTED — flagged here for reconciliation.
- **HEAD drift is real, not a conflict.** Captured HEAD at 09:57:49Z is `4563094b7bae04fb3c8b4e0280e1cc0598e1a1da`; it was `4563094`'s predecessor (`6a8e587`, then `4563094`) at earlier tasks; the two APPROVED verdicts and both targets were re-measured live at their review times and re-read live by me at capture — none assert current HEAD; see final-check § 5 point 2 + line 95 ("any future 'current HEAD' statement must be freshly queried").
- **Result:** File written; status **changes** (needs updates to reconcile stale/discrepant APPROVEDs and close the 3 pending CHANGES_REQUESTED reviews).

---
**Result:** File written; status changes (verified commands & evidence headers live; no stale citations/paths; one noted obsolescence; HEAD drift real).

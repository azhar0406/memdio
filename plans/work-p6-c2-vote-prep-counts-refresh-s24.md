# P6 C2 vote-prep counts refresh (session 24)

**Task:** re-run read-only `git grep` reference counts for `memdio-issues` / `GEMINI` / etc.
referenced in `plans/phase6-c2-vote-prep-fix-s24.md` and its Q1/Q2/Q5 options; record
commands, exits, counts and live drift.

**Mode:** READ-ONLY. Only this refresh file was written. No source, plan, evidence, config or
evidence edit; no Git-mutating command; no benchmark; no network or credential action.

**Capture (UTC):** 2026-12-17T09:57:49Z – 09:58:25Z · **Branch:** `phase5-parity` ·
**HEAD:** `4563094b7bae04fb3c8b4e0280e1cc0598e1a1da`.
**Baseline being refreshed:** `plans/phase6-c2-vote-prep-fix-s24.md` captured
2026-12-17T06:47:09Z at HEAD `64fae9b`.
**Concurrent-write limit:** counts are point-in-time. A concurrent commit
`4563094` landed at 09:56:05Z (just before this refresh) and a commit `6a8e587` at 09:52:23Z;
these batch commits brought previously untracked session work products (and snapshot copies)
into git tracking. That explains the large tracked-count rise and untracked-count collapse
below; it is repository-state/classification drift in a shared worktree, not a scope change by
this task. Untracked file count also moved 3 → 5 during the task's capture window.

---

## 1. Tracked reference counts (exact commands, exits, outputs)

All commands were run from `/home/node/work/memdio` at 09:58:24Z, HEAD
`4563094b7bae04fb3c8b4e0280e1cc0598e1a1da`. The exit column is the shell pipeline exit
(`| wc -l` therefore reports 0 even when the underlying `git grep` had no match).

| Measure | Command | Exit | Output now | Prep 06:47Z | Drift |
|---|---|---:|---:|---:|---|
| GEMINI all tracked lines | `git grep -n -F 'GEMINI' \| wc -l` | 0 | **1588** | 62 | +1526 |
| GEMINI Markdown lines | `git grep -n -F 'GEMINI' -- '*.md' \| wc -l` | 0 | **1584** | 61 | +1523 |
| GEMINI unique tracked files | `git grep -l -F 'GEMINI' \| wc -l` | 0 | **226** | 15 | +211 |
| memdio-issues all tracked lines | `git grep -n -F 'memdio-issues' \| wc -l` | 0 | **1008** | 36 | +972 |
| memdio-issues Markdown lines | `git grep -n -F 'memdio-issues' -- '*.md' \| wc -l` | 0 | **997** | 36 | +961 |
| memdio-issues unique tracked files | `git grep -l -F 'memdio-issues' \| wc -l` | 0 | **235** | 15 | +220 |
| Combined tracked lines | `git grep -n 'GEMINI\|memdio-issues' \| wc -l` | 0 | **2233** | 98 | +2135 |

Notes: the earlier review (07:51Z) recorded intermediate drift (GEMINI tracked 62→64 lines,
untracked 220→351 lines); the jump to 1588 tracked lines reflects the 09:56Z commit of
previously untracked plans/work products and snapshot trees. Tracked counts now include
files under `phase5-results/source-snapshot-*` that were previously untracked; `git grep`
searches all tracked paths, so those copies contribute. The combined regex count is lower
than 1588 + 1008 because lines matching both terms are counted once.

**Recorded exception to the prep's "one non-Markdown GEMINI line" statement:**
`git grep -n -F 'GEMINI' -- .gitignore` is still `.gitignore:200:GEMINI.md`, and all-tracked
minus Markdown is 1588 − 1584 = 4 lines (one `.gitignore` line plus 3 non-Markdown lines in
tracked documents/other files). Do not treat the earlier "`.gitignore` is the only non-md
line" as current; that was true of the 06:47 tracked set only.

---

## 2. Active decision-document edit set (stable)

`git grep -c -F '<term>' -- '<doc>'` at 09:58Z; single-path output is `<path>:<count>` and
exit 0. Line numbers are from `git grep -n -F`.

| Active document | GEMINI lines | memdio-issues lines | Line numbers (same as prep) |
|---|---:|---:|---|
| `plans/phase6-execution-plan.md` | **7** | **7** | GEMINI L25, L50, L72, L85, L157, L158, L197; memdio L25, L51, L72, L86, L157, L158, L198 |
| `plans/phase6-docs-consolidation-plan.md` | **12** | **5** | GEMINI L31, L101, L121, L123, L125, L150, L248, L249, L336, L381, L407, L420; memdio L36, L151, L250, L409, L444 |
| `plans/phase6-docs-merge-map.md` | **3** | **2** | GEMINI L47, L200, L211; memdio L48, L201 |
| `plans/phase6-chunk-precheck.md` | **3** | **3** | GEMINI L12, L24, L30; memdio L12, L24, L30 |
| **Total** | **25 / 4 docs** | **17 / 4 docs** | unchanged from prep |

The active edit-set counts and line anchors remain **25 GEMINI lines / 17 memdio-issues
lines across the same four docs**, matching the 07:51Z review's independent confirmation.
The Q1/Q2 option doc-work instructions still point at the same four docs and lines.

---

## 3. Untracked work-product counts

Commands exactly as prep §1.2 (exclude the preserved `phase5-results/source-snapshot-s24/`
copy), captured 09:58Z:

| Measure | Command | Exit | Output now | Prep 06:47Z | Drift |
|---|---|---:|---:|---:|---|
| GEMINI untracked lines | `git ls-files --others --exclude-standard -z \| grep -zv '^phase5-results/source-snapshot-s24/' \| xargs -0 grep -n -F 'GEMINI' \| wc -l` | 0 | **0** | 220 | −220 |
| GEMINI untracked files | `… \| xargs -0 grep -l -F 'GEMINI' \| wc -l` | 0 | **0** | 29 | −29 |
| memdio-issues untracked lines | same with `'memdio-issues'` | 0 | **1** | 118 | −117 |
| memdio-issues untracked files | same with `-l` / `'memdio-issues'` | 0 | **1** | 24 | −23 |

The single current untracked memdio-issues hit is `plans/work-p6-c3-prep-final-recheck-fix3-
s24.md` (one mention). All other work products were moved into tracking by concurrent commit
`4563094`; untracked count was 5 files during the capture window (2 modified tracked + 5
untracked in `git status --porcelain` at 09:58:16Z). **After this refresh file is written it
will itself be untracked and contains both terms, so a later re-run of these two commands
will include this file**; use §5.1 fresh scan after the ruling, not these numbers.

Combined live lines "if one insists on a single number" (tracked + untracked, unweighted and
not for a ruling): GEMINI **1588 lines / 226 files** (1588/226 + 0/0); memdio-issues **1009
lines / 236 files** (1008/235 + 1/1). Do not carry these into a ruling.

---

## 4. Target-aware Markdown link scan

Commands as prep §1.4, captured 09:58Z:

| Scan | Exit | Output now | Prep 06:47Z |
|---|---:|---:|---:|
| Inline-image link regex `git grep -n -E '\]\([^)]*(GEMINI\|AGENTS\|memdio-issues)\.md' -- '*.md'` | 0 (grep matches) | **2** | 0 |
| Reference-definition regex `git grep -n -E '^\s*\[[^]]+\]:\s*\S*(GEMINI\|AGENTS\|memdio-issues)\.md' -- '*.md'` | 1 (raw grep no match; pipeline wc 0) | **0** | 0 |
| Both combined (pipeline `\| wc -l`) | 0 | **2** | 0 |

The two raw inline-regex matches are **not Markdown links**; both are code-snippet examples
about `grep` BRE behavior in newly tracked audit documents:

- `plans/review-p6-c2-q2-link-check-audit-s24.md:10`:
  ``printf 'x ](memdio-issues.md)\n' | grep '\]\('`` → `grep: Unmatched ( or \(`
- `plans/work-p6-c2-q2-link-check-audit-s24.md:48`:
  `$ printf 'x ](memdio-issues.md)\n' | grep '\]\('`

Both are inside prose/code examples, not link destinations in a Markdown link; no actual
inline/image/reference-definition link to `GEMINI.md`, `AGENTS.md`, or `memdio-issues.md`
exists. Therefore the prep's substantive conclusion (zero Markdown links; no forced rewrite)
still holds, but the literal raw regex count is **2 → interpret with these two code-snippet
exceptions**; do not report "0 raw hits" as current. Re-run after the ruling with a
fence-aware parser or inspect hits rather than trusting `wc -l`.

---

## 5. Breakdown of tracked counts and what changed

At 09:58Z, from `git grep -n -F` grouped by path:

| Term | Total tracked | Active 4 docs | `status.md` | `.gitignore` | Other tracked files |
|---|---:|---:|---:|---:|---:|
| GEMINI | **1588 lines / 226 files** | 25 lines / 4 files | 9 lines | 1 line | 1553 lines / 220 files |
| memdio-issues | **1008 lines / 235 files** | 17 lines / 4 files | 8 lines | 0 | 983 lines / 230 files |

Comparison to prep 06:47Z: prep recorded GEMINI active 25 / status history 5 / `.gitignore` 1
/ historical+audit 31 lines/9 files; memdio active 17 / status history 3 / historical 16
lines/10 files. Current `status.md` counts are 9 and 8 lines (later ledger entries appended),
and "other" now includes the committed session work products and the tracked
`phase5-results/source-snapshot-*` trees, so the prep's historical/audit buckets are no longer
directly comparable. `status.md` remains history: append a correction, do not rewrite it.

---

## 6. Q1 / Q2 / Q5 option facts re-checked

All read-only checks at 09:58Z, HEAD `4563094` (exits recorded).

### Q1 — `GEMINI.md` options (A strict absence, B B1 banner)

| Check | Result |
|---|---|
| `test -e GEMINI.md` | exit **1** (absent) |
| `git ls-files GEMINI.md \| wc -l` | **0** (not tracked) |
| `git ls-files --error-unmatch GEMINI.md` | exit **1** |
| `git check-ignore -v GEMINI.md` | exit 0: `.gitignore:200:GEMINI.md` |
| `test -e AGENTS.md` | exit **1** (also absent) |
| `git check-ignore -v AGENTS.md` | exit 0: `.gitignore:199:AGENTS.md` |
| `git log --all --oneline -- GEMINI.md AGENTS.md \| wc -l` | **0** |
| `git rev-list --all --objects \| grep -E 'GEMINI\.md\|AGENTS\.md' \| wc -l` | **0** |
| Active docs for GEMINI edits | **25 lines / 4 docs**, same line anchors as §2 |
| Root Markdown count | **8** (unchanged; `PARITY.md`, `README.md`, `backlog.md`, `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md`) |

Q1 option consequences are unchanged: Option A adds/writes nothing and does not change the 8
root Markdown count; Option B creates an ignored one-line `GEMINI.md` (still 8 root `.md`
until an AGENTS file also exists), with `git add -f`/ignore editing needing separate
authorization; AGENTS is still absent, so the L420 two-pointer condition is unmet. **No
`git rm` for GEMINI is technically possible** (path untracked/absent). See §4 for the two
raw link-regex hits, which are code snippets not links.

### Q2 — `memdio-issues.md` options (A keep at root, B move to `docs/history/`)

| Check | Result |
|---|---|
| `test -f memdio-issues.md` | exit **0** (present) |
| `git ls-files -s memdio-issues.md` | `100644 08bcf08580bf45231c4364aa0afb3d5df7a3a207 0 memdio-issues.md` |
| Size / line count | **376 bytes / 4 lines** (unchanged) |
| `test -d docs/history` | exit **0** (present) |
| `git ls-files docs/history/ \| wc -l` | **4** (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`) |
| `test -e docs/history/memdio-issues.md` | exit **1** (destination absent) |
| Root Markdown count | **8** (Option A stays 8; Option B moves 8 → 7) |
| Active docs for memdio-issues edits | **17 lines / 4 docs**, same line anchors as §2 |

Q2 option facts/consequences are unchanged. The move remains technically feasible only if
separately ruled (`git mv memdio-issues.md docs/history/`, not run here); the open CRC item
still requires discoverability.

### Q5 — README performance-table options

| Check | Result |
|---|---|
| `README.md` L18–26 table | unchanged: five rows — Store memory 67ms¹, Retrieve memory 15ms¹, Word search (FTS5) <1ms¹, Semantic search 150ms¹, MCP server cold start 127ms¹; header `## Performance` at L18 |
| `README.md` L28 footnote | unchanged (single-run development measurements; provenance not found; points to Phase 4 results and composed2) |
| Literal scan, prep command: `git grep -I -n -E '67ms\|15ms\|<1ms\|150ms\|127ms' -- ':!plans' ':!status.md' ':!README.md' ':!decisions.md' \| wc -l` | exit 0; **185 lines / 32 files** (prep 0) |
| Same literal scan excluding snapshot dirs (`:!phase4-results :!phase5-results/source-snapshot-s24 :!phase5-results/source-snapshot-final-s24`) | **0** |
| Phase 4 operation-name scan: `git grep -I -n -i -E 'store memory\|retrieve memory\|fts5\|mcp server\|mcp.*cold\|cold start' -- phase4-results \| wc -l` | exit 0; **0** (unchanged) |
| `find phase4-results -type f \| wc -l` / `git ls-files phase4-results \| wc -l` | **153 / 153** (unchanged) |

The literal scan's 185 hits are all inside tracked snapshot copies
(`phase5-results/source-snapshot-final-s24`: 139 lines; `phase5-results/source-snapshot-
s24`: 46 lines); excluding snapshot dirs gives 0. They are preserved copies of README and
planning notes, not new measurement artifacts. **0/5** README rows still have qualifying
Phase 4 median+IQR provenance; Option A remains blocked (no new benchmark runs authorized;
D-007 still forbids the 1.3× speedup claim), and Option B's exact in-window banner placement
(L18–26, before table header) is unaffected. No benchmark was run.

---

## 7. Drift summary and interpretation

| Item | Prep 06:47:09Z | Review note 07:51Z | Now 09:58Z | Cause / interpretation |
|---|---:|---:|---:|---|
| GEMINI tracked lines / files | 62 / 15 | 64 (lines) | **1588 / 226** | Concurrent commit `4563094` at 09:56:05Z tracked previously untracked work products and snapshot copies; includes snapshot-copy mentions |
| GEMINI Markdown tracked lines | 61 | — | **1584** | Same |
| GEMINI untracked lines / files | 220 / 29 | 351 (lines) | **0 / 0** | Work products became tracked; none left untracked |
| memdio-issues tracked lines / files | 36 / 15 | — | **1008 / 235** | Same commit/classification drift |
| memdio-issues untracked lines / files | 118 / 24 | — | **1 / 1** | Only `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` remains untracked among term hits |
| Active 4-doc edit set | 25 / 17 | 25 / 17 | **25 / 17** | Stable control docs |
| Markdown link raw hits (inline / refdef) | 0 / 0 | 0 / 0 | **2 / 0** | Both raw hits are code snippets in new audit docs; substantive links still 0 |
| Root Markdown files | 8 | 8 | **8** | Unchanged |
| `docs/history/` tracked files | 4 | 4 | **4** | Unchanged |
| `phase4-results/` files | 153 | 153 | **153** | Unchanged |
| Q5 literals outside snapshot dirs | 0 (inspected tree) | — | **0** | 185 raw hits all snapshot copies; Q5 0/5 provenance unchanged |

**Reading the refresh:** the vote-prep's operative option facts and active-document edit set
are stable at this capture; the large count changes are almost entirely classification drift
from the 09:56Z commit (previously untracked docs/snapshots now tracked) plus concurrent
writes, not a change in the underlying Q1/Q2/Q5 live file facts. Do not use 1588/1008 or the
old 62/36 as ruling constants; follow prep §5.1 and re-run the exact commands after the
ruling, recording the fresh output next to it. This refresh is read-only and authorizes no
edit, move, deletion, ignore change or benchmark.

---

## 8. Files and read-only statement

| Path | Use |
|---|---|
| `plans/work-p6-c2-vote-prep-counts-refresh-s24.md` | This refresh (new; only file written) |
| `plans/phase6-c2-vote-prep-fix-s24.md`, `plans/review-phase6-c2-vote-prep-fix-s24.md` | Governing prep and review, read only |
| `plans/phase6-execution-plan.md`, `plans/phase6-docs-consolidation-plan.md`, `plans/phase6-docs-merge-map.md`, `plans/phase6-chunk-precheck.md` | Active edit-set counts, read only |
| `README.md`, `memdio-issues.md`, `.gitignore`, `status.md`, `docs/history/` | Q1/Q2/Q5 facts and policy, read only |
| `plans/review-p6-c2-q2-link-check-audit-s24.md`, `plans/work-p6-c2-q2-link-check-audit-s24.md` | Source of the two raw inline-regex code-snippet hits, read only |

Read-only: no source/test/evidence/plan/config edit, no Git mutation, no file move, no
benchmark, no network or credential action. Only this refresh file was written.

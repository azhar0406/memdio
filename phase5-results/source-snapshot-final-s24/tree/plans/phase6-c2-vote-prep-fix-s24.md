# Phase 6 C2 Vote Prep — Session 24 (fix of S23 review)

**Task:** revise `plans/phase6-c2-vote-prep-s23.md` so every required change in
`plans/review-phase6-c2-vote-prep-s23.md` (CHANGES_REQUESTED) is fixed, with exact reproducible
reference counts, executable options, and honest consequences.
**Mode:** read-only VOTE PREP. No source/plan edit outside this file, no git-mutating command, no
benchmark, no rebuild.
**Branch / HEAD:** `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
**Fresh capture:** 2026-12-17T06:47:09Z (shared worktree; counts drift, re-scan after the ruling).
**Source documents read:** review above; S23 prep + detail; `plans/phase6-execution-plan.md`;
`plans/phase6-docs-consolidation-plan.md`; `plans/phase6-docs-merge-map.md`;
`plans/phase6-chunk-precheck.md`; `decisions.md`; `README.md`; `memdio-issues.md`;
`.gitignore`; `phase4-results/**` summaries and timing JSON.

The ballot topics (Q1 `GEMINI.md`, Q2 `memdio-issues.md`, Q5 README perf table) are unchanged.
S23's unsupported reference counts are **withdrawn**: they did not state a command, a scope, or whether
they counted tracked files, untracked work products, lines, occurrences or Markdown links. They are
replaced below. This document makes **no ruling**.

---

## 0. What S23 got wrong and what replaces it

| Review item | S23 defect | Fix in this document |
|---|---|---|
| 1 | Unsupported reference counts presented as live, actionable, and as if prose mentions were links that "resolve"/die | §1 defines every count, separates tracked / untracked / active-edit / historical sets, proves **0** target-aware Markdown links, and requires a fresh scan after the ruling |
| 2 | Q1 used Q5's UNVERIFIED banner; `git rm` on an absent file; false "outside C2 file set" claim for recreating GEMINI; hid that AGENTS.md is also absent/ignored; truncated the success criterion | §2 quotes the real Q1 texts, makes A a strict-absence no-op with policy edits, makes B an authored one-line banner with explicit tracking/AGENTS gaps, quotes L420 in full |
| 3 | Q2 reduced to a single mass-rewrite count and called every mention historical/no-active-use | §3 separates the active decision-doc set from historical records, shows `git mv` feasibility, states root 8→7 and `docs/history/` archive effect, and proves no link rewrite is forced |
| 4 | Q5 promised "table unchanged"; ignored the merge map's replace-with-median instruction; left footer scope and per-row provenance unstated | §4 states values must change if verified, splits in-window vs footer scope, records per-row candidate provenance and search scope, declares verification blocked, selects one exact banner string, forbids new runs without authorization |
| 5 | Treated README-only link checking as C2's exit gate | §5 restores the repo-wide gate (open, 86 real failures), marks the README-only run diagnostic, and records `uv pip install -e . --dry-run` as not run/not assessed |

---

## 1. Reproducible counts: tracked vs untracked vs edit targets

### 1.1 Tracked snapshot (authoritative for "the repo's documents")

Run from `/home/node/work/memdio`; `git grep` searches **tracked paths at their worktree bytes**
(so uncommitted tracked edits are included, untracked files are not). A "line" is one matching
output line; a "file" is one distinct path.

```bash
git grep -n -F 'GEMINI' | wc -l            # 62  (all tracked files; includes .gitignore)
git grep -n -F 'GEMINI' -- '*.md' | wc -l  # 61  (Markdown only)
git grep -l -F 'GEMINI' | wc -l            # 15  (unique tracked files)
git grep -n -F 'memdio-issues' | wc -l     # 36
git grep -n -F 'memdio-issues' -- '*.md' | wc -l  # 36
git grep -l -F 'memdio-issues' | wc -l     # 15
```

Recorded 2026-12-17T06:47:09Z: **GEMINI 62 lines / 61 Markdown lines / 15 files**;
**memdio-issues 36 lines / 36 Markdown lines / 15 files**.
The S23 review's 61/15 and 35/15 were this same tracked-only measure at earlier instants; the
difference is shared-tree drift in `status.md` (S23 prep and later notes appended), not a scope
change. The one non-Markdown GEMINI line is `.gitignore:200`; the memdio file has no non-Markdown
tracked mention.

### 1.2 Untracked work products (separate from the tracked snapshot)

`git grep` cannot see these; S23 silently mixed them in or ignored them. At the same capture,
excluding the preserved `phase5-results/source-snapshot-s24/` copy and this file:

```bash
git ls-files --others --exclude-standard -z \
  | grep -zv '^phase5-results/source-snapshot-s24/' \
  | xargs -0 grep -n -F 'GEMINI' | wc -l          # 220 lines
git ls-files --others --exclude-standard -z \
  | grep -zv '^phase5-results/source-snapshot-s24/' \
  | xargs -0 grep -l -F 'GEMINI' | wc -l          # 29 files
# same two commands with 'memdio-issues': 118 lines / 24 files
```

These are session analyses, reviews, vote preps and audits (`plans/phase6-c2-*`,
`plans/review-phase6-*`, `plans/work-phase6-*`, `plans/phase6-readiness-s23.md`, …). They are
**work products, not maintained decision documents**; they are not edited to follow a ruling and
they add to the totals each time a new analysis is written. Their counts are therefore recorded as
point-in-time, never as a target.

Combined live lines at capture, if one insists on a single number: GEMINI **282 lines / 44 files**
(tracked 62/15 + untracked 220/29), memdio-issues **154 / 39** (36/15 + 118/24). Do not carry these
numbers into a ruling; re-run §1.1 and §1.2 afterwards.

### 1.3 Preserved snapshot copy is neither source nor extra live docs

`phase5-results/source-snapshot-s24/tree/` is a byte-preserved archive of the worktree. It mirrors
the same documents and therefore **doubles** naive recursive scans (see §5: it also doubles the
link-checker FAIL count). All live counts above exclude it explicitly.

### 1.4 There are zero Markdown links to these files

Target-aware scan for inline links, image links and reference definitions whose destination names
`GEMINI.md`, `AGENTS.md` or `memdio-issues.md`:

```bash
{
  git grep -n -E '\]\([^)]*(GEMINI|AGENTS|memdio-issues)\.md' -- '*.md'
  git grep -n -E '^\s*\[[^]]+\]:\s*\S*(GEMINI|AGENTS|memdio-issues)\.md' -- '*.md'
} | wc -l     # 0
```

Recorded: **0** tracked; a worktree scan excluding the snapshot copy also returns **0**. Therefore
none of these references is a resolving or dead **link**. They are prose/path mentions with no link
semantics; deletion or move cannot break a link and cannot force a wholesale rewrite. Only the
small active decision-document set (§1.5) needs wording updates where it states an instruction or
a count that the ruling changes.

### 1.5 The small active decision-document edit set

Four tracked control documents carry the operative Q1/Q2 instructions and counts. Counts are
`git grep -c -F` at capture:

| Active document | GEMINI lines (25 total) | memdio-issues lines (17 total) |
|---|---:|---:|
| `plans/phase6-execution-plan.md` | 7 (L25, L50, L72, L85, L157, L158, L197) | 7 (L25, L51, L72, L86, L157, L158, L198) |
| `plans/phase6-docs-consolidation-plan.md` | 12 (L31, L101, L121, L123, L125, L150, L248, L249, L336, L381, L407, L420) | 5 (L36, L151, L250, L409, L444) |
| `plans/phase6-docs-merge-map.md` | 3 (L47, L200, L211) | 2 (L48, L201) |
| `plans/phase6-chunk-precheck.md` | 3 (L12, L24, L30) | 3 (L12, L24, L30) |

Everything else is historical/append-only or a session work product and is **not** edited by a
ruling: GEMINI 31 lines / 9 tracked files (`phase-plan-r3/-r4/-r5`, `phase6-consolidation-dryrun`,
`phase6-ops-docs`, `phase6-stale-claims-20261212`, `review-*`, `untracked-inventory`),
plus `status.md`'s historical sections (5 lines, including L284) and `.gitignore:200` (policy, not
prose); memdio-issues 16 lines / 10 tracked files (same family of plan/review records) plus
`status.md` history (3 lines) and 118 untracked work-product lines. `status.md` is a ledger: append
a correction entry, do not rewrite its history.

---

## Q1 — `GEMINI.md` live disposition

**Exact question** (execution plan §5 item 1, L197; consolidation plan §7 Q1, L407; merge map L198,
L200): `GEMINI.md` keep-or-move: **strict delete / strict absence** (→ single-pointer convention)
**or** **legacy banner in-place** as a secondary pointer?

**Full success criterion** (consolidation plan L420, quoted completely):
> Root contains exactly one agent pointer (`AGENTS.md`) OR two (`AGENTS.md` + bannered
> `GEMINI.md` per operator decision)

### 2.1 Live facts (verified 2026-12-17, read-only)

| Fact | Evidence |
|---|---|
| `GEMINI.md` absent from disk | `test -e GEMINI.md` exits 1 |
| `GEMINI.md` is not tracked | `git ls-files GEMINI.md` → empty; `git ls-files --error-unmatch GEMINI.md` exits 1 |
| `GEMINI.md` is gitignored | `git check-ignore -v GEMINI.md` → `.gitignore:200:GEMINI.md` |
| `AGENTS.md` also absent and ignored | `test -e AGENTS.md` fails; `git check-ignore -v AGENTS.md` → `.gitignore:199:AGENTS.md` |
| No `GEMINI.md`/`AGENTS.md` content in reachable refs | `git log --all --oneline -- GEMINI.md AGENTS.md` → 0 lines; `git rev-list --all --objects \| grep -E 'GEMINI\.md\|AGENTS\.md' \| wc -l` → 0 |
| `memdio-issues.md` is tracked | `git ls-files -s memdio-issues.md` → `100644 08bcf085…207 0 memdio-issues.md` |
| Root Markdown count | `ls -1 *.md \| wc -l` → 8 (`PARITY`, `README`, `backlog`, `decisions`, `memdio-issues`, `phase5-report`, `rust-ai-tooling`, `status`) |

**The real Q1 option texts** (S23 copied Q5's UNVERIFIED banner by mistake):

- Merge map L47, Option B exact line: `> **NOTE — legacy pointer.** Redirect: see AGENTS.md for the canonical single-agent convention.`
- Consolidation plan L248: `LEGACY — see AGENTS.md as primary pointer`
- `> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**` belongs to **Q5 only** and must not
  appear in a Q1 option.

### 2.2 Option A — strict absence / retirement (no file operation)

**Executable steps (after an explicit ruling):**

1. Record the ruling: `GEMINI.md` stays absent at the root; no new file is created or restored.
2. **Do not run `git rm`.** The path is not tracked and no bytes exist in this checkout or in
   reachable refs, so a pathspec removal is inapplicable and would fail. Nothing is restored in
   order to delete it.
3. **Leave `.gitignore:200` in place.** Absence does not depend on the ignore rule, and removing it
   is not technically required. Keeping it prevents accidental re-addition. Editing `.gitignore` is
   outside C2's declared file set and needs a separate owner/authorization if desired.
4. Correct the **active decision-document edit set** (owner: plan maintainer/supervisor, not C2's
   root-doc file set) so it no longer promises a restore-and-delete: merge map L47 (`git rm` + stale
   16-ref instruction), execution plan L85 and L197 (delete wording + stale 16-ref count),
   consolidation plan L249 (post-delete reference check), precheck L12 (stale "16 ref updates" and
   "all 3 present"). Historical plans/reviews are not edited.
5. `status.md` L284 ("Kept in the root: … GEMINI.md") is history: append a current-state correction
   if the ledger needs one; do not rewrite the old line.

**Reference consequences (measured, not assumed):**
- Tracked mentions: **62 lines / 61 Markdown lines / 15 files**, of which the active edit set is
  **25 lines / 4 files**; `.gitignore` is 1 line; `status.md` history is 5 lines; historical/audit
  is 31 lines / 9 files; untracked work products are 220 lines / 29 files and are untouched.
- **Zero Markdown links**, so nothing "keeps resolving", becomes a "dead link", or needs a
  wholesale path rewrite. Prose/path mentions may remain as historical text; only the active
  instruction lines above are corrected.

**Value and consequence:**
- On-disk agent pointers become **zero** (AGENTS is also absent), so L420's "exactly one agent
  pointer (`AGENTS.md`)" is **not met**. The "single-pointer convention" is the policy direction,
  not an achieved file state; creating/tracking AGENTS is outside C2.
- No deletion is performed, no content is destroyed, D-006 is respected (nothing is moved/deleted).
- The ignore policy remains as-is unless separately changed; the name stays reserved/ignored.
- Smallest total diff: active-document wording only, no root-file change, no link churn.

**Reviewer acceptance checks:**

```bash
test ! -e GEMINI.md && test -z "$(git ls-files GEMINI.md)"   # true
git check-ignore -v GEMINI.md                                 # .gitignore:200
git grep -n -F 'GEMINI' -- '*.md' | wc -l                     # fresh count (was 61)
{ git grep -n -E '\]\([^)]*(GEMINI|AGENTS)\.md' -- '*.md'; \
  git grep -n -E '^\s*\[[^]]+\]:\s*\S*(GEMINI|AGENTS)\.md' -- '*.md'; } | wc -l  # 0
test -e AGENTS.md || echo 'AGENTS.md also absent: L420 unmet'
```

### 2.3 Option B — legacy banner in-place (one exact string)

**Exact banner string (selected for Option B):**

```
> **NOTE — legacy pointer.** Redirect: see AGENTS.md for the canonical single-agent convention.
```

This is the merge-map L47 string. The consolidation-plan variant (`LEGACY — see AGENTS.md as
primary pointer`, L248) is **not** the selected execution string; using it requires an explicit
amendment to the ruling. This choice fixes S23's "exact string needs fixing when ruling" ambiguity:
Option B means B1 above, byte-for-byte.

**Executable steps (after an explicit ruling):**

1. Operator ruling must name **Option B with the B1 string** and state the tracking policy.
2. C2 creates `GEMINI.md` containing exactly that one line (plus a trailing newline). C2 **does own
   this path** (execution plan L157: `GEMINI.md` edit/delete/banner); path ownership is not the
   open issue. No original content exists to preserve; if bytes are ever recovered, prepend the
   banner at line 1.
3. Tracking is a separate authorization: `.gitignore:200` keeps the new file untracked/ignored.
   Editing `.gitignore` is outside C2's file set (separate owner); `git add -f GEMINI.md` is a
   technical alternative but is a repository action that also needs explicit authorization. With
   neither, the banner exists only as an ignored local file and cannot ship in a commit.
4. Disclose the redirect target: `AGENTS.md` is **also absent and ignored** (`.gitignore:199`).
   Creating/tracking AGENTS is outside C2. Until AGENTS exists, the banner points at a
   non-existent file. L420's two-pointer state is allowed only "per operator decision" — i.e. it
   needs explicit authorization, not merely the banner.
5. Correct the active decision-document lines that state the old Q1 banner text or counts (merge
   map L47, consolidation L248, execution L85/L197) so the chosen B1 string is the single source;
   leave historical records untouched.

**Value and consequence:**
- Root gains one ignored one-line stub (still 8 root `.md` if created; 9 if counted with an
  eventual AGENTS); no table or other file changes.
- No mass reference update: 62 tracked / 61 Markdown mention lines remain prose; **0 Markdown
  links** to repoint. The phrase "references keep resolving" from S23 is wrong: there are no links;
  the file's existence only makes prose path mentions accurate again.
- The tracking gap and the missing AGENTS target are **unresolved by Option B alone** and are
  disclosed, not hidden.
- No D-006 issue (creation, not deletion); no D-007 issue.

**Reviewer acceptance checks:**

```bash
head -1 GEMINI.md        # exactly the B1 line above
git check-ignore -v GEMINI.md   # .gitignore:200 (unless a separately authorized ignore edit landed)
git status --porcelain -- GEMINI.md   # '??' if still ignored/untracked; 'A ' only if add -f was authorized
git check-ignore -v AGENTS.md && test ! -e AGENTS.md && echo 'banner target still absent'
```

### 2.4 Q1 comparison

| | **A — strict absence** | **B — legacy banner B1** |
|---|---|---|
| Root file action | none (already absent) | create one-line `GEMINI.md` |
| `git rm` / restore | not applicable; must not be used | not applicable |
| `.gitignore` | leave L200 (no edit required) | L200 keeps file ignored; edit is outside C2; `git add -f` needs authorization |
| Active-doc edits | 25 GEMINI lines / 4 docs corrected to no-op | same 4 docs corrected to B1 |
| Historical/append-only | untouched (31 lines / 9 files + `status.md` history) | untouched |
| Markdown links | 0 → 0 | 0 → 0 |
| AGENTS dependency | L420 unmet (0 pointers) until AGENTS exists | banner points to absent AGENTS; two-pointer state needs authorization |
| Tracking/shipping | nothing to ship | untracked unless policy/authorization changes |
| Main risk | pointer convention claimed but not achieved | ignored stub that cannot ship; dangling redirect |

**Documented recommendation (not a ruling):** consolidation plan L125 recommends Option A
("strict single pointer convention"), and the S24 disposition analysis
(`plans/phase6-c2-disposition-analysis-fix-s24.md`) also recommends A. Record them as advice only;
the operator decides.

---

## Q2 — `memdio-issues.md` disposition

**Exact question** (execution plan §5 item 2, L198; consolidation plan §7 Q3, L409; merge map L199):
keep at root as a live tracker **or** move to `docs/history/` if it is static archival content?

### 3.1 Live facts (verified)

- Present, tracked, 376 bytes, blob `08bcf08580bf45231c4364aa0afb3d5df7a3a207`.
- Content: 4 lines — `# memdio issues log`, `## 2026-12-11 (session 4)`, one worker
  CRC-mismatch report, and "Not a blocker; flagged for a future store-integrity check." One session
  entry; no later entries. Static-vs-live remains an operator judgement; the file itself is a
  dated log, not a live issue form.
- Move feasibility: `docs/history/` exists and tracks four legacy plans; destination
  `docs/history/memdio-issues.md` does not exist. Therefore `git mv memdio-issues.md docs/history/`
  is technically executable and preserves history (this prep does not run it).
- D-006 (L44–47) default is **move (archive), not delete**; the denominator is "superseded root
  artifacts", not a mandate to move a live tracker.
- Root Markdown count today: **8**; keep leaves 8, move leaves 7.

### 3.2 Reference counts and what the move does and does not force

Tracked: **36 lines / 36 Markdown lines / 15 files**. Active decision-document set: **17 lines /
4 files** (execution plan L25, L51, L72, L86, L157, L158, L198; consolidation L36, L151, L250, L409,
L444; merge map L48, L201; precheck L12, L24, L30). `status.md` history: 3 lines. Historical/audit:
16 lines / 10 files. Untracked work products: 118 lines / 24 files. **Zero Markdown links** (§1.4).

Consequences of the move:
- No link rewrite is forced; no "dead links" arise. Prose path mentions in historical records may
  keep the old path as history; only the active decision docs that state the current location or
  the disposition instruction need updating after the ruling.
- The file is archived **as a tracked file** under `docs/history/`, not deleted; D-006 satisfied.
- Root Markdown becomes **7**; `docs/history/` gains one file.
- If the log is actually live, archiving hides the tracker and future issues may be filed in the
  wrong place. The CRC item is explicitly "not a blocker; flagged for a future store-integrity
  check" — that future check must remain discoverable (index/pointer) or the item is lost.
- `docs/history/` is not frozen (only `docs/releases/phase0/*` is frozen).

### 3.3 Option A — keep at root as live tracker

**Action:** no file operation.

**Post-ruling doc work:** in the four active decision docs, set the disposition to "keep at root"
and remove move instructions (exact lines in §3.2). Do not edit historical mentions; append a
`status.md` entry if the ledger needs one. Optionally add a new session entry when a new issue is
filed; the existing four-line log is unchanged by the ruling.

**Consequences:** root stays at **8** Markdown files; no move/deletion; no link churn (0 links);
the CRC item stays visible; if the log is actually static, the root keeps an archive-grade file;
no D-006 conflict (keep is always allowed).

**Reviewer checks:** `test -f memdio-issues.md`; `git ls-files memdio-issues.md`; `ls -1 *.md | wc -l`
→ 8; fresh `git grep -n -F 'memdio-issues'`; confirm active docs say keep.

### 3.4 Option B — move to `docs/history/`

**Exact action (only if ruled):** `git mv memdio-issues.md docs/history/`.
Preconditions verified: source tracked; destination directory exists; destination absent. The move
is the only root change; no content edit is required by the move itself.

**Post-ruling doc work:** update the four active decision docs' current-location/disposition
statements to `docs/history/memdio-issues.md` (exact lines in §3.2); leave historical mentions and
`status.md` history untouched (append a ledger entry). If a discoverability pointer is wanted, add a
line in an authorized doc/index (outside the frozen `docs/releases/phase0/*`).

**Consequences:** root **8 → 7** Markdown files; tracked history preserved at
`docs/history/memdio-issues.md`; no link rewrite (0 links); D-006 satisfied; future issue-filing
location must be documented or the tracker is effectively hidden; the CRC follow-up must stay
discoverable.

**Reviewer checks:** `git ls-files docs/history/memdio-issues.md` → one entry;
`test ! -e memdio-issues.md`; `ls -1 *.md | wc -l` → 7; `git status --short` shows only the rename;
fresh grep counts; active docs point at the new path.

### 3.5 Q2 comparison

| | **A — keep at root** | **B — move to `docs/history/`** |
|---|---|---|
| Root count | 8 | 7 |
| File operation | none | `git mv memdio-issues.md docs/history/` (verified feasible) |
| D-006 | keep is allowed | move-not-delete, satisfied |
| Reference work | active docs only (17 lines / 4 docs); history untouched | active docs current-location lines only; history untouched |
| Markdown links | 0 → 0 | 0 → 0 |
| Main risk | archive-grade file remains at root | live tracker hidden; future issues misplaced; CRC follow-up must stay discoverable |

**Documented recommendation (not a ruling):** the S24 disposition analysis recommends **A (keep)**
because the CRC item is open and the log is the only tracker; treat that as advice.

---

## Q5 — README performance-table sourcing

**Exact question** (execution plan §5 item 5, L201; consolidation plan §7 Q2, L408; merge map L56,
L58): verify/replace each number against a ≥5-repeat median+IQR report **or** mark the table
"UNVERIFIED — needs Phase 4 benchmark data"?

**Authorized edit window:** `README.md` **L18–26 only** (execution plan L157). The footnote at
**L28 is outside** the window. Current table (L18–26) has five rows: Store memory 67ms,
Retrieve memory 15ms, Word search (FTS5) <1ms, Semantic search 150ms, MCP server cold start 127ms;
L28 says these are single-run development measurements with no provenance and points at Phase 4.

### 4.1 Per-row candidate provenance and inspected search scope

Searches run 2026-12-17 (read-only) over tracked worktree content and all 153 files under
`phase4-results/`:

```bash
# exact literals outside self-referential docs
git grep -I -n -E '67ms|15ms|<1ms|150ms|127ms' \
  -- ':!plans' ':!status.md' ':!README.md' ':!decisions.md' | wc -l   # 0
# operation names / measurements in Phase 4 evidence
git grep -I -n -i -E 'store memory|retrieve memory|fts5|mcp server|mcp.*cold|cold start' \
  -- phase4-results | wc -l                                           # 0
```

Per-literal working-tree scan (excluding `.git`, `.venv*`, `node_modules`, `target`, `dist`,
`.cao-tasks`, the snapshot copy, and this file) finds each of the five literals only in `README.md`
plus eight derivative planning notes (`plans/phase4-claims-audit.md`,
`plans/phase4-claims-remediation.md`, `plans/phase6-c2-*`, `plans/phase6-readiness-s23.md`,
`plans/work-phase6-c2-live-check-s23.md`). Those notes quote README; none is a measurement artifact.

| README row | Candidate source found? | Evidence |
|---|---|---|
| Store memory 67ms | **No** | No Phase 4 store operation; Phase 4 `codec` is MC3M encode/decode signal (~3.12–3.23 ms, n=5), a different operation |
| Retrieve memory 15ms | **No** | No Phase 4 DB-retrieve operation; codec decode is the same MC3M micro-benchmark, not a store/retrieve latency |
| Word search (FTS5) <1ms | **No** | No FTS5 timing in Phase 4 or any evidence dir; FTS5 appears only in code/benchmark analysis prose |
| Semantic search 150ms | **No qualifying source** | Phase 4 semantic-python medians are 1.994 ms (mac short), 2.004 ms (mac2 short), 14.98 ms (mac long), 15.14 ms (mac2 long), 13.13 ms (a37 short), 67.73 ms (a37 long), each n=5 with IQR; none is 150 ms, and the benchmark is an in-memory cosine scan of 20 memories/top_k=5, not a README-equivalent semantic-search latency |
| MCP server cold start 127ms | **No** | No MCP cold-start measurement anywhere in `phase4-results/`; `profiling/profile_memdio.py` emits p50/p95/p99, not IQR, and has no cold-start case |

**Scope qualification:** this establishes *no qualifying source in the inspected tree*, not a
universal impossibility. Verification (Option A) remains **blocked** pending a comprehensive
evidence search across all metric names and any external host data, and/or new authorized ≥5-repeat
median+IQR runs. New benchmark runs are **not authorized** and were not run; D-007 continues to
forbid reintroducing the withdrawn `semantic speedup >= 1.3x` claim.

### 4.2 Option A — verify and replace (executable definition)

The merge map (L58) says: "replace each number with the median+IQR figure from a ≥5-repeat
benchmark report." Therefore Option A **must change values whenever the verified figures differ**;
S23's "table unchanged, only footnote updated" was wrong.

Two executable variants; choose one in the ruling:

- **A1 — in-window table rewrite (no scope expansion).** For all five rows, replace each value with
  the verified median and put host/n/date in the same row (e.g. `3.12 ms (median; IQR 3.11–3.14;
  n=5; mac2; 2026-12-12)`), staying within L18–26. The footnote at L28 stays byte-identical. This
  is the only variant entirely inside C2's file set.
- **A2 — A1 plus a footer/citation edit.** Any edit to L28 (host/n/date citation or method note) is
  **outside** C2's L18–26 authorization and requires explicit operator scope expansion. Without
  that expansion, A2 is not executable by C2.

Acceptance for Option A: every row has a named report, host, n≥5, median and IQR; values in
L18–26 match the report; no 1.3× claim; no untouched value is presented as verified. Today 0/5 rows
have such a source, so A is blocked; a later authorized benchmark task must produce the evidence
first.

### 4.3 Option B — UNVERIFIED banner (one exact string, in-window)

**Selected exact banner string (byte-for-byte):**

```
> **UNVERIFIED** — needs Phase 4 benchmark data confirmed.
```

**Exact placement:** insert that single line immediately before the table header (currently L20),
i.e. between `## Performance` (L18) and the table, so it stays inside L18–26. All five values and
the entire L28 footnote remain byte-identical; no row is changed and no claim is added. The
consolidation-plan variant without "confirmed." and bold (`UNVERIFIED — needs Phase 4 benchmark
data`) is **not** the selected string; use it only via an explicit amendment.

**Consequences:** immediate, honest, and executable today; readers see that the numbers are
unverified; no provenance is invented; no new runs; no D-007 exposure; no footer scope expansion.
It does not make the numbers traceable, and it does not remove them (removal would be a substantive
product-doc edit, not a sourcing fix).

### 4.4 Q5 comparison

| | **A — verify/replace** | **B — B1 banner** |
|---|---|---|
| Feasible today | **No** (0/5 rows have qualifying provenance; must not invent) | **Yes** |
| Table values | change to verified median (and IQR/host/n) | unchanged |
| L18–26 | rewritten | one banner line inserted |
| L28 footnote | byte-identical for A1; edit needs scope expansion for A2 | byte-identical |
| New runs | required but **not authorized** | none |
| D-007 | no 1.3× reintroduction | no 1.3× reintroduction |
| Main risk | false attribution if Phase 4 medians are reused as README provenance | numbers remain unverified |

**Documented recommendation (not a ruling):** B now; A as a separate benchmark task, as in the S24
disposition analysis.

---

## 5. Governing verification gate and C2 readiness (restored)

- **Repo-wide gate remains open.** Fresh run: `python3 scripts/check_relative_links.py` → exit 2,
  `OK=264 WARN=0 FAIL=172`. Of those 172 FAIL lines, **86 are duplicates under
  `phase5-results/source-snapshot-s24/tree/`** (the preserved S24 archive copy that the checker
  walks because it has no skip rule for it). Excluding the snapshot copy, the repository's real
  standing failure count is **86** — 85 `.cao-tasks` links plus one pre-existing
  `plans/phase3-linux-targets.md:320` typo target — pending separate link remediation. The snapshot copy is evidence, not extra live documents; if it remains in
  the tree it inflates the raw gate to 172.
- **A README-only link-checker run is diagnostic, not a replacement.** C2 cannot scope the
  repository-wide gate down to README; `missing=0` on README alone does not close the repo gate.
- **Execution-plan C2 verification (L158) status today:**
  - `python3 scripts/check_relative_links.py` → **FAIL (exit 2)**; gate open as above.
  - `uv pip install -e . --dry-run` → **not run / not assessed** (read-only task; it can touch the
    environment/network, so it is recorded as an open check rather than omitted).
  - `git grep -n "GEMINI\|memdio-issues"` → recorded: **62 + 36 = 98 tracked lines**; its
    consistency with the chosen disposition can only be assessed **after** the rulings. Re-run:
    `git grep -n "GEMINI\|memdio-issues" | wc -l`.
- C2 remains gated on the three rulings; C1 and C3 can proceed in parallel (precheck L30). No ruling
  touches the frozen `docs/releases/phase0/*`, and none re-introduces D-007's 1.3× claim.

### 5.1 Required post-ruling re-scan (do not reuse today's numbers)

```bash
git grep -n -F 'GEMINI' -- '*.md' | wc -l
git grep -l -F 'GEMINI' | wc -l
git grep -n -F 'memdio-issues' -- '*.md' | wc -l
git grep -l -F 'memdio-issues' | wc -l
{ git grep -n -E '\]\([^)]*(GEMINI|AGENTS|memdio-issues)\.md' -- '*.md'
  git grep -n -E '^\s*\[[^]]+\]:\s*\S*(GEMINI|AGENTS|memdio-issues)\.md' -- '*.md'; } | wc -l
```

Record the output next to the executed ruling. Treat all counts here as point-in-time snapshots
(06:47:09Z), not constants.

---

## 6. Change-to-change map against the S23 review

| Review requirement | Where fixed |
|---|---|
| 1. Replace the unsupported S23 reference counts with exact reproducible counts; separate tracked vs untracked; prose ≠ links; identify active edit set; fresh scan after ruling | §1.1–1.5, §2.2, §3.2, §5.1; zero-link proof §1.4 |
| 2. Q1 real texts, no `git rm` on absent file, ignore entry not required, C2 owns GEMINI path, tracking vs ownership, AGENTS also absent/ignored, full L420 quote | §2.1–2.4 |
| 3. Q2 active docs vs historical, no forced link rewrite, root 8→7 and `docs/history/` archive effect | §3.1–3.5 |
| 4. Q5 values must change, footer scope expansion, per-row provenance and inspected scope, blocked or ready, no new runs, D-007, one exact banner inside L18–26 | §4.1–4.4 |
| 5. Repo-wide gate restored (open at 86 real failures), README-only diagnostic only, `uv pip install` and `git grep` checks recorded | §5 |

---

## 7. Constraints and non-goals

- No ruling is made here; options and consequences only.
- No source, plan, README, `.gitignore`, `GEMINI.md`, `AGENTS.md` or `memdio-issues.md` edit was
  made; no `git rm`/`git mv`/`git add`/commit; no benchmark or rebuild.
- The S23 prep and its detail file remain untouched as historical records; this file supersedes
  their disputed claims only for voting purposes.

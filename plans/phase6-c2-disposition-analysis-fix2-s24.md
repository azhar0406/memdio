# Phase 6 — C2 disposition analysis (session 24, FIX2 of S23 REDO)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY analysis.
**Owns / writes:** this file only. No source document was edited; no git mutating command was run;
no benchmark was run.
**Purpose:** revise `plans/phase6-c2-disposition-analysis-fix-s24.md` to satisfy all required
changes in `plans/review-phase6-c2-disposition-analysis-fix-s24.md` (verdict CHANGES_REQUESTED).
The sourcing verdict, Q2-keep recommendation and Q5-banner recommendation are unchanged;
the provenance-search scope and owner-dependent action consistency are fixed.
A change-to-change disposition map is in **§7**.

**Scope:** independent re-analysis of the three user-gated C2 questions — **Q1** `GEMINI.md`,
**Q2** `memdio-issues.md`, **Q5** `README.md` perf table — with fresh counts, options, consequences
and a recommendation read against `decisions.md` and `plans/phase6-execution-plan.md`.

---

## Method / reproduction

All counts below were re-measured **2026-12-17T07:15:00Z** (timestamp recorded with the fresh
outputs). Re-run immediately before any ruling is executed.

**Tracked line and unique-file counts** (explicit commands):

```bash
git grep -n GEMINI | wc -l                    # tracked GEMINI lines      -> 62
git grep -n GEMINI -- '*.md' | wc -l          # tracked GEMINI *.md lines -> 61
git grep -l GEMINI | wc -l                    # unique tracked files      -> 15
git grep -n memdio-issues | wc -l             # tracked memdio lines      -> 36
git grep -n memdio-issues -- '*.md' | wc -l   # tracked memdio *.md lines -> 36
git grep -l memdio-issues | wc -l             # unique tracked files      -> 15
git log --all --oneline -- GEMINI.md AGENTS.md | wc -l   # commits in refs checked -> 0
```
The S23 snapshot (61 / 15 and 35 / 15) has drifted to **62 lines / 15 files** and
**36 lines / 15 files**; this confirms the shared-tree warning.

**Working-tree occurrence / line / file counts** — the *actual executable* Python.
Exclusions: `.git`, any `.venv*`, `node_modules`, `target`, `dist`, `.cao-tasks`, and
the `phase5-results/source-snapshot-s24/tree/` copy (a duplicated archive of the same documents,
to avoid double-counting). Other `phase5-results` blocks (e.g. benchmarks) are included.

```bash
python3 - <<'PY'
import pathlib
skip = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks'}
snapshot_copy = 'phase5-results/source-snapshot-s24/tree'
for term in ['GEMINI', 'GEMINI.md', 'AGENTS.md', 'memdio-issues', 'memdio-issues.md']:
    occ = lines = files = 0
    for p in pathlib.Path('.').rglob('*'):
        if not p.is_file() or any(part in skip or part.startswith('.venv') for part in p.parts):
            continue
        if snapshot_copy in str(p): continue
        txt = p.read_text(encoding='utf-8', errors='ignore')
        c = txt.count(term)
        if c:
            occ += c; files += 1
            lines += sum(1 for ln in txt.splitlines() if term in ln)
    print(f'{term!r}: {occ} occurrences / {lines} lines / {files} files')
PY
```
Fresh output (2026-12-17T07:15:00Z): `GEMINI` **386 / 336 / 48**; `GEMINI.md` **249 / 224 / 39**;
`AGENTS.md` **186 / 160 / 32**; `memdio-issues` **218 / 193 / 45**; `memdio-issues.md`
**137 / 122 / 41**.

**Target-aware Markdown link scan** (Zero output is evidence):

```bash
python3 - <<'PY'
import pathlib, re
targets = ['GEMINI.md', 'AGENTS.md', 'memdio-issues.md']
inline = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
refdef = re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)', re.M)
skip = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks'}
hits = []
for p in pathlib.Path('.').rglob('*.md'):
    if any(part in skip or part.startswith('.venv') for part in p.parts):
        continue
    txt = p.read_text(encoding='utf-8', errors='ignore')
    for dest in [m.group(1) for m in inline.finditer(txt)] + [m.group(1) for m in refdef.finditer(txt)]:
        for t in targets:
            if t in dest:
                hits.append((str(p), dest))
print('target-aware link hits:', len(hits))
PY
```
Fresh output: **`target-aware link hits: 0`**.

**Per-literal provenance search** — used for the table in §3.1.
Same exclusions as the working-tree scan (excludes only the snapshot copy).

```bash
python3 - <<'PY'
import pathlib
skip = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks'}
snapshot_copy = 'phase5-results/source-snapshot-s24/tree'
for lit in ['67ms', '15ms', '<1ms', '150ms', '127ms']:
    hits = [str(p) for p in pathlib.Path('.').rglob('*')
            if p.is_file()
            and not any(part in skip or part.startswith('.venv') for part in p.parts)
            and snapshot_copy not in str(p)
            and lit in p.read_text(encoding='utf-8', errors='ignore')]
    print(lit, len(hits), sorted(hits))
PY
```
Fresh output: Each literal had **13 hits**, all of which are `README.md` or derivative planning/review notes.

**Explicit Evidence Scans (Phase 4 and Phase 5 results)** — to ensure the "no measurement artifact" claim is absolute.

```bash
# Scan entire Phase 4 results (153 files)
python3 - <<'PY'
import pathlib
literals = ['67ms', '15ms', '<1ms', '150ms', '127ms']
p4 = pathlib.Path('phase4-results')
for lit in literals:
    hits = [str(p) for p in p4.rglob('*') if p.is_file() and lit in p.read_text(encoding='utf-8', errors='ignore')]
    print(f'Phase 4 {lit}: {len(hits)} hits')
PY

# Scan Phase 5 results (excluding snapshot copy)
python3 - <<'PY'
import pathlib
literals = ['67ms', '15ms', '<1ms', '150ms', '127ms']
p5 = pathlib.Path('phase5-results')
snapshot_copy = 'source-snapshot-s24/tree'
for lit in literals:
    hits = [str(p) for p in p5.rglob('*') if p.is_file() and snapshot_copy not in str(p) and lit in p.read_text(encoding='utf-8', errors='ignore')]
    print(f'Phase 5 {lit}: {len(hits)} hits')
PY
```
Fresh output: **All zero hits.** No measurement artifact in the inspected tree contains any of the five literals.

---

## Governing rulings this analysis is bound by (corrected)

| source | ruling | consequence here |
|---|---|---|
| `decisions.md` **D-006** (L44–47) | superseded root artifacts are **moved (archived), not deleted** | deletion is the exception; do not delete live content to satisfy a pointer convention |
| `decisions.md` **D-007** (L50; ratified in USER RULINGS) | **E3=B rescope defers the specific `semantic speedup >= 1.3x` gate** out of Phase 0 | Q5 must not reintroduce the withdrawn `>=1.3x` claim; plain latencies only. No general ban on speedup prose is inferred. |
| `decisions.md` **D-010** (L64–71) | removed **named** Claude files (`CLAUDE.md`, etc.) | D-010 **does not mention `GEMINI.md` or `AGENTS.md`**, and **does not prohibit restoring pointer files from history**. |
| `decisions.md` **D-011** (L87–90) | authorized a **specific** `phase2-python-ci` push | It is a one-off push authorization, **not** a general "this round is local-only" rule. |
| **`decisions.md:62`** and execution plan §5 item 4 | no `git push`/PR/tag/release until the user authorises | the binding publication constraint |
| `plans/phase6-docs-consolidation-plan.md:420` (§8 success criterion) | root holds **exactly one** agent pointer (`AGENTS.md`) **or two** (`AGENTS.md` + bannered `GEMINI.md`) | both variants require `AGENTS.md` present; with it absent the current state is **zero** pointers, not the required one |
| execution plan §4 C2 (L155–158) | C2 may edit only `GEMINI.md`, `memdio-issues.md`, `README.md` **L18–26** | any `.gitignore`, `status.md`, plan, chapter or L28 footnote change is **outside C2** and needs another owner |
| execution plan §5 items 1/2/5 | Q1, Q2, Q5 are **user decisions** | this document recommends; it never decides |

**Evidence statement (kept qualified):** the checkout-wide `git log --all` and `rglob` scans prove
only that the files are absent from *this checkout and the refs checked*; they cannot prove
unrecoverability from other clones, hosts, backups or unreachable objects.

---

## 0. Recommendation summary

| ruling | recommendation | decisive fact |
|---|---|---|
| **Q1** `GEMINI.md` | **Option A — retire GEMINI; leave pointer creation/policy unresolved** | `GEMINI.md` **and** `AGENTS.md` are both absent. The consolidation-plan:420 criterion needs `AGENTS.md`; current state is **zero** pointers. Creating/tracking `AGENTS.md` is outside C2. |
| **Q2** `memdio-issues.md` | **Option A — keep at root as the live issues log** | Its single entry carries an **open** follow-up; it is neither superseded nor static, so D-006 gives no basis to archive it. |
| **Q5** perf table | **Option B — UNVERIFIED four-line banner now; Option A (source every number) as a separate benchmark task** | No measurement artifact in the inspected tree contains any of the five literal values; Phase 4 reports different operations and different medians. |

**Cross-cutting:** all three dispositions produce **zero Markdown link rewrites** (§Method scan). This is
*a different claim from "all mentions are frozen prose"*: the tracked mentions include **operative
instructions in active planning documents** (`.gitignore` L199–200, the execution plan, the
consolidation plan, the merge map, the chunk precheck and the ops plan) which a no-op Q1 must supersede through an authorized owner. Active documents and append-only records are separated with their consequences in **§4.4**.

---

## 1. Q1 — `GEMINI.md` (delete vs banner)

### 1.1 Fresh live facts

| check | result on 2026-12-17T07:15:00Z |
|---|---|
| `ls GEMINI.md` | **absent** |
| `ls AGENTS.md` | **absent** — the canonical single pointer required by consolidation-plan:420 does not exist here |
| `git ls-files --error-unmatch GEMINI.md` | untracked / not in the index (same for `AGENTS.md`) |
| `.gitignore` | `L199 AGENTS.md`, `L200 GEMINI.md` under `# Per-tool agent instruction stubs` — a config rule, **not prose** |
| `git log --all --oneline -- GEMINI.md AGENTS.md` | **no commits** in the refs checked |
| tracked references | **62 lines / 15 files** (incl. `.gitignore`); **61** of those lines in `*.md` |
| working-tree references | `GEMINI` **386 occurrences / 336 lines / 48 files** (§Method command) |
| Markdown link targets | **0** (target-aware scan) |

Files with tracked mentions: `.gitignore`, `plans/phase-plan-r3.md`, `plans/phase6-chunk-precheck.md`,
`plans/phase6-consolidation-dryrun.md`, `plans/phase6-docs-consolidation-plan.md`,
`plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`, `plans/phase6-ops-docs.md`,
`plans/phase6-stale-claims-20261212.md`, `plans/review-phase-plan-r4-staleness-20261212.md`,
`plans/review-phase6-chunk-precheck-20261212.md`, `plans/review-phase6-consolidation-20261212.md`,
`plans/review-r9-phase-plan-r2.md`, `plans/untracked-inventory.md`, `status.md`.

**Not all of these are frozen history.** `.gitignore` is a live config rule; the execution plan,
consolidation plan, merge map (`phase6-docs-merge-map.md:47–48` supplies the exact editorial
instruction), chunk precheck and ops plan contain **operative Q1/Q2 instructions**. Only the review
records, `phase-plan-r3.md`, `untracked-inventory.md` and `status.md` are append-only historical
narrative. See **§4.4** for the split and the owner of each consequence.

### 1.2 Pointer-state analysis (why "already satisfied" is wrong)

`plans/phase6-docs-consolidation-plan.md:420` requires **one** pointer (`AGENTS.md`) **or two**
(`AGENTS.md` + bannered `GEMINI.md`). Both alternatives assume `AGENTS.md` exists. It does not
(§1.1), so this checkout has **zero** agent pointers. A no-op on `GEMINI.md` therefore does **not**
satisfy the single-pointer success criterion — it only retires one of the two old stubs. The
accurate frame for Option A is **"retire `GEMINI.md` and leave pointer creation/policy
unresolved."** Creating or tracking `AGENTS.md` is **outside C2's file set** and requires separate
authorization; this analysis does not identify an authorized existing canonical pointer.

### 1.3 Options and consequences

| | **A — retire GEMINI; pointer policy unresolved** | **B — re-create `GEMINI.md` with a banner pointing to `AGENTS.md`/README** |
|---|---|---|
| action | record `GEMINI.md`'s retirement as the disposition; edit no bytes in C2 (the file is already absent). Record the decision and have stale executable instructions superseded by an authorized owner (§4.4) | create a new gitignored `GEMINI.md` banner; `git add -f` to commit it (possible — a `.gitignore` edit is *not* technically required) |
| rule fit | matches the C2 file set without inventing a pointer; leaves the one-pointer criterion to its owner | restores a file the repo deliberately ignores as a near-identical squad stub; needs a policy change plus forced tracking |
| pointer state | still **zero** pointers — `AGENTS.md` remains absent and outside C2 | **one** pointer at most (`GEMINI.md`); **only `GEMINI.md` is in C2's set**. `AGENTS.md` would be a separate, unauthorized file |
| fresh checkout | stays clean | banner disappears unless force-tracked; if force-tracked, `GEMINI.md` returns as a tracked near-identical stub |
| reference churn | none from C2; stale *active* instructions must be superseded by their owner | 62 tracked mentions still describe a file that was absent at R4/R9; a banner does not make them accurate |
| ownership | within C2: disposition record only; outside C2: creating/tracking `AGENTS.md`, `.gitignore`/`status.md` cleanup and superseding active instructions | new `GEMINI.md` is in C2's file set, but the pointer policy and any `AGENTS.md` creation are user rulings, not C2 inferences |
| risk | none to links or build | adds a tracked file future checkouts must keep in sync; reopens a pointer-policy question that D-010 did not decide |

### 1.4 Recommendation — **A, recorded as "retire GEMINI; pointer policy unresolved"**

Record that `GEMINI.md` is retired (absent, untracked, ignored, no commits in checked refs) and that
**no pointer-creation policy decision is made here** — `AGENTS.md` is absent, and creating/tracking
it is outside C2. Do **not** claim the single-pointer criterion of consolidation-plan:420 is
already met; with zero pointers it is not. Do **not** recreate `GEMINI.md`. Within C2 no byte is
edited. Outside C2, the decision must be recorded and the stale **active** Q1 instructions
(`.gitignore` L200 and the operative plan/merge-map/precheck/ops text) must be superseded by an
authorized owner; review records and `status.md` remain append-only history (§4.4).

---

## 2. Q2 — `memdio-issues.md` (keep at root vs move to `docs/history/`)

### 2.1 Fresh live facts

| check | result on 2026-12-17T07:15:00Z |
|---|---|
| file | **present**, 376 bytes, **tracked** |
| content | one dated entry (`## 2026-12-11 (session 4)`) about a `memdio decode` CRC mismatch, ending **"Not a blocker; flagged for a future store-integrity check."** — an **open** follow-up |
| tracked references | **36 lines / 15 files**; **36** in `*.md` |
| working-tree references | `memdio-issues` **218 occurrences / 193 lines / 45 files** (§Method command) |
| Markdown link targets | **0** (target-aware scan) |

Files with tracked mentions: `plans/phase-plan-r3.md`, `plans/phase-plan-r4.md`, `plans/phase-plan-r5.md`,
`plans/phase6-chunk-precheck.md`, `plans/phase6-consolidation-dryrun.md`, `plans/phase6-docs-consolidation-plan.md`,
`plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`, `plans/phase6-stale-claims-20261212.md`,
`plans/review-phase-plan-r4-staleness-20261212.md`, `plans/review-phase6-chunk-precheck-20261212.md`,
`plans/review-phase6-consolidation-20261212.md`, `plans/review-r11-phase-plan-r3.md`,
`plans/review-r12-phase-plan-r4.md`, `status.md`.

### 2.2 Options and consequences

| | **A — keep at root as the live issues log** | **B — `git mv` to `docs/history/` as a static record** |
|---|---|---|
| semantics | an open item stays visible in the root tracker | an open item is filed as history and likely goes stale |
| D-006 fit | consistent: D-006 archives **superseded** artifacts; this file is not superseded | misapplies D-006 — move is for superseded material, not live trackers |
| references | 36 prose mentions remain accurate | mentions calling it a root issues log become stale; no links break, but **active reference updates** (`phase6-docs-merge-map.md:48` "update 8 refs", chunk-precheck, consolidation plan) are needed and require an **owner outside C2** |
| work / risk | none | one `git mv`; a **status note** (exec-plan §5 item 2 / merge map) and active reference updates require an owner outside C2; reviewer must confirm the CRC item is genuinely closed before archiving |
| ownership | no edit needed (C2 may append a status line) | `git mv` is in C2's file set, but moving an open tracker, its status note and the reference updates are a user decision / outside-C2 work |

### 2.3 Recommendation — **A (keep)**

Keep the file at root. The CRC item is explicitly "flagged for a future store-integrity check", so
the log is live, not static. Option A is the only option with zero prose drift in C2; however,
any decision to move this file in the future would require an authorized owner outside C2 to
manage the resulting status notes and active reference updates.

---

## 3. Q5 — `README.md` perf table (verify each number vs UNVERIFIED banner)

### 3.1 Fresh live facts

The table and its footnote are at `README.md` L18–28; C2 may edit **only L18–26**:

```
## Performance

| Operation | Time |
|-----------|------|
| Store memory | 67ms¹ |
| Retrieve memory | 15ms¹ |
| Word search (FTS5) | <1ms¹ |
| Semantic search | 150ms¹ |
| MCP server cold start | 127ms¹ |

¹ These are single-run measurements... [L28 footnote: outside C2 window]
```

**Provenance search performed (2026-12-17T07:15:00Z).** Working-tree search (excluding only the
snapshot copy) found each literal in precisely **13 files**, all of which are `README.md` or
derivative planning/review notes.

**Explicit Evidence Scans:**
- **Phase 4 Results (153 files):** 0 hits for all five literals.
- **Phase 5 Results (filtered, 57 files):** 0 hits for all five literals.

No measurement artifact, timing JSON, gate JSON or benchmark summary in the inspected tree
contains any of the five values.

**Spaced `15 ms` — narrowed claim.** The near-match with a space occurs, **within
Phase 4**, in only the two raw gate files:
- `phase4-results/a37/results/short/raw-a37-short-r02-a1/bench_gate.md:25` — "… 20.015 ms …";
- `phase4-results/mac2/results/long/raw-mac-long-r01-a1/bench_gate.md:25` — "… 3.215 ms …".
It also appears in pre-existing derivative prose. None supplies qualifying measurement
provenance.

**Scope qualification (kept):** this establishes *no qualifying source identified in the inspected
tree*, not a universal impossibility.

**Phase 4 evidence (contrast, not provenance).** All six `postfix-parity-summary.md` files report
`statistic: median_of_round_mean_ms`, `n=5`, IQR, and `claim status: semantic_1_3x =
WITHDRAWN_SCOPE_B` (D-007):’S a separate benchmark task for verified median+n results.

### 3.2 Options and consequences

| | **A — verify each number (≥5-repeat median+IQR)** | **B — UNVERIFIED banner** |
|---|---|---|
| feasibility today | **blocked**: 4 rows have no qualifying source in the inspected tree; the 5th (150 ms semantic) is not supported by any Phase 4 semantic median (all six ≤ 67.73 ms) and cannot be reintroduced as a speedup under D-007 | immediate; **one four-line block** inside L18–26 (see §3.3) |
| work | extend the profiling harness to IQR, add a cold-start measurement and FTS5/store/retrieve cases, run ≥5 repeats, commit results | keep values byte-identical, add the four-line banner block |
| consequence if done badly | inventing provenance or reusing Phase 4 medians would be a false attribution and a D-007 conflict | readers see lower-confidence numbers; no data is falsified |
| ownership | **split:** generating new ≥5-repeat median+IQR/cold-start evidence is **outside C2** (new owner / benchmark task); the subsequent `README.md` **L18–26 rewrite remains within C2's declared file set** unless the supervisor explicitly reassigns it | inside C2's allowed `README.md` L18–26 window |
| link impact | none | none |

### 3.3 Recommendation — **B now; A as a separate benchmark task**

Add **one four-line block** inside **L18–26**, immediately after the table, without changing any
number or the L28 footnote.

```
> UNVERIFIED — these are single-run development figures; no qualifying provenance
> (host, n, IQR or SHA) was identified for any row. See Phase 4 results for
> verified median+n benchmarks of different operations; do not read them as
> provenance for these figures.
```

Do **not** delete or replace the five numbers — that would be a substantive product-doc edit, not a
sourcing fix. Do **not** add a "1.3× faster" claim; D-007 withdrew that specific gate. Defer option A
to a dedicated benchmark task that produces host/n/median+IQR evidence for all five operations;
when (and only when) that evidence exists, the L18–26 rewrite that consumes it stays in C2's file
set unless explicitly reassigned.

---

## 4. Cross-cutting findings

1. **No link rewrites.** 62 GEMINI and 36 memdio-issues tracked lines are mentions; the
   target-aware scan (§Method) finds 0 + 0 + 0 link targets to GEMINI/AGENTS/memdio-issues.
2. **A README-only link run is diagnostic, not the exit gate.** Execution plan §4 C2 requires the
   repository-wide `python3 scripts/check_relative_links.py` to be clean.
3. **C2's file set is the binding constraint — but not every consequence fits in it.** The three
   disposition *edits* fit inside `GEMINI.md` / `memdio-issues.md` / `README.md` L18–26, and
   `.gitignore` L200, `status.md`, plan files and the L28 footnote stay untouched by C2.
4. **Active instructions vs historical mentions.** The tracked mentions split as follows:

   | class | documents | consequence / owner |
   |---|---|---|
   | live config (not prose) | `.gitignore` L199–200 | records the ignore policy; changing it is outside C2, owner TBD |
   | active instruction documents | `phase6-execution-plan.md` §4/§5, `phase6-docs-consolidation-plan.md` (incl. :420), `phase6-docs-merge-map.md:47–48`, `phase6-chunk-precheck.md`, `phase6-ops-docs.md` | contain **operative Q1/Q2 instructions**. A no-op Q1 still needs the decision recorded and these stale executable instructions **superseded by an authorized owner outside C2**; a Q2 move needs its status note + ref updates similarly owned. |
   | append-only historical records | review records, `phase-plan-r3.md`, `untracked-inventory.md`, `status.md` | frozen narrative; left byte-exact, no edit implied |

5. **Historical counts are not edit sets.** Do not rewrite frozen review or plan text to match a new count.
6. **The rulings do not conflict.** Q1's disposition needs no C2 edit but an authorized record and
   supersession; Q2 needs no C2 edit (B adds outside-C2 work); Q5 needs **one four-line banner
   block** in L18–26.

---

## 5. Verification commands for the executing chunk (read-only)

```bash
# Q1 / Q2 — confirm dispositions and absence (capture a fresh timestamp first)
date -u '+%Y-%m-%dT%H:%M:%SZ'
ls -l GEMINI.md AGENTS.md memdio-issues.md 2>&1
git grep -n GEMINI        | wc -l     # tracked lines   (fresh: 62)
git grep -l GEMINI        | wc -l     # unique files    (fresh: 15)
git grep -n memdio-issues | wc -l     # tracked lines   (fresh: 36)
git grep -l memdio-issues | wc -l     # unique files    (fresh: 15)

# Zero-link evidence — VALID scan
python3 - <<'PY'
import pathlib, re
targets = ['GEMINI.md','AGENTS.md','memdio-issues.md']
inline = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
refdef = re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)', re.M)
skip = {'.git','node_modules','target','dist','.cao-tasks'}
hits=[(str(p),d) for p in pathlib.Path('.').rglob('*.md')
      if not any(x in skip or x.startswith('.venv') for x in p.parts)
      for d in [m.group(1) for m in inline.finditer(p.read_text(encoding='utf-8',errors='ignore'))]
               + [m.group(1) for m in refdef.finditer(p.read_text(encoding='utf-8',errors='ignore'))]
      if any(t in d for t in targets)]
print('target-aware link hits:', len(hits))
PY

# Q5 — confirm the four-line banner landed inside the allowed window
sed -n '18,28p' README.md
git diff -- README.md
```

---

## 6. Blocking requirements for an outside-C2 owner

The following tasks are required for completion of the C2 workflow but fall outside the C2 allowed file set or are user ratings:

1. **Q1 Decision Record & Supersession:** Record the `GEMINI.md` retirement decision in a suitable result record and supersede the stale operative instructions in `.gitignore` L200, the execution plan, consolidation plan, merge map, chunk precheck and ops plan.
2. **Q2 Disposition Decision:** If Option B (Archive) is chosen, an owner must resolve the `memdio-issues.md` CRC item and manage the resulting status note and active reference updates in planning documents.
3. **Q5 Evidence Generation:** Produce new ≥5-repeat median+IQR/cold-start evidence for all five operations. (The subsequent rewrite of L18–26 stays in C2).
4. **Publication:** Manage the final `git push`/PR/tag/release upon user authorization.

---

## 7. Disposition of the S23 review's required changes

| # | Required change (review) | Where fixed here |
|---|---|---|
| 1 | Do not claim Q1's single-pointer outcome is already satisfied; AGENTS.md also absent → zero pointers; creating/tracking AGENTS outside C2; Option B cannot claim two stubs return | §0, §1.1, **§1.2**, §1.3, §1.4; pointer criterion cited to `phase6-docs-consolidation-plan.md:420` |
| 2 | Separate active instructions from historical mentions and assign consequences; no-op Q1 still needs decision recorded + stale active instructions superseded by authorized owner; Q2-B status note needs outside-C2 owner; don't claim all prose unchanged | §0 cross-cutting, §1.1, §1.3, §1.4, §2.2, §2.3, **§4.3, §4.4** |
| 3 | Replace failing `grep '\]\('`; supply actual executable Python for working-tree counts, unique-file tracked commands, exact per-literal provenance command/exclusions; record timestamp with fresh outputs | **§Method** (timestamp `2026-12-17T07:15:00Z`, all four commands + fresh outputs), §5 |
| 4 | Correct D-010/D-011/D-007 characterizations; cite real no-push rule (`decisions.md:62`, exec-plan §5 item 4); keep qualified evidence statement; remove D-010 restoration prohibition | §Governing rulings, §1.4, §3.2, §6 |

# Phase 6 — C2 disposition analysis (session 24, FIX of S23 REDO)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY analysis.
**Owns / writes:** this file only. No source document was edited; no git mutating command was run;
no benchmark was run.
**Purpose:** revise `plans/phase6-c2-disposition-analysis-s23.md` to satisfy all six required
changes in `plans/review-phase6-c2-disposition-analysis-s23.md` (verdict CHANGES_REQUESTED).
The sourcing verdict, Q2-keep recommendation and Q5-banner recommendation are unchanged; only
the disputed framing, evidence commands, decision citations and internal consistency are fixed.
A change-to-change disposition map is in **§7**.

**Scope:** independent re-analysis of the three user-gated C2 questions — **Q1** `GEMINI.md`,
**Q2** `memdio-issues.md`, **Q5** `README.md` perf table — with fresh counts, options, consequences
and a recommendation read against `decisions.md` and `plans/phase6-execution-plan.md`.

---

## Method / reproduction

All counts below were re-measured **2026-12-17T04:33:57Z** (timestamp recorded with the fresh
outputs). Re-run immediately before any ruling is executed: this is a shared tree and counts
drift as documents are added.

**Tracked line and unique-file counts** (explicit commands; a *line* is a `git grep -n` output
line, an *occurrence* is `str.count` over file text, a *file* is a distinct path):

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
**36 lines / 15 files**; this confirms the shared-tree warning rather than a bad historical count.

**Working-tree occurrence / line / file counts** — the *actual executable* Python (S23 left only a
comment here). Exclusions: `.git`, any `.venv*`, `node_modules`, `target`, `dist`, `.cao-tasks`, and
the `phase5-results/source-snapshot-s24/tree/` copy (a duplicated archive of the same documents,
counted separately below):

```bash
python3 - <<'PY'
import pathlib
skip = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks', 'phase5-results'}
for term in ['GEMINI', 'GEMINI.md', 'AGENTS.md', 'memdio-issues', 'memdio-issues.md']:
    occ = lines = files = 0
    for p in pathlib.Path('.').rglob('*'):
        if not p.is_file() or any(part in skip or part.startswith('.venv') for part in p.parts):
            continue
        txt = p.read_text(encoding='utf-8', errors='ignore')
        c = txt.count(term)
        if c:
            occ += c; files += 1
            lines += sum(1 for ln in txt.splitlines() if term in ln)
    print(f'{term!r}: {occ} occurrences / {lines} lines / {files} files')
PY
```

Fresh output (2026-12-17T04:33:57Z): `GEMINI` **275 / 243 / 42**; `GEMINI.md` **187 / 172 / 35**;
`AGENTS.md` **131 / 119 / 29**; `memdio-issues` **146 / 130 / 37**; `memdio-issues.md`
**98 / 90 / 35**. Including the `phase5-results/source-snapshot-s24/tree/` copy roughly doubles
these (e.g. `GEMINI` 550 / 486 / 84, `memdio-issues` 294 / 262 / 75) — it is an archive copy, not
additional live documents.

**Target-aware Markdown link scan** — replaces S23's `git grep … | grep '\]\('`, which fails in the
shell with `grep: Unmatched ( or \(` (BRE treats `\(` as an opening group). *Zero output from a
failing pipeline is not evidence of zero links.* This scan parses inline links `](dest)`, image
links `![](dest)` and reference definitions `[label]: dest`, and matches targets by filename:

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

Fresh output: **`target-aware link hits: 0`**, consistent with the repository checker
`scripts/check_relative_links.py`'s extractor.

**Per-literal provenance search** — the exact command behind the table in §3.1 (same skip set as
the working-tree scan):

```bash
python3 - <<'PY'
import pathlib
skip = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks', 'phase5-results'}
for lit in ['67ms', '15ms', '<1ms', '150ms', '127ms']:
    hits = [str(p) for p in pathlib.Path('.').rglob('*')
            if p.is_file()
            and not any(part in skip or part.startswith('.venv') for part in p.parts)
            and lit in p.read_text(encoding='utf-8', errors='ignore')]
    print(lit, len(hits), sorted(hits))
PY
```

---

## Governing rulings this analysis is bound by (corrected)

| source | ruling | consequence here |
|---|---|---|
| `decisions.md` **D-006** (L44–47) | superseded root artifacts are **moved (archived), not deleted** | deletion is the exception; do not delete live content to satisfy a pointer convention |
| `decisions.md` **D-007** (L50; ratified in USER RULINGS) | **E3=B rescope defers the specific `semantic speedup >= 1.3x` gate** out of Phase 0 — it withdraws *that one claimed gate*, not every conceivable speedup statement | Q5 must not reintroduce the withdrawn `>=1.3x` claim; plain latencies only. No general ban on speedup prose is inferred. |
| `decisions.md` **D-010** (L64–71) | removed **named** Claude files (`CLAUDE.md`, `WARP.md`, `CLAUDE_INTEGRATION.md`, `.claude/`) and declined to rewrite the 24 `Co-Authored-By: Claude` trailers; local docs-only commit `3a98779`, not pushed | D-010 **does not mention `GEMINI.md` or `AGENTS.md`**, does not establish they were removed as attribution documents, and **does not prohibit restoring pointer files from history**. No such prohibition is asserted here. |
| `decisions.md` **D-011** (L87–90) | authorized a **specific** `phase2-python-ci` push (`753805d..ceced5f`) and declined the trailer rewrite | It is a one-off push authorization, **not** a general "this round is local-only" rule. |
| **`decisions.md:62`** (USER RULINGS "Push / tag / release — NOT AUTHORIZED") **and execution plan §5 item 4** | the actual no-push rule: no `git push`/PR/tag/release until the user authorises | the binding publication constraint — cited from its real source, not from D-010/D-011 |
| `plans/phase6-docs-consolidation-plan.md:420` (§8 success criterion) | root holds **exactly one** agent pointer (`AGENTS.md`) **or two** (`AGENTS.md` + bannered `GEMINI.md`) | both variants require `AGENTS.md` present; with it absent the current state is **zero pointers**, not the required one |
| execution plan §4 C2 (L155–158) | C2 may edit only `GEMINI.md`, `memdio-issues.md`, `README.md` **L18–26** | any `.gitignore`, `status.md`, plan, chapter or L28 footnote change is **outside C2** and needs another owner |
| execution plan §5 items 1/2/5 | Q1, Q2, Q5 are **user decisions** | this document recommends; it never decides |

**Evidence statement (kept qualified):** the checkout-wide `git log --all` and `rglob` scans prove
only that the files are absent from *this checkout and the refs checked*; they cannot prove
unrecoverability from other clones, hosts, backups or unreachable objects. Neither option asserts
global unrecoverability.

---

## 0. Recommendation summary

| ruling | recommendation | decisive fact |
|---|---|---|
| **Q1** `GEMINI.md` | **Option A — retire GEMINI; leave pointer creation/policy unresolved** (a *recorded disposition*, **not** a claim that the single-pointer exit criterion is already met) | `GEMINI.md` **and** `AGENTS.md` are both absent, untracked and gitignored, with no commits in checked refs. The consolidation-plan:420 criterion needs `AGENTS.md`; current state is **zero** pointers. Creating/tracking `AGENTS.md` is outside C2. |
| **Q2** `memdio-issues.md` | **Option A — keep at root as the live issues log** | Its single entry carries an **open** follow-up; it is neither superseded nor static, so D-006 gives no basis to archive it, and moving it fixes no link. |
| **Q5** perf table | **Option B — UNVERIFIED four-line banner now; Option A (source every number) as a separate benchmark task** | No measurement artifact in the inspected tree contains any of the five literal values; Phase 4 reports different operations and different medians. |

**Cross-cutting:** all three dispositions produce **zero Markdown link rewrites** — measured 0
GEMINI, 0 AGENTS and 0 memdio-issues link-target lines with the §Method target-aware scan. This is
*a different claim from "all mentions are frozen prose"*: the tracked mentions include **operative
instructions in active planning documents** (`.gitignore` L199–200, the execution plan, the
consolidation plan, the merge map at `phase6-docs-merge-map.md:47–48`, the chunk precheck and the
ops plan) which a no-op Q1 must supersede through an authorized owner. Active documents and
append-only records are separated with their consequences in **§4.4**.

---

## 1. Q1 — `GEMINI.md` (delete vs banner)

### 1.1 Fresh live facts

| check | result on 2026-12-17T04:33:57Z |
|---|---|
| `ls GEMINI.md` | **absent** |
| `ls AGENTS.md` | **absent** — the canonical single pointer required by consolidation-plan:420 does not exist here |
| `git ls-files --error-unmatch GEMINI.md` | untracked / not in the index (same for `AGENTS.md`) |
| `.gitignore` | `L199 AGENTS.md`, `L200 GEMINI.md` under `# Per-tool agent instruction stubs (squad-generated, near-identical)` — a config rule, **not prose** |
| `git log --all --oneline -- GEMINI.md AGENTS.md` | **no commits** in the refs checked |
| tracked references | **62 lines / 15 files** (incl. `.gitignore`); **61** of those lines in `*.md` |
| working-tree references | `GEMINI` **275 occurrences / 243 lines / 42 files** (§Method command) |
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
narrative. See **§4.4** for the split and the owner of each consequence. None is a link that would
break if the file stays absent.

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
| pointer state | still **zero** pointers — `AGENTS.md` remains absent and outside C2 | **one** pointer at most (`GEMINI.md`); **only `GEMINI.md` is in C2's set**. `AGENTS.md` would be a separate, unauthorized file — so it is wrong to say "two stubs simply return." |
| fresh checkout | stays clean | banner disappears unless force-tracked; if force-tracked, `GEMINI.md` returns as a tracked near-identical stub (not a second stub unless `AGENTS.md` is separately authorized) |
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
authorized owner; review records and `status.md` remain append-only history (§4.4). D-010 gives no
basis either to prohibit or to authorize restoring pointer files — that question is left open.

---

## 2. Q2 — `memdio-issues.md` (keep at root vs move to `docs/history/`)

### 2.1 Fresh live facts

| check | result on 2026-12-17T04:33:57Z |
|---|---|
| file | **present**, 376 bytes, **tracked** |
| content | one dated entry (`## 2026-12-11 (session 4)`) about a `memdio decode` CRC mismatch, ending **"Not a blocker; flagged for a future store-integrity check."** — an **open** follow-up |
| tracked references | **36 lines / 15 files**; **36** in `*.md` |
| working-tree references | `memdio-issues` **146 occurrences / 130 lines / 37 files** (§Method command) |
| Markdown link targets | **0** (target-aware scan) |

Files with tracked mentions: `plans/phase-plan-r3.md`, `plans/phase-plan-r4.md`, `plans/phase-plan-r5.md`,
`plans/phase6-chunk-precheck.md`, `plans/phase6-consolidation-dryrun.md`, `plans/phase6-docs-consolidation-plan.md`,
`plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`, `plans/phase6-stale-claims-20261212.md`,
`plans/review-phase-plan-r4-staleness-20261212.md`, `plans/review-phase6-chunk-precheck-20261212.md`,
`plans/review-phase6-consolidation-20261212.md`, `plans/review-r11-phase-plan-r3.md`,
`plans/review-r12-phase-plan-r4.md`, `status.md`.

Plan-level counts differ by scope and drift: execution plan §2 row 7 says **8** refs; the R9/R12
reviews called the file untracked at that time; `status.md` records 33/14 at one point and the vote
prep 75 refs. All are snapshots under different scopes (tracked vs working tree, line vs
occurrence, whole repo vs `plans/`). The 2026-12-17 values above supersede them for this analysis.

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
the log is live, not static. If the supervisor considers the item closed, the correct order is:
close/resolve the item in the log first, then re-present option B with evidence — not move first and
declare it historical. This is the only option with zero prose drift and no new owner needed.
Option B would **not** be a pure C2 edit: its status note and active reference updates need an
authorized owner outside C2.

---

## 3. Q5 — `README.md` perf table (verify each number vs UNVERIFIED banner)

### 3.1 Fresh live facts

The table and its footnote are at `README.md` L18–28; C2 may edit **only L18–26**:

## Performance

| Operation | Time |
|-----------|------|
| Store memory | 67ms¹ |
| Retrieve memory | 15ms¹ |
| Word search (FTS5) | <1ms¹ |
| Semantic search | 150ms¹ |
| MCP server cold start | 127ms¹ |

¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. For verified timing results with median+n statistics, see Phase 4 results (`phase4-results/mac2/results/`). For the four-cell cross-host composition (Mac Mini short/long + Agent37 short/long, with Agent37 non-decision grade), see `phase4-results/composed2/`.

Note: the footnote at L28 is **outside C2's allowed window**; keep it byte-identical unless the
supervisor widens the file set. It already says "single-run measurements … Provenance (host, n, date)
not found in the repo" and points to Phase 4 results — consistent with option B.

**Provenance search performed (2026-12-17T04:33:57Z).** The §Method per-literal Python over the
working tree (excluding `.git`, `.venv*`, `node_modules`, `target`, `dist`, `.cao-tasks`, and the
`phase5-results/source-snapshot-s24/tree/` copy) and explicitly over all **153** files under
`phase4-results/` for the five literals:

| README row | value | files containing the exact literal (live tree) |
|---|---|---|
| Store memory | `67ms` | `README.md`, `plans/phase4-claims-audit.md`, `plans/phase4-claims-remediation.md`, `plans/phase6-c2-disposition-analysis-s23.md`, `plans/phase6-c2-rulings-brief.md`, `plans/phase6-c2-vote-prep-s23.md`, `plans/phase6-readiness-s23.md`, `plans/work-phase6-c2-live-check-s23.md` |
| Retrieve memory | `15ms` | same eight files |
| Word search (FTS5) | `<1ms` | same eight files |
| Semantic search | `150ms` | same eight files |
| MCP server cold start | `127ms` | same eight files |

(The `phase5-results/source-snapshot-s24/tree/` copy mirrors these eight, minus the new S23/S24
analysis files.) Every hit is `README.md` itself or a **derivative planning note** that quotes
README. **No measurement artifact, timing JSON, gate JSON or benchmark summary contains any of the
five values.**

**Spaced `15 ms` — narrowed claim (change 5).** The near-match with a space occurs, **within
Phase 4**, in only the two raw gate files:
- `phase4-results/a37/results/short/raw-a37-short-r02-a1/bench_gate.md:25` — "Standalone memdio_rs (MEM3) informational: 20.015 ms (not a storage/semantic speedup)";
- `phase4-results/mac2/results/long/raw-mac-long-r01-a1/bench_gate.md:25` — "… 3.215 ms …" (same wording, different operation).

It also appears in **pre-existing derivative prose**, which is *not* Phase 4 measurement output:
`plans/phase6-ops-docs.md:123`, `plans/phase4-claims-audit.md:194`,
`plans/phase4-claims-remediation.md:77`, `plans/open-items-register.md:44`, plus this analysis and
the S23 review. These are notes quoting the README value; **none supplies qualifying measurement
provenance**. The sourcing verdict is unchanged: no artifact sources any of the five numbers.

**Scope qualification (kept):** this establishes *no qualifying source identified in the inspected
tree*, not a universal impossibility. Verification remains blocked pending a comprehensive evidence
search across all metric names and any external host data.

**Phase 4 evidence (contrast, not provenance).** All six `postfix-parity-summary.md` files report
`statistic: median_of_round_mean_ms`, `n=5`, IQR, and `claim status: semantic_1_3x =
WITHDRAWN_SCOPE_B` (D-007):

| summary | semantic-python median |
|---|---|
| `phase4-results/a37/results/long/postfix-parity-summary.md` | long=67.7275 ms |
| `phase4-results/a37/results/short/postfix-parity-summary.md` | short=13.1266 ms |
| `phase4-results/mac/results/long/postfix-parity-summary.md` | long=14.9765 ms |
| `phase4-results/mac/results/short/postfix-parity-summary.md` | short=1.99423 ms |
| `phase4-results/mac2/results/long/postfix-parity-summary.md` | long=15.1393 ms |
| `phase4-results/mac2/results/short/postfix-parity-summary.md` | short=2.00443 ms |

Codec medians are ≈3.12–3.23 ms (mac2 short); the short-cell speedup is 0.975 — no `1.3×` claim
survives. These are codec/semantic micro-benchmarks, **not** store/retrieve/FTS5/cold-start
latencies, so they cannot "source" the README rows by analogy.

**Alternative harness checked:** `profiling/profile_memdio.py` and `profiling/README.md` exist, but
the harness emits p50/p95/p99, **not IQR**, and has no MCP cold-start measurement; extending it is
new work, not an available source.

### 3.2 Options and consequences

| | **A — verify each number (≥5-repeat median+IQR)** | **B — UNVERIFIED banner** |
|---|---|---|
| feasibility today | **blocked**: 4 rows have no qualifying source in the inspected tree; the 5th (150 ms semantic) is not supported by any Phase 4 semantic median (all six ≤ 67.73 ms) and cannot be reintroduced as a speedup under D-007 (that specific gate only) | immediate; **one four-line block** inside L18–26 (see §3.3) |
| work | extend the profiling harness to IQR, add a cold-start measurement and FTS5/store/retrieve cases, run ≥5 repeats, commit results | keep values byte-identical, add the four-line banner block |
| consequence if done badly | inventing provenance or reusing Phase 4 medians would be a false attribution and a D-007 conflict | readers see lower-confidence numbers; no data is falsified |
| ownership | **split (change 6):** generating new ≥5-repeat median+IQR/cold-start evidence is **outside C2** (new owner / benchmark task); the subsequent `README.md` **L18–26 rewrite remains within C2's declared file set** unless the supervisor explicitly reassigns it | inside C2's allowed `README.md` L18–26 window |
| link impact | none | none |

### 3.3 Recommendation — **B now; A as a separate benchmark task**

Add **one four-line block** inside **L18–26**, immediately after the table, without changing any
number or the L28 footnote. (S23 promised "one line"/"one or two lines" but showed four physical
lines; the block below is described accurately as a single four-line block inserted after the table
within the L18–26 edit window.)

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
   target-aware scan (§Method) finds 0 + 0 + 0 link targets to GEMINI/AGENTS/memdio-issues. The
   relative-link checker is unaffected by any of the three dispositions; its repository-wide red
   state (FAIL=86) is unrelated and remains open for the C3/C6 work
   (`plans/phase6-link-baseline-s23.md`).
2. **A README-only link run is diagnostic, not the exit gate.** Execution plan §4 C2 requires the
   repository-wide `python3 scripts/check_relative_links.py` to be clean plus
   `uv pip install -e . --dry-run` exit 0 and a `git grep` consistency check. None of those were run
   or assessed here; a scoped run cannot replace them without an authorized plan change.
3. **C2's file set is the binding constraint — but not every consequence fits in it.** The three
   disposition *edits* fit inside `GEMINI.md` / `memdio-issues.md` / `README.md` L18–26, and
   `.gitignore` L200, `status.md`, plan files and the L28 footnote stay untouched by C2. However,
   recording the Q1 decision, superseding stale active instructions, Q2-B's status note/reference
   updates, and any `AGENTS.md` creation are **outside C2** and need an authorized owner.
4. **Active instructions vs historical mentions (change 2).** The tracked mentions are not one
   homogeneous "frozen prose" class. They split as follows, with different consequences:

   | class | documents | consequence / owner |
   |---|---|---|
   | live config (not prose) | `.gitignore` L199–200 | records the ignore policy; changing it is outside C2, owner TBD |
   | active instruction documents | `phase6-execution-plan.md` §4/§5, `phase6-docs-consolidation-plan.md` (incl. :420), `phase6-docs-merge-map.md:47–48` (exact edit), `phase6-chunk-precheck.md`, `phase6-ops-docs.md` | contain **operative Q1/Q2 instructions**. A no-op Q1 still needs the decision recorded and these stale executable instructions **superseded by an authorized owner outside C2**; a Q2 move needs its status note + ref updates similarly owned. They must **not** be left byte-exact as if history. |
   | append-only historical records | review records, `phase-plan-r3.md`, `untracked-inventory.md`, `status.md` | frozen narrative; left byte-exact, no edit implied |

   Thus "all prose stays unchanged" is **not** asserted: only the append-only class is frozen; the
   active class is an authorized-supersession edit set outside C2.
5. **Historical counts are not edit sets.** 8 / 16 / 33 / 58 / 75 are earlier scope- and
   time-dependent snapshots (and 62/36 are the current tracked values). Re-grep before execution;
   do not rewrite frozen review or plan text to match a new count.
6. **The rulings do not conflict.** Q1's disposition needs no C2 edit but an authorized record and
   supersession; Q2 needs no C2 edit (B adds outside-C2 work); Q5 needs **one four-line banner
   block** in L18–26 (not "one line").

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

# Zero-link evidence — VALID scan (do NOT use grep '\]\(' : it errors under BRE)
python3 - <<'PY'
import pathlib, re
targets = ['GEMINI.md','AGENTS.md','memdio-issues.md']
inline = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)'); refdef = re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)', re.M)
skip = {'.git','node_modules','target','dist','.cao-tasks'}
hits=[(str(p),d) for p in pathlib.Path('.').rglob('*.md')
      if not any(x in skip or x.startswith('.venv') for x in p.parts)
      for d in [m.group(1) for m in inline.finditer(p.read_text(encoding='utf-8',errors='ignore'))]
               + [m.group(1) for m in refdef.finditer(p.read_text(encoding='utf-8',errors='ignore'))]
      if any(t in d for t in targets)]
print('target-aware link hits:', len(hits))
PY
# expect: target-aware link hits: 0

# Q5 — confirm the four-line banner landed inside the allowed window; numbers/footprint unchanged
sed -n '18,28p' README.md
git diff -- README.md                 # expect only the four-line banner block added within L18-26

# Owner-agnostic checks (run by C6, not C2)
python3 scripts/check_relative_links.py --root . --strict
uv pip install -e . --dry-run
```

---

## 6. Non-goals / open items

- No source file, benchmark or git state changed by this analysis; this document is the sole
  deliverable. No git-mutating command was executed in the review or the fix.
- This document **recommends**; Q1/Q2/Q5 remain user decisions per execution plan §5 items 1/2/5.
- Pointer policy is deliberately unresolved: `AGENTS.md` is absent and its creation/tracking is
  outside C2; D-010 neither prohibits nor authorizes restoring pointer files (§Governing).
- Optional follow-ups needing separate ownership: record Q1 decision and supersede the active
  Q1/Q2 instructions (`.gitignore` L200, execution/consolidation/merge-map/precheck/ops text);
  resolve the `memdio-issues.md` CRC item and, if Q2-B is chosen, own its status note + ref updates;
  produce new benchmark data for option A (with the subsequent L18–26 rewrite staying in C2 unless
  reassigned).
- Publication remains governed by `decisions.md:62` and execution-plan §5 item 4 — no push/PR/tag
  without user authorization.
- Review `plans/review-phase6-c2-live-check-s23.md` findings 1–4 are addressed in §0/§1.1/§2.1/§3.1/§4.

---

## 7. Disposition of the S23 review's required changes

| # | Required change (review) | Where fixed here |
|---|---|---|
| 1 | Do not claim Q1's single-pointer outcome is already satisfied; AGENTS.md also absent → zero pointers; creating/tracking AGENTS outside C2; Option B cannot claim two stubs return | §0, §1.1, **§1.2**, §1.3, §1.4; pointer criterion cited to `phase6-docs-consolidation-plan.md:420` |
| 2 | Separate active instructions from historical mentions and assign consequences; no-op Q1 still needs decision recorded + stale active instructions superseded by authorized owner; Q2-B status note needs outside-C2 owner; don't claim all prose unchanged | §0 cross-cutting, §1.1, §1.3, §1.4, §2.2, §2.3, **§4.3, §4.4** |
| 3 | Replace failing `grep '\]\('`; supply actual executable Python for working-tree counts, unique-file tracked commands, exact per-literal provenance command/exclusions; record timestamp with fresh outputs | **§Method** (timestamp `2026-12-17T04:33:57Z`, all four commands + fresh outputs), §5 |
| 4 | Correct D-010/D-011/D-007 characterizations; cite real no-push rule (`decisions.md:62`, exec-plan §5 item 4); keep qualified evidence statement; remove D-010 restoration prohibition | **§Governing rulings** (corrected table), §1.4, §3.2, §6 |
| 5 | Narrow spaced `15 ms` to "within Phase 4, only two gate files"; classify other hits as derivative prose; sourcing verdict unchanged | **§3.1 "Spaced `15 ms`"** (four named derivative files + this analysis/review) |
| 6 | Describe the four-line banner block accurately and its L18–26 insertion; split Option A ownership (evidence generation outside C2; L18–26 rewrite inside C2 unless reassigned) | §3.2 (ownership split), **§3.3** (four-line block), §4.6 |

---

*Prepared for session 24 (fix of the session 23 Phase 6 C2 disposition analysis REDO).*

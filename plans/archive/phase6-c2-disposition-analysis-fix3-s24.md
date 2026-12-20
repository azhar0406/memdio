# Phase 6 — C2 disposition analysis (session 24, FIX3)

**Answers:** `plans/review-phase6-c2-disposition-analysis-fix-s24.md` (CHANGES_REQUESTED).
**Supersedes (analysis only):** `plans/phase6-c2-disposition-analysis-s23.md`,
`plans/phase6-c2-disposition-analysis-fix-s24.md` and the on-disk
`plans/phase6-c2-disposition-analysis-fix2-s24.md`.
**Mode:** READ-ONLY. This file is the only artifact written. No source, README, plan, config or
`phase*-results/` byte was edited; no `git add/commit/push/tag`, no ref mutation, no benchmark, no
network. All commands below are read-only scans.

**Purpose:** keep the Q1/Q2/Q5 sourcing verdicts, and fix the two remaining review blockers:

1. the provenance-search *scope claims* did not match the *executed exclusions* (both scripts skipped
   all of `phase5-results` while claiming only the snapshot copy was omitted); the Phase 4 153-file
   scan had no actual per-literal output; counts/timestamp needed refreshing;
2. owner-dependent actions were described as "Optional follow-ups" in one section while the body
   called them required ("no new owner needed"), i.e. required and optional work were mixed.

Both are fixed below with executed commands, captured output, and an explicit blocking/optional
split with owners and ordering (§6).

**Capture instant for every number in this revision:** **2026-12-17T07:56:15Z–07:56:27Z** (UTC),
branch `phase5-parity`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`. The tree is shared with
concurrent agents, so file counts are time-dependent by construction; each block states its scope.

---

## 0. Review items → resolution

| Review item | Resolution | Where |
|---|---|---|
| 1a. Make scope claims match executed exclusions | One scanner, **four declared scopes**; the primary scope excludes only the two snapshot archive *trees* (documented, with their own separate scans). Nothing else is omitted. | §1.2–§1.4 |
| 1b. Give actual command + output for the Phase 4 153-file scan, incl. the five literals | Executed; output quoted verbatim: `files=153`, `0` hits per literal. | §1.3, §4.2 |
| 1c. Scan the omitted Phase 5 evidence separately | `phase5-results` scanned in full (2,348 files) and separately with the two archive trees excluded (117 files). Every Phase 5 hit is inside an archive tree and is a duplicate of `README.md`/`plans/`. | §1.3, §4.2 |
| 1d. Preserve the qualified conclusion; refresh timestamp/counts | Conclusion kept qualified; all counts re-measured at 07:56Z, and the drift since `fix-s24`/`fix2` is stated numerically. | §1.5, §4.4, §8 |
| 2a. Distinguish required decision record / active-plan supersession from optional future pointer creation and benchmark work | §6 splits **Blocking (B1–B6)** from **Optional (O1–O4)** with owner requirement and order. | §6 |
| 2b. Do not call owner-dependent required tasks "optional"; do not claim Q2-A needs "no new owner" | §3.3 states Q2-A needs no C2 byte edit **and** leaves a blocking outside-C2 decision record + active-text supersession; the phrase "no new owner needed" is withdrawn. | §3.3, §6 |
| 2c. Identify outside-C2 ownership/order or leave explicitly blocked pending assignment | Each blocking item names the candidate owner and is marked **BLOCKED pending assignment** where no owner exists today. | §6 |

---

## 1. Method — one scanner, declared scopes, no hidden exclusions

### 1.1 The scanner (the only search engine used for the literal counts)

`/tmp/opencode/c2fix3_capture.py` (scratch, not committed; reproduced verbatim so the run is
re-executable):

```python
#!/usr/bin/env python3
"""C2 FIX3 capture: literal provenance across four scopes + term counts (read-only)."""
import pathlib, sys
LITS = [b'67ms', b'15ms', b'<1ms', b'150ms', b'127ms']
TERMS = ['GEMINI', 'GEMINI.md', 'AGENTS.md', 'memdio-issues', 'memdio-issues.md']
JUNK = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks'}
TREES = ('phase5-results/source-snapshot-s24/tree/',
         'phase5-results/source-snapshot-final-s24/tree/')

def junk(p):
    return any(x in JUNK or x.startswith('.venv') for x in p.parts)

def scan(root='.', exclude=(), label=''):
    n = 0
    hits = {l.decode(): [] for l in LITS}
    for p in pathlib.Path(root).rglob('*'):
        if not p.is_file() or junk(p):
            continue
        s = str(p)
        if any(s.startswith(e) for e in exclude):
            continue
        n += 1
        try:
            b = p.read_bytes()
        except OSError:
            continue
        for l in LITS:
            if l in b:
                hits[l.decode()].append(s)
    print(f'SCOPE {label}: files={n}')
    for k, v in hits.items():
        print(f'  {k}: {len(v)}' + ('' if not v else ' | ' + ', '.join(sorted(v)[:4]) + (' ...' if len(v) > 4 else '')))
    return n, hits

scan('.', TREES, 'working tree, both snapshot archive trees excluded')
scan('.', (), 'working tree, nothing excluded')
scan('phase4-results', (), 'phase4-results (all 153 files)')
scan('phase5-results', (), 'phase5-results (all files, including archives)')
scan('phase5-results', TREES, 'phase5-results, both snapshot archive trees excluded')
scan('phase5-results/source-snapshot-s24/tree', (), 'snapshot-s24 tree only (archive copy)')
scan('phase5-results/source-snapshot-final-s24/tree', (), 'snapshot-final tree only (archive copy)')
```

It searches **raw bytes**, so encoding, binary files and non-UTF-8 evidence cannot be skipped
silently by a text-decoding error.

### 1.2 Declared scopes (exactly what is and is not scanned)

| Scope | Roots | Excluded | Purpose |
|---|---|---|---|
| **S-A primary** | `.` | only `.git`, `.venv*`, `node_modules`, `target`, `dist`, `.cao-tasks` junk **and** the two duplicate archive trees `phase5-results/source-snapshot-s24/tree/`, `phase5-results/source-snapshot-final-s24/tree/` | measures the real working tree without double-counting archived copies |
| **S-B absolute** | `.` | only the same junk | proves nothing hides behind S-A's tree exclusion (48 hits per literal, all duplicates) |
| **S-C Phase 4** | `phase4-results` | nothing | the 153-file scan the review asked to see |
| **S-D Phase 5** | `phase5-results` | nothing | full evidence tree, 2,348 files |
| **S-E Phase 5 minus archives** | `phase5-results` | the two archive trees | the non-duplicate 117 files |
| **S-F/S-G archive trees** | each snapshot `tree/` | nothing | attributes every archive hit to a duplicate of `README.md`/`plans/` |

Junk exclusions are tool/cache directories only (`.git`, virtualenvs, `node_modules`, Rust `target`,
`dist`, agent `.cao-tasks`); they are not evidence and are identical in every prior revision.

### 1.3 Executed output (2026-12-17T07:56:15Z–07:56:27Z, verbatim)

```
SCOPE working tree, both snapshot archive trees excluded: files=1031
  67ms: 16 | README.md, plans/phase4-claims-audit.md, ...
  15ms: 16 ...
  <1ms: 16 ...
  150ms: 16 ...
  127ms: 16 ...
SCOPE working tree, nothing excluded: files=3262
  67ms: 48 | README.md, phase5-results/source-snapshot-final-s24/tree/README.md, ...
  15ms: 48 ...  <1ms: 48 ...  150ms: 48 ...  127ms: 48 ...
SCOPE phase4-results (all 153 files): files=153
  67ms: 0
  15ms: 0
  <1ms: 0
  150ms: 0
  127ms: 0
SCOPE phase5-results (all files, including archives): files=2348
  67ms: 32 | phase5-results/source-snapshot-final-s24/tree/README.md, ...
  15ms: 32 ...  <1ms: 32 ...  150ms: 32 ...  127ms: 32 ...
SCOPE phase5-results, both snapshot archive trees excluded: files=117
  67ms: 0
  15ms: 0
  <1ms: 0
  150ms: 0
  127ms: 0
SCOPE snapshot-s24 tree only (archive copy): files=690
  67ms: 8 ...  15ms: 8 ...  <1ms: 8 ...  150ms: 8 ...  127ms: 8 ...
SCOPE snapshot-final tree only (archive copy): files=1541
  67ms: 24 ...  15ms: 24 ...  <1ms: 24 ...  150ms: 24 ...  127ms: 24 ...
```

Arithmetic closes: **16 (S-A) + 8 (S-F) + 24 (S-G) = 48 (S-B)**; and **0 (S-E) + 32 (S-D duplicates) = 32 (S-D)**.

### 1.4 What the previous revisions actually did (the reproduced scope defect)

| Revision | Stated scope | Executed exclusion | Consequence |
|---|---|---|---|
| `fix-s24` (reviewed) | “only the `phase5-results/source-snapshot-s24/tree/` copy” | `skip = {... 'phase5-results'}` (two scripts: working-tree counts and per-literal search) | **all** of `phase5-results` was skipped, not one subtree |
| `fix-s24` Phase 4 line | “Scan entire Phase 4 results (153 files) … All zero hits” | loop prints only counts, no per-literal output quoted | claim unreproducible from the document |
| `fix2-s24` (on disk) | “excludes only the snapshot copy” | `skip={'.git','node_modules','target','dist','.cao-tasks'}` + `snapshot_copy` check | scope claim now matches the code, **but** Phase 4 was not re-quoted and two figures were wrong: “Phase 5 (filtered, 57 files)” (actual: **117**) and “six `postfix-parity-summary.md` files” (actual: **10**) |
| `fix2-s24` | — | did not know `phase5-results/source-snapshot-final-s24/tree/` existed (created 07:51Z, 1,541 files, contains a nested copy of the s24 snapshot) | “only the s24 snapshot omitted” is now false unless **both** trees are declared |

**Measured impact of the over-broad skip** (`memdio-issues`, S-A vs the `fix2` scope that drops all of
`phase5-results`, same instant):

| term | S-A (non-archive tree, 1,030 files) | `fix2` scope (all `phase5-results` dropped, 913 files) | lost |
|---|---|---|---|
| `memdio-issues` | **282** occurrences / 249 lines / 65 files | 273 / 240 / 62 | **9 / 9 / 3** |
| `GEMINI` | 565 / 496 / 59 | 565 / 496 / 59 | 0 |

So the over-broad skip did hide potential evidence (9 `memdio-issues` occurrences), exactly the
review's concern. The corrected scopes show those hits are prose in Phase 5 result summaries, not
measurements — but they were hidden, and that is now fixed rather than argued away.

### 1.5 Refreshed tracked and working-tree counts (2026-12-17T07:56Z)

Tracked (`git grep`) — the review measured 63/15 and 37/15; both have drifted again:

```bash
git grep -n GEMINI | wc -l              # 64
git grep -n GEMINI -- '*.md' | wc -l    # 63
git grep -l GEMINI | wc -l              # 15
git grep -n memdio-issues | wc -l       # 37
git grep -n memdio-issues -- '*.md' | wc -l   # 37
git grep -l memdio-issues | wc -l       # 15
git log --all --oneline -- GEMINI.md AGENTS.md | wc -l   # 0
```

Working tree (S-A, 1,030 files at the count run; occurrence / lines / files):

| term | S-A | note |
|---|---|---|
| `GEMINI` | 565 / 496 / 59 | includes this analysis lineage and review records |
| `GEMINI.md` | 340 / 307 / 48 | |
| `AGENTS.md` | 250 / 205 / 39 | |
| `memdio-issues` | 282 / 249 / 65 | 9 occurrences are in Phase 5 result prose (see §1.4) |
| `memdio-issues.md` | 171 / 152 / 54 | |

These are **occurrence** counts across all file types, not the tracked-line counts above; they are
reported only to show scope, and they drift with every concurrent agent write.

### 1.6 Self-reference caveat

This document quotes the five literals, so writing it adds **one** `plans/` hit per literal to S-A.
Re-running the same scan after the write (verified at 07:58Z) gives **17** hits per literal over
**1,039** files, i.e. exactly the expected 16 → 17. That is expected and does not affect the
conclusion: the added hit is this analysis, not a measurement artifact. Every count above is
therefore labelled with its capture instant.

---

## 2. Q1 — `GEMINI.md` (delete/retire vs bannered pointer)

### 2.1 Live facts (2026-12-17T07:56Z)

| check | result |
|---|---|
| `ls -l GEMINI.md` | **absent** (`No such file or directory`) |
| `ls -l AGENTS.md` | **absent** — the canonical single pointer of `phase6-docs-consolidation-plan.md:420` does not exist here |
| `ls -l memdio-issues.md` | present, 376 B |
| `git ls-files --error-unmatch GEMINI.md` | not tracked (same for `AGENTS.md`) |
| `.gitignore` | `199:AGENTS.md`, `200:GEMINI.md` under `# Per-tool agent instruction stubs` — a live ignore rule, not prose |
| `git log --all --oneline -- GEMINI.md AGENTS.md` | 0 commits in the refs checked |
| tracked mentions | 64 lines / 15 files (63 in `*.md`) |
| Markdown link targets | **0** (§5.1) |

Tracked-mention files (from `git grep -l`): `.gitignore`, `plans/phase-plan-r3.md`,
`plans/phase6-chunk-precheck.md`, `plans/phase6-consolidation-dryrun.md`,
`plans/phase6-docs-consolidation-plan.md`, `plans/phase6-docs-merge-map.md`,
`plans/phase6-execution-plan.md`, `plans/phase6-ops-docs.md`,
`plans/phase6-stale-claims-20261212.md`, `plans/review-phase-plan-r4-staleness-20261212.md`,
`plans/review-phase6-chunk-precheck-20261212.md`, `plans/review-phase6-consolidation-20261212.md`,
`plans/review-r9-phase-plan-r2.md`, `plans/untracked-inventory.md`, `status.md`.

### 2.2 Pointer-state analysis

`plans/phase6-docs-consolidation-plan.md:420` requires **exactly one** agent pointer (`AGENTS.md`)
**or two** (`AGENTS.md` + bannered `GEMINI.md`). Both alternatives presuppose `AGENTS.md`. It is
absent, so this checkout has **zero** pointers. Retiring `GEMINI.md` therefore does **not** satisfy
that criterion; it only removes one of the two old stubs. Accurate framing for Option A: **“retire
`GEMINI.md`; pointer policy unresolved.”**

### 2.3 Options

| | **A — retire GEMINI; pointer policy unresolved** | **B — re-create `GEMINI.md` as a bannered pointer** |
|---|---|---|
| C2 bytes edited | none (file already absent) | new banner file (in C2's file set), `git add -f` needed because `.gitignore:200` ignores it |
| pointer criterion | still zero pointers; `AGENTS.md` creation is outside C2 | at most one pointer, and it is the stub the repo deliberately ignores |
| tracked prose | 64 mentions still describe an absent file until an owner supersedes the **active** ones | unchanged; a banner does not make 64 mentions accurate |
| requires outside C2 | decision record + active-text supersession (§6 B1–B2) | `.gitignore` policy change is not needed to force-add, but the pointer policy question is still a user ruling |
| risk | none to links/build | tracked ignored file that future checkouts must keep in sync; reopens a policy D-010 did not decide |

### 2.4 Recommendation — **A**, recorded as “retire GEMINI; pointer policy unresolved”

`GEMINI.md` is absent, untracked, ignored and has no commits in the checked refs. C2 edits no byte.
The decision must still be **recorded**, and the stale **operative** Q1 instructions must be
**superseded** by an authorized owner outside C2 (§6 B1/B2). Review records, `phase-plan-r3.md`,
`untracked-inventory.md` and `status.md` are append-only history and stay byte-exact.
D-010 neither prohibits nor authorizes restoring pointer files; that question stays open.

---

## 3. Q2 — `memdio-issues.md` (keep at root vs move to `docs/history/`)

### 3.1 Live facts (2026-12-17T07:56Z)

| check | result |
|---|---|
| file | **present**, 376 B, **tracked** |
| content | one dated entry (`## 2026-12-11 (session 4)`) about a `memdio decode` CRC mismatch, ending “Not a blocker; flagged for a future store-integrity check.” — an **open** follow-up |
| tracked mentions | 37 lines / 15 files (all `*.md`) |
| working-tree mentions | 282 occurrences / 249 lines / 65 files (S-A) |
| Markdown link targets | **0** (§5.1) |

### 3.2 Options

| | **A — keep at root as the live issues log** | **B — `git mv` to `docs/history/` as a static record** |
|---|---|---|
| semantics | open item stays visible in the root tracker | an open item is filed as history and likely goes stale |
| D-006 fit | consistent: D-006 archives **superseded** artifacts; this file is not superseded | misapplies D-006: a move is for superseded material, not a live tracker |
| C2 bytes | none | one `git mv` (in C2's file set) |
| references | 37 tracked mentions stay accurate | mentions describing a root tracker go stale; the merge map's “update 8 refs” note and the precheck/consolidation instructions need an owner **outside C2** |
| prerequisite | — | the CRC item should be closed or explicitly accepted first |
| ownership | C2 edits nothing; decision record + active-text supersession outside C2 (§6 B3) | `git mv` is C2's, but the status note, ref updates and the “is the item closed?” ruling are outside C2 |

### 3.3 Recommendation — **A (keep)**, and what it does *not* remove

Keep the file at root: the CRC item is explicitly “flagged for a future store-integrity check”, so
the tracker is live. **Withdrawn claim:** the earlier sentence that Option A is “the only option with
zero prose drift and no new owner needed”. Option A means **no C2 byte edit**, but it still leaves
two **blocking** outside-C2 tasks: (i) record the keep decision; (ii) supersede the operative
“keep-root **or** move to `docs/history/`” text and its “8 refs” instruction in the active planning
documents — otherwise the governing instruction remains ambiguous after the ruling. Those are listed
as B3 in §6, not as optional follow-ups. If the supervisor rules the CRC item closed, the correct
order is: close it in the log first, then re-present Option B with evidence — never move first and
declare it historical.

---

## 4. Q5 — `README.md` performance table (verify each number vs UNVERIFIED banner)

### 4.1 Exact location (line numbers verified, not paraphrased)

```
18: ## Performance
19:
20: | Operation | Time |
21: |-----------|------|
22: | Store memory | 67ms¹ |
23: | Retrieve memory | 15ms¹ |
24: | Word search (FTS5) | <1ms¹ |
25: | Semantic search | 150ms¹ |
26: | MCP server cold start | 127ms¹ |
28: ¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. …
```

So: heading **L18**, table **L20–26**, footnote **L28**. C2 may edit **L18–26 only**
(`plans/phase6-execution-plan.md:158`); the footnote at L28 is outside C2.

### 4.2 Provenance search — actual command and output for every claimed scope

The command is §1.1; the output is §1.3. The review's specific asks:

**(a) Phase 4 — “153 files”, five literals, actual output:**

```bash
python3 /tmp/opencode/c2fix3_capture.py     # S-C block
# SCOPE phase4-results (all 153 files): files=153
#   67ms: 0
#   15ms: 0
#   <1ms: 0
#   150ms: 0
#   127ms: 0
```

Independently corroborated by the earlier shell scan
`find phase4-results -type f | wc -l` → **153** and the byte-scanner above → **0 hits per literal**.
The directory contains 10 `postfix-parity-summary.md` files (not six, as `fix2` said) plus raw gate
files and JSON; none contains any of the five literals.

**(b) Phase 5 — the omitted evidence, scanned separately:**

```bash
# S-D: full tree, nothing omitted
# SCOPE phase5-results (all files, including archives): files=2348
#   67ms: 32 ...    (all 32 paths are under .../source-snapshot-*/tree/...)
# S-E: duplicate archive trees excluded
# SCOPE phase5-results, both snapshot archive trees excluded: files=117
#   67ms: 0
#   15ms: 0
#   <1ms: 0
#   150ms: 0
#   127ms: 0
```

Every Phase 5 hit is a **duplicate archive copy** of `README.md` or `plans/*.md` (S-F 8 + S-G 24 = 32),
not a timing JSON, gate file or benchmark summary. So “no measurement artifact in Phase 5 results”
now rests on a full-tree scan, not on a silent directory-wide skip.

**(c) Working tree, primary scope (S-A): 16 files per literal**

| # | file | class |
|---|---|---|
| 1 | `README.md` | the source of the table itself |
| 2 | `plans/phase4-claims-audit.md` | derivative prose |
| 3 | `plans/phase4-claims-remediation.md` | derivative prose |
| 4 | `plans/phase6-c2-disposition-analysis-s23.md` | prior analysis |
| 5 | `plans/phase6-c2-disposition-analysis-fix-s24.md` | reviewed revision |
| 6 | `plans/phase6-c2-disposition-analysis-fix2-s24.md` | on-disk revision |
| 7 | `plans/phase6-c2-q5-perf-table-options-s24.md` | options note |
| 8 | `plans/phase6-c2-q5-perf-table-options-fix-s24.md` | options note (fix) |
| 9 | `plans/phase6-c2-rulings-brief.md` | brief |
| 10 | `plans/phase6-c2-vote-prep-s23.md` | vote prep |
| 11 | `plans/phase6-c2-vote-prep-fix-s24.md` | vote prep (fix) |
| 12 | `plans/phase6-readiness-s23.md` | readiness |
| 13 | `plans/review-phase6-c2-q5-perf-table-options-s24.md` | review |
| 14 | `plans/review-p6-c2-q5-perf-table-fix-s24.md` | review |
| 15 | `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` | inventory |
| 16 | `plans/work-phase6-c2-live-check-s23.md` | live check |

No benchmark output, JSON timing file, gate artifact or harness log carries any of the five values.
**Conclusion (qualified):** *no qualifying measurement provenance for these five figures was
identified anywhere in this checkout at 07:56Z* — not “none can exist anywhere”.

### 4.3 The spaced `15 ms` near-match

`grep -rl '15 ms' phase4-results` → **2** files, both inside numbers, neither a provenance record:

- `phase4-results/mac2/results/long/raw-mac-long-r01-a1/bench_gate.md:25` — “3.215 ms” (MEM3 informational);
- `phase4-results/a37/results/short/raw-a37-short-r02-a1/bench_gate.md:25` — “20.015 ms” (MEM3 informational),
  explicitly “not a storage/semantic speedup”.

Neither supports a 15 ms *retrieve* figure.

### 4.4 Phase 4 does have verified semantic medians — of different operations

Six `postfix-parity-summary.md` rows carry `semantic python` with the recorded columns
`n=5`, `total_ops=20`, `median ms`, `IQR` and a descriptive `mean ms`:

| host | workload | median | IQR (recorded) | claim status |
|---|---|---:|---|---|
| mac | short | 1.99423 | [1.98116, 2.03399] | `semantic_1_3x: WITHDRAWN_SCOPE_B` |
| mac | long | 14.9765 | [14.9383, 15.3006] | WITHDRAWN_SCOPE_B |
| mac2 | short | 2.00443 | [2.00329, 2.00617] | WITHDRAWN_SCOPE_B |
| mac2 | long | 15.1393 | [14.8978, 15.1758] | WITHDRAWN_SCOPE_B |
| a37 | short | 13.1266 | [10.4053, 14.2207] | WITHDRAWN_SCOPE_B |
| a37 | long | 67.7275 | [56.7253, 72.0229] | WITHDRAWN_SCOPE_B **UNSTABLE** |

The largest recorded semantic median is **67.7275 ms**, so the README's **150 ms** is not supported
by any host/workload cell here, and D-007 forbids reintroducing it as a speedup claim. These rows are
a *contrast*, never provenance for the README numbers.

### 4.5 Recommendation — **B now**; **A only as a separate benchmark task**

Add exactly this four-line block inside **L18–26**, directly after the table, changing no number and
not touching L28:

```
> UNVERIFIED — these are single-run development figures; no qualifying provenance
> (host, n, IQR or SHA) was identified for any row. See Phase 4 results for
> verified median+n benchmarks of different operations; do not read them as
> provenance for these figures.
```

Rationale: 5 of 5 rows lack qualifying provenance in the scanned tree; inventing or borrowing Phase 4
medians would be false attribution and a D-007 conflict. Option A (source every number with a
≥5-repeat median+IQR and a cold-start measurement) needs new benchmark runs — that is **outside C2**
and is optional only in the sense that it is not required *if* the user accepts the banner.

---

## 5. Cross-cutting findings

### 5.1 Zero link targets (both dispositions)

Target-aware scan over **1,945** Markdown files (inline links + reference definitions; junk dirs
excluded; nothing else omitted):

```bash
python3 - <<'PY'
import pathlib, re
targets=['GEMINI.md','AGENTS.md','memdio-issues.md']
inline=re.compile(r'!?\[[^\]]*\]\(([^)]+)\)'); refdef=re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)', re.M)
SKIP={'.git','node_modules','target','dist','.cao-tasks'}
hits=[]; n=0
for p in pathlib.Path('.').rglob('*.md'):
    if any(x in SKIP or x.startswith('.venv') for x in p.parts): continue
    n+=1
    txt=p.read_text(encoding='utf-8',errors='ignore')
    for d in [m.group(1) for m in inline.finditer(txt)]+[m.group(1) for m in refdef.finditer(txt)]:
        for t in targets:
            if t in d: hits.append((str(p),d))
print('md files scanned',n,'target-aware link hits:',len(hits))
PY
# md files scanned 1945 target-aware link hits: 0
```

So Q1/Q2/Q5 have **zero Markdown link rewrites** — a different claim from “all mentions are frozen
prose”: active instruction documents must still be superseded (§6 B2/B3).

### 5.2 The repo-wide link checker is currently red, and most failures are archive-induced

```bash
python3 scripts/check_relative_links.py; echo "rc=$?"
# OK=528  WARN=0  FAIL=344
# rc=2
```

Decomposition of the 344 FAIL detail lines:

| where | failures |
|---|---|
| `phase5-results/source-snapshot-s24/tree/…` and `…source-snapshot-final-s24/tree/…` | **258** |
| `plans/…` (live documents) | **86** |

Two consequences for C2 that the earlier revisions did not state:

1. C2's verification command (`check_relative_links.py` → `missing=0`) **cannot pass** at this HEAD,
   for reasons unrelated to C2: 86 live `plans/` failures are a pre-existing backlog outside C2's file
   set, and 258 are created by archiving document trees under `phase5-results/` (the archived copies
   link to `.cao-tasks/…` paths that do not exist inside the copy).
2. The document's earlier “86” matched the `plans/`-only figure; the review's 264/172 and this
   528/344 are **different instants and scopes**. None is a stable number; quote the scope with it.

### 5.3 File-set reality

C2 may edit only `GEMINI.md`, `memdio-issues.md`, `README.md` L18–26
(`plans/phase6-execution-plan.md:155–158`). Every consequence that does not fit that set is a §6
blocking item, not a C2 edit: `.gitignore` L199–200, `status.md`, plan/merge-map/precheck/ops text,
and publication.

---

## 6. Ownership — blocking vs optional (ordered)

**Rule used:** an action is **blocking** if the C2 workflow cannot be called complete/consistent
without it (a decision left unrecorded, or governing text left contradicting the ruling). It is
**optional** if it is an alternative branch not taken, or future work whose absence does not make the
current documents false.

### 6.1 Blocking (required; each is outside C2's file set unless noted)

| id | action | why it blocks | owner (candidate) | status |
|---|---|---|---|---|
| **B1** | Record the Q1 ruling (“retire `GEMINI.md`; pointer policy unresolved”) in a decision record | an unrecorded ruling leaves `.gitignore`/plan text describing a stub that no longer exists | supervisor / the session that owns `decisions.md` (outside C2) | **BLOCKED pending assignment** |
| **B2** | Supersede the stale **operative** Q1/Q2 text: `phase6-execution-plan.md` §4 C2 + §5 items 1–2, `phase6-docs-consolidation-plan.md` (§8 pointer criterion, Q1/Q2 sections), `phase6-docs-merge-map.md:47–48`, `phase6-chunk-precheck.md`, `phase6-ops-docs.md` | these are executable instructions; leaving them byte-exact keeps the “delete or banner / keep or move” question open after it was ruled | governing-plan owner (supervisor) + merge-map owner; **not C2** | **BLOCKED pending assignment** (order: after B1/B3 rulings) |
| **B3** | Record the Q2 ruling (“keep at root”) and supersede the “keep-root **or** move to `docs/history/`” text + its “8 refs” instruction | same as B2 for Q2; Option A edits no C2 byte but does not resolve the instruction | supervisor + merge-map/precheck owners | **BLOCKED pending assignment** |
| **B4** | Q5 user ruling on banner vs source-every-number | `phase6-execution-plan.md:201` (§5 item 5) makes this a user decision; C2 must not choose it | user (via supervisor) | **BLOCKED pending user ruling**; the banner edit itself is **in C2** once ruled |
| **B5** | Make the repo-wide link gate green (or formally re-scope it): 86 live `plans/` failures + 258 archive-tree failures | C2's declared verification (`missing=0`) cannot pass otherwise; the archive-tree failures are also a C3/merge-map concern | plans librarian (C3) / merge-map owner / supervisor for the gate definition | **BLOCKED pending assignment** |
| **B6** | Publication (`git push`/PR/tag/release) | `decisions.md:62` and execution-plan §5 item 4 forbid it without authorization | user (via supervisor) | **BLOCKED pending authorization** |

Order: **B1 → B2**; **B3** in parallel with B1; **B4** before the C2 banner write; **B5** before the
final commit gate; **B6** last. None of B1–B6 is performable inside C2, and no owner is assigned in
this checkout, so they are recorded as blocked rather than scheduled.

### 6.2 Optional (not required for the rulings above)

| id | action | why optional |
|---|---|---|
| **O1** | Create/track `AGENTS.md` (single-pointer convention) | only needed to satisfy `phase6-docs-consolidation-plan.md:420`; outside C2 and not implied by Q1=A |
| **O2** | Generate new ≥5-repeat median+IQR + cold-start evidence for all five README operations | only if the user chooses Q5 Option A instead of the banner; a new benchmark task, no local benchmark on this host |
| **O3** | Re-create `GEMINI.md` as a bannered pointer (Q1 Option B) | the alternative branch that was not recommended |
| **O4** | `.gitignore`/`status.md` clean-up beyond supersession | cosmetic; no ruling depends on it |

### 6.3 What this analysis does **not** do

It does not record decisions, edit governing plans, assign owners, create pointers, run benchmarks, or
publish. It recommends; Q1/Q2/Q5 remain user decisions (execution plan §5 items 1/2/5).

---

## 7. Verification commands for the executing chunk (read-only)

```bash
# 0. timestamp first — every count is instant-dependent
date -u '+%Y-%m-%dT%H:%M:%SZ'

# 1. dispositions / absence
ls -l GEMINI.md AGENTS.md memdio-issues.md 2>&1
git grep -n GEMINI        | wc -l     # 64 at 07:56Z
git grep -l GEMINI        | wc -l     # 15
git grep -n memdio-issues | wc -l     # 37
git grep -l memdio-issues | wc -l     # 15

# 2. full provenance sweep (four scopes, nothing hidden)
python3 /tmp/opencode/c2fix3_capture.py     # see §1.1 for the script

# 3. zero link targets
#    (run the §5.1 snippet; expect "target-aware link hits: 0")

# 4. the gate that is currently red
python3 scripts/check_relative_links.py; echo "rc=$?"   # OK=528 WARN=0 FAIL=344, rc=2

# 5. Q5 banner landing check (after B4)
sed -n '18,28p' README.md
git diff -- README.md
```

---

## 8. Claims register (verified / reported / unknown)

| claim | status | basis |
|---|---|---|
| `GEMINI.md` and `AGENTS.md` absent, untracked, ignored | **verified** | `ls`, `git ls-files`, `.gitignore:199–200`, `git log --all` |
| `memdio-issues.md` present, 376 B, tracked, open CRC item | **verified** | `ls -l`, file read |
| tracked mentions 64/15 and 37/15 | **verified at 07:56Z** | `git grep` (drifts) |
| working-tree mentions 565/340/250/282/171 occurrences (S-A) | **verified at 07:55Z**, scope-qualified | §1.1 scanner |
| zero Markdown link targets to GEMINI/AGENTS/memdio-issues | **verified** | §5.1 (1,945 files) |
| no README literal found in `phase4-results` (153 files) or non-archive `phase5-results` (117 files) | **verified at 07:56Z** | §1.3 |
| all Phase 5 literal hits are duplicate archive copies | **verified** | S-D 32 = S-F 8 + S-G 24 |
| largest recorded semantic median 67.7275 ms (a37 long) | **verified from files** | §4.4 table |
| the five README figures have no qualifying provenance | **reported conclusion, qualified** — “in this checkout at 07:56Z”, not a universal impossibility | §4.2 |
| checker `OK=528 WARN=0 FAIL=344` (258 archive / 86 plans) | **verified at 07:55Z** | §5.2 |
| `source-snapshot-s24` manifest written 04:34Z; `source-snapshot-final-s24` directory 07:51Z | **reported from file metadata** | `ls -l phase5-results/` |
| any future green link gate | **unknown** | depends on B5 |

---

## 9. Caveats (kept)

- “No provenance found” is scoped to the scanned tree at the capture instant; other clones, hosts,
  backups or unreachable objects are not covered. The five figures may have been measured once and
  never recorded — that is exactly why the banner says UNVERIFIED rather than false.
- Counts drift continuously in this shared worktree (63→64 and 37→37 tracked lines within the hour).
  Re-grep before executing; never rewrite frozen review text to match a new count.
- Historical counts 8/16/33/58/75 are scope- and time-dependent snapshots, not edit sets.
- No source, config, plan or `phase*-results/` byte was modified by this revision; only this file was
  written. No git-mutating command was run. No benchmark was run on this host.
- `fix2-s24` remains on disk as prior art; where it disagrees with this document (§1.4: “57 files”,
  “six summaries”), this document is the corrected value, verified by the executed scans above.

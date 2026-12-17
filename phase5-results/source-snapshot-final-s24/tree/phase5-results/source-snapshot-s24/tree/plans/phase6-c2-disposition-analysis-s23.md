# Phase 6 — C2 disposition analysis (session 23, REDO)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY analysis.
**Owns / writes:** this file only. No source document was edited; no git mutating command was run.
**Scope:** independent re-analysis of the three user-gated C2 questions — **Q1** `GEMINI.md`,
**Q2** `memdio-issues.md`, **Q5** `README.md` perf table — with fresh counts, options, consequences
and a recommendation read against `decisions.md` and `plans/phase6-execution-plan.md`.

**Method / reproduction.** All counts below were re-measured on 2026-12-17 with these read-only commands:

```bash
git grep -n GEMINI                 # tracked working-tree lines
git grep -n GEMINI -- '*.md'       # tracked *.md lines
git grep -n memdio-issues
git grep -n memdio-issues -- '*.md'
git grep -n 'GEMINI\|memdio-issues' | grep '\]\('    # actual Markdown link targets (expect none)
python3 - <<'PY'  # working-tree occurrence counts, skipping .git/.venv/node_modules/target/dist/.cao-tasks
# pathlib.Path('.').rglob('*') + text.count(term) + per-line count
PY
```

A **line** count is `git grep` output lines; an **occurrence** count is `str.count` over the working
tree (a line may hold several). Counts drift in a shared tree — re-run the commands immediately before
any ruling is executed. The review `plans/review-phase6-c2-live-check-s23.md` flagged earlier 58/15 and
33/14 counts as time-limited snapshots; the values here are the fresh 2026-12-17 set.

**Governing rulings this analysis is bound by**

| source | ruling | consequence here |
|---|---|---|
| `decisions.md` **D-006** (L44–47) | superseded root artifacts are **moved (archived), not deleted** | deletion is the exception; do not delete live content to satisfy a pointer convention |
| `decisions.md` **D-007** (L50) | E3=B rescope **withdraws** the `semantic speedup >= 1.3x` claim (USER-ratified) | Q5 must not reintroduce any speedup claim; plain latencies only |
| `decisions.md` **D-010** (L64–71) / **D-011** | Claude/agent attribution docs removed locally; no history rewrite | Q1 cannot be decided by restoring files from history; this round is local-only, not pushed |
| execution plan §4 C2 (L155–158) | C2 may edit only `GEMINI.md`, `memdio-issues.md`, `README.md` **L18–26** | any `.gitignore`, `status.md`, plan or footnote change is **outside C2** and needs another owner |
| execution plan §5 items 1/2/5 | all three are **user decisions** | this document recommends; it never decides |

---

## 0. Recommendation summary

| ruling | recommendation | decisive fact |
|---|---|---|
| **Q1** `GEMINI.md` | **Option A — strict single-pointer convention, executed as a *recorded no-op retirement*** | The file is absent, untracked and gitignored, and no reachable ref contains it; "delete" is already true in this checkout. Option B would require re-creating a file every fresh checkout ignores. |
| **Q2** `memdio-issues.md` | **Option A — keep at root as the live issues log** | Its single entry carries an **open** follow-up; it is neither superseded nor static, so D-006 gives no basis to archive it, and moving it fixes no link. |
| **Q5** perf table | **Option B — UNVERIFIED banner now; Option A (source every number) as a separate benchmark task** | No measurement artifact in the inspected tree contains any of the five literal values; Phase 4 reports different operations and different medians. |

**Cross-cutting:** all three dispositions produce **zero Markdown link rewrites** — measured
0 GEMINI and 0 memdio-issues link-target lines in tracked files. Every mention is
prose in plans, review records or `status.md`, i.e. historical narrative that should stay byte-exact.

---

## 1. Q1 — `GEMINI.md` (delete vs banner)

### 1.1 Fresh live facts

| check | result on 2026-12-17 |
|---|---|
| `ls GEMINI.md` | **absent** (same for `AGENTS.md`) |
| `git ls-files --error-unmatch GEMINI.md` | untracked / not in the index |
| `.gitignore` | `L199 AGENTS.md`, `L200 GEMINI.md` under `# Per-tool agent instruction stubs (squad-generated, near-identical)` |
| `git log --all --oneline -- GEMINI.md AGENTS.md` | **no commits** in the refs checked |
| tracked references | **61 lines / 15 files** (incl. `.gitignore`); **60** of those lines in `*.md` |
| working-tree references | **251 occurrences / 219 lines / 36 files** |
| Markdown link targets | **0** |

Files with tracked mentions: `.gitignore`, `plans/phase-plan-r3.md`, `plans/phase6-chunk-precheck.md`, `plans/phase6-consolidation-dryrun.md`, `plans/phase6-docs-consolidation-plan.md`, `plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`, `plans/phase6-ops-docs.md`, `plans/phase6-stale-claims-20261212.md`, `plans/review-phase-plan-r4-staleness-20261212.md`, `plans/review-phase6-chunk-precheck-20261212.md`, `plans/review-phase6-consolidation-20261212.md`, `plans/review-r9-phase-plan-r2.md`, `plans/untracked-inventory.md`, `status.md`.

The tracked mentions are historical prose: consolidation/merge plans that record the R4/R9 root
state, review records, `plans/phase-plan-r3.md`, `plans/untracked-inventory.md` and `status.md`.
None is a link that would break if the file stays absent.

**Evidence caveat (per review finding 3):** `git log --all` and a checkout-wide `find` prove only
that the file is not in *this checkout or the refs checked*; they cannot prove it is unrecoverable
from other clones, hosts, backups or unreachable objects. Neither option below asserts global
unrecoverability, and neither establishes authorization to re-create the stubs.

### 1.2 Options and consequences

| | **A — strict single pointer; treat as already retired** | **B — re-create `GEMINI.md` with a banner pointing to `AGENTS.md`/README** |
|---|---|---|
| action | record the absence as the chosen disposition; edit nothing | write a new gitignored file; `git add -f` to commit it (possible — a `.gitignore` edit is *not* technically required, per review finding 3) |
| rule fit | matches the "one pointer" convention without touching bytes | restores a file the project deliberately ignores as a near-identical squad stub; needs a policy change plus forced tracking |
| fresh checkout | stays clean | the banner disappears unless force-tracked; if force-tracked, two near-identical instruction stubs return after D-010 removed the attribution set |
| reference churn | none | 61 historical mentions still describe a file that was absent at R4/R9; a banner does not make them accurate |
| ownership | within C2: no file edit; outside C2: optional `.gitignore`/`status.md` cleanup | new `GEMINI.md` is in C2's file set, but the policy decision is a user ruling, not a C2 inference |
| risk | none to links or build | adds a tracked file that future checkouts must keep in sync; reopens the D-010 cleanup question |

### 1.3 Recommendation — **A**, recorded as a no-op

Adopt the single-pointer convention and record that it is **already satisfied**: `GEMINI.md` does not
exist, is not tracked, and is ignored by policy. Do not recreate it and do not rewrite the
61 historical mentions — they are frozen records of an earlier root state. If the
supervisor wants the stale pointer prose or `.gitignore` L200 cleaned up, that is a separate,
explicitly owned task outside C2's file set; it must not be smuggled into this ruling.

---

## 2. Q2 — `memdio-issues.md` (keep at root vs move to `docs/history/`)

### 2.1 Fresh live facts

| check | result on 2026-12-17 |
|---|---|
| file | **present**, 376 bytes, **tracked** |
| content | one dated entry (`## 2026-12-11 (session 4)`) about a `memdio decode` CRC mismatch, ending **"Not a blocker; flagged for a future store-integrity check."** — an **open** follow-up |
| tracked references | **35 lines / 15 files**; **35** in `*.md` |
| working-tree references | **124 occurrences / 111 lines / 33 files** |
| Markdown link targets | **0** |

Files with tracked mentions: `plans/phase-plan-r3.md`, `plans/phase-plan-r4.md`, `plans/phase-plan-r5.md`, `plans/phase6-chunk-precheck.md`, `plans/phase6-consolidation-dryrun.md`, `plans/phase6-docs-consolidation-plan.md`, `plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`, `plans/phase6-stale-claims-20261212.md`, `plans/review-phase-plan-r4-staleness-20261212.md`, `plans/review-phase6-chunk-precheck-20261212.md`, `plans/review-phase6-consolidation-20261212.md`, `plans/review-r11-phase-plan-r3.md`, `plans/review-r12-phase-plan-r4.md`, `status.md`.

Plan-level counts differ by scope and drift: execution plan §2 row 7 says **8** refs;
the R9/R12 reviews called the file untracked at that time; `status.md` records 33/14 at one point and
the vote prep 75 refs. All are snapshots under different scopes (tracked vs working tree, line vs
occurrence, whole repo vs `plans/`). The 2026-12-17 values above supersede them for this analysis.

### 2.2 Options and consequences

| | **A — keep at root as the live issues log** | **B — `git mv` to `docs/history/` as a static record** |
|---|---|---|
| semantics | an open item stays visible in the root tracker | an open item is filed as history and likely goes stale |
| D-006 fit | consistent: D-006 archives **superseded** artifacts; this file is not superseded | misapplies D-006 — move is for superseded material, not live trackers |
| references | 35 prose mentions remain accurate | every mention that calls it a root issues log becomes stale; no links break, but prose drifts |
| work / risk | none | one `git mv` plus a status note; reviewer must confirm the CRC item is genuinely closed before archiving |
| ownership | no edit needed (or C2 may append a status line) | `git mv` is in C2's file set, but moving an open tracker is a user decision |

### 2.3 Recommendation — **A (keep)**

Keep the file at root. The CRC item is explicitly "flagged for a future store-integrity check", so
the log is live, not static. If the supervisor considers the item closed, the correct order is:
close/resolve the item in the log first, then re-present option B with evidence — not move first and
declare it historical. This is the only option with zero prose drift and no new owner needed.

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

**Provenance search performed (2026-12-17).** Exact-string search over the whole working tree
(excluding `.git`, `.venv*`, `node_modules`, `target`, `dist`, `.cao-tasks`) and explicitly over all
**153** files under `phase4-results/` for the five literal values:

| README row | value | files containing the exact literal |
|---|---|---|

| `| Store memory | 67ms¹ |` | `67ms` | `README.md`, `plans/phase4-claims-audit.md`, `plans/phase4-claims-remediation.md`, `plans/phase6-c2-disposition-analysis-s23.md`, `plans/phase6-c2-rulings-brief.md`, `plans/phase6-c2-vote-prep-s23.md`, `plans/phase6-readiness-s23.md`, `plans/work-phase6-c2-live-check-s23.md` |
| `| Retrieve memory | 15ms¹ |` | `15ms` | `README.md`, `plans/phase4-claims-audit.md`, `plans/phase4-claims-remediation.md`, `plans/phase6-c2-disposition-analysis-s23.md`, `plans/phase6-c2-rulings-brief.md`, `plans/phase6-c2-vote-prep-s23.md`, `plans/phase6-readiness-s23.md`, `plans/work-phase6-c2-live-check-s23.md` |
| `| Word search (FTS5) | <1ms¹ |` | `<1ms` | `README.md`, `plans/phase4-claims-audit.md`, `plans/phase4-claims-remediation.md`, `plans/phase6-c2-disposition-analysis-s23.md`, `plans/phase6-c2-rulings-brief.md`, `plans/phase6-c2-vote-prep-s23.md`, `plans/phase6-readiness-s23.md`, `plans/work-phase6-c2-live-check-s23.md` |
| `| Semantic search | 150ms¹ |` | `150ms` | `README.md`, `plans/phase4-claims-audit.md`, `plans/phase4-claims-remediation.md`, `plans/phase6-c2-disposition-analysis-s23.md`, `plans/phase6-c2-rulings-brief.md`, `plans/phase6-c2-vote-prep-s23.md`, `plans/phase6-readiness-s23.md`, `plans/work-phase6-c2-live-check-s23.md` |
| `| MCP server cold start | 127ms¹ |` | `127ms` | `README.md`, `plans/phase4-claims-audit.md`, `plans/phase4-claims-remediation.md`, `plans/phase6-c2-disposition-analysis-s23.md`, `plans/phase6-c2-rulings-brief.md`, `plans/phase6-c2-vote-prep-s23.md`, `plans/phase6-readiness-s23.md`, `plans/work-phase6-c2-live-check-s23.md` |

Every hit is `README.md` itself or a **derivative planning note** that quotes README
(`plans/phase6-c2-vote-prep-s23.md`, `plans/phase6-c2-rulings-brief.md`,
`plans/phase4-claims-audit.md`, `plans/phase6-readiness-s23.md`,
`plans/work-phase6-c2-live-check-s23.md`, `plans/phase4-claims-remediation.md`, and this analysis).
**No measurement artifact, timing JSON, gate JSON or benchmark summary contains any of the five
values.** The near-match `15 ms` (with a space) occurs only inside two raw `bench_gate.md` files as
`Standalone memdio_rs (MEM3) informational: 3.215 ms / 20.015 ms (not a storage/semantic speedup)` — a
different operation, not README provenance.

**Scope qualification (per review finding 2):** this establishes *no qualifying source identified in
the inspected tree*, not a universal impossibility. Verification remains blocked pending a
comprehensive evidence search across all metric names and any external host data.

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

Codec medians are ≈3.12–3.23 ms (mac2 short); the short-cell speedup is 0.975 — no 1.3× claim
survives. These are codec/semantic micro-benchmarks, **not** store/retrieve/FTS5/cold-start latencies,
so they cannot be used to "source" the README rows by analogy.

**Alternative harness checked:** `profiling/profile_memdio.py` and `profiling/README.md` exist, but
the harness emits p50/p95/p99, **not IQR**, and has no MCP cold-start measurement; extending it is
new work, not an available source.

### 3.2 Options and consequences

| | **A — verify each number (≥5-repeat median+IQR)** | **B — UNVERIFIED banner** |
|---|---|---|
| feasibility today | **blocked**: 4 rows have no qualifying source in the inspected tree; the 5th (150 ms semantic) is not supported by any Phase 4 semantic median (all six ≤ 67.73 ms) and cannot be reintroduced as a speedup under D-007 | immediate; one or two lines inside L18–26 |
| work | extend the profiling harness to IQR, add a cold-start measurement and FTS5/store/retrieve cases, run ≥5 repeats, commit results, then rewrite all 5 rows with host+n+SHA | keep values byte-identical, label them clearly |
| consequence if done badly | inventing provenance or reusing Phase 4 medians would be a false attribution and a D-007 conflict | readers see lower-confidence numbers; no data is falsified |
| ownership | a benchmark task with a new owner; outside C2 | inside C2's allowed `README.md` L18–26 window |
| link impact | none | none |

### 3.3 Recommendation — **B now; A as a separate benchmark task**

Add a single explicit line inside **L18–26**, immediately after the table, without changing any
number or the L28 footnote:

```
> UNVERIFIED — these are single-run development figures; no qualifying provenance
> (host, n, IQR or SHA) was identified for any row. See Phase 4 results for
> verified median+n benchmarks of different operations; do not read them as
> provenance for these figures.
```

Do **not** delete or replace the five numbers — that would be a substantive product-doc edit, not a
sourcing fix. Do **not** add a "1.3× faster" claim; D-007 withdrew it. Defer option A to a dedicated
benchmark task that produces host/n/median+IQR evidence for all five operations before any number is
changed.

---

## 4. Cross-cutting findings

1. **No link rewrites.** 61 GEMINI and 35 memdio-issues tracked lines are prose;
   0 + 0 are link targets. The relative-link checker is unaffected by any of
   the three dispositions; its repository-wide red state (FAIL=86) is unrelated and remains open for
   the C3/C6 work (`plans/phase6-link-baseline-s23.md`).
2. **A README-only link run is diagnostic, not the exit gate.** Execution plan §4 C2 requires the
   repository-wide `python3 scripts/check_relative_links.py` to be clean plus
   `uv pip install -e . --dry-run` exit 0 and a `git grep` consistency check. None of those were run
   or assessed here; a scoped run cannot replace them without an authorized plan change.
3. **C2's file set is the binding constraint.** All three recommendations fit inside
   `GEMINI.md` / `memdio-issues.md` / `README.md` L18–26. `.gitignore` L200, `status.md`, plan files
   and the L28 footnote stay untouched.
4. **Historical counts are not edit sets.** 8 / 16 / 58 / 75 are earlier scope- and time-dependent
   snapshots. Re-grep before execution; do not rewrite frozen review or plan text to match a new count.
5. **The rulings do not conflict.** Q1 needs no edit; Q2 needs no edit; Q5 needs one banner line.

---

## 5. Verification commands for the executing chunk (read-only)

```bash
# Q1 / Q2 — confirm dispositions and absence
ls -l GEMINI.md AGENTS.md memdio-issues.md 2>&1
git grep -n 'GEMINI\|memdio-issues' -- '*.md' | wc -l
git grep -n 'GEMINI\|memdio-issues' | grep '\]\('    # expect no link targets

# Q5 — confirm banner landed inside the allowed window, numbers and footnote unchanged
sed -n '18,28p' README.md
git diff -- README.md                                  # expect only added banner line within L18-26

# Owner-agnostic checks (run by C6, not C2)
python3 scripts/check_relative_links.py --root . --strict
uv pip install -e . --dry-run
```

---

## 6. Non-goals / open items

- No source file, benchmark or git state changed by this analysis; the report is the sole deliverable.
- This document **recommends**; Q1/Q2/Q5 remain user decisions per execution plan §5 items 1/2/5.
- Optional follow-ups needing separate ownership: clean stale GEMINI prose/`.gitignore` L200; resolve
  the `memdio-issues.md` CRC item; produce new benchmark data for option A.
- Review `plans/review-phase6-c2-live-check-s23.md` findings 1–4 are addressed in §0/§1.1/§2.1/§3.1/§4.

---

*Prepared for session 23 (Phase 6 C2 disposition analysis REDO).*

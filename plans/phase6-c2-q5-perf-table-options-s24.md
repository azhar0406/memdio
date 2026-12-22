# Implementation Checklist — Q5 PERF-TABLE OPTIONS (s24)

**Task:** Decide whether to (A) verify each perf-table number against ≥5-repeat median+IQR benchmarks (new benchmark task) or (B) keep the current `UNVERIFIED` banner in `README.md` L18–26 and treat it as an immediate, low-risk placeholder while the benchmark task produces real data.

**Inputs**
- `README.md` L18–26 (performance table) and footnote L28.
- Fresh live facts (2026-12-17T04:33:57Z): table rows and their exact literals.
- Provenance search over 153 files under `phase4-results/` for the five literals (`67ms`, `15ms`, `<1ms`, `150ms`, `127ms`).
- Phase 4 fixtures referenced by criterion 14 (`c14-phase4-schema-fixture.json`) — all checks PASS.
- Raw gate files (`raw-a37-short-r02-a1/bench_gate.md`, `raw-mac-long-r01-a1/bench_gate.md`) contain near-matches with spaces (20.015 ms, 3.215 ms) — **not** Phase 4 measurement output.
- Profiling harness (`profiling/README.md`, `profiling/run_memdio.py`) reports p50/p95/p99, not IQR or cold-start; extending it is new work.

---

## 1. Current state (option B — UNVERIFIED banner)

- Leave `README.md` L18–26 exactly as it stands (single-run values, superscript `¹`).  
- Insert a **four-line UNVERIFIED banner block** immediately after the table (line 27), before the footnote L28. Suggested text (verbatim):

```
> UNVERIFIED — these are single-run development figures; no qualifying provenance
> (host, n, IQR or SHA) was identified for any row. See Phase 4 results for
> verified median+n benchmarks of different operations; do not read them as
> provenance for these figures.
```

- Footnote L28 remains byte-identical ("single-run measurements … Provenance (host, n, date) not found…").

### 1.1 Exact README lines that would **change** (none under option B)
None. Option B does **not** modify lines 18–26 or L28.

### 1.2 Exact README lines that would **not** change (under option B)
Lines 18–26 (table) and footnote L28 stay untouched.

### 1.3 Risks of option B
- Readers see lower-confidence numbers; no data is falsified.
- Must defer option A to a dedicated benchmark task producing host/n/median+IQR evidence for all five operations.
- Owner of the new benchmark task is **outside C2** (per §Method); coordination required.
- If the supervisor later decides to widen the file set, the four-line block becomes part of the edit scope.

---

## 2. Option A — Verify each number via ≥5-repeat median+IQR (benchmark task)

### 2.1 Feasibility today: **BLOCKED**

| Operation | README value | Qualifying Phase 4 source? | Status |
|---|---|---|---|
| Store memory | 67 ms¹ | None found in inspected tree; only appears in derivative prose and raw gates (20.015 ms, 3.215 ms) | ❌ No qualifying source |
| Retrieve memory | 15 ms¹ | Same as above | ❌ No qualifying source |
| Word search (FTS5) | <1 ms¹ | Same as above | ❌ No qualifying source |
| Semantic search | 150 ms¹ | Max Phase 4 semantic median ≈ 67.73 ms (a37/short long) — far below 150 ms; no semantic median+IQR for 150 ms | ❌ Cannot support 150 ms speedup under D‑007 |
| MCP server cold start | 127 ms¹ | No cold-start measurement artifact; alternative harness (`profiling/README.md`) gives p50/p95/p99, not cold-start latency | ❌ No qualifying source |

**Why blocked:**
- Single-run values exist nowhere in `phase4-results/` round docs, gate files, or manifest JSONs.
- Four of the five rows lack *any* Phase 4 evidence; even the closest raw-gate numbers differ in meaning (they describe standalone memdio_rs informational runs, not store/retrieve/FTS5/cold-start).
- The alternative profiling harness does not measure cold starts or provide IQR.

### 2.2 Required actions for option A (if approved)
1. **Generate ≥5 independent repeat runs** of each operation on multiple hosts (n ≥ 5, IQR computed).
2. Map each run to a Phase 4 artifact (mac2/short, mac2/long, a37/short, a37/long, composed2/…) containing ≥5 round docs.
3. Compute **median + IQR** for each operation and record host, n, date.
4. Populate the manifest entry(s) for each operation (mirroring `c14-phase4-schema-fixture.json` schema).
5. Rewrite `README.md` L18–26 with the verified values and update the superscript footnote L28 if the supervisor widens the file set.
6. Link the new evidence to the existing `postfix-parity-summary.md` fixtures where applicable.

### 2.3 Consequences / risks (option A)
- **False attribution**: using Phase 4 parity/semantic medians for store/retrieve/FTS5/cold-start would mislabel codec/semantic micro-benchmarks as provenance.
- **D‑007 conflict**: 150 ms semantic-search speedup contradicts the withdrawn "1.3× faster" claim; reintroducing it requires explicit approval.
- **Ownership split**: generating the ≥5-repeat median+IQR/cold-start evidence is **outside C2** (new benchmark task); the subsequent `README.md` rewrite remains in C2 unless reassigned.
- **CI impact**: `.github/workflows/parity.yml` matrix expects specific parity test sets; replacing single-run values could break parity tests until new artifacts land.

### 2.4 Option A — Summary table

| Step | Detail |
|---|---|
| Verify each number | Replace L18–26 rows with ≥5-repeat median+IQR values |
| Source Phase 4 fixtures | `phase4-results/{mac,a37,composed}/.../postfix-parity-summary.md`, `raw-*.md/bench_gate.md`, `manifest.json` |
| Risk | Mis-attribution, D‑007 conflict, unowned benchmark task |
| Decision needed | Supervisor ruling on whether to open a new benchmark task (outside C2) |

---

## 3. Option B — UNVERIFIED banner (recommended immediate action)

- **Action:** Edit `README.md` only lines 27–30 (insert four-line block after L26, before footnote L28). Do **not** touch lines 18–26 or L28.
- **Result:** Keeps current numbers and footnote byte-identical; adds explicit "UNVERIFIED" disclaimer.
- **Risks:**
  - Low confidence in the numbers; no data falsification.
  - Future re-evaluation may demand option A once benchmark data arrives.
  - Requires coordination with an external benchmark task owner (outside C2).

---

## 4. Cross-check: Phase 4 fixtures (c14-phase4-schema-fixture.json)

- File: `phase5-results/c14-phase4-schema-fixture.json`.
- Verdict: overall **PASS**; all seven accuracy checks pass, including `accuracy.python.decode_errors_total == 0`, `wrong_fraction_max == 0.0`, no flat `decode_errors_total`, and regenerated accuracy block equals committed block.
- This confirms **criterion 14** (Phase 4 schema compatibility) but provides **no timing/provenance** for the perf-table rows; therefore option A remains blocked.

---

## 5. Recommendation (from phase6-c2-disposition-analysis-fix-s24.md, §3.3)

**Choose Option B now.** Add the four-line UNVERIFIED banner block inside L18–26 (after the table, before the footnote). Defer Option A to a dedicated benchmark task that produces host/n/median+IQR evidence for all five operations; when such evidence exists, perform the L18–26 rewrite as part of C2 unless explicitly reassigned.

---

*Prepared from:* `README.md` L18–28, `phase6-c2-disposition-analysis-fix-s24.md` §3, `c14-phase4-schema-fixture.json`, raw gate files, profiling harness notes, and provenance search (2026-12-17T04:33:57Z).

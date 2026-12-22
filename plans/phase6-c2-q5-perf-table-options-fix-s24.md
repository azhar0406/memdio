# Implementation Checklist — Q5 PERF-TABLE OPTIONS (s24, revised after review)

**Task:** revise `plans/phase6-c2-q5-perf-table-options-s24.md` to satisfy all
required changes in `plans/review-phase6-c2-q5-perf-table-options-s24.md`
(verdict **CHANGES_REQUESTED**).
**Mode:** READ-ONLY. This file is the only write. `README.md` was not edited; no
evidence/source file was changed; no git-mutating command was run; no benchmark
was run.
**Capture:** 2026-12-17T07:02:12Z, branch `phase5-parity` @ `64fae9b`
(`64fae9be3e4e729893fcbe87dc66d3e42e71062e`).
**Decision status:** Q5 is a **user decision** (`plans/phase6-execution-plan.md`
L195–201, item 5 at **L201**). No **USER RULING** on Q5 was found in
`decisions.md` at capture; `status.md` contains only developer task summaries
(`status.md:907` describes the prior checklist as "option B chosen"), not a user
decision. **Option B is a recommendation only; this checklist never decides the
question.** If a user ruling has since been recorded, it supersedes the
recommendation below.

**Review-change map:** required change 1 (current state, ruling, exact edit
boundary) → §1, §3, §5; required change 2 (Option A evidence plan) → §2;
required change 3 (fact/citation errors) → §1.1, §2.1, §2.2, §4.

---

## 1. Current state (verified live, 2026-12-17T07:02:12Z)

`README.md` is tracked and clean at capture: 353 lines, 13,663 bytes, sha256
`0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`.

**There is currently NO UNVERIFIED banner in `README.md`.** Lines 18–28 are
exactly:

```
18  ## Performance
19
20  | Operation | Time |
21  |-----------|------|
22  | Store memory | 67ms¹ |
23  | Retrieve memory | 15ms¹ |
24  | Word search (FTS5) | <1ms¹ |
25  | Semantic search | 150ms¹ |
26  | MCP server cold start | 127ms¹ |
27
28  ¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. For verified timing results with median+n statistics, see Phase 4 results (`phase4-results/mac2/results/`). For the four-cell cross-host composition (Mac Mini short/long + Agent37 short/long, with Agent37 non-decision grade), see `phase4-results/composed2/`.
```

**C2 edit window:** `plans/phase6-execution-plan.md` **L155–158** (L157) allows
C2 to edit `README.md` **only at L18–26**. The footnote at **L28 is outside the
window** and must remain byte-identical unless the supervisor expands the file
set. Note that inserting a banner changes `README.md` (new content, line count,
hash) even when every existing table row and the L28 footnote are preserved.

### 1.1 Fact corrections to the previous checklist

| Previous claim | Corrected fact |
|---|---|
| "Option B — UNVERIFIED banner" current state | **No banner exists** in README today; B is a proposal/recommendation pending the Q5 user decision. |
| Banner inserted after the table at L27, "inside L18–26" | Original L27 is **outside L18–26**. Only an in-window insertion is permitted without a scope expansion; see §3.1. An after-table placement is **blocked** pending written supervisor approval widening the file set. |
| Raw gate files are "**not** Phase 4 measurement output" | They **are** Phase 4 raw measurement output (`bench_gate.md`), but the values are **standalone `memdio_rs` (MEM3) informational codec measurements**, explicitly labelled "not a storage/semantic speedup": `phase4-results/a37/results/short/raw-a37-short-r02-a1/bench_gate.md:25` = `20.015 ms`, and `phase4-results/mac2/results/long/raw-mac-long-r01-a1/bench_gate.md:25` = `3.215 ms`. They are **not** the README 15 ms retrieval figure and do not source any README row. (The earlier path omitted `mac2/`; the `mac/` long r01 gate reads `3.243 ms`.) |
| `profiling/run_memdio.py` exists | **It does not exist.** The harness is `profiling/profile_memdio.py` (with `profiling/README.md`). |
| Profiling harness only lacks IQR | `profiling/profile_memdio.py` really covers `store` (`StorageManager.store()`), `retrieve` (`StorageManager.retrieve()`), and `fts` (`StorageManager.search()`); its `semantic_scan` is a **numpy proxy** for the sqlite-vector full scan (fastembed/sqlite_vector absent; excludes BLOB reads, joins and embedding-model cost), not real `StorageManager.semantic_search()`. It has **no MCP cold-start measurement** and emits **p50/p95/p99**, not IQR (`profile_memdio.py:100`). Its current `.venv` timings are Python-fallback because the prebuilt `.so` fails to load (`profiling/README.md:38–47`). |
| "Cannot support 150 ms speedup under D-007" | A 150 ms **latency** is not a speedup claim. **D-007** (`decisions.md:50`, L60) defers the specific Phase 0 `semantic speedup >= 1.3x` gate; it does not prohibit reporting a supported latency. The problem with 150 ms is simply **no qualifying provenance** in the inspected tree. Do not present any benchmark result as reintroducing the withdrawn `>=1.3x` gate. |
| Semantic median "≈67.73 ms (a37/short long)" | **67.7275 ms is the `a37` long semantic-python median** (`phase4-results/a37/results/long/postfix-parity-summary.md:31`), not "short long". |
| C14 "all checks PASS" as current confirmation | `phase5-results/c14-phase4-schema-fixture.json` **records** overall PASS for four fixtures and their reaggregation checks; it is **historical schema/reaggregation evidence**, not fresh execution and not performance proof. |
| README-only edit could "break parity tests" | **Unsupported and removed.** No parity workflow/test or Rust bench reads README content (`.github/workflows/parity.yml`, `.github/workflows/rust.yml`, `memdio-rs/bench/`, `tests/`). The only README-adjacent check is `tests/test_check_relative_links.py::test_real_repo_checker_runs`, which runs the repo link checker and asserts `scanned_files > 0` and `ok >= 1`; the banner adds no links. See §3.3 for real post-edit checks. |

### 1.2 Provenance search (q5 scope)

Search performed 2026-12-17 (read-only), excluding `.git`, `.venv*`,
`node_modules`, `target`, `dist`, `.cao-tasks`, and the
`phase5-results/source-snapshot-s24/tree/` copy:

- All **153 files** under `phase4-results/`: **0 hits** for the exact lexemes
  `67ms`, `15ms`, `<1ms`, `150ms`, `127ms` (and no measurement artifact/timing
  JSON/gate JSON/summary contains them).
- Live working tree: each literal appears only in `README.md` itself and in
  derivative planning/review notes quoting README; none provides measurement
  provenance.
- Scope qualification: this establishes **no qualifying source identified in
  the inspected tree**, not a universal impossibility (external host data was
  not inspected).

**Phase 4 evidence is contrast, not provenance.** The six
`postfix-parity-summary.md` files (`mac/results/{short,long}`,
`mac2/results/{short,long}`, `a37/results/{short,long}`) report
`median_of_round_mean_ms`, `n=5`, IQR, and `semantic_1_3x =
WITHDRAWN_SCOPE_B` (D-007). Semantic-python medians are 1.99423–67.7275 ms
(highest: `a37` long `67.7275 ms`, IQR `[56.7253, 72.0229]`; `mac2` long
`15.1393 ms`; `mac2` short `2.00443 ms`). These are codec/semantic
micro-benchmarks for different workloads, not store/retrieve/FTS5/MCP
cold-start latencies; they cannot source any README row by analogy.

---

## 2. Option A — verify/replace each number via ≥5-repeat median+IQR benchmarks

### 2.1 Feasibility today: **BLOCKED (outside C2; needs separate authorization)**

| Operation | README value | Qualifying source in inspected tree? | Status |
|---|---|---|---|
| Store memory | `67ms¹` | None. 0 exact hits in `phase4-results/` (153 files); raw-gate values are standalone codec measurements, not store ingest. | ❌ No provenance |
| Retrieve memory | `15ms¹` | None. The 20.015 ms / 3.215 ms raw-gate values are standalone `memdio_rs` (MEM3) informational codec measurements, not retrieval latency. | ❌ No provenance |
| Word search (FTS5) | `<1ms¹` | None. Phase 4 summaries cover codec and semantic scans, not FTS5 query latency. | ❌ No provenance |
| Semantic search | `150ms¹` | None. Six Phase 4 semantic-python medians range 1.99–67.73 ms (highest 67.7275 ms, `a37` long) and are a different workload/harness. The number is a latency, not a speedup claim, and D-007 does not bar reporting a supported latency. | ❌ No provenance |
| MCP server cold start | `127ms¹` | None. No cold-start artifact; `profiling/profile_memdio.py` has no cold-start workload and reports p50/p95/p99, not IQR. | ❌ No provenance |

**Why blocked:** no artifact in the inspected tree sources any of the five
figures, and creating new measurements is a separate benchmark workstream, not
a C2 edit. Existing Phase 4 artifacts are **frozen** (`frozen source rev
8c9b885`, wheel/harness hashes and `untouched_after_session: True` in each
summary) and must be preserved **byte-for-byte**.

### 2.2 Two distinct questions (do not conflate)

1. **Verification of the exact existing single-run figures** (67, 15, <1, 150,
   127 ms): can any qualifying artifact show these figures came from a defined
   measurement with host/n/date? Result in the inspected tree: **no**. New
   benchmarks cannot retroactively verify or authenticate these old single-run
   values.
2. **New replacement measurements**: if the user chooses A, a separately
   authorized benchmark task produces new median+IQR figures for defined
   workloads/environments; those **new numbers** replace the README row values
   (or are reported as new host-labelled measurements). Evidence for new
   replacement measurements is not evidence for the old figures. Any README
   row not backed by accepted new evidence remains unsourced.

### 2.3 Required conditions for an Option A benchmark task

A separate **user/supervisor authorization** must open a benchmark task with a
**named owner outside C2** and an **authorized benchmark host or hosts**
(not this development server; no local benchmarks here). The task must define
and capture:

1. **Workload definition for each of the five operations** (realistic, with
   parameters recorded; do not reuse Phase 4 codec/semantic micro-benchmarks):
   - *Store memory:* per-memory ingest latency through the real
     `StorageManager.store()` path (codec encode + FLAC write + FTS insert);
     define corpus (size, content mix, unique IDs), warm-up, storage/DB reset
     policy, concurrency=1 unless stated, and `MEMDIO_USE_RUST` mode.
   - *Retrieve memory:* per-memory read latency through the real
     `StorageManager.retrieve()` path (FLAC read + codec decode); define the
     stored corpus, memory-selection rule/seed, number of ops, and cache state.
   - *Word search (FTS5):* per-query latency through real
     `StorageManager.search()`; define corpus, query set/frequencies, result
     limit, and index warm state.
   - *Semantic search:* real `StorageManager.semantic_search()` with the
     configured embedding model and sqlite-vector extension; define query set,
     top-k, embedding/cache policy. If dependencies are unavailable, a proxy
     must be explicitly labelled as such with exclusions (the existing harness
     `semantic_scan` is a numpy proxy, not actual semantic search).
   - *MCP server cold start:* define the exact launch command/transport,
     readiness signal (e.g. first successful protocol/tool response),
     fresh-process precondition per repeat, timeout, and startup wall-clock
     interval; each repeat starts a new server process. Record build/commit.
2. **Repeats and statistics:** **at least 5 measured repeats** per operation
   (independent runs/processes, not 5 operations inside one run), with
   median + IQR (state quantile method), reported per operation and host;
   include raw per-repeat samples and state warm-up exclusion. Do not pool
   hosts unless the protocol explicitly defines a cross-host statistic.
3. **Provenance for every run:** host OS/arch and relevant hardware,
   **UTC date/timestamps**, **commit SHA**, build/package hashes (wheel/`.so`),
   Python and Rust tool versions, dependency versions (SQLite/FTS5, embedding
   libraries), relevant environment variables, workload parameters/corpus
   identity, seed, **exact command line**, and **exit code**. Evidence files
   should carry the project evidence header (exact command, tool version, host
   OS, UTC timestamp, exit code).
4. **Immutable new raw artifacts:** write new raw logs/JSON/TSV per repeat into
   a **new versioned evidence directory** outside `phase4-results/` (path fixed
   at authorization), plus a manifest of sha256 checksums and generator/harness
   version/commit. Write once; no post-hoc rewriting. Preserve all existing
   `phase4-results/**` files byte-for-byte; do **not** map new runs into
   existing frozen Phase 4 round documents and do **not** copy/populate the C14
   schema (it is an accuracy-schema fixture, not a latency-results manifest).
5. **Traceable per-row summary:** a reviewable summary mapping each README row
   → workload definition → raw artifact path(s) + hash → statistic (n, median,
   IQR, host, date, commit). Link Phase 4 artifacts only where genuinely
   relevant as contrast; do not cite them as provenance for these figures.
6. **Write-back ownership:** after accepted evidence exists, the `README.md`
   **L18–26** rewrite remains C2's (unless explicitly reassigned). Replacing the
   rows makes the L28 footnote ("single-run measurements") stale; L28 is outside
   C2's window, so updating it requires supervisor scope expansion. Either the
   supervisor grants L28, or the footnote stays and the replacement is blocked
   from a fully consistent README edit.

### 2.4 Consequences / risks (Option A)

- **False attribution risk:** reusing Phase 4 codec/semantic micro-benchmarks
  for store/retrieve/FTS5/cold start would mislabel different workloads as
  provenance. Do not do this.
- **D-007:** reporting a measured semantic latency is not itself a speedup
  claim and is permitted if supported; the specific Phase 0
  `semantic speedup >= 1.3x` gate stays deferred. Do not present results as a
  `1.3x` speedup claim or reintroduce that gate.
- **Ownership split:** evidence generation is a new authorized benchmark task
  outside C2; README write-back stays in C2. No benchmark is run by this task.
- **Frozen artifacts:** preserve `phase4-results/**` byte-for-byte; no mapping
  into `postfix-parity-summary.md`/round documents or C14 manifest.
- **Tests/CI:** a README text/table edit does **not** break parity tests — no
  parity workload/test reads README values. If README gains relative links to
  new evidence, the repository relative-link checker applies; see §3.3.
- **Cost/time:** new hosts, ≥5 repeats for five operations, embedding/MCP
  infrastructure, and review; requires user go-ahead.

### 2.5 Option A summary table

| Step | Detail |
|---|---|
| Verify old single-run figures | **No** qualifying source found in inspected tree; new runs cannot verify/authenticate old single-run values. |
| Produce replacement evidence | Separately authorized benchmark owner/host; define all 5 workloads; ≥5 repeats; median+IQR; full provenance; immutable new raw artifacts; per-row traceable summary. |
| Preserve frozen data | `phase4-results/**` byte-for-byte untouched; no new runs in frozen round docs; no C14 manifest reuse. |
| Write back | Rewrite README L18–26 only (C2, unless reassigned); L28 footnote needs scope expansion. |
| Risk | Mis-attribution, unowned benchmark task, footnote drift; D-007 prohibits only the specific `>=1.3x` gate/claim, not supported latency reporting. |
| Decision needed | User Q5 ruling (execution plan L201) + separate benchmark authorization. |

---

## 3. Option B — UNVERIFIED banner (recommendation; pending user decision)

### 3.1 Exact in-window insertion (corrected placement)

`README.md` currently has **no** banner. C2 may edit original **L18–26 only**.
The permitted in-window placement is **between the heading and the table**:
insert a 4-line blockquote plus one trailing blank line **after original L19
(the blank line under the heading) and before original L20 (`| Operation | Time |`)**.

Exact proposed block (add these 5 lines):

```
> UNVERIFIED — these are single-run development figures; no qualifying
> provenance (host, n, date, IQR or raw artifact) was identified in the repo
> for any row. Phase 4 results report median+n measurements for different
> operations (codec/semantic micro-benchmarks) and do not source these figures.
```

Expected `git diff` (only additions; original L18–19 and L20–28 stay
byte-identical, so every table row and the L28 footnote text are unchanged;
the footnote and following lines shift down by 5 lines):

```diff
@@ -17,6 +17,11 @@
 
 ## Performance
 
+> UNVERIFIED — these are single-run development figures; no qualifying
+> provenance (host, n, date, IQR or raw artifact) was identified in the repo
+> for any row. Phase 4 results report median+n measurements for different
+> operations (codec/semantic micro-benchmarks) and do not source these figures.
+
 | Operation | Time |
 |-----------|------|
 | Store memory | 67ms¹ |
```

- **In window:** the insertion occurs between original lines 19 and 20, inside
  the L18–26 window; no existing row or the L28 footnote is modified.
- **Not the after-table placement:** inserting between original L26 and L28
  (around original L27) would be **outside L18–26** and is **blocked** unless
  the supervisor authorizes a written scope expansion. The previous checklist's
  after-table/L27–30 placement is withdrawn.
- **README still changes:** adding the banner changes file content, line count
  (353 → 358) and sha256 even though existing lines are preserved. It is a
  README edit requiring the post-edit diff and gate checks in §3.3.
- The banner adds no relative links, no speedup claim, and no new numbers; do
  not delete/replace the five values and do not add a `1.3x` claim.

### 3.2 Risks of Option B

- Readers see lower-confidence figures; no data is falsified and no number
  changes.
- A later Option A benchmark task may replace the figures and banner.
- The benchmark task owner is outside C2 (coordination required); L28 already
  says "single-run … Provenance … not found", which is consistent with the
  banner.
- If the supervisor does not accept a heading-between-table insertion, the
  after-table variant is blocked pending scope expansion; do not silently edit
  L27/L28.

### 3.3 Post-edit diff and full-gate checks (for the executing chunk)

All commands run read-only after the edit (except the edit itself by the
authorized executor; this task edits nothing):

```bash
# 1. Diff scope: exactly 5 added lines in README.md, 0 deletions, no other files
git diff -- README.md
git diff --numstat -- README.md        # expected: 5	0	README.md
git diff --check                       # whitespace errors -> none
git status --short                     # expected: only intended edit(s) for the chunk

# 2. Original table rows + L28 footnote bytes preserved (pure insertion check:
#    diff has 0 deletions; inspect hunk covers only heading->table insertion)
git diff -U0 -- README.md | grep -E '^[-+@]' | head -20

# 3. Full-gate link check (execution plan §3 item 1 / C2 verification command).
#    Record BEFORE and AFTER outputs; README has 0 relative links, so README's
#    link contribution must remain unchanged.
python3 scripts/check_relative_links.py
# Baseline observed 2026-12-17T07:02Z: scanned 911 Markdown files, 436 relative
# links, OK=264 WARN=0 FAIL=172, exit 2 (172 broken entries, 86 under the
# untracked phase5-results/source-snapshot-s24). README itself has 0 broken and
# 0 relative links. The repo-wide expected missing=0 is currently unmet for
# unrelated pre-existing reasons (open C3/C6 issue); the banner must add 0 new
# failures and keep exit/FAIL count unchanged.

# 4. C2 verification command (execution plan L158): install dry-run must exit 0
uv pip install -e . --dry-run
# (check exit code; banner does not touch the Installation block content)

# 5. C2 disposition consistency command (execution plan L158); unaffected by Q5
git grep -n "GEMINI\|memdio-issues"

# 6. Checker regression test (runs repo checker; should remain green)
python3 -m pytest tests/test_check_relative_links.py -q
```

`git diff --numstat` = `5 0 README.md` plus the zero-deletion diff proves every
pre-existing line (all five table rows and L28 footnote) is byte-preserved.
No parity test or workflow reads README values, so no parity re-run is required
by this edit; the relative-link checker is the real dependency. Repository-wide
§3 acceptance checks 2, 4–6 are not affected by this insertion; C6 retains
sign-off.

---

## 4. Cross-check: Phase 4 fixtures recorded by C14

- File: `phase5-results/c14-phase4-schema-fixture.json` (criterion 14).
- Content: **records overall PASS** for **four fixtures** — `mac2` short,
  `mac2` long, `a37` short, `a37` long — each with 5 round docs, 7 accuracy
  checks PASS (`accuracy.python/rust.status`, `wrong_fraction_max`,
  `known_divergences`, per-backend `decode_errors_total`, no flat
  `decode_errors_total`), and a PASS for reaggregation equality (regenerated
  accuracy block == committed accuracy block); also a CLI subcommand check
  (`python memdio-rs/bench/run_repeats.py --help`).
- This is **historical schema/reaggregation evidence recorded in Phase 5**, not
  fresh execution performed by this checklist and **not performance proof**.
  Its schema is an accuracy fixture, not a latency-results manifest, and it
  contains no timing/provenance for the README perf rows. It therefore does not
  unblock Option A.

---

## 5. Recommendation (from disposition analysis §3.3, placement corrected)

**Recommend Option B now, pending the Q5 user decision** (execution plan L201):
insert the 4-line UNVERIFIED banner in-window between the `## Performance`
heading and the table, leaving all five rows and the L28 footnote byte-identical
(§3.1). Adding it still changes README and requires the post-edit diff/gate
checks (§3.3). Keep the after-table placement blocked unless the supervisor
expands C2's window.

**Defer Option A** to a separately authorized benchmark task that produces the
§2.3 evidence for all five operations; when accepted evidence exists, the
L18–26 rewrite remains in C2 unless reassigned, and L28 footnote consistency is
a scope-expansion item. This document recommends; it does not decide Q5.

---

*Prepared from:* `README.md` L18–28 (live hash above),
`plans/review-phase6-c2-q5-perf-table-options-s24.md`,
`plans/phase6-c2-q5-perf-table-options-s24.md`,
`plans/phase6-c2-disposition-analysis-fix-s24.md` §3,
`plans/phase6-execution-plan.md` L155–158 & L195–201, `decisions.md` D-007
(L50, L60), `phase5-results/c14-phase4-schema-fixture.json`,
`phase4-results` summaries and raw `bench_gate.md` files (L25),
`profiling/README.md`, `profiling/profile_memdio.py`, live provenance search
and link-checker baseline (2026-12-17T07:02:12Z).

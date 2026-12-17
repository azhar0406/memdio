# Phase 6 C2 Q5 — Final disposition note (session 24)

**Task:** compile the final disposition and open blockers for Q5 (README.md
performance-table sourcing vs UNVERIFIED banner) from the reviewed Q5 checklist
and its reviews plus live references.
**Mode:** READ-ONLY. This file is the only write; no source, plan, README, evidence
or decision file was edited; no file moved; no Git-mutating command; no benchmark.
**Capture:** 2026-12-17T08:36:15Z · branch `phase5-parity` · HEAD
`2ec4c702fd78e026eff4211adf811d6901a62d2a`.
**Plan anchor:** `plans/phase6-execution-plan.md` (sha256 prefix `6ee16d97…`),
C2 file set **L155–158** and Q5 user gate **L195–201** (item 5 at L201).

## 1. Bottom line

- **Q5 remains an open USER DECISION and is BLOCKED (B4) pending the user ruling.**
  `decisions.md` contains no Q5 / UNVERIFIED / performance-table ruling.
- **No README edit has been made.** Live `README.md` is tracked/clean: 353 lines,
  13,663 bytes, sha256
  `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`; L18–28
  are unchanged and no UNVERIFIED banner exists.
- **The reviewed Q5 documentation is APPROVED**:
  `plans/review-p6-c2-q5-perf-table-fix-s24.md` (APPROVED, 07:05) accepted
  `plans/phase6-c2-q5-perf-table-options-fix-s24.md` (07:03) after one
  `CHANGES_REQUESTED` round on the original options note. This approves the
  analysis/checklist, **not** an edit or a ruling.
- **Disposition carried by the approved document: recommend Option B now** —
  insert the exact 4-line UNVERIFIED blockquote plus a trailing blank line
  (5 added lines) **between original L19 and L20**, inside C2's **L18–26** edit
  window, leaving all five rows and the L28 footnote byte-identical. **Option A**
  (replace the five values with ≥5-repeat median+IQR + cold-start evidence) is
  **deferred to a separately authorized benchmark task outside C2**.
- **Caution — placement/wording conflict in sibling analysis:** fix3 §4.5
  (`plans/phase6-c2-disposition-analysis-fix3-s24.md:404–414`) recommends
  adding a four-line banner "directly after the table" while calling it
  "inside L18–26". Original **L27 is outside L18–26**; the APPROVED Q5 review
  (`review-p6-c2-q5-perf-table-fix-s24.md`:13–15) explicitly confirms the
  in-window heading-to-table insertion is correct and the after-table/L27
  placement is blocked pending written scope expansion. Its banner wording also
  differs slightly. **The approved Q5 checklist §3.1 placement/block/diff is
  the reviewed target; fix3's "directly after the table" wording must not be
  executed as written.**

## 2. Evidence chain (documents)

| Stage | File | Date / verdict |
|---|---|---|
| Original options note (superseded) | `plans/phase6-c2-q5-perf-table-options-s24.md` | 06:52 |
| Review of original | `plans/review-phase6-c2-q5-perf-table-options-s24.md` | 06:53 · **CHANGES_REQUESTED** (edit boundary, Option A evidence plan, fact/citation errors) |
| Revised checklist | `plans/phase6-c2-q5-perf-table-options-fix-s24.md` | 07:03 · 367 lines |
| Review of revised checklist | `plans/review-p6-c2-q5-perf-table-fix-s24.md` | 07:05 · **APPROVED** (all three required changes verified; README untouched; 2 non-blocking minor notes) |
| C2 disposition analysis (Q5 §4) | `plans/phase6-c2-disposition-analysis-fix3-s24.md` | 07:57 (Q5 at §4 L291–421; B4 at L499; contains the "directly after the table" wording conflict) |
| C2 final decision table | `plans/work-p6-c2-disposition-final-table-s24.md` + `plans/review-p6-c2-disposition-final-table-s24.md` | 08:27 / 08:34 · review **CHANGES_REQUESTED**, defect confined to §5 mention-count rows; Q5 "B now; A only as a separate benchmark task" content verified |

No later Q5-specific review/fix exists at capture (Q5 files stop at 07:05).

## 3. Live facts re-verified (2026-12-17T08:36Z, read-only)

| Item | Live state |
|---|---|
| `README.md` | 353 lines, 13,663 bytes, sha256 `0ecf3e35…`; L18 `## Performance`, L19 blank, L20–21 table header, L22–26 five rows (`67ms¹`, `15ms¹`, `<1ms¹`, `150ms¹`, `127ms¹`), L27 blank, L28 single-run-provenance footnote; no banner; tracked/clean. |
| C2 edit window | `plans/phase6-execution-plan.md:157`: `README.md` perf-table edit at **L18–26 only**; L28 is outside the window. |
| Q5 gate | `plans/phase6-execution-plan.md:201` (§5 item 5): verify each number against a ≥5-repeat median+IQR report **or** mark the table UNVERIFIED — a user decision. |
| User ruling | None in `decisions.md` (206 lines, no Q5/UNVERIFIED/perf-table entry). `status.md:907` is a **developer task summary** saying "option B chosen"; it is not a user ruling and must not be cited as one. |
| Provenance search | 153 files under `phase4-results/` scanned live: **0 hits** each for `67ms`, `15ms`, `<1ms`, `150ms`, `127ms`. (Qualified: no qualifying source identified in the inspected tree; external data not inspected.) |
| Raw gates are contrast, not provenance | `bench_gate.md:25` L25 values: `20.015 ms` (a37 short r02), `3.215 ms` (mac2 long r01), `3.243 ms` (mac long r01), each labelled standalone `memdio_rs` (MEM3) informational, "not a storage/semantic speedup". Not the README 15 ms retrieval figure. |
| Phase 4 semantic medians | `phase4-results/a37/results/long/postfix-parity-summary.md:31` = `67.7275 ms`, IQR `[56.7253, 72.0229]`, **a37 long** semantic-python, `n=5`; different workload, not README provenance; highest of the six cells noted (1.99–67.7275 ms). |
| Profiling harness | `profiling/run_memdio.py` **absent**; `profiling/profile_memdio.py` present with `percentiles(samples, qs=(50, 95, 99))` at L100; `profiling/README.md:38–47`: fastembed/sqlite_vector absent so `semantic_scan` is a numpy lower-bound proxy (no real `semantic_search()`), `.venv` `.so` stale/Mach-O → Python fallback timings. No MCP cold-start measurement. |
| D-007 | `decisions.md:50,60`: D-007 CLOSED/RATIFIED — `semantic speedup >= 1.3x` stays deferred out of Phase 0. It does not bar reporting a supported latency; a 150 ms latency is not a speedup claim. Do not reintroduce the 1.3x claim. |
| C14 fixture | `phase5-results/c14-phase4-schema-fixture.json`: `overall: PASS` over 4 fixtures; historical accuracy-schema/reaggregation evidence, not fresh execution and not performance proof. |
| Strict link gate | `python3 scripts/check_relative_links.py` → `Scanned 2063 Markdown files, 890 relative link(s).` `OK=531 WARN=0 FAIL=359`, **exit 2**. README contributes 0 relative links and 0 broken findings (its one Markdown link is the absolute `https://…LongMemEval` link at L129). Baseline is time-sensitive: 911 scanned / `OK=264 FAIL=172` at 07:02; 919 scanned at the 07:05 review vs 911 at capture; 531/359 now (matches the 08:34 final-table review). |

## 4. Approved disposition detail

### 4.1 Option B — recommended now; blocked on the user ruling (B4)

When (and only when) the user rules for B:

1. **Insertion point:** between original `README.md` L19 (blank after `## Performance`)
   and L20 (`| Operation | Time |`) — **inside L18–26**. The after-table/L27
   placement and any L28 edit are **blocked** pending a written supervisor scope
   expansion; do not silently edit L27/L28.
2. **Exact proposed block** (from approved fix §3.1; add 4 blockquote lines + 1
   trailing blank = 5 added lines, 0 deletions):

   ```markdown
   > UNVERIFIED — these are single-run development figures; no qualifying
   > provenance (host, n, date, IQR or raw artifact) was identified in the repo
   > for any row. Phase 4 results report median+n measurements for different
   > operations (codec/semantic micro-benchmarks) and do not source these figures.
   ```

3. **Effect:** `README.md` still changes (353 → 358 lines; new sha256) even though
   every existing row and the L28 footnote stay byte-identical and shift down
   by 5 lines. `git diff --numstat README.md` expected `5 0 README.md`.
4. **Post-edit checks** (approved fix §3.3): `git diff` / `--numstat` / `--check`
   (pure insertion, no whitespace errors); before/after
   `python3 scripts/check_relative_links.py` (banner adds 0 relative links and
   0 broken findings; repo-wide `missing=0` is a separate open blocker B5);
   `uv pip install -e . --dry-run` exit 0; `git grep -n "GEMINI\|memdio-issues"`
   unaffected; `python3 -m pytest tests/test_check_relative_links.py -q`.
   No parity test/workflow reads README values, so no parity re-run is required.
5. **Wording clarification (review minor):** prefer "0 relative links and 0
   broken findings" in the checklist's §3.3 sentence when reporting; the current
   claim is checker-accurate.
6. **No number change, no 1.3x claim, no deletion of rows.** If a later Option A
   benchmark is accepted, the banner can be replaced then.

### 4.2 Option A — deferred; separately authorized benchmark task

- **Cannot verify the five old single-run figures retroactively:** no qualifying
  artifact (host, n, date, raw data) was found in the inspected tree; new runs
  produce new replacement measurements, not authentication of old values.
- **Separate authorization needed:** named benchmark owner **outside C2** and an
  authorized benchmark host (not this development server; no local benchmarks).
- **Required conditions (approved fix §2.3):** realistic per-operation workload
  definitions for store, retrieve, FTS5 word search, real semantic search, and
  MCP server cold start; **≥5 measured repeats** per operation with median + IQR
  (and raw per-repeat samples); full provenance (host, UTC date, commit, build/wheel/
  `.so` hashes, tool/dependency versions, env, corpus/seed, exact command, exit
  code); immutable new raw artifacts in a **new versioned evidence directory**
  outside `phase4-results/` with checksums manifest; traceable per-row summary.
- **Frozen inputs:** preserve `phase4-results/**` byte-for-byte; do not map new
  runs into existing round docs and do not use the C14 accuracy-schema fixture as
  a latency manifest.
- **Write-back ownership:** README L18–26 remains C2 unless reassigned; replacing
  rows makes L28's "single-run measurements" footnote stale, and L28 is outside
  C2 → needs supervisor scope expansion (or the footnote stays and full
  consistency is blocked).
- **D-007:** reporting a supported semantic latency is allowed; do not present it
  as a ≥1.3x speedup or reintroduce that deferred gate.

## 5. Open blockers (current, with evidence)

| ID | Blocker | Why it blocks Q5 / C2 | Owner | Status |
|---|---|---|---|---|
| **B4** | **Q5 user ruling** (banner vs source-every-number) | `phase6-execution-plan.md:201` makes Q5 a user decision; C2 must not choose it. Execution also needs the placement/wording conflict resolved in favor of the approved in-window insertion (see §1). | user (via supervisor) | **BLOCKED — pending user ruling** |
| **B5** | Repo-wide link gate is red | Live strict checker: `OK=531 WARN=0 FAIL=359`, exit 2 (2063 scanned, 890 links); C2's declared verification `missing=0` cannot pass; archive-tree/snapshot failures are also a C3/merge-map concern. Counts drift with the shared worktree; README itself adds 0 failures. | plans librarian (C3) / merge-map owner / supervisor (green or formally re-scope) | **BLOCKED — pre-existing, unrelated to Q5 content** |
| **B5-scope** | Scope expansion for L28 (and any after-table/L27 placement) | Approved in-window insertion preserves L28; Option A replacement makes L28 stale, and after-table banner placement is outside L18–26. Requires written supervisor approval widening C2's file set. | supervisor | **BLOCKED pending written scope expansion** |
| **B6** | Publication (`git push`/PR/tag/release) | `decisions.md:62` and execution-plan §5 item 4: local-only; not authorized. | user (via supervisor) | **BLOCKED pending authorization** |
| **O2** | Benchmark task for Option A (if ruled) | New ≥5-repeat median+IQR + cold-start evidence for 5 operations needs separate authorization/owner/host. | separately assigned owner | **Optional now; required if Q5=A** |
| **B1–B3** | Other C2 blockers (Q1/Q2 rulings & plan supersession) | Separate from Q5, but C2 as a chunk cannot execute/complete while they remain (see `work-p6-c2-disposition-final-table-s24.md` §2). They do not change the Q5 disposition. | supervisor / decision-record owner | **BLOCKED pending assignment** |
| **Doc note** | C2 final-table review (`review-p6-c2-disposition-final-table-s24.md`) is **CHANGES_REQUESTED** | Its defect is confined to §5 carried mention-count rows (GEMINI/memdio-issues scope and GEMINI +1 drift), not the Q5 row; do not cite its §5 counts as fresh. | table owner | **Open (non-Q5)** |

### What would close Q5

1. User records the Q5 ruling (B or A) in an authorized decision record (or a
   supervisor-run voting/decision process), explicitly fixing the banner
   placement/wording if B (recommended: approved fix §3.1 heading-to-table
   insertion).
2. If B: authorized C2 executor applies the pure 5-line addition once B5/B6 and
   any required scope questions are addressed; post-edit diff/gate checks in §4.1
   are recorded; README then has the banner and unchanged numbers/footnote.
3. If A: separately authorized benchmark task produces the §2.3 evidence; scope
   expansion for L28 / write-back is granted; then C2 (or reassigned owner)
   rewrites L18–26 and the footnote consistently.
4. Until then, Q5 stays **BLOCKED** and the README perf table stays unchanged.

## 6. Sources read (read-only)

- `plans/phase6-c2-q5-perf-table-options-s24.md`,
  `plans/review-phase6-c2-q5-perf-table-options-s24.md`
- `plans/phase6-c2-q5-perf-table-options-fix-s24.md`,
  `plans/review-p6-c2-q5-perf-table-fix-s24.md`
- `plans/phase6-c2-disposition-analysis-fix3-s24.md` (§4, §6.1, §6.2),
  `plans/work-p6-c2-disposition-final-table-s24.md`,
  `plans/review-p6-c2-disposition-final-table-s24.md`,
  `plans/phase6-c2-rulings-brief.md`, `plans/phase6-user-gated-items.md`
- `plans/phase6-execution-plan.md` L150–160, L195–203; `decisions.md` (D-007,
  USER RULINGS); `status.md:907`
- `README.md` L18–28; live provenance scan of all 153 `phase4-results/` files;
  raw gate files (`bench_gate.md:25`) and
  `phase4-results/a37/results/long/postfix-parity-summary.md:31`; C14 JSON;
  `profiling/profile_memdio.py:100`, `profiling/README.md:38–47`;
  `python3 scripts/check_relative_links.py` (08:36Z baseline).

*Read-only; only this file written. No README/source/evidence/plan edits, no
git mutations, no benchmarks.*

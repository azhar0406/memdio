# Phase 4 claims remediation plan (planning only)

**Snapshot:** `HEAD = ad91c42` (branch `phase4-repeats`) + working tree, 2026-12-12.
**Sources:** `plans/phase4-claims-audit.md` (208 lines, tracked, clean in worktree) and
`decisions.md` §D-007 (problem statement at `:51`, USER ratification at `:60`).
**Method:** every cited `file:line` was re-read in the current tree and cross-checked against
`git show ad91c42:<file>`; `git diff ad91c42 -- README.md integrations/README.md
docs/history/memdio-complete-plan.md plans/phase6-ops-docs.md decisions.md` is empty, so the
wordings below are exactly the committed `ad91c42` state. `status.md` is worktree-modified but
line 542 is intact. All four remediated docs were last touched by `ad91c42` itself
(`git log -1 ad91c42 -- <file>`).
**Constraint honored:** this plan is the only file written; no audited document was edited.

## Governing decision — D-007 (USER-RATIFIED)

`decisions.md:60`: *"D-007 — CLOSED by USER: RATIFIED. E3 = B is the E6 gate contract: the
`semantic speedup >= 1.3x` check stays deferred out of Phase 0; E6 is judged by the two-level
rule (raw harness contract preserved; acceptance only on exit 1 with a written report, all
correctness checks true, `semantic.python.proxy == false`, and failures limited to the two
deferred Rust-semantic items)."*

Consequences for remediation:
1. The semantic ≥1.3× claim is **withdrawn** (scope B). No document may assert it as measured.
2. **Raw harness contract preserved** → the frozen Phase 0 gate files (JSON *and* `.md`
   reports) keep their original wording, including `required semantic speedup: 1.3x` and
   `semantic speedup >= 1.3x: data missing`. They are evidence, not live claims. The
   withdrawal is documented in `decisions.md`, the claims audit, and the Phase 4 aggregates
   (`scope.semantic_claim_status: WITHDRAWN_SCOPE_B`).
3. Single-run timing values are acceptable only as **descriptive** measurements with an
   explicit disclaimer, or as **labelled design goals/targets**, or with full
   median+IQR+n+host+wheel-hash provenance. The descriptive-timing disclaimer for the Phase 0
   gate reports lives at `docs/releases/phase0/provenance.md:52` (*"Timing fields in the four
   reports are descriptive single-run values; they do not establish run-to-run variance and
   are not a speedup claim. Replication requires >= 5 alternating repeats with median/IQR…"*).
   Note: the audit (`:123`) attributes this sentence to the gate reports themselves; it is
   actually in `provenance.md` — see discrepancy D4.

**Status legend:** `FIXED` = required wording already present in `ad91c42` (verified).
`OPEN` = remediation still required. `NO-ACTION` = compliant as-is / frozen evidence /
decision record; no edit permitted or needed. `FIXED+OPEN` = labeling remediated in
`ad91c42`, a residual obligation remains (owner phase cited).

## Row-by-row plan (one row per claim row flagged in the audit)

Line numbers are given as *audit citation → current line at ad91c42* where they drifted.

| Row id | Claim | File:line (audit → current) | Current wording (verbatim, verified at ad91c42) | Required wording | Why | Owner phase | Status @ ad91c42 |
|---|---|---|---|---|---|---|---|
| R01 | Sound tagging latency | `integrations/README.md:78` → `:78` | `- Sound tagging: under 60 ms per event (target)` under header `:76` `**Target latencies (design goals - not yet measured):**` | None — already labelled unmeasured target | Audit demanded provenance or removal; relabelled as design goal, so no measurement is asserted (D-007 rule 3) | — (closed) | **FIXED** |
| R02 | Store request latency | `integrations/README.md:79` → `:79` | `- Memdio store request: under 800 ms end-to-end (target)` | None — already labelled target | Same as R01 | — (closed) | **FIXED** |
| R03 | Retrieval latency | `integrations/README.md:80` → `:80` | `- Memdio retrieval: under 100 ms for direct lookups (target)` | None — already labelled target | Same as R01 | — (closed) | **FIXED** |
| R04 | Sub-100ms retrieval goal | `docs/history/memdio-complete-plan.md:23` → `:23` | `- **Sub-100ms retrieval** for millions of chunks (design goal, not measured)` | None. Sibling lines `:22` `(planned target)` and `:24` `(design goal, not measured)` also fixed within the audit's "21-24" range | Design goal explicitly marked; historical doc carries banner `:1` `> Historical planning doc — see README.md for current state.` | — (closed) | **FIXED** |
| R05 | FastAPI MCP checklist (STALE) | `docs/history/memdio-complete-plan.md:8` → cited text **absent** | Current `:8` = `3. [System Architecture](#3-system-architecture)` (TOC). `- [ ] FastAPI MCP server` does not exist anywhere in the file at ad91c42; only `:87` `- FastAPI: High-performance async API` (tech-stack prose) | No doc edit. Refresh the audit citation (row is unverifiable as written) | Historical checklist item already gone; doc is banner-marked historical. Audit cites a line that no longer holds the claim | Phase 6 (audit refresh) | **NO-ACTION** (citation stale) |
| R06 | single_chunk target | `…complete-plan.md:1052` → `:1053` | `  single_chunk: < 1ms (target)` inside block headed `:1051` `# Performance Targets (Design Goals - Not Yet Measured)` | None | Target label + block header remove any measurement reading | — (closed) | **FIXED** |
| R07 | batch_1000 target | `:1053` → `:1054` | `  batch_1000: < 100ms (target)` | None | Same as R06 | — (closed) | **FIXED** |
| R08 | cache_hit target | `:1057` → `:1058` | `  cache_hit: < 1ms (target)` | None | Same as R06 | — (closed) | **FIXED** |
| R09 | index_lookup target | `:1058` → `:1059` | `  index_lookup: < 10ms (target)` | None | Same as R06 | — (closed) | **FIXED** |
| R10 | full_decode target | `:1059` → `:1060` | `  full_decode: < 50ms (target)` | None | Same as R06 | — (closed) | **FIXED** |
| R11 | p99_latency target | `:1060` → `:1061` | `  p99_latency: < 100ms (target)` | None | Same as R06 | — (closed) | **FIXED** |
| R12 | availability target | `:1068` → `:1069` | `  availability: 99.99% (target)` | None | Same as R06 | — (closed) | **FIXED** |
| R13 | data_durability target (hit-list `:1069`) | `:1069` → `:1070` | `  data_durability: 99.999999% (target)` | None | Same as R06; covered by the fix record's "1050-1070" range | — (closed) | **FIXED** |
| R14 | error_recovery target (hit-list `:1070`) | `:1070` → `:1071` | `  error_recovery: 99.99% with 15% corruption` — **no inline `(target)`**, unlike every sibling | Append ` (target)` → `  error_recovery: 99.99% with 15% corruption (target)` | Block header (`:1051`) already qualifies it, so it is not an asserted measurement; but the fix record claims 1050-1070 marked and this line (now 1071) was missed. Consistency fix only | Phase 6 (historical-doc hygiene, minor) | **OPEN** (minor) |
| R15 | E3=B decision reference | `decisions.md:51` → `:51` | `E3 was recorded as option B (the \`semantic speedup >= 1.3x\` check deferred out of Phase 0)…` | None — keep verbatim | Decision record, not a performance claim; audit verdict "OK (decision record)". Ratification at `:60` supersedes the "must be confirmed" clause | — (frozen record) | **NO-ACTION** |
| R16 | Withdrawal statement | `status.md:542` → `:542` | `…\`semantic_1.3x\` remains WITHDRAWN_SCOPE_B (D-007). Alternation \`order.realised=null / not_controlled=true\` (documented limitation).` | None — keep | Already states the withdrawal correctly (audit verdict OK). Line intact despite worktree edits to status.md | — | **NO-ACTION** |
| R17 | Gate semantic requirement | `docs/releases/phase0/postfix-gate-mac-short.md:8` → `:8` | `- required semantic speedup: 1.3x` | **None on the frozen file.** Withdrawal context stays in `decisions.md:60`, the claims audit, and Phase 4 aggregates | D-007 two-level rule preserves the raw harness contract; gate `.md` is frozen evidence. The audit's "Completed Fixes" claim that `(WITHDRAWN per D-007, scope B)` was added here is **false at ad91c42** (annotation reverted pre-commit; see D1) | Phase 6 (correct the audit record, not the gate) | **NO-ACTION** on file; audit record **OPEN** |
| R18 | Gate semantic data-missing | `postfix-gate-mac-short.md:14` → `:14` | `- semantic speedup >= 1.3x: data missing` | None on the frozen file | Truthful failure report; same frozen-evidence rule as R17; same false "fixed" claim in the audit progress section | Phase 6 (audit record) | **NO-ACTION** on file; audit record **OPEN** |
| R19 | Gate codec single-run timing | `postfix-gate-mac-short.md:20` → `:20` | `\| codec mean round-trip (ms) \| 3.282 \| 3.228 \| 1.017x \|` | None | Descriptive Phase 0 single-run value; disclaimer at `docs/releases/phase0/provenance.md:52`; superseded for claims by Phase 4 repeats (median+IQR, n=5). Audit verdict OK | — | **NO-ACTION** |
| R20 | Gate codec single-run timing (a37 long) | `postfix-gate-a37-long.md:20` → `:20` | `\| codec mean round-trip (ms) \| 11.784 \| 9.931 \| 1.187x \|` | None | Same as R19 (n=200 ops, host+SHA present in report; descriptive only) | — | **NO-ACTION** |
| R21 | Gate semantic lines (mac-long) | `postfix-gate-mac-long.md:8,14` (audit progress section) | `:8` `- required semantic speedup: 1.3x`; `:14` `- semantic speedup >= 1.3x: data missing` | None on the frozen file | Listed as "fixed" in the audit progress table; **no WITHDRAWN annotation exists at ad91c42** (grep count 0). Reverted with the other gate edits (D1) | Phase 6 (audit record) | **NO-ACTION** on file; audit record **OPEN** |
| R22 | Gate semantic lines (a37-short) | `postfix-gate-a37-short.md:8,14` | Same frozen wording as R21 | None on the frozen file | Same as R21 | Phase 6 (audit record) | **NO-ACTION** on file; audit record **OPEN** |
| R23 | Gate semantic lines (a37-long) | `postfix-gate-a37-long.md:8,14` | Same frozen wording as R21 | None on the frozen file | Same as R21 | Phase 6 (audit record) | **NO-ACTION** on file; audit record **OPEN** |
| R24 | README store timing | `README.md:22` → `:22` | `\| Store memory \| 67ms¹ \|` with footnote `:28` `¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. For verified timing results with median+n statistics, see Phase 4 results (\`phase4-results/mac/results/\`).` | Labeling done. Phase 6 residual: replace `67ms¹` with a verified Phase-4-style statistic (median+IQR+n+host+wheel-hash citation) **or** remove the row **or** keep the explicit unverified mark | Single-run number with no provenance; footnote satisfies the "explicitly marked unverified" branch of the Phase 6 exit criterion, but the number itself is still unsourced | Phase 6 (find source or remove) | **FIXED** (label) + **OPEN** (provenance) |
| R25 | README retrieve timing | `README.md:23` → `:23` | `\| Retrieve memory \| 15ms¹ \|` (same footnote) | Same options as R24 | Same as R24 | Phase 6 | **FIXED** (label) + **OPEN** (provenance) |
| R26 | README FTS5 timing | `README.md:24` → `:24` | `\| Word search (FTS5) \| <1ms¹ \|` (same footnote) | Same options as R24 | Same as R24 | Phase 6 | **FIXED** (label) + **OPEN** (provenance) |
| R27 | README semantic timing | `README.md:25` → `:25` | `\| Semantic search \| 150ms¹ \|` (same footnote) | Same options as R24. Must never be presented as the withdrawn semantic ≥1.3× claim (D-007) | Same as R24; extra care: semantic wording adjacent to a withdrawn claim | Phase 6 | **FIXED** (label) + **OPEN** (provenance) |
| R28 | README cold-start timing | `README.md:26` → `:26` | `\| MCP server cold start \| 127ms¹ \|` (same footnote) | Same options as R24 | Same as R24 | Phase 6 | **FIXED** (label) + **OPEN** (provenance) |
| R29 | Ops-doc reference to README numbers | `plans/phase6-ops-docs.md:123` → `:123` | `3. **README performance table marked NEEDS-SOURCE.** \`README.md\` L18–26: 67 ms store / 15 ms retrieve / <1 ms FTS5 / 150 ms semantic / 127 ms cold start — provenance not found in repo, marked with footnote referencing \`phase4-results/mac/results/\`… Phase 6 can either find source data or remove. Exit criterion: every shipped timing number cites a Phase-4-style report, or is explicitly marked unverified/removed.` | None now — tracking item already updated to reflect the footnote. Execute the find-source-or-remove decision in Phase 6 and close the item | It is a work item, not a claim; current text matches the ad91c42 README state | Phase 6 | **FIXED** (text) + **OPEN** (execution) |

## Explicit status against commit ad91c42

**Already fixed in ad91c42 (verified by `git show` / clean diff; no further labeling edit needed):**
- R01–R03 — `integrations/README.md:76–80`: header `**Target latencies (design goals - not yet measured):**` + `(target)` on each bullet.
- R04 — `docs/history/memdio-complete-plan.md:22–24`: `(planned target)` / `(design goal, not measured)`.
- R06–R13 — `…complete-plan.md:1051–1070`: YAML block header `# Performance Targets (Design Goals - Not Yet Measured)` + `(target)` on every listed line (note line drift: audit 1052/1053/1057–1060/1068 → current 1053/1054/1058–1061/1069; hit-list 1069 → 1070).
- R24–R28 (labeling half) — `README.md:22–26` carry `¹` and `:28` carries the single-run / provenance-not-found / Phase-4-pointer footnote (audit recommendation 1 implemented).
- R29 (text half) — `plans/phase6-ops-docs.md:123` rewritten to NEEDS-SOURCE with the footnote reference and the Phase 6 exit criterion.

**NOT fixed in ad91c42 (open work):**
- R14 — `…complete-plan.md:1071` `error_recovery` lacks the inline `(target)` its siblings have (block header still qualifies it; minor consistency edit, Phase 6).
- R24–R28 (provenance half) — the five README numbers remain unsourced single-run values; Phase 6 must find source data or remove them (or consciously keep the explicit unverified mark). Tracked by R29.
- R05 — audit citation itself is stale (cited checklist text absent); audit refresh needed, no doc edit.
- Audit-record corrections D1–D5 below (the audit's own progress/summary sections misstate the committed state).

**No action permitted/needed (frozen evidence or compliant records):** R15, R16, R17–R23 on the
files themselves. The gate `.md` reports must **not** be re-annotated: D-007 preserves the raw
harness contract and `status.md` (Session 7) records that the worker annotations were reverted
before commit so gate evidence stays untouched.

## Audit-record discrepancies (correct in Phase 6; do not edit now)

| Id | Discrepancy in `plans/phase4-claims-audit.md` | Verified fact at ad91c42 | Required correction |
|---|---|---|---|
| D1 | "Completed Fixes" table (`:170–178`) claims `(WITHDRAWN per D-007, scope B)` added to lines 8/14 of all four `postfix-gate-*.md`; `.cao-tasks/20261212-phase4/fix-record.md` records the same 8 edits | `grep -c "WITHDRAWN per D-007"` = **0** in all four files, both at `ad91c42` and in the worktree. Edits were reverted pre-commit (status.md Session 7: gate evidence stays untouched; D-007 annotation lives in the claims audit instead) | Mark the 8 gate edits as **REVERTED / NOT IN COMMIT**; state that withdrawal context lives in `decisions.md:60`, the audit, and the Phase 4 aggregates. Keep the gate files frozen |
| D2 | "Still Open (NEEDS CONTEXT) — 15 rows" table (`:180–194`) lists integrations:78–80 and README:22–26 as open | Those rows are remediated in the same commit (targets / footnote). The table also lists only **9** rows under a "15" heading | Reduce the still-open table to the true residuals (README provenance execution, error_recovery inline mark, audit refresh) and fix the count |
| D3 | Executive summary counts (80 = 58 OK + 15 NEEDS CONTEXT + 2 STALE + 5 CONTRADICTS) do not reconcile with the itemized tables (detailed table itemizes 11 NEEDS CONTEXT + 1 STALE + 2 CONTRADICTS-labelled-OK; README example adds 5 NEEDS CONTEXT; ops-doc adds 1; the 2nd STALE row is never itemized) | Arithmetic gap; one STALE row unitemized | Re-run the inventory grep set (audit `:96–113`) and republish counts with every flagged row itemized |
| D4 | Exit-criterion check (`:123`) attributes the "do not establish run-to-run variance… not a speedup claim" disclaimer to the gate reports | The sentence is at `docs/releases/phase0/provenance.md:52`; the gate `.md` files contain no such disclaimer (grep verified) | Cite `provenance.md:52` as the disclaimer location |
| D5 | Detailed-table verdicts "CONTRADICTS D-007" for `decisions.md:51` and `status.md:542` while the same rows' verdict cells say OK | Both rows are compliant (decision record / withdrawal statement); the type label is misleading | Relabel type as "decision reference" / "withdrawal statement" with verdict OK, so the CONTRADICTS count reflects reality (0 active contradictions) |

## Phase 6 residual work plan (ordered)

1. **Audit refresh (D1–D5, R05):** correct the progress section, still-open table, counts,
   disclaimer citation and type labels; refresh the stale `history:8` citation. Owner: Phase 6
   audit maintainer. No frozen gate file is touched.
2. **README provenance decision (R24–R28, execute R29):** attempt to locate the original
   development-run source data for 67/15/<1/150/127 ms. If found, replace each value with a
   Phase-4-style verified statistic citing median+IQR+n+host+wheel-hash; if not found, remove
   the rows or retain the explicit unverified footnote. Exit criterion (verbatim from
   `phase6-ops-docs.md:123`): *"every shipped timing number cites a Phase-4-style report, or is
   explicitly marked unverified/removed."*
3. **Historical-doc hygiene (R14):** append `(target)` to `error_recovery` at
   `…complete-plan.md:1071` for sibling consistency (optional, low priority; block header
   already qualifies it).
4. **Re-audit:** re-run the audit grep set and confirm 0 active D-007 contradictions, 0
   unlabelled single-run conclusions, and that every still-open row has an owner and an exit
   condition. Cross-check against `plans/phase4-exit-audit.md` residuals O5/O6/O7 (aggregate
   labeling) which are outside this claims-audit row set but share the Phase 6 owner.

## Verification commands (reproducible)

```sh
git show ad91c42:docs/releases/phase0/postfix-gate-mac-short.md | grep -c "WITHDRAWN per D-007"   # 0
grep -c "WITHDRAWN per D-007" docs/releases/phase0/postfix-gate-*.md                              # 0 each
sed -n '76,80p' integrations/README.md            # target header + (target) bullets
sed -n '22,28p' README.md                         # ¹ rows + footnote
sed -n '22,24p;1051,1071p' docs/history/memdio-complete-plan.md   # design-goal marks; error_recovery unmarked
sed -n '123p' plans/phase6-ops-docs.md            # NEEDS-SOURCE tracking item
sed -n '51p;60p' decisions.md                     # D-007 problem statement + ratification
sed -n '52p' docs/releases/phase0/provenance.md   # descriptive-timing disclaimer
git diff ad91c42 -- README.md integrations/README.md docs/history/memdio-complete-plan.md plans/phase6-ops-docs.md decisions.md   # empty
```

*Planning only: no audited document was edited, no benchmark run, no commit made.*

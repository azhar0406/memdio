# P6 C2 Q5 Performance-Table Live Check (s24)

**Purpose:** read-only verification of the performance-table claims and reference counts in the
Q5 options/checklist and the vote-prep count refresh. This note compares live files with
`plans/phase6-c2-q5-perf-table-options-fix-s24.md` (approved checklist),
`plans/work-p6-c2-q5-final-note-s24.md` (Q5 disposition),
`plans/review-p6-c2-q5-perf-table-fix-s24.md` (APPROVED review), and
`plans/work-p6-c2-vote-prep-counts-refresh-s24.md`. No benchmark, link checker, test, or write to
source/evidence was performed.

**Live capture:** HEAD `348427a`; README remains 353 lines, 13,663 bytes, SHA-256
`0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`. Prior HEAD values in the
review/refresh are historical, not current.

## Verified live facts

### README table, scope and decision

- `README.md:18–28` still has the five values exactly as recorded: Store `67ms¹`, Retrieve
  `15ms¹`, FTS5 `<1ms¹`, Semantic `150ms¹`, and MCP cold start `127ms¹`; the L28 footnote still
  describes single-run development measurements and says host/n/date provenance was not found.
  No UNVERIFIED banner is present.
- `plans/phase6-execution-plan.md:155–158` still limits C2's README edit to L18–26;
  `:201` still makes the performance-source decision user-gated. `decisions.md` has no Q5 ruling.
  Therefore the approved checklist remains a recommendation, not authority to edit or choose.
- The Q5 fix's insertion prescription at `plans/phase6-c2-q5-perf-table-options-fix-s24.md:221–264`
  is consistent with the approved review's `:13–15`: if B is later authorized, insert before the
  table, between original L19 and L20. The after-table/L27 placement is outside the current window.

### Performance sources and technical references

- The four representative raw gate citations in the fix (§1.1, `:59`) and final note (`:65`)
  resolve to live Phase 4 records: `20.015 ms` at
  `phase4-results/a37/results/short/raw-a37-short-r02-a1/bench_gate.md:25`, `3.215 ms` at
  `phase4-results/mac2/results/long/raw-mac-long-r01-a1/bench_gate.md:25`, and `3.243 ms` at
  `phase4-results/mac/results/long/raw-mac-long-r01-a1/bench_gate.md:25`. The first is an a37
  **short** record; all three label the value standalone `memdio_rs` (MEM3), informational, not a
  storage/semantic speedup. The `3.243` literal also appears as a codec mean in another raw gate
  (`mac2` short r05 `bench_gate.md:20`); cite the intended path/metric, not the number alone.
- The cited semantic median is live: `phase4-results/a37/results/long/postfix-parity-summary.md:31`
  reports `67.7275 ms`, IQR `[56.7253, 72.0229]`, `n=5`, for **a37 long semantic-python**. Its
  specific aggregate JSON is at `phase4-results/a37/results/long/postfix-parity-a37.json:151`.
  This remains a different workload from the README rows and is not their provenance.
- `profiling/run_memdio.py` is absent; `profiling/profile_memdio.py` is present. The precise
  signature is at `profiling/profile_memdio.py:100`:
  `def percentiles(samples: list[float], qs=(50, 95, 99)) -> dict[str, float]:`. In
  `profiling/README.md:38–47`, fastembed/sqlite_vector absence means `semantic_scan` is a NumPy proxy,
  not real `semantic_search`; the stale/misaligned extension causes Python fallback timings. The
  harness does not provide an MCP cold-start measurement. These technical qualifications in the
  Q5 fix/final note remain supported.
- `decisions.md:50,60` continues to defer the `semantic speedup >= 1.3x` gate (D-007). This does
  not ban a supported latency claim; the options correctly distinguish latency from speedup.
- `phase5-results/c14-phase4-schema-fixture.json` still records four accuracy/reaggregation
  fixtures and `overall: PASS`; this is historical schema/reaggregation evidence, not fresh
  execution or performance evidence.
- A live literal scan across `phase4-results/` found **153 files** and zero instances of the exact
  README lexemes (`67ms`, `15ms`, `<1ms`, `150ms`, `127ms`). The operation-name scan
  (`store memory|retrieve memory|fts5|mcp server|mcp.*cold|cold start`) returned zero hits there.
  This supports the appropriately qualified claim “no qualifying source identified in the
  inspected Phase 4 tree,” not an assertion about external/uninspected data.

## Exact drift and stale-reference findings

| Reference | Prior claim / lines | Live check | Drift / disposition |
|---|---|---|---|
| `plans/work-p6-c2-vote-prep-counts-refresh-s24.md:192,197–203` | Literal scan: **185 lines / 32 files**, all inside two tracked source-snapshot copies; excluding snapshot dirs gives 0. | Re-ran the same `git grep -I -n -E '67ms\|15ms\|<1ms\|150ms\|127ms' -- ':!plans' ':!status.md' ':!README.md' ':!decisions.md'`; output remains 185 lines / 32 files, all under `phase5-results/`. | No numerical drift at this check. It is a point-in-time tracked-tree count, not 185 performance artifacts. Refresh warns the count will change with tracking/concurrent commits. |
| `plans/work-p6-c2-vote-prep-counts-refresh-s24.md:193,221` | Snapshot-excluded literal count 0; “0/5” with no qualifying Phase 4 provenance. | Excluding `phase4-results`, both named snapshots, and the other excluded files in the same command gives 0; live Phase 4 exact-literal scan gives 0. | Supported at this capture. Preserve the distinction between broad tracked snapshot copies and direct Phase 4 provenance. |
| `plans/work-p6-c2-vote-prep-counts-refresh-s24.md:194–195,220` | Operation-name scan 0; Phase 4 file count 153/153. | The current operation-name scan returned no matches; recursive file count remains 153. | No drift found. The scan is text matching, not proof that no external benchmark exists. |
| `plans/work-p6-c2-vote-prep-counts-refresh-s24.md:190–191` | README five-row table and L28 footnote unchanged. | README `:18–28` exact values/footnote remain, file size/hash unchanged from recorded values. | No drift found. Still no banner or user Q5 ruling. |
| `plans/work-p6-c2-vote-prep-counts-refresh-s24.md:202` | “D-007 still forbids the 1.3× speedup claim.” | `decisions.md:50,60` and Q5 fix `:62,190–193` say this specific gate is deferred; supported semantic latency is not itself prohibited. | Wording is **overbroad** if “forbids” is taken to prohibit any 1.3× reporting in all contexts. Use the narrower formulation: do not reintroduce the deferred Phase 0 gate or present an unsupported result as satisfying it; D-007 does not ban supported latency reporting. |
| `plans/work-p6-c2-q5-final-note-s24.md:67` / `plans/phase6-c2-q5-perf-table-options-fix-s24.md:61` | Function cited as `percentiles(qs=(50, 95, 99))` at line 100. | Live definition is `percentiles(samples, qs=(50, 95, 99))` at `profiling/profile_memdio.py:100`. | Citation is to the right line/function; when quoting the signature include the `samples` parameter. Not a substantive mismatch. |
| `plans/work-p6-c2-q5-final-note-s24.md:67` and Q5 fix `:61` | `.venv` `.so` described as “stale/Mach-O” and unable to load. | `profiling/README.md:45–47` supports the stale, mis-aligned Mach-O extension and Python fallback. | Supported as a documented profiling limitation; not re-tested in this check. Avoid claiming a fresh runtime diagnosis. |
| `plans/work-p6-c2-q5-final-note-s24.md:70` / approved review `:33–34` | Link-checker counts at earlier captures (2,063/890/531/359, exit 2; historical baseline 911/172). | Not re-run in this task. Current HEAD has moved from `4563094` to `348427a`; counts were explicitly time-sensitive. | Treat all those numbers as historical captures, not current link-gate values. No link-count claim is refreshed here. |
| Approved review `plans/review-p6-c2-q5-perf-table-fix-s24.md:33–34` | HEAD `64fae9b`; 911-file baseline vs 919 at review. | Current HEAD is `348427a`; no link checker was run. | Historical capture is not itself wrong; do not use its HEAD or scan count as current. |
| Vote-prep refresh `:10–19,223–229` | At 09:58Z/HEAD `4563094`, tracked reference counts increased sharply due to commits; option facts stable then. | HEAD now `348427a`; README/Q5 facts still match. We did not repeat all Q1/Q2 tracked-reference counts. | Count totals 1588/1008 and the refresh's tracked/untracked counts are capture-specific; do not present them as current without rerunning. No Q5 content drift was found. |

## Claims not contradicted, but not re-executed here

- The approved review's Option A requirements (`phase6-c2-q5-perf-table-options-fix-s24.md:127–177`)
  remain the accepted plan: separate authorized owner/host, five real workloads, at least five
  independent repeats each, median+IQR, raw samples and complete run provenance, immutable new
  versioned artifacts outside frozen `phase4-results/`, and a traceable per-row summary. This
  check ran no benchmark and does not certify any future measurement.
- The approved review (`review-p6-c2-q5-perf-table-fix-s24.md:17–22`) attests to the plan's
  Option A corrections and README untouched at review time. Current review status is still
  **APPROVED**; it approves the checklist, not Option B as a user ruling or a README change.
- The vote-prep refresh's wider tracked-reference totals and active edit-set counts were not
  recounted here. Only the Q5-specific live literal/operation scans, current README references,
  and supporting perf-table citations were checked.

**Read-only close:** no README, plans, Phase 4 artifacts, decision records, or source files were
changed. No benchmark, link checker, or test was run. The listed drift is limited to stale
point-in-time HEAD/link-count/tracked-reference claims and the overbroad D-007 wording noted above.

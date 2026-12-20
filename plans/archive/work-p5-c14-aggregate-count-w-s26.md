# P5-C14-AGGREGATE-COUNT-W-S26 — aggregate JSON documents in `phase4-results/`

**Task:** count the aggregate JSON documents under `phase4-results/` and list their paths.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T16:02:50Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Aggregate JSON documents in `phase4-results/`** | **10** |
| — host-level aggregates (`postfix-parity-<host>.json`) | **6** |
| — cross-host aggregates (`postfix-parity-crosshost.json`) | **4** |
| Total size of the 10 aggregates | **64,978 B** (57,921 + 7,057) |
| All JSON documents in `phase4-results/` (for context) | **84** / **311,669 B** |
| Non-aggregate JSON docs | 74 (35 round-timing + 35 `bench_gate` + 4 host sentinels) |
| Git state of all 10 aggregates | tracked, clean; `git status --porcelain -- phase4-results` = **0** lines |

**Definition used:** a JSON document is *aggregate* when it is a `postfix-parity-v1` summary or a
`postfix-parity-crosshost-v1` composition — i.e. a document whose own contents are computed **from
other evidence files** rather than from a single measurement run. Each host aggregate carries
`artifacts[]` listing the exact 5 per-round timing files it summarises, and
`workloads.<workload>.round_files[5]` naming "exact filenames aggregated" (schema:
`plans/phase4-repeat-protocol.md:569,586`); the cross-host documents carry `cells: {a37, mac}` computed
from two host aggregates. `plans/phase4-bench-parity.md:116` calls the host files "aggregated
median+IQR + parity ledger".

## 2. The 10 aggregate paths (sizes + SHA-256)

| # | Path | Bytes | SHA-256 | Schema | Kind |
|---:|---|---:|---|---|---|
| 1 | `phase4-results/a37/results/long/postfix-parity-a37.json` | 9,713 | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | `postfix-parity-v1` | host `a37`, workload `long` |
| 2 | `phase4-results/a37/results/short/postfix-parity-a37.json` | 9,735 | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | `postfix-parity-v1` | host `a37`, workload `short` |
| 3 | `phase4-results/mac/results/long/postfix-parity-mac.json` | 9,593 | `110db8754f69b4e5110ea783d80755f1a0c02dff33aaaa09cff39688bd9cdf66` | `postfix-parity-v1` | host `mac`, workload `long` |
| 4 | `phase4-results/mac/results/short/postfix-parity-mac.json` | 9,630 | `3cdbbfa5725666982cdfb4a05e926af7d4dfb3c7979281f70391f60e3cc4e757` | `postfix-parity-v1` | host `mac`, workload `short` |
| 5 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9,622 | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | `postfix-parity-v1` | host `mac` (mac2 tree), workload `long` |
| 6 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9,628 | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | `postfix-parity-v1` | host `mac` (mac2 tree), workload `short` |
| 7 | `phase4-results/composed/long/postfix-parity-crosshost.json` | 1,426 | `defacc47df87482cace58397dcceca5db9f5a35905530cf32b0b3601f7d45d2f` | `postfix-parity-crosshost-v1` | cross-host, `long` (gen 1) |
| 8 | `phase4-results/composed/short/postfix-parity-crosshost.json` | 1,432 | `0de9f77b55d6b8820d0203f716332194caee1e13d3ebe58604cb83fcd1c2dcda` | `postfix-parity-crosshost-v1` | cross-host, `short` (gen 1) |
| 9 | `phase4-results/composed2/results/long/postfix-parity-crosshost.json` | 2,101 | `7ddf93c5881b2eba59a661b8c8457c242be9b39d82714da6471c6d5fc37b5be2` | `postfix-parity-crosshost-v1` | cross-host, `long` (gen 2) |
| 10 | `phase4-results/composed2/results/short/postfix-parity-crosshost.json` | 2,098 | `08df7faacfcd63ad47294a262c66b8b0ab96bfa058b64b35fd7dded0e5f661f9` | `postfix-parity-crosshost-v1` | cross-host, `short` (gen 2) |

Subtotals: host aggregates **6 files / 57,921 B**; cross-host aggregates **4 files / 7,057 B**.
All ten mtimes are `2026-12-16 12:27:45.39Z` and all are tracked by Git with clean status.

## 3. Evidence that these ten really are aggregates

| Aggregate | Aggregation evidence observed in the file |
|---|---|
| Each of the 6 host files | `schema: postfix-parity-v1`; `artifacts[]` has **5** entries, each a `postfix-timing-<host>-<wl>-rNN.json` with its own `sha256`; `workloads.<wl>.round_files` has **5** names; `workloads.<wl>.rounds_requested` / `rounds_valid` present; `status: COMPLETE` in all six |
| Each of the 4 cross-host files | `schema: postfix-parity-crosshost-v1`; `cells: {a37, mac}` — two computed host cells; per-cell `derived`, `median_speedup`, `parity_verdict`, `per_round_speedups`, `rounds_requested`, `rounds_valid`, `stability_status`; top-level `cross_host.judgement` states the aggregate's status |

Schema authority: `plans/phase4-repeat-protocol.md:586` defines
`artifacts[]` as "every file this summary aggregates, with bytes+sha256", and `:569` defines
`workloads.*.round_files` as "exact filenames aggregated; enables recomputation".
`plans/phase4-bench-parity.md:116` labels `postfix-parity-{mac,a37}.json` "aggregated median+IQR +
parity ledger (new, required)".

## 4. Full JSON census of `phase4-results/` (so any other definition is re-derivable)

| Category | Files | Bytes | What it is |
|---|---:|---:|---|
| **Aggregates (host + cross-host)** | **10** | **64,978** | §2 |
| Round-timing docs `postfix-timing-<host>-<workload>-rNN.json` | 35 | 158,661 | one raw measurement per round (5 rounds × 7 trees: a37 long/short, mac long/short, mac archive short, mac2 long/short) |
| Per-run gate docs `bench_gate.json` | 35 | 87,296 | one gate record inside each `raw-<host>-<wl>-rNN-a1/` directory |
| Host sentinels `.bench-host-ok.json` | 4 | 734 | host-reachability markers (`a37` 194 B, `mac` 180 B, `mac/archive-pre-rerun-20261212` 180 B, `mac2` 180 B) |
| **Total** | **84** | **311,669** | |

The timing-doc split is 5 per tree (7 trees = 35), and the `bench_gate` split is likewise 5 per tree
(35), which is why 35 + 35 appears twice with different byte totals. The archived tree
`phase4-results/mac/archive-pre-rerun-20261212/` contributes 5 timing + 5 gate + 1 sentinel but **no**
aggregate.

## 5. Counting cautions (alternative definitions differ — read before quoting a number)

1. **84 vs 80.** A Python `glob('phase4-results/**/*.json')` returns **80** because glob skips dotfiles;
   `find phase4-results -name '*.json'` returns the true **84** (the four `.bench-host-ok.json`
   sentinels). Aggregates are unaffected (10 either way), but any "all JSON" figure must say 84.
2. **6 host aggregates vs 4 in the spec.** `plans/phase4-orchestration-spec.md:392` says "the four
   aggregate files are `mac/short`, `mac/long`, `a37/short`, `a37/long`". That is the **two-host view**;
   the live tree also holds a `mac2/` re-run tree keyed to the same `host_alias: mac`, adding a fifth and
   sixth host aggregate (items 5–6). Quote **6** for live host aggregates; 4 is historical.
3. **2 cross-host docs vs 4.** There are two generations side by side — `composed/` (gen 1) and
   `composed2/results/` (gen 2) — each with `long` and `short`, hence **4**, not 2. They are not
   duplicates: gen 1 records `missing_hosts: ["a37"]` and `judgement: "undefined: a median is absent
   (host file missing or no valid rounds); not a claim (protocol §6.4)"`, while gen 2 records
   `missing_hosts: []` and `judgement: "not decision-grade (a37 decision_grade=False (protocol §4.1));
   descriptive only, not a claim (protocol §6.4)"`.
4. **Only `postfix-parity-*` is aggregate.** `postfix-timing-*.json`, `bench_gate.json` and
   `.bench-host-ok.json` are single-run/record documents; counting them as aggregates would inflate the
   number to 84.
5. **Recorded status, not a rerun.** All six host aggregates are `status: COMPLETE`; `decision_grade` is
   `false` for the two `a37` files and `true` for the four `mac`/`mac2` files. These are the documents'
   own recorded values as captured; nothing was recomputed here.

## 6. Corroboration

`plans/work-p5-phase4-rounds-i-s26.md:14–15` records: "**All JSON docs under `phase4-results`: 84.**
… 35 round-timing, 10 parity, 35 `bench_gate`, and 4 `.bench-host-ok` host-availability markers. Total
**311,669 bytes**", and its inventory table at `:83` lists "Parity (`-parity-*.json`) | 10 |
1,426–9,735 | per-host / crosshost parity summaries" with the same total at `:86`. That is an exact
match with this live re-measure of 84 files / 311,669 B and parity = **10** (the byte range 1,426–9,735
in that table is also the exact min/max of the ten sizes in §2). The independent recount here agrees,
so the aggregate figure is stable across sessions.

## 7. Scope and method

- Commands (all read-only): `find phase4-results -name '*.json' -type f` (+ `-printf '%s\n'`,
  `wc -l`), `ls -la phase4-results`, `stat`, `grep` over `plans/*.md`, `git ls-files
  --error-unmatch -- …`, `git status --porcelain -- phase4-results`, `git rev-parse HEAD`, plus
  in-memory classification, size/sha256 hashing and JSON key inspection (`json.load`, `sha256`)
  with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; no JSON file was written or
  modified.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the 84 JSON documents were read only (the 10 aggregates parsed read-only for their schema and
key names).

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:02:50Z; sizes/hashes are capture-time.*
# P5-PHASE4-ROUNDS-I-S26 — phase4-results round JSON docs: sizes, count, inventory

**Task:** List the `phase4-results` round JSON docs with their sizes and count them.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `find -printf`, `find | wc`, and `git status --porcelain` only.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

- **Round-timing JSON docs: 35.** These are the per-round benchmark timing results, named
  `postfix-timing-<host>-<length>-r<NN>.json` (`r01..r05` = round 1..5). Each is ~4.5 KB. Total
  **158,661 bytes** across 35 files.
- **All JSON docs under `phase4-results`: 84.** Broken down by type — 35 round-timing, 10 parity,
  35 `bench_gate`, and 4 `.bench-host-ok` host-availability markers. Total **311,669 bytes**.

`phase4-results` is unchanged by this task (`git status --porcelain -- phase4-results` empty).

## 1. Round-timing JSON docs (35) — the "round" JSON docs

### Host `a37`

| Path | Size (bytes) |
|---|---:|
| `a37/results/long/postfix-timing-a37-long-r01.json` | 4,561 |
| `a37/results/long/postfix-timing-a37-long-r02.json` | 4,562 |
| `a37/results/long/postfix-timing-a37-long-r03.json` | 4,567 |
| `a37/results/long/postfix-timing-a37-long-r04.json` | 4,564 |
| `a37/results/long/postfix-timing-a37-long-r05.json` | 4,563 |
| `a37/results/short/postfix-timing-a37-short-r01.json` | 4,564 |
| `a37/results/short/postfix-timing-a37-short-r02.json` | 4,558 |
| `a37/results/short/postfix-timing-a37-short-r03.json` | 4,565 |
| `a37/results/short/postfix-timing-a37-short-r04.json` | 4,563 |
| `a37/results/short/postfix-timing-a37-short-r05.json` | 4,559 |

### Host `mac` (current `results/`)

| Path | Size (bytes) |
|---|---:|
| `mac/results/long/postfix-timing-mac-long-r01.json` | 4,523 |
| `mac/results/long/postfix-timing-mac-long-r02.json` | 4,520 |
| `mac/results/long/postfix-timing-mac-long-r03.json` | 4,526 |
| `mac/results/long/postfix-timing-mac-long-r04.json` | 4,519 |
| `mac/results/long/postfix-timing-mac-long-r05.json` | 4,525 |
| `mac/results/short/postfix-timing-mac-short-r01.json` | 4,519 |
| `mac/results/short/postfix-timing-mac-short-r02.json` | 4,521 |
| `mac/results/short/postfix-timing-mac-short-r03.json` | 4,523 |
| `mac/results/short/postfix-timing-mac-short-r04.json` | 4,520 |
| `mac/results/short/postfix-timing-mac-short-r05.json` | 4,522 |

### Host `mac` (archived pre-rerun `archive-pre-rerun-20261212/`, short runs only — 5)

| Path | Size (bytes) |
|---|---:|
| `mac/archive-pre-rerun-20261212/postfix-timing-mac-short-r01.json` | 4,525 |
| `mac/archive-pre-rerun-20261212/postfix-timing-mac-short-r02.json` | 4,520 |
| `mac/archive-pre-rerun-20261212/postfix-timing-mac-short-r03.json` | 4,520 |
| `mac/archive-pre-rerun-20261212/postfix-timing-mac-short-r04.json` | 4,523 |
| `mac/archive-pre-rerun-20261212/postfix-timing-mac-short-r05.json` | 4,521 |

### Host `mac2` (current `results/`)

| Path | Size (bytes) |
|---|---:|
| `mac2/results/long/postfix-timing-mac-long-r01.json` | 4,524 |
| `mac2/results/long/postfix-timing-mac-long-r02.json` | 4,523 |
| `mac2/results/long/postfix-timing-mac-long-r03.json` | 4,518 |
| `mac2/results/long/postfix-timing-mac-long-r04.json` | 4,525 |
| `mac2/results/long/postfix-timing-mac-long-r05.json` | 4,520 |
| `mac2/results/short/postfix-timing-mac-short-r01.json` | 4,522 |
| `mac2/results/short/postfix-timing-mac-short-r02.json` | 4,519 |
| `mac2/results/short/postfix-timing-mac-short-r03.json` | 4,521 |
| `mac2/results/short/postfix-timing-mac-short-r04.json` | 4,516 |
| `mac2/results/short/postfix-timing-mac-short-r05.json` | 4,520 |

Round-timing total: **35 files, 158,661 bytes** (a37: 10, mac/current: 10, mac/archived: 5, mac2: 10).

## 2. Full JSON inventory (84 files) by category

| Category | Count | Size range (bytes) | Notes |
|---|---:|---|---|
| Round-timing (`-timing-*-rNN.json`) | 35 | 4,516–4,567 | per-round timings; the "round" docs |
| Parity (`-parity-*.json`) | 10 | 1,426–9,735 | per-host / crosshost parity summaries |
| `bench_gate.json` | 35 | 2,485–2,507 | one per raw per-round attempt (`raw-*-a1/`) |
| `.bench-host-ok.json` | 4 | 180–194 | per-host availability markers (hidden) |
| **Total** | **84** | 180–9,735 | **311,669 bytes** |

Parity (10): `a37` long+short (2), `mac` long+short (2), `mac2` long+short (2), `composed` long+short
crosshost (2), `composed2` long+short crosshost (2).

`bench_gate.json` (35): `a37` long+short (10), `mac` archived short (5), `mac` long+short (10),
`mac2` long+short (10).

`.bench-host-ok.json` (4): `a37` (194), `mac` (180), `mac/archive-pre-rerun-20261212` (180), `mac2`
(180).

## 3. Method and reproducibility

All counts and sizes come from `find phase4-results -type f -name '<pattern>' -printf '%s\t%p\n'`,
sorted by path. Category counts: round-timing `* -timing-*-r[0-9][0-9].json` = 35; parity `*-parity-*.json`
= 10; `bench_gate.json` = 35; `.bench-host-ok.json` = 4; every `*.json` = 84. Totals verified: 35 +
10 + 35 + 4 = 84.

## 4. Read-only confirmation

`git status --porcelain -- phase4-results` is empty; overall only the pre-existing ` M status.md`
(shared-worktree baseline, present before this task and untouched by it) is a tracked change. No file
under `phase4-results` was read-modified, created, moved, deleted, or otherwise mutated; no
Git-mutating command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

There are **35 round-timing JSON docs** (`postfix-timing-<host>-<length>-rNN.json`, r01–r05,
158,661 bytes) under `phase4-results`, and **84 JSON documents in total** (round-timing 35, parity 10,
`bench_gate` 35, `.bench-host-ok` 4, 311,669 bytes). The directory is unchanged; the task was
read-only.

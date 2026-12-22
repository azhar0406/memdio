# Compose-parity real run — 2026-12-12 (updated after summary-shape fix)

Tool: `memdio-rs/bench/compose_parity.py`. All runs below used the committed
tool with `--allow-missing` (no a37 artifacts exist).

## Exact commands

Per-cell mode, run from `memdio-rs/bench` (PYTHONPATH set so the shared
`run_repeats` helpers import):

```
PYTHONPATH=. .venv/bin/python compose_parity.py \
  --cell mac:short:../../phase4-results/mac/results/short/postfix-parity-mac.json \
  --cell mac:long:../../phase4-results/mac/results/long/postfix-parity-mac.json \
  --cell a37:short:/tmp/nonexistent-a37-short.json \
  --cell a37:long:/tmp/nonexistent-a37-long.json \
  --allow-missing --out-dir <TMP>/run1
```

The composition was run **twice** into separate temp dirs; both runs exited
**0** and produced byte-identical trees (verified with `diff` over the
sha256 lists). The winning run's `results/{short,long}/` outputs were copied
to `phase4-results/composed/{short,long}/`, and
`phase4-results/composed/SHAS.txt` records their sha256s.

## Results

| Composition | Exit code | Determinism |
|---|---|---|
| 4-cell run 1 | 0 | — |
| 4-cell run 2 | 0 | identical (sha256 match) |

Generated files and sha256 (also in `composed/SHAS.txt`):

- `composed/short/postfix-parity-crosshost.json`
  `0de9f77b55d6b8820d0203f716332194caee1e13d3ebe58604cb83fcd1c2dcda`
- `composed/short/postfix-parity-summary.md`
  `66c52e59ac074e340f24984c995b3f4dcaa035c462eb52195961a7dde0c5f370`
- `composed/long/postfix-parity-crosshost.json`
  `defacc47df87482cace58397dcceca5db9f5a35905530cf32b0b3601f7d45d2f`
- `composed/long/postfix-parity-summary.md`
  `afdc9a8f99b3fe021f835cffd05ae6d69bfcc11ce9d208d73444eff063183972`

## Summary tables

Workload `short` (mac vs a37):

| host | n_rounds | median speedup | stability | verdict |
|---|---:|---:|---|---|
| mac | 5 | 0.976531 | STABLE | PASS |
| a37 | MISSING | MISSING | MISSING | MISSING |

Cross-host ratio for `short`: **n/a** — "undefined: a median is absent
(host file missing or no valid rounds); not a claim (protocol §6.4)".

Workload `long` (mac vs a37):

| host | n_rounds | median speedup | stability | verdict |
|---|---:|---:|---|---|
| mac | 5 | 0.97829 | STABLE | PASS |
| a37 | MISSING | MISSING | MISSING | MISSING |

Cross-host ratio for `long`: **n/a** — same judgement wording as above.

## How MISSING cells are marked

- In the summary tables, an absent host's rows are literal `MISSING`
  markers in every column — nothing is silently blank.
- The report header prints the `- inputs:` block with each host's path and
  sha256, or `a37: MISSING (<reason>; --allow-missing)` for the absent
  cell, plus `- hosts shown as MISSING: a37`.
- JSON carries `"present": false` with a reason for the absent cell and
  `"missing_hosts": ["a37"]`.
- Cross-host ratio cells get `"mac_over_a37": null` in JSON and the
  judgement line records the refusal reason; the closing note reports
  `decision_grade: mac=True, a37=None` (per-cell mode carries the input
  docs' own `decision_grade`).
- Exit code stays 0 only because `--allow-missing` was passed; without it
  the tool refuses (exit 2) before writing anything.

## Note on the summary-shape fix (this update)

An intermediate rewrite had dropped, in the per-cell markdown only: the
`## Workload: <wl>` heading, the table header/separator row, the
`- generated_utc:` line, the `- inputs:` provenance block, the
`- cross-host policy:` bullet and the decision_grade closing note. All were
restored in `compose_parity.py` (`_compose_workload`), asserted by six new
cell-mode tests (`test_cell_mode_md_*`), and the artifacts above were
regenerated. JSON semantics unchanged.

## Earlier legacy-mode run (superseded artifacts)

The very first run used the legacy pair form with the pre-`--cell` tool
(`--mac phase4-results/mac/results/short/postfix-parity-mac.json
--allow-missing`), twice, byte-identical, outputs previously at
`composed/{short,long}/postfix-parity-*`; those artifacts were replaced by
the per-cell regeneration above. The tool also required a two-character
syntax fix at the time (line 347 `as_ratio=ratio,` dict-literal typo,
fixed via a copy — the original was not modified then).

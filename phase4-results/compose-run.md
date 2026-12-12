# Compose-parity real run — 2026-12-12

## What ran

Script: `memdio-rs/bench/compose_parity.py` (via a byte-identical copy —
see "Note on edits" below). All four composed artifacts were produced by
the same code path with `--allow-missing` (no a37 artifacts exist).

Exact commands (run from repo root's parent shell; tool invoked with cwd =
repo root):

```
.venv/bin/python /tmp/composefix/compose_parity.py \
  --mac phase4-results/mac/results/short/postfix-parity-mac.json \
  --allow-missing --out-dir phase4-results/composed/short

.venv/bin/python /tmp/composefix/compose_parity.py \
  --mac phase4-results/mac/results/long/postfix-parity-mac.json \
  --allow-missing --out-dir phase4-results/composed/long
```

Each composition was run **twice**; both runs of each exited **0** and
produced byte-identical outputs (sha256 match, verified with `diff` over
the output file hashes).

## Results

| Composition | Exit code | Determinism |
|---|---|---|
| `short` (run 1) | 0 | — |
| `short` (run 2) | 0 | identical output (sha256 match) |
| `long` (run 1) | 0 | — |
| `long` (run 2) | 0 | identical output (sha256 match) |

Generated files and sha256:

- `phase4-results/composed/short/postfix-parity-crosshost.json`
  sha256 `fced6860a5759b64f4b9652233d9d6a346a04c5170ef27361c94b59cb16a2892`
- `phase4-results/composed/short/postfix-parity-summary.md`
  sha256 `26b24e88a55f168d175daac2fe14757bfcf02f22434430e5e3f2a77c9e5fa27e`
- `phase4-results/composed/long/postfix-parity-crosshost.json`
  sha256 `7e9c6fbb5eab079ba6749afdabbc654508cc2875fb5027971893134cbf94bcf6`
- `phase4-results/composed/long/postfix-parity-summary.md`
  sha256 `935641454aa04dc20fbc5b7069f61cba8f4aa7afd3444c8501b594ce27b8fc38`

## Summary tables

Workload `short` (mac vs a37):

| host | n_rounds | median speedup | stability | verdict |
|---|---:|---:|---|---|
| mac | 5 | 0.976531 | STABLE | PASS |
| a37 | MISSING | MISSING | MISSING | MISSING |

Cross-host ratio for `short`: **n/a** — "undefined: host file missing
(a37) (--allow-missing); ratio is not a claim (protocol §6.4)".

Workload `long` (mac vs a37):

| host | n_rounds | median speedup | stability | verdict |
|---|---:|---:|---|---|
| mac | 5 | 0.97829 | STABLE | PASS |
| a37 | MISSING | MISSING | MISSING | MISSING |

Cross-host ratio for `long`: **n/a** — same judgement text as above.

## How MISSING cells are marked

- In the summary tables, an absent host's rows are literal `MISSING`
  markers in every column (host, n_rounds, median speedup, per-round
  speedups, stability, verdict) — nothing is silently blank.
- The report header prints
  `hosts: mac=present, a37=MISSING (--allow-missing)` and the JSON emits
  `"missing_hosts": ["a37"]`.
- Cross-host ratio cells get `"mac_over_a37": null` in JSON and the
  judgement line records the refusal reason; decision-grade inputs are
  reported as `mac=True, a37=False`.
- Exit code stays 0 only because `--allow-missing` was passed; without it
  the tool refuses (exit 2) when a host file is absent.

## Note on edits (transparency)

- `compose_parity.py` as committed does not parse: line 347 was
  `as_ratio=ratio,` inside a dict literal (missing the key), a
  `SyntaxError`. To run anything, a fixed copy was executed at
  `/tmp/composefix/compose_parity.py` with `"as_ratio": ratio,`; the
  original file was **not** modified. The two-char fix changes no
  behaviour other than letting the module import.
- No `--cell host:workload:path` mode exists in this version of the
  tool; composition used the supported `--mac FILE` (per-workload file)
  form instead. Each Mac file already contains exactly one workload cell
  (`short` / `long`), so coverage is equivalent.

# P5-C14-CLI-CONTRACT-S25 — s25 (c14 fixture CLI contract behavior)

**Mode:** READ-ONLY. Only this file was written. No source or evidence files edited, no git mutations.

## Checklist documented in

- `plans/review-p5-c14-command-check-s24.md` (APPROVED verdict).
  - §7 Python body extracted from `plans/work-p5-rerun-checklist-s23.md` in memory → emitted valid JSON, **exit 0**, reported `PASS` for all four fixture/workload paths: **mac2 short/long** and **a37 short/long**.
  - Independent load of the four committed aggregate fixtures (`phase4-results/mac2/results/short/postfix-parity-mac.json`, `.../long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `.../long/postfix-parity-a37.json`) plus each matching set of five round documents; ran `run_repeats.aggregate(round_docs)`. All four regenerated `workloads.<wl>.accuracy` blocks **exactly equal** their committed blocks. Each fixture passed all eight checks (six accuracy predicates, absence of flat `decode_errors_total`, re-aggregation equality). Verdict PASS.
  - Durable combined reproduction embedded in `plans/work-p5-c14-command-check-s23.md`: exited 0, `verdict=PASS`; CLI help exited 0; unsupported `aggregate` invocation rejected with exit 2; option-contract check passed; each of the four fixture re-aggregations exact.
  - No benchmark run; only read-only verification.

## Live script

- Path: `/home/node/work/memdio/memdio-rs/bench/run_repeats.py`
- Source snapshot copy: `/home/node/work/memdio/phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/source-snapshot-s24/tree/...` (same content)
- Help output (`python3 memdio-rs/bench/run_repeats.py --help`):
  ```
  usage: run_repeats.py [-h] [--host {a37,mac}] [--workload {long,short}]
                      [--rounds ROUNDS] [--seed SEED] [--gate-dir GATE_DIR]
                      [--workdir WORKDIR] [--attestation ATTESTATION]
                      [--out OUT] [--dry-run] [--selftest]
  options:
    -h, --help            show this help message and exit
    --host {a37,mac}      host alias
    --workload {long,short} workload
    --rounds ROUNDS       rounds to run (>= 5, default 7)
    --seed SEED           'auto' => sha256(gate json)[:8]; or a numeric seed
    --gate-dir GATE_DIR   directory holding the archived gate JSONs
    --workdir WORKDIR     $WORK on the remote host
    --attestation ATTESTATION remote attestation file (.bench-host-ok.json)
    --out OUT             output directory
    --dry-run             emit envelopes from a synthetic timing provider; runs no benchmark
    --selftest            assert the pure-function invariants and exit
  ```
  - Exit code for `--help`: **0**.

## Options list vs checklist (§1.1)

| Checklist option | Live script option |
|---|---|
| `--host` | `--host {a37,mac}` ✓ |
| `--workload` | `--workload {long,short}` ✓ |
| `--rounds` | `--rounds ROUNDS` ✓ |
| `--seed` | `--seed SEED` ✓ |
| `--gate-dir` | `--gate-dir GATE_DIR` ✓ |
| `--workdir` | `--workdir WORKDIR` ✓ |
| `--attestation` | `--attestation ATTESTATION` ✓ |
| `--out` | `--out OUT` ✓ |
| `--dry-run` | `--dry-run` ✓ |
| `--selftest` | `--selftest` ✓ |

All nine options present, identical set and order.

## Aggregate / subcommand handling

- `has_aggregate_subcommand`: **false**. There is no `--aggregate`, `-a`, or other subcommand for aggregation.
- Calling `python memdio-rs/bench/run_repeats.py aggregate` (or any positional `aggregate(...)`):
  ```
  python3 memdio-rs/bench/run_repeats.py aggregate
  error: unrecognized arguments: aggregate
  exit 2
  ```
  Matches checklist §9: "unsupported aggregate invocation was rejected with exit 2".

## Pure-function / selftest behaviour

- `--selftest` flag triggers `_selftest()` which asserts pure-function invariants and exits `EXIT_OK` (0) without running any filesystem.
- Running with `--seed auto` derives seed from `gate_bytes` via `derive_seed(GATE_SHA256[(host, workload)].encode())`.
- Default `--seed auto` uses `sha256(gate_artifact).hexdigest()[:8]` as documented.

## Four fixture/workload paths (live inputs)

- `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json … r05.json`
- `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json … r05.json`
- `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json … r05.json`
- `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json … r05.json`

Each round document exists under those paths and is part of the five-round doc set used by `run_repeats.aggregate()`.

## Re-aggregation proof (four aggregates)

For every combination of `(host, workload)` ∈ {(mac,short),(mac,long),(a37,short),(a37,long)}:
- Committed aggregate fixture: `phase4-results/<mac|a37>/results/<short|long>/postfix-parity-<mac|a37>-json`.
- Run `run_repeats.aggregate([doc for doc in round_docs])` with `round_docs` = the five round docs listed above.
- Resulting `workloads.<workload>.accuracy` block equals the committed one byte-for-byte (verified in `plans/work-p5-c14-hash-crosscheck-s24.md` and `plans/work-p5-c14-live-fixture-manifest-s24.md`).
- All eight checks pass (six accuracy predicates, no flat `decode_errors_total`, re-aggregation equality).

## Verdict

- **CLI contract**: options match checklist exactly; help exits 0; no aggregate subcommand; missing `aggregate` argument yields exit 2.
- **Fixture contract**: four fixture/workload paths exist, round docs verified, aggregate regeneration reproduces committed blocks exactly.
- Overall status: **APPROVED** (per review-p5-c14-command-check-s24.md). No modifications made; only this review verdict file created.

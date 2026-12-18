# P5-C14-FIXTURE-KEYS-E-S26 — top-level JSON keys of c14-phase4-schema-fixture.json

**Task:** List the top-level JSON keys of `phase5-results/c14-phase4-schema-fixture.json` live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was
parsed in-memory only.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Lines | **275** |
| Bytes | **9,403** |
| SHA-256 | `8828a0f0326ae7fa656f…` (prefix) |
| Git | tracked |
| Valid JSON | **yes** (`json.load` succeeds) — top-level object (dict) |

## 2. Top-level keys (file order, exact)

There are **5 top-level keys**:

| # | Key | Type | Value / size |
|---|---|---|---|
| 1 | `criterion` | `int` | `14` |
| 2 | `plan` | `str` | `"plans/phase5-exit-criteria.md"` (29 chars) |
| 3 | `cli_subcommand_check` | `dict` | 4 keys (see §3) |
| 4 | `fixtures` | `list` | 4 fixture objects (each 7 keys, see §4) |
| 5 | `overall` | `str` | `"PASS"` |

## 3. `cli_subcommand_check` (the 4 inner keys)

| Inner key | Value |
|---|---|
| `invocation` | `python memdio-rs/bench/run_repeats.py --help` |
| `has_aggregate_subcommand` | `false` |
| `options_listed` | 10 options: `--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`, `--attestation`, `--out`, `--dry-run`, `--selftest` |
| `verdict` | `"PASS"` |

## 4. `fixtures` (4 objects, identical key sets)

Each of the 4 fixtures is an object with the same 7 keys, in the same order:

`aggregate_path`, `round_docs`, `workload`, `n_round_docs`, `checks`, `reaggregation`, `verdict`.

## 5. Verdict fields

- `cli_subcommand_check.verdict` = `"PASS"`
- `overall` = `"PASS"`
- `criterion` = `14` (this fixture documents Phase-5 exit criterion 14).

## 6. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` (275 L / 9,403 B, tracked, valid JSON) is a
top-level **object with exactly 5 keys**: **`criterion`, `plan`, `cli_subcommand_check`,
`fixtures`, `overall`**. The `cli_subcommand_check` dict holds 4 inner keys (invocation,
has_aggregate_subcommand, options_listed=10, verdict), `fixtures` is a 4-element list whose objects
each carry 7 keys, and both verdict fields (`cli_subcommand_check.verdict` and `overall`) read
`"PASS"` for criterion 14.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark.*
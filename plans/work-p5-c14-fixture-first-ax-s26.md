# P5-C14-FIXTURE-FIRST-AX-S26 — verbatim L1–L10 of c14-phase4-schema-fixture.json

**Task:** Quote lines 1–10 of `phase5-results/c14-phase4-schema-fixture.json` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. No command was executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| **Lines (`wc -l`)** | **275** |
| **Bytes (`wc -c`)** | **9,403 B** |
| **SHA-256 (16-prefix)** | `8828a0f0326ae7fa` |
| Git | tracked, clean |
| Trailing byte | **not** newline-terminated (final byte is the root-object `}`, L275) |
| Top-level keys | `criterion`, `plan`, `cli_subcommand_check`, `fixtures[4]`, `overall` (5 keys) |

The file is exactly 275 lines (275 JSON lines + an unterminated final `}`); L1–L10 is the
**opening** of the root object.

## 2. Lines 1–10 verbatim (byte-exact, `cat -A`)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `{` |
| **L2** | `  "criterion": 14,` |
| **L3** | `  "plan": "plans/phase5-exit-criteria.md",` |
| **L4** | `  "cli_subcommand_check": {` |
| **L5** | `    "invocation": "python memdio-rs/bench/run_repeats.py --help",` |
| **L6** | `    "has_aggregate_subcommand": false,` |
| **L7** | `    "options_listed": [` |
| **L8** | `      "--host",` |
| **L9** | `      "--workload",` |
| **L10** | `      "--rounds",` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output). L10 is **not**
the file's final line (the file is 275 lines); L10 simply closes the opening window of the excerpt.

## 3. Reading of the lines

- **L1** — the **root object** opening brace `{`.
- **L2** — the `"criterion"` key: **14** — this fixture is for **Phase 5 criterion 14** (Phase 4 schema
  compatibility).
- **L3** — the `"plan"` key: the Phase 5 exit-criteria file on which the fixture is based,
  `"plans/phase5-exit-criteria.md"`.
- **L4** — the opening of the **`"cli_subcommand_check"`** object (a required schema field).
- **L5** — the **`"invocation"`**: the exact command whose `--help` output the fixture pins,
  `"python memdio-rs/bench/run_repeats.py --help"` (the Phase 4 `run_repeats.py` benchmark CLI).
- **L6** — the **`"has_aggregate_subcommand"`** boolean: **`false`** — the schema asserts the CLI has
  **no** aggregate subcommand.
- **L7** — the opening of the **`"options_listed"`** array (the `--help` options the schema pins).
- **L8–L10** — the **first three** elements of `options_listed`: `"--host"`, `"--workload"`,
  `"--rounds"` — each a `--help` option string.

## 4. Cross-check

- Identity (275 L / 9,403 B / sha `8828a0f0…`) matches the earlier C14 tasks this session
  (C14 fixture-identity S and C14 tail-lines AM) — **live re-measure confirms 0 drift**.
- The opening 10 lines establish the **root + criterion + plan + cli_subcommand_check** portion of
  the Phase 4 schema fixture, consistent with the trailing `fixtures[4]` / `overall: "PASS"` block
  recorded in the C14 tail task (L271–L275).

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 lines / 9,403 B**, SHA-256
**`8828a0f0326ae7fa…`**, tracked, clean, **not** newline-terminated (final byte is the root `}` at
L275). **Lines 1–10** are quoted byte-exact above: the root `{`, `"criterion": 14`,
`"plan": "plans/phase5-exit-criteria.md"`, the `cli_subcommand_check` opening, its `"invocation"`
(`python memdio-rs/bench/run_repeats.py --help`), `"has_aggregate_subcommand": false`, the
`"options_listed": [` opening, and the first three options `"--host"`, `"--workload"`, `"--rounds"`.
**0 discrepancies; no file was modified.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; no command was run.*
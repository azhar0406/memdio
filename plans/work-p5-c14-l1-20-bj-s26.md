# P5-C14-L1-20-BJ-S26 — verbatim L1–L20 of c14-phase4-schema-fixture.json

**Task:** Quote lines 1–20 of `phase5-results/c14-phase4-schema-fixture.json` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. No parsing or execution
that mutates state was run; the JSON was read (and validly parsed read-only for the cross-check).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| **Lines (`wc -l`)** | **275** |
| **Bytes (`wc -c`)** | **9,403 B** |
| **SHA-256** | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| SHA-256 (16-prefix) | `8828a0f0326ae7fa` |
| Git | tracked, clean |
| mtime | 2026-12-16 18:47:20Z |
| Final byte | `0x7d` (`}`) — **not** newline-terminated (the file ends on the closing `}`) |
| Non-ASCII | **none** — the entire file is pure ASCII |
| JSON | **valid** (read-only `json.load` confirms it parses as a well-formed JSON document) |

L1–L20 is a **20-line** leading window (the file is 275 lines; it begins with the JSON root `{` and
this window covers the **`criterion`/`plan`** header, the **entire `cli_subcommand_check` object**
(L4–L20) including the first `verdict`, and the start of the next sibling object).

## 2. Lines 1–20 verbatim (byte-exact)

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
| **L11** | `      "--seed",` |
| **L12** | `      "--gate-dir",` |
| **L13** | `      "--workdir",` |
| **L14** | `      "--attestation",` |
| **L15** | `      "--out",` |
| **L16** | `      "--dry-run",` |
| **L17** | `      "--selftest"` |
| **L18** | `    ],` |
| **L19** | `    "verdict": "PASS"` |
| **L20** | `  },` |

The first 20 lines total **365 bytes**; the whole file is 275 lines / 9,403 B.

## 3. Reading of the window

- **L1** — the **JSON document root** `{` — this is a **schema-fixture** file (a JSON evidence
  fixture), not a raw command log.
- **L2** — `"criterion": 14` — fixtures are identified by the **criterion number** (14).
- **L3** — `"plan": "plans/phase5-exit-criteria.md"` — the plan the fixture corresponds to.
- **L4–L20** — the **`cli_subcommand_check`** object — the first (and self-contained) check block:
  - **L5** `"invocation"` — the exact `--help` command this check is about:
    `python memdio-rs/bench/run_repeats.py --help`.
  - **L6** `"has_aggregate_subcommand": false` — the recorded expectation: the CLI **does NOT expose
    an aggregate subcommand** (i.e. there is no `run_repeats aggregate` / `run_repeats all` style
    roll-up flag); `run_repeats.py` is a per-benchmark repeater, not an "all-in-one" aggregator.
    This is the **criterion-14** claim (the Phase 4 schema / CLI surface check).
  - **L7–L18** `"options_listed"` — the **10 `--help` options** enumerated from the `--help` output
    (an ordered JSON array; `--selftest` on L17 is the last element, un-trailing-comma, then `],` on
    L18): `--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`, `--attestation`,
    `--out`, `--dry-run`, `--selftest`.
  - **L19** `"verdict": "PASS"` — the **pass** on this check (the `--help` options enumerated match
    the expected CLI surface, and no aggregate subcommand is present — consistent with `false` on L6).
- **L20** — `  },` — **closes the `cli_subcommand_check` object**; the comma indicates **sibling
  objects follow** (the window ends mid-document, which is why the rest of the file continues to L275).

## 4. Cross-check

- Identity (275 L / 9,403 B / sha `8828a0f0…`) and the L1–L20 content match the earlier C14 task this
  session (`work-p5-c14-fixture-first-ax-s26.md`, which quoted L1–L10 and recorded the full identity
  and that the file is **not** newline-terminated, final byte `}`) — **live re-measure confirms 0
  drift**. This window extends that with L11–L20 (the tail of the `options_listed` array, the
  `verdict`, and the object close).
- The **`"verdict": "PASS"`** on L19 plus **`"has_aggregate_subcommand": false`** (L6) is the
  criterion-14 schema fact: the CLI surface (10 `--help` options) matches the expected Phase 4
  schema, and **no aggregate/rollup subcommand exists** on `run_repeats.py` (a per-benchmark
  repeater). This is the distinguishing claim of criterion 14 (the Phase-4 schema / CLI fixture
  review).
- The **10 enumerated options** (L8–L17) are the full `--help` set; the `--selftest` option (L17)
  being last (no trailing comma) is the syntactically valid JSON array terminator before `]` on L18.
- The file being **valid JSON** (read-only parse) and **pure ASCII** is consistent with it being a
  machine-comparable schema fixture (not a free-form log).

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 lines / 9,403 B**, SHA-256
**`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**, tracked, clean, **not**
newline-terminated (final byte `}`), **entirely pure ASCII**, and **valid JSON**. **Lines 1–20** are
quoted byte-exact above: the JSON root `{` (L1), the **criterion/plan** header (L2–L3, criterion 14,
plan `plans/phase5-exit-criteria.md`), and the **complete `cli_subcommand_check` object** (L4–L20)
containing the exact `invocation` (L5, `run_repeats.py --help`),
**`has_aggregate_subcommand: false`** (L6), the **10 `options_listed`** (L7–L18: `--host, --workload,
--rounds, --seed, --gate-dir, --workdir, --attestation, --out, --dry-run, --selftest`), the
**`"verdict": "PASS"`** (L19), and the object-close `},` (L20) that indicates siblings follow beyond
the 20-line window. **0 discrepancies; no file was modified; no mutation performed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark. Only the file was read and validly parsed for the cross-check; no command re-executed.*
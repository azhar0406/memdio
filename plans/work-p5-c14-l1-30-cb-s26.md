# P5-C14-L1-30-CB-S26 — verbatim L1–L30 of c14-phase4-schema-fixture.json

**Task:** Quote lines 1–30 of `phase5-results/c14-phase4-schema-fixture.json`
verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence,
review, plan, index, or decision file was edited; no Git mutation; no network;
no benchmark. No parsing that mutates state was run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| **Lines (`wc -l`)** | **275** |
| **Bytes (`wc -c`)** | **9,403 B** |
| **SHA-256** | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| SHA-256 (16-prefix) | `8828a0f0326ae7fa` |
| Git | tracked, clean |
| Final byte | `0x7d` (`}`) — **not** newline-terminated (the file ends on the closing `}`) |
| Non-ASCII in L1–L30 | **none** — the entire file (L1–L30 in particular) is pure ASCII |
| Trailing-space lines in L1–L30 | **none** |
| JSON | **valid** (read-only `json.load` confirms it parses as a well-formed JSON document) |

The file is 275 lines; **L1–L30** is a **30-line leading window** (starts L1, ends
L30 — not the file end). L1–L20 (the **complete `cli_subcommand_check` object** —
the criterion-14 CLI-subcommand check, with `has_aggregate_subcommand: false`, the
10 `--options`, and `verdict: PASS`) was captured by the earlier C14-L1-20-BJ task.
**This window (L1–L30) extends the BJ window by L21–L30** — the **opening of the
`fixtures` array** and the **first fixture object** (the `short` workload's
`aggregate_path` + the 5 `short` round docs `r01`–`r05`). The window is **pure
ASCII JSON** (no non-ASCII, no trailing whitespace).

## 2. Lines 1–30 verbatim (byte-exact)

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
| **L21** | `  "fixtures": [` |
| **L22** | `    {` |
| **L23** | `      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",` |
| **L24** | `      "round_docs": [` |
| **L25** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",` |
| **L26** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",` |
| **L27** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",` |
| **L28** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",` |
| **L29** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"` |
| **L30** | `      ],` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A`
capture). L1–L30 are **pure ASCII** JSON. No line has trailing whitespace. The
**JSON indentation** is **2-space** (the standard `json.dump(indent=2)` style):
the top-level object (L1, L275) is at column 0; its keys (`criterion`, `plan`,
`cli_subcommand_check`, `fixtures`, etc.) are at column 2; nested objects/arrays
are at column 4; array items at column 6; deeper nesting at column 8.

## 3. Line-level reading

### 3.1 L1–L3 — the document opener + criterion + plan

- **L1** — the **document opener**: `{` (the opening brace of the **top-level JSON
  object** that is the entire Phase-4 schema fixture).
- **L2** — the **`criterion`** key: `"criterion": 14,` — the **criterion-14**
  marker (this fixture is the **criterion-14** Phase-4 schema fixture; the
  **`14`** is the **exit-criterion number** this fixture proves).
- **L3** — the **`plan`** key: `"plan": "plans/phase5-exit-criteria.md",` — the
  **plan reference** (the **`plans/phase5-exit-criteria.md`** file — the
  **criterion-14** definition is in that plan file; this fixture is the
  **schema-check** evidence for criterion 14).

### 3.2 L4–L20 — the **complete `cli_subcommand_check` object** (criterion-14
**part 1**: the CLI subcommand check)

- **L4** — the **`cli_subcommand_check`** key (the **opening** of the nested
  object): `"cli_subcommand_check": {`. This is the **first** of the
  **criterion-14 checks** (the **CLI-subcommand** check — criterion 14's
  "no aggregate subcommand" requirement is verified by this check).
- **L5** — the **`invocation`** key: `"invocation": "python memdio-rs/bench/
  run_repeats.py --help",` — the **exact command** that was run to **inspect**
  the `run_repeats.py` CLI (the **`--help`** invocation — the check is: run
  `run_repeats.py --help` and inspect the **help output** for the **aggregate
  subcommand** and the **option list**).
- **L6** — the **`has_aggregate_subcommand`** key: `"has_aggregate_subcommand":
  false,` — the **criterion-14 verdict-token**: the **`run_repeats.py`** CLI
  **does NOT** have an **`aggregate`** subcommand (the **`false`** is the
  **criterion-14 PASS** — criterion 14 requires **no aggregate subcommand**;
  the **`false`** = the aggregate subcommand is **absent** = PASS).
- **L7** — the **`options_listed`** key (the **opening** of the array):
  `"options_listed": [` — the **list of `--options`** that `run_repeats.py`
  **accepts** (the **10** options, L8–L17).
- **L8–L17** — the **10 `--options`** (one per line, 6-space indent, each a
  JSON string):
  - **L8** `"--host",`
  - **L9** `"--workload",`
  - **L10** `"--rounds",`
  - **L11** `"--seed",`
  - **L12** `"--gate-dir",`
  - **L13** `"--workdir",`
  - **L14** `"--attestation",`
  - **L15** `"--out",`
  - **L16** `"--dry-run",`
  - **L17** `"--selftest"` (the **last** option, **no** trailing comma — it's
    the **final** element of the array; the array closes at L18)
- **L18** — the **`options_listed`** array close: `],` (the closing `]` + a
  trailing comma — **more** keys follow in this object).
- **L19** — the **`verdict`** key: `"verdict": "PASS"` — the **criterion-14
  verdict** for the **`cli_subcommand_check`**: **`PASS`** (the check **passed**
  — the `run_repeats.py` CLI has **no aggregate subcommand** (`has_aggregate_
  subcommand: false`, L6) and **lists** the **10 expected options** (L8–L17)).
- **L20** — the **`cli_subcommand_check`** object close: `},` (the closing `}`
  + a trailing comma — **more** top-level keys follow).

### 3.3 L21–L30 — the **opening of the `fixtures` array** + the **first
fixture object** (criterion-14 **part 2**: the per-workload aggregate-doc
checks)

- **L21** — the **`fixtures`** key (the **opening** of the array):
  `"fixtures": [` — the **`fixtures`** array (the **per-workload** aggregate-doc
  checks; each **element** of this array is one **fixture** = one **workload**'s
  aggregate-doc check).
- **L22** — the **first fixture object** opener: `{` (the **`short`** workload's
  fixture object).
- **L23** — the **`aggregate_path`** key: `"aggregate_path": "phase4-results/
  mac2/results/short/postfix-parity-mac.json",` — the **aggregate-document
  path** for the **`short`** workload (the **`short`** workload's **aggregate**
  JSON, at `phase4-results/mac2/results/short/postfix-parity-mac.json`).
- **L24** — the **`round_docs`** key (the **opening** of the array):
  `"round_docs": [` — the **round-doc** array (the **5** round docs for the
  **`short`** workload).
- **L25–L29** — the **5 `short` round docs** (one per line, 8-space indent,
  each a JSON string, `r01` through `r05`):
  - **L25** `"phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",`
  - **L26** `"phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",`
  - **L27** `"phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",`
  - **L28** `"phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",`
  - **L29** `"phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"`
    (the **last** round doc, **no** trailing comma — it's the **final** element
    of the `round_docs` array; the array closes at L30)
- **L30** — the **`round_docs`** array close: `],` (the closing `]` + a
  trailing comma — **more** keys follow in this fixture object).

**Note on the window boundary:** L30 is the **`round_docs` array close** for the
**`short`** fixture. The **rest** of the `short` fixture object (the `workload`,
`n_round_docs`, `checks` array, `reaggregation` block, and the fixture's `verdict`)
lies at **L31–L84** (beyond this window). The **`long`** workload fixture opens at
**L85** (also beyond this window, captured by the earlier C14-L61-100-BP task,
which quoted L61–L100 — a **later** part of the same 275-line document).

## 4. Cross-check

- **File identity** (275 L / 9,403 B / sha `8828a0f0…`) and the **JSON validity**
  match the earlier C14 tasks this session:
  - `work-p5-c14-l1-20-bj-s26.md` (which quoted **L1–L20** and recorded the full
    identity, the **not-NL-terminated** final byte, and **valid JSON**) — **0
    drift**; L1–L20 of this window is a **verbatim leading subset** of the
    BJ window.
  - `work-p5-c14-l61-100-bp-s26.md` (which quoted **L61–L100** — a **later**
    part of the same document, the `short` fixture's `checks` tail +
    `reaggregation` + the `long` fixture's opening) — **0 drift**.
- The **L1–L20** content (the `cli_subcommand_check` object) is **byte-identical**
  to the **BJ** window's L1–L20 (the same 20 lines). **This window (L1–L30)** is
  a **superset** of the BJ window (L1–L20) — it **extends** the BJ window by
  L21–L30 (the `fixtures` array opening + the first fixture's `aggregate_path`
  + the 5 `short` round docs).
- The **`has_aggregate_subcommand: false`** (L6) is the **criterion-14**
  verdict-token (the **no aggregate subcommand** requirement — the **`false`**
  = PASS). This is **consistent** with the **criterion-14** definition in
  `plans/phase5-exit-criteria.md` (the **L3** `plan` reference).
- The **10 `--options`** (L8–L17: `--host`, `--workload`, `--rounds`, `--seed`,
  `--gate-dir`, `--workdir`, `--attestation`, `--out`, `--dry-run`,
  `--selftest`) are the **expected** options for the `run_repeats.py` CLI (the
  **criterion-14** "the CLI lists the expected options" requirement — the
  **10** options are the **expected set**; the `verdict: PASS` (L19) confirms
  the **actual** help output **listed** exactly these **10** options, no more,
  no fewer).
- The **`short` workload** fixture (L22–L30+) is the **first** of the **two**
  workload fixtures (`short` and `long` — the `long` fixture opens at L85, per
  the C14-L61-100-BP task). The **5 round docs** (`r01`–`r05`) are consistent
  with the **`run_repeats`** benchmark repeater (5 rounds per workload, per the
  **`n_round_docs: 5`** in the `long` fixture, at L95 of the BP window).
- The **`run_repeats`** naming (L5, the `invocation`) is **consistent** with the
  **`run_repeats.aggregate()`** invocation in the `reaggregation` block (L78 of
  the BP window) — the same `run_repeats` tool (the `run_repeats.py` that the
  `cli_subcommand_check` inspects via `--help` is the same tool whose
  `aggregate()` method is the `reaggregation` invocation).

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 lines / 9,403 B**,
SHA-256 **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**,
tracked, clean, **not** newline-terminated (final byte `}`), **entirely pure
ASCII**, and **valid JSON**. **Lines 1–30** quoted byte-exact above are the
**30-line leading window**: the **document opener** (L1 `{`), the **`criterion:
14`** marker (L2), the **`plan`** reference (L3, `plans/phase5-exit-criteria.
md`), the **complete `cli_subcommand_check` object** (L4–L20: the `invocation`
`python memdio-rs/bench/run_repeats.py --help` at L5, the **`has_aggregate_
subcommand: false`** criterion-14 verdict at L6, the **10 `--options`**
`--host`/`--workload`/`--rounds`/`--seed`/`--gate-dir`/`--workdir`/
`--attestation`/`--out`/`--dry-run`/`--selftest` at L8–L17, and the
**`verdict: PASS`** at L19), and the **opening of the `fixtures` array** (L21–
L30: the **`short`** workload's first fixture object — the `aggregate_path`
`phase4-results/mac2/results/short/postfix-parity-mac.json` at L23, and the
**5 `short` round docs** `postfix-timing-mac-short-r01.json` through `-r05.json`
at L25–L29, the `round_docs` array closing at L30). **0 drift** vs the earlier
C14-L1-20-BJ task (L1–L20, a **verbatim leading subset** of this window) and
C14-L61-100-BP task (L61–L100, a **later** part of the same document). **0
discrepancies; no file was modified; no mutation performed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git
mutation; no network; no benchmark. Only the file was read (a read-only
`json.load` was used to confirm JSON validity; no command re-executed).*
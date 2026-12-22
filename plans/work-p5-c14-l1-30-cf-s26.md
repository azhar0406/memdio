# P5-C14-L1-30-CF-S26 — verbatim L1–L30 of c14-phase4-schema-fixture.json

**Task:** Quote lines 1–30 verbatim (byte-exact) of
`phase5-results/c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
No fixture file was re-read or re-run.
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
| Final byte | `0x7d` (`}`) — **NOT newline-terminated** (276 `splitlines()` = 275 physical lines; the last line's `}` has no trailing `0x0a`) |
| Non-ASCII in file | **none** — pure ASCII throughout |
| Trailing-space lines | **none** |
| JSON validity | valid JSON; 5 top-level keys (`criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall`) |

The **275-line / 9,403-byte** fixture is **the largest-structured** s24 evidence file
by line count (second only to C8's 634 L / 35,134 B in raw size, but the only
**JSON-structured** evidence file — all other s24 files are plain text). The
**non-NL-terminated** final byte (`0x7d` = `}`) is a **distinguishing feature**: the
file is a **JSON document** whose parser is tolerant of a missing trailing newline,
unlike the plain-text evidence files (C1–C13, C15) which are all NL-terminated.

## 2. Lines 1–30 verbatim (byte-exact)

**`phase5-results/c14-phase4-schema-fixture.json` L1–L30:**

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

All 30 lines are **pure ASCII** with **2-space JSON indent** (no tabs, no trailing
whitespace). The **only** structural elements are the JSON delimiters (`{`, `}`,
`[`, `]`), the key-value separators (`:`, `,`), and the string delimiters (`"`).

## 3. Line-level reading

- **L1** — the **JSON root open** (`{`): begins the top-level object.
- **L2** — **`"criterion": 14`**: the **criterion number** (14 — "Phase 4 schema
  remains compatible"). The integer **14** (unquoted) matches the criterion number.
- **L3** — **`"plan": "plans/phase5-exit-criteria.md"`**: the **plan file** (the
  phase-5 exit criteria document). The **same** plan file cited by all other s24
  evidence.
- **L4** — **`"cli_subcommand_check": {`**: opens the **CLI subcommand check**
  object — the **first proof component** of criterion 14 (the check that `run_repeats.py`
  has **no `aggregate` subcommand**).
- **L5** — **`"invocation": "python memdio-rs/bench/run_repeats.py --help"`**: the
  **exact command** that was run to discover the CLI surface. The `--help` flag makes
  the CLI print its own usage/text, which the checker then **parses** for subcommand
  names and options. **`python`** (not `.venv/bin/python`) is the interpreter used.
- **L6** — **`"has_aggregate_subcommand": false`**: the **criterion-14 verdict** for
  the subcommand check — **`false`** means **no `aggregate` subcommand exists** in
  `run_repeats.py`. This is the **PRIMARY PASS condition** of criterion 14 (the
  criterion says "there is **no `aggregate` CLI subcommand**").
- **L7** — **`"options_listed": [`**: opens the **array of CLI options** that WERE
  found (the 10 options the CLI advertises — these are the **valid** options, as
  opposed to the non-existent `aggregate` subcommand).
- **L8–L17** — the **10 options** (each on its own line, each a JSON string):
  `--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`,
  `--attestation`, `--out`, `--dry-run`, `--selftest`. The **10 options** match
  **exactly** the 10 options listed in `plans/phase5-exit-criteria.md:18` (criterion
  14 text: "it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/
  --attestation/--out/--dry-run/--selftest`"). **No trailing comma on L17** (the last
  array element); **trailing commas after L8–L16**.
- **L18** — **`]`**: closes the `options_listed` array.
- **L19** — **`"verdict": "PASS"`**: the **verdict** for the `cli_subcommand_check`
  — **PASS** (because `has_aggregate_subcommand` is `false` and the options list
  matches the expected 10).
- **L20** — **`}`**: closes the `cli_subcommand_check` object.
- **L21** — **`"fixtures": [`**: opens the **fixtures array** — the **four committed
  fixtures** that the second proof component of criterion 14 must check. This is the
  **beginning** of the fixture list (4 fixtures × 5 round docs each = 20 round docs
  total, plus 4 aggregate paths).
- **L22** — **`{`**: opens the **first fixture object** (the `phase4-results/mac2/
  results/short/` fixture).
- **L23** — **`"aggregate_path": "phase4-results/mac2/results/short/postfix-parity-
  mac.json"`**: the **aggregate JSON** path for the first fixture. This is the
  **committed** postfix-parity aggregate for the **mac2/short** workload.
- **L24** — **`"round_docs": [`**: opens the **round-docs array** for the first
  fixture (the 5 round files that feed into the aggregate).
- **L25–L29** — the **5 round docs** for the **mac2/short** fixture:
  `postfix-timing-mac-short-r01.json` through `postfix-timing-mac-short-r05.json`
  (all in `phase4-results/mac2/results/short/`). The **`r01`–`r05`** suffix
  corresponds to the **5 rounds** of the short workload. **No trailing comma on L29**
  (the last element); **trailing commas after L25–L28**.
- **L30** — **`],`**: closes the `round_docs` array (the trailing comma anticipates
  the **7 accuracy checks** that follow inside this fixture object — outside L1–L30).

## 4. Cross-check

- **File identity** (275 L / 9,403 B / `8828a0f0326ae7fa`): tracked, clean. The
  **non-NL-terminated** final byte (`0x7d` = `}`) is unique among the s24 evidence
  files (all plain-text files are NL-terminated); this is the only **JSON** file in
  the s24 evidence set.
- **The `"criterion": 14`** (L2) matches the **criterion number** in
  `plans/phase5-exit-criteria.md:18` (criterion 14 text begins: `14. **Phase 4 schema
  remains compatible.** Proof: there is **no `aggregate` CLI subcommand** …`).
- **The `"invocation": "python memdio-rs/bench/run_repeats.py --help"`** (L5) is the
  **exact command** the criterion says to run (the criterion text
  `plans/phase5-exit-criteria.md:18` says the proof involves running the CLI to
  confirm no `aggregate` subcommand exists).
- **The `"has_aggregate_subcommand": false`** (L6) is the **PRIMARY criterion-14
  PASS condition** (the criterion: "there is **no `aggregate` CLI subcommand** in
  `memdio-rs/bench/run_repeats.py`" — `false` = correct/no subcommand = **PASS**).
- **The 10 options** (L8–L17) match **exactly** the 10 options in
  `plans/phase5-exit-criteria.md:18` ("it has only `--host/--workload/--rounds/
  --seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`" — 10
  options, in the **same order**). **No discrepancy**.
- **The `"verdict": "PASS"`** (L19) is the **subcommand-check verdict** (the first
  proof component). The **overall** criterion-14 verdict is in the `overall` top-level
  key (outside L1–L30).
- **The `"fixtures": [`** (L21) opens the **4-fixture** array (the criterion says
  "Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-
  parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`,
  `phase4-results/a37/results/short/postfix-parity-a37.json`,
  `phase4-results/a37/results/long/postfix-parity-a37.json`" — 4 fixtures). The
  **first** fixture (L22–L30+) is **mac2/short** (the most common workload).
- **The 5 round docs** (L25–L29) match the criterion text: "each carries 5 round
  files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in
  the same directory" — **exactly** 5 round docs, **r01**–`r05`, in
  `phase4-results/mac2/results/short/`. **No discrepancy**.
- **The 2-space JSON indent** is the standard **Python `json.dump(indent=2)`** format
  (no tabs). The **non-NL-terminated** final byte is consistent with a JSON file
  written via `json.dump` (which does not append a trailing newline) rather than a
  text file written via `print` (which does).
- **C14 is the only JSON-structured s24 evidence file**. All other evidence files
  (C1–C13, C15) are **plain text** (either `key=value`, `#`-comment, `label: value`,
  or `key : value` conventions). The C14 fixture is a **schema self-describing**
  document: it uses **JSON structure** (objects, arrays, booleans, integers) to
  express the criterion's two proof components (the CLI subcommand check + the 4
  fixture checks).

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 lines / 9,403 B**,
SHA-256 **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**,
tracked, clean, **NOT newline-terminated** (final byte `0x7d` = `}`), **pure ASCII
throughout**, no trailing whitespace. **Lines 1–30** are quoted byte-exact above.
The **30-line window** covers: the JSON root open (L1), the criterion number (L2: 14),
the plan path (L3), the complete `cli_subcommand_check` object (L4–L20: invocation,
`has_aggregate_subcommand: false` = criterion-14 PASS, 10 options matching
`plans/phase5-exit-criteria.md:18` exactly, verdict: PASS), and the **beginning** of
the `fixtures` array (L21–L30: the first fixture `phase4-results/mac2/results/short/`,
its `aggregate_path` `postfix-parity-mac.json`, and its 5 `round_docs`
`postfix-timing-mac-short-r01..r05.json`). All values are **consistent** with
`plans/phase5-exit-criteria.md:18` (criterion 14 text). **0 drift** vs the live
measure above; no file was modified; no fixture was re-read or re-run.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. No fixture file (`--help` invocation, aggregate JSON, or
round docs) was re-executed or re-read. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `sed | cat -A`, `od -An -tx1`, a Python byte-level
non-ASCII/trailing-space/JSON-validity scan, and `grep -n` against
`plans/phase5-exit-criteria.md` for the criterion-14 text) were used.*
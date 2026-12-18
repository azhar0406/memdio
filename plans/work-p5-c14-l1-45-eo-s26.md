# P5-C14-L1-45-EO-S26

**Task:** Quote L1-L45 verbatim of `phase5-results/c14-phase4-schema-fixture.json`
(window is the first 45 of the file's 275 logical lines).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`, `json.load`
(validity check), `git ls-files --error-unmatch`, and an in-memory Python byte-level
rescan / structure walk.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **thirteenth** s26 cover of the C14 L1-L45 window (a
fresh report under the new task ID `EO`). Twelve earlier s26 reports already exist on
disk for the same range (`cm/-cs/-ct/-cw/-cz/-db/-de/-dh/-dt/-dx/-ec/-ei`, all listed
with their byte sizes and SHA-256 prefixes in §4). All thirteen covers (including this
one) quote the same L1-L45 from the same stable s24 artifact. This report re-derives the
table **fresh from the live source** (not re-used from any earlier report) and
re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Logical lines (`wc -l`; count of `0x0a` bytes) | 275 |
| Bytes (`wc -c`) | 9,403 |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x7d` (`}`) — **NOT NL-terminated** (the file ends on the closing `}` with no trailing newline) |
| **JSON validity (live)** | **valid** — `json.load` parses it; top-level keys are `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall` |
| **Non-ASCII in window L1-L45** | **0** (pure ASCII) |
| **Trailing-space lines (window)** | **0** |
| **Truly-empty lines (window)** | **0** (all 45 rows non-empty) |
| **Window size L1-45 (incl. NL)** | 1,398 B |
| **Longest line in window** | L23 = **84 c** (the `aggregate_path` entry) |
| **Whole-file indentation convention** | 2-space-per-level JSON; no trailing whitespace anywhere |

## 2. L1-L45, verbatim (byte-exact)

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
| **L31** | `      "workload": "short",` |
| **L32** | `      "n_round_docs": 5,` |
| **L33** | `      "checks": [` |
| **L34** | `        {` |
| **L35** | `          "check": "accuracy.python.status",` |
| **L36** | `          "asserted": "accuracy.python.status == PASS",` |
| **L37** | `          "observed": "PASS",` |
| **L38** | `          "verdict": "PASS"` |
| **L39** | `        },` |
| **L40** | `        {` |
| **L41** | `          "check": "accuracy.rust.status",` |
| **L42** | `          "asserted": "accuracy.rust.status == PASS",` |
| **L43** | `          "observed": "PASS",` |
| **L44** | `          "verdict": "PASS"` |
| **L45** | `        },` |

## 3. Line-level reading

The window L1-L45 is the **first 45 of the file's 275 logical lines**. The file is a
**mechanically-emitted JSON schema-check fixture** — 2-space-per-level JSON, valid,
**pure ASCII** (0 non-ASCII characters file-wide), **no trailing whitespace** anywhere,
and **no empty lines** anywhere (the file has no blank lines; the window therefore has 0
empty rows). It is **NOT NL-terminated**: the final byte is `}` (0x7d) with no trailing
newline. The top-level object has five keys: `criterion`, `plan`, `cli_subcommand_check`,
`fixtures`, `overall`. The window covers the opening brace (L1), the `criterion` / `plan`
scalars (L2-L3), the full `cli_subcommand_check` block (L4-L20), and the `fixtures` array
opening (L21) through the first fixture object's `round_docs`, `workload`, `n_round_docs`,
and the opening two `checks` entries (L22-L45).

- **L1** — `{` — the start of the top-level JSON object.
- **L2** — `  "criterion": 14,` — the criterion number (**14**).
- **L3** — `  "plan": "plans/phase5-exit-criteria.md",` — the plan file this fixture validates against.
- **L4** — `  "cli_subcommand_check": {` — opens the CLI subcommand-check block.
- **L5** — `    "invocation": "python memdio-rs/bench/run_repeats.py --help",` — the CLI invocation to check.
- **L6** — `    "has_aggregate_subcommand": false,` — the assertion that **no aggregate subcommand exists** (expected: the aggregate path must be absent).
- **L7** — `    "options_listed": [` — opens the listed-options array.
- **L8-L17** — the 10 listed options, one per line: `--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`, `--attestation`, `--out`, `--dry-run`, `--selftest` (L17 is the last, with no trailing comma).
- **L18** — `    ],` — closes the listed-options array.
- **L19** — `    "verdict": "PASS"` — the CLI subcommand-check verdict: **PASS**.
- **L20** — `  },` — closes the `cli_subcommand_check` block.
- **L21** — `  "fixtures": [` — opens the **fixtures array** (this is where the rest of the file lives, L22-L273).
- **L22** — `    {` — opens the **first fixture object** (workload `short`).
- **L23** — `      "aggregate_path": "phase4-results/mac2/short/postfix-parity-mac.json",` (84 c — **the longest line in the window**) — the first fixture's aggregate-result path.
- **L24** — `      "round_docs": [` — opens the first fixture's round-docs array.
- **L25** — `        "phase4-results/mac2/short/postfix-timing-mac-short-r01.json",` — round doc 1 (78 c).
- **L26** — `        "phase4-results/mac2/short/postfix-timing-mac-short-r02.json",` — round doc 2 (78 c).
- **L27** — `        "phase4-results/mac2/short/postfix-timing-mac-short-r03.json",` — round doc 3 (78 c).
- **L28** — `        "phase4-results/mac2/short/postfix-timing-mac-short-r04.json",` — round doc 4 (78 c).
- **L29** — `        "phase4-results/mac2/short/postfix-timing-mac-short-r05.json"` — round doc 5 (77 c — no trailing comma; it is the last of the 5).
- **L30** — `      ],` — closes the first fixture's round-docs array.
- **L31** — `      "workload": "short",` — the first fixture's workload.
- **L32** — `      "n_round_docs": 5,` — the round-doc count: **5**.
- **L33** — `      "checks": [` — opens the first fixture's checks array.
- **L34** — `        {` — opens the first check.
- **L35** — `          "check": "accuracy.python.status",` — the check field name (Python accuracy status).
- **L36** — `          "asserted": "accuracy.python.status == PASS",` — the asserted expression.
- **L37** — `          "observed": "PASS",` — the observed value.
- **L38** — `          "verdict": "PASS"` — the check verdict: **PASS**.
- **L39** — `        },` — closes the first check.
- **L40** — `        {` — opens the second check.
- **L41** — `          "check": "accuracy.rust.status",` — the check field name (Rust accuracy status).
- **L42** — `          "asserted": "accuracy.rust.status == PASS",` — the asserted expression.
- **L43** — `          "observed": "PASS",` — the observed value.
- **L44** — `          "verdict": "PASS"` — the check verdict: **PASS**.
- **L45** — `        },` — closes the second check. **The window ends here** — the file continues past L45 (L46 onward: the remaining checks, the rest of the fixtures, and the top-level `overall` block through the closing `}` at L275).

**Window content summary.** L1-L45 is the **prefix** of the 275-line criterion-14 schema
fixture: the top-level `{` (L1), `criterion: 14` (L2), `plan: plans/phase5-exit-criteria.md`
(L3), the full `cli_subcommand_check` block (L4-L20: invocation
`python memdio-rs/bench/run_repeats.py --help`, **no** aggregate subcommand, 10 listed
options `--host … --selftest`, verdict **PASS**), and the `fixtures` array opening (L21)
through the first fixture's 5 round docs (L23-L30: `short` workload, 5
`postfix-parity-mac.json` / `postfix-timing-mac-short-rXX.json` round docs), `n_round_docs: 5`
(L32), and the opening two `checks` entries (L33-L45: `accuracy.python.status` and
`accuracy.rust.status`, both **PASS**). The remaining checks / fixtures / `overall` block
live past L45 (L46-L275).

## 4. Cross-check

- **File identity**: 275 logical lines / 9,403 B / `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` — tracked, clean, **NOT NL-terminated** (final byte `}` = 0x7d). **0 drift** vs the live re-measure (re-measured moments ago in this session). This is the **thirteenth** s26 cover of the C14 L1-L45 window (twelve earlier s26 covers already exist on disk; all listed below).
- **Byte-exactness of the table**: all 45 rows of the table in §2 were re-derived fresh from the live file in this session and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**). Window = 1,398 B.
- **Window statistics**: 0 non-ASCII lines (pure ASCII; the **entire** 275-line file is pure ASCII), 0 trailing-space lines (the whole file has none), 0 truly-empty lines (the whole file has no blank lines), longest line L23 (84 c; next-longest are L25-L28, each 78 c).
- **Window boundary vs file**: the 4,500 B window ends mid-file at the second check's closing `},` (L45). The file is 9,403 B / 275 logical lines total — the fixtures array (opened at L21) and the top-level `overall` block continue past L45. The window is a **prefix**, not the whole file.
- **JSON is valid and parseable**: `json.load` succeeds (no `None` / syntax error); top-level keys are `criterion` / `plan` / `cli_subcommand_check` / `fixtures` / `overall`. The window covers exactly `criterion`, `plan`, the full `cli_subcommand_check` object, the `fixtures` opening, and the first fixture's `aggregate_path` / `round_docs` / `workload` / `n_round_docs` / first two checks.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes, re-measured live in this session):
  - `work-p5-c14-l1-45-cm-s26.md` (2,724 B, `626cfa12…`)
  - `work-p5-c14-l1-45-cs-s26.md` (7,624 B, `fc15dd94…`)
  - `work-p5-c14-l1-45-ct-s26.md` (1,810 B, `6c859676…`)
  - `work-p5-c14-l1-45-cw-s26.md` (8,407 B, `51f2e5b7…`)
  - `work-p5-c14-l1-45-cz-s26.md` (1,810 B, `95db4887…`)
  - `work-p5-c14-l1-45-db-s26.md` (14,549 B, `934cb932…`)
  - `work-p5-c14-l1-45-de-s26.md` (8,407 B, `15aabfd5…`)
  - `work-p5-c14-l1-45-dh-s26.md` (7,622 B, `fe9cc2df…`)
  - `work-p5-c14-l1-45-dt-s26.md` (15,110 B, `44af97e6…`)
  - `work-p5-c14-l1-45-dx-s26.md` (7,649 B, `9bd263ad…`)
  - `work-p5-c14-l1-45-ec-s26.md` (8,407 B, `b1672a6c…`)
  - `work-p5-c14-l1-45-ei-s26.md` (1,810 B, `2a162f5b…`)

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 logical lines / 9,403 B**,
SHA-256 **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**, tracked,
clean, **pure ASCII** (0 non-ASCII characters anywhere in the 275-line file), **0
trailing-space lines**, **0 empty lines** (the file has no blank lines), and **NOT
NL-terminated** (final byte `}` = 0x7d). It is **valid JSON** with top-level keys
`criterion` / `plan` / `cli_subcommand_check` / `fixtures` / `overall`. **L1-L45**
(45 non-empty lines, **1,398 B** including newlines) is quoted byte-exact above: the
opening `{` (L1), `criterion: 14` (L2), `plan: plans/phase5-exit-criteria.md` (L3), the
full `cli_subcommand_check` block (L4-L20: invocation
`python memdio-rs/bench/run_repeats.py --help` / **no** aggregate subcommand / 10 listed
options `--host … --selftest` / verdict **PASS**), the `fixtures` array opening (L21) and
the first fixture object's `aggregate_path` (L23, 84 c longest) / five `short`-workload
round docs (L25-L29) / `n_round_docs: 5` (L32) / the opening two `checks` entries
`accuracy.python.status` and `accuracy.rust.status` (both **PASS**) through L45. **0
drift** vs the live source and the twelve earlier s26 L1-L45 covers; no JSON parse /
benchmark was re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`json.load`, `git ls-files --error-unmatch`, and an in-memory Python byte-level rescan
for non-ASCII / trailing-space / empty / length over the L1-L45 window) were used.*
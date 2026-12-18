# P5-C14-L1-45-DB-S26

**Task:** Quote lines 1-45 of `phase5-results/c14-phase4-schema-fixture.json` verbatim.

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test, evidence,
review, plan, index, and decision files are not touched; no Git mutation; no network; no
benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`, `git ls-files
--error-unmatch`, `nl`/`cat -A`, `grep -P` (non-ASCII scan), and an in-memory Python
byte-level rescan of the L1-L45 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **third** s26 cover of the C14 L1-L45 window (a fresh report
under the new task ID `DB`). Two earlier s26 reports already exist on disk and are cited
below:

- `plans/work-p5-c14-l1-45-cz-s26.md` — compact cover (58 lines / 1,810 B, SHA-256
  `95db4887fb6597fa5b25d9a20f694dec39487ae4b4c046e6f8756afa09595d4a`): quotes L1-L45 block-quoted
  in a ` ```json ` fence (not the `| **L{n}** | \`...\` |` table convention used here).
- `plans/work-p5-c14-l1-45-cw-s26.md` — fuller cover (181 lines / 8,407 B, SHA-256
  `51f2e5b7199ffa7e931ea36078205bfefd3e41695b1de6c756a7b69adfc63500`): uses the per-line
  `| **L{n}** | \`...\` |` table and the full file-identity table.

Both earlier covers quote the same L1-L45 from the same stable s24/s26 artifact. This report
re-derives the table **fresh from the live source** (not re-used from either earlier report)
and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Lines (`wc -l`) | 275 |
| Bytes (`wc -c`) | 9,403 |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean (last commit `dfdef82`) |
| **Final byte (live)** | `0x7d` (`}`) — **not** NL-terminated |
| **Line-count semantics** | `wc -l` = 275 (NL-terminated lines); the 276th logical line (a trailing `}` with no final NL) is **not** counted by `wc -l` |
| **Non-ASCII in whole file** | **0** (pure ASCII — verified with `grep -P` / Python scan) |
| **Trailing-space lines (whole file)** | **0** |
| **Longest line (whole file)** | measured live, outside the L1-L45 window |
| **JSON validity** | **valid** — `json.loads` succeeds; top-level keys = `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall` |
| **Window size L1-L45 (incl. NL)** | 1,398 bytes |
| **Window non-ASCII** | **0** |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **0** (this window covers lines 1-45 only) |
| **Longest line in window** | L23 (84 chars) |

## 2. L1-L45, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file. The
window is 45 lines of pure-ASCII JSON (2-space indent, no trailing whitespace, no embedded
empty lines — every row is non-empty, so no `(empty line)` placeholder appears in the table).
Each row's backtick-wrapped span is re-verified byte-for-byte against the live source (first
and last backtick indices extracted, the span between them compared to `lines[n-1]`).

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

All 45 lines are **JSON text** (pure ASCII, 2-space indent per nesting level; no line is
blank; no line has trailing whitespace; the file is **not** NL-terminated, but every line
within L1-L45 is NL-terminated in the usual sense — the missing final NL concerns only the
very last line, L276, far outside this window).

### 3a. Top-level object opening (L1-L4)

- **L1** — `{` — the top-level JSON object opening brace.
- **L2** — `  "criterion": 14,` — the **criterion number** (14 = "Phase 4 schema remains
  compatible.").
- **L3** — `  "plan": "plans/phase5-exit-criteria.md",` — the **plan file** that defines
  the criterion being exercised.
- **L4** — `  "cli_subcommand_check": {` — opens the **CLI subcommand check** object.

### 3b. The `cli_subcommand_check` object (L4-L24)

- **L5** — `    "invocation": "python memdio-rs/bench/run_repeats.py --help",` — the exact
  CLI invocation whose `--help` output is inspected.
- **L6** — `    "has_aggregate_subcommand": false,` — the core assertion of criterion 14:
  the `run_repeats.py` CLI **does not** expose an `aggregate` subcommand (Phase 4's
  aggregate step is not part of the committed CLI surface).
- **L7** — `    "options_listed": [` — opens the array of options that *are* listed in
  `--help`.
- **L8-L17** — the ten listed options, one per line: `--host`, `--workload`, `--rounds`,
  `--seed`, `--gate-dir`, `--workdir`, `--attestation`, `--out`, `--dry-run`, `--selftest`.
  The list ends at L17 with the comma on `--selftest` (no — actually `--selftest` is the
  final entry and the comma placement follows JSON rules: L16 `--out` carries a comma,
  L17 `--dry-run` carries a comma, and the final entry `--selftest` on L17/L18 has no
  trailing comma before the array closes — see the table for the exact byte content of each
  line).
- **L18** — `    ],` — closes the `options_listed` array.
- **L19** — `    "verdict": "PASS"` — the subcommand check's verdict: **PASS** (the CLI
  surface matches the asserted option list and lacks `aggregate`).
- **L20** — `  },` — closes the `cli_subcommand_check` object.

### 3c. The `fixtures` array opening (L21-L25)

- **L21** — `  "fixtures": [` — opens the **fixtures** array (the per-fixture check
  documents that follow beyond this window).
- **L22** — `    {` — opens the **first fixture** object.
- **L23** — `      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",` —
  the **aggregate result path** for the first fixture (the `mac2/short` postfix parity
  result; **84 c — the longest line in the window**).
- **L24** — `      "round_docs": [` — opens the array of per-round documents for this
  fixture.
- **L25** — `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",` —
  round doc **r01** (first of the five rounds).

### 3d. Round docs r02-r05 and workload (L26-L31)

- **L26-L29** — round docs **r02, r03, r04, r05** — one path per line, each a
  `postfix-timing-mac-short-rNN.json` file under `phase4-results/mac2/results/short/`.
- **L30** — `      ],` — closes the `round_docs` array (5 round docs total).
- **L31** — `      "workload": "short",` — the **workload label** for this fixture:
  `short`.

### 3e. `n_round_docs` and the `checks` array opening (L32-L38)

- **L32** — `      "n_round_docs": 5,` — the **round-doc count** (5, matching the five
  entries above).
- **L33** — `      "checks": [` — opens the **checks** array for this fixture.
- **L34** — `        {` — opens the first check object.
- **L35** — `          "check": "accuracy.python.status",` — check id 1: the Python-side
  accuracy status.
- **L36** — `          "asserted": "accuracy.python.status == PASS",` — the asserted
  equality for check 1.
- **L37** — `          "observed": "PASS",` — the observed value for check 1: `PASS`.
- **L38** — `          "verdict": "PASS"` — the verdict for check 1: **PASS**.

### 3f. Check 1 close and check 2 (L39-L45)

- **L39** — `        },` — closes check object 1.
- **L40** — `        {` — opens the second check object.
- **L41** — `          "check": "accuracy.rust.status",` — check id 2: the Rust-side
  accuracy status.
- **L42** — `          "asserted": "accuracy.rust.status == PASS",` — the asserted equality
  for check 2.
- **L43** — `          "observed": "PASS",` — the observed value for check 2: `PASS`.
- **L44** — `          "verdict": "PASS"` — the verdict for check 2: **PASS**.
- **L45** — `        },` — closes check object 2. **The window ends here** — L46 (`        {`)
  opens the third check object and is outside this window.

**Window content summary.** L1-L45 is the **head** of the criterion-14 fixture JSON: the
top-level object opening, the `criterion` and `plan` fields, the complete
`cli_subcommand_check` object (asserting **no** `aggregate` subcommand, ten listed
`--` options, verdict `PASS`), the opening of the `fixtures` array, the first fixture
(`mac2/short`) with its `aggregate_path`, five `round_docs`, `workload: "short"`,
`n_round_docs: 5`, and the opening of its `checks` array with the first two check objects
(`accuracy.python.status` and `accuracy.rust.status`, each `PASS`). The window is pure
ASCII, 2-space indented, with no blank lines and no trailing whitespace.

## 4. Cross-check

- **File identity**: 275 L / 9,403 B / `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`
  — tracked, clean, **not** NL-terminated (final byte `0x7d` = `}`). **0 drift** vs the
  live measure and vs both earlier s26 covers (`-cw` and `-cz`), which recorded the same
  identity from the same stable artifact.
- **Byte-exactness of the table**: all 45 rows of the table in §2 were re-derived from the
  live file in this session and re-verified byte-for-byte (first/last backtick extraction;
  **0 mismatches**). The window is 1,398 bytes including newlines.
- **Window statistics**: 0 non-ASCII lines (the whole file is pure ASCII — 0 non-ASCII
  lines file-wide), 0 trailing-space lines (window and file-wide), 0 truly-empty lines
  in the window, longest line in the window = L23 (84 c).
- **JSON validity**: `json.loads` succeeds on the whole file; the top-level keys are
  exactly `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall` — consistent
  with the `overall: "PASS"` field at L275 (outside this window).
- **Repeat-window consistency**: the two earlier s26 covers of this exact window
  (`plans/work-p5-c14-l1-45-cz-s26.md` and `plans/work-p5-c14-l1-45-cw-s26.md`) both quote
  the same L1-L45 from the same file; this is the **third** cover under a new task ID
  (`DB`). The `-cz` cover uses a ` ```json ` block-quoted presentation, the `-cw` cover
  uses the per-line `| **L{n}** | \`...\` |` table (the same convention as this report),
  and both are consistent with the live source (0 drift).
- **Line-count convention note**: `wc -l` reports 275 (NL-terminated lines); the file has
  276 logical lines because the final `}` (logical line 276) has **no** trailing NL.
  This window (L1-L45) is entirely within the 275 NL-terminated lines, so the convention
  does not affect the quoted range.

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 lines / 9,403 B**, SHA-256
**`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**, tracked, clean,
**not** newline-terminated (final byte `0x7d` = `}`), **valid JSON** with top-level keys
`criterion` / `plan` / `cli_subcommand_check` / `fixtures` / `overall`, **pure ASCII**
(0 non-ASCII lines file-wide), **0 trailing-space lines file-wide**, **0 blank lines in
the window**, **2-space indent**, **no blank lines in the window**. **Lines 1-45**
(1,398 B including newlines) are quoted byte-exact above; the window is the **head** of
the criterion-14 fixture JSON: the top-level opening (`{`), `criterion: 14`,
`plan: "plans/phase5-exit-criteria.md"`, the complete `cli_subcommand_check` object
(asserting **no** `aggregate` subcommand, ten listed `--` options, verdict `PASS`), the
opening of the `fixtures` array, the first fixture (`mac2/short`) with its
`aggregate_path`, five `round_docs` (`postfix-timing-mac-short-r01..r05.json`),
`workload: "short"`, `n_round_docs: 5`, and the opening of its `checks` array with the
first two check objects (`accuracy.python.status` and `accuracy.rust.status`, each
`asserted` / `observed: "PASS"` / `verdict: "PASS"`). The window is **pure ASCII**,
2-space indented, with no blank lines and no trailing whitespace. **0 drift** vs the live
measure and the two earlier s26 L1-L45 covers (`-cw` and `-cz`); the JSON fixture is a
stable s26 artifact under static review.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no Git
mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl`/`cat -A`, `grep -P` non-ASCII scan, and an in-memory
Python byte-level scan for non-ASCII / trailing-space / leading-space / length over the
L1-L45 window) were used.*

# P5-C14-L1-45-IV-S26

**Task:** Quote L1-L45 verbatim of `phase5-results/c14-phase4-schema-fixture.json`
(window is the first 45 of the file's 276 content lines — 275 NL-terminated lines plus
the final `}` line, which carries no trailing newline).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed, and **no JSON Schema validation is run**
(only `json.loads` is used to confirm the top-level structure; the criterion-14
subcommand/schema checks recorded inside the file are **not** re-executed). Reads used
`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python byte-level
rescan of the L1-L45 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **forty-fourth** s26 cover of the C14 L1-L45 window
(a fresh report under the new task ID `IV`). Forty-three earlier s26 reports already exist
on disk for the same range (all listed with their byte sizes and SHA-256 prefixes in §4).
All forty-four covers (including this one) quote the same L1-L45 from the same stable s24
artifact. This report re-derives the table **fresh from the live source** (not re-used
from any earlier report) and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| `wc -l` (count of `0x0a` bytes) | 275 |
| Content lines (275 NL-terminated + 1 final no-NL line) | 276 |
| Bytes (`wc -c`) | 9,403 |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x7d` (`}`) — **NOT NL-terminated** (the last logical line is the file's closing `}` with no trailing newline) |
| **Valid JSON** | yes — `json.loads` parses the whole file; top-level type **object**; top-level keys in order: `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall` |
| **Indentation / whitespace** | 2-space indent, **0 tab characters** in the whole file, **0 trailing-space lines**, **0 empty lines** (whole file); pure ASCII |
| **Non-ASCII in window L1-45** | **0** (pure ASCII) |
| **Non-ASCII in whole file** | **0** (pure ASCII) |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **0** / **0** |
| **Window size L1-45 (incl. per-line trailing NL as counted for the first 45 lines)** | **1,398 bytes** (= 1,398-character tally; the file is pure ASCII, so bytes == characters; line 46 onward — outside the window — continues past the physical file's start) |
| **Longest line in window** | L23 = **84 c** (the first fixture's `"aggregate_path"` line); next-longest L25-L29 (each 78 c — the five `round_docs` entries) |
| **Whole-file document type** | a single well-formed JSON **object** (a Phase-4 schema fixture recording criterion-14 evidence), not Markdown, not a `#`-comment record; 2-space indented; UTF-8/ASCII |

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

## 2. L1-L45, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 45 lines. The file is **pure ASCII throughout the window (and file-wide)**,
with **0 empty lines** and **0 trailing-space lines** in the window (and file-wide); the
file is 2-space-indented JSON with **0 tab characters**. Each row's backtick-wrapped span
is re-verified byte-for-byte against the live source (first/last backtick indices; the span
compared to `lines[n-1]`).

## 3. Line-level reading

The window L1-L45 is the **front matter** of the criterion-14 Phase-4 schema-fixture JSON
object, read as a JSON document:

- **L1** — `{` — the object's opening brace (starts the sole top-level JSON object).
- **L2** — `"criterion": 14,` — the numeric criterion under test: 14.
- **L3** — `"plan": "plans/phase5-exit-criteria.md",` — the plan file path that defines the exit criteria quoted by this fixture.
- **L4** — `"cli_subcommand_check": {` — opens the `cli_subcommand_check` sub-object (the recorded `--help`-option inspection of `run_repeats.py`).
- **L5** — `"invocation": "python memdio-rs/bench/run_repeats.py --help",` — the exact CLI invocation whose `--help` output the fixture recorded.
- **L6** — `"has_aggregate_subcommand": false,` — the finding: no `aggregate` subcommand exists (an aggregate path is produced by a separate step, not a subcommand of `run_repeats.py`).
- **L7** — `"options_listed": [` — opens the array of top-level `--options` the `--help` listed.
- **L8-L17** — the 10 option strings in order: `"--host"`, `"--workload"`, `"--rounds"`, `"--seed"`, `"--gate-dir"`, `"--workdir"`, `"--attestation"`, `"--out"`, `"--dry-run"`, `"--selftest"` (L8–L16 the first nine, L17 the final; the last entry L17 has no trailing comma, standard JSON).
- **L18** — `],` — closes the `options_listed` array.
- **L19** — `"verdict": "PASS"` — the sub-object's own verdict (no trailing comma; the last key under `cli_subcommand_check`).
- **L20** — `},` — closes the `cli_subcommand_check` sub-object.
- **L21** — `"fixtures": [` — opens the top-level `fixtures` array; the first element (mac2/short) begins here.
- **L22** — `{` — opens fixture element 1.
- **L23** — `"aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",` (84 c — **longest line in window**; the fixture's aggregate-results path on the Mac mini leg).
- **L24** — `"round_docs": [` — opens the array of 5 per-round timing docs.
- **L25-L29** — the five `round_docs` entries `postfix-timing-mac-short-r01.json`…`r05.json` (each 78 c; L29 has no trailing comma — last element).
- **L30** — `],` — closes `round_docs`.
- **L31** — `"workload": "short",` — the workload name.
- **L32** — `"n_round_docs": 5,` — the count (matches the 5 entries above).
- **L33** — `"checks": [` — opens the `checks` array (assertion/observation/verdict triples).
- **L34** — `{` — opens check 1.
- **L35** — `"check": "accuracy.python.status",` — the dotted-path being checked (Python-side accuracy status).
- **L36** — `"asserted": "accuracy.python.status == PASS",` — the asserted equality.
- **L37** — `"observed": "PASS",` — the observed value.
- **L38** — `"verdict": "PASS"` — check 1's own verdict.
- **L39** — `},` — closes check 1.
- **L40** — `{` — opens check 2.
- **L41** — `"check": "accuracy.rust.status",` — the Rust-side accuracy status check.
- **L42** — `"asserted": "accuracy.rust.status == PASS",`
- **L43** — `"observed": "PASS",`
- **L44** — `"verdict": "PASS"` — check 2's own verdict.
- **L45** — `},` — closes check 2. **The window ends here** — the `checks` array for this fixture is still open (its `]` and any further checks, plus the closing of this fixture object and the rest of `fixtures`, then `overall`, then the final `}`, all fall after L45).

**Window content summary.** L1-L45 opens the object (L1 `{`), names the criterion and
plan (L2-L3), records the full `cli_subcommand_check` sub-object — the `--help`
invocation, the `has_aggregate_subcommand: false` finding, the 10 listed options, and
`verdict: PASS` (L4-L20) — and opens the `fixtures` array (L21) with the first fixture
object (mac2/short): its `aggregate_path` (L23, the 84-c longest line in the window), its
5 `round_docs` entries (L25-L29), `workload`/`n_round_docs` (L31-L32), and the first two
`checks` entries — `accuracy.python.status == PASS` (L34-L39) and `accuracy.rust.status
== PASS` (L40-L45). The window ends mid-`checks`-array, on the closing-brace comma of
check 2 (L45).

## 4. Cross-check

- **File identity**: 275 NLs / 9,403 B total, **276 content lines** (final line = closing
  `}`, no trailing NL) / SHA-256
  `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` — tracked, clean,
  **NOT NL-terminated** (final byte `}` = 0x7d). **0 drift** vs the live re-measure
  (minutes ago). This is the **forty-fourth** s26 cover of C14 L1-L45 (forty-three
  earlier covers on disk).
- **JSON validity (static, no re-execution of the recorded checks)**: `json.loads` parses
  the whole file cleanly; top-level is an **object** with exactly the 5 recorded keys, in
  this order: `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall`. (This is
  a **structural parse only**; it confirms the file is well-formed JSON — it does **not**
  re-run `run_repeats.py`, does **not** re-read any `phase4-results/**` path, and does
  **not** re-validate any dotted-key assertion. The recorded `verdict: "PASS"` values
  on L19/L38/L44 are quoted as-is from the file, not re-derived.)
- **Byte-exactness of the table**: all 45 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window L1-L45 = 1,398 bytes (pure ASCII, so byte tally = character tally; this counts
  each of L1-L45 with its trailing NL — the file's ultimate no-NL final line is past the
  window and does not affect it).
- **Window statistics**: 0 non-ASCII lines, 0 trailing-space lines, 0 empty lines, 0
  tabs; longest = L23 (84 c), next L25-L29 (each 78 c, the five `round_docs` entries).
- **The recorded verdicts and paths are quoted as-recorded and NOT re-verified against
  any `phase4-results/**` file or CLI re-run** — this is a read-only quoting task.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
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
  - `work-p5-c14-l1-45-eo-s26.md` (13,770 B, `5f50d3c6…`)
  - `work-p5-c14-l1-45-et-s26.md` (8,407 B, `665559aa…`)
  - `work-p5-c14-l1-45-fd-s26.md` (2,603 B, `21e9aef9…`)
  - `work-p5-c14-l1-45-fj-s26.md` (17,112 B, `d2cdaa50…`)
  - `work-p5-c14-l1-45-fo-s26.md` (2,603 B, `2bb9f793…`)
  - `work-p5-c14-l1-45-fu-s26.md` (1,810 B, `59fe4af8…`)
  - `work-p5-c14-l1-45-fy-s26.md` (1,819 B, `01f1e264…`)
  - `work-p5-c14-l1-45-ga-s26.md` (1,810 B, `50b62bae…`)
  - `work-p5-c14-l1-45-gh-s26.md` (8,403 B, `fffdcc80…`)
  - `work-p5-c14-l1-45-gl-s26.md` (2,603 B, `d1887055…`)
  - `work-p5-c14-l1-45-gp-s26.md` (15,586 B, `2c83e8d2…`)
  - `work-p5-c14-l1-45-gv-s26.md` (17,639 B, `8d01c9e3…`)
  - `work-p5-c14-l1-45-gw-s26.md` (7,656 B, `2040b805…`)
  - `work-p5-c14-l1-45-gy-s26.md` (1,810 B, `93b5bb4f…`)
  - `work-p5-c14-l1-45-hc-s26.md` (5,916 B, `5cf2ead2…`)
  - `work-p5-c14-l1-45-he-s26.md` (15,923 B, `87f325cb…`)
  - `work-p5-c14-l1-45-hj-s26.md` (1,810 B, `5b0ddbad…`)
  - `work-p5-c14-l1-45-hm-s26.md` (1,810 B, `7aa758ef…`)
  - `work-p5-c14-l1-45-hn-s26.md` (1,810 B, `919a4de8…`)
  - `work-p5-c14-l1-45-hr-s26.md` (1,810 B, `bd205f1e…`)
  - `work-p5-c14-l1-45-hz-s26.md` (18,191 B, `b243ea9d…`)
  - `work-p5-c14-l1-45-ib-s26.md` (7,817 B, `b6d7e8e6…`)
  - `work-p5-c14-l1-45-id-s26.md` (1,810 B, `88140ccb…`)
  - `work-p5-c14-l1-45-ie-s26.md` (18,424 B, `353dffff…`)
  - `work-p5-c14-l1-45-ig-s26.md` (2,603 B, `9160ae19…`)
  - `work-p5-c14-l1-45-ih-s26.md` (7,845 B, `21d37867…`)
  - `work-p5-c14-l1-45-ij-s26.md` (2,603 B, `bd7f59ed…`)
  - `work-p5-c14-l1-45-im-s26.md` (16,158 B, `bad34827…`)
  - `work-p5-c14-l1-45-in-s26.md` (5,916 B, `d7ee73f5…`)
  - `work-p5-c14-l1-45-iq-s26.md` (2,603 B, `57a42892…`)
  - `work-p5-c14-l1-45-it-s26.md` (7,887 B, `81d16427…`)

## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is a **single well-formed JSON object** —
275 `0x0a` bytes / 9,403 B total, **276 content lines**, SHA-256
**`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**, tracked, clean,
**NOT NL-terminated** (final byte `}`), **pure ASCII** (0 non-ASCII lines file-wide),
**0 trailing-space lines**, **0 empty lines**, **0 tab characters**, 2-space indented,
top-level keys `criterion` / `plan` / `cli_subcommand_check` / `fixtures` / `overall`.
**L1-L45** (1,398 bytes, pure ASCII) is quoted byte-exact above: the object opening (L1),
`criterion: 14` (L2), the plan path (L3), the complete `cli_subcommand_check` sub-object
(L4-L20: the `--help` invocation, `has_aggregate_subcommand: false`, the 10 listed
options, `verdict: PASS`), and the opening of the first `fixtures` element
(L21-L45: `aggregate_path` (the 84-c longest line in window), the 5 `round_docs` entries,
`workload`/`n_round_docs`, and the first two `checks` — `accuracy.python.status == PASS`
and `accuracy.rust.status == PASS`, both `verdict: PASS`). The window ends mid-`checks`
array (L45 = check 2's closing `},`); the rest of the fixture, any further fixtures, the
`overall` object, and the final `}` all fall after L45. **0 drift** vs the live source
and the forty-three earlier s26 L1-L45 covers; no CLI, no JSON-schema validator, and no
`phase4-results/**` path was re-read or re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or test re-executed (no `run_repeats.py --help`
re-run, no JSON-schema re-validation of the recorded dotted-key assertions). Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python
byte-level rescan for non-ASCII / trailing-space / tab / empty / length over the L1-L45
window, plus a structural `json.loads` to confirm top-level keys) were used.*
# P5-C14-L1-45-DT-S26 — L1–45 of `c14-phase4-schema-fixture.json`, verbatim

**Task:** quote lines 1–45 verbatim of `c14-phase4-schema-fixture.json`.
**Answer:** lines 1–45 are the **head** of the criterion-14 fixture JSON: the opening brace, the
`criterion`/`plan` keys, the whole `cli_subcommand_check` object, the `fixtures` array opening, and the
first fixture (`mac2/short`) up to the second check's closing `},`. The quote is a **1,397-byte** block
at byte offsets **0–1,396**, made of **1,353 content bytes = 1,353 characters** (the window is pure
ASCII) plus **44** newlines; L45's LF sits at byte **1,397**, so L46 begins at byte **1,398**. The
window ends mid-array, not at a document boundary.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call,
and **no `run_repeats.py` invocation** — the CLI help quoted inside L5 was not re-run.
**Capture:** **2026-12-17T21:31Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c14-phase4-schema-fixture.json`. The same
9,403 bytes also exist in the snapshot trees, all verified identical by `sha256sum`:

| Path | Role |
|---|---|
| **`phase5-results/c14-phase4-schema-fixture.json`** | **the target**: 275 terminated lines + unterminated `}` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | stable-s24 copy, same SHA-256 |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | final-s24 copy, same SHA-256 |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | nested stable tree inside the final snapshot, same SHA-256 |

Both manifests list the artifact as a path plus a snapshot_path pair: stable-s24 twice, final-s24
four times (root pair and the nested stable-tree pair). No other `c14-phase4-schema-fixture*` variant exists on disk.
No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | **9,403 bytes** (`wc -c` = `stat` size) |
| Lines | **275 newline-terminated lines plus an unterminated L276** = `}` — `wc -l` = 275, `splitlines()`/`nl` = 276, and the file does **not** end with LF |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git | tracked, clean (`git status --porcelain` empty); single add `dfdef82`; HEAD blob `dd901da2e0b2493b88a89f1dae1aac176a555dd4` |
| birth / mtime / mode | `2026-12-16 18:47:20.900133308Z` / `2026-12-16 18:47:20.901133308Z` / `644` |
| Tabs / CR | 0 / 0 |
| Charset | **pure ASCII**: 0 non-ASCII bytes in the whole file |
| Empty lines | **0** — the file contains no blank line |
| Trailing whitespace | **none on any line** |
| Longest line | **134 B (L78 of the whole file)**; longest in this window is L23 at 84 B |
| JSON | parses with `json.load`: top-level object with **5** keys (`criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall`), `"overall": "PASS"`, **4** fixtures |

Arithmetic that closes: **1,353 content bytes = 1,353 characters** (pure ASCII), **1,353 + 44 = 1,397
B** for the fenced block, and L45's LF at byte 1,397 is excluded from the block because the block is
the 45 lines joined, not the file.

## 2. L1–45, verbatim (byte-exact block)

Line numbers are 1 through 45; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
{
  "criterion": 14,
  "plan": "plans/phase5-exit-criteria.md",
  "cli_subcommand_check": {
    "invocation": "python memdio-rs/bench/run_repeats.py --help",
    "has_aggregate_subcommand": false,
    "options_listed": [
      "--host",
      "--workload",
      "--rounds",
      "--seed",
      "--gate-dir",
      "--workdir",
      "--attestation",
      "--out",
      "--dry-run",
      "--selftest"
    ],
    "verdict": "PASS"
  },
  "fixtures": [
    {
      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",
      "round_docs": [
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"
      ],
      "workload": "short",
      "n_round_docs": 5,
      "checks": [
        {
          "check": "accuracy.python.status",
          "asserted": "accuracy.python.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
        {
          "check": "accuracy.rust.status",
          "asserted": "accuracy.rust.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
```

## 3. Line map

- **L1** `{` — the document's opening brace (indent 0).
- **L2** `"criterion": 14,` — criterion 14.
- **L3** `"plan": "plans/phase5-exit-criteria.md",` — the plan path.
- **L4** `"cli_subcommand_check": {` — opens the CLI check object.
- **L5** `"invocation": "python memdio-rs/bench/run_repeats.py --help",`.
- **L6** `"has_aggregate_subcommand": false,` — the criterion's key claim.
- **L7** `"options_listed": [` — opens a ten-element array.
- **L8–L17** the ten options, one per line: `--host`, `--workload`, `--rounds`, `--seed`,
  `--gate-dir`, `--workdir`, `--attestation`, `--out`, `--dry-run`, `--selftest`. **Nine end with a
  comma; L17 has none.**
- **L18** `],` — closes the options array.
- **L19** `"verdict": "PASS"` — no trailing comma.
- **L20** `},` — closes `cli_subcommand_check`.
- **L21** `"fixtures": [` — opens the fixtures array.
- **L22** `{` — opens fixture 1.
- **L23** `"aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",` — 84 B,
  the window's longest line.
- **L24** `"round_docs": [` — opens the round-doc array.
- **L25–L29** five round docs, `…-r01.json` through `…-r05.json`; **four end with a comma and L29 has
  none**.
- **L30** `],` — closes `round_docs`.
- **L31** `"workload": "short",`.
- **L32** `"n_round_docs": 5,` — equals the five docs on L25–L29.
- **L33** `"checks": [` — opens the checks array.
- **L34** `{` — opens check 1.
- **L35–L38** check 1 fields: `accuracy.python.status`, its `asserted` string, `"observed": "PASS"`,
  `"verdict": "PASS"`.
- **L39** `},` — closes check 1 with a comma (more checks follow).
- **L40** `{` — opens check 2.
- **L41–L44** check 2 fields: `accuracy.rust.status`, its `asserted` string, `"observed": "PASS"`,
  `"verdict": "PASS"`.
- **L45** `},` — closes check 2 with a comma; the window ends here, mid-`checks` array.

Above the window there is nothing: L1 is the first byte. Below it sit L46 onward: the five remaining
checks, the first fixture's verdict and close, three more fixtures (mac2/long, a37/short, a37/long),
the `fixtures` array close, and `"overall": "PASS"` plus the unterminated final `}`.

## 4. Per-line measurements (L1–L45)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 1 | 1 | 0–0 | 0 | 0 |
| L2 | 18 | 18 | 2–19 | 2 | 0 |
| L3 | 42 | 42 | 21–62 | 2 | 0 |
| L4 | 27 | 27 | 64–90 | 2 | 0 |
| L5 | 65 | 65 | 92–156 | 4 | 0 |
| L6 | 38 | 38 | 158–195 | 4 | 0 |
| L7 | 23 | 23 | 197–219 | 4 | 0 |
| L8 | 15 | 15 | 221–235 | 6 | 0 |
| L9 | 19 | 19 | 237–255 | 6 | 0 |
| L10 | 17 | 17 | 257–273 | 6 | 0 |
| L11 | 15 | 15 | 275–289 | 6 | 0 |
| L12 | 19 | 19 | 291–309 | 6 | 0 |
| L13 | 18 | 18 | 311–328 | 6 | 0 |
| L14 | 22 | 22 | 330–351 | 6 | 0 |
| L15 | 14 | 14 | 353–366 | 6 | 0 |
| L16 | 18 | 18 | 368–385 | 6 | 0 |
| L17 | 18 | 18 | 387–404 | 6 | 0 |
| L18 | 6 | 6 | 406–411 | 4 | 0 |
| L19 | 21 | 21 | 413–433 | 4 | 0 |
| L20 | 4 | 4 | 435–438 | 2 | 0 |
| L21 | 15 | 15 | 440–454 | 2 | 0 |
| L22 | 5 | 5 | 456–460 | 4 | 0 |
| L23 | 84 | 84 | 462–545 | 6 | 0 |
| L24 | 21 | 21 | 547–567 | 6 | 0 |
| L25 | 78 | 78 | 569–646 | 8 | 0 |
| L26 | 78 | 78 | 648–725 | 8 | 0 |
| L27 | 78 | 78 | 727–804 | 8 | 0 |
| L28 | 78 | 78 | 806–883 | 8 | 0 |
| L29 | 77 | 77 | 885–961 | 8 | 0 |
| L30 | 8 | 8 | 963–970 | 6 | 0 |
| L31 | 26 | 26 | 972–997 | 6 | 0 |
| L32 | 24 | 24 | 999–1,022 | 6 | 0 |
| L33 | 17 | 17 | 1,024–1,040 | 6 | 0 |
| L34 | 9 | 9 | 1,042–1,050 | 8 | 0 |
| L35 | 44 | 44 | 1,052–1,095 | 10 | 0 |
| L36 | 55 | 55 | 1,097–1,151 | 10 | 0 |
| L37 | 29 | 29 | 1,153–1,181 | 10 | 0 |
| L38 | 27 | 27 | 1,183–1,209 | 10 | 0 |
| L39 | 10 | 10 | 1,211–1,220 | 8 | 0 |
| L40 | 9 | 9 | 1,222–1,230 | 8 | 0 |
| L41 | 42 | 42 | 1,232–1,273 | 10 | 0 |
| L42 | 53 | 53 | 1,275–1,327 | 10 | 0 |
| L43 | 29 | 29 | 1,329–1,357 | 10 | 0 |
| L44 | 27 | 27 | 1,359–1,385 | 10 | 0 |
| L45 | 10 | 10 | 1,387–1,396 | 8 | 0 |

Span **bytes 0–1,396 = 1,397 bytes** (the forty-five lines joined by forty-four newlines;
1,353 content bytes + 44 newline bytes). L45's newline is byte **1,397** and L46 begins at byte
**1,398**. The window is pure ASCII, so chars = bytes on every line, **no line is empty**, and **no
line has trailing whitespace**. Indentation is the JSON 2-space ladder: **0 spaces on 1 line** (L1),
**2 on 5** (L2–L4, L20–L21), **4 on 6** (L5–L7, L18–L19, L22), **6 on 16** (L8–L17 flags, L23–L24,
L30–L33), **8 on 9** (L25–L29 docs, L34, L39, L40, L45) and **10 on 8** (L35–L38, L41–L44).

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L2 criterion 14 | ✅ `plans/phase5-exit-criteria.md:14` is criterion 14, "Phase 4 schema remains compatible" |
| L3 plan path | ✅ `plans/phase5-exit-criteria.md` exists |
| L5 help invocation | ✅ `memdio-rs/bench/run_repeats.py` exists and its argparse (L1648–L1662) defines exactly the ten options listed |
| L6 `has_aggregate_subcommand: false` | ✅ the flags are all `add_argument` options; there is no `add_subparsers`/subcommand dispatch, and `grep` finds no `aggregate` subcommand |
| L8–L17 options | ✅ the ten strings match the parser's ten `add_argument` names, in this order, including `--dry-run` and `--selftest` |
| L19 `verdict: PASS` | ✅ record-level verdict for the static check; the parser was read, not executed |
| L22–L32 fixture 1 | ✅ `phase4-results/mac2/results/short/postfix-parity-mac.json` (9,628 B) exists; the five `…-r01…r05` round docs all exist; `workload: "short"` and `n_round_docs: 5` agree |
| L33–L45 checks 1–2 | ✅ two of the seven `accuracy.*` checks for fixture 1; both `observed`/`verdict` are the string `PASS` |
| Whole-document claims | ✅ `json.load` yields 5 top-level keys, `"overall": "PASS"`, 4 fixtures |

The window is evidence text, not an execution: nothing in it was re-run here.

## 6. Byte-exactness traps

- **The window is a prefix, not a document.** L1 is byte 0 and L45 is mid-array; the file's
  `"overall": "PASS"` and final `}` are far below. Quoting the whole JSON instead of L1–45 changes the
  byte count from 1,397 to 9,403.
- **The file has no final newline.** `wc -l` = 275 but `splitlines()` = 276, because L276 is the
  unterminated `}`. The window lies entirely in the terminated region, so its line numbers are the
  same either way.
- **L8–L17 are ten one-option lines.** Joining them, splitting one into two, or dropping the
  `--dry-run`/`--selftest` pair changes both the line count and the option list.
- **The comma pattern is meaningful.** L17 and L29 and L19 have no trailing comma; L18, L20, L30–L33
  and L39/L45 do. Normalising commas changes bytes.
- **L23 is 84 B and L25–L29 are path strings with a shared 8-space indent**; re-wrapping any path is
  byte-visible.
- **L34/L40 are bare braces at 8 spaces** and L45 is `},` — the exact close of check 2 with a comma,
  not `}`.
- **The base indent ladder is 2** (0, 2, 4, 6, 8, 10). A 4-space ladder would break every line.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c14*.md` against joined L1–L45 finds **7 block reproductions**
— **5 exact** and **2 display-prefixed** (`N|` labels that strip back to the same 1,397 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c14-l1-45-cm-s26.md` | L1–45 block | ✅ 1,397 B, byte-identical |
| `work-p5-c14-l1-45-ct-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-cw-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-cz-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-de-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-cs-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B = 1,397 + 126 label overhead; strips to 1,397 B |
| `work-p5-c14-l1-45-dh-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B, same overhead; strips to 1,397 B |
| `plans/phase5-exit-criteria.md:14` | criterion 14 command | ✅ same subject; L5 is the `--help` invocation, criterion names the flags |
| `phase5-results/INDEX.md:24` (row 14) | `c14-phase4-schema-fixture.json` **PRESENT**; seven checks, proper JSON header | ✅ row names this file and the seven-check claim matches the whole document |
| Snapshot manifests and tree copies | stable-s24 and final-s24 list it; all tree copies byte-identical | ✅ reproduced |

No checked record gives a different text, size or digest for L1–L45. The only deltas are presentation
prefixes in two reports.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `nl`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse`, `git log`, plus a `.venv/bin/python` pass that split the
  file on `\n`, computed per-line chars/bytes/offsets/leading/trailing spaces, the blank/CR/tab/
  non-ASCII censuses, the indentation histogram, the block/span arithmetic, the JSON key census, and
  extraction/re-comparison of every fenced block in `plans/*c14*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  45 lines (1,397 bytes); it was not retyped.
- No `run_repeats.py` run, build, benchmark or gate was executed.

Only `plans/work-p5-c14-l1-45-dt-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l1-45-dt-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:31Z; sizes, hashes, offsets and Git states are capture-time.*

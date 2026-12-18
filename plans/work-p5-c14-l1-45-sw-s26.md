# P5-C14-L1-45-SW-S26 — lines 1–45 (verbatim) of `c14-phase4-schema-fixture.json`

**Task:** quote lines 1–45 of `phase5-results/c14-phase4-schema-fixture.json` verbatim. This is the
fifth assignment of this window (suffix `sw`); the same window was already reported as
`plans/work-p5-c14-l1-45-rl-s26.md`, `plans/work-p5-c14-l1-45-ro-s26.md`,
`plans/work-p5-c14-l1-45-rv-s26.md` and `plans/work-p5-c14-l1-45-sa-s26.md`, and the bytes below are
unchanged.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. No JSON parser was run against the window; only brace/bracket counting is
reported.
**Capture:** 2026-12-18T06:07Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c14 :N` = `phase5-results/c14-phase4-schema-fixture.json`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c14-phase4-schema-fixture.json` is **9,403 bytes**, 275 newline-terminated lines plus
an unterminated final `}` (276 line-pieces; `wc -l` = 275), tracked and clean (blob
`dd901da2e0b2493b88a89f1dae1aac176a555dd4`), SHA-256
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`. It is a JSON record of the criterion-14 Phase 4 schema compatibility check.

Lines 1–45 are the **head** of that record: the root object opening, the `criterion` / `plan` /
`cli_subcommand_check` block (invocation, `has_aggregate_subcommand: false`, the ten listed `--`
options, verdict `PASS`), the opening of the `fixtures` array, the first fixture object with its
`aggregate_path`, five `round_docs`, `workload`, `n_round_docs`, the opening of `checks`, and the
first two complete check objects (`accuracy.python.status`, `accuracy.rust.status`). The window ends
immediately after the second check object, so **it is not a complete JSON document**.

As a block the 45 lines are **1,397 bytes** at offsets **0–1,396**: **1,353 content bytes =
1,353 characters** (pure ASCII, no multi-byte excess) plus **44** newlines. The file's 45th newline
(between L45 and L46) is outside the block.

Traps preserved: **no blank lines**, **no trailing whitespace**, indent levels **0, 2, 4, 6, 8 and 10
spaces only**, and a window that is **syntactically open** — 5 opening braces vs 3 closing
and 4 opening brackets vs 2 closing, i.e. net +2 braces and +2 brackets, because
the root object and the `checks` array are still open at L45.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | 9,403 B |
| Lines | 275 newline-terminated + 1 unterminated (`wc -l` = 275) |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| Git blob at `HEAD` | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-16 18:47:20.901133308Z` |
| Snapshot | `manifest` entry: 9,403 B, same digest, origin `untracked` |
| Copies on disk | four, all byte-identical (`8828a0f0326a…`, 9,403 B each): worktree, `source-snapshot-final-s24/tree/`, `source-snapshot-s24/tree/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L1–L45 (head of the file) |
| Byte offsets in file | 0–1,396 inclusive |
| Block bytes | **1,397** |
| Content bytes | 1,353 |
| Characters | 1,353 |
| Multi-byte excess | 0 (pure ASCII) |
| Newlines inside block | 44 |
| Check | 1,353 + 0 + 44 = 1,397 ✅ |
| File bytes | 9,403, of which this window is the first 1,397 |

## 4. Per-line account (45 rows)

| Line | Chars | Bytes | Byte offsets | Indent | Structural role |
|---:|---:|---:|---|---:|---|
| L1 | 1 | 1 | 0–0 | 0 | opens object |
| L2 | 18 | 18 | 2–19 | 2 | key/value |
| L3 | 42 | 42 | 21–62 | 2 | key/value |
| L4 | 27 | 27 | 64–90 | 2 | opens object |
| L5 | 65 | 65 | 92–156 | 4 | key/value |
| L6 | 38 | 38 | 158–195 | 4 | key/value |
| L7 | 23 | 23 | 197–219 | 4 | opens array |
| L8 | 15 | 15 | 221–235 | 6 | string element |
| L9 | 19 | 19 | 237–255 | 6 | string element |
| L10 | 17 | 17 | 257–273 | 6 | string element |
| L11 | 15 | 15 | 275–289 | 6 | string element |
| L12 | 19 | 19 | 291–309 | 6 | string element |
| L13 | 18 | 18 | 311–328 | 6 | string element |
| L14 | 22 | 22 | 330–351 | 6 | string element |
| L15 | 14 | 14 | 353–366 | 6 | string element |
| L16 | 18 | 18 | 368–385 | 6 | string element |
| L17 | 18 | 18 | 387–404 | 6 | string element |
| L18 | 6 | 6 | 406–411 | 4 | string element |
| L19 | 21 | 21 | 413–433 | 4 | key/value |
| L20 | 4 | 4 | 435–438 | 2 | string element |
| L21 | 15 | 15 | 440–454 | 2 | opens array |
| L22 | 5 | 5 | 456–460 | 4 | opens object |
| L23 | 84 | 84 | 462–545 | 6 | key/value |
| L24 | 21 | 21 | 547–567 | 6 | opens array |
| L25 | 78 | 78 | 569–646 | 8 | string element |
| L26 | 78 | 78 | 648–725 | 8 | string element |
| L27 | 78 | 78 | 727–804 | 8 | string element |
| L28 | 78 | 78 | 806–883 | 8 | string element |
| L29 | 77 | 77 | 885–961 | 8 | string element |
| L30 | 8 | 8 | 963–970 | 6 | string element |
| L31 | 26 | 26 | 972–997 | 6 | key/value |
| L32 | 24 | 24 | 999–1,022 | 6 | key/value |
| L33 | 17 | 17 | 1,024–1,040 | 6 | opens array |
| L34 | 9 | 9 | 1,042–1,050 | 8 | opens object |
| L35 | 44 | 44 | 1,052–1,095 | 10 | key/value |
| L36 | 55 | 55 | 1,097–1,151 | 10 | key/value |
| L37 | 29 | 29 | 1,153–1,181 | 10 | key/value |
| L38 | 27 | 27 | 1,183–1,209 | 10 | key/value |
| L39 | 10 | 10 | 1,211–1,220 | 8 | string element |
| L40 | 9 | 9 | 1,222–1,230 | 8 | opens object |
| L41 | 42 | 42 | 1,232–1,273 | 10 | key/value |
| L42 | 53 | 53 | 1,275–1,327 | 10 | key/value |
| L43 | 29 | 29 | 1,329–1,357 | 10 | key/value |
| L44 | 27 | 27 | 1,359–1,385 | 10 | key/value |
| L45 | 10 | 10 | 1,387–1,396 | 8 | string element |

Offsets tile the block exactly; no line is empty and no two lines share a start offset.

## 5. Verbatim block (L1–L45, no prefixes)

```json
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

## 6. Content walkthrough

- **L1** — `{`, opening the root object.
- **L2–L3** — `"criterion": 14` and `"plan": "plans/phase5-exit-criteria.md"`.
- **L4–L20** — the `cli_subcommand_check` object: `invocation`
  `python memdio-rs/bench/run_repeats.py --help` (L5), `has_aggregate_subcommand: false` (L6), the
  ten `--` options `--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`,
  `--attestation`, `--out`, `--dry-run`, `--selftest` (L8–L17), and `"verdict": "PASS"` (L19).
- **L21–L22** — opening of the `fixtures` array and of the first fixture object.
- **L23** — `aggregate_path` `phase4-results/mac2/results/short/postfix-parity-mac.json`.
- **L24–L30** — the `round_docs` array: five `postfix-timing-mac-short-r01..r05.json` paths.
- **L31–L32** — `"workload": "short"` and `"n_round_docs": 5`.
- **L33–L34** — opening of the `checks` array and of its first check object.
- **L35–L39** — check 1: `accuracy.python.status`, asserted `== PASS`, observed `PASS`,
  verdict `PASS`; L38 closes the value object and L39 closes the check object.
- **L40–L45** — check 2: `accuracy.rust.status`, asserted `== PASS`, observed `PASS`,
  verdict `PASS`; L44 ends the check object and L45's `},` separates it from the next element while
  leaving the `checks` array open. Lines 46+ (checks 3–7 and the remaining three fixtures) are
  **outside this window** and are not quoted or scored here.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :18` (criterion 14) | no `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py`; ten listed options; seven checks to PASS; four committed fixtures | ✅ L4–L20 record the `has_aggregate_subcommand: false` verdict and the ten options in the criterion's own order; L23–L32 record the mac2/short fixture with five round docs. The other five checks and three fixtures named by the criterion lie beyond L45 and are not verified here |
| `INDEX :24` (row 14) | `c14-phase4-schema-fixture.json`, **PRESENT**; “Seven checks from exit-criteria item 14. Proper evidence header (JSON with fixture paths, checks, verdicts).” | ⚠️ consistent in kind but not verifiable inside this window: only checks 1–2 appear in L1–L45, so the seven-check claim is about the whole file, which this report neither quotes nor scores. The row was not re-scored |
| `manifest` | snapshot membership | ✅ entry present: 9,403 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| `decisions.md` | any C14 ruling | ✅ a case-insensitive scan finds exactly one `c14` occurrence, inside the terminal id `3c14f1eb` at `decisions.md:53`; **no** `schema fixture` occurrence. No C14 decision is recorded under those terms (bounded keyword claim) |
| `phase4-results/mac2/results/short/postfix-parity-mac.json` (path named at L23) | the referenced fixture exists | not followed here — this task quotes L1–45 and does not check referenced paths |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c14-l1-45-*.md` (207 files, excluding this `sw` report and
the four earlier `rl`, `ro`, `rv` and `sa` reports for the same window, counted at 06:07Z) finds **168
exact byte-identical reproductions** of the 1,397-byte block, **7 display-prefixed**
reproductions at 1,523 B = 1,397 B + 126 B of `N|` labels over 45 lines, and **32** files with no
whole-window fenced block.

| Record | Live check |
|---|---|
| `work-p5-c14-l1-45-cs-s26.md` | ⚠️ display-prefixed `N|` labels; 1523 B = 1,397 + 126 |
| `work-p5-c14-l1-45-dh-s26.md` | ⚠️ display-prefixed `N|` labels; 1523 B = 1,397 + 126 |
| `work-p5-c14-l1-45-dx-s26.md` | ⚠️ display-prefixed `N|` labels; 1523 B = 1,397 + 126 |
| `work-p5-c14-l1-45-gw-s26.md` | ⚠️ display-prefixed `N|` labels; 1523 B = 1,397 + 126 |
| `work-p5-c14-l1-45-ib-s26.md` | ⚠️ display-prefixed `N|` labels; 1523 B = 1,397 + 126 |
| `work-p5-c14-l1-45-ih-s26.md` | ⚠️ display-prefixed `N|` labels; 1523 B = 1,397 + 126 |
| `work-p5-c14-l1-45-it-s26.md` | ⚠️ display-prefixed `N|` labels; 1523 B = 1,397 + 126 |

The 32 files without a whole-window fenced block are `db`, `eo`, `fy`, `gp`, `he`, `im`, `iv`, `jf`,
`jt`, `lh`, `ll`, `mh`, `mn`, `mt`, `mx`, `nh`, `nj`, `nk`, `nn`, `ns`, `nt`, `ow`, `pf`, `pl`, `pm`,
`pq`, `pt`, `pz`, `qg`, `qh`, `ru` (all `work-p5-c14-l1-45-<suffix>-s26.md`) plus
`work-p5-c14-l1-45-kk-s26-blocked.md`, a blocked report rather than a reproduction. All 168 exact and
7 prefixed copies agree with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c14-l1-45-sw-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`). No cargo,
maturin, pytest, benchmark or JSON-schema validation command was executed; the window was quoted, not
re-parsed. The only side effect is a best-effort `memdio encode` attempt for session memory (reported
in the task summary, not treated as evidence).

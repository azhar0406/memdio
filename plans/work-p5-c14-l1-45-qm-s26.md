# P5-C14-L1-45-QM-S26 — L1–45 of `c14-phase4-schema-fixture.json`, verbatim

**Task:** quote lines 1–45 verbatim of `c14-phase4-schema-fixture.json`.
**Answer:** the window is the head of the criterion-14 Phase-4 schema-compatibility fixture: the root
`{`, `"criterion": 14`, the plan path, the whole `cli_subcommand_check` object (invocation,
`has_aggregate_subcommand: false`, the ten option strings, `verdict: PASS`), the `fixtures` array
opening, and the first fixture for `mac2`/`short` with its aggregate path, five `r01`–`r05` round
docs, `workload: short`, `n_round_docs: 5`, and the first **two** of the seven checks
(`accuracy.python.status`, `accuracy.rust.status`), the second one closing on L45. The quote is a
**1,397-byte** block at byte offsets **0–1,396**, made of **1,353 content bytes = 1,353 characters**
(the window is pure ASCII) plus **44** newlines; L45's LF sits at byte **1,397** and L46 begins at
**1,398**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The fixture was **not** re-aggregated or re-run; it is quoted as a record and cross-checked statically
(JSON parse plus existence checks on the paths it names).
**Capture:** **2026-12-18T03:12Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c14-phase4-schema-fixture.json`. Every
snapshot copy is byte-identical, so there is no competing revision:

| Path | Size | SHA-256 | Role |
|---|---:|---|---|
| **`phase5-results/c14-phase4-schema-fixture.json`** | **9,403 B** | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** | **the target** (born 2026-12-16 18:47:20Z) |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | 9,403 B | `8828a0f0…` | stable-s24 copy (captured 2026-12-17 04:34:00Z), identical |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | 9,403 B | `8828a0f0…` | final-s24 copy (captured 07:51:12Z), identical |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | 9,403 B | `8828a0f0…` | nested stable tree, identical |

The stable-s24 manifest carries **one entry** for the name (so the name appears twice, as `path` and
`snapshot_path`); the final-s24 manifest carries **two entries** (the target plus the nested stable
copy, so four name occurrences). Every entry has `size: 9403` and the same digest. No file was
created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | **9,403 bytes** (`wc -c` = `stat` size) |
| Lines | **275 LF**; **276 logical lines**, the last one **unterminated** on a single `}` byte (no final newline), so `wc -l` reports 275 |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `dd901da2e0b2493b88a89f1dae1aac176a555dd4`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-16 18:47:20.900133308Z` / `2026-12-16 18:47:20.901133308Z` / `644` |
| Charset | **pure ASCII, whole file** — zero bytes ≥ 0x80, so bytes = characters on every line |
| CR / TAB | **0 / 0** anywhere in the file |
| Blanks | **none** in the window and **none** in the whole file |
| Indentation (window) | JSON levels **0, 2, 4, 6, 8, 10**; per-line counts 1 / 5 / 6 / 16 / 9 / 8 |
| Trailing whitespace | none in the window and none in the file |
| Longest window line | **84 B (L23)**, the `mac2/short` `aggregate_path` |
| Layout (window) | L1 root; L2–L3 criterion and plan; L4–L20 `cli_subcommand_check`; L21–L22 `fixtures` and first fixture; L23–L32 aggregate path, five round docs, workload, `n_round_docs`; L33–L45 checks array and the first two check objects |

Arithmetic that closes: **1,353 content bytes = 1,353 characters** (pure ASCII) and **1,353 + 44 =
1,397 B** for the block. For the whole file, **9,403 − 275 LF = 9,128 content bytes**, and
**9,128 + 275 = 9,403 B**; the last content piece is the single unterminated `}` after the 275th LF.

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

- **L1** `{` — the root object opens at column 0, the window's only unindented line.
- **L2** `"criterion": 14,`; **L3** `"plan": "plans/phase5-exit-criteria.md",` (both 2-space indent).
- **L4** `"cli_subcommand_check": {`; **L5** `"invocation": "python memdio-rs/bench/run_repeats.py --help",`; **L6** `"has_aggregate_subcommand": false,`.
- **L7** `"options_listed": [`; **L8–L17** the ten options in order: `--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`, `--attestation`, `--out`, `--dry-run`, `--selftest` (L17 has **no trailing comma**, being the array's last element).
- **L18** `],`; **L19** `"verdict": "PASS"` (no comma, last key of the object); **L20** `},`.
- **L21** `"fixtures": [`; **L22** `{` (4-space indent).
- **L23** `"aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",` — the longest window line (84 B).
- **L24** `"round_docs": [`; **L25–L29** the five round docs `postfix-timing-mac-short-r01.json` … `-r05.json`; **L30** `],`.
- **L31** `"workload": "short",`; **L32** `"n_round_docs": 5,`.
- **L33** `"checks": [`; **L34–L39** check 1 `accuracy.python.status` (`{`, `check`, `asserted`, `observed: PASS`, `verdict: PASS`, `},`).
- **L40–L45** check 2 `accuracy.rust.status`, same six-line shape; **L45** `        },` closes it with a comma, so the window ends mid-array.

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

Span **bytes 0–1,396 = 1,397 bytes**; the fenced block is the same **1,397 bytes**, made of
**1,353 content bytes = 1,353 characters** plus **44** newlines. L45 ends at byte 1,396; its LF sits
at **1,397**, and L46 begins at **1,398**. Every line has equal char and byte counts (pure ASCII), no
line is blank, no line has trailing whitespace, and the indentation is the only whitespace inside a
line.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L2 `"criterion": 14` | ✅ `plans/phase5-exit-criteria.md:18` is criterion 14, "Phase 4 schema remains compatible" |
| L3 plan path | ✅ `plans/phase5-exit-criteria.md` exists and carries the criterion text |
| L4–L6 `cli_subcommand_check` | ✅ criterion 14 requires **no `aggregate` CLI subcommand**; `memdio-rs/bench/run_repeats.py` registers no `add_parser`/subcommand and `aggregate` is a plain function (defined at line 628), never a CLI verb |
| L8–L17 ten options | ✅ criterion 14 lists exactly `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`, and the live script has exactly ten `add_argument` calls at lines 1648–1662 in the same order |
| L17 no trailing comma | ✅ correct JSON: the tenth array element ends without `,` |
| L19 `"verdict": "PASS"` | ✅ record-level; the criterion's no-`aggregate`-subcommand requirement is separately satisfied statically, and the file's own `overall: PASS` (L275) agrees |
| L23 `aggregate_path` | ✅ `phase4-results/mac2/results/short/postfix-parity-mac.json` exists |
| L25–L29 five round docs | ✅ all five `phase4-results/mac2/results/short/postfix-timing-mac-short-r0{1..5}.json` exist (77–78 B path lines, suffixes r01–r05) |
| L31–L32 workload / count | ✅ `"short"` matches the directory and criterion 14's note; `n_round_docs: 5` equals the five listed docs |
| L34–L45 first two checks | ✅ names match criterion 14's checks (1) `accuracy.python.status == "PASS"` and (2) `accuracy.rust.status == "PASS"`; observed and verdict are both `PASS` |
| Whole-document shape | ✅ the file parses as one JSON object with keys `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall`; **4 fixtures**, each with the same seven check names and `verdict: PASS`; `overall: PASS` |
| Criterion 14 fixture set | ✅ the criterion names the same four aggregates (mac2 short/long, a37 short/long), each with 5 round files, matching the fixture array this window opens |
| Snapshot copies | ✅ all three tree copies are identical (9,403 B, `8828a0f0…`) |
| INDEX row 14 | ✅ `phase5-results/INDEX.md:24` marks row 14 **PRESENT** with "Seven checks from exit-criteria item 14", which matches the file; the same INDEX line 5 still calls c14 **untracked**, but `git ls-files` shows it tracked at HEAD blob `dd901da2…`, so that presence note is stale |

## 6. Byte-exactness traps

- **Indentation is the payload.** The window uses six distinct indents (0, 2, 4, 6, 8, 10 spaces); a
  formatter or a paste that re-indents any line changes the byte count.
- **Trailing commas are asymmetric.** The scalar lines L2, L3, L5, L6, L8–L16, L23, L25–L28, L31,
  L32, L35–L37 and L41–L43 end with `,`; the four last-in-container scalars L17 (`--selftest`),
  L19 `"verdict": "PASS"`, L29 (`r05` round doc) and L44 `"verdict": "PASS"` carry **no** comma.
  The opening-bracket lines L1, L4, L7, L21, L22, L24, L33, L34 and L40 have no comma, while L18,
  L20, L30, L39 and L45 close with `],` or `},`.
- **L45 is a closing brace plus comma** (`        },`), not a bare `}`; it closes check 2 and leaves
  the array open, so the window is **not** a parseable JSON document on its own.
- **The five round-doc paths differ only in `r01`…`r05`**; any copy/paste slip is visible in the
  byte count.
- **Pure ASCII throughout**, so bytes = chars on every line.
- **No blank lines, no trailing whitespace, no tabs, no CR** anywhere in the file; `cat -A` shows only
  `$` end-of-line markers.
- **The file has no final newline**: the last byte is `}` on logical line 276, which is outside the
  window and does not affect it.
- **L23 is 84 B**, the longest window line; re-wrapping it breaks the 45-line count.
- **The window is a slice of a pretty-printed document**, not a whole object: L1 opens the root and
  the matching close is far below at L275.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c14*.md` against joined L1–L45 finds **123 block
reproductions** — **116 exact** and **7 display-prefixed** (`N|` labels that strip back to the same
1,397 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c14-l1-45-cm-s26.md` | L1–45 block | ✅ 1,397 B, byte-identical |
| `work-p5-c14-l1-45-ct-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-cw-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-cz-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-de-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-dt-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ec-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ei-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-et-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-fd-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-fj-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-fo-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-fu-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ga-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-gh-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-gl-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-gv-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-gy-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-hc-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-hj-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-hm-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-hn-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-hr-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-hz-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-id-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ie-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ig-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ij-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-in-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-iq-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ja-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-je-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-jk-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-jo-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-jq-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ka-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kd-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kf-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kh-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ki-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kj-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kl-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kn-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ko-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kr-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ks-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-kw-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ld-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lf-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lg-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-li-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lj-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lk-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lo-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lq-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lr-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lt-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lu-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lv-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-lw-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ly-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-md-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-mg-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-mi-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ml-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-mm-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-mq-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ms-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-mu-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-mv-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-my-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-mz-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nb-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nd-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ne-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nf-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ng-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ni-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nm-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nq-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nr-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ns2-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nu-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nv-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nw-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nx-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ny-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-nz-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-o-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-oq-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-os-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ot-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ov-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-oy-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pa-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pb-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pc-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pd-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pg-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pi-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pj-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pk-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-po-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pr-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pu-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-pv-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-px-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-py-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-qb-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-qc-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-qd-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-qf-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-qi-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-qj-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-qk-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-ql-s26.md` | L1–45 block | ✅ 1,397 B |
| `work-p5-c14-l1-45-cs-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B = 1,397 + 126 label overhead; strips to 1,397 B |
| `work-p5-c14-l1-45-dh-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B, same overhead |
| `work-p5-c14-l1-45-dx-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B, same overhead |
| `work-p5-c14-l1-45-gw-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B, same overhead |
| `work-p5-c14-l1-45-ib-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B, same overhead |
| `work-p5-c14-l1-45-ih-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B, same overhead |
| `work-p5-c14-l1-45-it-s26.md` | L1–45 block | ⚠️ display-prefixed `N|`: 1,523 B, same overhead |
| `plans/phase5-exit-criteria.md:18` | criterion 14 | ✅ same ten options and the seven checks; names the four fixtures |
| `phase5-results/INDEX.md:24` (row 14) | `c14-phase4-schema-fixture.json` **PRESENT** | ✅ row agrees with the file; the "untracked" note at line 5 is stale because the file is tracked at HEAD |
| Snapshot manifests and tree copies | all copies identical | ✅ reproduced |

No checked record gives a different text, size or digest for L1–L45. Four earlier reports present the window only as tables or prose, with no fenced block (`db`, `eo`,
`fy`, `gp`), so they are not counted above. The only deltas are the seven presentation prefixes and
the stale INDEX presence note.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `grep -n`, `sed -n`,
  `tail`, `git status --porcelain`, `git ls-files`, `git ls-tree`, `git rev-parse`, `git log`, plus a
  `.venv/bin/python` pass that split the file on `\n` (276 pieces), computed per-line
  chars/bytes/offsets/leading/trailing spaces for L1–L45, the blank/CR/tab/non-ASCII censuses, the
  indentation histogram and the sums (1,353 + 44 = 1,397; 9,403 − 275 = 9,128; 9,128 + 275 =
  9,403), parsed the file
  with `json.load` (4 fixtures, 7 checks each, `overall: PASS`), checked every path the fixtures name
  with `os.path.exists`, and extracted/re-compared every fenced block in `plans/*c14*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  45 lines (1,397 bytes); it was not retyped.
- No aggregation, benchmark, test, build or gate was executed; the JSON parse and the path existence
  checks are static reads.

Only `plans/work-p5-c14-l1-45-qm-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l1-45-qm-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-18T03:12Z; sizes, hashes, offsets and Git states are capture-time.*

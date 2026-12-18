# P5-C14-L46-90-CM-S26 — L46–90 of `c14-phase4-schema-fixture.json`, verbatim

**Task:** quote lines 46–90 verbatim of `c14-phase4-schema-fixture.json`.
**Answer:** the window is **45 lines**, **1,641 bytes** at byte offsets **1,398–3,038**; it is the tail of fixture 1
(checks 3–7, its `reaggregation` block and verdict) plus the head of fixture 2 (its `aggregate_path` and the first three
`round_docs` entries). The file is **pure ASCII**, so every character in the window is exactly one byte.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence or fixture file was
edited; no Git-mutating command; no build, no test, no benchmark; no network call.
**Capture:** **2026-12-17T19:46Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`c14-phase4-schema-fixture.json` resolves to exactly one live path, **`phase5-results/c14-phase4-schema-fixture.json`**.
No other live file carries that name; the large `plans/work-p5-c14-*` and `plans/review-p5-c14-*` families are reports
*about* criterion 14 and this fixture. The same bytes exist at **three** snapshot copies, all verified with `cmp` and
`sha256sum` at **9,403 B / `8828a0f0…`**:

- `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json`;
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/c14-phase4-schema-fixture.json`;
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json`.

Both manifests list the path at 9,403 B / `8828a0f0…` (stable-s24 captured `04:34:00Z`, 691 entries; final-s24 captured
`07:51:12Z`, 1,542 entries, which also lists the nested stable copy). The file's mtime is `2026-12-16 18:47:20Z`, before
both captures, so it is fully covered by them. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | **9,403 bytes** |
| Lines | **275** (`wc -l` = 275; **275 LF**; the file ends with `}`, i.e. it has **no trailing newline**) |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `dd901da2e0b2493b88a89f1dae1aac176a555dd4`; last commit touching the path `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-16 18:47:20.900133308Z` / `2026-12-16 18:47:20.901133308Z` / `644` |
| Charset | **pure ASCII**: 0 non-ASCII code points, so chars = bytes on every line |
| Tabs / CR / blanks / trailing spaces | 0 tabs, 0 CR, **0 blank lines**, **0 lines with trailing whitespace** |
| Longest line | **134 B**, L78 (the `reaggregation.invocation` string) |
| Indentation | 2-space multiples only (4 / 6 / 8 / 10 in this window), no tabs |
| Format | **valid JSON** (read-only `json.loads` parses it); top-level keys `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall`; 4 fixtures × 7 checks × 5 round docs |
| Canonical form | a byte-exact round trip confirms the file is `json.dumps(obj, indent=2, ensure_ascii=False)` **with no trailing newline** (re-serialising the parsed object reproduces all 9,403 bytes) |

The window is interior: L45 (above) is the `},` closing fixture 1's check 2, and L91 (below) is the fourth long round
document. Nothing about the window depends on the file's missing final newline, but the file-level facts above are
needed to identify the bytes.

## 2. L46–90, verbatim (byte-exact block)

Line numbers are **46 through 90**; the block is the file's own bytes with no line-number prefixes and no re-wrapping.

```json
        {
          "check": "accuracy.wrong_fraction_max",
          "asserted": "accuracy.wrong_fraction_max == 0.0",
          "observed": 0.0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy.known_divergences",
          "asserted": "accuracy.known_divergences == []",
          "observed": [],
          "verdict": "PASS"
        },
        {
          "check": "accuracy.python.decode_errors_total",
          "asserted": "accuracy.python.decode_errors_total == 0",
          "observed": 0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy.rust.decode_errors_total",
          "asserted": "accuracy.rust.decode_errors_total == 0",
          "observed": 0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy has no flat decode_errors_total",
          "asserted": "'decode_errors_total' not in accuracy",
          "observed": "absent",
          "verdict": "PASS"
        }
      ],
      "reaggregation": {
        "invocation": "run_repeats.aggregate(<5 round docs from phase4-results/mac2/results/short/postfix-timing-mac-short-r*.json>)",
        "asserted": "regenerated accuracy block == committed accuracy block",
        "verdict": "PASS",
        "diff": {}
      },
      "verdict": "PASS"
    },
    {
      "aggregate_path": "phase4-results/mac2/results/long/postfix-parity-mac.json",
      "round_docs": [
        "phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json",
        "phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json",
        "phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json",
```

## 3. Line map

- **L46–L50** fixture 1, check 3: `{`, `"check": "accuracy.wrong_fraction_max"`, `"asserted": "… == 0.0"`,
  `"observed": 0.0`, `"verdict": "PASS"`; **L51** `},`.
- **L52–L56** check 4: `accuracy.known_divergences`, asserted `… == []`, observed `[]`, verdict `PASS`; **L57** `},`.
- **L58–L62** check 5: `accuracy.python.decode_errors_total`, asserted `… == 0`, observed `0`, verdict `PASS`;
  **L63** `},`.
- **L64–L68** check 6: `accuracy.rust.decode_errors_total`, same shape; **L69** `},`.
- **L70–L74** check 7: `"accuracy has no flat decode_errors_total"`, asserted `"'decode_errors_total' not in accuracy"`,
  observed `"absent"`, verdict `PASS`; **L75** `}` (last element, so **no comma**).
- **L76** `],` closes fixture 1's `checks` array.
- **L77–L82** fixture 1's `"reaggregation"` object: **L78** the 134-B `"invocation"` string naming
  `run_repeats.aggregate(<5 round docs from …/postfix-timing-mac-short-r*.json>)`, **L79** the `"asserted"` equality
  claim, **L80** `"verdict": "PASS",`, **L81** `"diff": {}`, **L82** `},`.
- **L83** fixture 1 `"verdict": "PASS"`; **L84** `    },` closes fixture 1.
- **L85** `    {` opens fixture 2; **L86** its `"aggregate_path"` (`…/long/postfix-parity-mac.json`, 83 B);
  **L87** `"round_docs": [`; **L88–L90** `r01`, `r02`, `r03` of the five long round documents.

Counts: 5+1 + 5+1 + 5+1 + 5+1 + 5+1 + 1 + 6 + 1 + 1 + 1 + 1 + 1 + 3 = **45 lines**. The window **starts mid-object**
(L45 is the previous check's `},`) and **ends mid-array** (L90 is `r03`; L91 `r04` and L92 `r05` are outside).

## 4. Per-line measurements (L46–L90)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L46 | 9 | 9 | 1,398–1,406 | 8 | 0 |
| L47 | 49 | 49 | 1,408–1,456 | 10 | 0 |
| L48 | 59 | 59 | 1,458–1,516 | 10 | 0 |
| L49 | 26 | 26 | 1,518–1,543 | 10 | 0 |
| L50 | 27 | 27 | 1,545–1,571 | 10 | 0 |
| L51 | 10 | 10 | 1,573–1,582 | 8 | 0 |
| L52 | 9 | 9 | 1,584–1,592 | 8 | 0 |
| L53 | 48 | 48 | 1,594–1,641 | 10 | 0 |
| L54 | 57 | 57 | 1,643–1,699 | 10 | 0 |
| L55 | 25 | 25 | 1,701–1,725 | 10 | 0 |
| L56 | 27 | 27 | 1,727–1,753 | 10 | 0 |
| L57 | 10 | 10 | 1,755–1,764 | 8 | 0 |
| L58 | 9 | 9 | 1,766–1,774 | 8 | 0 |
| L59 | 57 | 57 | 1,776–1,832 | 10 | 0 |
| L60 | 65 | 65 | 1,834–1,898 | 10 | 0 |
| L61 | 24 | 24 | 1,900–1,923 | 10 | 0 |
| L62 | 27 | 27 | 1,925–1,951 | 10 | 0 |
| L63 | 10 | 10 | 1,953–1,962 | 8 | 0 |
| L64 | 9 | 9 | 1,964–1,972 | 8 | 0 |
| L65 | 55 | 55 | 1,974–2,028 | 10 | 0 |
| L66 | 63 | 63 | 2,030–2,092 | 10 | 0 |
| L67 | 24 | 24 | 2,094–2,117 | 10 | 0 |
| L68 | 27 | 27 | 2,119–2,145 | 10 | 0 |
| L69 | 10 | 10 | 2,147–2,156 | 8 | 0 |
| L70 | 9 | 9 | 2,158–2,166 | 8 | 0 |
| L71 | 62 | 62 | 2,168–2,229 | 10 | 0 |
| L72 | 62 | 62 | 2,231–2,292 | 10 | 0 |
| L73 | 31 | 31 | 2,294–2,324 | 10 | 0 |
| L74 | 27 | 27 | 2,326–2,352 | 10 | 0 |
| L75 | 9 | 9 | 2,354–2,362 | 8 | 0 |
| L76 | 8 | 8 | 2,364–2,371 | 6 | 0 |
| L77 | 24 | 24 | 2,373–2,396 | 6 | 0 |
| L78 | 134 | 134 | 2,398–2,531 | 8 | 0 |
| L79 | 77 | 77 | 2,533–2,609 | 8 | 0 |
| L80 | 26 | 26 | 2,611–2,636 | 8 | 0 |
| L81 | 18 | 18 | 2,638–2,655 | 8 | 0 |
| L82 | 8 | 8 | 2,657–2,664 | 6 | 0 |
| L83 | 23 | 23 | 2,666–2,688 | 6 | 0 |
| L84 | 6 | 6 | 2,690–2,695 | 4 | 0 |
| L85 | 5 | 5 | 2,697–2,701 | 4 | 0 |
| L86 | 83 | 83 | 2,703–2,785 | 6 | 0 |
| L87 | 21 | 21 | 2,787–2,807 | 6 | 0 |
| L88 | 76 | 76 | 2,809–2,884 | 8 | 0 |
| L89 | 76 | 76 | 2,886–2,961 | 8 | 0 |
| L90 | 76 | 76 | 2,963–3,038 | 8 | 0 |

Span **bytes 1,398–3,038 = 1,641 bytes**. The content of the 45 lines is **1,597 bytes = 1,597
characters** (pure ASCII), and the **44** terminators of L46–L89 give a fenced block of content + 44 newlines =
**1,641 bytes**, equal to the span. L90 is non-empty, so its LF at byte **3,039** is outside both, and L91 starts at
byte **3,040**; L45 ends at 1,396 with its LF at 1,397. Leading-space census: 4 spaces on L84–L85 (2 lines), 6 spaces on
L76–L77, L82–L83 and L86–L87 (6 lines), 8 spaces on L46, L51–L52, L57–L58, L63–L64, L69–L70, L75, L78–L81 and L88–L90
(17 lines), 10 spaces on the 20 field lines; no tabs and no trailing whitespace anywhere.

## 5. What the window contains, and what reproduces read-only

| Claim implied by the window | Live read-only check |
|---|---|
| The file is well-formed JSON | ✅ `json.loads` on the 9,403 bytes succeeds; type `dict`; top-level keys `criterion` (14), `plan`, `cli_subcommand_check`, `fixtures`, `overall` (`PASS`) |
| The window is fixture 1's checks 3–7 plus its `reaggregation` and verdict | ✅ parsed fixture 1 has exactly 7 checks in this order and all seven names match: `accuracy.python.status`, `accuracy.rust.status`, `accuracy.wrong_fraction_max`, `accuracy.known_divergences`, `accuracy.python.decode_errors_total`, `accuracy.rust.decode_errors_total`, `accuracy has no flat decode_errors_total`; the window starts at check 3 and its `reaggregation.diff` is the empty object |
| …and the head of fixture 2 | ✅ parsed fixture 2's `aggregate_path` is `phase4-results/mac2/results/long/postfix-parity-mac.json` and its `round_docs[0:3]` are exactly L88–L90 |
| The fixture/round paths exist | ✅ all **24** referenced paths (4 `aggregate_path` + 20 `round_docs`) exist on disk; the plan path `plans/phase5-exit-criteria.md` and the script `memdio-rs/bench/run_repeats.py` exist too |
| `cli_subcommand_check` (L4–L20, outside the window) is accurate | ✅ `memdio-rs/bench/run_repeats.py` declares the same ten options in the same order (`--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`, `--attestation`, `--out`, `--dry-run`, `--selftest`) and registers **no** `add_subparsers` / subcommand parser; `aggregate` is a Python function (`def aggregate` at L628) invoked from the CLI, which is what `run_repeats.aggregate(...)` on L78 denotes (the word also occurs in a few comments, but never as a CLI verb) |
| Formatting is canonical `json.dumps(indent=2)` | ✅ re-serialising the parsed object with `indent=2, ensure_ascii=False` reproduces the file byte-for-byte, including the **absent** trailing newline |
| Criterion 14 fit (`plans/phase5-exit-criteria.md:18`) | 📄 record-level: criterion 14 requires no `aggregate` CLI subcommand and a compatible Phase 4 schema; this fixture records the seven per-fixture checks and the fixture paths. **No benchmark or CLI run was executed** for this task |

## 6. Byte-exactness traps

- **The file has no trailing newline.** It ends on `}` (0x7d) after 275 lines and 275 LF. `wc -l` still says 275, but
  adding a final newline would make it 9,404 B with a different SHA-256; any whole-file copy must preserve this.
- **Everything is ASCII, so chars = bytes.** Unlike padded evidence tables, there is no non-ASCII character anywhere;
  a report that shows a char/byte difference for this file is wrong.
- **Indentation is 2-space and load-bearing.** Depths here are 4 (fixture braces), 6 (fixture keys and the two
  delimiters), 8 (check objects, check-level delimiters, `diff`, round-doc strings) and 10 (check fields). Re-indenting
  to 4 or aligning values changes bytes; the nesting is also *semantic* — L84's 4-space `},` closes a fixture while
  L75's 8-space `}` closes a check.
- **Commas are part of the text.** L75 `}` has no comma (last check), L51/L57/L63/L69 `},` do; L81 `"diff": {}` has no
  comma (last key), L80 `"verdict": "PASS",` does; L90 ends with a comma while L92 (outside) does not. “Cleaning” comma
  placement either breaks JSON or changes bytes.
- **`0.0`, `0`, `[]` and `{}` are different tokens.** L49 `0.0`, L61/L67 `0`, L55 `[]`, L81 `{}` — a normaliser that
  rewrites `0.0` as `0` changes bytes and the JSON type.
- **L72 mixes both quote characters.** The `"asserted"` value is `"'decode_errors_total' not in accuracy"`: ASCII
  single quotes inside a JSON double-quoted string. There is no escaping and no curly quote; both quote characters are
  original bytes.
- **L71's check name contains spaces.** `accuracy has no flat decode_errors_total` is a human-readable string, unlike
  the dotted names around it; “fixing” it to a dotted form changes the record.
- **L78 is the file's longest line (134 B)** and is dense punctuation inside a JSON string: `<5 round docs from …>` with
  angle brackets, an asterisk glob and parentheses. Reflowing it breaks the file's longest-line fact and the bytes.
- **Paths are exact relative strings.** `phase4-results/mac2/results/short/…` and `…/long/…`, with `postfix-parity-mac.json`
  and `postfix-timing-mac-long-r01.json` patterns; hyphen/underscore changes silently break the fixture references.
- **The window cuts two structures.** It begins after fixture 1's check 2 and ends inside fixture 2's `round_docs`
  (three of five). Quoting “fixture 1” or “fixture 2” instead of exactly L46–L90 changes the range at one or both ends;
  the balanced-object boundaries are L22–L84 (fixture 1), L85–L147 (fixture 2), L148–L210 (fixture 3) and
  L211–L273 (fixture 4).
- **The block equals the span only because L90 is non-empty.** Block = content + 44 newlines = 1,641 B; L90's own LF
  (3,039) is outside both, so a block that included it would be 1,642 B.
- **The JSON is a serialisation, not hand-written prose.** Its 2-space style means an editor's auto-format or a
  “prettier” pass is a real risk to the bytes even when the object is unchanged.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c14-l25-60-bc-s26.md` (69 L), `-bo-s26.md` (164 L) | L25–L60 as one fenced block | ✅ both blocks byte-identical to live L25–L60 (1,330 B), so the overlap at L46–L60 matches this window |
| `work-p5-c14-l25-60-by-s26.md` (135 L) | L25–L60, fenced | ⚠️ block is **display-prefixed** (`25|`…`60|`): 1,438 B ≠ 1,330 B; stripping the `NN|` prefixes reproduces all 36 live lines exactly, so the content is right but the block is not byte-exact as displayed |
| `work-p5-c14-l61-100-bz-s26.md` (54 L) | L61–L100 as one fenced block | ✅ block byte-identical to live L61–L100 (1,511 B), so the overlap at L61–L90 matches this window |
| `work-p5-c14-l61-100-bd-s26.md` (106 L) | L61–L100, fenced | ⚠️ block is **display-prefixed** (`61:\t`…): 1,672 B ≠ 1,511 B; stripping the prefix reproduces all 40 live lines exactly |
| `work-p5-c14-l61-100-bp-s26.md` (148 L) | L61–L100 “byte-exact”, no fenced block; a 40-row `| **Ln** | \`content\` |` table | ✅ all 40 table rows match the live lines exactly, so despite the different presentation the quoted text is byte-correct |
| `work-p5-c14-consistency-s26.md:16,31` | this file parses with `criterion: 14`, `overall: PASS`, 4 fixtures each with 5 round docs and 7 checks, all PASS; every listed aggregate and round path exists | ✅ exactly what this capture re-measures; the 7 checks are the 6 value checks plus the flat-field guard described in `work-p5-c14-accuracy-review-prep-s24.md:66,91` |
| `phase5-results/INDEX.md:24` (row 14) | “Phase 4 schema compatible … **PRESENT** … Seven checks from exit-criteria item 14” | ⚠️ observation only, no edit: “Seven checks” is the **per-fixture** count (6 value checks + 1 flat-field guard); the fixture holds 4 × 7 = 28 check objects |
| `plans/phase5-exit-criteria.md:18` | criterion 14 text (no `aggregate` CLI subcommand; seven checks; schema compatibility) | ✅ the fixture's `cli_subcommand_check` and its seven-check shape match the criterion; the script really has no subcommand parser |
| Snapshot copies and manifests | 9,403 B / `8828a0f0…` in both manifests and all three tree copies | ✅ `cmp`-identical and hash-identical |

No record states a different size or hash for this file; the only defects found are the two display-prefixed blocks
(`by` at L25–L60, `bd` at L61–L100), neither of which touches this window's bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `file`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, plus a `.venv/bin/python` pass that byte-split the
  file (`split(b"\n")` → 276 parts, last non-empty), computed per-line chars/bytes/offsets and leading/trailing
  spaces, checked blank-line, tab, CR and non-ASCII censuses, parsed the JSON, enumerated the 4 fixtures × 7 checks ×
  5 round docs, verified all 24 referenced paths, round-tripped the serialisation, inspected the script's
  `add_argument` list, and re-extracted the blocks/tables of the prior c14 reports.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L46–L90 (45 lines,
  1,641 bytes); it was not retyped.
- No build, test, benchmark, CLI `--help`, or git-mutating command was run; the script was read, not executed.

Only `plans/work-p5-c14-l46-90-cm-s26.md` was written. No source, plan, review, decision, evidence or fixture file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l46-90-cm-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:46Z; sizes, hashes, offsets and Git states are capture-time.*
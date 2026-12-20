# WORK — L25–60 verbatim of c14-phase4-schema-fixture.json (s26-BY)

**Task:** quote lines 25–60 verbatim of `phase5-results/c14-phase4-schema-fixture.json`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `ls` and in-memory Python
(`splitlines`, UTF-8 byte counts/code points, `json.loads` context). No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:53:06Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c14-phase4-schema-fixture.json` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **9,403 B** |
| Lines | **276 lines** via `splitlines()`; `wc -l` = **275** — the difference is that the file has **no trailing newline** (last line has no LF); L25–60 is a 36-line interior slice |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git blob / commit / mtime / mode | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` / `dfdef82` / 2026-12-16T18:47:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII); no final newline (not truncated — `json.loads` succeeds; file ends at the closing `}`) |
| Copies | 4 byte-identical copies: the live file plus three snapshot copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L25–60 — verbatim (line number + `|` prefix added only for display)

```
25|        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",
26|        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",
27|        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",
28|        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",
29|        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"
30|      ],
31|      "workload": "short",
32|      "n_round_docs": 5,
33|      "checks": [
34|        {
35|          "check": "accuracy.python.status",
36|          "asserted": "accuracy.python.status == PASS",
37|          "observed": "PASS",
38|          "verdict": "PASS"
39|        },
40|        {
41|          "check": "accuracy.rust.status",
42|          "asserted": "accuracy.rust.status == PASS",
43|          "observed": "PASS",
44|          "verdict": "PASS"
45|        },
46|        {
47|          "check": "accuracy.wrong_fraction_max",
48|          "asserted": "accuracy.wrong_fraction_max == 0.0",
49|          "observed": 0.0,
50|          "verdict": "PASS"
51|        },
52|        {
53|          "check": "accuracy.known_divergences",
54|          "asserted": "accuracy.known_divergences == []",
55|          "observed": [],
56|          "verdict": "PASS"
57|        },
58|        {
59|          "check": "accuracy.python.decode_errors_total",
60|          "asserted": "accuracy.python.decode_errors_total == 0",
```

L25–60 content bytes (UTF-8, excluding LF) sum to **1,295 B**. All 36 lines are pure ASCII with
space indentation only (no tabs). Indentation: the round-doc paths (L25–L29) and the object
braces `{`/`},` (L34/L39/L40/L45/L46/L51/L52/L57/L58) are 8-space; L30–L33 (the `],` close and
the `workload`/`n_round_docs`/`checks` keys) are 6-space; and the check fields
L35–L38/L41–L44/L47–L50/L53–L56/L59–L60 are 10-space. L29 is the last round-doc entry and has
**no trailing comma**; L30 (`      ],`) closes the `round_docs` array.

The slice is part of the first fixture object in the C14 phase-4 schema fixture (the `mac2` /
`short` / postfix aggregate): L25–L29 list five round-doc paths
(`postfix-timing-mac-short-r01.json` … `-r05.json`), L30 closes `round_docs`, L31–L33 give
`"workload": "short"`, `"n_round_docs": 5` and the opening of `"checks": [`. L34–L60 are check
objects, each opening `{` at 8-space indent with 10-space fields (`check`, `asserted`, `observed`,
`verdict`): `accuracy.python.status` (L35–L38, observed `PASS`, verdict `PASS`),
`accuracy.rust.status` (L41–L44, `PASS`/`PASS`), `accuracy.wrong_fraction_max` (L47–L50, observed
`0.0`, `PASS`), `accuracy.known_divergences` (L53–L56, observed `[]`, `PASS`), and the start of
`accuracy.python.decode_errors_total` (L59–L60, with its `asserted` value
`== 0`). Note: the last object is **cut off by the slice boundary** — its `observed`/`verdict` lines
(L61–L62) and closing brace (L63) lie outside L25–60 and are not quoted here.

## Byte-exact verification

A programmatic diff of the 36 quoted lines against the source `splitlines()` confirms **L25–L60 are
byte-exact**, including the five round-doc paths and the no-comma L29, the 6-space `],` at L30, the
8-space object braces and 10-space check fields, the numeric (`0.0`) and array (`[]`) observed
values, and the exact asserted strings. Line count confirmed: `wc -l` = 275 and `splitlines()` = 276
(difference is the missing final newline, not a discrepancy in the quoted slice). Slice content =
1,295 B.

## Consistency with existing reports

- Identity (9,403 B / SHA `8828a0f0…defcb` / MD5 `02e3f82f…0eb889` / blob `dd901da2` / `dfdef82` /
  mtime 2026-12-16T18:47:20Z, plus 276 lines / no final newline) matches
  `review-p5-c14-hash-audit-s24.md:9`, `review-p5-final-evidence-citation-check-fix-s24.md:21`,
  `review-work-p5-c14-fixture-hash-final-census-s24.md:12`, `work-p5-c14-fixture-keys-ao-s26.md:63`
  (276 lines) and `work-p5-c16-truncation-audit-s24.md:95` (no final newline, `json.loads` succeeds —
  not truncation). All four copies are byte-identical.
- Quoted content matches prior line-level quotes: the round-doc path `postfix-timing-mac-short-r01.json`
  (`phase4-exit-audit.md`, `review-work-p5-c14-round-names-s26.md`,
  `review-work-p5-c14-rounddoc-hashes-s26.md`) and the accuracy assertions
  (`accuracy.wrong_fraction_max`, `accuracy.known_divergences` in `phase5-exit-criteria.md` and
  `work-p5-c14-accuracy-assertions-s24.md`). The same exact range is quoted in companion reports
  `work-p5-c14-l25-60-bc-s26.md` and `-bo-s26.md`; adjacent ranges are covered by the `l1-30` and
  `l61-100` reports. No conflicting quote found.
- Context note: this fixture is the C14 phase-4 schema fixture; the quoted slice covers one aggregate's
  round-doc list and the beginning of its `checks` array. This report merely quotes lines; it makes
  no criterion-status claim.

No discrepancy found.

## Verdict

L25–60 of `phase5-results/c14-phase4-schema-fixture.json` are quoted verbatim above and verified
byte-exact. Source file: 276 lines (`wc -l` 275, no final newline) / 9,403 B / SHA-256
`8828a0f0…defcb` (MD5 `02e3f82f…0eb889`) / blob `dd901da2…dd4`, tracked-clean at `dfdef82`, mtime
2026-12-16T18:47:20Z. This was a read-only quote and identity check — no test, build, benchmark or
file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l25-60-by-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

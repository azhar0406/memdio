# WORK — L1–45 verbatim of c14-phase4-schema-fixture.json (s26-IT)

**Task:** quote lines 1–45 verbatim of `phase5-results/c14-phase4-schema-fixture.json`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, byte comparison of copies). No source, test, evidence, plan, decision
or review file was edited; no Git-mutating command; no test, build, benchmark or network run.

**Capture:** 2026-12-17T23:16:30Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cm/-cs/-ct/-cw/-cz/-db/-de/-dh/-dt/-dx/-ec/-ei/-eo/-et/-fd/-fj/-fo/-fu/-fy/-ga/-gh/-gl/-gp/-gv/-gw/-gy/-hc/-he/-hj/-hm/-hn/-hr/-hz/-ib/-id/-ie/-ig/-ih/-ij/-im/-in/-iq`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c14-phase4-schema-fixture.json` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **9,403 B** |
| Lines | **`wc -l` = 275 newlines; `splitlines()` = 276 lines** — the file has no trailing newline and ends mid-structure (last bytes `"PASS"\n}`), so L276 is unterminated; L1–45 is a header slice far from the end and is unaffected by this count discrepancy |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git blob / commit / mtime / mode | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` / `dfdef82` / 2026-12-16T18:47:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, **0 non-ASCII bytes** — pure ASCII JSON |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L1–45 — verbatim (line number + `|` prefix added only for display)

```
1|{
2|  "criterion": 14,
3|  "plan": "plans/phase5-exit-criteria.md",
4|  "cli_subcommand_check": {
5|    "invocation": "python memdio-rs/bench/run_repeats.py --help",
6|    "has_aggregate_subcommand": false,
7|    "options_listed": [
8|      "--host",
9|      "--workload",
10|      "--rounds",
11|      "--seed",
12|      "--gate-dir",
13|      "--workdir",
14|      "--attestation",
15|      "--out",
16|      "--dry-run",
17|      "--selftest"
18|    ],
19|    "verdict": "PASS"
20|  },
21|  "fixtures": [
22|    {
23|      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",
24|      "round_docs": [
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
```

L1–45 content bytes (UTF-8, excluding LF) sum to **1,353 B**. There are no empty lines in the slice.
Indentation (leading spaces): L1 0; L2–L4/L20–L21 2; L5–L7/L18–L19/L22 4; L8–L17/L23–L24/L30–L33 6;
L25–L29/L34/L39–L40/L45 8; L35–L38/L41–L44 10. The `|` prefixes are display-only additions.

The slice is the opening of the C14 Phase-4 schema-fixture JSON: L1 `{`; L2–L3 `criterion: 14` and the
plan path; L4–L20 the `cli_subcommand_check` object (invocation `python memdio-rs/bench/run_repeats.py
--help`, `has_aggregate_subcommand: false`, the 11 listed `--host`/`--workload`/…/`--selftest`
options at L8–L17, and `verdict: PASS`); L21 the `fixtures` array opening; L22–L45 the start of the first
fixture (`aggregate_path` `phase4-results/mac2/results/short/postfix-parity-mac.json`, `workload: short`,
`n_round_docs: 5`, five `phase4-results/mac2/...` round-doc paths at L25–L29, and the beginning of the
`checks` array with the `accuracy.python.status` and `accuracy.rust.status` checks, each asserted
`== PASS`, observed `PASS`, verdict `PASS`). L46–L276 are outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 45 quoted lines against the source `splitlines()` confirms **L1–L45 are
byte-exact**, including the JSON braces/brackets, the exact indentation at each level, the quoted paths
and values, the 11 option strings (L8–L17), the five round-doc paths (L25–L29) and the `accuracy.*`
check objects (L34–L45). Line count confirmed two ways for the whole file: `wc -l` = 275 (newlines) and
`splitlines()` = 276 (unterminated final line). Slice content = 1,353 B. All four copies are byte-identical
(whole file).

## Consistency with existing reports

- Identity (9,403 B / `wc -l` 275 = `splitlines()` 276 unterminated / SHA `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` / MD5 `02e3f82f70c7dc30296e0f759c0eb889` /
  blob `dd901da2e0b2493b88a89f1dae1aac176a555dd4` / `dfdef82` / mtime 2026-12-16T18:47:20Z) matches `review-p5-c14-hash-audit-s24.md:9`,
  `review-work-p5-c14-consistency-s26.md:15`, `review-work-p5-ev-c14-identity-s26.md:20`,
  `review-work-p5-c14-fixture-hash-final-census-s24.md:12`,
  `review-work-p5-c14-round-consistency-fix-s25.md:19`, `review-work-p5-c14-round-consistency-s25.md:10`,
  `review-p5-final-evidence-citation-check-fix-s24.md:21`, and the earlier exact-range reports
  `work-p5-c14-l1-45-cm/cs/ct/cw/cz/db/de/dh/dt/dx/ec/ei/eo/et/fd/fj/fo/fu/fy/ga/gh/gl/gp/gv/gw/gy/hc/he/hj/hm/hn/hr/hz/ib/id/ie/ig/ih/ij/im/in/iq-s26.md`.
- Quoted content matches prior line-level quotes of this opening (criterion 14, `cli_subcommand_check`
  with PASS verdict, the fixtures array and first fixture with its checks) in those companions. No
  conflicting quote found.
- Context note (quoted as recorded metadata only): the file records `criterion: 14` with PASS verdicts;
  this report quotes only L1–45 and makes no criterion-status claim of its own. The noted historical
  hash discrepancy in `review-work-p5-c14-fixture-hash-final-census-s24.md:12` concerns a different
  digest attributed to a C12 record, not this file's identity.

No discrepancy found.

## Verdict

L1–45 of `phase5-results/c14-phase4-schema-fixture.json` are quoted verbatim above and verified
byte-exact. Source file: 9,403 B / `wc -l` 275 (276 `splitlines()` lines, unterminated final line) /
SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` (MD5 `02e3f82f70c7dc30296e0f759c0eb889`) / blob `dd901da2e0b2493b88a89f1dae1aac176a555dd4`, tracked-clean at `dfdef82`, mtime
2026-12-16T18:47:20Z. This was a read-only quote and identity check — no test, build, benchmark,
network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l1-45-it-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

# WORK — L1–45 verbatim of c14-phase4-schema-fixture.json (s26-CS)

**Task:** quote lines 1–45 verbatim of `phase5-results/c14-phase4-schema-fixture.json`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the JSON records results of tests/benchmarks but nothing was re-executed here).

**Capture:** 2026-12-17T20:08:32Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as task `-cm`;
the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c14-phase4-schema-fixture.json` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **9,403 B** |
| Lines | **`wc -l` = 275 newlines; `splitlines()` = 276 lines** — the final line (L276) is unterminated (no trailing newline). L1–45 is a header slice at the file start, unaffected by this count discrepancy. |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| MD5 | `02e3f82f70c7dc30296e0f759c0eb889` |
| Git blob / commit / mtime / mode | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` / `dfdef82` / 2026-12-16T18:47:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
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

L1–45 content bytes (UTF-8, excluding LF) sum to **1,353 B**. The slice is pure ASCII JSON;
indentation is preserved exactly (L1 at 0; L2/L3/L4/L20/L21 at 2; L5/L6/L7/L18/L19/L22 at 4;
L8–L17/L23/L24/L30–L33 at 6; L25–L29/L34/L39/L40/L45 at 8; L35–L38/L41–L44 at 10 spaces). The
`|` prefixes are display-only additions.

The slice is the top-level header and the start of the first fixture of the C14 Phase-4 schema
fixture: L1–L3 open the object with `criterion: 14` and `plan: plans/phase5-exit-criteria.md`; L4–L20
the `cli_subcommand_check` block (invocation `python memdio-rs/bench/run_repeats.py --help`,
`has_aggregate_subcommand: false`, the 10-item `options_listed` array L8–L17, and `verdict: "PASS"` at
L19); L21 opens `fixtures`; L22–L45 the first fixture (mac2/short workload: `aggregate_path`
`phase4-results/mac2/results/short/postfix-parity-mac.json`, five `round_docs` r01–r05,
`workload: "short"`, `n_round_docs: 5`, `checks` array opening with two complete check objects —
`accuracy.python.status` L35–L38 and `accuracy.rust.status` L41–L44, each `observed`/`verdict:
"PASS"`). L46 onward (the rest of the checks and remaining fixtures) and the unterminated tail are
outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 45 quoted lines against the source `splitlines()` confirms **L1–L45 are
byte-exact**, including the nested JSON indentation (0/2/4/6/10 spaces), the exact invocation and
option strings, the 10 `options_listed` items, the five r01–r05 round-doc paths, and the check /
asserted / observed / verdict fields. Line count confirmed two ways: `wc -l` = 275 (newlines) and
`splitlines()` = 276 (unterminated final line). Slice content = 1,353 B. All four copies are
byte-identical.

## Consistency with existing reports

- Identity (9,403 B / `wc -l` 275 = 275 terminated + 1 unterminated L276 / SHA `8828a0f0…defcb` /
  MD5 `02e3f82f…b889` / blob `dd901da2` / `dfdef82` / mtime 2026-12-16T18:47:20Z) matches
  `review-p5-c14-hash-audit-s24.md:9`, `review-work-p5-c14-fixture-hash-final-census-s24.md:12`,
  `review-work-p5-final-evidence-citation-check-fix-s24.md:21`,
  `review-work-p5-ev-c14-identity-s26.md:20`, `review-work-p5-c14-consistency-s26.md:15`,
  `review-work-p5-c14-round-consistency-s25.md:10`, `work-p5-c14-aggregate-facts-s26.md:59`, and the
  earlier exact-range report `work-p5-c14-l1-45-cm-s26.md` plus the same-file `-cn` (L91–135) report.
- Quoted content matches prior line-level quotes of this header (the `criterion`/`plan` fields,
  `cli_subcommand_check` PASS, the options list and first fixture are quoted/cited in the `-cm`
  companion and in `review-work-p5-c14-consistency-s26.md:15` and
  `review-work-p5-c14-round-consistency-fix-s25.md:19`). No conflicting quote found.
- Context note: C14 is the Phase-4 schema fixture evidence (`criterion: 14`, `overall: PASS`,
  `cli_subcommand_check` PASS, four fixtures with seven PASS checks each); this slice is its header
  and first-fixture opening. This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–45 of `phase5-results/c14-phase4-schema-fixture.json` are quoted verbatim above and verified
byte-exact. Source file: 9,403 B / `wc -l` 275 (275 newline-terminated lines + 1 unterminated L276,
`splitlines()` = 276) / SHA-256 `8828a0f0…defcb` (MD5 `02e3f82f…b889`) / blob `dd901da2…dd4`,
tracked-clean at `dfdef82`, mtime 2026-12-16T18:47:20Z. This was a read-only quote and identity check
— no test, build, benchmark, network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l1-45-cs-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

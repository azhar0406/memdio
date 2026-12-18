# WORK — L1–40 verbatim of c16-divergence-review.md (s26-JT)

**Task:** quote lines 1–40 verbatim of `phase5-results/c16-divergence-review.md`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run.

**Capture:** 2026-12-17T23:43:07Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks `-bl/-cm/-cw/-db/-de/-dh/-dt/-dx/-ec/-ei/-eo/-et/-facts-ba/-fd/-fl/-fo/-fu/-fy/-gc/-gh/-gl/-gp/-gr/-gw/-gy/-he/-hm/-hn/-hr/-hx/-hz/-ib/-ie/-ig/-ih/-ij/-im/-in/-iq/-it/-iv/-ja/-je/-jf/-jk/-jq`; the
live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c16-divergence-review.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **15,496 B** |
| Lines | **`wc -l` = 243 newlines; `splitlines()` = 244 lines** — no trailing newline, so L244 is unterminated (last line: `` `memdia-rs/src/lib.rs:641-735` (`#[ ``); L1–40 is the head slice, unaffected by this count distinction |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 | `254e44a34d997bb437710ac6a0c842df` |
| Git blob / commit / mtime / mode | `5c941869a5bed11544ccabb68090d2b9f5bef388` / `dfdef82` / 2026-12-17T04:28:24Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 232 non-ASCII bytes across the whole file (em/en dashes, middle dots, section signs, prime, superscript-eight, arrow, multiplication sign, Greek alpha, greater-or-equal); this slice has 23 non-ASCII characters = 64 bytes |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies |

## L1–40 — verbatim (line number + `|` prefix added only for display)

```
1|# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native
2|
3|Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)
4|Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or
5|unapproved exception remains. Proof: record manual code-path review and confirm every
6|intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5
7|evidence. Local-only."
8|
9|Mode: read-only. The only file this task creates is this one
10|(`phase5-results/c16-divergence-review.md`).
11|
12|## Governing rulings consulted
13|
14|| Entry | ruling / decision | What it fixes |
15||---|---|---|
16|| `decisions.md:127–142` — **Ruling B** (vote `v1797096405`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |
17|| `decisions.md:144–156` — **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend `flate2` (`"zlib"`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |
18|| `decisions.md:158–162` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: `tests/test_*parity*.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`; `tests/test_rust_dsp_cross_language.py` out of scope (its `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |
19|| `PARITY.md` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |
20|| `plans/phase5-exception-ledger.md` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |
21|
22|Rulings the task explicitly named — **A** (full byte parity, no exception, H7+H8
23|authorized), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to
24|encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with
25|the above. No other approved-deviation entry exists in `decisions.md` that touches codec
26|parity.
27|
28|## Deviation register
29|
30|Status legend: **APPROVED** = has an approved `decisions.md` entry; **STALE-CLOSED** =
31|was an open deviation, now demonstrably closed in the shipped code (ledger not yet
32|updated to say so — a bookkeeping fix, not a parity gap); **UNDOCUMENTED-DEVIATION** =
33|intentional, load-bearing cross-backend behavior difference with **no** `decisions.md`
34|entry and **no** Phase-5-evidence record. The last category is what criterion-16 forbids.
35|
36|---
37|
38|### D1 — MEM3 signal: Rust `encode()` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**
39|
40|**What the code does.**
```

L1–40 content bytes (UTF-8, excluding LF) sum to **3,029 B**. All 40 lines are at column 0 (no
leading spaces) and none carries trailing whitespace. Empty lines: L2, L8, L11, L13, L21, L27, L29,
L35, L37, L39. The `|` prefixes are display-only additions.

The slice is the head of the criterion-16 divergence-review record: L1 the `#` H1 title (em dash
— between `CRITERION-16 DIVERGENCE REVIEW` and `Python fallback vs Rust native`); L2 blank; L3 the
date/repo/branch metadata line (two middle dots · as separators, HEAD `c1ec536`); L4–L7 the
criterion-16 quotation wrapped across five lines (L4 carries an em dash after `item 16`); L8 blank;
L9–L10 the "Mode" note; L11 blank; L12 the `## Governing rulings consulted` heading; L13 blank; L14–L20
the ruling table (L14 header, L15 separator, L16–L20 five data rows — en dashes – in the
`decisions.md` line ranges on L16/L17/L18/L20, em dashes introducing each ruling on L16/L17/L18, section
signs § on L19 (`§1.2`/`§1.3`), and L20's `E1–E5` en dash); L21 blank; L22–L26 a prose paragraph
naming rulings A/B/S6-R3 (em dashes on L22 and L24, section sign § on L24 `§1.4`); L27 blank; L28
the `## Deviation register` heading; L29 blank; L30–L34 the status-legend paragraph (em dash on L32 in
`say so — a bookkeeping fix`); L35 blank; L36 a `---` thematic break; L37 blank; L38 the `### D1` H3
deviation heading (two em dashes); L39 blank; L40 the opening `**What the code does.**` bullet for D1.
L41–L244 are outside this slice and are not quoted here.

### Non-ASCII inventory (slice L1–40)

| Code point | Name | Count in slice | Lines |
|---|---|---|---|
| U+2014 | EM DASH — | 11 | L1, L4, L16 (x2), L17, L18, L22, L24, L32, L38 (x2) |
| U+2013 | EN DASH – | 7 | L16, L17, L18, L19 (x3), L20 |
| U+00B7 | MIDDLE DOT · | 2 | L3 (x2) |
| U+00A7 | SECTION SIGN § | 3 | L19 (x2), L24 |

Total: 23 non-ASCII characters = 64 UTF-8 bytes in the slice (whole file: 232 non-ASCII bytes). No
other non-ASCII code point occurs in L1–L40 (the multiplication sign, Greek alpha, prime,
superscript-eight, rightwards arrow and greater-or-equal sign occur only later in the file, outside
this slice).

## Byte-exact verification

A programmatic diff of all 40 quoted lines against the source `splitlines()` confirms **L1–L40 are
byte-exact**, including the H1 title, the metadata line, the five-line criterion quotation, the table
header/separator and five data rows, the two prose paragraphs, the headings and the D1 opening — and in
particular every non-ASCII character (em/en dashes, middle dots and section signs at the line positions
listed above). Empty lines and column-0 indentation are preserved. Line count confirmed two ways for
the whole file: `wc -l` = 243 (newlines) and `splitlines()` = 244 (the final L244 is unterminated). Slice
content = 3,029 B (23 non-ASCII characters = 64 bytes). All four copies are byte-identical (whole
file).

## Consistency with existing reports

- Identity (15,496 B / `wc -l` 243 = `splitlines()` 244 unterminated / SHA `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` / MD5 `254e44a34d997bb437710ac6a0c842df` /
  blob `5c941869a5bed11544ccabb68090d2b9f5bef388` / `dfdef82` / mtime 04:28:24Z) matches
  `review-p5-c16-truncation-audit-s24.md:8/9`,
  `phase5-c16-truncation-companion-draft-fix-s24.md:50`,
  `phase5-c16-truncation-companion-draft-s24.md:30`,
  `review-p5-final-evidence-citation-check-s24.md:7`, and the earlier exact-range reports
  `work-p5-c16-l1-40-bl/cm/cw/db/de/dh/dt/dx/ec/ei/eo/et/facts-ba/fd/fl/fo/fu/fy/gc/gh/gl/gp/gr/gw/gy/he/hm/hn/hr/hx/hz/ib/ie/ig/ih/ij/im/in/iq/it/iv/ja/je/jf/jk/jq-s26.md`.
- Quoted content matches the DT companion's raw verbatim block (verified byte-identical to source L1–40)
  and prior line-level quotes of this head. Minor discrepancy checked and resolved: the DT companion's
  prose non-ASCII inventory attributes an em dash to L20, but L20 carries only a single en dash
  (`E1–E5`); the authoritative per-character scan above shows no em dash on L20. The quoted bytes are
  unaffected.
- Context note (quoted as recorded metadata only): existing reports document that this file is
  truncated mid-line at L244 (after the D5 heading) and is assessed as incomplete/pending in the
  criterion-16 review. This report quotes only L1–40 and makes no criterion-status claim.

No discrepancy found in the quoted bytes.

## Verdict

L1–40 of `phase5-results/c16-divergence-review.md` are quoted verbatim above and verified byte-exact
(40-line head slice, 3,029 B content). Source file: 15,496 B / `wc -l` 243 (244 `splitlines()`
lines, unterminated L244) / SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` (MD5 `254e44a34d997bb437710ac6a0c842df`) / blob `5c941869a5bed11544ccabb68090d2b9f5bef388`, tracked-clean at
`dfdef82`, mtime 2026-12-17T04:28:24Z. This was a read-only quote and identity check — no test, build,
benchmark, network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l1-40-jt-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

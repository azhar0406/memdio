# WORK — L1–20 verbatim of c16-divergence-review.md (s26-CF)

**Task:** quote lines 1–20 verbatim of `phase5-results/c16-divergence-review.md`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, Unicode code-point inspection). No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no test, build, benchmark or network
run.

**Capture:** 2026-12-17T19:30:59Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as task `-bq`;
the source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c16-divergence-review.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **15,496 B** |
| Lines | **`wc -l` = 243 newlines; `splitlines()` = 244 lines** — the final line (L244) is unterminated (file does not end in a newline). L1–20 is an interior slice, unaffected by this count discrepancy. |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 | `254e44a34d997bb437710ac6a0c842df` |
| Git blob / commit / mtime / mode | `5c941869a5bed11544ccabb68090d2b9f5bef388` / `dfdef82` / 2026-12-17T04:28:24Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 232 non-ASCII bytes across the whole file |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L1–20 — verbatim (line number + `|` prefix added only for display)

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
```

L1–20 content bytes (UTF-8, excluding LF) sum to **2,060 B**. L2, L8, L11 and L13 are empty; every
non-empty line is at column 0. The `|` prefixes are display-only additions.

The non-ASCII characters in this slice are all preserved byte-exact: L1 and L4 each have an em dash
(U+2014); L3 has two middle dots (U+00B7); L16 has an en dash (U+2013, in `127–142`) plus two em
dashes; L17 and L18 each have one en dash and one em dash; L19 has two section signs (U+00A7) and
three en dashes; L20 has one en dash.

The slice is the document's front matter and the opening of the **Governing rulings consulted**
table: L1 the title; L3 the Date/Repo/Branch line (recording HEAD `c1ec536`); L4–L7 the quoted
criterion-16 text from `plans/phase5-exit-criteria.md`; L9–L10 the read-only mode note; L12 the
`## Governing rulings consulted` heading; L14 the table header row and L15 its separator; L16–L20
the first five data rows — **Ruling B** (`decisions.md:127–142`), **Ruling A / H7–H8**
(`decisions.md:144–156`), the 2026-12-13 supervisor decision (`decisions.md:158–162`),
`PARITY.md` §1.2/§1.3 (N1–N5), and the Phase-5 exception ledger (`E1–E5`). Table cell contents are
copied verbatim, including the embedded `|` separators.

## Byte-exact verification

A programmatic diff of the 20 quoted lines against the source `splitlines()` confirms **L1–L20 are
byte-exact**, including the empty lines, the non-ASCII punctuation listed above, the exact vote IDs
(`v1797096405`, `v1797096661`) and decision line references, and the full table-cell text. Line
count confirmed two ways: `wc -l` = 243 (newlines) and `splitlines()` = 244 (unterminated final
line). Slice content = 2,060 B.

## Consistency with existing reports

- Identity (15,496 B / `wc -l` 243 = 243 terminated + 1 unterminated L244 / SHA `f8c77bdc…c1da` /
  MD5 `254e44a3…2df` / blob `5c941869…388` / `dfdef82` / mtime 04:28:24Z) matches
  `review-p5-c16-truncation-audit-s24.md:8-9`, `phase5-c16-truncation-companion-draft-fix-s24.md:50`,
  `phase5-c16-truncation-companion-draft-s24.md:30`, `review-p5-c16-completion-plan-s24.md:9`,
  `review-phase5-c16-truncation-companion-draft-s24.md:12`, and the prior exact-range C16 L1–20
  reports `work-p5-c16-l1-20-bh/bk/bq/bx-s26.md` (`-bq` is the directly earlier capture). All four
  copies are byte-identical.
- Quoted content matches the earlier `-bq` capture (title, Date line, criterion quote, five ruling
  rows). No conflicting quote found. Note: this report records both line-count conventions precisely
  (243 newlines / 244 splitlines) rather than the bare "243 lines" used elsewhere.
- Context note: this is the criterion-16 divergence review (truncated original, ending mid-line at
  L244 just after the D5 heading). This report merely quotes L1–20; it makes no criterion-status
  claim about the review's completeness.

No discrepancy found.

## Verdict

L1–20 of `phase5-results/c16-divergence-review.md` are quoted verbatim above and verified byte-exact.
Source file: 15,496 B / `wc -l` 243 (243 newline-terminated lines + 1 unterminated L244,
`splitlines()` = 244) / SHA-256 `f8c77bdc…c1da` (MD5 `254e44a3…2df`) / blob `5c941869…388`,
tracked-clean at `dfdef82`, mtime 2026-12-17T04:28:24Z. This was a read-only quote and identity check
— no test, build, benchmark, network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l1-20-cf-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

# WORK — L1–40 verbatim of c16-divergence-review.md (s26-DB)

**Task:** quote lines 1–40 verbatim of `phase5-results/c16-divergence-review.md`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run.

**Capture:** 2026-12-17T20:48:15Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-bl/-cm/-cw`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c16-divergence-review.md` (the truncated original) |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **15,496 B** |
| Lines | **`wc -l` = 243 newlines; `splitlines()` = 244 lines** — the final line (L244) is unterminated (ends mid-line after the D5 heading with ``#[``); L1–40 is a header slice far from the truncation point, unaffected by this count discrepancy |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 | `254e44a34d997bb437710ac6a0c842df` |
| Git blob / commit / mtime / mode | `5c941869a5bed11544ccabb68090d2b9f5bef388` / `dfdef82` / 2026-12-17T04:28:24Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 232 non-ASCII bytes across the whole file, of which 64 bytes (23 non-ASCII characters) are in this slice — em dash (U+2014), en dash (U+2013), middle dot (U+00B7) and section sign (U+00A7), all preserved byte-exact |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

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

L1–40 content bytes (UTF-8, excluding LF) sum to **3,029 B**. Empty lines: L2, L8, L11, L13,
L21, L27, L29, L35, L37, L39; all other lines are at column 0. The `|` prefixes are display-only
additions.

Non-ASCII characters in this slice (23 characters / 64 bytes):
11 em dashes (U+2014), 7 en dashes (U+2013), 3 section signs
(U+00A7) and 2 middle dots (U+00B7). By line: L1 em dash (title); L3 middle dots
(`2026-12-17 · Repo … · Branch …`); L4 em dash; L16–L18 em and en dashes (decision line ranges
`127–142`, `144–156`, `158–162`); L19 section signs and en dash (`§1.2 / §1.3 (N1–N5)`); L20 en
dash (`E1–E5`); L22/L24 em dashes; L24 section sign (`§1.4`); L32 em dash; L38 em dash (D1 heading).
All are preserved byte-exact.

The slice is the front matter of the C16 divergence review: L1 title; L3 date/repo/branch/HEAD `c1ec536`;
L4–L7 the criterion-16 quote; L9–L10 the read-only mode note; L12–L20 the "Governing rulings consulted"
table (Ruling B `v1797096405`, Ruling A `v1797096661` H7/H8, the 2026-12-13 supervisor decision on
criterion-9 grep scope, `PARITY.md` §1.2/§1.3, and the exception ledger E1–E5); L22–L26 the consistency
conclusion that the named rulings A/B/S6/R3 are consistent and no other approved-deviation entry in
`decisions.md` touches codec parity; L28–L40 the start of the "Deviation register", including the D1
heading at L38. L41–L244 (the rest of the review, ending truncated at L244) are outside this slice and
are not quoted here.

## Byte-exact verification

A programmatic diff of the 40 quoted lines against the source `splitlines()` confirms **L1–L40 are
byte-exact**, including the em/en dashes, middle dots and section signs listed above, the backticked
paths and vote IDs, the full markdown table rows (L16–L20), and the empty lines. Line count confirmed
two ways for the whole file: `wc -l` = 243 (newlines) and `splitlines()` = 244 (unterminated final
line). Slice content = 3,029 B (64 non-ASCII bytes / 23 non-ASCII characters). All four copies
are byte-identical (whole file).

## Consistency with existing reports

- Identity (15,496 B / `wc -l` 243 = 243 terminated + 1 unterminated L244 / SHA `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` /
  MD5 `254e44a34d997bb437710ac6a0c842df` / blob `5c941869a5bed11544ccabb68090d2b9f5bef388` / `dfdef82` / mtime 04:28:24Z) matches
  `phase5-c16-truncation-companion-draft-fix-s24.md:50`,
  `review-p5-c16-truncation-audit-s24.md:8–9`, `review-p5-c16-completion-plan-s24.md:9`,
  `review-p5-final-evidence-citation-check-s24.md:7`, and the earlier exact-range reports
  `work-p5-c16-l1-40-bl/cm/cw-s26.md` plus the `facts-ba` companion.
- Quoted content matches prior line-level quotes of this front matter (title, criterion quote, the
  governing-rulings table and the deviation-register opening) in the `-bl/-cm/-cw` companions. No
  conflicting quote found.
- Context note (truncation, quoted as recorded metadata only): this file is the truncated original —
  it ends mid-line after the D5 heading at L244, so C16 completeness is pending (no completed D5
  analysis/verdict). This report quotes only L1–L40, far from the truncation, and makes no
  completeness or criterion-status claim of its own.

No discrepancy found.

## Verdict

L1–40 of `phase5-results/c16-divergence-review.md` are quoted verbatim above and verified byte-exact.
Source file: 15,496 B / `wc -l` 243 (243 newline-terminated lines + 1 unterminated L244,
`splitlines()` = 244) / SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` (MD5 `254e44a34d997bb437710ac6a0c842df`) / blob `5c941869a5bed11544ccabb68090d2b9f5bef388`,
tracked-clean at `dfdef82`, mtime 2026-12-17T04:28:24Z. This was a read-only quote and identity check
— no test, build, benchmark, network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l1-40-db-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

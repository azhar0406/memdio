# P5-C16-L1-40-LL-S26 — Lines 1–40 (verbatim) of `c16-divergence-review.md`

**Task:** Quote lines 1–40 of `phase5-results/c16-divergence-review.md` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18T00:29:15Z (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`. At verify time
the tracked changes were ` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent
agent / pre-existing; this read-only task touched only the report file). The same range was quoted
earlier as tasks `-bl/cm/cw/db/de/dh/dt/dx/ec/ei/eo/et/facts-ba/fd/fl/fo/fu/fy/gc/gh/gl/gp/gr/gw/gy/he/hm/hn/hr/hx/hz/ib/ie/ig/ih/ij/im/in/iq/it/iv/ja/je/jf/jk/jq/jt/ka/kd/kf/kh/kj/kl/kn/ko/kr/ks/kw/lf/lg/lh/li/lj/lk`; the live source file is unchanged.

## Verdict

The file is **243 lines / 15,496 bytes**, SHA-256 `f8c77bdc…c1da`, tracked and clean (HEAD blob
`5c941869…`). Lines 1–40 (40 lines) are the **head** of the criterion-16 divergence-review record.
Line 1 is the `#` title (`CRITERION-16 DIVERGENCE REVIEW`); line 2 blank. Lines 3–7 are the metadata +
criterion-quotation block: line 3 the date/repo/branch line (carrying two middle dots · U+00B7 as
separators), lines 4–7 the criterion-16 quotation wrapped across five lines (line 4 carries an em dash
— U+2014). Line 8 blank; lines 9–10 the "Mode" note; line 11 blank; line 12 the
`## Governing rulings consulted` heading; line 13 blank; lines 14–20 the ruling table (header on 14,
rule separators on 15, and five data rows on 16–20); line 21 blank; lines 22–26 a prose paragraph
referencing rulings A/B/S6-R3 (lines 22 and 24 carry an em dash, line 24 a section sign §); line 27
blank; line 28 the `## Deviation register` heading; line 29 blank; lines 30–34 the status-legend
paragraph (line 32 carries an em dash); line 35 blank; line 36 a `---` thematic break; line 37 blank;
and line 38 the `### D1` deviation heading (carrying two em dashes). Lines 39–40 are blank and the
opening of D1's "What the code does" bullet. The window is **not pure ASCII**: it carries em dashes
(U+2014), en dashes (U+2013), middle dots (U+00B7), and section signs (U+00A7). No line carries
trailing whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| Lines (`wc -l`) | 243 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c16-divergence-review.md` | 243 |
| Bytes | `wc -c c16-divergence-review.md` | 15,496 |
| SHA-256 | `sha256sum c16-divergence-review.md` | `f8c77bdc…c1da` |

## Lines 1–40 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` |
| 2 | `` |
| 3 | `Date: 2026-12-17 · Repo: \`/home/node/work/memdio\` · Branch \`phase5-parity\` (HEAD \`c1ec536\`)` |
| 4 | `Criterion: \`plans/phase5-exit-criteria.md\` item 16 — "No divergent shipped path or` |
| 5 | `unapproved exception remains. Proof: record manual code-path review and confirm every` |
| 6 | `intentional deviation has an approved entry in \`decisions.md\` and is recorded in Phase 5` |
| 7 | `evidence. Local-only."` |
| 8 | `` |
| 9 | `Mode: read-only. The only file this task creates is this one` |
| 10 | `(\`phase5-results/c16-divergence-review.md\`).` |
| 11 | `` |
| 12 | `## Governing rulings consulted` |
| 13 | `` |
| 14 | `| Entry | ruling / decision | What it fixes |` |
| 15 | `|---|---|---|` |
| 16 | `| \`decisions.md:127–142\` — **Ruling B** (vote \`v1797096405\`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |` |
| 17 | `| \`decisions.md:144–156\` — **Ruling A** (vote \`v1797096661\`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend \`flate2\` (\`"zlib"\`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |` |
| 18 | `| \`decisions.md:158–162\` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: \`tests/test_*parity*.py\`, \`test_codec_parity_matrix.py\`, \`test_codec_determinism.py\`, \`memdio-rs/tests/byte_parity.rs\`; \`tests/test_rust_dsp_cross_language.py\` out of scope (its \`abs(denom) > 1e-10\` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |` |
| 19 | `| \`PARITY.md\` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |` |
| 20 | `| \`plans/phase5-exception-ledger.md\` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |` |
| 21 | `` |
| 22 | `Rulings the task explicitly named — **A** (full byte parity, no exception, H7+H8` |
| 23 | `authorized), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to` |
| 24 | `encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with` |
| 25 | `the above. No other approved-deviation entry exists in \`decisions.md\` that touches codec` |
| 26 | `parity.` |
| 27 | `` |
| 28 | `## Deviation register` |
| 29 | `` |
| 30 | `Status legend: **APPROVED** = has an approved \`decisions.md\` entry; **STALE-CLOSED** =` |
| 31 | `was an open deviation, now demonstrably closed in the shipped code (ledger not yet` |
| 32 | `updated to say so — a bookkeeping fix, not a parity gap); **UNDOCUMENTED-DEVIATION** =` |
| 33 | `intentional, load-bearing cross-backend behavior difference with **no** \`decisions.md\`` |
| 34 | `entry and **no** Phase-5-evidence record. The last category is what criterion-16 forbids.` |
| 35 | `` |
| 36 | `---` |
| 37 | `` |
| 38 | `### D1 — MEM3 signal: Rust \`encode()\` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**` |
| 39 | `` |
| 40 | `**What the code does.**` |

Raw verbatim (no prefix):

```
# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native

Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)
Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or
unapproved exception remains. Proof: record manual code-path review and confirm every
intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5
evidence. Local-only."

Mode: read-only. The only file this task creates is this one
(`phase5-results/c16-divergence-review.md`).

## Governing rulings consulted

| Entry | ruling / decision | What it fixes |
|---|---|---|
| `decisions.md:127–142` — **Ruling B** (vote `v1797096405`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |
| `decisions.md:144–156` — **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend `flate2` (`"zlib"`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |
| `decisions.md:158–162` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: `tests/test_*parity*.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`; `tests/test_rust_dsp_cross_language.py` out of scope (its `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |
| `PARITY.md` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |
| `plans/phase5-exception-ledger.md` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |

Rulings the task explicitly named — **A** (full byte parity, no exception, H7+H8
authorized), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to
encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with
the above. No other approved-deviation entry exists in `decisions.md` that touches codec
parity.

## Deviation register

Status legend: **APPROVED** = has an approved `decisions.md` entry; **STALE-CLOSED** =
was an open deviation, now demonstrably closed in the shipped code (ledger not yet
updated to say so — a bookkeeping fix, not a parity gap); **UNDOCUMENTED-DEVIATION** =
intentional, load-bearing cross-backend behavior difference with **no** `decisions.md`
entry and **no** Phase-5-evidence record. The last category is what criterion-16 forbids.

---

### D1 — MEM3 signal: Rust `encode()` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**

**What the code does.**
```

## Notes on the window

- **Line 1** — the `#` H1 title; between `CRITERION-16 DIVERGENCE REVIEW` and `Python fallback vs Rust
  native` sits an em dash (—, U+2014).
- **Line 3** — the metadata line: `Date: 2026-12-17` then a middle dot (·, U+00B7), the `/home/node/work/memdio`
  repo path in backticks, another middle dot, and the branch `phase5-parity` (HEAD `c1ec536`).
- **Lines 4–7** — the criterion-16 quotation, wrapped across five lines; line 4 carries an em dash
  after `item 16`.
- **Lines 14–20** — the ruling table. Line 14 is the header (`| Entry | ruling / decision | What it fixes |`);
  line 15 the separator row (`|---|---|---|`); lines 16–20 the five data rows. Non-ASCII in the table:
  en dashes (–) in the `decisions.md` ranges on lines 16 (`127–142`), 17 (`144–156`), 18 (`158–162`),
  20 (`E1–E5`); em dashes (—) introducing each ruling on lines 16–18 and 20; section signs (§) on line
  19 (`§1.2`/`§1.3`); and three en dashes on line 19 (`N1–N5`, `S1–S7`).
- **Lines 22–26** — the paragraph naming rulings A/B/S6-R3. Line 22 opens with an em dash; line 24
  carries a section sign (§1.4) and an em dash before `are all consistent with`.
- **Lines 30–34** — the status-legend paragraph. Line 32 carries an em dash in `say so — a bookkeeping
  fix`.
- **Line 36** — the `---` thematic break.
- **Line 38** — the `### D1` H3 deviation heading; it carries two em dashes (before `MEM3 signal` and
  before `**UNDOCUMENTED-DEVIATION**`).
- **Line 40** — the opening `**What the code does.**` bullet for D1.
- No line carries trailing whitespace (confirmed via `cat -A`; grep for `[ \t]+$` over the window
  returned nothing).

## Non-ASCII inventory (window L1–40)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 1, 4, 16, 17, 18, 20, 22, 24, 32, 38 (×2) |
| U+2013 | EN DASH `–` | 16, 17, 18, 19 (×3), 20 |
| U+00B7 | MIDDLE DOT `·` | 3 (×2) |
| U+00A7 | SECTION SIGN `§` | 19 (×2), 24 |

Under `cat -A` the em dash renders as `M-bM-^@M-^T` (UTF-8 E2 80 94), the en dash as `M-bM-^@M-^S` (UTF-8
E2 80 93), the middle dot as `M-bM-7` (UTF-8 C2 B7), and the section sign as `M-bM-^KM-^G` (UTF-8 E2 87 A7).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–40 of `c16-divergence-review.md` (15,496 B / 243 L, tracked and clean, blob `5c941869…`) are
quoted verbatim above. This 40-line window is the head of the criterion-16 divergence-review record:
the H1 title, the date/repo/branch metadata line, the five-line criterion-16 quotation, the "Mode"
note, the `## Governing rulings consulted` heading with its five-row ruling table, the paragraph naming
rulings A/B/S6-R3, the `## Deviation register` heading with its status-legend paragraph, a `---`
thematic break, and the opening of deviation D1. The window is rich in punctuation: em dashes (U+2014),
en dashes (U+2013), middle dots (U+00B7), and section signs (U+00A7), with no trailing whitespace.


## Consistency with existing reports

- Identity (243 `wc -l` lines / 244 `splitlines()` with unterminated L244 / 15,496 B / SHA-256
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` / blob
  `5c941869a5bed11544ccabb68090d2b9f5bef388` / `dfdef82` / mtime 2026-12-17T04:28:24Z) matches the
  earlier exact-range reports `work-p5-c16-l1-40-bl/cm/cw/db/de/dh/dt/dx/ec/ei/eo/et/facts-ba/fd/fl/fo/fu/fy/gc/gh/gl/gp/gr/gw/gy/he/hm/hn/hr/hx/hz/ib/ie/ig/ih/ij/im/in/iq/it/iv/ja/je/jf/jk/jq/jt/ka/kd/kf/kh/kj/kl/kn/ko/kr/ks/kw/lf/lg/lh/li/lj/lk-s26.md`, and the quoted content matches their
  line-level and raw verbatim quotes of this window. No conflicting quote found. Reports in this family
  whose block was not byte-exact were not used as a template; the byte-exact KN report was used instead.
- This is a read-only quote of recorded review text; no criterion-status claim is made.

No discrepancy found in the quoted bytes.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l1-40-ll-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

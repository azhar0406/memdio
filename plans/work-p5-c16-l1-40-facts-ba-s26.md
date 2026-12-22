# P5-C16-L1-40-FACTS-BA-S26 — verbatim L1–40 of c16-divergence-review.md

**Task:** Quote lines 1–40 of `phase5-results/c16-divergence-review.md` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| **Lines (`wc -l`)** | **243** |
| **Bytes (`wc -c`)** | **15,496 B** |
| **SHA-256** | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| SHA-256 (16-prefix) | `f8c77bdc7f50f5ba` |
| Git | tracked, clean |
| Final byte | **not** newline-terminated (last byte `0x5b` = `[`; 243 `\n` bytes / 244 `splitlines()`) |
| mtime | 2026-12-17 04:xxZ |

The window L1–L40 carries **5 types of non-ASCII** characters:
em-dash `—` (U+2014, 3-byte UTF-8, +2 bytes each), middle-dot `·` (U+00B7, 2-byte, +1 each),
en-dash `–` (U+2013, 3-byte, +2 each), and section sign `§` (U+00A7, 2-byte, +1 each). The byte
expansion is why several lines have UTF-8 bytes > char count (noted per-line in §3).

## 2. Lines 1–40 verbatim (byte-exact)

| Line | Content (byte-exact) | Non-ASCII |
|---:|---|---|
| **L1** | `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` | 1 `—` |
| **L2** | *(empty line)* | — |
| **L3** | `Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)` | 2 `·` |
| **L4** | `Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or` | 1 `—` |
| **L5** | `unapproved exception remains. Proof: record manual code-path review and confirm every` | 0 (ASCII) |
| **L6** | `intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5` | 0 (ASCII) |
| **L7** | `evidence. Local-only."` | 0 (ASCII) |
| **L8** | *(empty line)* | — |
| **L9** | `Mode: read-only. The only file this task creates is this one` | 0 (ASCII) |
| **L10** | `(`phase5-results/c16-divergence-review.md`).` | 0 (ASCII) |
| **L11** | *(empty line)* | — |
| **L12** | `## Governing rulings consulted` | 0 (ASCII) |
| **L13** | *(empty line)* | — |
| **L14** | `| Entry | ruling / decision | What it fixes |` | 0 (ASCII) |
| **L15** | `|---|---|---|` | 0 (ASCII) |
| **L16** | `| `decisions.md:127–142` — **Ruling B** (vote `v1797096405`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |` | 1 `–`, 2 `—` |
| **L17** | `| `decisions.md:144–156` — **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend `flate2` (`"zlib"`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |` | 1 `–`, 1 `—` |
| **L18** | `| `decisions.md:158–162` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: `tests/test_*parity*.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`; `tests/test_rust_dsp_cross_language.py` out of scope (its `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |` | 1 `–`, 1 `—` |
| **L19** | `| `PARITY.md` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |` | 2 `§`, 3 `–` |
| **L20** | `| `plans/phase5-exception-ledger.md` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |` | 1 `–` |
| **L21** | *(empty line)* | — |
| **L22** | `Rulings the task explicitly named — **A** (full byte parity, no exception, H7+H8` | 1 `—` |
| **L23** | `authorized), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to` | 0 (ASCII) |
| **L24** | `encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with` | 1 `§`, 1 `—` |
| **L25** | `the above. No other approved-deviation entry exists in `decisions.md` that touches codec` | 0 (ASCII) |
| **L26** | `parity.` | 0 (ASCII) |
| **L27** | *(empty line)* | — |
| **L28** | `## Deviation register` | 0 (ASCII) |
| **L29** | *(empty line)* | — |
| **L30** | `Status legend: **APPROVED** = has an approved `decisions.md` entry; **STALE-CLOSED** =` | 0 (ASCII) |
| **L31** | `was an open deviation, now demonstrably closed in the shipped code (ledger not yet` | 0 (ASCII) |
| **L32** | `updated to say so — a bookkeeping fix, not a parity gap); **UNDOCUMENTED-DEVIATION** =` | 1 `—` |
| **L33** | `intentional, load-bearing cross-backend behavior difference with **no** `decisions.md`` | 0 (ASCII) |
| **L34** | `entry and **no** Phase-5-evidence record. The last category is what criterion-16 forbids.` | 0 (ASCII) |
| **L35** | *(empty line)* | — |
| **L36** | `---` | 0 (ASCII) |
| **L37** | *(empty line)* | — |
| **L38** | `### D1 — MEM3 signal: Rust `encode()` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**` | 2 `—` |
| **L39** | *(empty line)* | — |
| **L40** | `**What the code does.**` | 0 (ASCII) |

## 3. Non-ASCII byte expansion (per line, where applicable)

| Line | chars | UTF-8 bytes | +Δ bytes | Non-ASCII chars |
|---:|---:|---:|---:|---|
| L1 | 65 | 67 | +2 | 1 `—` |
| L3 | 91 | 93 | +2 | 2 `·` |
| L4 | 82 | 84 | +2 | 1 `—` |
| L16 | 246 | 252 | +6 | 1 `–` (2), 2 `—` (2 each) |
| L17 | 391 | 395 | +4 | 1 `–` (2), 1 `—` (2) |
| L18 | 391 | 395 | +4 | 1 `–` (2), 1 `—` (2) |
| L19 | 184 | 192 | +8 | 2 `§` (1 each), 3 `–` (2 each) |
| L20 | 193 | 195 | +2 | 1 `–` (2) |
| L22 | 80 | 82 | +2 | 1 `—` |
| L24 | 87 | 90 | +3 | 1 `§` (1), 1 `—` (2) |
| L32 | 86 | 88 | +2 | 1 `—` |
| L38 | 134 | 138 | +4 | 2 `—` (2 each) |

## 4. Content orientation

- **L1–L10** — **header block**: title, date/repo/branch/HEAD (`c1ec536`), the criterion-16 quoted
  spec (L4–L7, a wrapped 4-line quote), and the read-only mode note (L9–L10).
- **L12–L26** — **Governing rulings consulted** table (L14–L20): the 5 rulings/decisions that bound
  the review (B vote `v1797096405`, A vote `v1797096661`, the criterion-9 supervisor decision,
  `PARITY.md` §1.2/§1.3, and the exception-ledger register), plus the note that the named rulings
  A/B/S6-R3 are all consistent and no other approved-deviation entry exists.
- **L28–L36** — **Deviation register** section header + **status legend** (APPROVED / STALE-CLOSED /
  UNDOCUMENTED-DEVIATION) with the criterion-16 rule "the last category is what criterion-16
  forbids."
- **L38–L40** — the **first deviation entry `D1`** — "MEM3 signal: Rust `encode()` frames no ECC /
  no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**" — with the
  sub-header `**What the code does.**` at L40.

## 5. Cross-check

- Identity (243 L / 15,496 B / sha `f8c77bdc…`) and L1–L5 content match the earlier C16 tasks this
  session (C16 header-check AN, C16 orig-check FIX) — **live re-measure confirms 0 drift**; L6–L40 are
  newly quoted in this report.
- The criteria spec in L4–L7 (item 16 "No divergent shipped path or unapproved exception remains…
  manual code-path review… `decisions.md`… Phase 5 evidence… Local-only") is byte-consistent with the
  live `plans/phase5-exit-criteria.md:20` (criterion 16), independently verified earlier.

## 6. Conclusion

`phase5-results/c16-divergence-review.md` is **243 L (wc -l) / 15,496 B**, SHA-256
**`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`**, tracked, clean, final byte
not newline-terminated (`0x5b` = `[`). **Lines 1–40** are quoted byte-exact above: the criterion-16
title + date/metadata + wrapped criterion spec (L1–L10), the 5-row governing-rulings table (L12–L20),
the "namedulings consistent" note (L22–L26), the **Deviation register** section header + status legend
(APPROVED/STALE-CLOSED/UNDOCUMENTED-DEVIATION) (L28–L34), the rule separator (L36), and the first
deviation entry **D1** header + sub-heading (L38–L40). The non-ASCII byte expansion is quantified per
line in §3. **0 discrepancies; no file was modified.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
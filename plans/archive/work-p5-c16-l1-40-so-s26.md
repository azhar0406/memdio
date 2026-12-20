# P5-C16 L1–40 Quote SO (s26)

**Task:** Quote L1–40 of `phase5-results/c16-divergence-review.md` verbatim, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-18T05:46Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

15,496 B, 244 splitlines (file is NOT newline-terminated), SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, Git blob `5c941869a5bed11544ccabb68090d2b9f5bef388`, tracked and unmodified. Non-ASCII in this range: em dash U+2014, en dash U+2013, middle dot U+00B7, section sign U+00A7. No trailing whitespace on L1–40.

## Lines 1–40 (verbatim)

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

## Verdict

Quoted all 40 lines exactly (programmatic check: exact ordered match against the live file).

# P5-C16-L1-20-BX-S26 — L1-20 of `c16-divergence-review.md`

**Task:** quote lines 1-20 verbatim of `phase5-results/c16-divergence-review.md`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | 15,496 B |
| Lines | `wc -l` = 243 LFs; `awk NR` = 244 — the last line has no trailing newline |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |

## L1-20 (verbatim)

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
```

L2, L8, L11 and L13 are empty. All lines end with a single LF.

## Result

L1-20 quoted above: the document title, the date/repo/branch header (HEAD `c1ec536`), the criterion-16 text, the read-only mode note, and the start of the "Governing rulings consulted" table (Ruling B, Ruling A, the 2026-12-13 supervisor decision, PARITY.md N1-N5, the exception ledger). Whole file: 15,496 B, SHA-256 `f8c77bdc…b9c1da` (the file itself is truncated in the original: L244 is unterminated).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l1-20-bx-s26.md` | created (this report) |

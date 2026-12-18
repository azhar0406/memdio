# P5-C16-L1-40-BL-S26 — L1–40 of `c16-divergence-review.md`, verbatim, with hashes

**Capture cutoff: 2026-12-17 18:18:49Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Source identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 B** (whole file) |
| Lines | 243 newlines / 244 physical (L244 unterminated) |
| SHA-256 (whole file) | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| SHA-256 of the L1–40 block | `222c77e751d5b5af4d981debf14ddf89877ad92f0e43ba35e28a8f53c20c6873` (recompute: `sed -n '1,40p' <file> \| sha256sum`) |
| Git | tracked, `git status --porcelain`-clean, mtime 2026-12-17 04:28:24Z |

## 2. L1–40 verbatim (byte-exact, injected via `sed -n '1,40p'`)

```text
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

## 3. Citation anchors made in L1–40, checked live

| Anchor cited | Live state | Verdict |
|---|---|---|
| `decisions.md:127–142` — Ruling B, vote `v1797096405` | `:127` IS the `## v1797096405 … parity predicate wording …` heading; block runs to the blank before the next heading at `/:144` | **VERIFIED** |
| `decisions.md:144–156` — Ruling A, vote `v1797096661` (OQ-2/OQ-3) | `:144` IS the `## v1797096661 … OQ-2/OQ-3 …` heading; `:156` is its `Reason: A won 5 votes to 2 (C) and 1 (B) …` | **VERIFIED** |
| `decisions.md:158–162` — "supervisor decision 2026-12-13" (criterion-9 grep scope) | **:158–159 are instead "USER ruling … crowllm provider is out of credits"; the Supervisor decision heading is at `/:161`, content `/:162`** — cited range starts 2–3 lines early and mixes in an unrelated ruling | **ANCHOR-DRIFTED (minor)** — content exists, coordinates are 2 lines stale (an insertion above shifted them after this review's 04:28Z write) |
| `plans/phase5-exit-criteria.md` item 16 quote | live `/:20`: "16. **No divergent shipped path or unapproved exception remains.** Proof: record manual …" — wording matches the block-quote | **VERIFIED** |
| `PARITY.md` §1.2 / §1.3 (N1–N5) | `/:24` `## §1.2 Byte-Identical Surfaces (S1–S7)`, `/:38` `## §1.3 Behaviour-Equivalent Surfaces (N1–N5)` | **VERIFIED** |
| `plans/phase5-exception-ledger.md` (E1–E5) | file exists (`# Phase 5 — Exception Ledger (residual deviations)`) | **VERIFIED** |
| HEAD `c1ec536` (L3) | ancestor of live HEAD `e1b9066`; commit dated 2026-12-13 — the review audited a tree **four days older** than the current HEAD | recorded |

Character note: L1–40 are **not** pure ASCII — em dashes (L1, L4), middle dots (L3), en dashes in the line ranges
(L16–18). Any re-quote through a terminal/pipe that re-encodes UTF-8 can silently alter the block hash; the value
above was produced with `LC_ALL` untouched and `sha256sum` on the raw bytes.

## 4. Verdict

**The 40 lines above are the file's own bytes (script-injected, not transcribed); the block hash
`222c77e7…c20c6873` re-derives them.** Six of the seven citations in the quoted range verify exactly; one
(`decisions.md:158–162`) is anchor-drifted by 2–3 lines because an unrelated USER ruling was inserted above it —
the supervisor decision it cites is really at `:161–162`. Also recorded: the review pins HEAD `c1ec536`
(2026-12-13), so its code-path claims were true of a tree four days stale at write time, and the file is
truncated later (L244), mid-D5 — the D1 header quoted here is the first entry of a register that never finishes.

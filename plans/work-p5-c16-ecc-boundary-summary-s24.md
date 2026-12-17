# WORK — P5 C16 ECC boundary summary (session 24)

**Task:** summarize the D3 vs D3-ECC boundary, the clean-codeword mismatch and test expectations with exact line refs, from `plans/work-p5-c16-deviation-disposition-fix-s24.md` and `plans/work-p5-c16-ecc-static-check-s24.md`.
**Mode:** READ-ONLY. No source edit, probe, build, benchmark or Git mutation.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. D3 vs D3-ECC boundary

| Aspect | D3 (original) | D3-ECC (new) |
|---|---|---|
| Source | `phase5-results/c16-divergence-review.md:110` — Rust `ReedSolomonECC::decode` has a silent-fallback "trailing partial block" path that Python `ecc_decode` lacks; labelled UNDOCUMENTED-DEVIATION (severe) | `plans/work-p5-c16-deviation-disposition-fix-s24.md:29-129` — a **demonstrated** valid-input divergence: the same exported `ecc_decode` name behaves differently on **clean** partial codewords and under corruption |
| What it covers | The Rust partial-block `Err` arm (corrupt partial block; Rust keeps the data prefix verbatim on `Err`) | (a) valid partial-codeword **length** divergence (no corruption); (b) error-correction **semantics** divergence (native corrects, fallback strips only) |
| Status | `:206` — unchanged: same-surface confirmation still required; N2 is not approval | `:207` — **OPEN, blocks C16**; fix or explicit ruling; source-matched rebuild before attributing to frozen source |
| N2 relation | N2 (malformed-blob accept/reject) does not cover it | N2 does not cover it either — a valid-input length/response difference, not a reject-structure question |
| Static check | — | `plans/work-p5-c16-ecc-static-check-s24.md` §2.1/§2.3 confirms the cause in source: `ecc_decode` at `memdio_rs/__init__.py:163-178` always strips 223 bytes; the correct strip is `block[:len(block)-RS_NSYM]`; Rust `ReedSolomonECC::decode` at `memdio-rs/src/lib.rs:160-198` calls `gf.decode_block` and keeps the corrected prefix |

**Boundary:** D3 is the Rust-side partial-block *error arm* exposed through the native API; D3-ECC is the *shipped name-level* divergence between the fallback and native `ecc_decode` on valid inputs plus corruption handling. D3 stays open separately; D3-ECC is the new demonstrated finding that blocks C16.

## 2. Clean-codeword mismatch (no corruption)

`.venv/bin/python` at `dfdef82e` (source clean), `.so` sha `d70bd1e9…` 9,188,200 B mtime 07:47:33Z (provenance limitation in `:41-57`):

| length | encoded | fallback decode len/eq | native decode len/eq |
|---:|---:|---|---|
| 0 | 0 | 0 / yes | 0 / yes |
| 1 | 33 | 33 / **no** | 1 / yes |
| 32 | 64 | 64 / **no** | 32 / yes |
| 222 | 254 | 223 / **no** | 222 / yes |
| 223 | 255 | 223 / yes | 223 / yes |
| 224 | 288 | 256 / **no** | 224 / yes |
| 446 | 510 | 446 / yes | 446 / yes |
| 447 | 543 | 479 / **no** | 447 / yes |
| 500 | 596 | 532 / **no** | 500 / yes |

(`hello` → 37 bytes, fallback returns 37, native `b"hello"`.) Rule: the fallback is correct only when every block is full (length a multiple of 223); otherwise it appends the final block's parity. The encoding side is identical (`enc_eq=True` everywhere).

Corruption cases (`:100-108`, 255-byte block): a flipped data byte is corrected by native (`eq=True`) but not by the fallback (`eq=False`); flipped parity bytes are `eq=True` on both because the fallback ignores parity. Full-frame `encode`/`decode` round-trips are byte-identical and hide this, because zlib tolerates trailing data (`:110-120`).

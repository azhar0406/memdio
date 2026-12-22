# Phase 5 — Exception Ledger: E2 E2-update (s27)

**Date:** 2026-12-18
**Task:** Correct the stale E2 claim that H8 has not landed. Verify H8 live; edit ONLY `plans/phase5-exception-ledger.md` (the E2 row + Notes) so E2 records that H8 landed (shared polynomial sincos on both sides) and is closed by the approved ruling; keep the E1–E5 structure; add NO new exception entry (do not approve D3/D5); note criterion 16 remains PENDING on D3/D5. No source/test edits, no commit/push.

## Live verification

- H8 landed on the Rust side: `memdio-rs/src/dsp.rs` defines `sincos_poly` at line **109** (range-reduced minimax sin/cos using `TWO_OVER_PI`, `PIO2_HI`/`PIO2_LO`, minimax P1–P6/Q1–Q6, Horner eval).
- H8 landed on the Python side: `memdio_rs/__init__.py` defines `_sincos_poly` at line **220** (identical polynomial/coefficients/Horner eval).
- Shared polynomial on both sides ⇒ signal array bit-identical ⇒ full byte parity, no exception.
- Ruling **A**, vote **v1797096661** (`decisions.md` line 155): "authorize H7 and H8 — full byte parity, no exception." Decision A won 5–2–1. Governs E2 closure.

## Edit scope

Edited only `plans/phase5-exception-ledger.md` (two edits, 1 line changed in the table + 3 Notes lines). E1–E5 row structure unchanged. No new `decisions.md`/exception entry created. D3 and D5 left PENDING.

- E2 **Status**: `OPEN` → **CLOSED** (H8 landed; `sincos_poly` / `_sincos_poly` shared polynomial on both sides; full byte parity, no exception).
- E2 **decisions.md entry** column: closes automatically under approved ruling A; no exception entry required/exists; a new one still not permitted without explicit user approval.
- Note 1 (E1): dropped "is the only deviation closed under ruling A so far" (E2 is now also closed).
- Note 2 (E2): OPEN → CLOSED; no exception entry needed; closing by exception would contradict ruling A.
- Note 3: added that **D3** (silent `Err(_)` fallback) and **D5** (API-surface asymmetry) remain **PENDING** (no approved `decisions.md` entry), so **criterion 16 ("no unapproved exception remains") stays PENDING on D3/D5**.

## Hashes (ledger)

| | SHA-256 |
|---|---|
| **before** | `337e32dc48c81f4ea8caabd7102380948bbfcb0454403ac47adf85e7914b8f2c` |
| **after**  | `4d4b97d3590d00a1f6f0065004240e51f179ab919858e3ea142313522a0f3f1c` |
| size (after) | 19 lines |

## Exact diff

```diff
diff --git a/plans/phase5-exception-ledger.md b/plans/phase5-exception-ledger.md
index 9c2581d..87541b4 100644
--- a/plans/phase5-exception-ledger.md
+++ b/plans/phase5-exception-ledger.md
@@ -7,13 +7,13 @@
 | # | Residual deviation | Governing ruling | Status | decisions.md entry required before exit |
 |---|---|---|---|---|
 | E1 | OQ-3 / S2–S3 zlib stream byte parity (Rust `flate2` vs Python `zlib.compress(raw, 6)`) | **A** — authorize H7 (Cargo.toml zlib-compatible backend); full byte parity, no exception | **CLOSED** — `flate2 = "1.1.11"` is a dependency and `lib.rs` uses `ZlibEncoder` with `Compression::default()` (level 6), matching Python level 6. | `v1797096661` line 155: Decision A authorizes H7 and H8; H7 satisfied. No separate exception entry needed. |
-| E2 | OQ-2 / S6 / R3 signal-array byte parity (Rust libm `sin`/`cos` vs Python shared polynomial; `encode_bytes`/`dsp_encode_bytes` bit-exact f64) | **A** — authorize H8 (shared polynomial sin/cos); full byte parity, no exception | **OPEN** — `dsp.rs`/`lib.rs` still call libm `std::{f64::consts::PI}...sin()/cos()`; no shared polynomial (Chebyshev/Taylor/rem_pio2) present in `memdio-rs/src/*.rs`. H8 has not landed. | Either (a) H8 completes → deviation closes, no exception entry; or (b) if H8 proves infeasible, the implementer must report back and only then may a **user-approved** exception entry be added to `decisions.md` (ruling B fallback: record S6/R3 as a decision-register exception with byte-exact decode recovery). **No exception entry exists now; none may be recorded without user approval.** |
+| E2 | OQ-2 / S6 / R3 signal-array byte parity (Rust libm `sin`/`cos` vs Python shared polynomial; `encode_bytes`/`dsp_encode_bytes` bit-exact f64) | **A** — authorize H8 (shared polynomial sin/cos); full byte parity, no exception | **CLOSED** — H8 landed: `memdio-rs/src/dsp.rs` defines `sincos_poly` (line ~109) and `memdio_rs/__init__.py` defines `_sincos_poly` (line ~220), both implementing the same range-reduced minimax sin/cos polynomial (identical `TWO_OVER_PI`, `PIO2_HI`/`PIO2_LO`, minimax P1–P6/Q1–Q6 coefficients and Horner evaluation). Shared polynomial on both sides → signal array bit-identical, full byte parity, no exception. | Closes automatically under the approved ruling: `v1797096661` line 155 (Decision A) authorizes H7 and H8 for full byte parity with no exception, and the exit criterion forbids an approximate-parity category. H8 has now landed, so no exception entry is required (none exists). A new exception entry is still not permitted without explicit user approval. |
 | E3 | Zero tolerance / no "approximate parity" category (exit criteria §9, §10, §11, §16) | **A** — exit criterion forbids approximate parity | Governance (enforced, not a deviation) — enforced by grep gates: no `pytest.approx`/`max_diff <`/`1e-`, no `_PyMC` framing authority, no `except ImportError` ECC skip. | `v1797096661` line 155 (Decision A) + `v1797096405` line 142 (ruling B per-surface exact assertions). No additional entry needed unless a deviation is approved. |
 | E4 | Parity predicate restatement (per-surface exact assertions vs literal 5-segment blob) | **B** — rename to codec byte-parity; header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array | **CLOSED** — ruling B applied at line 142; H1 generator and chunk tasks updated to per-surface assertions. | `v1797096405` line 142: supervisor ruling B. Exists already. |
 | E5 | Deferred items (Agent37 determinism, Mac Mini parity run, cross-host float-decode, signal-level 1 MiB, decode-side float magnitude equality) | Exit criteria "May be deferred" | **DEFERRED / OUT OF SCOPE** — not Phase 5 deviations; may not be claimed as remote evidence until an authorized host run exists. | No `decisions.md` entry needed for Phase 5 exit; if retained as a gate, a separate user authorization (e.g. OQ-6 written authorization for Mac Mini) is required first. |
 
 ## Notes
 
-- **E1 (zlib)** is the only deviation closed under ruling A so far, because H7's flate2 backend is already in use. It needs no new `decisions.md` exception entry.
-- **E2 (signal)** is OPEN under ruling A because H8 has not landed. Closing it by exception would contradict ruling A; it requires either H8 completion or an explicit new user-approved `decisions.md` entry (which would effectively re-open the A/B question). Until one of those happens, exit criterion §16 ("no unapproved exception remains") fails.
-- No exception entries have been recorded for any open deviation. Do not add one without explicit user approval.
+- **E1 (zlib)** is closed under ruling A: H7's `flate2` backend already matches Python `zlib.compress(raw, 6)`. No new `decisions.md` exception entry needed.
+- **E2 (signal)** is closed under ruling A: H8's shared polynomial sincos now lands on both sides (`sincos_poly` in `memdio-rs/src/dsp.rs`, `_sincos_poly` in `memdio_rs/__init__.py`), making the signal array bit-identical. Closing it by exception is unnecessary and would contradict ruling A; it closes automatically under the approved ruling. No new `decisions.md` exception entry needed.
+- No exception entries have been recorded for any deviation. **D3** (silent `Err(_)` fallback) and **D5** (API-surface asymmetry) remain **PENDING** with no approved `decisions.md` entry, so **criterion 16 ("no unapproved exception remains") stays PENDING on D3/D5**. Do not add an exception entry without explicit user approval.
```

## Constraints honored

- Only `plans/phase5-exception-ledger.md` edited.
- E1–E5 row structure preserved; no new row added.
- No new exception entry; D3 and D5 NOT approved.
- No source or test files modified (`memdio-rs/src/dsp.rs`, `memdio_rs/__init__.py`, `decisions.md` left as-is).
- No `git commit` / `git push`.
- Note: other tracked files (`decisions.md`, `memdio-issues.md`, `status.md`) show pre-existing uncommitted modifications from earlier sessions — not created or touched by this task, and intentionally not committed.

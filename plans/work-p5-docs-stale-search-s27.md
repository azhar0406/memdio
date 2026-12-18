# P5 Docs Stale-Module / Parity Search (s27)

**Mode:** READ-ONLY / planning only. Only this file is written. No source, plan, doc, decision,
or fixture edit; no build/validator run.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD `e1b9066`.

**Task:** Search README / docs / PARITY.md / plans for remaining stale claims about
`memdie_rs` vs `memdie_rs_native`, byte-parity claims, or ECC behavior that conflict with the
s27 fixes (wheel name `memdie_rs-*.whl`, module name `memdie_rs_native`, fallback-subset README
wording, and the D3-ECC divergence). Report only actionable stale claims with `file:line`.

---

## Verdict

**No NEW actionable stale claim in the four named doc targets.** `README.md`, `memdie-rs/README.md`,
`PARITY.md`, and `docs/` are all clean of stale module-name / byte-parity / ECC claims.

**One residual stale claim located** — but it lives in the Python *fallback source* docstring
(`memdie_rs/__init__.py`, not a named doc target) and is **already tracked and flagged by the
existing s27 report `plans/work-p5-loader-ecc-contract-s27.md`** (no duplicate action needed; it is
an open docstring-correction requirement of the Route-A `ecc_decode` fix, not a fresh finding from
this search).

---

## Named targets (all checked live this pass)

### `README.md` (root) — CLEAN
No module-name / shadow / wheel / native-module / parity claims. Only accurate prose:
- L5: "Reed-Solomon error correction" — accurate high-level description.
- L10: pipeline `Text → zlib compress → Reed-Solomon ECC → Frequency encoding` — accurate.
- L302: `UTF-8 bytes → zlib compress → Reed-Solomon ECC (14% redundancy)` — accurate.
- L322/331: `### Error Correction` / `reedsolo (Reed-Solomon)` — describes the Python reference's
  codec; not a cross-language byte-parity claim.

### `memdie-rs/README.md` — CORRECT (prior s27 final-verify), transiently overlay-hidden now
- s27 final-verify (`plans/work-p5-readme-final-verify-s27.md`) read this live and confirmed:
  wheel glob `memdie_rs-*.whl` (from `[package] name`), module `memdie_rs_native` (`[lib] name` /
  `#[pymodule] fn memdie_rs_native`), fallback subset matching `memdie_rs/_loader.py` exactly, and
  the no-shadow rationale. All four checks passed; `git diff --check` clean.
- This pass `memdie-rs/README.md` was transiently absent from the filesystem (concurrent-authoring
  overlay — the sibling `memdie-rs/` dir and `memdie_rs/` were intermittently hidden this session;
  verified present in `os.listdir` moments later). Cited the prior live verification instead of
  re-reading.

### `PARITY.md` — CLEAN (spec is accurate, not stale)
It frames the fallback as **not yet proven equal**, which is consistent with the D3-ECC divergence
(the fallback is strip-only / no correction, exactly what Route A must fix):
- L14 (A4): `memdie_rs/__init__.py` RS impl "**must be proven byte-equal**" (with `memdie/core/ecc.py`
  `reedsolo.RSCodec(32)`).
- L31 (S4): "(must be proven equal)".
- L34 (S7): correction output ≤16 symbols is the spec *requirement*, not a claim of current equality.
- No line asserts the fallback *currently* corrects or is byte-identical. No module/wheel/shadow
  claims (only the legitimate CI test-harness mentions at L131/L143).

### `docs/` — CLEAN
`grep -rniE memdie_rs|memdie_rs_native|same public API|same function names|identical API|byte-exact|
byte-identical|drop-in|ECC fallback|strip-only|no correction|full parity` over `docs/history/*` and
`docs/releases/*` → **no matches**.

---

## The one residual stale claim (already tracked)

`memdie_rs/__init__.py` (the pure-Python fallback — **not** one of the four named doc targets; the
file was transiently hidden by the overlay this pass so could not be read directly here — the
cited lines below are from `plans/work-p5-loader-ecc-contract-s27.md`, which read that file live
during s27):

- **L8**: `…exposes the same function names and constants so the two are drop-in compatible` —
  asserts full-API drop-in parity (conflicts with the documented fallback-subset reality).
- **`ecc_decode` docstring (~L311–374)**: `Strip parity and correct RS(255,223) blocks … Byte-for-
  byte mirror of Rust ReedSolomonECC::decode`. Per D3-ECC, the live fallback does **not** correct —
  it returns raw partial blocks / strip-only — so "corrects" and "byte-for-byte mirror" are stale.

**Disposition:** `plans/work-p5-loader-ecc-contract-s27.md:154,158-159` already flags that fixing
`ecc_decode` semantics (Route A, code fix) requires updating these docstrings to reflect the corrected
behavior. **Actionable only as part of that existing Route-A fix; not a new item from this search.**
Once Route A lands, the docstring wording (L8 "drop-in compatible"; the `ecc_decode` "corrects /
byte-for-byte mirror") must be updated to the corrected semantics — carry in that work, do not re-open
here.

---

## `plans/` scan (context only — not new actionable claims)

- **`drop-in` (G1):** matches are `plans/d-mac-doc-addendum.md:56` (unrelated doc wording) and the
  `work-p5-loader-ecc-contract-s27.md` analysis lines (107/142/144) — the very report that tracks
  the fallback-docstring claim above. No other plan asserts drop-in compatibility as current state.
- **`byte-identical` / `byte-exact` as current fact (G3):** all matches are **verbatim-quote
  verifications inside review/analysis files** (e.g. "the quoted block is byte-identical to the live
  line"), or header-line/C4 checks — not cross-language byte-parity/ECC claims. None conflict with
  s27 fixes.
- **`memdie_rs_native` used as fallback/package (G2):** none.
- **`memdie_rs` used as the native/compiled module name (G4):** none.

No plan in the four named categories carries a fresh current-state stale claim that conflicts with
the s27 fixes.

---

## Bottom line

- **`README.md`, `memdie-rs/README.md`, `PARITY.md`, `docs/`: clean** — no stale module-name,
  byte-parity, or ECC claim conflicts with the s27 fixes.
- **One stale claim** (`memdie_rs/__init__.py:8` "drop-in compatible"; `ecc_decode` docstring
  "corrects / byte-for-byte mirror") — already tracked by `work-p5-loader-ecc-contract-s27.md` as
  a docstring update required by the Route-A fix. Actionable in that work; not a new finding.
- `plans/` byte-parity matches are verbatim-quote verifications, not parity claims.
- No edits made; no git mutation; no build/validator run.

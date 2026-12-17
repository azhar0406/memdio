# WORK — P5 criterion 16 manual code-path review (session 24, retry)

**Task:** read-only manual code-path review for criterion 16 ("no divergent shipped path or unapproved exception remains"), cross-checking `decisions.md` approved entries and Phase 5 evidence. **No source edits, no Git-mutating commands.** **Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` (the prior recorded review was at `c1ec536`; three commits have landed since).

## 0. Verdict

**NOT READY (criterion 16 not yet satisfiable as recorded).**

The exception ledger's blocking item **E2 (signal-array byte parity, H8) is now CLOSED in the shipped code** (Rust and Python both use the shared range-reduced minimax polynomial), so that part of the earlier review is resolved. However, the recorded Phase 5 evidence `phase5-results/c16-divergence-review.md` is **not a clean pass**: it contains retracted findings, an unresolved "severe" Rust silent-fallback finding (D3), an open `UNDOCUMENTED-DEVIATION` heading (D5), and it was written at an older HEAD. Criterion 16 requires a recorded review in which every intentional deviation is tied to an approved `decisions.md` entry; that record does not exist yet in clean form. No unapproved *exception* exists in `decisions.md` (there is no exception entry at all, by design under Ruling A) — the gap is the review record and the open D3 question.

## 1. Governing decisions checked

| Entry | Approved deviation? | State |
|---|---|---|
| Ruling A (`decisions.md:144–156`, vote `v1797096661`) | Authorizes H7 + H8 for **full byte parity, no exception**; H8 infeasibility must be reported before any exception | Applied; no exception recorded |
| Ruling B (`decisions.md:127–142`, vote `v1797096405`) | Per-surface exact assertions | Applied |
| Supervisor criterion-9 grep scoping (`decisions.md:161`) | Enforced governance, not a deviation | Applied |
| C12 MSRV exception (`decisions.md:190,205`, vote `v1797491336` A) | **Approved exception** (MSRV bump) | Approved — not a codec-parity deviation |
| `PARITY.md` §1.2 (S1–S7 byte-identical) / §1.3 (N1–N5 behaviour-equivalent) | Structural ground truth | Applies to D2 (N1), D3 (N2), loader (N3) |

No `decisions.md` entry approves a codec-parity exception; Ruling A explicitly forbids one unless H8 is proven infeasible and the user is asked first.

## 2. Findings table

| # | Finding | Class | Status now |
|---|---|---|---|
| F1 | H8 shared polynomial landed on both sides: `memdio-rs/src/dsp.rs:109–135` (`sincos_poly`) used at `dsp.rs:142,258` and `lib.rs:361,368`; Python mirror `memdio_rs/__init__.py:220–226` used at `:285,293` | E2 closure | **CLOSED in code** — ledger E2 says OPEN (stale). Needs a ledger update; not a new deviation |
| F2 | Decode-side FFT / bin resolution differs (pocketfft vs radix-2) | N1 (`PARITY.md:42`) | APPROVED, documented |
| F3 | Rust `ReedSolomonECC::decode` has an `Err(_)` silent arm for a trailing partial RS block (`memdio-rs/src/lib.rs:160–198`); Python `ecc_decode` appends the trailing bytes without correction | N2 (`PARITY.md:43`) | **Documented as behaviour-equivalent**: both reject via the identical zlib gate; error text is not wire format. Evidence review still calls it "UNDOCUMENTED-DEVIATION (severe)" in its heading while its own verdict says APPROVED — the heading is stale |
| F4 | Loader fallback (`memdio_rs/_loader.py`) selects Python when opt-in is disabled or self-check fails | N3 (`PARITY.md:44`) | APPROVED |
| F5 | PyO3-only exports (`encode_to_signal_py`, `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes`) not present in the Python fallback | not a parity deviation; exit criteria do not forbid it | Headed `UNDOCUMENTED-DEVIATION` in the evidence review; no `decisions.md` entry because none is required for a non-shipped-path helper. Heading should be corrected to "not a deviation" |
| F6 | Evidence review itself: contains D1 retraction, D1′ "re-presentation", D4 "rescinded (pre-H8)", HEAD `c1ec536` | record quality | **Not acceptable as the recorded proof**; needs a clean rewrite at the current HEAD |

## 3. Criterion 16 assessment

| Requirement | Status |
|---|---|
| Manual code-path review recorded | Partially — `phase5-results/c16-divergence-review.md` exists but is self-correcting/unclean and at an old HEAD |
| Every intentional deviation has an approved `decisions.md` entry | Intentional behaviour differences map to N1–N3 (approved by PARITY.md + Rulings A/B); the MSRV exception is separately approved; **no codec exception exists or is needed** |
| Recorded in Phase 5 evidence | The evidence file exists (untracked) but does not satisfy the "clean recorded review" standard |

**Blocking items for a retry to pass:**
1. Rewrite the review at the current HEAD with no retractions, and correct the stale headings (D3, D5).
2. Update `plans/phase5-exception-ledger.md` E2 from OPEN to CLOSED (H8 landed) — bookkeeping, with evidence.
3. Decide, with the user/supervisor, whether the D3 Rust `Err(_)` arm is acceptable under N2 or should be hardened (a source change would be a separate approved task).

## 4. Verification performed (read-only)

```bash
grep -n "poly_sin\|poly_cos\|sincos_poly" memdio-rs/src/dsp.rs memdio-rs/src/lib.rs memdio_rs/__init__.py
grep -n "^## E[0-9]\|Status" plans/phase5-exception-ledger.md
grep -n "N[1-5]" PARITY.md
git rev-parse --short HEAD          # 64fae9b
```
No tests were run, no source was edited, and no Git-mutating command was issued.

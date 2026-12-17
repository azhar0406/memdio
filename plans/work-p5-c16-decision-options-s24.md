# P5 C16 — Decision-Options Draft (neutral, no choice) — s24

**Date:** 2026-12-17 08:57Z · **Mode:** read-only. Only this file was written.
No source, test, evidence, decision, plan, config, git, benchmark, or network
mutations.

**Purpose:** list the available governance paths to resolve the demonstrated
ECC mismatch and the D3 decision boundary documented in
`plans/work-p5-c16-deviation-disposition-fix-s24.md` (C16: **BLOCKED**).
This file is a **neutral options catalogue** — it does not choose.

---

## 1. The demonstrated problem (from the disposition fix)

`ecc_decode` (fallback, `memdio_rs/__init__.py:163–178`) and the native
`ecc_decode` (`.so`) produce **different output** on valid, uncorrupted input:

```
py.ecc_decode(37-byte valid partial codeword) → 37 bytes (appends parity)
nat.ecc_decode(37-byte valid partial codeword) → 5 bytes (strips parity)
```

The divergence is two-dimensional:
1. **Partial-codeword length** — fallback is correct only when every RS block
   is full (223-byte multiple); for a short final block it returns
   `block[:223]` (data+parity mixed) instead of `block[:len(block)-32]`.
2. **Error-correction semantics** — native corrects up to 16 parity-byte
   errors; fallback does no correction (strip-only).

Both are exported under the same public name via `_loader.py`, making this a
**shipped surface divergence**.

Limits of the current evidence:
- No source-matched `.so` rebuild has been run (binary predates the frozen
  commit by ~41 min; C12-rebuilt, not tie-recorded to source).
- The clean full-frame path is hidden (zlib tolerates trailing parity bytes);
  only corrupt input exposes the behavioral difference.
- D3 (corrupt partial-block `Err` arm) and D5 (API-surface asymmetry) are
  confirmed open and scoped as separate items.

---

## 2. Governance options (no choice made)

### Option A — Code fix: align fallback `ecc_decode` to native semantics

**Scope:** modify `memdio_rs/__init__.py:163–178` to strip correctly on short
blocks (use `block[:len(block)-RS_NSYM]` for the final partial block).

**Decision required:** does the fallback also correct errors, or remain
strip-only? This changes the documented contract.

**Consequences:**
- Corrects the length discrepancy immediately.
- If strip-only (no correction): a residual documented behavioral contract
  difference remains (native corrects, fallback does not). That difference
  still requires either an `N2`-scope exception ruling or a further fix.
- If both sides correct: re-verify N2 boundary (does the corrected fallback
  reject the same corrupt partial blocks as the native `Err`? CRC-valid but
  RS-unrepairable final block?).
- Regression matrix from §1.3 (0/1/32/33/222/223/224/254/255/446/447)
  becomes the acceptance test set.
- Post-fix: source-matched rebuild needed before attributing the green state
  to the frozen source (same-block parity evidence).

**Evidence needed to record C16 PASS:**
- Fallback code change (sha256 of before/after).
- §1.3 matrix all green.
- §1.4 corruption cases aligned (both correct, or divergence explicitly ruled).
- Source-matched rebuild (new `.so` hash, source commit) + probe.
- `cargo test --locked` exit 0 (native side unchanged).

---

### Option B — Explicit user ruling: accept the documented difference

**Scope:** user explicitly approves `decisions.md` exception entry E7 (or E8)
recording that `ecc_decode` on the fallback path is **strip-only, no
correction**, and that the partial-codeword length behavior is accepted as
documented divergence.

**Consequences:**
- No code change to the fallback.
- The exception entry must state: (a) the specific behavioral difference,
       (b) that it is shipped under the same public name,
       (c) that this is a user-approved exception, not a bug,
       (d) the N1/N2 scope context (which classification governs).
- D3 (corruption case) remains a separate open item unless the ruling also
       covers it.
- §1.3 matrix becomes the documented behavior benchmark (not a test to be
       greened, but the specification of the accepted contract).

**Evidence needed to record C16 PASS (with exception):**
- `decisions.md` entry E7/E8 (exact text, vote id, timestamp).
- §1.3 matrix recorded as the accepted specification.
- The three shipped paths checked (no silent substitution found).
- D3 and D5 disposition stated in the same ruling or referenced.

**Governance requirement:** this option requires an explicit user vote —
it cannot be decided by the implementer or supervisor unilaterally.

---

### Option C — Keep C16 PENDING with a defined re-check gate

**Scope:** no action now; record the demonstrated divergence in the C16
evidence file and set the gate for re-opening.

**Consequences:**
- C16 remains **PENDING** (not FAIL, not PASS).
- The divergence is documented and the freeze is intact.
- A future task (authorized by the supervisor or the user) must:
  1. Run the §1.3 matrix and §1.4 corruption cases.
  2. Choose Option A or B (or a variant).
  3. Record the outcome as a C16 closure.
- This is the only option that delays the decision without prejudicing it.

**Evidence needed to reopen C16:**
- A fresh probe on the current tree (source-matched `.so` rebuild first, per §1.1).
- The §1.3/§1.4 matrix results at that tree state.
- The decided option (A/B) and its implementation + evidence.

---

## 3. D3 decision boundary (corrupt partial block)

D1/D3/D3-ECC/D4/D5 each may be resolved independently. D3 specifically:

**Current state:**
- Rust: `ReedSolomonECC::decode` returns `Err` on a partial block that is
  too short to contain a data prefix — the caller (`decode_bytes_with_header`,
  `lib.rs:541–560`) rejects via `None` return.
- Python: `ecc_decode` returns a `block[:223]` prefix (corrupt data if the
  block is corrupt), and the caller `decode` (`memdio_rs/__init__.py:353–374`)
  applies CRC check first.

**Open question (D3):** when a valid CRC-valid frame's final RS block is a
short corrupt block, do the two stacks agree on `Ok`/`None|Err`? A valid
same-input example is required to classify; without it D3 remains an
unproven risk.

**Decision boundary:**
- If the CRC guard rejects before `ecc_decode` in **both** stacks → D3 may be
  closed as N1-behavioural (both reject the same inputs).
- If the CRC guard rejects in one but not the other (e.g., CRC covers only the
  header, not the RS payload) → D3 is a confirmed shipping divergence and
  requires a user ruling or a scope decision (excluded from N2?).

**This file does not resolve D3.** A decision requires: (i) a CRC scope check
for the full-frame path, (ii) a same-input example, (iii) a classification
rule against `PARITY.md:42` (N1) and `:43` (N2).

---

## 4. D5 decision boundary (export/surface asymmetry)

**Current state (from disposition fix §4):**
- `encode_to_signal_py` and `decode_from_signal_py` are PyO3 exports
  (`lib.rs:717`–718); `memdio_rs` has no equivalents.
- `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` are **not** PyO3-registered
  (Rust `pub` helpers, not exported).
- Python has `MultiChannelEncoder.encode` / `_bytes_to_slots` / `_slots_to_bytes`
  (`memdio/core/multichannel.py:161–186,188–190`).

**Open question (D5):** the cross-language test file
(`tests/test_rust_dsp_cross_language.py:461,511,521`) has test **definitions**
only; no executed run is cited. The API-surface asymmetry (native-only
`encode_to_signal_py`) has no classification.

**Decision boundary:**
- If the native-only exports are **harness/test utilities** (not part of the
  shipped contract) → D5 is out of scope for C16 (N3 — harness-only).
- If they are **shipped public API** → D5 is an asymmetry that requires either
  (a) equivalence evidence on the boundary inputs (§1.3 matrix applied to the
  export names), or (b) a documented scope decision.

**This file does not resolve D5.** A decision requires: (i) the supervisor or
user declaring the export scope (harness-only vs. shipped), and (ii) evidence
matching that declaration.

---

## 5. What must be true for C16 to reach PASS

For each of D3-D5:
1. D3: same-input example + CRC-scope check + N1/N2 classification recorded.
2. D3-ECC (new): Option A code fix + green matrix **OR** Option B user ruling.
3. D4: historical claim grounded or dropped; shipped paths confirmed
   (no silent substitution).
4. D5: export scope declared + evidence matched to that scope.

Only when all four are resolved (each by Option A equivalent or Option B
ruling) can C16 be recorded PASS. The current state of the evidence file
(243-line primary review, truncated at D5) also needs the §2.1 completion
(§A–§G of the completion plan) before its register can be used for C16
scoring.

---

## 6. Read-only assertion

No source, test, evidence, decision, plan, config, git, benchmark, or network
mutation. The disposition fix file (`plans/work-p5-c16-deviation-disposition-
fix-s24.md`) and the primary review file (`phase5-results/c16-divergence-
review.md`) were read, not edited. This file is the only artifact written.
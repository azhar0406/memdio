# Phase 5 Exception Ledger — Final Row Check (s27)

**Mode:** READ-ONLY / planning only. Only this file is written. No ledger, source, decision,
plan, evidence or fixture edit. Proposed D3/D5 note text is included below as a **proposed**
replacement — it is **not applied**.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD `e1b9066`
( companion written at same `e1b9066`; primary review captured at `c1ec536`).

**Sources (all read live):**
- `plans/phase5-exception-ledger.md` (the ledger, 19 lines)
- `decisions.md` (v1797096405 / v1797096661 / v1797581928 blocks)
- `phase5-results/c16-divergence-review-completion-s24.md` (companion §A–§H)
- `memdie-rs/src/dsp.rs`, `memdie_rs/__init__.py` (sincos / ecc-fallback sources)

---

## 1. E1–E5 vs rulings (verified)

| Row | Deviation | Ruling cited | Ledger status | Verified against rulings + companion? |
|---|---|---|---|---|
| **E1** | OQ-3 / S2–S3 zlib byte parity (`flate2` vs `zlib.compress(raw,6)`) | **A** `v1797096661` (authorize H7) | CLOSED | ✓ Ruling A authorizes H7 (zlib-compatible backend). `flate2 = "1.1.11"`, `lib.rs` `ZlibEncoder` level 6 matches Python level 6. No exception entry needed. |
| **E2** | OQ-2 / S6 / R3 signal-array byte parity (libm sin/cos vs shared polynomial) | **A** `v1797096661` (authorize H8) | **CLOSED** | ✓ **Confirmed CLOSED.** Companion §D (`c16-divergence-review-completion-s24.md:86`) states verbatim: *ledger E2 therefore CLOSED … `sincos_poly` present both sides*. Source confirms: `sincos_poly` at `memdie-rs/src/dsp.rs:109`, `_sincos_poly` at `memdie_rs/__init__.py:397`. Full byte parity, no exception. |
| **E3** | Zero tolerance / no "approximate parity" category | **A** `v1797096661` + **B** `v1797096405` | Governance (enforced) | ✓ Not a deviation — enforced by grep gates. Companion §F path 1/2 keeps zero tolerance, path 3 (exception) deliberately not used. |
| **E4** | Parity predicate restatement (per-surface exact assertions vs literal 5-seg blob) | **B** `v1797096405` | CLOSED | ✓ Ruling B (`decisions.md:127`) renamed to codec byte-parity / per-surface exact assertions. `v1797096405` header at `:127` (companion §D confirms `:127`). |
| **E5** | Deferred items (Agent37 determinism, Mac Mini run, cross-host decode, 1 MiB, side magnitudes) | "May be deferred" | DEFERRED / OUT OF SCOPE | ✓ Not Phase 5 deviations; no `decisions.md` entry required for exit. |

**Verdict on E1–E5:** all five rows correctly map to their governing rulings and are internally
consistent with the companion. **E2 is verified CLOSED.**

### Minor citation-precision note (not a status error)
The ledger header (`:4`) and E1/E3/E4 rows cite ruling B `v1797096405` as **line 142**. The ruling
**entry header is at `decisions.md:127`** (companion §D confirms `:127`); line 142 falls in the tail
of that ruling's Decision/Reason block. Likewise ruling A `v1797096661` is cited as **line 155**
(header is at `:144`; `:155` is within its Decision/Reason block). **Vote IDs are correct** in all
rows; only the absolute line pointers are looser than the header lines. No row's *substance* is
wrong.

---

## 2. D3 / D5 PENDING text — is it stale now?

**Current ledger line 19:**
> "**D3** (silent `Err(_)` fallback) and **D5** (API-surface asymmetry) remain **PENDING** with no
> approved `decisions.md` entry, so **criterion 16 ("no unapproved exception remains") stays
> PENDING on D3/D5**. Do not add an exception entry without explicit user approval."

**Finding: NOT stale as of now — but it is sunset.** The text is accurate today because the s27
fixes are **on disk but uncommitted and unreviewed**, exactly as the companion states:

- Companion §D (`:95–98`): *"D3/D5 have no `decisions.md` exception entries and none is required if
  the reviewed evidence lands as: D3 fixed to parity (path 1) and D5 not-shipped (path 2). Ledger
  `:19` still lists D3/D5 PENDING — **accurate until the s27 evidence is reviewed**; no exception
  pre-authorized (RC2)."*
- Companion §F (`:117–131`): *"the D3 fix and the D5 settlement are **uncommitted and unreviewed** …
  **Explicitly PENDING reviews:** `work-p5-c16-ecc-fix-s27`, `work-p5-c16-ecc-tests-s27` (+ contract
  test), `work-p5-c16-ecc-impl-audit-s27`, `work-p5-c16-d3-controlflow-analysis-s27`,
  `work-p5-c16-d3-live-experiment-fix-s27`, `work-p5-c16-d4-history-ground-s27`,
  `work-p5-c16-d5-export-scope-s27`/`-fix-s27`, README-fix2 re-review, and this companion. Until
  those close, **C16 = PENDING**; **no pre-authorized exception**."*
- Companion §G (`:144`): *the fix is not yet committed — which is part of why §F is PENDING.*
- The D3 fix itself was decided by **Vote `v1797581928` → Route A** (`decisions.md:223–232`): fix
  the fallback code to parity, **no new exception**. It is implemented in the worktree
  (`memdie_rs/__init__.py` sha `79db5302…`) but not committed.

So the ledger correctly says D3/D5 remain PENDING with no approved `decisions.md` entry, and C16
stays PENDING — because the s27 evidence has not been reviewed and the fix is not committed.

**It becomes stale the moment the named reviews close** (D3-fix parity verified + D5 export-scope
confirmed not-shipped). At that point D3/D5 close **without any exception entry** — D3 by the Route-A
fix, D5 as not-a-shipped-divergence — and line 19 should be replaced by the text below.

### Also note: the ledger's D3 characterization is dated
Line 19 calls D3 "silent `Err(_)` fallback". The s27 re-analysis (companion §C; Vote
`v1797581928`) defines D3 precisely as: *D3-ECC — `memdie_rs` fallback `ecc_decode` returns raw
partial blocks and does no ECC correction while native Rust strips parity and corrects up to 16
symbols (PARITY.md S4/S7/N2 require exact equality)*. The essential "PENDING, no approved entry"
status is unchanged, but the descriptive label should be updated to the s27 definition if/when the
note is revised.

---

## 3. PROPOSED replacement for ledger line 19 (not applied)

> "**D3** (C16 D3-ECC: `memdie_rs` fallback `ecc_decode` returned raw partial blocks with no
> correction while native Rust strips parity and corrects up to 16 symbols) was resolved by
> **Vote `v1797581928` → Route A** — a code fix in `memdie_rs/__init__.py` aligning the fallback with
> native Rust parity/correction per PARITY.md S4/S7/N2; **no new exception**. **D5** (API-surface
> asymmetry) is **not a shipped divergence**: its export scope was settled as unshipped and the
> README over-claim was fixed; it needs no exception entry. **Neither requires a `decisions.md`
> exception entry.** **C16 (criterion 16) stays PENDING only until the named s27 reviews close**
> (`work-p5-c16-ecc-fix-s27`, `work-p5-c16-ecc-tests-s27` + contract test,
> `work-p5-c16-ecc-impl-audit-s27`, `work-p5-c16-d3-controlflow-analysis-s27`,
> `work-p5-c16-d3-live-experiment-fix-s27`, `work-p5-c16-d4-history-ground-s27`,
> `work-p5-c16-d5-export-scope-s27`/`-fix-s27`, README-fix2 re-review, and this companion). No
> exception is pre-authorized. **Contingency:** if any of those reviews rejects the D3 fix (parity
> not reproduced) or shows D5 to be a shipped divergence, D3/D5 reopen and require a fresh ruling
> (Vote B / user exception) before C16 can close.

*(If the reviews still reject the fixes at the time of writing, line 19 stays as-is — i.e. the
current PENDING wording is the correct one until the evidence is reviewed.)*

---

## 4. Bottom line

- **E1–E5 all correct.** Governing rulings map cleanly; **E2 is verified CLOSED** via companion
  §D (`:86`) and both-sided `sincos_poly` (`dsp.rs:109`, `__init__.py:397`).
- **D3/D5 PENDING text is NOT stale today** — it is accurate because the s27 fixes are uncommitted
  and unreviewed (companion §D/§F/§G). It is **sunset** and will need the line-19 replacement above
  once the named reviews close, at which point D3 (Route A, no exception) and D5 (not-shipped) close
  **without any exception entry**.
- Two housekeeping notes if/when the ledger is updated: (a) ruling-B header is at `decisions.md:127`
  (ledger says 142) and ruling-A header at `:144` (ledger says 155) — vote IDs correct, line pointers
  loose; (b) update the D3 descriptive label to the s27 D3-ECC definition.
- **No edits made**; the D3/D5 note is proposed only.

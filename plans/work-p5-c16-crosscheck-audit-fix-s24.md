# P5 C16 crosscheck audit, FIX (s24)

**Task:** fix the two required changes of `plans/review-work-p5-c16-crosscheck-audit-s24.md`
(**CHANGES_REQUESTED**) against `plans/work-p5-c16-crosscheck-audit-s24.md`.
**Mode:** READ-ONLY. No source/evidence/ledger/decisions edit, no git mutation, no benchmark. This
file is the only write.
**Capture:** 2026-12-17T10:1xZ · branch `phase5-parity` · HEAD moving.

**Supersedes:** the audit's row 4 rationale sentence (pre-H8 stated as fact) and its row 6 rationale
(the H8 "not landed" attribution). Every other row and the safe-wording block stand unchanged.

---

## 1. RC1 — the D4 historical claim is an unverified allegation, not an established fact

The audit said D4 "is a pre-H8 condition". That states the historical claim as fact. Corrected:

- The **primary review** (the one the crosscheck review is about) *claims* the silent
  ImportError substitution happened **before H8** and therefore **rescinds D4**. That is the
  primary review's own assertion, not an independently verified timeline.
- `plans/work-p5-c16-deviation-disposition-fix-s24.md:152–157` (the disposition fix) explicitly
  says the claim was **"not independently grounded in this pass"** (no commit or blob establishing
  it is cited), and keeps it only as the primary review's **unverified historical claim**, to be
  resolved by the owner producing the historical source/commit or dropping the sentence.
- Therefore the wording must be: **"unverified historical allegation"**, not "pre-H8 condition".
  Whether the silent substitution preceded H8 is **not established**.

Distinguish from the current-path findings (these are grounded in live sources and stay as stated):

- The current encoder does not silently substitute: it raises on an undecodable blob and never
  treats the payload as plain zlib (`work-p5-c16-deviation-disposition-fix-s24.md:150–152`).
- A grep hit for `except ImportError` is not evidence of a live silent fallback.
- D1 is a retracted framing claim (not a deviation); stale active-deviation headings in the primary
  review do not make D1/D4 active.

Corrected row text:

> | Status tables count D1/D4 as active undocumented deviations, `:14,38–54,…` | **Do not carry
> forward the stale active-deviation counts.** | The primary review retracts D1 and *rescinds* D4 on
> an **unverified historical allegation** (silent substitution claimed pre-H8) that the disposition
> fix (`:152–157`) says is not independently grounded; current-path behavior is verified as
> fail-closed, not substituting. Do not treat the pre-H8 timeline as established. |

---

## 2. RC2 — attribute the "H8 has not landed" statement to the exception ledger

The audit's row 6 attributed "H8 has not landed" to the crosscheck (`:64–74`). That is wrong: the
crosscheck reproduces **E2 as OPEN**; it does not itself make the H8 claim. The assertion is in
`plans/phase5-exception-ledger.md`:

- `:10` (E2 row): "**OPEN** — `d…`", under ruling A (authorize H8, shared polynomial sin/cos).
- `:18` (Notes): "**E2 (signal)** is OPEN under ruling A because **H8 has not landed**."

So the sources are separate and must be cited separately:

- **Crosscheck (`:64–74`)**: stale E2 OPEN bookkeeping copied into its status tables. Do not cite it
  as current implementation status.
- **Exception ledger (`:10,18`)**: the ledger's historical rationale that E2 stays OPEN because H8
  has not landed. It is a ledger statement about the exception record, not a live implementation
  measurement.

Retain the distinction the review verified: `sincos_poly` is present in live Rust and Python sources
(symbol presence), which is **not** the same as verified parity evidence or E2/H8 closure. Nothing in
this fix closes E2 or H8, and no exception entry may be added without explicit user approval
(`phase5-exception-ledger.md:19`).

Corrected row text:

> | E2/H8 is OPEN because H8 "has not landed," `:64–74` | **Do not cite the crosscheck's stale E2
> claim as current status.** | The crosscheck only reproduces E2 as OPEN. The "H8 has not landed"
> wording is from `plans/phase5-exception-ledger.md:10,18` (the ledger's rationale), not the
> crosscheck. `sincos_poly` is present in live Rust and Python sources; symbol presence is not
> verified parity or closure. |

---

## 3. Summary

- D4: pre-H8 is an **unverified historical allegation** from the primary review (disposition fix
  `:152–157` says not grounded); current-path behavior is verified fail-closed.
- H8: the "not landed" statement belongs to `plans/phase5-exception-ledger.md:10,18`, not the
  crosscheck; the crosscheck merely reports stale E2 OPEN.
- C16 status is unchanged: pending, with the same neutral resolution paths (corrective verification,
  reviewed no-divergence, or a separately user-approved exception).

*Read-only; no source, evidence, ledger, decisions or git state was modified; no tests or benchmarks.*

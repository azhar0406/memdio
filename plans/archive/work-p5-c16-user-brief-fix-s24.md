# P5 C16 user brief, FIX (s24)

**Task:** fix the four required changes of `plans/review-work-p5-c16-user-brief-s24.md`
(**CHANGES_REQUESTED**) against `plans/work-p5-c16-user-brief-s24.md`.
**Mode:** READ-ONLY. No source/evidence/decisions/ledger edit, no git mutation, no benchmark. This
file is the only write.
**Capture:** 2026-12-17T10:4xZ · branch `phase5-parity` · HEAD moving.

**Supersedes:** §2's D3 paragraph, §2's blocking list, §3's C5 line and the "two primary governance
paths" framing. The neutral O1/O2 descriptions and the D5 declaration requirement stand.

---

## 1. RC1 — D3 Rust control flow, corrected

Verified in `memdio-rs/src/lib.rs`:

- **`ReedSolomonECC::decode` (`:157–204`)**, trailing partial block (`else` arm `:184–200`): on
  `decode_block` `Err(_)` it does **not** return `None` or an error. It keeps the data prefix
  verbatim and returns `Ok`:
  `out.extend_from_slice(&block[..block.len() - self.nsym]); break;` then `Ok(out)`.
  Even the success path keeps only the data prefix. The whole function returns `Ok` for the
  partial-block case.
- **Caller `decode_bytes_with_header` (`:541–557`):** parses the header, checks the payload length,
  **checks the CRC first** (`crc32(payload) != expected_crc → None`, `:550–552`), then calls
  `ReedSolomonECC::new().decode(payload)` and `ecc.unwrap_or_else(|_| payload.to_vec())` (`:553–554`),
  then zlib-decompresses (`:555`). There is **no `None` on an ECC `Err`** at this layer: the
  fallback yields the raw payload, and failure surfaces only from zlib/UTF-8.

Corrected D3 wording:

> **D3 (corrupt partial-block `Err` arm):** the Rust partial-block path does not reject: it keeps
> the data prefix and returns `Ok`, and the caller only rejects on header/CRC/zlib failures
> (`decode_bytes_with_header:541–557`). The question is whether this silent prefix-keeping on an
> unrepairable trailing block is acceptable under N2 or should be hardened; the exact behavior must
> be pinned with a same-input example.

## 2. RC2 — the blocking set is complete

The audited brief named only D3/D4/D5. The blocking set per the approved options draft §5
(`:188–193`) and the disposition fix `:202–209`:

| Item | Status | Why it blocks |
|---|---|---|
| **D3-ECC** | OPEN, blocks C16 | demonstrated clean installed-pair divergence: Python `ecc_decode(37-byte valid partial codeword)` → **37 bytes** (appends parity), native → **5 bytes** (strips). Needs Option A code fix + green matrix or Option B ruling, after a source-matched rebuild. |
| **D3** | open | unproven corrupt-partial-block path; same-surface confirmation required (see §1). |
| **D1** | reconciliation | retraction confirmed but record correction pending; equivalence unproven. |
| **D4** | nearer to closable | disposition fix §2: the silent-substitution allegation is closable for shipped paths (no `_rs_decode`; strip-only `ecc_decode` `:163–178`); the historical pre-H8 claim remains **unverified** and must be grounded or dropped. |
| **D5** | pending declaration | API-surface asymmetry; tests are definitions only. |

All four (`D1`, `D3`, `D3-ECC`, `D4`) plus `D5` must be resolved independently (options draft
`:128`), each by an Option A equivalent or an Option B ruling.

## 3. RC3 — the C5 dependency, corrected

The audited brief said resolving C16 is a prerequisite for C5. Inverted:

- **C16 is a Phase 5 exit criterion**; Phase 6 entry requires **Phase 5 complete**
  (`plans/phase-plan-r5.md:259`).
- **C5 is a Phase 6 audit-trail criterion**, downstream of C4 and Phase 5 completion.

So Phase 5 (including C16) gates Phase 6, and C5 is downstream, not a prerequisite of C16. C16
resolution does not wait on C5.

## 4. RC4 — more than two options

The audited brief presented "two primary governance paths". The approved options draft has:

- **Option A** (O1) — code fix: align fallback `ecc_decode` to native semantics (`:46`).
- **Option B** (O2) — explicit user ruling: accept the documented difference (`:76`).
- **Option C** — keep C16 PENDING with a defined re-check gate (`:105`; then choose A or B at `:115`).
- **Reviewed no-divergence resolution** — complete the source-matched rebuild and parity evidence;
  if no divergence exists, record that result (a separate outcome, not an exception).

The user is asked to choose a path (A, B or C), and D1/D3/D3-ECC/D4/D5 each still need independent
resolution; D5 needs a user/supervisor declaration either way.

## 5. Summary

- D3: Rust keeps the prefix and returns `Ok`; the caller rejects only on header/CRC/zlib, no `None`
  on ECC `Err`.
- Blocking set: D3-ECC (37 vs 5 bytes), D1 reconciliation, D4 (nearer to closable), D5 declaration,
  plus D3.
- C5 is downstream of Phase 5/C16, not a prerequisite.
- Paths are A, B, C or a reviewed no-divergence result; none is selected, and no exception entry may
  be added without explicit user approval.

*Read-only; no source, evidence, decisions, ledger or git state was modified.*

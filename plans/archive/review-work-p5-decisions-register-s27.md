# Review — Phase 5 decisions register check (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed: `plans/work-p5-decisions-register-s27.md` (read-only extraction of Phase 5
decisions from `decisions.md`). Vote tallies, Ruling A/B, C12 MSRV, C3 offsets, ledger
consistency and the user-owned items all reproduce. Two omissions require a fix.

## Required changes

1. **The register is missing vote `v1797581928`.** `decisions.md:223-232` records it
   (Phase 5 C16 D3-ECC route; 5 A votes; Decision A: code fix in `memdio_rs/__init__.py`
   aligning fallback `ecc_decode` with native Rust semantics; Reason: PARITY S4/S7/N2 and
   Ruling B mandate exact byte parity). The report says "8 Phase 5 decisions" but the table
   (§1) lists only seven Phase 5 votes plus the MSRV entry; `v1797581928` was decided after
   the report's read. Add it (or state explicitly that it postdates the snapshot and is
   excluded). Its entry also means D3-ECC now has a recorded decision, so §4 item 1
   ("no approved decisions.md entry") should be narrowed to D3/D5 unless the ECC item is
   reclassified as still open.

2. **Correct the `decisions.md` line-count citation.** The report header (§Sources, line 5)
   says `decisions.md` is "221 lines". At HEAD `decisions.md` has 206 lines and the working
   tree has 232 (the s24-s27 additions are uncommitted: `git diff` = +26, incl.
   `v1797565949`, `v1797581928`). The §1 line citations (127-221) are correct for the
   working tree, but the stated total is off. Say "232 lines (working tree, uncommitted
   additions since HEAD's 206)" so the range and the total agree.

## Verified

- §1 rows for `v1797096405` (B, 11 votes), `v1797096661` (A, 5 A / 2 C / 1 B),
  `v1797482289` (REOPEN, A 4 / B 1), `v1797482345` (A, 9), `v1797491336` (A, 7 / 2 C),
  `v1797565949` (A, unanimous 9-0) match decisions.md; the criterion-9 supervisor scoping is
  at `decisions.md:161-162` and `plans/phase5-exit-criteria.md:13`.
- MSRV repo state matches `decisions.md:205-206`: `rust-toolchain.toml` 1.85.0,
  `memdio-rs/Cargo.toml:8` rust-version 1.85, `parity.yml:50` and `rust.yml:42,103` 1.85.0,
  `rust-ai-tooling.md:5,26`.
- C3 offsets 2,386/4,228/LF 4,229 match `plans/work-p5-c3-l30-54-bb-fix-s26.md:81,105,107-108`.
- Ruling B location: Decision is `decisions.md:141`, Reason is `:142`; the ledger cites
  line 142 (minor imprecision, correctly noted by the report).
- USER-owned items: `decisions.md:3-4` (only D-001/D-007 marked USER), Pending list
  `:32-35`, D-005 `:41-43`/`:54-55`, ledger `:5,19`.

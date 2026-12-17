# WORK — P5 C16 user brief fix, verify prep (session 24)

**Task:** read `plans/review-work-p5-c16-user-brief-s24.md` (CHANGES_REQUESTED, 4 RCs) and live `memdio-rs/src/lib.rs:160-198,541-557`; prepare exact read-only checks for each RC so a reviewer can verify a fix.
**Mode:** READ-ONLY. No source/plan edit, no test or benchmark run, no Git mutation. This file is the only write.
**Date:** 2026-12-17T10:36Z · **Branch:** `phase5-parity` @ `0eb083c` · **Host:** Debian GNU/Linux 12, x86_64.
**Brief under review:** `plans/work-p5-c16-user-brief-s24.md` (3,218 B, 52 lines).

## 1. Verdict

All 4 RCs reproduce read-only. RC1 is a factual source error (the brief's D3 text contradicts live `lib.rs`). RC2 and RC4 are omissions against approved documents. RC3 is a dependency claim with no support in the plan files.

## 2. RC1 — D3 Rust control flow (brief `:32-38`)

**Live source (read now):**

- `lib.rs:160-198` `ReedSolomonECC::decode`: a full block (≥ 255) whose `decode_block` fails returns `Err(InvalidData)`. A trailing partial block (`> nsym`, `< 255`) on `Err` extends `out` with `block[..block.len()-nsym]` and breaks, so the function returns `Ok`. It never returns `None` from the partial-block `Err` arm.
- `lib.rs:541-557` `decode_bytes_with_header`: `None` only for a bad header, a short buffer, or a payload CRC mismatch (`:551-553`). An ECC `Err` is swallowed by `ecc.unwrap_or_else(|_| payload.to_vec())` (`:555`), then `zlib_decompress(...).ok()?` and UTF-8. So an ECC failure is not a `None` rejection.

```bash
sed -n '160,198p' memdio-rs/src/lib.rs
sed -n '541,557p' memdio-rs/src/lib.rs
grep -n 'unwrap_or_else(|_| payload.to_vec())' memdio-rs/src/lib.rs   # expect :555
grep -n 'return None' memdio-rs/src/lib.rs | sed -n '1,20p'
```

**Fix must** restate D3 as an open question (CRC-valid same-input example needed), not a settled rejection path, and must not say Rust "rejects via `None`".

**Reviewed corrected flow** (the fix's source of truth): `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:233-271` §6.1. Check it matches the live source above (it does as of this read).

**Note on the review's RC1 heading:** the reviewer says the brief "implies Rust rejects via `None` for a short partial block"; the brief's actual §D3 text (`:34`) only says "Establish a CRC scope ... same-input example ... classified under N1/N2". The corrected-flow requirement stands regardless; a reviewer should confirm whether the fix restates the flow or the brief's wording is judged misleading.

## 3. RC2 — blocking set incomplete (brief `:40-52`, `:50`)

The brief's D3/D4/D5 section and its C16 line name only D3, D4, D5. Check the approved options draft and the disposition fix keep more in the active set:

```bash
sed -n '186,192p' plans/work-p5-c16-decision-options-s24.md   # D1..D5 list incl. D3-ECC
sed -n '203,211p' plans/work-p5-c16-deviation-disposition-fix-s24.md  # §5 status table
sed -n '169,182p' plans/work-p5-c16-deviation-disposition-fix-s24.md  # D1 active-count
grep -n 'D3-ECC' plans/work-p5-c16-deviation-disposition-fix-s24.md   # expect :207 OPEN, blocks C16
```

Observed: options draft `:186-192` lists D1/D3/D3-ECC/D4/D5; disposition fix §5 (`:203-209`) keeps D1 "equivalence unproven" and D3-ECC "OPEN, blocks C16"; D4 is recorded corrected for shipped paths (§2, `:130-164`). The brief omits D3-ECC, D1, and labels D4 "Under Review".

**Fix must** add D3-ECC (37 vs 5 installed-pair) and D1 reconciliation, and state D4's corrected status. A reviewer accepts only if the C16 line's deviation set equals the approved documents' active set.

## 4. RC3 — C5 dependency inverted (brief `:50`)

```bash
sed -n '50p' plans/work-p5-c16-user-brief-s24.md
sed -n '259p' plans/phase-plan-r5.md
sed -n '173,177p;188,191p' plans/phase6-execution-plan.md
grep -n 'C16' plans/phase6-execution-plan.md plans/phase-plan-r5.md   # expect: no C5<->C16 edge
```

Observed: the brief `:50` says "resolution of C16 is a prerequisite for the final completion of C5". r5 `:259` makes Phase 5 completion the Phase 6 entry condition; the Phase 6 plan gives C5 dependencies `C1, C2, C3, C4` (`:177`) and the DAG `C4 → C5 → C6` (`:191`). No plan file mentions C16 and C5 together (`grep` finds no C16 hit in either file).

**Fix must** state the real relationship (Phase 5 → Phase 6 entry) or cite a source for C16 → C5. A reviewer rejects an uncited inversion.

## 5. RC4 — options presented as binary (brief `:1-16`, `:54-56`)

```bash
sed -n '1,16p' plans/work-p5-c16-user-brief-s24.md
sed -n '50,52p' plans/work-p5-c16-user-brief-s24.md
awk 'END{print NR}' plans/work-p5-c16-user-brief-s24.md   # expect 52
sed -n '96,120p' plans/work-p5-c16-decision-options-s24.md   # Option C
grep -n 'Option C\|not exhaustive\|no divergence' plans/work-p5-c16-decision-options-s24.md
```

Observed: the brief header (`:5`) says "two primary governance paths"; the User Action line (`:52`, not `:54-56` as the review cites — the file is 52 lines) asks the user to "select between O1 and O2". The approved options draft has Option C (keep C16 PENDING with a re-check gate, `:105`) and an independent-resolution note (`:128`).

**Fix must** say the O1/O2 choice is not exhaustive (as the related note's fix does), naming Option C and the no-divergence resolution.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-user-brief-fix-verify-prep-s24.md` | This prep (new) |
| `plans/review-work-p5-c16-user-brief-s24.md`, `plans/work-p5-c16-user-brief-s24.md`, `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md`, `plans/work-p5-c16-decision-options-s24.md`, `plans/work-p5-c16-deviation-disposition-fix-s24.md`, `plans/phase-plan-r5.md`, `plans/phase6-execution-plan.md`, `phase5-results/INDEX.md`, `memdio-rs/src/lib.rs` | Read only |

Read-only. No source/plan edit, no test or benchmark run, no Git mutation.

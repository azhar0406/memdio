# Review - P5 C16 user decision brief (s24)

**Verdict: CHANGES_REQUESTED.** The brief is neutral and covers O1/O2, but it propagates a source error the repository has since corrected, and it overstates or omits facts about the C16 blocking set and its downstream dependency.

## Reproduced

- Neutral (no recommendation), O1 = code fix, O2 = explicit user-approved exception, D5 needs a user/supervisor declaration - consistent with the approved `work-p5-c16-decision-options-s24.md` and its note.
- C16 is **PENDING** (`phase5-results/INDEX.md:26` row 16).

## Required changes

1. **D3 Rust control flow is wrong** (`:32-38`). The brief implies Rust rejects via `None` for a short partial block. Live `memdio-rs/src/lib.rs:160-198`: the partial-block `Err` arm keeps the data prefix and returns `Ok`; and the caller `decode_bytes_with_header` (`:541-557`) checks payload CRC first and then `ecc.unwrap_or_else(|_| payload.to_vec())` - it does not return `None` on an ECC `Err`. The scope note this brief derives from is already CHANGES_REQUESTED for exactly this (RC1), and its fix (`work-p5-c16-d3ecc-decision-scope-fix-s24.md:233-271`) records the corrected flow. Restate D3 as an open question (CRC-valid same-input example needed), not as a settled rejection path.
2. **The blocking set is incomplete** (`:40-52`). It names D3/D4/D5 but omits **D3-ECC** (the demonstrated clean installed-pair helper divergence, 37 vs 5 bytes) and **D1** reconciliation, both of which the approved options draft §5 and the disposition fix `:169-209` keep in the active C16 set. D4 is also closer to closable than "Under Review": the disposition fix §2 records it as corrected for shipped paths (`:130-164`).
3. **The C5 dependency is inverted** (`:50`). The brief says resolving C16 is a prerequisite for C5. In the plan C16 is a Phase 5 exit criterion and Phase 5 completion is an entry condition for Phase 6 (`phase-plan-r5.md:259`), while C5 is a Phase 6 audit-trail chunk downstream of C4 (`phase6-execution-plan.md:173-191`, `C4 -> C5 -> C6`). C16 blocking C5 is not in the plan; state the real relationship (Phase 5 -> Phase 6 entry) or cite a source for the claim.
4. **Options presented as two only** (`:1-16,54-56`). The approved options draft has Option C (defer with re-check gate) and the reviewed no-divergence resolution as separate paths; the brief says "two primary governance paths" and implies O1/O2 is the whole choice. Say it is not exhaustive (as the fix to the related note does) so the user does not think a binary choice is forced.

## Notes

- The brief's only file write is itself; read-only otherwise - consistent with the task.

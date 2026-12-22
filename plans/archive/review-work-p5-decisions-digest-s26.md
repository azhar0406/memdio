# Review — P5 decisions digest (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the Phase 5 absence inventory in §3.** It says `decisions.md` contains no vote or ruling for C16 disposition options. That is overbroad: `decisions.md:144–156` records the OQ-2/OQ-3 decision, authorizes H7 and H8, and says no exception is recorded unless H8 proves infeasible and the implementer reports back. The open C16 matters are the specific unresolved D3/D3-ECC/D4/D5 dispositions and O1/O2 choice (which are indeed not decided there), not the absence of all C16-related decisions. Narrow and cite the distinction so the digest does not imply the earlier H7/H8 ruling is missing or that it resolves those later deviation choices.

2. **Qualify the “only never-adjudicated pending item” claim in §2.** `decisions.md:35` is the only item literally left in the register's “Pending (not yet decided)” list after the later user rulings at `:61` and `:63`; however, the same digest lists an active conditional blocker at `:156`, and current Phase 5 blockers in its own §3. Avoid an unqualified “only never-adjudicated pending item” that could be read as the only open decision/blocker overall. State that it is the only unresolved entry in that specific pending list, while the H8 condition and later Phase 5 items remain separate.

## Verified

- The digest's line citations and summarized outcomes for v1797096405, v1797096661, the amended criterion-9 scope, both C4 ballots, the C12 ballot/MSRV exception, USER rulings, and the historical S8-1/E6 entries match the live 206-line `decisions.md`.
- The C12 vote is correctly stated as 7 A vs 2 C with one deleted voter abstaining; the exact Rust 1.85.0 pin and recorded user approval are present.
- The digest correctly treats citations as capture-time and vote tallies as recorded values, not freshly queried votes. No source or decision file was changed, and no benchmark was run.

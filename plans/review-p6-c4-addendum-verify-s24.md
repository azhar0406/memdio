# Review - P6 C4 addendum target verify (s24)

**Verdict: CHANGES_REQUESTED.** The addendum block is genuinely 14 L / 1,360 B / `d31c9dae…d562dd` in all three sources, and every line reference reproduces - but the table row for `prep §1.3` prints a malformed hash string (74 hex characters, `…2373deb4762373deb476…`), so that cell cannot be verified by a reader who copies it.

## Verified live (all reproduced)

- **Addendum block:** extracting the fenced block containing `D5 supersession — 2026-12-17` from each source gives 14 lines / 1,360 B / `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` in `phase6-c4-execution-checklist-fix-s24.md` (block L88+), `phase6-c4-prep-s23.md` (L69+), and `work-phase6-c4-addendum-draft-s23.md` (L71+). The referring review `review-phase6-c4-execution-checklist-fix-s24.md` is APPROVED and quotes the same digest. File sizes cited (18,034 / 28,881 / 15,550 B) match `wc -c`.
- **ops-docs L101/L126:** L101 is the "historical docs are never rewritten - append dated addenda" rule; L126 is the Phase-plan Phase 0 supersession finding. Both reproduced verbatim; file 32,963 B, sha `21a122e4…` as stated.
- **phase-plan line refs:** L55 = D5 duplicates row, L57 = Auth packet row, L59 = "Blocked on explicit user authorization" heading, L63 = user-auth D5 item, L76 = blank line (Phase 0 section ends L75, separator L77), L86 = "D5 deletion (user-authorized) and D4 commit." All correct; file 13,200 B / 185 L, sha `62490148…` as stated.
- **D5 deletion evidence:** the three root files and `.cao-tasks/20261205-phase0-resume/` are all absent - reproduced.

## Required change

1. **Correct the `prep §1.3` hash cell** (`plans/work-p6-c4-addendum-verify-s24.md:71`). It reads `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762373deb4762d562dd` - 74 characters, with `2373deb476` repeated, which is not a SHA-256. The true digest (verified above and printed at `:150`) is `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`. Replace it so all three rows carry the same valid digest, or drop the per-row digest and refer to the single printed value.

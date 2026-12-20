# Review — P6-C3 archive pairing refresh fix (s25)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Make the census reproducible and time-bounded.** The report defines exact same-scope stem pairing and retracts the unsupported 130/52 heuristic claim, but its results say only “captured at current HEAD.” It omits a capture timestamp, full HEAD, exact enumeration method/path-set identity, and tracked/untracked/ignored classification requested by the prior review. Its counts (407 reviews, 546 works, 132 pairs, 689 total orphans) are not current: a fresh read-only count at 2026-12-17T14:20:03.993150Z, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`, for immediate regular `.md` files in `plans/` found 460 reviews, 788 works, 132 pairs, 328 orphan reviews and 656 orphan works (984 total). Record a dated capture and path-set identity; explain the earlier snapshot if retained, and report exact per-class counts without presenting stale counts as current.

2. **Revalidate the nine historical leads against the stated capture.** The report says all nine exist, but `phase6-c2-q2-execution-plan-draft-s25.md` is absent in the live tree; the other eight are present. Recheck existence and immediate archive basename collisions at a single capture, qualify any historical state, and retain the separate C7 owner hold. Do not treat the lead list as an execution/move list.

3. **Restore the full protected-control and execution gates.** The generic rules in §3 do not enumerate the protected execution/operations/dry-run/readiness records and C3–C6 prep records required by the prior review, nor state that reference-plan execution must precede reclassification. Explicitly require reviewed replacement plus approved and executed reference-update plan before any protected control is reclassified; preserve individual reviewer disposition and reference handling for each pair member (no automatic joint movement), per-file reviewed/signed dispositions, formal execution authorization, collision stop, and strict before/after link-gate constraints. Keep the report read-only and make clear it grants no execution authority.

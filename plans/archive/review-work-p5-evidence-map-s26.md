# Review — P5 evidence map (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct C11 and C7 conclusions** (`plans/work-p5-evidence-map-s26.md:87–90,102–106,140–141`). The approved C11 inventory explicitly marks frozen-state C4–C8 and supporting greps pending, with gaps G1–G6 (`plans/work-p5-c11-test-evidence-s24.md:160–176`). Earlier passing files do not by themselves satisfy those frozen-state provenance requirements. Report the condition as unresolved unless equivalent qualifying evidence is demonstrated. The C7 mapping review approves mapping work, not the later opt-out evidence; do not call that evidence “approved-in-substance” solely because it was reread.
2. **Repair the review-to-evidence census** (`:42–45,49,63–80,91–95,133–135`). The approved C4 review explicitly identifies both legs using shorthand `...USE_RUST1.txt` and verifies both (`plans/review-p5-c4-evidence-s24.md:3–10`). The approved C8 rerun review explicitly reviews both red and green files (`plans/review-p5-c8-rerun-s23.md:3–5,38–42`), so the green file is not named only by a header audit. The approved C11 inventory review also verifies recorded C2 final evidence results in its scoped inventory (`plans/review-p5-c11-evidence-inventory-s24.md:20–24`); distinguish that from criterion-level approval rather than asserting no approving review names it without defining the scope. Recalculate binding summaries under a consistent, explicit path/shorthand and review-scope rule.
3. **Separate path naming from reviewed-byte identity** (`:19–31,133–139`). Naming a path alone does not prove the current bytes are the version reviewed. Use distinct labels for path mention, verified digest/version and approval scope; bound absence/“no approval” claims to the search, time and review types examined. Preserve the capture cutoff when discussing later reviews, and correct the newest-review selection/count if its filename rule includes combined-criterion reviews.

## Verified

All primary evidence sizes and SHA-256 values in the map reproduce, including both C4 legs, the C12 canonical loop and truncated C16 artifact. The cited C13 required paths are absent, and the C12 canonical ledger records seven zero exits. No source or Git state was changed; no tests, builds or benchmarks were run.

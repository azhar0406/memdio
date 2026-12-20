# REVIEW — work-p5-c8-header-order-s26.md (developer e11d383d)

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)

- **File identity:** `phase5-results/c8-red-leg-scratch-venv.txt` is 634 lines / 35,134 B / SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, git-tracked and clean. Exact.
- **Leading block:** body marker `====` at L32 (`ISOLATION / LOCATOR PROBE` at L33); L31 blank. UTC at L1, four `# CMD (…)` lines L4–L7, scratch setup L8–L16, `Host OS` L18, tool versions L26–L30. Every cited line matches verbatim.
- **Order:** UTC (L1) → command (L4–7) → host OS (L18) → tool version (L26–30). Exact.
- **Order-prescription citation:** `phase5-ci-evidence-plan.md:73–75` lists the fields in prose but prescribes no order; `work-p5-evidence-header-audit-final-fix2-s24.md:46–47` states "the plan does not prescribe an order". Verified.
- **Compliance cross-reference:** `work-p5-evidence-header-audit-final-fix2-s24.md:74` records this file **Compliant** with `L4–7 | L26–30 | L18 | L1` and "all four in header before body L32". Verified.
- **Strict caveat:** `work-p5-evidence-fields-leading-check-s24.md:100` records **FAIL 2/4** for this file (UTC L1, command L4–7 in the first five lines; host L18 and tool L26–31 later). Verified; both classifications are kept separate rather than resolved by assertion.
- **Scope:** ordering/placement only, no rerun; the report says so and defers result/exit checking to the separate `work-p5-c8-evidence-header-s26.md` (which exists).

## Required changes

None. Every line number, field order, hash, size and citation reproduces exactly.

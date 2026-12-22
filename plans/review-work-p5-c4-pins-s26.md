# REVIEW — work-p5-c4-pins-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Central claim re-verified independently

- **Pin absence:** both C4 evidence files (`…USE_RUST0.txt`, `…USE_RUST1.txt`) have **0** hits for `head|commit|revision|git|snapshot|sha-256|blob|hash` (any case); no 40-hex or 64-hex token; the only `pin` occurrences are `norm pin` (L1) and `test_mem3_signal_normalization_pinned` (L31). So "no HEAD pin, no snapshot pin" is correct.
- **Sizes/lines:** RUST0 = **2,818 B / 34 lines**, RUST1 = **2,817 B / 34 lines** (report exact), blobs `46270b04…` / `0b56d602…`, mtime 04:35:42 / 04:35:51, tracked and clean.
- **External pinning:** the final-s24 manifest lists both files with their exact sizes/sha256 (`8787971e…`, `8d94c63b…`); `snapshot_id=p5-final-s24-20261217T075112Z-faa149c6`, `identity_digest=faa149c6…`, manifest `b3944c7e…`. The earlier s24 manifest has **0** `c4-codec` entries. Exact.
- **Standard basis:** `plans/phase5-ci-evidence-plan.md:73–75` mandates command, tool version, host OS, UTC only — HEAD is not a required field, so the report's D4 framing is correct.

## The four surrounding-report defects it records (all reproduce)

- **D1:** `work-p5-c4-header-lines-s26.md:31,69,163` state 2,835 B per file / 5,670 total; live is 2,818 / 2,817 / 5,635. Confirmed.
- **D2:** `work-p5-c4-header-compliance-s26.md:22` claims a "Missing explicit Tool version", but the files carry L9 `# Interpreter: Python 3.11.2` and L10 `# pytest: pytest 9.2.0`. Confirmed false as written.
- **D3:** `work-p5-c4-evidence-header-s26.md:10,17,150,205,224` assert "all required fields / BOTH COMPLETE / fully satisfied"; completeness is 5/6 under the six-field audit (snapshot identity missing). Confirmed overstatement.
- **D4:** `work-p5-c4-header-compliance-s26.md:25` frames a "strict requirement for HEAD and snapshot pinning" (HEAD is not mandated) and contains the garbled fragment `" la- la "`; `INDEX.md:14` still says "proper evidence header". Confirmed.

## Required changes

None. The pin-absence conclusion, the external-pinning cross-check, the standard-field analysis, and the D1–D4 defects all reproduce exactly.

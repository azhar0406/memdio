# P5-C11 Conditional Status (s26) — FIX

**Task:** revised version of `plans/work-p5-c11-conditional-s26.md` (not modified), applying the two required changes in `plans/review-work-p5-c11-conditional-s26.md` (CHANGES_REQUESTED).
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file edited; no Git mutation; no benchmark. The C11 grep was re-run read-only.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 0. Deliverable reconciliation (change 2)

The assigned deliverable is the **C11 conditional status report**. The original note's handoff summary and detail path incorrectly named a snapshot-pairing fix (`plans/work-p5-snapshot-pairing-fix-s26.md`), an unrelated task. This report is the corrected C11 deliverable; its findings are the C11 evidence-marker verification and the conditional-status analysis below.

## 1. Evidence marker (live, unchanged)

`phase5-results/c11-no-conditional-ecc-grep.txt` — 399 B, SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, tracked, unmodified (`git status --porcelain -- <path>` empty). Header: exact command `! grep -n 'except ImportError' memdio/core/encoder.py`, tool version (GNU grep 3.8; bash 5.2.15), host OS (Debian 12, kernel 7.0.0-38), UTC timestamp `2026-12-16T18:45:09Z`, exit code 0, empty output.

Re-run at HEAD: `bash -c "! grep -n 'except ImportError' memdio/core/encoder.py"` exits **0**; raw `grep` exits 1 with 0 lines. The marker's claim ("no conditional ECC import path in the encoder") holds on the current tree.

## 2. Conditional status (live, corrected — change 1)

The criterion-11 status is still **CONDITIONAL**, not re-approved. The original note (L19, L24, L28) overstated the parity-evidence situation; the corrections are:

### 2.1 C7 approval is narrow, not a criterion pass

The original note said at L24 "the parity evidence it was conditioned on (C4–C8) now has approvals". That is imprecise for C7: `plans/review-p5-c7-mapping-verify-s23.md:3–4` says:

> **Verdict: APPROVED for the narrow collection, selector, naming, and provenance verification.**
> This is not approval of Phase 5 criterion 7 as satisfied, nor approval of the overall C4–C7 evidence mapping.

So C7's review approves only the **mapping verification**, not criterion 7 itself. The exit table (`plans/work-p5-exit-table-s26.md:77`) attributes "PASS (local)" to C7 with the parenthetical "(narrow: collection, selector, naming, provenance)", but that is the table's own characterization, not a criterion-level approval.

### 2.2 The prior C11 review requires final-state evidence and G6 greps, not just a re-issuing review

The original note (L28) said "only a fresh re-issuing review can change that", implying a re-issued verdict is the sole missing condition. The prior C11 review calls for more:

- `plans/review-p5-c10-c11-status-recheck-fix-s24.md:11–13`: Verdict CHANGES_REQUESTED; it requires C11 to stay CONDITIONAL / UNVERIFIED until fresh **final-state C4–C8 evidence** and the **G6 grep captures** exist.
- `plans/work-p5-c11-test-evidence-s24.md:169–180`: the minimum set to move C11 to PASS is **G1–G6** — five pytest invocations (six counting the C4 second leg and the C8 red leg separately) plus three greps, all against the frozen tree (`b3944c7e…` manifest). G1–G5 are final-state C4–C8 evidence; G6 is the three grep captures (c9/c10/c11) re-dated to the frozen state.

So the missing items are not merely a re-issuing review; they are **final-state C4–C8 evidence on the frozen tree** and **G6 grep captures**, after which a re-issuing review could close C11.

### 2.3 The exit table's "condition met" statement must be attributed

`plans/work-p5-exit-table-s26.md:77` says C11 = "PASS (local) — condition met, not re-approved"; `:100` says "C4-C8 are now approved … but no review has re-issued C11"; `:202` records gap G6. The original note (L19) repeated "C4-C8 are now approved" without attribution. **These are the exit table's own observations, not reviewer verdicts.** The "condition met" statement is the table's inference from the C4–C8 evidence; it is not itself a re-issuing approval, and it does not address the provenance/review-scope gap: the C4–C8 evidence is keyed to two different snapshots (`dbaf5a1d…` for C5/C6/C7, no snapshot header for C4), not the `b3944c7e…` frozen tree that G1–G5 require, and the C7 review is narrow (§2.1), not a criterion pass.

## 3. Distinction (corrected)

The evidence **component** is green: the marker file has a complete header, the command exits 0, and there are zero matches. But the full criterion-11 status depends on final-state C4–C8 parity evidence (G1–G5) and G6 grep captures against the frozen tree, neither of which is established by the current tree's evidence, plus a re-issuing review. C11 therefore remains CONDITIONAL. The exit table's "PASS (local) — condition met" is the table's own observation, not a reviewer approval.

## 4. Verdict

Marker verified live (exit 0, zero matches, tracked clean file with complete header). Conditional status verified: C11 is still CONDITIONAL / not re-approved. The outstanding items are final-state C4–C8 evidence and G6 grep captures (`work-p5-c11-test-evidence-s24.md:169–180`), not merely a re-issuing review; the C7 review is narrow mapping only (`review-p5-c7-mapping-verify-s23.md:3–4`); and the exit table's "condition met" statement is the table's own characterization, not a reviewer verdict.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-conditional-fix-s26.md` | created (this revised report) |

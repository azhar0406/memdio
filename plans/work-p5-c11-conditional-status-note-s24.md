# P5 C11 — Conditional Status and Decision Rule (s24)

**Mode:** Read-only synthesis of criterion 11, its reviewed evidence inventory, and the approved
inventory review. No tests or greps were run and no evidence/source files were changed.

## Exact current status wording

> **Criterion 11: CONDITIONAL / UNVERIFIED — NOT PASS.** The criterion-11 ECC grep
> (`! grep -n 'except ImportError' memdio/core/encoder.py`) has content-level PASS evidence: exit 0
> with no matches, and `encoder.py` is byte-identical to the frozen final snapshot. Parity tests
> 1–3 are proven on the frozen final state. Full criterion 11 remains unverified because final-state
> evidence is still missing for parity criteria 4–8 and the supporting criterion 9/10 greps. Keep
> C11 conditional until those evidence gaps are closed; this is an evidence/provenance gap, not a
> recorded test failure.

The approved review, `plans/review-p5-c11-evidence-inventory-s24.md`, confirms that the inventory
correctly does **not** claim PASS. It verifies the frozen-state anchor as HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`, snapshot manifest
`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, and says criteria 1–3 are
proven while criteria 4–8 and supporting greps 9–10 are pending. It also confirms the ECC grep is
state-independent because `memdio/core/encoder.py` matches the frozen snapshot.

## What makes C11 PASS

Criterion 11 at `plans/phase5-exit-criteria.md:15` requires both:

1. `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 (no conditional ECC import
   match); and
2. the required parity tests above it pass: criteria 1–8, including the c8 native-required red/green
   pair.

For the reviewed frozen-state inventory, the remaining evidence set is **G1–G6** in
`plans/work-p5-c11-test-evidence-s24.md:169–181`:

- **G1:** both c4 codec-matrix legs (`MEMDIO_USE_RUST=1` and `=0`).
- **G2:** c5 determinism.
- **G3:** c6 loader contract.
- **G4:** c7 opt-out leg.
- **G5:** c8 green native-required run plus red run in a fresh scratch environment without the
  native extension; preserve the nonzero red result and successful green result.
- **G6:** fresh frozen-state captures for the supporting c9/c10 greps and the c11 ECC grep, with
  headers identifying the frozen HEAD and manifest.

Record the command, output, exit status, timestamp and frozen-state provenance for each result.
The ECC grep's existing content result is clean, but the inventory still calls for a frozen-state-
dated capture as part of G6. C1–C3 are already proven and **must not** be rerun merely to close
these remaining gaps.

When all required results are present and successful against the frozen state, and the ECC grep
still exits 0, the evidence supports wording **“Criterion 11: PASS”**. The latest review of the
separate status-recheck fix narrows the outstanding rerun set to C4–C8 plus G6; it explicitly
recognizes C3 as already proven (`plans/review-p5-c10-c11-status-recheck-fix-s24.md:11–13`).

## What makes C11 FAIL (versus remain conditional)

- **Fail:** a required parity command completes with a failing result/nonzero status when success
  is required; the c8 red leg is the deliberate exception and must be nonzero, while its green leg
  must succeed. A required c8 control with the wrong behavior also fails its gate.
- **Fail:** the inverted ECC grep returns nonzero because a matching `except ImportError` is found
  in `memdio/core/encoder.py` (or other verified evidence shows the prohibited conditional path
  remains).
- **Conditional / unverified, not fail:** a required run or capture is absent, predates the frozen
  bytes, lacks sufficient provenance, or has not been independently confirmed. An old green result
  is not a failed test, but it cannot prove the frozen final state. This is the present status for
  G1–G6.

## Evidence references and boundaries

- Requirement: `plans/phase5-exit-criteria.md:15`.
- Approved inventory verdict/scope: `plans/review-p5-c11-evidence-inventory-s24.md:3–6,20–42`.
- Detailed current inventory, frozen anchors, test results and G1–G6: `plans/work-p5-c11-test-evidence-s24.md:25–40,44–75,79–99,158–185`.
- Persistent ECC grep capture: `phase5-results/c11-no-conditional-ecc-grep.txt:1–9` (exit 0, empty output; capture is earlier than the frozen-state inventory).
- Narrowed outstanding status: `plans/review-p5-c10-c11-status-recheck-fix-s24.md:11–15`.

This note records no new test outcome and does not promote C11 to PASS or classify missing
evidence as a failure.

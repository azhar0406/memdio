# P5-C16-EVIDENCE-TABLE-SYNC (s24)

Cross-check of **criterion 16 deviation entries** (`D1`–`D5`) across four sources:

| Source | File | Deviation | Status claimed | Key claim |
|---|---|---|---|---|
| Manual review | `plans/work-p5-c16-manual-review-s24.md` | **D1** | Retracted framing claim; equivalence unproven; no global "no code change" directive. Should be removed from active count. | Retraction confirmed; record correction pending; D1 unproven. |
| Manual review | `plans/work-p5-c16-manual-review-s24.md` | **D2** | APPROVED (N1). Zero tolerance on recovered bytes; byte-exact recovery required; not a real divergence. | Approved exception required = NO. |
| Manual review | `plans/work-p5-c16-manual-review-s24.md` | **D3** | UNDOCUMENTED-DEVIATION (severe): Rust `Err(_)` silent fallback for trailing partial block, no Python counterpart, no `decisions.md` entry. Blocks C16. | Open, load-bearing; fix or explicit ruling needed. |
| Manual review | `plans/work-p5-c16-manual-review-s24.md` | **D4** | Silent-substitution allegation (Python `_rs_decode` substitution) closable; historical claim unverified; current fail-loud handling. Scope D1/D5 properly (no global no-code-change). | Closable; historical claim unverified. |
| Manual review | `plans/work-p5-c16-manual-review-s24.md` | **D5** | API-surface asymmetry; tests are definitions only; no executed run. Not a criterion violation. | Surface asymmetry; definitions only. |

### Work-p5-c16-crosscheck-s24.md

Table extracted (line ~315):

```
| D3 approved entry in decisions.md | ❌ MISSING | **CRITICAL RISK** — blocks criterion 16 |
...
D2 NOT a criterion issue (APPROVED N1)
D4 corrected; D1 and D5 remain scoped.
Overall status: PENDING user approval and E6 entry addition.
```

Key statements:
- D3 **missing approved entry in `decisions.md`** (critical risk, blocks C16).
- D2 **not a criterion issue** (APPROVED N1 classification in PARITY.md).
- D4 **corrected** (no `_rs_decode`; strip-only `ecc_decode`).
- D1 and D5 **remain scoped** (no global "no code change").

### work-p5-c16-deviation-disposition-fix-s24.md

Details:
- **D4** — corrected implementation facts (§2): no `_rs_decode`; strip-only `ecc_decode` 163–178; current `except ImportError` fail-loud handling; separate removed silent fallback from current fail-loud handling; ground or label historical claim.
- **D1** — retraction recorded; equivalence unproven; needs reconciliation before removing from active count (§3).
- **D5** — remains API-surface asymmetry; evidence/definitions only; no executed current run cited.
- **D3 (corrupt partial-block `Err` arm)** — UNCHANGED: same-surface confirmation still required; N2 not approval; **OPEN, blocks C16**, valid partial-codeword-length divergence + correction-semantics divergence; source-matched rebuild needed before attributing to frozen source.
- **D4 closure does NOT imply ECC API divergence** (fix §2).

### decisions.md

Search results show **no entries for D-01 through D-05 nor E-01 through E-05**. The document explicitly states:

> "No unapproved *exception* exists in `decisions.md` (there is no exception entry at all, by design under Ruling A) — the gap is the review record and the open D3 question."

(Line ~124 of `decisions.md`: "Every intentional deviation has an approved `decisions.md` entry … **no codec exception exists or is needed**.")

### Inconsistencies / Inconsistent statuses / Claims

1. **D1 status mismatch**
   - Manual review: retracted framing claim, equivalence unproven, needs correction.
   - Crosscheck: "D1 and D5 remain scoped."
   - Disposition fix: "Retraction confirmed; record correction pending; no global no-code-change directive; equivalence unproven… needs reconciliation before removal."
   - **Conflict:** Is D1 being *removed* from active count or kept scoped? Manual says it was retracted; crosscheck says it remains scoped. Needs one authoritative resolution.

2. **D3 status consistency**
   - Manual: UNDOCUMENTED-DEVIATION (severe), open, blocks C16.
   - Crosscheck: flagged as **missing approved entry in decisions.md (CRITICAL RISK)**.
   - Disposition fix: marked **OPEN, blocks C16**, valid divergence, requires fix or explicit ruling.
   - **Consistent**: D3 is open/undocumented/severe and blocks C16; crosscheck correctly flags missing decisions entry.

3. **D4 status**
   - Manual: silent-substitution allegation closable; historical claim unverified.
   - Crosscheck: D4 corrected; D1 and D5 remain scoped.
   - Disposition fix: §2 corrects D4 (no `_rs_decode`), §3 scope D1/D5, §4 historical pre-H8 note.
   - **Potential inconsistency:** Whether D4 is now considered *closed/corrected* versus still *scoped*.

4. **D5 status**
   - All three sources agree D5 is an API-surface/asymmetry/definitions-only item, not a criterion violation.

5. **Decisions.md absence**
   - Manual review asserts "no exception entry at all, by design under Ruling A."
   - Crosscheck asserts D3 missing approved entry in decisions.md.
   - Disposition fix demands a **new E6 entry** for D3 and approval of D3.
   - **Conflict:** Either decisions.md intentionally lacks entries (by design) or it must contain them despite the rule.

6. **Reference-count claim**
   - Crosscheck claims D3 missing approved entry in decisions.md; earlier execution plan said 75 references for memdio-issues (stale). For c16, no such stale count found here, but crosscheck implies a reference count of 75 for D3? Not clear. Flag as needing verification.

## Verdict

- **Criterion 16 is currently BLOCKED** because D3 (ReedSolomonECC silent-fallback) has no approved `decisions.md` entry and is documented as an open, severe deviation.
- Additional gaps: D1 status ambiguity, D4 correction not yet reflected in decisions.md, and decisions.md lacking any D/E entries contrary to the "no exception by design" rule.
- Required actions:
  1. Add **E6** (or appropriate number) entry in `decisions.md` for D3 (APPROVED, N2, etc.).
  2. Reconcile D1: decide keep/remove from active count (manual retraction vs crosscheck scoped).
  3. Update `phase5-exception-ledger.md` to reflect D3 approval.
  4. Record D3 in Phase 5 evidence (already done in `phase5-results/c16-divergence-review.md`).
  5. Verify decisions.md contains E1–E5 entries if the "no exception by design" rule applies; otherwise amend per manual review.

---
**Summary of inconsistencies**

| Deviation | Manual Review | Crosscheck | Disposition Fix | decisions.md | Conflict? |
|---|---|---|---|---|---|
| D1 | Retracted/unproven, remove | Remains scoped | Retraction confirmed, needs reconciliation | None (no entry) | Yes (scope) |
| D2 | APPROVED N1 | NOT a criterion issue (APPROVED N1) | PyO3 export note | None | No |
| D3 | UNDOCUMENTED-DEVIATION severe, open, blocks C16 | Missing approved entry in decisions.md (CRITICAL) | OPEN, blocks C16, fix/rerule needed | None (no entry) | Yes (missing entry) |
| D4 | Silent-substitution allegation closable | Corrected; D1/D5 remain scoped | Corrected §2, §3, §4 | None | Partial (closed vs scoped) |
| D5 | API-surface asymmetry, definitions only | D1 and D5 remain scoped | API-surface asymmetry, definitions only | None | No |

**Result:** Criterion 16 remains **BLOCKED** until D3 gets an approved `decisions.md` entry and D1 scope is reconciled.

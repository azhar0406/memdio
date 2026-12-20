# P5-C16-MANUAL-REVIEW-SYNC (s24)

Cross-check of **D1–D5** statuses/claims across the latest work-p5-c16 files:

| File | Line(s) | Status / Claim |
|---|---|---|
| `plans/work-p5-c16-manual-review-s24.md` | L9 – E2 closed; L19 table (applies to D2, D3, loader); L32 F6 evidence (contains D1 retraction, D1′ re-presentation, D4 pre-H8); L43 rewrite current HEAD (stale headings D3, D5); L45 decide D3 Rust `Err(_)` arm | D1 = retracted (NOT real divergence); D3 = unresolved severe undocumented fallback (UNDOCUMENTED-DEVIATION); D5 = open UNDOCUMENTED-DEVIATION; D4 = silent-substitution allegation; D2 = N1 approved structural ground truth |
| `plans/work-p5-c16-crosscheck-s24.md` | L374 "Why D3 is the Only Critical Risk"; L377 "D1: Retracted as NOT a real divergence (c16 L71-77)"; L380 "D4: Was in pre-H8 version (not present in current code)"; L385 "D5: Intentional design choice, not forbidden by exit criteria" | D1 retracted; D4 pre-H8; D5 intentional-asymmetry; D2 not a criterion issue (APPROVED N1) |
| `plans/work-p5-c16-deviation-disposition-fix-s24.md` | L15 "D4 is corrected; D1 and D5 remain scoped. C16 BLOCKED"; L24 table row 2 (Correct D4); L25 table row 3 (Scope D1 and D5); L29 "## 1. Demonstrated ECC divergence"; L130 boundary matrix; L169 "## 3. D1 — retraction recorded…"; L176 "relabel D1 as retracted framing claim"; L183 "## 4. D5 — API-surface asymmetry"; L201 "## 5. Disposition status"; L205-209 table rows D1–D5 | D1 retraction confirmed, equivalence unproven, needs reconciliation before removal; D3 OPEN blocks C16 (valid partial codeword + correction semantics divergence); D4 silent substitution allegation closable; D5 surface asymmetry/definitions only |
| `plans/work-p5-c16-decision-options-s24.md` | L39 "D3 ... remains a separate open item unless ruling resolves"; L41 "**D3:** establish CRC scope…"; L44 "**D3-ECC:** choose O1 or O2…"; L46 "**D4:** ground historical claim or withdraw…"; L49 "**D5:** user/supervisor must declare…"; L51 "5. C16 completion: resolve D3–D5" | D3 separate open item; D4 historical claim ground/dropped; D5 out-of-scope export declaration; D1 remains scoped; no decisions.md exception yet |

## Inconsistencies / conflicting claims

| Deviation | Manual-review claim | Crosscheck claim | Disposition-fix claim | Decision-options claim | Conflict? |
|---|---|---|---|---|---|
| **D1** | Retracted as NOT a real divergence (L9, c16 L71-77) | Retracted as NOT a real divergence (L377) | "Retraction confirmed; record correction pending; no global no-code-change directive; equivalence unproven — needs reconciliation before removal" (L176) | "D1 and D5 remain scoped" (L25) | **Yes** — manual/decision-options keep D1 scoped; disposition fix says it should still be reconciled/removed. |
| **D3** | UNDOCUMENTED-DEVIATION severe, open, blocks C16 (L32, L43); written at older HEAD (L9) | Missing approved entry in decisions.md (CRITICAL RISK, L374-L387) | OPEN, valid partial-codeword-length divergence + correction-semantics divergence; fix or explicit ruling needed (L206-207) | Separate open item unless ruling resolves (L39); D3-ECC option O1/O2 (L44) | **Yes** — disposition fix marks D3 OPEN/blocks C16; crosscheck flags missing decisions.md entry; manual calls it undocumented. |
| **D4** | Silent-substitution allegation closable (L164); historical claim unverified (L189) | Was in pre-H8 version (not present in current code) (L380) | §2 corrects D4: no `_rs_decode`; strip-only `ecc_decode` 163–178; separate removed silent fallback (L24) | Historical claim grounded or dropped (L44); no global no-code-change (L25) | **Partial** — disposition fix grounds D4; crosscheck says it was in pre-H8 and absent now. |
| **D5** | Intentional design choice, not forbidden by exit criteria (L183) | Intentional design choice, not forbidden by exit criteria (L385) | Surface asymmetry; tests are definitions only (L193) | User/supervisor must declare native-only PyO3 exports (L49) | **No conflict** — all agree D5 is an asymmetry/definitions-only, not a criterion violation. |
| **Decisions.md entries** | None exist (Ruling A design under Ruling A) (L13-14) | No user-approved exception for D3 (L387) | Requires adding E6 entry for D3 (L206) | No exception by design under Ruling A (L36) | **Conflict** — every source says *no* exception exists by design, except disposition fix demands an E6 entry for D3. |

## Verdict

- **Criterion 16 status: PENDING** — currently blocked by the missing approved `decisions.md` entry for D3 (critical risk) and unresolved D1/D4/D5 scoping.
- **Inconsistencies**: D1 scoping (scoped vs retracted vs needs reconciliation), D3 documentation location (undocumented vs missing ledger entry vs open severe finding), D4 closure (pre-H8 vs fixed), D5 agreement (none).

## Required actions

1. Add **E6** approved entry in `decisions.md` for D3 (title "ReedSolomonECC::decode silent-fallback path (Rust vs Python)", APPROVED/N2, related PARITY.md:43, user vote ID TBD).
2. Reconcile D1: decide keep/remove from active count (manual retraction vs crosscheck scoped vs disposition "needs reconciliation").
3. Update `phase5-exception-ledger.md` to reflect D3 approval.
4. Rewrite Phase 5 evidence (`phase5-results/c16-divergence-review.md`) at current HEAD without retractions/stale headings.
5. Re-run criterion 16 verification after adding the entry.

---
**Result:** File written; status PENDING/CHANGES.

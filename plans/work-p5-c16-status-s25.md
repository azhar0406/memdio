# P5 C16 status refresh (session 25)

**Task:** compile the current C16 blockers (truncation, ECC divergence, D1–D5, open user decision boundary).
**Mode:** READ-ONLY. This file is the only write. No source, evidence, decision, ledger, `PARITY.md` or Git
file was modified; no test, build, benchmark, probe or network call.
**Capture:** 2026-12-17 (session 25), worktree `/home/node/work/memdio`, branch `phase5-parity`,
HEAD moving under concurrent sessions (`e1b9066` at read time). Facts below were re-checked live today.
**Sources:** worktree files, quoted at their own capture times; each row names its document.

---

## 1. Headline

| Item | Status |
|---|---|
| C16 (criterion 16) | **PENDING / BLOCKED** — not PASS |
| Original divergence review `phase5-results/c16-divergence-review.md` | **Truncated; preserved byte-exact** (see §2) |
| D3-ECC (fallback vs native ECC) | **OPEN — blocks C16** |
| D3 (corrupt partial-block boundary) | **OPEN** (separate from D3-ECC) |
| D1 (retracted framing claim) | Retracted; **record reconciliation still open** |
| D2 | **APPROVED (N1)** with corrected numbers |
| D4 | Corrected claim; historical allegation to ground or withdraw |
| D5 (PyO3/export scope) | **Unclassified** — needs a user/supervisor scope declaration |
| User decision (O1 / O2 / defer) | **OPEN** — no ruling recorded; no C16 E7/E8 entry in `decisions.md` |

Criterion contract: `plans/phase5-exit-criteria.md:20` requires “No divergent shipped path or unapproved
exception remains”, proven by a manual code-path review plus an approved `decisions.md` entry for every
intentional deviation, recorded in Phase 5 evidence.

---

## 2. Truncation blocker

- `phase5-results/c16-divergence-review.md` is the primary C16 divergence review, committed already
  truncated. No earlier complete version was found (`plans/work-p5-c16-truncation-audit-s24.md`).
- Re-verified live today: 15,496 B, 243 terminated lines (244 split lines), SHA-256
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, last bytes `` (`#[ `` with no
  trailing newline, `git status` clean (tracked, unmodified).
- It contains no complete D5 analysis/verdict, no final D1–D5 register and no overall criterion verdict.
- Approved route: `plans/work-p5-c16-completion-plan-s24.md` (APPROVED by
  `plans/review-p5-c16-completion-plan-s24.md`) to write a **companion completion** with sections §A–§H,
  preserving the original byte-exact.
- Current companion state: only a **DRAFT** exists (`plans/phase5-c16-truncation-companion-draft-fix-s24.md`,
  superseding `…-draft-s24.md`); its own review (`plans/review-phase5-c16-truncation-companion-draft-s24.md`)
  is CHANGES_REQUESTED. Verification points for the companion are listed in
  `plans/work-p5-c16-companion-verify-s24.md`. The companion write to `phase5-results/` is still behind
  the hard authorization gate (pre-write hash match + explicit authorized task naming the path).
- Merely completing prose or restoring a D5 heading cannot produce PASS; the completion plan requires
  C16 to stay PENDING until D3 and D5 are resolved.

---

## 3. ECC divergence (D3-ECC)

- `plans/work-p5-c16-deviation-disposition-fix-s24.md:29–40,201–210`: installed-pair valid
  partial-codeword discrepancy — a 37-byte example returns 37 bytes in the Python fallback and 5 in
  native; fallback short-block length handling and correction semantics differ.
- The installed `.so` is C12-rebuilt but not tied to source (`plans/work-p5-c16-decision-options-s24.md:14–40`).
- Disposition: **OPEN, blocks C16**. Boundary: D3-ECC is the shipped name-level divergence on valid
  inputs plus corruption handling; D3 is the Rust-side partial-block error arm
  (`plans/work-p5-c16-ecc-boundary-summary-s24.md`, `plans/work-p5-c16-ecc-mismatch-audit-s24.md`,
  `plans/work-p5-c16-ecc-test-matrix-s24.md`).
- The earlier "C5 is Phase 5" style conflation does not apply here; the D3-ECC scope note was corrected
  in `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md` (RC1: Rust `decode_bytes_with_header` checks
  payload CRC before ECC and then uses `ecc.unwrap_or_else(|_| payload.to_vec())`; it does not reject an
  ECC `Err` via `None`).

---

## 4. Deviation register D1–D5 (current state)

| ID | Item | Status | What remains |
|---|---|---|---|
| **D1** | Retracted framing claim (Rust `encode()` allegedly omits ECC/zlib) | **Retracted** — both paths frame zlib + RS + header (`plans/work-p5-c16-deviation-disposition-fix-s24.md:169–179,201–206`) | Reconcile the primary review, crosscheck and manual inventory before removing it from the active count; state the bounded conclusion, not all-byte equivalence. A stale register classification remains in `plans/work-p5-c16-crosscheck-fix-s24.md:25–38` |
| **D2** | FFT segment numbers | **APPROVED (N1)** with corrected numbers (`plans/work-p5-c16-completion-plan-s24.md:65,91,96`) | Corrected grids recorded in the completion plan; behaviour-equivalent per `PARITY.md` §1.3 |
| **D3** | Corrupt trailing-partial-block boundary | **OPEN** (`plans/work-p5-c16-decision-options-s24.md:126–152`) | Verify full-frame CRC coverage/order on both caller paths; create a valid same-input corrupt-final-block example; record both outcomes; classify against `PARITY.md:42` (N1) / `:43` (N2). Resolve by parity fix, authorized scope decision, or user-approved exception in `decisions.md` |
| **D3-ECC** | Fallback vs native ECC mismatch | **OPEN, blocks C16** (§3) | O1: fix fallback + boundary matrix + source-matched build/probe. O2: explicit user-approved E7/E8 exception with exact scope. Option C (defer) leaves C16 pending |
| **D4** | Historical silent-substitution claim | Corrected claim recorded | Ground the historical claim in source/commit or withdraw it; confirm shipped paths. Does not close D3-ECC |
| **D5** | PyO3/export asymmetry | **UNCLASSIFIED** (`plans/work-p5-c16-deviation-disposition-fix-s24.md:183–197`) | User/supervisor declaration whether native-only exports (`mc3m_encode_py`/`mc3m_decode_py` registered; `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` not PyO3-wrapped) are harness utilities or shipped; evidence matching that declaration (executed outputs, not definitions) |

---

## 5. Open user decision boundary

- The decision space (`plans/work-p5-c16-decision-options-note-s24.md`, neutral summary of the APPROVED
  options draft `plans/work-p5-c16-decision-options-s24.md`):
  - **O1** — align the fallback implementation (code-fix route, with implementation and parity-evidence
    obligations).
  - **O2** — explicitly accept a documented difference (requires an explicit **user vote** approving the
    exception and its exact scope; implementers or supervisors cannot approve it unilaterally).
  - **Defer** — leaves C16 pending; counts as neither O1 nor O2 closure.
- No option is preferred by the options documents, and no C16 E7/E8 ruling was found in `decisions.md`.
- Remaining decision items: D3-ECC route (O1/O2), D3 classification, D4 grounding, and the D5
  scope declaration; then C16 completion after the missing evidence-file sections are completed.
- A user exception does not substitute for source-matched build/probe evidence where C16 claims a
  source-tied implementation result, and N2 alone is not an exception.

---

## 6. Cross-cutting completion gates

1. Preserve the original truncated review byte-exact; author and review the companion completion.
2. Reconcile decision/evidence records; update `plans/phase5-exception-ledger.md` only after a decision
   and evidence exist (no prefilled exception).
3. Do not mistake D4's correction or D1's retraction for ECC/D3 closure, nor D5 definitions for executed
   equivalence, nor an approved options document for a user choice.
4. C16 PASS only after the companion review, technical evidence, user decisions (where required) and
   ledger/evidence reconciliation all support `phase5-exit-criteria.md:20`.

## 7. Read-only result

This refresh selects no route, decides no scope, authorizes no code/evidence/decision edit and claims no
C16 closure. It restates the blockers from the cited documents as of session 25.

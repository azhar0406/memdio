# P5-C16-CRITERIA-EXACT-AA-S26 — criterion-16 exact text (with line number)

**Task:** Quote criterion 16's exact text from `phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision or evidence file was
edited; no Git mutation; no network; no benchmark. The file was read statically.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity (re-measured live)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Lines (`wc -l`) | **29** |
| Bytes (`wc -c`) | **6,116** |
| SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-16 line | **L20** |

## 2. Criterion 16, exact text (line 20, byte-exact)

> `16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**`

- **Line:** L20 (237 characters, single line, newline-terminated).
- **Requirement:** no divergent shipped path and no unapproved exception remains.
- **Proof:** a **manual code-path review**, confirming that **every intentional deviation** has an
  **approved entry in `decisions.md`** and is **recorded in Phase 5 evidence**.
- **Scope:** `**Local-only.**`

## 3. Context / cross-reference (no re-run)

- Criterion 16 is a **documentation/approval gate**, not a command: its proof is a recorded manual
  code-path review plus the matching `decisions.md` entry, both of which must be captured as Phase 5
  evidence.
- This is the gate the C16 **companion draft** family (recorded in this session) addresses: the
  `phase5-c16-truncation-companion-draft-s24.md` draft and its fix (`…-draft-fix-s24.md`), whose
  closing lines state the companion write to `phase5-results/` "remains behind the authorization
  gate; C16 stays PENDING/BLOCKED and no route/exception/approval is selected" — i.e. until the
  approval (an `decisions.md` entry) lands, criterion 16 is **not yet satisfied**. The review of that
  draft (`review-phase5-c16-truncation-companion-draft-s24.md`) attests the underlying
  `phase5-results/c16-divergence-review.md` is byte-identical to HEAD
  (`f8c77bdc…c1da`, 15,496 B) and that "repair-plan fix2 is not represented as approved."
- This cross-reference is recorded for context only; the task's deliverable is the verbatim text of
  criterion 16 above, and no command was run.

## 4. Conclusion

Criterion 16 is quoted verbatim above from `plans/phase5-exit-criteria.md` **L20** (237 chars):
*"No divergent shipped path or unapproved exception remains. Proof: record manual code-path review
and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in
Phase 5 evidence. **Local-only.**"* It is a manual-review / approval gate whose satisfaction depends
on an approved `decisions.md` entry for each intentional deviation — consistent with the C16
companion-draft status (PENDING/BLOCKED, approval not yet selected). **0 discrepancies; no command
run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
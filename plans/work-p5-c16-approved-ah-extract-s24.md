# P5 C16 Approved A-H Extract (s24)

**Date:** 2026-12-17 UTC
**Reference:** `plans/work-p5-c16-completion-plan-s24.md` (Approved)
**Purpose:** Extract the exact verbatim content items for Sections A through H of the C16 completion companion file.

---

## Verbatim Completion Requirements

### §A — D5 completion
- **Focus:** PyO3 export/caller scope (`lib.rs:712–713` wrap `mc3m_encode_py`/`mc3m_decode_py`; re-export at `lib.rs:42`; `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` **not** PyO3-exported).
- **Requirement:** State whether absence in `memdio_rs` is a shipped divergence or out-of-scope, **evidence-based** (no assertion without a caller/usage check). If unresolved, mark D5 **UNFINISHED**, not UNDOCUMENTED-DEVIATION.

### §B — Corrected deviation-register summary table
- **Focus:** a row per D1–D5 with heading-vs-corrected status, `decisions.md` entry or "none", evidence file or "none", and disposition.
- **Requirement:** D1/D4 marked retracted/rescinded (stale headings fixed).

### §C — D3 independent re-analysis (RC1)
- **Focus:** Full-block vs partial-block for **both** Rust and Python, caller-fallback behavior, CRC-before-ECC and conditional zlib, the relevant existing tests.
- **Requirement:** List of **unproven outcomes flagged as risks** (no asserted `Ok(String)` difference). Conclude D3 is **open/risk**, not confirmed-divergent.

### §D — `decisions.md` cross-check
- **Focus:** Map every intentional deviation to an approved entry (Ruling A `v179709661` closes H7/H8 = E1/E2-signal; Ruling B `v1797096405` = per-surface assertions).
- **Requirement:** List any deviation with **no** entry — D3 and D5 are the candidates; the criterion is failed for those **only if** they are confirmed intentional+shipped.

### §E — Phase-5 evidence-record confirmation
- **Focus:** Confirmation of evidence files for remaining deviations.
- **Requirement:** Name the evidence file or state "no evidence record exists".

### §F — Criterion-16 conclusion / verdict
- **Focus:** Disposition of the criterion.
- **Requirement:** C16 = **PENDING**. No pre-authorized exception. resolution depends on the three paths: (1) Corrective parity fix, (2) Reviewed finding of no divergence, or (3) Separately user-approved exception.

### §G — HEAD provenance
- **Focus:** Correlation between primary review (`c1ec536`) and completion (`387ac31`).
- **Requirement:** List the Rust source/test/`decisions.md` files changed between them (`git diff --name-status c1ec536..HEAD`).

### §H — Read-only / files-changed closing
- **Focus:** Mode note mirroring the original review L9.
- **Requirement:** State it as a read-only completion.

---

## Summary of A-H Structural Requirements

The completion file is a **companion document** that:
1. Cites the truncated original (`sha256 f8c77bdc...`, 15,496 B).
2. Supersedes the register.
3. Records the current HEAD.
4. Implements the verbatim requirements of §A–§H.

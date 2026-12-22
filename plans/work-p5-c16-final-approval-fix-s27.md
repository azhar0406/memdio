# P5 C16 — final-approval decision-owner correction + honest closure status (s27 fix)

**Task:** apply the single required change from
`plans/review-work-p5-c16-final-approval-s26.md` (CHANGES_REQUESTED): correct the
decision-owner claims in §§0, 6, and 7 of
`plans/work-p5-c16-final-approval-s26.md`, distinguishing decisions actually reserved to the
user from technical evidence/review tasks and SUPERVISOR authorization gates, preserving the
U7 supervisor ownership, and stating the honest current closure status.
**Mode:** READ-ONLY apart from this report file. `plans/work-p5-c16-final-approval-s26.md` was
read but **not** edited (the fix is documented here, not applied in-place), and no source,
evidence, plan, decision, companion or review file was edited, created, moved or deleted; no
Git mutation; no test, build or benchmark; no network.
**Citations.** `opt` = `plans/work-p5-c16-unblock-options-s26.md`; `rev` =
`plans/review-work-p5-c16-final-approval-s26.md`; `s26` =
`plans/work-p5-c16-final-approval-s26.md`; `exit` = `plans/phase5-exit-criteria.md`.

---

## 0. The required change, applied

The s26 report overstated the decision gate and conflated **adjudication** (user rulings) with
**evidence/review work** (DEV + REVIEWER) and **authorization** (SUPERVISOR gates). The authoritative
decision map is in `opt` (U4/U5/U6 sections `:134–186` and the disposition at `:153–165`, `:281–282`).
The corrected owner model is:

| Decision | What it actually is | Owner (corrected) | `opt` |
|---|---|---|---|
| **U1** — O1/O2 route for D3-ECC/C16 (the disposition) | USER's choice of resolution route (R1 fix · R2 exception · R3 defer · R4 no-divergence) | **USER** | `:55–92` |
| **U2** — O1 sub-choice (strip-only vs add-correction) | USER's choice of exact fix scope after R1 | **USER** | `:138–148` |
| **U3** — O2 exception scope | explicit USER vote; implementers/supervisors **cannot** approve (`:100–101`) | **USER vote** | `:95–133` |
| **U4 — D3** (corrupt trailing-partial-block boundary) | evidence + classify → `D3-a` **DEV + REVIEWER** (SUPERVISOR authorizes); `D3-b` no-divergence → **REVIEWER**; only `D3-c` (accepting a confirmed divergence) → **USER** | DEV+REVIEWER / REVIEWER / **USER only for D3-c** | `:134–152` |
| **U5 — D4** (historical silent-substitution claim) | `D4-a` ground → **DEV + REVIEWER**; `D4-b` withdraw/annotate → **DEV + REVIEWER** (SUPERVISOR authorizes companion via U7); `D4-c` bounded citation → **REVIEWER**. D4 alone needs **no** USER vote. | DEV+REVIEWER / REVIEWER — no user vote | `:152–165` |
| **U6 — D5** (export/surface asymmetry) | surface classification **may be declared by USER or SUPERVISOR** | **USER or SUPERVISOR** | `:168–186`, `scope :281–282` |
| **U7** — evidence-register gate | accept the register form before the companion is written | **SUPERVISOR** (preserved) | `:186–214` |

**Summary of the corrected owner split:**
- **User-reserved (adjudication):** O1/O2 disposition (U1), the O1 sub-choice (U2), the O2
  exception scope (U3), **D3-c** (accepting a confirmed divergence), and any exception/scope
  ruling. D5's surface classification (U6) is user **or** supervisor.
- **DEV + REVIEWER (technical evidence):** D3-a, D4-a, D4-b, D4-c.
- **REVIEWER (finding):** D3-b (no-divergence), D4-c (bounded citation).
- **SUPERVISOR (authorization gates):** U7; the D3-a and D4-b authorizations; the companion-write
  authorization. Only **D3-c** among D3 is USER-owned — confirming divergence, classifying, and
  correcting are not.

---

## 1. Corrections to the s26 report (§§0, 6, 7)

The following in `s26` are **corrected here** (the original file is left untouched; this is the
record of what changes and why):

### §0 — Bottom line
- **Before:** "the outstanding choices (O1 vs O2 vs defer, **D3/D4/D5 classification**, the gated
  companion) are **user-only**."
  **Corrected:** the O1/O2 disposition (U1) is user-only; but D3/D4 classification is **not** —
  D3-a/D4-a are DEV+REVIEWER evidence tasks, D3-b/D4-c are reviewer findings, and only **D3-c**
  (accepting a confirmed divergence) is a USER ruling. D5's surface classification is a **USER or
  SUPERVISOR** declaration, not strictly user-only. The gated companion is a **SUPERVISOR**
  authorization (U7), not a user decision.
- **Before (table, "Deciding party"):** "**User** — U1–U6 rulings plus a supervisor evidence-register
  gate (U7)."
  **Corrected:** "**User** — O1/O2 disposition (U1), O1 sub-choice (U2), O2 exception scope (U3),
  D3-c, and (optionally) D5 classification (U6). **SUPERVISOR** — U7 and the D3-a / D4-b /
  companion-write authorizations."

### §6 — The approval blockers table
- **U4 (D3):** was **USER** → corrected to **DEV + REVIEWER** for evidence + classify (`D3-a`),
  **REVIEWER** for a reviewed no-divergence (`D3-b`); **USER only for `D3-c`** (accepting a
  confirmed divergence). (`opt :134–152`)
- **U5 (D4):** was **USER** → corrected to **DEV + REVIEWER** (`D4-a` ground, `D4-b` withdraw/
  annotate with SUPERVISOR authorization), **REVIEWER** (`D4-c` bounded citation). D4 alone does
  **not** require a USER vote. (`opt :152–165`)
- **U6 (D5):** was **USER** → corrected to **USER or SUPERVISOR** declaration. This session's vote
  **v1797597553** declared **D5-h** (harness-only). (`opt :168–186`; `scope :281–282`)
- **U7:** unchanged — **SUPERVISOR** (preserved).

### §7 — What would close C16
- **Before:** "1. **User rulings U1–U6** …" (treating all of U1–U6 as user rulings).
  **Corrected:** user rulings are **U1 (O1/O2 disposition), U2 (O1 sub-choice), U3 (O2 scope),
  D3-c, and optionally U6 (D5 classification)**; the technical evidence (D3-a, D4-a/b/c) and the
  SUPERVISOR gates (U7, D3-a/D4-b authorization) are separate. Keep the remainder of §7 (completed
  evidence record, reviewed companion, U7 acceptance, final APPROVED review) as written.

---

## 2. Honest current closure status (capture-bound; no verdict created here)

| Item | Status | Basis |
|---|---|---|
| **D3-ECC fix** | **APPROVED** — decision-scope fix bound by review `review-work-p5-c16-d3ecc-decision-scope-fix-s24.md` | `s26 §3` review 5; `opt :95–133` (O2-core closes D3-ECC) |
| **Live-experiment fix** | **Under review** — its review `review-work-p5-c16-d3-live-experiment-s27.md` exists; not yet a closure | `opt :138–148`; `D3-a` evidence still to land |
| **D4 fix / audit** | **Pending** — historical claim needs grounding/withdrawal (D4-a/b), no USER vote required | `opt :152–165` |
| **D5-h declaration** | **In vote** — **D5-h (harness-only)** declared by session vote **v1797597553**; surface classification is USER-or-SUPERVISOR | `opt :168–186`; `U6` corrected above |
| **Companion fix** | **In progress** — completion draft `phase5-results/c16-divergence-review-completion-s24.md` present (10.7 KB) and the `plans/` draft-fix (45.6 KB) exist; companion-write needs U7 authorization | `s26 §5` |
| **Final sign-off** | **Pending** — no review names the final evidence/companion and certifies criterion 16 (`exit :20`) | `s26 §3, §7` |

Net: C16 is still **PENDING/BLOCKED** (not PASS) — the D3-ECC decision is APPROVED and D5-h is now
declared, but the live-experiment fix is under review, D4 fix/audit is pending, and the final
sign-off does not exist. This does not change any prior verdict; it corrects who must act on each
item.

---

## 3. Read-only statement

No file other than this report was written; no Git mutation, no network call, no test, build or
benchmark. The s26 report was read for citation only and left unedited. Evidence came from
`grep`, `sed`, `nl`, `ls`, `wc`, and `git status` — read-only against the shared worktree.

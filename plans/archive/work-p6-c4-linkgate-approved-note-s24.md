# P6 C4 link-gate remediation ownership — APPROVED note (s24)

**Purpose:** one-page summary of the **approved** link-gate remediation ownership picture for C4, with
exact references. The analysis `plans/work-p6-c4-linkgate-analysis-s24.md` (300 lines) was
**APPROVED** by `plans/review-p6-c4-linkgate-analysis-s24.md` (28 lines, verdict APPROVED, no required
changes).

**Mode:** READ-ONLY. No checklist, plan, script, source, evidence, or Git object was modified; only
this note was written. No test, build, or benchmark was run. Facts are re-read from the cited files.

**Filename note:** the task named `plans/work-p6-c4-consolidated-fix2-s24.md`, which **does not exist**.
The actual consolidated file is `plans/work-p6-c4-consolidated-fix-s24.md` (used below). No
`*-consolidated-fix2-*` file exists in `plans/`; the later C4 checklist is
`phase6-c4-execution-checklist-rewrite-fix2-s24.md`.

**Approval scope caveat (important):** the review APPROVED the *analysis* — i.e. confirmed that the
defects (L1–L5, V1–V5) and measurements reproduce and that its options are correctly labelled
proposals. **It did not approve any remediation.** The analysis's own §6.1 states "No resolution is
approved here" and "Owner names are placeholders." Every ownership assignment below is therefore a
**pending decision for the plan owner / supervisor**, not an authorized assignment; C4 stays
**BLOCKED** until one is recorded.

---

## 1. Why the link gate blocks C4 (approved findings, with refs)

| # | Defect | Exact location | Evidence |
|---|---|---|---|
| L1 | Cycle: C4's strict gate assigns remediation to C6, but C6 is read-only and runs after C4/C5 | checklist `:136–142`; plan `:181`, `:191` | review RC1-MET; analysis §1 L1, §2.3 |
| L2 | "link-fix plan/C6 owns remediation" is an unapproved s23 read-only analysis that actually assigns work to **C3**, not C6 | checklist `:140–141`; prep `:366`; link-fix plan `:78–92` | review RC1-MET; analysis §2.1, §2.3 step 5 |
| L3 | Gate unreachable by any C4-owned edit: 100 of 101 live failures target absent `.cao-tasks/20261205-phase0-resume/*` (21 distinct); 258 more in snapshot trees | measured; analysis §2.2 | review re-ran checker: 359 = 101 live + 258 snapshot |
| L4 | Checker-config tweak (`add "venv" to SKIP_DIRS`) assigned to C6, contradicting "file set: none" | plan `:263` vs `:181` | review RC1-MET; analysis §2.1 |
| V1 | Gate 3 requires a *corrected* validator, while §3 makes correction optional | checklist `:126` vs `:91–94` | review RC2-MET |
| V2 | No role owns producing/reviewing/testing the validator; no chunk may write `scripts/` | plan `:161–188`; no file exists | review confirmed `scripts/` has only 3 files; validator embedded in prep `:160–239` |
| V5 | Fail-open semantics (`lexists`, uncaught IO errors, substring predicates) make exit 0 insufficient | checklist `:81–88`; prep `:162–165`, `:245` | review RC2-MET |

Live measurement (analysis §2.2, `2026-12-17T09:01:30Z`, re-run in review): `check_relative_links.py
--root .` → exit 2, `Scanned 2126 Markdown files, 890 relative link(s)`, `OK=531 WARN=0 FAIL=359`;
`--strict` identical. Of 101 live failures, **100** target `.cao-tasks/*` (21 distinct names, walker
skips `.cao-tasks` per checker L29) and **1** is the `phase3-wheel极matrix.md` typo at
`plans/phase3-linux-targets.md:320`. **Counts drift** (review addendum; consolidated-fix `:153` also
cites `OK=528 WARN=0 FAIL=344`) — no count is a current expected value; record the gate as
policy-qualified (exact command, exclusion flag, UTC, counts), never a bare "green" claim.

---

## 2. Approved ownership picture — who must do what (all pending decision)

**Link gate** — analysis §4.1, §5 (R-L1 preferred, R-L2 fallback; neither approved):
- **R-L1 (preferred):** a **named pre-C4 link-gate owner** (new pre-C4 chunk, or explicitly widened
  C3), independent of C4 and not C5/C6, owns before C4: (a) the single typo repair
  `plans/phase3-linux-targets.md:320`; (b) a checker-policy decision treating `../.cao-tasks/*` and
  `phase5-results/source-snapshot*/tree/**` as excluded/warned, documented in the checker docstring
  and evidence note; (c) the exact gate-command evidence run. Requires a **plan amendment** (checker
  lives in `scripts/`; the typo file is not in C3's move-only file set). Refs: analysis `:140–159`,
  `:228–231`.
- **R-L2 (fallback):** keep C4 blocked and record an **authorized phase-level waiver** naming the
  excluded target classes, with a decision ID and post-exclusion `FAIL=0`. Refs: analysis `:161–165`.
- **R-L3 (rejected):** creating 21+ placeholder files under `.cao-tasks/…` fabricates session evidence
  and leaves the 258 snapshot failures — do not adopt. Ref: analysis `:167–169`.
- **Text fixes regardless of option:** replace checklist `:140–141`; delete/rewrite prep `:366`;
  strike the moot `venv` C6 row at plan `:263` vs `:181`; record the gate as policy-qualified. Refs:
  analysis `:171–176`, §5 item 1 (`:228–231`).

**Validator** — analysis §4.2, §5 (R-V1 preferred, R-V2 alternative; neither approved):
- **R-V1 (preferred):** a **named validator owner outside C4/C5/C6** with an explicit file set —
  source `scripts/c4_verify.py`, tests `scripts/tests/c4_verify/`, evidence
  `plans/work-p6-c4-validator-evidence-s24.md` (analysis `:180–192`). Source hash recorded; the
  positive/negative/access-error/malformed-date/duplicate/wrong-section/missing-marker matrix run
  and recorded **before C4**; independent review before C4; C4 runs it read-only.
- **R-V2 (no-new-files):** pin the validator exactly as embedded in prep `:160–239`, record its hash,
  and replace gate 3 with enumerated independent checks by a verifier who is not C4 (analysis
  `:194–203`). Still needs an explicitly assigned independent verifier (none today).
- **Wording:** gate 3 must name the validator hash, owner, and pre-use test matrix; remove the "If the
  validator is modified" conditional (analysis `:205–209`, §5 items 2–3 `:233–238`). In both options
  the unmodified script's exit 0 is **supporting evidence only**.

**Gate order (proposal)** — analysis §4.3 `:211–225`: order 1 = plan owner amends the execution plan
(add link-gate owner and validator owner, strike C6 checker tweak, fix row 9/check 2/row-10 texts)
before C4; order 2b = link-gate owner policy/waiver + typo + evidence run blocks C4 gate 5; order 2c
= validator owner corrected/pinned validator + test matrix + independent review blocks C4 gate 3.

---

## 3. Alignment with the consolidated checklist (context, not an approval)

`plans/work-p6-c4-consolidated-fix-s24.md` **keeps C4 BLOCKED** and records the same unresolved
ownership: `:153` calls link remediation ownership "unresolved and the strict-link gate remains
BLOCKED" and requires an approved independent pre-C4 owner **or** an approved dependency/ownership
amendment, with C6 explicitly not an implementation owner; `:163` repeats "Strict link gate and its
remediation ownership remain blocked." Validator ownership is "mandatory precondition" at `:102–119`
(maintainer appointed by C4 supervisor/plan owner, not C4/C5/C6; independent review; acceptance by
C4 supervisor/decision owner; role-holder names recorded before preparation). Independent E3 owner
not defaulted to C5 at `:30`. Review addendum notes fix2 (`08:58:53Z`) commits to L1+V1 but a review
has since appeared (`09:27Z`) — role names without an actual supervisor assignment do not by
themselves unfreeze C4, and `WARN=100` is questionable under `--strict` (which rejects warnings).

---

## 4. Bottom line for the decision owner

1. The analysis is **APPROVED** as an accurate defect/measurement record; it approves **no** owner.
2. To unblock C4, a decision record must: name the pre-C4 link-gate owner and scope (R-L1) or approve
   a waiver (R-L2); name the validator maintainer/reviewer/acceptance authority and path (R-V1/R-V2);
   and amend the execution plan to remove the C6 cycle.
3. Until then, C4 gate 5 (strict link) and gate 3 (validator) are **BLOCKED**; C4/phase signoff is
   blocked. No fresh-but-red checker run and no validator exit 0 suffices.

**Refs:** review `plans/review-p6-c4-linkgate-analysis-s24.md` (APPROVED, 28 lines); analysis
`plans/work-p6-c4-linkgate-analysis-s24.md` (300 lines, §§1–8); consolidated context
`plans/work-p6-c4-consolidated-fix-s24.md` (`:30`, `:102–119`, `:153`, `:155`, `:163`). Read-only; no
mutations.

---

*Prepared for P6-C4-LINKGATE-APPROVED-NOTE (s24). Read-only; no benchmark.*

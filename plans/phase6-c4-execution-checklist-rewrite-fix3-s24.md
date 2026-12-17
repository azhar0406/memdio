# Phase 6 C4 execution checklist — rewrite fix 3 (session 24)

**Task:** resolve the required change in
`plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` (CHANGES_REQUESTED) against
`plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md`, preserving the verified strict
link-gate measurement and all gates. This file supersedes fix 2 where they differ.

**Mode:** READ-ONLY. No source, plan, decision, checklist, checker or evidence file was
edited; no commit, push, tag or remote action; no benchmark. Only this report file was
written.

**Capture / measured read:** 2026-12-17T09:40–09:42Z, branch `phase5-parity`, HEAD
`a10cb349d3444e9e6f0ec408d0634701372550c6`.

**Verdict:** C4 remains **BLOCKED / not executable**. The RC1 dependency/ownership issue is
documented with proposed routes, but **link-gate semantics remain unresolved** and **RC1 is
not closed**: L1's proposed non-strict `FAIL=0, WARN=100` run does not satisfy the existing
C4 criterion (zero broken links, `--strict`, which also rejects warnings) absent an explicit
recorded acceptance-owner decision. RC2 (validator preparation/ownership/acceptance) is
retained unchanged from fix 2.

---

## 0. Review required change and closure

| Review required change | Disposition in this fix |
|---|---|
| **1. Do not treat L1's non-strict `FAIL=0, WARN=100` run as satisfying the existing C4 link criterion without an explicit acceptance-owner decision.** Reconcile L1 with the governing zero-broken/`--strict` acceptance requirement (the execution plan's older command is non-strict, but substituting it changes the gate). Require a recorded decision from the authority that owns the criterion before authorizing a non-strict WARN-tolerant gate, or state L1 remains blocked until its proposed policy satisfies the unchanged strict gate. Keep L3 separately labeled as a gate relaxation requiring acceptance-owner approval. Update the closure claim and summary: dependency issue documented with proposed routes, but link-gate semantics unresolved. | **Closed in §2–§4.** §2 states explicitly that L1's current policy yields `FAIL=0, WARN=100`, which fails the unchanged `--strict` criterion (`exit 2`), and cannot be adopted by plan amendment alone. L1 remains blocked unless either (a) an explicit recorded acceptance-owner decision authorizes a non-strict WARN-tolerant gate (a criterion change), or (b) the policy/checker is corrected to pass the unchanged strict gate (`FAIL=0, WARN=0`, exit 0). L3 is separately labeled a gate relaxation requiring acceptance-owner approval. §3 corrects replacement gate 5; §4 corrects the closure/status claims and preserves all gates. |

All other verified facts from fix 2 §1 and its RC2 sections (§3.1–§3.6) are retained by
reference and are not weakened here.

---

## 1. Verified strict link-gate measurement retained (time-bound)

At 2026-12-17T08:56Z (fix 2 capture; independently re-run by the review) the strict scan
reported:

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict --json /tmp/opencode/c4link.json
# exit 2;  Scanned 2111 Markdown files, 890 relative link(s).  OK=531  WARN=0  FAIL=359
```

The review verified the retained scan JSON and an independent strict rerun both report
`OK=531 WARN=0 FAIL=359`; the retained capture scanned 2,111 Markdown files. Breakdown of
the 359 failures (retained unchanged):

| Group | Failures | Detail |
|---|---:|---|
| Committed evidence snapshot trees | **258** | 86 in each of three scanned snapshot-tree layers; committed copies of live `plans/` files |
| Links to absent historical session artifacts | **100** | all `../.cao-tasks/20261205-phase0-resume/…`; `.cao-tasks/` is gitignored and absent (21 distinct targets across eight tracked `plans/` files) |
| One real broken link | **1** | `plans/phase3-linux-targets.md:320`: CJK character in `phase3-wheel极matrix.md`; real file `phase3-wheel-matrix.md` |

These facts are **time-bound**: a later scan had more Markdown files while retaining the same
target/failure totals; a later scan may report different counts. `531/0/359` is a captured
measurement, never a fixed expectation. `README.md`, `docs/`, `plans/phase-plan.md` and
`plans/stale-claims-recheck.md` were clean (0 failures) at that capture.

**Controlling acceptance semantics (unchanged):**

- The controlling checklist `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142`
  says C4's governing verification requires **zero broken relative links**, specifies the
  strict command `python3 scripts/check_relative_links.py --root . --strict`, and says the
  strict checker additionally rejects warnings; recording RED is not passing; signoff stays
  blocked until the applicable strict gate passes or a **separately authorized waiver**
  changes the gate.
- `scripts/check_relative_links.py` implements strict mode as exit 2 when broken links are
  present **or** warnings are present under `--strict` (exit 0 requires no warnings under
  strict). Therefore a policy producing `FAIL=0, WARN=100` exits 0 only in non-strict mode
  and exits 2 under `--strict`.
- The older execution-plan command at `plans/phase6-execution-plan.md:170` is non-strict
  (`python3 scripts/check_relative_links.py` → `missing=0`). That historical wording does
  **not** authorize substituting the weaker command for the controlling checklist's
  zero-broken/strict criterion; the conflict must be reconciled explicitly (see §2).

---

## 2. Corrected link-gate analysis and routes (RC1 — semantics unresolved)

### 2.1 Why C6, C3 and C4 still cannot own it (unchanged)

- **C6 is read-only and downstream** of C4/C5 (`phase6-execution-plan.md:181,183,191`); it
  has no implementation authority and must not be assigned link remediation.
- **C3's edit set excludes the checker and the eight affected plan files**
  (`phase6-execution-plan.md:163`); move-target grouping is not edit authority.
- **C4 cannot own it** without circularity (C4 is the gated chunk).
- No route is recorded, no owner is assigned, and the checker is red (`FAIL=359`). C4 must
  not run.

### 2.2 Corrected routes (no route authorizes weakening the criterion by itself)

**Route L1 — remediation under the strict criterion, or an acceptance-owner-approved
non-strict policy.** L1a (link-remediation owner fixes `plans/phase3-linux-targets.md:320`
only), L1b (checker-policy owner may edit `scripts/check_relative_links.py` only with
explicit scope authorization: snapshot-tree handling, historical-target policy, fixtures),
and L1c (plan owner records the exact command and policy reference) remain as in fix 2 §2.3.
However:

- Under the **currently proposed L1b policy** (snapshot trees skipped; 100
  `../.cao-tasks/**` targets classified as `WARN`), the result after L1a+L1b is
  `FAIL=0, WARN=100`; non-strict exits 0, but **`--strict` exits 2**.
- **L1 therefore does not satisfy the existing C4 link criterion and remains BLOCKED.**
  Neither a plan-owner amendment nor the older non-strict execution-plan command can lower
  the governing criterion on its own.
- To proceed, one of the following must be explicitly recorded **before** C4:
  1. **Strict-compliant L1:** revise the checker policy/implementation with fixtures so a
     contemporaneous `python3 scripts/check_relative_links.py --root . --strict` exits 0
     with `FAIL=0, WARN=0` under the unchanged criterion (for example by resolving the
     classification without adding warnings, subject to explicit checker-policy scope and
     review); plus the required plan amendment recording the exact command. Until that
     strict run is green, L1 stays blocked; or
  2. **Acceptance-owner decision for a non-strict WARN-tolerant gate:** an explicit
     recorded decision from the **acceptance owner** — the authority that owns the C4 link
     acceptance criterion (not merely the plan owner/supervisor recording a plan
     amendment) — approves changing the criterion to accept `FAIL=0` with the 100 historical
     warnings recorded. The decision must be recorded with its identifier/policy reference
     and the exact gate form; the plan/checklist must then be amended to that authorized
     form. Without that explicit decision, L1's non-strict `FAIL=0, WARN=100` run is **not
     acceptable C4 evidence**.

**Route L2 — rejected (unchanged).** Rewriting historical `../.cao-tasks/…` links edits
frozen-history plans and still fails on the 258 committed snapshot links; rewriting
committed evidence snapshots is tampering with evidence. L2 is not viable.

**Route L3 — separately labeled gate relaxation requiring acceptance-owner approval.**
Plan owner proposes amending C4's verification to a baseline-relative gate (`FAIL=0` over
live docs excluding committed evidence trees, plus no new broken link vs a frozen baseline
digest, with the 100 historical `.cao-tasks` links recorded as known-unavailable). This is a
**gate relaxation** of the approved strict acceptance criterion: it requires an explicit
recorded decision from the **acceptance owner**, separately from any plan-owner amendment
recording the command. L3 is kept labeled as such and is **not authorized** by this
document; the plan-owner/supervisor amendment alone cannot approve it.

All routes still require a plan amendment recording the exact command and file-scope
authorization for any editor; L1's non-strict form and L3 additionally require the
acceptance-owner decision; none is a C4 or C6 action.

### 2.3 Gate status today

**BLOCKED.** No route is recorded, no owner is assigned, no acceptance-owner decision exists,
and the strict checker is red at the verified time-bound measurement `OK=531 WARN=0 FAIL=359`
(exit 2). C4 must not execute.

---

## 3. Corrected replacement gate 5 text

This replaces fix 2 §2.5 (and the checklist's gate 5 for the purposes of this fix):

> **Link gate — BLOCKED; strict criterion unresolved.**
> At 2026-12-17T08:56Z, `python3 scripts/check_relative_links.py --root . --strict` (2,111
> Markdown files, 890 relative links) reported `OK=531 WARN=0 FAIL=359`, exit 2. Breakdown:
> 258 committed evidence-snapshot copies under `phase5-results/**/tree/**`, 100
> `../.cao-tasks/20261205-phase0-resume/…` links to gitignored, absent session artifacts in
> eight tracked `plans/` files, and 1 real typo at `plans/phase3-linux-targets.md:320`.
> These counts are time-bound, never fixed expectations; `README.md`, `docs/`,
> `plans/phase-plan.md` and `plans/stale-claims-recheck.md` were clean.
> The controlling checklist requires **zero broken relative links** and `--strict`, which
> also rejects warnings. C6 is read-only/downstream and C3's edit set excludes the checker
> and these files; C4 cannot own the fix.
> Proposed route L1 (fix typo; snapshot-skip + historical-target `WARN` policy) yields
> `FAIL=0, WARN=100`, which exits 0 only non-strict and **exit 2 under `--strict`**; it does
> **not** satisfy the existing gate and remains blocked. L1 may proceed only if its revised
> policy makes the unchanged strict run exit 0 with `FAIL=0, WARN=0`, **or** the acceptance
> owner records an explicit decision authorizing a non-strict `FAIL=0` WARN-tolerant gate
> (a criterion change) and the plan/checklist is amended to the authorized form. L2
> (rewriting historical links/evidence) is rejected. L3 (baseline-relative gate) is a
> separate **gate relaxation** requiring explicit acceptance-owner approval, not a
> plan-owner amendment alone.
> No route, owner, or acceptance-owner decision is recorded today; no green link claim and
> no C4/phase signoff exists. C4 remains blocked.

---

## 4. Corrected closure claim, status and gates preserved

### 4.1 Closure claim (corrected)

- **RC1 is not closed.** The dependency/ownership problem is documented with proposed named
  roles/scopes and approval requirements, and C6/C3 remain excluded as owners; however
  **link-gate semantics remain unresolved** (strict zero-broken/`--strict` vs L1's
  non-strict `FAIL=0, WARN=100`), and no acceptance-owner decision or strict-compliant L1
  policy is recorded. Gate 5 stays BLOCKED.
- **RC2 is retained unchanged from fix 2 §3**: independent validator owner V1 with
  deliverables/order/review/frozen hash, the 13-case mandatory test matrix, V2 fallback
  with five exact supplemental checks, no write location authorized until owner/scope
  approval, and validator gate 3 BLOCKED. Fix 2's gate 3 text remains in force unchanged.
- **Verified facts retained unchanged from fix 2 §1:** ordering (authorization/plan
  amendments precede E1; C1–C3 precede C4; C3 owns row 10; E3 owner not C5 by default; C4
  never amends its own verification source); D5 authorization gap (no D5-specific decision
  ID; D-006 move-not-delete precedent only; `phase-plan.md:63` user-only does not prove
  approval; `status.md:159` records completed state not approval event); P1–P8 limitations;
  ACTIVE dispositions; D5 line model and post-insertion simulation; placeholders are not
  evidence. `531/0/359` remains a time-bound strict measurement (§1).

### 4.2 Blocked gates (as of the measured read)

| Gate | Status |
|---|---|
| D5-specific authorization + addendum mechanism/scope + amended execution plan | **BLOCKED** (no decision recorded) |
| Independent E3 owner (row 10) and C3 ownership of row 10 | **UNASSIGNED**; C4 must not self-amend the recheck |
| P-input review (P7/P8/P11/P12) | **UNCONFIRMED** (P12 content predates the release cut) |
| Validator ownership/acceptance | **BLOCKED** (fix 2 §3 retained unchanged) |
| Link gate | **BLOCKED** — strict criterion unresolved; L1 non-strict `FAIL=0, WARN=100` does not satisfy it; L3 gate relaxation requires acceptance-owner approval; no acceptance-owner decision recorded |
| C4 execution itself | **NOT AUTHORIZED**; planning-only hold (D-003) stands |

No gate is waived, no owner is invented, no acceptance-owner decision is assumed, and no C4
edit, commit, source change or remote action is authorized here.

### 4.3 Status summary (corrected)

**BLOCKED.** C4 cannot execute. The dependency cycle/ownership question is documented with
proposed routes, but the link-gate semantics are unresolved: the verified strict measurement
remains `OK=531 WARN=0 FAIL=359` (exit 2, time-bound), L1's non-strict `FAIL=0, WARN=100`
result fails the unchanged strict criterion, and no acceptance-owner decision authorizes a
non-strict WARN-tolerant gate. L3 remains separately labeled a gate relaxation requiring
acceptance-owner approval. RC2 and all other gates are preserved as in fix 2; no gate is
waived and no edit is authorized.

---

## 5. Files

| Path | Status |
|---|---|
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | This fix (new; only file written) |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` | Prior fix under correction (read only) |
| `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` | Governing review (read only) |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | Controlling checklist gate 5 (read only) |
| `plans/phase6-execution-plan.md`, `scripts/check_relative_links.py` | Read only |

Read-only; no source, plan, decision, checker or evidence edit; no commit, remote action or
benchmark.

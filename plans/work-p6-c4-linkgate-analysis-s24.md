# P6 C4 — link-gate dependency and validator ownership analysis (session 24)

**Date:** 2026-12-17 UTC · **Capture:** `2026-12-17T09:01:30Z` · **HEAD:** `c53a224` on
`phase5-parity`
**Mode:** READ-ONLY. This file is the only artifact written. No checklist, plan, script, source,
evidence, or Git object was modified; no test, build, or benchmark was run. Two read-only
invocations of the existing link checker were made (no repo writes; JSON output to `/tmp/opencode/`).

**Inputs**

| Input | Lines / size | Role |
|---|---:|---|
| `plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` | 12 lines / 2,069 B | CHANGES_REQUESTED; source of the two required changes |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | 180 lines / 19,238 B | the checklist under repair |
| `plans/phase6-execution-plan.md` | — | chunk definitions, DAG, §8.4–8.6 link map/acceptance |
| `plans/phase6-c4-prep-s23.md` | — | §3 validator source and self-test, §6.3 captured exits |
| `plans/phase6-link-fix-plan-s23.md` | 9,641 B, mtime 03:27:50 | the "link-fix plan" the checklist names as remediation owner |
| `scripts/check_relative_links.py` | — | the strict checker and its exit semantics |
| live tree + checker output | — | measured at 09:01:30Z (see §2.2) |

---

## 1. Findings at a glance

| # | Defect | Type | Exact location | Severity |
|---:|---|---|---|---|
| L1 | C4 is blocked on the strict link gate, but remediation is assigned to C6, which is read-only and depends on C4/C5 | dependency cycle | checklist `:137–142`; plan `:181`, `:191` | **blocking** |
| L2 | "link-fix plan owns remediation" is a read-only s23 classification with no approval and no execution authority; it actually assigns the work to **C3**, not C6 | misattribution | checklist `:140–141`; prep `:366`; link-fix plan `:78–92` | **blocking** |
| L3 | The strict gate cannot pass by any C4-owned edit: 100 of 101 live failures target `.cao-tasks/20261205-phase0-resume/*` (21 distinct targets), which the walker deliberately skips; 258 more come from snapshot trees | gate unachievable as scoped | measured §2.2 | **blocking** |
| L4 | The checker-config tweak needed by the plan's own gate is assigned to C6, contradicting C6's "file set: none" | ownership contradiction | plan `:263` vs `:181` | high |
| L5 | The checklist repeats prep's ownership sentence without resolving it | inherited defect | prep `:366` | high |
| V1 | Gate 3 requires a **corrected** validator, but §3 makes correction conditional and allows retaining the original | internal contradiction | checklist `:126` vs `:91–94` | **blocking** |
| V2 | No role owns producing/reviewing/testing the corrected validator; no chunk may write `scripts/` | unassigned owner | plan `:161–188`; no file exists | **blocking** |
| V3 | No write location is named for validator source, fixtures, or outputs; Phase 6 has no results directory convention | unspecified paths | checklist §3; plan (no `phase6-results/`) | high |
| V4 | Positive/negative/access-error tests are required "before relying on it" but are not sequenced as a gate item | ordering | checklist `:88–94`, `:126–130` | high |
| V5 | Fail-open semantics (P1/P2 `lexists`, uncaught IO errors, substring predicates) make an exit 0 insufficient | test-design | checklist `:81–88`; prep `:162–165`, `:245` | high |

---

## 2. Link gate — evidence

### 2.1 What each document says

| Source | Quote (line) |
|---|---|
| Checklist gate 5 (`:136–142`) | "**Strict link gate:** C4's governing verification requires **zero broken relative links**; the strict checker additionally rejects warnings. Record a contemporaneous run of `python3 scripts/check_relative_links.py --root . --strict`. … The link-fix plan/C6 owns remediation; keep C4/phase signoff blocked until the applicable strict gate passes or a separately authorized waiver changes the gate." |
| Plan C6 (`:179–182`) | "**Chunk C6 — Verification engineer** … **File set it may edit (disjoint):** none — read-only runs of the §3 acceptance checks; may write a verification note **only** if a check fails. … **Dependencies:** C1, C2, C3, C4, C5." |
| Plan DAG (`:191`) | "`C1 → C4`, `C2 → C4`, `C3 → C4`, `C4 → C5 → C6`" |
| Plan C3 (`:161–164`) | "**File set it may edit (disjoint):** `plans/README.md` (new) + leaf moves into `plans/archive/` … No other file." |
| Plan §8.4 row 2–5 (`:263`) | "onnxruntime `Privacy.md` links in bare `venv/` … **C6 (verification engineer)** — checker-config tweak … Add `"venv"` to `SKIP_DIRS`" |
| Plan §8.5 Gap B (`:267`) | "resolved by a one-line `SKIP_DIRS` config change (assigned to **C6**). Note: 85 `.cao-tasks` links are also present but handled separately or deferred." |
| Plan §8.6 (`:269–276`) | strict acceptance `FAIL=0 WARN=0`, exit 0; preconditions include "C6 adds `venv` to `SKIP_DIRS`" |
| Prep §6.3 (`:366`) | "the absolute gate is owned by the link-fix plan (`plans/phase6-link-fix-plan-s23.md`) and C6" |
| Link-fix plan header (`:1–4`) | "Session 23 … Read‑only source; no git mutating commands executed." |
| Link-fix plan §5.5 (`:78–84`) | "… a single coordinated effort by **C3** can resolve all broken targets without overlap." |
| Link-fix plan §6 (`:91–93`) | recommend adding a skip rule to `check_relative_links.py` and **creating** 21+ placeholder files |

### 2.2 Live measurement (`2026-12-17T09:01:30Z`, read-only)

| Run | Result |
|---|---|
| `python3 scripts/check_relative_links.py --root .` | exit **2**, `Scanned 2126 Markdown files, 890 relative link(s)`, `OK=531 WARN=0 FAIL=359` |
| same `--strict` | exit **2**, identical counts |
| Failure split | **101 live** (all under `plans/`) + **258** inside `phase5-results/source-snapshot*/tree/` |
| Live failure sources (8 files) | `plans/e6-verify-completion.md` (29), `plans/release-cut-workflow.md` (25), `plans/work-p5-master-evidence-index-s24.md` (15), `plans/phase3-wheel-matrix.md` (14), `plans/e6-acceptance-checklist.md` (9), `plans/phase3-linux-targets.md` (4), `plans/phase3-abi3-decision.md` (3), `plans/phase3-remote-runbook-mac.md` (2) |
| Live failure targets | **100** point at `../.cao-tasks/20261205-phase0-resume/*` (21 distinct names); **1** is the `phase3-wheel极matrix.md` typo at `plans/phase3-linux-targets.md:320` |
| Why `.cao-tasks` cannot resolve | `.cao-tasks/` exists but contains only `verification/`; `20261205-phase0-resume/` does not exist, and `SKIP_DIRS` contains `.cao-tasks`, so the walker never scans it while links to it still fail |

**Consequences.** (a) The strict target is unreachable without a checker-policy decision or an
authorized waiver, because those 100 links cannot be repaired by editing owned docs — the targets are
session artifacts outside the repository. (b) "Zero broken links" is also false for the plan's own
non-strict command, so the distinction between strict and non-strict does not create a viable
fallback. (c) The 258 snapshot-tree failures are an artifact of scanning archived copies under
`phase5-results/`, not of the live documentation set.

### 2.3 The dependency cycle, stated exactly

1. C4's gate 5 requires a green strict link gate (`:137–142`).
2. The same sentence assigns remediation to "link-fix plan/C6".
3. C6 may not edit anything (`:181`) and runs only after C4 and C5 (`:191`).
4. Therefore C4 waits on C6, and C6 waits on C4 → **cycle with a read-only node**, i.e. no execution
   order can satisfy gate 5.
5. The named "link-fix plan" is an unapproved s23 read-only analysis (no `review-phase6-link-fix-plan*`
   file exists). It assigns the work to **C3** (`:84`), not C6, and its proposals (create 21+
   placeholder evidence files, edit the checker) are outside C3's file set (`:163`).

The review's required change 1 targets exactly this and is **correct**; the checklist's §6 closure map
claims the cycle is eliminated, but gate 5 still contains the old sentence.

---

## 3. Validator ownership — evidence

### 3.1 The contradiction

| Location | Text | Effect |
|---|---|---|
| `:126–130` (gate 3) | "**Stale-claim verification:** corrected validator exits 0 with recorded diagnostics, and independent checks confirm …" | makes a corrected validator a pass condition |
| `:72–77` (§3 intro) | "Until corrected **or independently supplemented and tested**, its exit 0 is **not** sufficient evidence…" | permits the unmodified script if supplemented |
| `:90–94` | "**If** the validator is modified, rerun its positive and negative simulations … An independent manual comparison … is required **even if the current validator is retained**." | correction optional; no owner, no reviewer, no acceptance test list as a gate |

So the same document simultaneously (i) requires a corrected validator, (ii) makes correction
optional, and (iii) never says who corrects it, who reviews it, where it lives, or when its tests run.

### 3.2 No role can own it under the current plan

| Role | File set (`phase6-execution-plan.md`) | Can author `scripts/c4_verify.py`? |
|---|---|---|
| C1 | `docs/README.md` + 4 moves (`:151`) | no |
| C2 | `GEMINI.md`, `memdio-issues.md`, `README.md` L18–26 (`:157`) | no |
| C3 | `plans/README.md` + archive moves (`:163`) | no |
| C4 | `plans/phase-plan.md` addendum + kept-live stale docs (`:169`) | no |
| C5 | `plans/reference-manifest.txt`, `plans/archive/CONSOLIDATION-SUMMARY.md` (`:175`) | no |
| C6 | none — read-only (`:181`) | no |
| C7 | `docs/release/*` + `scripts/doc_drift_sweep.py` only (`:187`) | no (different script) |

No validator file exists today (`scripts/` contains `check_relative_links.py`,
`phase5_verify.sh`, `test_mac_runner_refusals.sh`; the validator is embedded in
`plans/phase6-c4-prep-s23.md:160–239`). The script's own self-test (`prep :249–270`) covers only
three simulated trees (unapplied → exit 1; applied → exit 0; two drift cases), and prep `:366`
records those as the §3 validator evidence.

### 3.3 Test-ordering gap

The review requires "The positive/negative/access-error tests must precede using its result for C4
acceptance" (review RC2). The checklist lists the required corrections per predicate (`:81–88`) and
says "Exercise positive, negative, missing-path and access-error fixtures **before C4 execution**"
(`:88`), but gate 3 (`:126–130`) does not require the test results as a precondition — it only
requires the validator's exit 0 "with recorded diagnostics". The gate order therefore still allows
using an
untested validator.

---

## 4. Proposed read-only resolutions (for the next fix; nothing executed here)

Each resolution is a proposal requiring plan-owner/supervisor approval; this analysis creates no
authorization.

### 4.1 Link gate (L1–L5)

**R-L1 (preferred): a named pre-C4 link-gate owner with explicit scope.**
Amend `plans/phase6-execution-plan.md` so that a new pre-C4 chunk (or an explicitly widened C3)
owns, before C4:

1. the single typo repair `plans/phase3-linux-targets.md:320` (`phase3-wheel极matrix.md` →
   `phase3-wheel-matrix.md`), and
2. a checker-policy decision for out-of-scope targets: treat `../.cao-tasks/*` and
   `phase5-results/source-snapshot*/tree/**` as excluded/warned (they are external session artifacts
   and archived copies), documented in the checker's docstring and in the evidence note, and
3. the evidence run of the exact gate command.

This requires a plan amendment because both actions exceed every current file set (checker:
`scripts/`; typo: `plans/phase3-linux-targets.md`, which C3 may only move). The chunk must be
independent of C4 (it precedes it) and may not be C5/C6.

**R-L2 (fallback): keep C4 blocked and record an authorized phase-level waiver.**
If the plan owner will not add a pre-C4 chunk, gate 5 must say: "C4 signoff requires an authorized
waiver of the `.cao-tasks/*` and snapshot-tree targets, recorded with a decision ID; until then C4
remains blocked." The waiver must name the excluded target classes and show the post-exclusion
`FAIL=0`.

**R-L3 (rejected): create placeholder files under `.cao-tasks/20261205-phase0-resume/`.**
The link-fix plan proposes this, but it fabricates session evidence and still leaves 258 snapshot
failures; do not adopt.

**R-L4 (text fixes in the checklist, independent of which option is chosen).**

- Replace `:140–141` "The link-fix plan/C6 owns remediation; keep C4/phase signoff blocked …" with
  the named owner/gate chosen in R-L1/R-L2, and state explicitly that C6 is read-only and downstream.
- Delete or rewrite prep `:366`'s "owned by the link-fix plan … and C6"; the same misattribution.
- Resolve plan `:263` (C6 checker-config tweak) against `:181` (C6 read-only). The `venv` item is
  moot today (0 failures from `venv`), so the minimal repair is to strike that row/assignment; any
  future config change goes to the link-gate owner.
- Record the gate as *policy-qualified*: exact command, exact exclusion flag, capture time, and
  counts; never a bare "green" claim.

### 4.2 Validator (V1–V5)

**R-V1 (preferred): a named validator owner, outside C4.**
Amend the plan to create/assign one pre-C4 role (e.g. "C4 verification-tool owner", not C4, not C5,
not C6) with an explicit file set:

| Artifact | Proposed path | Why |
|---|---|---|
| validator source | `scripts/c4_verify.py` | mirrors `scripts/check_relative_links.py` conventions; stdlib only |
| tests/fixtures | `scripts/tests/c4_verify/` (fixtures as small copies of `phase-plan.md` / recheck) | keeps the test inputs out of `plans/` evidence |
| evidence note | `plans/work-p6-c4-validator-evidence-s24.md` | single report; no evidence directory convention exists for Phase 6 |

Requirements: source hash recorded; positive (simulated applied tree), negative (unapplied tree),
access-error (unreadable parent), malformed-date, duplicate-block, wrong-section and
missing-marker tests run **and recorded before C4**; independent review of the validator before
C4 uses it; C4 runs it read-only.

**R-V2 (no-new-files alternative): pinned embedded validator + enumerated manual checks.**
Keep the validator exactly as embedded in prep `:160–239`, pin its hash, and replace gate 3 with:
"validator exit 0 **plus** the following independent checks performed by a verifier who is not C4:
full byte comparison of the four historic D5 lines; full byte comparison of the approved addendum;
calendar-valid date equal to the captured execution date; correct §4 replacement text; `ENOENT`-only
absence for the three root files and the `.cao-tasks` path; explicit ERROR for unreadable paths."
This avoids any new file but requires an explicitly assigned independent verifier (currently none).

In both options: the unmodified script's exit 0 is **supporting evidence only**; the acceptance
record must list each check and its output.

**R-V3 (wording fixes).** Make gate 3 read "validator (fixed hash X) exits 0 **and** its pre-use test
matrix was recorded on `<date>` by `<owner>`" or, under R-V2, "validator (pinned hash X) exit 0 plus
the enumerated independent checks below". Remove the "If the validator is modified" conditional from
§3 or convert it into the mandatory precondition.

### 4.3 Resulting gate order (proposal)

| Order | Owner | Gate | Blocks |
|---:|---|---|---|
| 0 | supervisor/decision owner | D5 authorization + scope/mechanism approvals (unchanged) | all |
| 1 | plan owner | execution-plan amendments: add pre-C4 link-gate owner and validator owner; strike C6 checker tweak; fix row 9/check 2/row-10 texts | C4 |
| 2 | C1, C2, C3 | chunk completion | C4 |
| 2b | link-gate owner | policy or waiver + typo repair + evidence run | C4 gate 5 |
| 2c | validator owner | corrected/pinned validator + test matrix + independent review | C4 gate 3 |
| 3 | C4 | E1 addendum only | C5 |
| 4 | independent non-C5 owner | E3 recheck amendment | C4 record |
| 5 | C3 / C4 | row-10 BUMP/no-op logged | C4 record |
| 6 | independent verifier | validator run + manual checks + strict gate + ACTIVE dispositions | C4 signoff |

---

## 5. Exact replacement text proposed for the next fix

1. Gate 5, replacing `:140–141`:

   > The pre-C4 link-gate owner `<name/role>` owns remediation (typo repair plus the recorded
   > checker-policy decision for `.cao-tasks/*` and snapshot-tree targets), or an authorized waiver
   > `<decision-id>` applies. C6 is read-only and downstream and does not own this work. C4/phase
   > signoff stays blocked until the policy-qualified strict run reports `FAIL=0 WARN=0`, or the
   > waiver is recorded.

2. Gate 3, replacing `:126–130`:

   > Validator (source hash `<hash>`, owner `<role>`) exits 0 with recorded diagnostics; its
   > positive/negative/access-error/malformed-date/duplicate/wrong-section test matrix was run and
   > recorded **before** C4 execution; independent checks confirm `ENOENT`-only absence, exact
   > approved addendum and date, full historic-line preservation and the correct §4 replacement.

3. §3 sentence (`:91–94`) becomes: "Correction is mandatory if the validator is used as acceptance
   evidence; the corrected source, tests and outputs are retained as `<paths>`."

---

## 6. Gaps and limits

1. **No resolution is approved here.** R-L1/R-L2 and R-V1/R-V2 are alternatives for the plan owner;
   both need a plan/decision change that this read-only task cannot make.
2. **Counts drift.** The 101/258 split and 21 distinct `.cao-tasks` targets were measured at
   09:01:30Z; concurrent plan files can change the total, but the `.cao-tasks` set is stable because
   the directory is absent.
3. **The 258 snapshot failures may be a checker-scope bug, not a docs bug.** This analysis treats
   them as out of scope for C4 but does not decide the policy.
4. **No validator was written or tested.** The L/V resolutions describe required work only.
5. **Owner names are placeholders.** The plan uses roles (C1–C7); any new role must be created and
   approved, not assumed.

---

## 7. What this task did not do

It did not edit the checklist, the review, the execution plan, the prep, the link-fix plan, the
checker, any source or evidence file, and did not commit, push or tag. It ran the existing checker
twice in read-only mode with JSON output under `/tmp/opencode/`, and wrote only this analysis file.
---

## 8. Addendum — later artifact appeared during this analysis (2026-12-17T08:58:53Z)

While this analysis was being written, `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md`
(22,112 B, mtime `08:58:53Z`) appeared in the worktree as an untracked file. It is **unreviewed**
(no `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` exists as of `09:03:06Z`). It
supersedes `phase6-c4-execution-checklist-rewrite-fix-s24.md`, the file this analysis was asked to
examine; the findings below still describe the reviewed version accurately, and the fixes it proposes
are now competing implementation choices rather than pending work.

Spot-check mapping (not a review — only whether my L/V items are addressed in fix2's own text):

| Item here | Addressed in fix2? | Where |
|---|---|---|
| L1 cycle | yes, declared | `:13–19`, `:102–110` |
| L2 misattribution | yes | `:109` (calls the C3 grouping "a mapping error") |
| L3 unachievable gate | yes | `:86`, `:117–126`, `:163` |
| L4 C6 checker tweak | yes | `:102–104`, route L1b |
| V1 corrected-vs-optional contradiction | yes | `:182`, `:257` |
| V2 owner/write path | yes (route V1 + `:243–247` paths) | `:186–200` |
| V3/V4 ordering | yes | `:200`, gate text `:257` |
| Final C4 status | **BLOCKED** | `:276` |

Consequence for the next fix/decision step: this analysis's R-L1/R-L2 and R-V1/R-V2 options remain
valid, but `fix2` already commits to L1 (named pre-C4 link-remediation + checker-policy owners) and
V1 (independent validator owner, corrected validator, 13-case matrix before use). A reviewer should
validate those commitments, in particular: whether naming roles without an actual supervisor
assignment is enough to unfreeze C4 (the analysis's §6.5 caveat), and whether fix2's `WARN=100`
target is acceptable under `--strict`, which the review's gate text treats as rejecting warnings.

No file other than this one was modified; the fix2 file was read only.

# Phase 6 — C5 governing-plan amendment (session 40)

**Verdict:** C5 preconditions 1–5 still must be satisfied and reviewed before C5 execution/acceptance.
This stream amends only the two governing docs per the supervisor's C5 opening decisions.

**Output (only files changed):**
- `plans/phase6-execution-plan.md` (amended)
- `plans/phase6-c5-prep-s23.md` (amended)
- `plans/work-p6-c5-plan-amendments-s40.md` (this report, untracked)

No source, validator, script, summary, manifest, or `plans/phase-plan.md` edit. No commit/push/tag.

---

## Decision references (`decisions.md`)

**C5 opening decisions** (supervisor, 2026-12-20, votes **v1797758846 / v1797758855 / v1797759190**, all closed **A**):
1. **Single governing summary path = flat `plans/archive/CONSOLIDATION-SUMMARY.md`** (v1797758846 A,
   4A/0B). Existing 2,453 B draft bytes preserved; C5 owns append-only execution log; **retire phase0
   summary-path references** in governing plan/prep/checklist.
2. **Remediation route = source-side retirement/repairs under approved ownership** (v1797758855 A,
   4A/0B). Checker policy unchanged; no broad exclusions; absolute strict gate must pass.
3. **C5/C6 owner & ordering** (v1797759190 A, 4A/0B): C5 (audit-trail scribe) drafts its audit trail
   first; **C6** (separate verification/remediation stream) performs source-side link remediation
   **before C5 acceptance**; **C5 acceptance held until the absolute strict link gate is green**.

Supervisor summary (decisions.md): flat governing + append-only C5 log + retire phase0 refs; C5 draft
first then C6 remediation before C5 acceptance; source-side repair route; checker policy unchanged;
strict gate must pass.

---

## Amendments

### A. `plans/phase6-execution-plan.md`

**§2 migration table — row 13 (phase0 → flat; retire phase0 path):**
```
Before: | 13 | (none) | `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` | C5 | Catalogues decisions + move log (§3 item 6). |
After:  | 13 | (none) | `plans/archive/CONSOLIDATION-SUMMARY.md` (append-only execution log) | C5 | Catalogues decisions + move log (§3 item 6); governs the flat summary (decision v1797758846). |
```

**§3 check 5 (phase0 → flat):**
```
Before: … `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` records decisions + move log.
After:  … `plans/archive/CONSOLIDATION-SUMMARY.md` (governing flat summary, decision v1797758846) records decisions + move log.
```

**§4 chunk C6 — owner + ordering + remediation route (renamed to Verification & remediation engineer):**
```
Before:
- Owner role: Verification engineer (Dev F).
- File set it may edit (disjoint): none — read-only runs of the §3 acceptance checks; may write a
  verification note only if a check fails.
- Verification command: run §3 checks 1–6; `python3 scripts/check_relative_links.py` → `missing=0`.
- Dependencies: C1, C2, C3, C4, C5.

After:
- Owner role: Verification & remediation engineer (Dev F), a separate verification/remediation stream.
- Responsibility (v1797759190 A): source-side link retirement/repairs under approved ownership — typo
  R4 repair at `plans/phase3-linux-targets.md:320` and the two repoints, per
  `plans/phase6-link-fix-plan-s23.md`. Checker policy unchanged; no broad exclusions (SKIP entries);
  the absolute strict gate must pass by fixing sources.
- Ordering (v1797759190 A): C5 drafts manifest + flat summary first; C6 repairs follow and must be
  complete before C5 acceptance.
- Verification command: run §3 checks 1–6; `python3 scripts/check_relative_links.py --root . --strict`
  → `exit 0, FAIL=0, WARN=0`; report pass/fail.
- C5 acceptance gate: C5 is not accepted until this strict link gate is green.
- Dependencies: C1, C2, C3, C4, C5.
```
Note: §4 chunk C5 (append-only log on the flat summary, decision v1797758846) was already flat — no
change needed. The DAG `C4 → C5 → C6` is consistent with C5 drafting first and C6 remediating.

### B. `plans/phase6-c5-prep-s23.md`

**§8 table row 5 (decision-path wording):**
```
Before: §12 resolves the path conflict: governing file is `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (the only path in the approved execution plan and C5's declared file set); the existing flat `plans/archive/CONSOLIDATION-SUMMARY.md` is preserved untouched as the pre-existing draft and its 11 catalogued rows are carried forward into the governing file.
After:  §12 resolves the path conflict (decision v1797758846, closed A): the flat `plans/archive/CONSOLIDATION-SUMMARY.md` governs; C5 owns an append-only execution log on it and preserves the existing 2,453 B draft byte-for-byte. The `plans/archive/phase0/` summary path is retired and not created.
```

**§1 governing rules item 1 (C5's two writable paths):**
```
Before:   and `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`. It creates no other file. Directory
   `plans/archive/phase0/` may be created as the parent of the second path.
After:    and `plans/archive/CONSOLIDATION-SUMMARY.md` (decision v1797758846, closed A: flat governs). It creates no other file and preserves the existing draft byte-for-byte.
```

**§12 path-resolution rewrite (governing path → flat; phase0 retired):**
```
Before: Conflict named the phase0 path; Resolution (governing) = phase0; "creates plans/archive/phase0/".
After:  Conflict named the phase0 summary path under plans/archive/phase0/; the tree ships the flat
   plans/archive/CONSOLIDATION-SUMMARY.md (2 453 B, tracked, 11 rows). Resolution (governing —
   decision v1797758846, closed A) = flat; C5 owns append-only execution log and preserves the draft
   byte-for-byte; the phase0 summary path is retired and the phase0/ directory is not created.
```

**§13 sequencing check 3 (C6 ordering + remediation route):**
```
Before: 3. Link gate (§11) reachable — depends on the C6 skip policy and the C3 typo/repoint fixes.
After:  3. Link gate (§11) reachable — C6 (separate verification/remediation stream) completes the
   source-side repairs in `plans/phase6-link-fix-plan-s23.md` (typo R4 repair, the two repoints) under
   approved ownership before C5 acceptance; checker policy is unchanged and no broad exclusions are
   applied.
```

**§11 absolute gate (remediation route — source-side, checker unchanged):**
```
Before: … Exit 0 therefore requires the reviewed fixes in `plans/phase6-link-fix-plan-s23.md`: the
   narrow target-side skip for `.cao-tasks` (C6, `SKIP=83`, neutral for exit status), the typo repair
   and the two repoints. …
After:  … Exit 0 therefore requires the reviewed source-side repairs in `plans/phase6-link-fix-plan-s23.md`
   under approved ownership — the typo R4 repair, the two repoints, and retirement of the `.cao-tasks`
   links at their citing sources — while checker policy stays unchanged and no broad exclusions are
   applied. …
```

---

## Acceptance checks (all pass)

- **`git diff --check -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md`** → clean
  (`CHECK_CLEAN`).
- **`git diff --stat`** → only the two tracked files changed
  (`phase6-c5-prep-s23.md` +41/-…, `phase6-execution-plan.md` +14/-…); report untracked. No source,
  validator, script, summary, manifest, or `phase-plan.md` touched.
- **`rg -n phase0.*CONSOLIDATION-SUMMARY plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md`**
  → **no matches** (all phase0 summary-path references retired/renamed to flat).
- **`python3 scripts/check_relative_links.py --root .`** → exit 2 (baseline),
  **`OK=595 WARN=0 FAIL=392`** (baseline unchanged); `rg` over the checker output finds **no new
  diagnostics** in the two changed files.

---

## Residual (not part of this stream)

Per the C5 opening decisions, C5 execution/acceptance is still gated on C5 preconditions 1–5 being
satisfied and reviewed (`plans/work-p6-c5-preconditions-s40.md`): executable V1–V7 validators with
fixture output, a fresh complete plan inventory, a fresh absolute strict-link baseline, and reconciled
C2 references. Those remain for the next stream.

---

## Correction — closing `review-p6-c5-plan-amendments-s40.md` (CHANGES_REQUESTED)

Review verdict: CHANGES_REQUESTED. Two required changes, both now closed (2026-12-20, votes
v1797758855 A + v1797759190 A). Read-only except for the two governing docs (below) and this report.
Checker `scripts/check_relative_links.py`, the summary draft, source, tests, and validators were **not**
edited.

### Correction 1 — prep §13 reconciled with draft-first ordering (v1797759190 A)

The old item 4 read `4. Only then C5 emits the manifest, writes the summary, and runs V1–V7 + the gate.`
which made C5 authoring follow C6 (rejected option B). Rewritten items 3–5 to separate C5's **initial
draft** from **final acceptance**:

```
Before:
3. Link gate reachable — C6 ... completes source-side repairs ... before C5 acceptance.
4. Only then C5 emits the manifest, writes the summary, and runs V1–V7 + the gate.
5. C5 refuses (… or the gate cannot reach exit 0.

After:
3. C5 authoring (draft-first, v1797759190 A): C5 issues its INITIAL DRAFT first — the manifest + the
   append-only execution log on the flat summary (plans/archive/CONSOLIDATION-SUMMARY.md, decision
   v1797758846) and runs the V1–V7 validator suite. This is authoring, not final validation — see item 5.
4. The separate C6 (verification & remediation) owner then completes the source-side repairs in
   plans/phase6-link-fix-plan-s23.md (typo R4 repair, the two repoints, .cao-tasks link retirement at
   their citing sources) under approved ownership; checker policy is unchanged and no broad exclusions.
5. C5 ACCEPTANCE/sign-off occurs ONLY AFTER the absolute strict gate (§11) is green (… --strict →
   exit 0, FAIL=0, WARN=0). C5 refuses (… or the gate cannot reach exit 0. Order: C5 draft (3) →
   C6 remediation (4) → C5 sign-off after green gate (5).
```

Also updated prep §11 (removed "the assumption behind the skip") and prep §15 (link-fix-plan now
described as "source-only route: typo R4 repair, the two repoints, .cao-tasks link retirement").

### Correction 2 — retired conflicting remediation/owner/acceptance instructions

Execution §8.4/§8.5/§8.6 and the old skip/delta/C3-typo wording were **superseded** (dated banner),
with the conflicting operative instruction replaced by the approved route. **§8.1–§8.3 preserved
byte-for-byte** (range diff vs HEAD empty).

```
Execution-plan §8.4 Broken-link -> chunk map:
  Before: row 1 → C3 (plans librarian) — proposed extension; row 2-5 → C6 checker-config tweak
          "Add \"venv\" to SKIP_DIRS in scripts/check_relative_links.py".
  After:  superseded banner; old rows kept as HISTORICAL evidence; current operative route = R4 typo +
          two repoints owned by the separate C6 remediation owner (plans/phase6-link-fix-plan-s23.md);
          no edit to scripts/check_relative_links.py; no SKIP_DIRS; no broad exclusion.

Execution-plan §8.5 Gaps:
  Before: Gap A "extend C3"; Gap B "one-line SKIP_DIRS config change (C6)".
  After:  both superseded; current route = C6 source-side repair; third-party links excluded by the
          checker's existing rules (no SKIP_DIRS); .cao-tasks retired at sources, not skipped.

Execution-plan §8.6 Acceptance:
  Before: "(C3 judged on FAIL delta = 0 vs 86 baseline)"; preconditions = C6 SKIP_DIRS + C3 repair.
  After:  absolute strict gate only — exit 0, FAIL=0, WARN=0; NOT a count-delta substitute;
          preconditions = C6 source-side repairs with checker unchanged. Historical
          "FAIL=1 → FAIL=0 with venv exclusion" retained above as superseded evidence.

Prep §11: "...must be 0 (the assumption behind the skip)" → "...retired at their citing sources under
the source-only route, not skipped".
Prep §15: "phase6-link-fix-plan-s23.md (skip policy, repoints, typo)" → "… (source-only route: typo R4
repair, the two repoints, .cao-tasks link retirement)".
```

Single consistent owner: the separate C6 (verification & remediation engineer) owns the R4 typo and
the two repoints everywhere (execution §4 C6, §8.4/§8.5/§8.6, prep §11/§13/§15). No chunk now owns a
checker edit.

### Acceptance rerun (after corrections)

- `git diff --check -- plans/phase6-execution-plan.md plans/phase6-c5-prep-s23.md` → clean (RC=0).
- `git diff --numstat` → only the two tracked files changed (`phase6-c5-prep-s23.md` +34/26,
  `phase6-execution-plan.md` +48/14); report untracked. No checker/source/summary/manifest/other-plan
  edit by this stream.
- `rg -n 'SKIP_DIRS' <the two files>` → every remaining mention is inside a **superseded** banner, a
  historical row, or an explicit **no `SKIP_DIRS`** clause; no operative directive survives.
- `rg -n 'Only then|skip policy|FAIL delta' <the two files>` → only the historical/superseded notes
  (prep §11 notes "the old FAIL delta = 0 is deleted"; §8.6 notes the superseded delta procedure);
  no operative counter-instruction.
- `git diff HEAD -L '238,259:' -- …` → empty (§8.1–§8.3 historical baseline byte-for-byte preserved).
- `python3 scripts/check_relative_links.py --root .` → `OK=596 WARN=0 FAIL=395`, exit 2 (RED; baseline
  has drifted 595→596 / 392→395 since the amendment report from separate C5-validator test fixtures in
  this shared worktree, as the review documented). `grep` of the checker output over the two changed
  files → **no diagnostics** attributable to this stream. The absolute strict gate remains RED, which
  correctly keeps C5 sign-off blocked (this doc fix does not green it).

**Verdict:** both CHANGES_REQUESTED items closed; governing docs internally consistent with the
approved draft-first / separate-C6 / source-only / absolute-gate route. This is **not** C5 execution or
acceptance authorization — the absolute strict gate must still turn green.

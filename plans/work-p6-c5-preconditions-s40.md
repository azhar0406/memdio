# Phase 6 — C5 precondition-5 verification + governing-plan conflict audit (session 40)

**Verdict:** C5 remains **BLOCKED**. This is a **read-only audit correction**; no move, edit, checker
policy, summary, manifest, or source change is made or authorized. **Only this file**
(`plans/work-p6-c5-preconditions-s40.md`) is written by this stream. No commit/push/tag.

**Basis (read-only):** `plans/work-phase6-c5-contingency-audit-fix2-s24.md` §2/§6,
`plans/phase6-c5-prep-s23.md` §10/§11/§12/§13, `plans/phase6-execution-plan.md` §2/§3/§4/§5/§8,
`decisions.md` Q1/Q2/Q5/Q6/Q7 (L246–L299), `plans/review-phase6-c2-root-docs-s31.md`, and the on-disk
live tree. Every item is cited with `file:line` and a status. All checks were re-run against the
current tree (see "Live verification" at the end).

---

## (a) Every recorded C2 user decision — implementation / reconciled-reference status

### Recorded user decisions — `decisions.md`

| Decision | Record header | Vote line | Result | Votes | Chunk action |
|---|---|---|---|---|---|
| **Q1** GEMINI.md | L246 | L253 | **A** strict single pointer, no recreate; update/verify refs | 4×A | C2 (§2 row 6) |
| **Q2** memdio-issues.md | L256 | L264 | **A** keep at root as live tracker | 5×A | C2 (§2 row 7) |
| **Q5** README perf L18–26 | L267 | L275 | **B** mark table UNVERIFIED | 5×B | C2 (§2 row 8) |
| **Q6** plans/ restructure depth | L278 | L286 | **A** lean index README + leaf-move archive | 5×A | C3 (§2 row 11) |
| **Q7** phase6-ops-docs.md fate | L289 | L297 | **A** keep deferred separate plan | 5×A | C7 (§5 item 7) |

All five are **recorded** and unanimous. Q1/Q2/Q5 are the C2 contingent actions (§2 rows 6/7/8); Q6 is
C3; Q7 is C7.

### C2 implementation / reconciled-reference verification

**C2 approval (implementation check):** `plans/review-phase6-c2-root-docs-s31.md` **verdict APPROVED**
(L10); summary table L104–L110 records Q1 A PASS, Q2 A PASS, README UNVERIFIED banner PASS.

| Contingent action | Decision | Implemented? | Reference reconciliation |
|---|---|---|---|
| **row 6** GEMINI.md (C2) — L82–83 | Q1 A | Yes: GEMINI.md not recreated, absent (review L63–69; `ls` → not present) | The "16 GEMINI refs" cited (consolidation-plan L31, L101, L121–123) are consolidation-plan *planning text*, not live relative links. Root live docs' "GEMINI" hits are the Gemini model name (README L177,194,204,213,219,260), not the pointer. **No live broken GEMINI pointer confirmed.** |
| **row 7** memdio-issues.md (C2) — L84–85 | Q2 A | Yes: kept at root, unmodified (review L71–78; 916 B present, `git status` clean) | Kept at root ⇒ its references resolve. "8 refs" (consolidation-plan L36, L151, L250, L409) are planning text pointing to the correct flat location. **Reconciled.** |
| **row 8** README perf table (C2) — L86–87 | Q5 B | Yes: UNVERIFIED banner at README L20, 2 insertions, 0 deletions (review L18–20); table numbers unchanged (review L22–26) | No relative links in README; only the sourcing banner was added. Underlying data stays unverified **by decision** (no Phase 4 benchmark) — inherent to Q5 B, not a gap. **Reconciled.** |

### Status of the originally-flagged items (reconciled)

1. **Q1 / row 6 "update 16 GEMINI refs"** — **closed.** Now independently enumerated
   (`work-p6-c5-c2-reconcile-s40.md` §1): repo-wide mention census 705 lines / 156 files (consolidation
   plan's own line count = **12**, not 16); **0** live Markdown targets and **0** checker broken
   identities. The "16" figure is unsupported and no live reference is broken — **no source edit**.
2. **Q6 (C3 lean archive) / Q7 (C7 deferred)** — **recorded and gated**, not open C2 gaps. Q6/Q7 are C3/C7
   work (`plans/phase6-execution-plan.md:204-205`; Q7 deferred at `execution-plan:187-193`, excluded from
   the window at `execution-plan:224`). The C3 execution log (`prep §13` check 2,
   `plans/phase6-c5-prep-s23.md:722`) is a C5/V2 sequencing dependency, absent here, not a C2 reference gap.
3. **C5 manifest + summary emission** — a **C5-execution** blocker (precondition 4), not a C2 reference
   gap. The flat draft `plans/archive/CONSOLIDATION-SUMMARY.md` (2453 B, tracked) exists and is preserved;
   `plans/reference-manifest.txt` and `plans/archive/phase0/` are absent.

None of the above are open C2 reference-reconciliation gaps; the genuine remaining C5 blockers are
preconditions 1 and 4 (below) and the §b governing-plan conflicts.

## (b) Governing-plan / prep / checklist conflicts

### Conflict 1 — summary path naming: `phase0/…` vs flat `…`

**Names `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (phase0):**
- `plans/phase6-execution-plan.md` §2 row 13 — L90–91
- `plans/phase6-execution-plan.md` §3 check 5 — L142
- `plans/phase6-c5-prep-s23.md` §12 governing resolution — L709–710 (also asserts L710 "only path in the
  approved execution plan" — **factually false**: §2 row 12 L88–89 and §4 C5 L175 both name the flat
  path)

**Names the flat `plans/archive/CONSOLIDATION-SUMMARY.md` (flat):**
- `plans/phase6-execution-plan.md` §2 row 12 — L88–89 (`plans/reference-manifest.txt` + flat summary)
- `plans/phase6-execution-plan.md` §4 C5 file set — L174–175
- `plans/phase6-c5-prep-s23.md` §12 L705–706 cites `plans/phase6-c3-prep-s23.md` §4 ("C5 appends to the
  flat stub")
- The flat draft itself documents the rename: L29 (`…phase0/… → …/CONSOLIDATION-SUMMARY.md, per
  migration-table row 13`) and L37 ("Execution plan line 92: flat, was phase0")

**Live tree:** flat draft present and tracked (commit dfdef82, 2453 B, 42 lines, 13 pipe rows);
`plans/archive/phase0/` **absent** (`ls` → No such file or directory). The prep §12 instruction
(L711 "creates `plans/archive/phase0/`") is therefore unsupported by the live tree, and prep §12's claim
(L710) that phase0 is "the only path in the approved execution plan" contradicts §2 row 12 (L88) and §4
(L175). **Three governing documents disagree on the single governing summary path.**

### Conflict 2 — C5 / C6 owner and order

- `plans/phase6-execution-plan.md` §4 **C5** (L172–177): owner Audit-trail scribe (Dev E); deps C1–C4;
  file set = `plans/reference-manifest.txt` + flat summary (L174–175).
- `plans/phase6-execution-plan.md` §4 **C6** (L179–184): owner Verification engineer (Dev F); file set
  **"none — read-only"**; deps C1–C5.
- `plans/phase6-execution-plan.md` DAG (L193): **"C4 → C5 → C6"** (C6 after C5).
- `plans/phase6-c5-prep-s23.md` §13 check 3 (L723): link gate "depends on the **C6 skip policy** and the
  C3 typo/repoint fixes" ⇒ C6 **before** C5.
- `plans/phase6-c5-prep-s23.md` §11 (L690–692): gate fixes live in `plans/phase6-link-fix-plan-s23.md` —
  "narrow target-side skip for `.cao-tasks` (**C6**, SKIP=83)… the typo repair and the two repoints."
- `plans/work-phase6-c5-contingency-audit-fix2-s24.md` §2.2 (L96–111) explicitly flags this:
  "prep-s23 sequencing depends on C6 checker remediation before C5, but the execution plan describes C6
  as read-only and dependent on C5."

**Contradiction:** the prep routes source/link remediation (typo R4, two repoints, `.cao-tasks`
target-side skip) through **C6 before C5**, but the execution plan (i) places C6 **after** C5
(C4→C5→C6) and (ii) defines C6's file set as **"none" (read-only)** — so under the execution plan C6
cannot perform source-side repairs before C5 acceptance, and C6 itself depends on C5. Under the prep,
C6 precedes C5, contradicting the execution-plan DAG and C6's own C5-dependency. No single ordering +
file-set assignment satisfies both documents.

### Exact amendment text required (assumptions: **flat** governing; **C4 → C5 draft**, then **C6
remediation**, before C5 acceptance; **source-side repair** route)

**A. `plans/phase6-execution-plan.md` §2 row 13 (L90–91) — DELETE (phase0 is not governing):**
```
- [ ] 13. [ ] Create plans/archive/phase0/CONSOLIDATION-SUMMARY.md (owner C5); catalogue decisions + move log
```
Merge its responsibilities into row 12 (L88–89), whose Target already reads
`plans/reference-manifest.txt + update plans/archive/CONSOLIDATION-SUMMARY.md`.

**B. `plans/phase6-execution-plan.md` §3 check 5 (L142) — rename phase0 → flat:**
```
Before: … `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` records decisions + move log.
After:  … `plans/archive/CONSOLIDATION-SUMMARY.md` records decisions + move log.
```

**C. `plans/phase6-execution-plan.md` §4 C5 file set (L174–175) — NO CHANGE** (already flat); confirm
row 12/§3 check 5 now agree on flat.

**D. `plans/phase6-c5-prep-s23.md` §12 (L707–718) — rewrite governing to flat:**
```
Conflict: execution-plan §2 row 12 (L88) and §4 C5 (L175) name the flat
plans/archive/CONSOLIDATION-SUMMARY.md; §2 row 13 (L90) and §3 check 5 (L142) name the phase0 path.
Resolution (governing): plans/archive/CONSOLIDATION-SUMMARY.md (flat). C5 appends its execution log to
the existing flat draft (2453 B, tracked) and PRESERVES it byte-for-byte (no edit, no delete); the
phase0 path is dropped and plans/archive/phase0/ is not created. Ownership: C5 alone edits the flat
draft; C3 never touches it; no other chunk writes either path.
```

**E. `plans/phase6-c5-prep-s23.md` §13 check 3 (L723) — re-order to the chosen route:**
```
Before (L723): "Link gate depends on the C6 skip policy and the C3 typo/repoint fixes."
After: "C6 performs the reviewed source-side repairs (phase6-link-fix-plan-s23.md: typo R4 repair, two
repoints, and the .cao-tasks target-side skip) BEFORE C5 acceptance; C5 emits manifest + appends the
flat summary, then runs V1–V7 and the absolute gate."
```

**F. `plans/phase6-execution-plan.md` §4 C6 (L179–184) — give C6 an owner for source repair:**
```
Before: "File set it may edit (disjoint): none — read-only runs of the §3 acceptance checks; may write a
verification note only if a check fails."
After: "File set it may edit (disjoint): the reviewed source repairs in
plans/phase6-link-fix-plan-s23.md (typo repair at plans/phase3-linux-targets.md:320, the two repoints,
and the .cao-tasks target-side skip) only; read-only §3 checks otherwise."
```
Under the read-only route, replace F with a named source-repair owner before C5 instead.

---
## (c) Precondition cross-check

### Precondition 1 — corrected, executable validators/fixtures (prep §10 V1–V7): **UNMET**
- `plans/phase6-c5-prep-s23.md` §10 defines V1–V7 (L621–695), but **V1 is not executable**: at L631 it
  calls `frozen=parse_this_file_table()` and `man=parse_manifest('plans/reference-manifest.txt')`, and
  **`def parse_this_file_table` / `def parse_manifest` are undefined** in the file (grep → 0 matches).
  Running V1 as written raises `NameError`.
- `plans/work-phase6-c5-contingency-audit-fix2-s24.md` §1.1 (L46–69) lists the required V1–V7
  corrections (defined tested parsers; no staged/uncommitted/filesystem/execution-log conflation; exact
  inverse-rewrite content check; parsed link destinations; full identity comparison; only settled paths)
  — none are satisfied by the current §10. Audit §4.2 (L177–179): "Validator code/test missing, undefined
  function, invalid input, or validator test failure → treat as unavailable; do not proceed on a prose
  claim."
- **No fixture-test output** covering §1 conditions (clean paths, tracked/untracked moves, missing
  source/destination, collision, changed hash/line, changed tracking, duplicate/malformed rows,
  space-containing filenames, changed/absent log, missing C2 decision) is present. Precondition 1 unmet.

### Precondition 4 — dependency on a fresh checker baseline + passing absolute gate: **UNMET**
- `plans/phase6-c5-prep-s23.md` §11 (L688–694): absolute gate = `scripts/check_relative_links.py --strict`
  **exit 0 with FAIL=0 WARN=0**.
- Latest recorded state: `plans/work-phase6-c5-contingency-audit-fix2-s24.md` §4.1 (L161–162) reports
  `OK=264 WARN=0 FAIL=172` exit 2 (86 under root `plans/` + 86 mirrored in the snapshot tree); the earlier
  `OK=132 WARN=0 FAIL=86` (L159) is pre-subtree and **not current**. `plans/phase6-c5-prep-s23.md` §13
  check 3 (L723) ties gate reachability to the C6 skip policy + C3 typo/repoint fixes, and §11 (L694–696)
  states "until that lands, **C5 sign-off is blocked**."
- No fresh full checker JSON + identity baseline for this run has been captured, and the absolute gate
  (FAIL=0, WARN=0, exit 0) has **not** passed. Counts/scanned-file totals are time-sensitive (audit
  §4.1 L163–166). Precondition 4 unmet (no fresh baseline; gate not passed).

### What remains unmet (all five prep §6 conditions)
1. **Corrected C5 plan with real executable validators + fixture-test output** — UNMET (precondition 1;
   prep §10 V1 calls undefined functions; §1.1 V1–V7 corrections undone).
2. **Signed path/ownership amendment (flat vs phase0) + explicit C5/C6 remediation owner/order** — UNMET
   (conflict b; three documents name different summary paths; C6 is both before- and after-C5 and
   read-only).
3. **Refreshed durable top-level inventory** with per-row tracking state, hashes, line counts,
   NUL-safe paths, reviewed disposition of every extra — UNMET (audit §3.1: frozen rows 54/67 are
   actually tracked, not untracked; §3.2: two filenames contain spaces and are unhandled by quoted
   execution; §3.3: the S23 "314-file" partition is stale — the review observed 347 top-level Markdown
   files).
4. **Fresh full checker JSON + identity baseline + authorized remediation route; absolute gate must
   pass** — UNMET (precondition 4; gate still **RED**, exit 2, `OK=599 WARN=0 FAIL=404` this run — counts
   drift session-to-session and are dated, not a fixed "baseline"; the absolute gate has not reached
   `FAIL=0 WARN=0 exit 0`).
5. **Recorded C2 decisions + reconciled references for every contingent action** — **FULLY MET**. All
   five decisions are recorded/unanimous (`decisions.md:246-298`); references are reconciled (this audit
   + `review-phase6-c2-root-docs-s31.md` APPROVED). The "16 GEMINI refs" claim is unsupported — 0 live
   Markdown targets and 0 checker broken identities (`work-p6-c5-c2-reconcile-s40.md` §1) — and needs no
   source edit. Q6 (C3) and Q7 (C7) are recorded and gated as **C3/C7** work (`execution-plan:204-205`,
   `execution-plan:187-193/224`), not C2 reference gaps. **Overall C5 stays BLOCKED by preconditions 1
   and 4 below, not by precondition 5.**

---

## Live verification (re-run for session 40)

- `ls plans/archive/phase0` → No such file or directory (phase0 absent).
- `ls -l plans/archive/CONSOLIDATION-SUMMARY.md` → 2453 B; `wc -l` → 42 lines; tracked (`git ls-files`);
  `git status --short` clean; last commit dfdef82.
- `ls plans/reference-manifest.txt` → No such file or directory (manifest absent).
- `git ls-files | grep -i 'gemini'` → no `GEMINI.md` (untracked/absent).
- `grep -n 'UNVERIFIED' README.md` → L20 (banner present).
- `sed -n '631p' plans/phase6-c5-prep-s23.md` → `frozen=parse_this_file_table(); man=parse_manifest(…)`;
  `grep -cE 'def (parse_this_file_table|parse_manifest)' …` → 0 (V1 non-executable).

*Prepared for session 40. Read-only audit correction; no move, edit, checker-policy, summary, manifest,
or source change is made or authorized. C5 stays BLOCKED until the items above are resolved in durable,
reviewed records.*

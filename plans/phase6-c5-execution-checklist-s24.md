# Phase 6 — C5 (audit-trail scribe) execution checklist — session 24

**Date:** 2026-12-17 ~07:01Z · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** read-only; this checklist is the only file written.
**Inputs (latest, by mtime):** `plans/phase6-c5-prep-s23.md` (rev 2, 76 KB),
`plans/work-phase6-c5-contingency-audit-fix2-s24.md` (**APPROVED**, supersedes the s23 audit),
`plans/review-phase6-c5-contingency-audit-fix2-s24.md` (APPROVED),
`plans/phase6-c3-prep-s23.md` (§2.1 regeneration, §3, §4 scope),
`plans/phase6-execution-plan.md` (dirty, +15/−15, third-party, unattributed),
live tree (`ls`/`find`/checker 2026-12-17).

> **Status of record:** per the approved fix-2 audit, **C5 is BLOCKED**.
> Every step below is ordered and exact, but each gate that fails has a named
> stop/no-write disposition — nothing runs past a red gate.

---

## 0. Current live baseline (captured for this checklist)

- Checker (fresh, `--root . --strict`, `.venv/bin/python`, 2026-12-17T07:01Z):
  `Scanned 913 Markdown files, 436 relative link(s).` → `OK=264  WARN=0  FAIL=172`,
  exit **2**. 86 failures are `../.cao-tasks/20261205-phase0-resume/*` links in root
  `plans/`; their 86 mirrors are in the preserved `phase5-results/source-snapshot-s24/tree/`
  snapshot; 2× are the `phase3-wheel极matrix.md` typo (`plans/phase3-linux-targets.md:320`,
  once live, once snapshot). Historical 86-failure counts from earlier runs are superseded.
- Tree (same instant): top-level `plans/*.md` = **392**; C3 candidate count (regen §2.1
  below, read-only) = **380**; `plans/archive/` holds exactly **1** file:
  `CONSOLIDATION-SUMMARY.md` (2453 B, sha256 `10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922`,
  **untracked**, 12 catalogue rows + Flag-4 rename note).
- Candidate count is point-in-time only; the set drifts under concurrent edits.

---

## 1. Ordered execution gates (stop on any failure; record command + exit each)

> Each line = one step: command → expected result → **failure disposition**.
> "stop, do not write" = exit with no file created/modified beyond evidence logs.

```
STEP 0  Read-only freeze check -------------------------------
        git status --short | head -40 ; git diff --numstat -- plans/ | head -20
        record branch/head/timestamp here (done at step 0 of the run, UTC).
        expected: note only; anything new vs step-0 record is drift to flag.
        FAIL: unexpected new diff on a C5-owned or frozen path -> stop, report supervisor.

STEP 1  [GATE A.1] 5 preconditions (approved audit fix-2 §6) --
        1.1 corrected C5 plan with REAL RUNNABLE validators (V1–V7 with defined
            parsers, preflight/post-move ordering, fixture-test output covering
            missing source / missing destination / both-present / collision /
            hash / line-count / tracking drift / duplicate row / space-in-name /
            absent log / missing C2 decision / extra move / every rewrite class)
            exists and its test log is recorded.
        1.2 signed path/ownership amendment (flat vs phase0/ — see §3 conflict)
            exists in decisions.md; the existing flat stub is preserved, not moved.
        1.3 refreshed top-level plans/*.md inventory, per-row tracked-state,
            sha256, line count, quoted/NUL-safe names, every extra classified;
            partition invariant holds:
              candidates ⊔ live-set ⊔ archive-present = full top-level plans/*.md
        1.4 fresh full checker JSON + identity baseline (step 0 captured; --json
            may be emitted but is diagnostic, not a pass).
        1.5 recorded C2 user decisions (Q1 pointer, memdio-issues, perf table)
            exist and are reconciled to their references.
        expected: all five present and reviewed.
        FAIL (any missing): stop, do not write; report which precondition is absent.

STEP 2  [GATE A.2] Preflight — parse frozen table ------------------------
        run the tested parser on the approved prep table; verify row grammar
        (exact), IDs contiguous/unique, sources/destinations unique, scope ∈
        {review,evidence,analysis,verification,gates,phase-plans,phase-specific,
         workflows,addenda,work}, destinations basename-preserving, source file
        present with recorded hash+line-count, tracked-state per row re-checked
        with quoted paths (the two space-containing rows are TRACKED), no target
        collision against live files, protected paths (§94 set) untouched,
        no overlap with any LIVE file.
        no manifest is required at this stage (post-move comparison is a later gate).
        FAIL: parse/stale/hash/line/tracking/protected/collision/decision
        missing -> stop before any mutation, request re-approval of the frozen set.

STEP 3  [EXEC] C1 → (C2 if decided) → C3 → C4 run ------------------------
        owners move/edit only their approved rows (path-safe, quoted,
        no bulk/wildcard script); every operation logged to the durable
        per-file execution log (exact source, destination, pre-op tracked-state,
        op=git-mv|fs-mv, timestamp, resulting state); filenames never renamed;
        move-not-delete (D-006); nothing staged implicitly.
        FAIL (any op): stop; no improvisation, no staging, no continue; report.

STEP 4  [GATE C] Post-move, pre-sign-off ------------------------------
        expected-vs-actual: approved rows vs log vs filesystem mapping, both
        directions; tracked rows vs `git diff --name-status -M -- plans/`
        (= R100 only); untracked rows vs expected fs state; sources gone at old
        paths; every target present at plans/archive/<name>; byte-equality vs
        recorded hashes except individually approved rewrites; duplicate/extra/
        missing row rejected.
        expected: no unexplained difference, R-lines = tracked-row count only.
        FAIL: -> no sign-off; preserve evidence; report.

STEP 5  [GATE D.1] Manifest — emit AFTER log exists ----------------------
        write plans/reference-manifest.txt — one line per actual completed
        move, exact format §2 below, ordered to match the logged moves.
        then run the tested post-move validator: manifest lines vs approved rows
        vs execution log (three-way set compare, both directions); the summary
        append (§4) uses the SAME rows.
        FAIL: any missing/extra/malformed line, or line/log disagreement
        -> rewrite the manifest from the log (one attempt); still bad -> stop.

STEP 6  [GATE D.2] Summaries -------------------------------------------
        append the same rows to the existing flat stub
        plans/archive/CONSOLIDATION-SUMMARY.md (append-only; its sha256 at step 0
        is the append-check input); do NOT create plans/archive/phase0/ until
        the §3 amendment exists; until then C5 writes neither summary path.
        FAIL: any overwrite of stub bytes or new-dir creation -> stop, revert.

STEP 7  [GATE D.3] Rewrite + link identities ---------------------------
        for every approved rewrite row: parse (source,line,kind,old,new); old
        link target present and count-exact; new target resolves from the
        POST-MOVE source path with checker semantics; full pre/post finding-
        identity diff (src,line,kind,target,resolved,status) — introduced,
        repaired, unchanged reported separately (counts alone are not evidence);
        new baseline: FAIL ≤ approved-remediation set, WARN = 0; no source edit
        outside approved rewrite set (byte-diff shows exactly those lines only).
        the label at plans/phase3-linux-targets.md:320 keeps its correct old
        basename in link TEXT — raw substring absence is not a check for that row.
        FAIL: any unapproved diff / unresolved target / new failure beyond set
        -> no sign-off.

STEP 8  [GATE E] Absolute acceptance ------------------------------------
        .venv/bin/python scripts/check_relative_links.py --root . --strict --json
        preserve stdout/stderr/exit + full finding identities to evidence record.
        PASS condition (gate stays absolute; no skip/exclusion counts as a pass):
          FAIL=0 WARN=0 AND exit=0.
        FAIL: any FAIL/WARN or nonzero exit -> C5 acceptance BLOCKED;
        record the identities; report which chunk must remediate.
```

---

## 2. Manifest format — `plans/reference-manifest.txt`

- One line per ACTUAL completed move (post-op, from the log — never projected);
  order matches the logged move order; trailing newline; ASCII.
- Grammar (exact; tested parser rejects anything else):

  ```
  plans/<source-file> -> plans/archive/<same-basename>  chunk=C3  scope=<scope>  date=<UTC-YYYYMMDD>
  ```

  fields single-spaced; source is a real tracked-or-untracked file at old path at
  op time; destination basename == source basename (leaf move, never renamed);
  `<UTC-YYYYMMDD>` is the date of that logged move (evidence uses the real date,
  never a draft date).

- `scope=<scope>` ∈ `review evidence analysis verification gates phase-plans
  phase-specific workflows addenda work` (10-class vocabulary of the C3 prep §4;
  `work` = session working files; see that table for meanings).
- `chunk=` is the moving owner (these rows are all `C3`; if a later amendment
  extends the manifest to other chunks' rows, each row still carries its own chunk).
- Candidate list = the C3 prep §2.1 regeneration (read-only at exec time); live
  count at prep time was 380, and any drift between prep and op must be classified
  before its lines are emitted — never hard-coded.

Example lines (illustrative):
```
plans/phase-plan-r4.md -> plans/archive/phase-plan-r4.md  chunk=C3  scope=phase-plans  date=<YYYYMMDD>
plans/review-r12-phase-plan-r4.md -> plans/archive/review-r12-phase-plan-r4.md  chunk=C3  scope=review  date=<YYYYMMDD>
plans/phase3-wheel-evidence-inventory.md -> plans/archive/phase3-wheel-evidence-inventory.md  chunk=C3  scope=evidence  date=<YYYYMMDD>
plans/work-phase6-c5-prep-fix-s23.md -> plans/archive/work-phase6-c5-prep-fix-s23.md  chunk=C3  scope=work  date=<YYYYMMDD>
```

The summary append (§4/STEP 6) reuses these rows verbatim in an appended section;
no second wording of the rows exists anywhere else.

---

## 3. Unresolved conflicts carried into every run (named, not improvised)

1. **Summary path conflict — flat vs `phase0/`:** prep rev-2 §12 declares
   `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` governing; the same doc's stub
   content, the live tree, and the execution-plan §4 file-set row all show/named
   the flat `plans/archive/CONSOLIDATION-SUMMARY.md`; exec-plan §2 rows 12/13 and
   §3 check 5 are split between the two. The flat stub (sha256 above, step 0) is
   the file on disk; it is PRESERVED untouched until an amendment.
   → STEP 6 writes neither summary path until an approved amendment lands.
2. **Checker/link-fix owner + order conflict:** plan says C5 waits on a fixed
   gate; plan says C6 depends on C5; live gate is FAIL=172 (step 0). Until a
   named owner + order (or an approved identity-scoped exception) exists,
   GATE E stays absolute — no broad exclusion, and `--json` on exit 2 is not
   called a pass.
3. **Dirty third-party diff on `plans/phase6-execution-plan.md` (+15/−15, unattributed):**
   record it in every evidence file; do not revert; it does not gate steps here.

---

## 4. Summary path (post-amendment) — exact rules

- File: whichever path the amendment names; flat stub preserved either way; append-only.
- Every manifest row appended verbatim under an added `## s24 C3 batch — <UTC>` heading,
  preceded by the op timestamp, branch/head, the step-0 stub sha256, and
  "appended by C5 (audit-trail), no rows rewritten".
- The existing 11-row catalogue + Flag-4 note are never rewritten; old rows
  are not edited.
- `plans/reference-manifest.txt`: same rows; the manifest is the machine-readable
  one, the summary is its human-readable companion — one wording, not two.

---

## 5. Reference-integrity gate (acceptance)

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict --json
test $? -eq 0
grep -E '^OK=' checker-output | awk '{print}'    # expect FAIL=0 WARN=0
```
- PASS (exactly): `FAIL=0 WARN=0`, exit `0`, full finding identities preserved.
  Pre/post identity diff (STEP 7) recorded with the evidence: introduced /
  repaired / unchanged sets, by finding-identity tuples.
- FAIL: any count or identity disagrees → acceptance BLOCKED; evidence keeps
  both identities + stdout/stderr/exit + UTC + branch/head; report names the
  failing step (2/4/5/6/7/8) and what is required next.
- Side assertions inside the gate (from the post-move checks, run with it):
  every moved source absent at old path and present at target (basename exact);
  no LIVE file edited outside its approved rewrite set (`git diff --name-status`);
  `plans/archive/*.md` count == step-0 archive count + logged C3 moves;
  stub sha256-prefix unchanged up to the appended section (append-only).
- Counts are diagnostic only; only the identity set + verdict count is accepted
  as evidence (a `wc -l` of `git status | grep R` does not stand alone anywhere).

---

## 6. What stops this checklist

5 preconditions (§1 GATE A.1), every red gate (STEP 2/3/4/5/6/7/8), a new
unclassified `plans/*.md` file or hash/line/tracking drift vs step 0 on any
affected path, an unattributable third-party diff touching a C5-owned path,
or a second writer in-flight on the same tree → all stop the run, no file
writes, with command, exit, UTC, head + tree snapshot recorded into the evidence.

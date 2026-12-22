# Phase 6 C3 Move Checklist — FIX (s25)

**Task:** revise `plans/work-p6-c3-move-checklist-s25.md` to address every required change in
`plans/review-work-p6-c3-move-checklist-s25.md` (**CHANGES_REQUESTED**): remove the unsafe generated
move list and bulk execution loop and restore the C3 approval, control and link gates.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no file moved, renamed or committed; no Git-mutating command; no benchmark, test,
checker or build was run. This document is **planning only and self-blocked** — checking any box
below never authorizes a move, a content edit, a commit, or C5 sign-off.

**Capture:** 2026-12-17T13:22:10Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Shared-tree limitation: `git status
--short` shows **212 porcelain entries**, the tracked modification `M status.md`, and **211
untracked entries under `plans/`** (mostly other agents' reports). Any count taken here is
time-scoped and will drift; it is not a disposition.

**Governing authority (re-anchored):** the S23 prep `plans/phase6-c3-prep-s23.md` is
**CHANGES_REQUESTED** and its approved replacement `plans/phase6-c3-prep-fix-s24.md` supersedes the
unsafe instructions; the governing reviews are `plans/review-phase6-c3-prep-fix-s24.md`,
`plans/review-work-p6-c3-census-script-s24.md` and
`plans/review-phase6-c3-execution-plan-draft-s24.md`. CI/Parity/Rust workflow files,
`c12-rust-verification-loop.txt` and `phase5-results/*` are **not** a basis for a C3 move checklist
and are no longer cited for that purpose.

## 0. Disposition — BLOCKED / planning only

**C3 is BLOCKED.** No candidate is approved for archival and no exact execution list exists
(`phase6-c3-prep-fix-s24.md:18–22,475–481`). There is no approved checked-in approval artifact or
revision/hash to point at. A `/tmp` file is scratch, not authority (`:59–62`). C5 records only
actual, approved, executed moves after reconciliation (`:544–551`), not predicted C1 moves and not
a generated C3 list. Closing the gates in §8 requires a separate reviewer/supervisor sign-off.

## 1. Removed: the generated move list and bulk execution loop

The prior checklist generated a 375-line list from the old `find`/`sed` filename filter and piped it
into a `git mv` loop. **Both are removed.** That filter is not an approved move manifest:
`phase6-c3-prep-fix-s24.md:10–15,32–35` states the 203-row historical table is a snapshot, "neither
a current candidate manifest nor an approved execution list," and that "the old `find`/`sed`
generator is **not authoritative**. No bulk move script. A generated census may be used only as an
input for per-file review."

Verified problems with that filter at this capture:

- It still selects protected control files — `plans/phase6-docs-merge-map.md`,
  `plans/phase6-chunk-precheck.md`, `plans/phase6-user-gated-items.md` — and the separate
  `plans/phase6-stale-claims-20261212.md`. Selection by the filter is **not** approval or
  archival status.
- It selects paths that are **not tracked** by Git (`git mv` cannot operate on them), and it has
  no collision check.
- Counts are time-scoped only: the review recorded **1,078 regular files, 189 not in the tracked
  set** (historical); the same filter returns **1,100** lines at this 13:22Z capture. Neither figure
  is a move authorization.

The earlier **375** count, the **47-file** superseded inventory, **206→215** flat `plans/*.md`, and
the "only `phase6-c3-prep-s23.md` modified" statement are **historical** claims from the S23 era;
they are not live state (current state: §0 capture).

## 2. Required read-only census and durable approval artifact

The only sanctioned census is read-only and never piped into `git mv`
(`phase6-c3-prep-fix-s24.md:57–72`):

```bash
cd /home/node/work/memdio
find plans -maxdepth 1 -type f -name '*.md' -print | LC_ALL=C sort
```

For **every** entry the owner must record, in a **durable, checked-in, versioned** artifact that has
been designated the approval record: current path; proposed disposition (`KEEP LIVE`,
`ARCHIVE CANDIDATE`, `DEFER/USER-GATED`); flat destination if candidate; scope tag; rationale;
owner; reference impact; and review/approval status. A file without an individual classification
and sign-off is **HOLD / NOT APPROVED**. `review-phase6-c3-prep-fix-s24.md:8–11,31–33` requires the
**full** inventory (203 historical rows plus every later addition), review sign-off of the exact
checked-in revision, and a recorded hash/revision, census timestamp, reviewer and approval date.
New or changed files invalidate the list and require refresh and renewed sign-off.

Preconditions before any execution: that exact artifact revision approved; **D-003 hold lifted**
(while E is held, workers plan and review only — no source changes, remote access, benchmarks or
commits, `decisions.md:26–30`); and a **separate formal execution authorization**.

## 3. Fail-closed gates restored

These gates are mandatory and none is satisfied here:

- **Controls stay live.** `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`,
  `phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md`, plus the execution/ops/dry-run/readiness
  records and the C3–C6 prep records, are not reclassified until a reviewed replacement is authored
  **and** a formal reference-update plan is approved **and executed before reclassification**
  (`plans/work-p6-c3-prep-final-recheck-fix3-s24.md:329–340`, cited in the review at `:10`; that file
  exists at this capture while the review's `phase6-c3-prep-final-recheck-fix3-s24.md` spelling does
  not).
- **Individual holds retained:** unresolved user-gate evidence; the **C7 owner hold** on
  `release-cut-workflow.md`; per-file exact `review-<stem>`/`work-<stem>` disposition and pair
  unity; C1/C3 `README` ownership resolution; and the zero-collision stop condition.
- **Any later authorized procedure** must, per file, preflight the **signed exact source and
  destination**, Git tracked state, contents, destination collisions, and required reruns, and must
  **stop closed on the first failure** (the removed loop continued after failure, had no collision
  check, and cannot `git mv` untracked files). **No filename workaround and no overwrite** is
  authorized.
- **D-006** (`decisions.md:44–49`) authorizes **move-not-delete** of superseded artifacts; it does
  **not** establish that Git tracks history merely because `git mv` was used. The destination stays
  a flat `plans/archive/` with filenames preserved, no subdirectories and no deletion.

## 4. C1/C3 scope separation and corrected paths

The four `docs/history/` moves, `docs/README.md`, the `mepio` typo and
`review-phase6-c1-prep-s23.md` are **C1 matters, not C3 archive outputs**. Live verification:

| Prior claim | Verified live state at 13:22Z |
|---|---|
| `docs/history/legacy-plans/` exists, to hold 4 files | **Absent.** `docs/history/` contains exactly `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md` |
| `docs/README.md` / `plans/README.md` exist | **Both absent** |
| `plans/workflows/.../mac.md` workflow files | **No `plans/workflows/` dir**; the files are `plans/phase3-remote-runbook-agent37.md` and `plans/phase3-remote-runbook-mac.md` |
| `mepio-complete-plan.md` is a source file | Stale execution-plan spelling; actual name is `docs/history/memdio-complete-plan.md` (`plans/review-phase6-c1-prep-s23.md:7,15`) |
| `phase6-stale-claims-20261212.md` already archived | **Present at `plans/` top level**, not approved and not archived; it is distinct from `stale-claims-inventory.md` / `stale-claims-recheck.md` |
| "4 renames + `?? docs/README.md`" as expected status | Cannot be the expected status of a plans-only bulk operation |

The wildcard "`phase6-*-md`" pointers are replaced with exact verified paths:
`plans/phase-plan.md`, `plans/phase-plan-r5.md`, `plans/phase6-execution-plan.md`,
`plans/phase6-docs-consolidation-plan.md`, `plans/phase6-ops-docs.md`,
`plans/phase6-dryrun-path-audit.md`, `plans/phase6-readiness-s23.md`,
`plans/phase6-c2-rulings-brief.md`, `plans/phase6-c3-prep-fix-s24.md`,
`plans/stale-claims-inventory.md`, `plans/stale-claims-recheck.md` and
`plans/readme-link-check-20261212.md`.

## 5. Link gate — governing rule replaces the stale baseline

`OK=132 WARN=0 FAIL=86` is the **S23 historical** result; its source records **306 scanned files**
(`plans/phase6-c3-prep-s23.md:313`), not 337. It is not a current invariant and is not reproduced
here (no checker was run). The governing gate (`phase6-c3-prep-fix-s24.md:488–525`,
`review-phase6-c3-execution-plan-draft-s24.md:7–11`) requires:

- A fresh **same-root strict** before/after capture with unique JSON output paths, recording full
  stdout, exit code and JSON — not `head -1` / `grep -c` pipelines, which are non-strict, discard the
  checker exit, and cannot implement the comparison.
- A complete **occurrence-aware per-link inventory** (source path, line, kind, normalized and raw
  target, resolved path, status), preserved before and after, matching by mapped source,
  occurrence, kind and target including duplicates, with inbound references checked.
- Mapping **only approved moved-source paths** from `plans/<name>` to `plans/archive/<name>`, then
  classifying each record as **introduced / repaired / unchanged / changed** (including changed
  targets where aggregate counts are equal). Aggregate equality does **not** prove no regression.
- **Absolute acceptance remains BLOCKED** pending failure classification and an **authorized
  resolution of the strict/non-strict criterion conflict** (strict `FAIL=0/WARN=0` fix3 proposal vs
  the non-strict zero-broken-links command at `plans/phase6-execution-plan.md:134–136`). Identical
  pre/post failures are not sign-off.

## 6. Content edits, publication and C5 kept separate

Reference rewrites in `phase-plan.md` / `phase-plan-r5.md` / other docs, changing another review's
grep, and the `mepio`→`memdio` typo fix are **content edits outside leaf-move scope** and need
separately approved ownership and exact changes — not automatic post-move actions. `git add` and
`git commit` are Git mutations requiring **separate explicit authorization**; a move authorization
is not publication authority. C5 records only actual approved executed moves after reconciliation.

## 7. Gate checklist — all open, no self-approval

- [ ] Full current read-only census captured with timestamp, HEAD and scope/path-set identity.
- [ ] Durable, checked-in, versioned full-inventory artifact authored; every file individually
      classified with owner, rationale, references and reviewed sign-off.
- [ ] Exact artifact revision/hash, reviewer and approval date recorded; artifact approved.
- [ ] D-003 hold lifted and separate formal execution authorization obtained.
- [ ] Controls and execution/ops/dry-run/readiness/C3–C6 prep records retained live with a
      reviewed replacement and an executed reference-update plan.
- [ ] User-gate evidence, C7 owner hold, per-file exact review/work disposition, C1/C3 README
      ownership resolution and zero-collision stop condition retained.
- [ ] Fail-closed preflight (signed exact src/dst, tracked state, contents, collisions, reruns)
      and stop-on-first-failure behavior specified.
- [ ] Fresh same-root strict before/after link captures with full occurrence-aware inventory and
      introduced/repaired/unchanged/changed classification, including inbound links.
- [ ] Strict/non-strict criterion conflict resolved by recorded authorization.
- [ ] Content edits, publication and C5 separately authorized and reconciled.
- [ ] `docs/releases/phase0/` left byte-for-byte untouched; flat destination, no deletion.

**Until every gate above is independently signed off, C3 remains BLOCKED / planning only. There is
no "APPROVED/FIXED → proceed to C5" step in this document.**

## 8. Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-move-checklist-fix-s25.md` | created (this revised report) |
| `plans/work-p6-c3-move-checklist-s25.md` | original report (unchanged; superseded by this fix) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).

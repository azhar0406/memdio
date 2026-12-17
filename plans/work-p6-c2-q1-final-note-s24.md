# Phase 6 C2 Q1 — final GEMINI options disposition and blockers (s24)

**Purpose:** consolidate the corrected options plan `plans/phase6-c2-q1-gemini-options-fix-s24.md` and its review `plans/review-phase6-c2-q1-gemini-options-s24.md` into a final Q1 disposition note.  
**Status:** recommendation and blockers only. This note is not a user ruling, execution authorization, or record that Q1 is complete.  
**Mode:** read-only; no source, pointer, configuration, decision, or Git state was changed.

## 1. Disposition in brief

- **Recommended for a user decision: Option A — keep `GEMINI.md` absent under a strict single-pointer policy.** This is a recommendation, not a selected or authorized option (`phase6-c2-q1-gemini-options-fix-s24.md:10–14`).
- **Decision state: OPEN / BLOCKED.** The options fix reports no durable user ruling selecting A or B; neither the recommendation, prior analysis, status note, review approval, nor checked box is a substitute for a user decision (`fix-s24:10–12`; review `:9`).
- **Pointer state:** at the fix's 2026-12-17 inspection, both root `GEMINI.md` and `AGENTS.md` were absent and ignored by `.gitignore:199–200`; this is limited to the inspected checkout/ref scope, not all clones, backups, or external policy (`fix-s24:14`).
- **No pointer deletion is pending for A:** because `GEMINI.md` is already absent, do not run `git rm`, prepend a banner, or claim deletion. If A is chosen, retain absence and separately record the disposition (`fix-s24:16–22`).
- **Operational acceptance remains blocked** until a ruling is recorded, owners accept exact scoped supersession work, active instructions are reconciled, and the applicable repository link gate passes (`fix-s24:18–22,76–85,219–223`).

## 2. Options and consequences

| Option | Meaning | Current feasibility / conditions | Disposition |
|---|---|---|---|
| **A — strict single-pointer / absent GEMINI** | Keep `GEMINI.md` absent; record it as absent/already retired. No pointer-file operation is made. | Recommended only. Requires explicit durable user ruling and a separate decision-record write. It does not create `AGENTS.md` or prove a consolidation criterion requiring one or two pointers. Active plan/merge-map instructions still need scoped owner-authorized supersession. | Preferred recommendation, **not authorized or selected**. |
| **B — banner pointer** | The old merge-map describes prepending a redirect banner to `GEMINI.md` (`plans/phase6-docs-merge-map.md:47`). | `GEMINI.md` is currently absent. Thus this is not a simple banner edit: any future creation/tracking and `.gitignore` policy implications require an explicit separate ruling and authorization. No creation is implied by the current recommendation. | Alternative remains open; not authorized. |

The earlier merge-map also described Option A as `git rm GEMINI.md`; that instruction cannot be applied to a path already absent. The fix says the current row's alternatives must be replaced or clearly superseded after a user ruling; do not execute either old operation mechanically (`fix-s24:18,76–81`).

## 3. Classified tracked-reference inventory and required treatment

The corrected plan captured a case-sensitive tracked working-tree query at **2026-12-17T07:55:30Z**:

```bash
date -u +%Y-%m-%dT%H:%M:%SZ
git grep -n 'GEMINI' -- ':!phase5-results/**'
git grep -n 'GEMINI' -- ':!phase5-results/**' | wc -l
git grep -n 'GEMINI' -- ':!phase5-results/**' \
  | cut -d: -f1 | sort -u | wc -l
```

Result: **64 matching lines across 15 tracked paths** in the selected tracked working-tree scope; the fix classifies them as 1 config line, 27 active/current-planning lines, and 36 dated/history lines (`fix-s24:28–40,74`). This is not a count of all mentions, links, untracked files, ignored files, or snapshot copies, and is time-bound. Refresh before any implementation; do not mechanically substitute this count for the different historical `16 planned references` described in the consolidation plan.

### Active/current planning and config — exact observed anchors

| Path and exact tracked matches at capture | Classification / blocker and safe disposition |
|---|---|
| `.gitignore:200` | Config ignore rule, consistent with absent pointer. No change is implied by A; changing it is a separate policy decision (`fix-s24:44–48`). |
| `plans/phase6-chunk-precheck.md:12,24,30` | Active precheck: lines 12/24 describe presence/edit scope and are stale against current absence; line 30 accurately says user-gated while no decision is recorded. Owner review and exact scoped correction/supersession required (`fix-s24:50–55`). |
| `plans/phase6-docs-consolidation-plan.md:31,101,121,123,125,150,248,249,336,381,407,420` | Mixed inventory, rationale, options, open questions and success criteria. Lines 150, 248–249, 407, 420 retain active choice/completion conditions; 121/123 preserve both options; 31/101 need factual review. A user ruling alone does not supersede these statements. Plan owner must authorize scoped treatment; retain history (`fix-s24:55,78–85`). |
| `plans/phase6-docs-merge-map.md:47,200,211` | L47 is operative and says delete-or-banner; A branch says update **16** references, with paths/lines in the consolidation plan. L200 repeats the user gate; L211 says scripted deletion violates it. After a ruling, designated merge-map owner must replace L47 with the chosen no-op/policy/supersession action or mark it superseded by a named decision. **Do not change 16 to 0 based on link-target count.** (`fix-s24:56,78–80`; merge-map exact row `:47`). |
| `plans/phase6-execution-plan.md:25,50,72,85,157,158,197` | Options and C2 writable-set/verification instructions need reconciliation with the chosen disposition. Plan owner must explicitly amend C2 file set/dependencies; this note cannot expand them (`fix-s24:57,82`). |
| `plans/phase6-ops-docs.md:45,105` | Current-state/closure prose says GEMINI remains and pointer dedup is DONE. Former “general/no-action” classification is withdrawn; owner must review and authorize a dated correction/supersession if stale (`fix-s24:58`). |

The fixed plan separately classifies dated/historical records to preserve, including `plans/phase-plan-r3.md:231`, `plans/phase6-consolidation-dryrun.md:13,29,44,55,56,67`, `plans/phase6-stale-claims-20261212.md:5,54,55,58,59,62,66,67,70,71,74,75`, dated review files, `plans/untracked-inventory.md:4`, and append-only `status.md:284,842,847,850,869,904,909` (`fix-s24:60–74`). Do not bulk-rewrite dated history to empty the grep; a historical approval is not Q1 user authorization.

The three untracked copies `phase-plan-r4.md`, `phase-plan-r5.md`, and `review-r12-phase-plan-r4.md` were separately checked and had **no** case-sensitive GEMINI match. They are not tracked cross-reference rows (`fix-s24:98`). The independently verified zero Markdown link-target result does not eliminate operative prose references or authorize the L47 merge-map count change (`review:14`; `fix-s24:40,56,78`).

## 4. Untracked files and immutable snapshots

Keep the inventories separate: `git grep` above sees tracked paths only and explicitly excludes `phase5-results/**`. At the separate 2026-12-17T07:52:37Z byte-scan capture, the fixed plan reports:

| Scope | Files with literal `GEMINI` | Matching lines | Literal occurrences | Treatment |
|---|---:|---:|---:|---|
| Non-snapshot untracked, non-ignored files | 43 | 404 | 458 | Working notes/reviews/recommendations; no owner inferred. Preserve absent explicit authorization. |
| `phase5-results/source-snapshot-s24/tree/` | 42 | 243 | 275 | Immutable snapshot; preserve. |
| `phase5-results/source-snapshot-final-s24/tree/` | 99 | 708 | 805 | Immutable final snapshot including nested original tree. Preserve. |
| Nested source-snapshot tree within final snapshot | 42 | 243 | 275 | Already included in the 99-file final-tree totals; do not double-count. |

These figures and their exact reproducible byte-scan command are in `fix-s24:87–136`. The earlier plan's claim that its 42 files included snapshot copies is withdrawn: its script excluded all of `phase5-results` (`fix-s24:136`). No snapshots or untracked notes are cleanup targets by default.

## 5. Required authorized work after a user ruling

No implementation step below is authorized by this note. If a user ruling is later recorded:

1. **Record the decision separately.** A designated decision-record owner must record exact option, date, scope and source/authorizing user in the approved durable location. This is a write even for A's pointer no-op (`fix-s24:18–20,138–144`).
2. **Assign owners explicitly.** The merge-map, consolidation-plan, execution-plan, chunk-precheck and ops-docs paths have different owners/scope. The fixed plan names no accepted owner for some paths: unknown ownership means blocked until an owner accepts the exact path and patch (`fix-s24:76–85`).
3. **Supersede active instructions, not every match.** At minimum, resolve merge-map L47, active consolidation-plan propositions, execution-plan C2 scope/instructions, and stale current-state claims in chunk-precheck/ops-docs. A decision record alone does not supersede their operational text. Preserve dated history and snapshots (`fix-s24:18–22,76–85,98`).
4. **Do not change `.gitignore` by implication.** Existing ignore rules may remain. Removing/changing rules or creating/tracking a new pointer requires a separate explicit policy approval (`fix-s24:21–22`).
5. **Verify contents, not just status.** Before/after verification must compare content/path identities, diffs, staged/index state, and snapshots; `git status` alone is insufficient. The fix gives a hash-manifest approach at `:169–217`. Do not stage/reset/restore/stash/amend to force a clean comparison.
6. **Refresh the reference and link inventories with explicit scope.** Record UTC, exact command, output, exit code and selected roots. Zero extracted Markdown targets means no matching link targets, not no prose references or no stale active instructions (`fix-s24:28–40,219–223`).

## 6. Blockers and stop conditions

1. **No user choice is recorded.** The recommendation for A is not authorization; keep Q1 decision/success markers unchecked (`fix-s24:10–14`).
2. **Pointer absent, so old delete/banner instructions are inapplicable as written.** Do not claim a deletion; B would require separately authorized creation/tracking and ignore-policy scope (`fix-s24:14,18–22`).
3. **Stale active prose and unknown ownership.** At least five active planning/config paths need exact owner review; unresolved owner or scope disagreement blocks the corresponding edits (`fix-s24:50–58,76–85`).
4. **The merge-map says 16, not 8 or 0.** Its planned count cannot be equated with current grep lines or link targets; exact minimal text changes must be derived and approved (`fix-s24:56,78–85`; merge-map `:47`).
5. **Tracked/untracked/snapshot inventories have different scopes and captures.** Refresh matching scope before implementation; never edit snapshot/history copies to make grep empty (`fix-s24:28–40,87–136,225–231`).
6. **Repository-wide strict links are still red in cited captures.** The review cites FAIL=172; the fix reports a later 2026-12-17T07:52Z run with `OK=528 WARN=0 FAIL=344`, exit 2. These are time-bound captures with changing scan populations, not Q1 target-link counts. Q1 had zero verified Markdown targets, but the independent repository strict gate remains blocked until its approved acceptance condition passes (`review:10`; `fix-s24:219–223`).
7. **No-op/integrity proof is not yet performed for a future action.** Do not interpret `git status` or empty log output alone as proof; the fix prescribes explicit exit/output checks and before/after file identities (`fix-s24:148–167,169–217`).

Stop any future implementation on changed pointer state, changed tracked inventory, mismatch between approved scope and owner acceptance, inaccessible/erroring paths, content/hash differences outside the allowlist, snapshot changes, a new unapproved pointer policy, or a failing/mis-scoped checker (`fix-s24:225–231`).

## 7. Final recommendation

Present **Option A** for explicit user decision: keep the already-absent `GEMINI.md` absent and record that no-op, then authorize only the exact active-instruction supersessions required to remove contradictions. Do not describe A as selected, do not run `git rm`, and do not change `.gitignore` or create `AGENTS.md` as part of it. If the user instead chooses B, treat creating/tracking the banner pointer and any ignore-policy changes as a separately scoped, explicit action. In either case, preserve historical records and snapshots; reconcile the active merge-map/planning instructions through accepted owners; verify with content identities and refreshed scoped inventories; and keep Q1 blocked until those gates and the separately approved strict-link gate are resolved.

*Read-only final disposition note. No Q1 ruling, owner assignment, pointer operation, source edit, plan edit, or Git mutation was made.*

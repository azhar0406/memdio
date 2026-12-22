# P5 C16 manual-sync fix verification — FIX (session 24)

**Task:** resolve the two required changes of
`plans/review-work-p5-c16-manual-sync-fix-verify-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c16-manual-sync-fix-verify-s24.md`: RC1 — the "all five actions are overreach"
analysis is wrong, because action 2 (reconcile D1) is required by the cited disposition fix §3;
RC2 — the report says "`decisions.md` has no E6" (untrue: unrelated Phase 0 E6 entries exist) and
states rebuild/probe and D5 equivalence/run requirements as unconditional gates.
**Mode:** READ-ONLY. This file is the only write. No source, evidence, plan, decision, ledger or Git
file was modified; no test, build, benchmark or network call.
**Capture:** 2026-12-17T10:17–10:19Z · branch `phase5-parity` · HEAD moving during capture.
**State note (the review's "Verified" premise has moved):** at review time
(10:15:12Z) `plans/work-p5-c16-manual-sync-fix-s24.md` was absent; it **now exists** (6,660 B, mtime
2026-12-17T10:16:36Z) and its own header still says "Capture: 2026-12-17T10:2xZ … HEAD moving", i.e.
it may be **in progress**. Nothing in this fix depends on its content; §5 records only what it
currently shows on the two points at issue. The review's two RCs are against the *verification
report's* analysis and stand either way.
**Supersedes:** §3 (action analysis) and §3's last bullet plus the "Decisions.md" wording of
`plans/work-p5-c16-manual-sync-fix-verify-s24.md` (`:100–126`), and its §4 summary-row 3.

---

## 0. RC closure map

| RC | Requirement | Where fixed |
|---|---|---|
| **RC1** | Correct the original-action analysis: not all five actions are overreach — action 2 (reconcile D1) is a legitimate need because the cited disposition fix §3 requires reconciliation before D1 leaves the active count; distinguish that need from the original's inaccurate framing; keep the E6 prescription, dependent ledger update, destructive rewrite and exception-dependent rerun explicitly rejected | §1: one action reclassified as **required but mis-framed**, four remain rejected |
| **RC2** | Disambiguate E6: `decisions.md` does contain unrelated Phase 0 E6 entries — say "no approved C16 D3 exception entry was found", not "decisions.md has no E6"; attribute rebuild/probe and D5 equivalence/run requirements to the source-attribution or no-divergence/closure path, not as unconditional prerequisites for every route; preserve separately authorized exception and corrective-fix options without preselecting | §2 (E6 inventory + corrected citations) and §3 (route-attributed gates) |

---

## 1. RC1 — corrected action-by-action analysis

The original's five "Required actions" (`plans/work-p5-c16-manual-sync-s24.md:27–33`) are quoted
verbatim below, each with its corrected classification. **Corrected result: 1 required (mis-framed),
4 rejected — not 5 overreach.**

| # | Original action (verbatim, `:29–33`) | Corrected classification | Authority / reason |
|---|---|---|---|
| 1 | "Add **E6** approved entry in `decisions.md` for D3 (title … APPROVED/N2, related PARITY.md:43, user vote ID TBD)" | **REJECTED — unauthorized pre-approval** | Lifted from `plans/work-p5-c16-crosscheck-s24.md:387–391` ("Future Steps: User approval … Add entry"), whose review is CHANGES_REQUESTED and whose RC2 says do not pre-authorize (`plans/review-p5-c16-crosscheck-s24.md:8`). The disposition fix row the original cites says the opposite: D3 "Unchanged: same-surface confirmation still required; **N2 is not approval**" (`plans/work-p5-c16-deviation-disposition-fix-s24.md:206`) and D3-ECC is "fix **or** explicit ruling" (`:207`). No C16 entry exists to point at (§2). |
| 2 | "Reconcile D1: decide keep/remove from active count (manual retraction vs crosscheck scoped vs disposition 'needs reconciliation')" | **REQUIRED — legitimate need, inaccurate framing** | The disposition fix's own corrected scope is: "reconcile the C16 review/crosscheck rows **and the manual inventory first**, then state the residual scope … the inventory and the test evidence must agree **before D1 is removed from the active count**" (`plans/work-p5-c16-deviation-disposition-fix-s24.md:176–179`, in §3 at `:169`). So reconciliation is a live obligation, not an overreach. What is wrong is the original's framing: it treats "decide keep/remove" as a free choice available now, with no reconciliation-first precondition, no evidence-agreement condition, and no statement that removal ≠ closure (equivalence stays unproven, `:172–174`). |
| 3 | "Update `phase5-exception-ledger.md` to reflect D3 approval" | **REJECTED — dependent on action 1** | It presupposes an approval that does not exist and may not be added without explicit user authorization (action 1). Ledger edits are outside this task's and C2's scope; no approved C16 D3 entry exists to reflect. |
| 4 | "**Rewrite** Phase 5 evidence (`phase5-results/c16-divergence-review.md`) at current HEAD without retractions/stale headings" | **REJECTED — destructive** | The truncated primary review must be preserved byte-exact (`f8c77bdc…`, 15,496 B); completion is a separate companion written only under explicit authorization (`plans/work-p5-c16-completion-plan-s24.md:147–150`; repair fix `:85–102,370–379`). A new report at the current HEAD is the non-destructive path, not a rewrite of the evidence file. |
| 5 | "Re-run criterion 16 verification after adding the entry" | **REJECTED as written — exception-dependent blanket rerun** | It presumes action 1 has happened. Verification is route-specific, not a global rerun "after the entry" (§3). |

**The one-sentence correction for the verification report:** *"Read-only source checks confirm each
is an overreach" (`:109`) is false for action 2; four actions (1, 3, 4, 5) are overreach as written,
while action 2 is a legitimate reconciliation requirement whose only defect is how the original framed
it.*

**What a compliant fix must still say about action 2** (so the correction is not itself an
overreach in the other direction):

- reconciliation is **record work**: align the C16 review, the crosscheck rows and the manual
  inventory, then state the residual scope;
- it **does not** authorize dropping D1, closing C16, or asserting byte equivalence;
- D1 leaves the active count only when the inventory and the test evidence agree, and the retraction
  itself proves "no framing divergence", not "all bytes and edge cases are equivalent"
  (`plans/work-p5-c16-deviation-disposition-fix-s24.md:171–175`).

---

## 2. RC2 — E6 disambiguation and conditional gates

### 2.1 What `decisions.md` actually contains

`grep -c 'E6' decisions.md` → **8** matches; all are Phase 0 gate/runbook material, none concerns
criterion 16 or D3:

| Line | Content |
|---|---|
| `decisions.md:49` | "E6 remains held on D-001 and on the new E3=B gate-contract choice (both USER decisions)" |
| `decisions.md:50` | `## D-007 — E6 gate contract: E3=B rescope vs frozen harness (CLOSED by USER — RATIFIED …)` |
| `decisions.md:60` | USER RULINGS: "D-007 — CLOSED by USER: RATIFIED. E3 = B is the E6 gate contract …" |
| `decisions.md:63` | "Next: E6 runbook final re-…" (Phase 1–6 approval note) |
| `decisions.md:73` | `## D-009 — E6 execution AUTHORIZED by USER (2026-12-11)` |
| `decisions.md:74` | "Authorized: the four E6 gate runs on the remote benchmark host …" |
| `decisions.md:81` | phase0-commit list: "`336714b` (E6 evidence + provenance)" |

`grep -c 'C16' decisions.md` → **0**; `grep -ci 'criterion 16' decisions.md` → **0**.

**Corrected wording:**

| Report wording (`plans/work-p5-c16-manual-sync-fix-verify-s24.md:113–114`) | Corrected wording |
|---|---|
| "`decisions.md` has no E6 and no pre-authorized exception" | "**No approved C16 D3 exception entry was found** (`decisions.md` contains eight E6 mentions, all Phase 0 gate/runbook entries at `:49,50,60,63,73,74,81`; zero `C16` / 'criterion 16' matches)." |
| "(Ruling A; the manual review `:9` says 'there is no exception entry at all, by design')" | "(Ruling A at `decisions.md:144–156`, vote `v1797096661`; the manual review's actual line is `plans/work-p5-c16-manual-review-s24.md:21` — 'No `decisions.md` entry approves a codec-parity exception; Ruling A explicitly forbids one unless H8 is proven infeasible and the user is asked first' — with the Ruling A row at `:15`. Its `:9` is the E2-closed paragraph, not this claim.)" |

So the disambiguation has two parts: (i) E6 *exists* as unrelated Phase 0 content — do not deny the
token exists; deny that any **C16 D3** approval exists; (ii) the manual-review citation is `:21`
(and `:15`), not `:9`.

### 2.2 The same overstatement appears in the original's own table

The original's "Decisions.md entries" row (`plans/work-p5-c16-manual-sync-s24.md:20`) asserts "None
exist (Ruling A design under Ruling A)" and calls the disposition fix's "Requires adding E6 entry"
a contradiction. Corrected: there is **no C16 entry**, and the disposition fix does **not** require
one — its D3 row requires same-surface confirmation and explicitly says "N2 is not approval"
(`:206`); the "add E6" instruction belongs to the rejected crosscheck (`:387–391`), not to the
disposition fix.

### 2.3 Route-attributed gates (replaces "unconditional prerequisites")

The verification report's last bullet (`:120–122`) lists "source-matched rebuild + probe + new `.so`
hash for D3-ECC; helper-pair equivalence + recorded run for D5; independent reviewer finding for D3"
as *the* replacement gates. Corrected: each gate belongs to a **specific route** (or to a specific
claim of attribution), not to every permitted resolution.

| Route | Authorization needed first | Evidence demanded **by this route** | Rebuild/probe a precondition? |
|---|---|---|---|
| **A — corrective parity fix** | separate approved task (options paper `plans/work-p5-c16-decision-options-s24.md:46–48`, Option A scope) | the fix plus verification on the **fixed** build: same-input outputs, correction semantics, returned-run of the affected parity suites | **No** — the fix is validated on its own build. A source-matched rebuild is needed only if someone attributes the *current* divergence to frozen source. |
| **B — reviewed finding of no divergence** | reviewer independence only; no user ruling | source-matched build (`maturin build` from `dfdef82e`), the same probe, the **new `.so` hash**, recorded run, and an independent reviewer finding | **Yes** — this route *is* the source-attribution path; without the rebuild the observation only describes the installed pair (`plans/work-p5-c16-deviation-disposition-fix-s24.md:42–47`) |
| **C — separately user-approved exception** | explicit user decision, recorded; no prefill, no vote-ID invention | the recorded user decision and the `PARITY.md:43` constraints it must address (same-stage accept/reject, identical bytes on acceptance) | **No** — a user may decide on the record as it stands; the rebuild is not a precondition of an authorized exception |
| **D — D5 closure (separate item)** | none for the analysis; user/supervisor only if a declaration is needed | (i) exact helper-pair output equivalence on the §1 boundary inputs, (ii) a decision that the names are internal/harness interfaces, (iii) a **recorded** run rather than the presence of test definitions (`plans/work-p5-c16-deviation-disposition-fix-s24.md:183–200`) | **No** — D5 is an API-surface question, independent of the D3/D3-ECC build question; its gates must not be attached to routes A–C |

No route is ranked, chosen or preselected here; a corrective fix and a separately approved exception
both remain available, and a reviewed no-divergence finding remains available (three distinct
resolutions, `plans/review-p5-c16-crosscheck-s24.md:8`).

---

## 3. Corrections to the verification report, line by line

| Location | Current text | Replace with |
|---|---|---|
| `:100–108` (intro + list) | "five 'Required actions' that are exactly what the review says to remove … confirm each is an overreach" | "four of the five are overreach as written (1, 3, 4, 5); action 2 is a **legitimate reconciliation requirement** whose framing in the original is inaccurate" |
| `:103–104` (action 2 bullet absent) | — | add: action 2 is required by disposition fix §3 (`:176–179`): reconcile review/crosscheck rows and the manual inventory first; D1 leaves the active count only when inventory and test evidence agree; removal ≠ closure |
| `:113` | "`decisions.md` has no E6 and no pre-authorized exception" | "**No approved C16 D3 exception entry was found**; `decisions.md`'s eight E6 mentions are Phase 0 gate/runbook entries (`:49,50,60,63,73,74,81`) and there is no `C16` match" |
| `:114` | "the manual review `:9` says 'there is no exception entry at all, by design'" | "the manual review says at `:21` … (Ruling A row `:15`; `:9` is the E2-closed paragraph)" |
| `:120–122` | gates listed as a single replacement set | attribute per route: rebuild/probe/new `.so` hash → route B (source-attribution) **and** to any claim that the divergence sits in frozen source; D5 equivalence/recorded run → D5 closure only; independent reviewer finding → route B; routes A and C carry no rebuild precondition (§2.3) |
| `:124–127` | "preserve all three distinct routes … without choosing, ranking, or prefilling one" | keep, and add: "the corrective-fix and separately approved exception routes remain available; no gate is imposed on them by the attribution path" |
| §4 summary row 3 (`:137`) | "original's Required actions 1–5 prescribe E6, ledger edit, rewrite, and generic rerun" | "actions 1, 3, 4 and 5 are rejected; action 2 is required but mis-framed" |

Also correct the review-status sentence at `:110–112`: the disposition fix row does **not** "demand
E6" — it demands a fix or explicit ruling, and explicitly states "N2 is not approval"
(`plans/work-p5-c16-deviation-disposition-fix-s24.md:206–207`).

---

## 4. What does **not** change

- **C16 remains BLOCKED/PENDING.** Nothing here closes it; D3-ECC is still an open, demonstrated
  divergence awaiting a fix, a reviewed no-divergence finding, or an explicit ruling.
- **No exception is authorized**, no `decisions.md` or ledger edit is directed, and no vote ID may be
  invented.
- **The truncated primary review stays byte-exact**; a completion report is a separate companion
  under separate authorization.
- **D1 is not closed** by the retraction: framing divergence only, equivalence unproven.
- **D5 is not settled as out-of-C16**; it is a separate API-surface item with its own closure
  conditions.

---

## 5. Observations on the in-progress fix artifact (recorded, not verified)

`plans/work-p5-c16-manual-sync-fix-s24.md` (6,660 B, 89 lines, mtime 10:16:36Z) now exists. Its
header still reads "Capture: 2026-12-17T10:2xZ … HEAD moving", so treat it as **in progress**. On the
two points at issue here:

- It **does** keep D3 ("unproven") and D3-ECC ("observed, blocks C16", attribution needs a
  source-matched rebuild) separate (`:45–58`) and it preserves four unpreselected routes (`:68–77`),
  which matches §2.3's route map.
- It **does not** carry action 2 as a live requirement: its supersede line covers "Required actions 1
  and 4" only (`:9–10`), and its D1 row records "record correction pending" (`:34`) without the
  reconciliation-first step from disposition fix §3.
- Its D5 row cites the options paper at `:48`; at capture `:48` is Option A's scope sentence
  (`plans/work-p5-c16-decision-options-s24.md:46–48`) and the "confirmed open and scoped as separate
  items" sentence is `:39–40` — worth re-checking when the file is final.

These are observations for the fix owner; this report edits nothing.

---

## 6. Read-only statement and limits

- Only reads were performed (`sed`, `grep -c`, `ls`, `date`); no write other than this file, no Git
  mutation, no test/build/benchmark.
- Counts and line numbers were taken at 10:17–10:19Z; the worktree drifts, and the two in-progress
  artifacts (`work-p5-c16-manual-sync-fix-s24.md`, this session's plans) may change after capture.
  Line citations were verified against the files as read at that time.
- The in-progress fix artifact is described as observed, not verified as complete.

*Read-only; only this file was written.*

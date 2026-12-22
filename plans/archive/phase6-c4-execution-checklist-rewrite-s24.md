# Phase 6 C4 Execution Checklist — REWRITE (session 24)

**Task:** rewrite `plans/phase6-c4-execution-checklist-s24.md` with corrected ordered-edit,
validation and gate steps. **Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks;
this file is the only write. **Capture:** 2026-12-17T08:1xZ, branch `phase5-parity` @ `64fae9b`.

**Inputs (exact):**
- `plans/phase6-c4-execution-checklist-s24.md` (the draft being corrected)
- `plans/phase6-c4-prep-s23.md` (rev 2, approved prep: policy resolution, addendum text, P1–P8
  validator, row-10 analysis)
- `plans/work-p6-c4-d5-line-recheck-s24.md` (the recheck report; see §0)
- Live docs, re-read 2026-12-17: `plans/phase-plan.md` (D5 lines), `plans/phase6-ops-docs.md`
  (L101/L126), `plans/stale-claims-recheck.md` (§4), `plans/review-phase-plan-r4-staleness-20261212.md`,
  `plans/phase6-execution-plan.md` (§2 rows 9–10, §3 check 2, §4 C4), `status.md:159`, `decisions.md`
  (D-006 L44–47).

---

## 0. Status of the D5 line recheck (correction)

`plans/work-p6-c4-d5-line-recheck-s24.md` reports that it could not verify anything: it looked for a
file named `ops-docs/phase-plan` and could not read the large prep file. Both reasons are
avoidable and the verification **has now been done live (read-only)**:

| Check (command) | Live result 2026-12-17 |
|---|---|
| `grep -n 'READY, NOT DELETED' plans/phase-plan.md` | exactly **1** match: **L55** |
| `grep -nw 'D5' plans/phase-plan.md` | exactly **4** matches: **L55, L63, L75, L86** |
| `grep -n 'D5' plans/phase-plan.md` (plain) | 6 lines: the above plus **L64, L87** = "MD5 recapture" (not D5 statements) |
| `grep -n '11 live' plans/review-phase-plan-r4-staleness-20261212.md` | **L75 ×2**, **L98 ×1** |
| `python3 -c "import os; [print(f, os.path.lexists(f)) for f in (...)]"` | all **False**: the three root duplicates and `.cao-tasks/20261205-phase0-resume` |

There is no file `ops-docs/phase-plan`; the intended sources are `plans/phase6-ops-docs.md` and
`plans/phase-plan.md`. No drift has occurred since the s23 map: the line numbers above match
`plans/phase6-c4-d5-live-map-s23.md` and `plans/phase6-c4-prep-s23.md` §1.2.

---

## 1. Execution gate (blocking; unchanged in substance, with exact decision ids)

Per `plans/phase6-c4-addendum-draft-s23.md` §7 and `plans/phase6-c4-prep-s23.md` §1.5/§9, C4 must
not execute the edit until the supervisor records these in `decisions.md` and amends the execution
plan:

1. **Mechanism approval** — dated supersession addendum approved in place of row 9's rewrite.
2. **Boundary approval** — widened C4 boundary "D5 row + its adjacent dated addendum block".
3. **Ownership assignment** — `plans/stale-claims-recheck.md` §4 amendment assigned to an
   independent owner (plan owner or C5), never C4.
4. **Execution-plan amendment** (`plans/phase6-execution-plan.md`):
   - **row 9** (currently L88: `| 9 | plans/phase-plan.md D5 row | fix "READY, NOT DELETED" → files deleted | C4 | ...`) → addendum wording (prep §1.4);
   - **§3 check 2** (currently L137) → "resolved by a dated supersession addendum **or** `phase-plan.md` archived";
   - **row 10** (currently L89) owner cell `C4/C3` → **C3**.
5. **Row-10 confirmation** — supervisor confirms the no-op/BUMP.

**Current gate state: CLOSED (not yet approved).** No Q2/D5-specific decision id exists in
`decisions.md`; only D-006 (L44–47) governs the move-not-delete default. Do not execute while this
gate is closed.

---

## 2. Ordered edit sequence (after the gate opens)

No step edits a historical line. Every step has an owner; only step E1 is C4's.

### E1 (C4) — insert the dated supersession addendum in `plans/phase-plan.md`

- **Target:** `plans/phase-plan.md` (tracked, kept live).
- **Insertion point:** immediately **after the Phase 0 status table's last row** (pre-insertion
  L57 `| Auth packet | ... |`) and **before** the `## Blocked on explicit user authorization (do not start)`
  heading (pre-insertion L59).
- **Action:** insert the verbatim block from `plans/phase6-c4-prep-s23.md` §1.3 (the
  `> **D5 supersession — 2026-12-17 (Phase 6 C4).** ...` block). Do not modify L55, L63, L75 or
  L86, and do not touch anything else in the file.
- **Why here:** same section as the D5 row, adjacent to it, zero existing bytes changed;
  `plans/phase6-ops-docs.md` L101 ("Historical docs are never rewritten. Append dated addenda or
  supersession banners") and L126 ("Phase-plan Phase 0 table superseded ... needs a dated
  supersession addendum, not a rewrite") prescribe exactly this.

### E2 (C3 owner; C4 records the no-op) — row 10

- **Target:** `plans/review-phase-plan-r4-staleness-20261212.md`.
- **Action: no edit (BUMP).** L75 already states root holds **8** `.md` files and calls "11 live"
  stale; the other occurrences (L75 second hit, L98) are the verbatim quote and the meta-note.
  Expected pre-edit counts: `[(75, 2), (98, 1)]`.
- The file is archived by C3 (flat leaf-move); C3 owns it. C4 only logs the no-op.

### E3 (independent owner, not C4) — `plans/stale-claims-recheck.md` §4

- **Target:** `plans/stale-claims-recheck.md` §4 (`### 4. D5 Deletion Status — ACTIVE`, L76; the
  `Corrected sentence` is L86).
- **Action:** the independent owner replaces the stale corrected sentence (it anchors L50 instead of
  L55 and claims "copies remain in `.cao-tasks/20261205-phase0-resume/`", which is absent in this
  checkout) with the prep §2 resolution text. **C4 must not perform this edit** (it is C4's own
  verification source).
- Until it lands, C4 records a mapping-decision reference; the validator P6 accepts the amendment
  marker **or** the recorded mapping decision, nothing else.

### E4 (plan owner) — execution-plan amendment (row 9, check 2, row 10 owner)

- Apply the §1 gate item 4 wording in `plans/phase6-execution-plan.md` (rows 9/10 at L88–89,
  check 2 at L137).

---

## 3. Pre-edit re-grep (run immediately before E1; fail closed on any drift)

```bash
cd /home/node/work/memdio
grep -n 'READY, NOT DELETED' plans/phase-plan.md            # expect exactly L55
grep -nw 'D5' plans/phase-plan.md                           # expect exactly 55 63 75 86
grep -n 'D5 Deletion Status' plans/stale-claims-recheck.md  # match by title; number may drift
python3 -c "import os;[print(f, os.path.lexists(f)) for f in ('e4-auth-runbook-path-consistency-review.md','e6-gate-run-checklist-draft.md','manifest-pending-recheck.md','.cao-tasks/20261205-phase0-resume')]"
                                                           # expect all False
git status --short                                          # read-only baseline; note concurrent edits
sha256sum plans/phase-plan.md plans/stale-claims-recheck.md plans/review-phase-plan-r4-staleness-20261212.md
```

If any count or line differs, re-locate by exact text and update the prep §1.2 map **before**
editing. Do not proceed on a stale line number.

---

## 4. Validation (fail-closed, after E1)

Run the P1–P8 validator from `plans/phase6-c4-prep-s23.md` §3 verbatim (it is the approved
validator; do not re-invent it here). Exit semantics: **0 = all predicates pass, 1 = a predicate
failed (named), 2 = command/IO error** (unreadable file/bad path; absence is `os.path.lexists`
returning False, never inferred from a failed command).

| Predicate | What it proves | Live tree today (change not applied) |
|---|---|---|
| P1 (×3) | each root duplicate absent (checked separately) | PASS (all absent) |
| P2 | `.cao-tasks/20261205-phase0-resume` absent | PASS |
| P3 | `**READY, NOT DELETED**` preserved exactly once | PASS (L55) |
| P4 (tokens + date) | exactly one dated addendum containing the three filenames, `superseded`, `status.md:159`, `D-006`, `in this checkout`, `unavailable historical citation`, `stale-claims-recheck` | **FAIL** (addendum not yet inserted) — expected |
| P5 | exactly four D5-bearing historical lines, each frozen fragment present once | PASS (4 lines) |
| P6 | recheck amended **or** mapping decision recorded | **FAIL** until E3 or the mapping note exists — expected |
| P7 | no unqualified "copies remain" in `phase-plan.md` | PASS currently (phrase lives in the recheck, not phase-plan) |
| P8 (×3) | addendum names the three filenames | **FAIL** (no addendum) — expected |

The s23 self-test (§3.1 of the prep) already demonstrated: live unapplied tree → `RESULT: FAIL`,
exit 1; simulated applied tree → all PASS, exit 0; fifth D5 line → P5 FAIL; duplicate addendum →
P4 FAIL. Re-run that self-test if the validator is modified.

**Post-edit expectations:** `RESULT: PASS`, exit 0, with P4’s date matching the actual execution date.

---

## 5. Gate / delivery checks (not all can be green today)

| Check | Command | Expected / today |
|---|---|---|
| Validator | prep §3 script | after E1+E3 (or mapping): PASS exit 0. Today: FAIL exit 1 (correct: nothing applied) |
| Row-10 BUMP | prep §4.3 python snippet | `row10 BUMP verified: [(75, 2), (98, 1)]` |
| Duplicate phase narrative | `git grep -n "Phase [0-9]" README.md status.md backlog.md decisions.md plans/phase-plan.md` | informational; no duplicate verbatim blocks |
| Relative links (strict) | `python3 scripts/check_relative_links.py --root . --strict` | **RED today** (2026-12-17 run: 1963 md files, 872 links, `OK=528 WARN=0 FAIL=344`, exit 2). Record the result; **no green claim**. The addendum adds no links, so it must not change the count. The gate is owned by the link-fix plan + C6. |
| Install dry-run (C2-owned, dependent) | `uv pip install -e . --dry-run` | exit 0; not affected by the addendum |

**C4 delivery gate (all required):** validator exit 0; row-10 no-op logged; all edits within the
approved boundary (E1 only for C4); execution-plan row 9 marked resolved-by-addendum; strict link
result recorded without a green claim.

---

## 6. Corrections vs. the s24 draft checklist

| Draft item | Correction |
|---|---|
| "Insert after Phase 0 table's last row (pre-insertion L57) before L59" | Confirmed correct: L57 is the table's last row, L59 the blocked heading (verified live). |
| "Exactly four whole-word D5 lines (no drift)" | Confirmed; specify that a plain `grep D5` returns 6 because of MD5 at L64/L87, so the validator must use the whole-word regex. |
| "P3: All four historical D5 lines (L55, L63, L75, L86) preserved exactly once" | Wording is misleading: only L55 contains `READY, NOT DELETED`; P3 checks that one, P5 checks all four by content. |
| "current baseline is FAIL=86" | Stale. Live baseline drifts (872 links, FAIL=344 at capture); record live output, never a fixed number, and never claim green. |
| Step 2 "No edit. Log as BUMP" (target row-10 file) | Correct, but the owner is **C3**, not C4: add the execution-plan row-10 owner amendment (`C4/C3` → `C3`). |
| Step 3 "No edit by C4" | Correct; name the independent owner and the exact target L76/L86 of `plans/stale-claims-recheck.md`. |
| Gate item "D-006 authorises..." | D-006 supports the no-delete default only; the D5 deletion authority is the `destructive`/`user-only` row. Do not cite D-006 as deletion authority. |
| `status.md:159` | Verified: the D5 DONE row with "copies intact" is exactly L159; the copies clause is historical (dir absent now). |

---

## 7. Grounding

`plans/phase6-c4-prep-s23.md` §1–§4, §7–§9 · `plans/phase6-c4-d5-live-map-s23.md` · `plans/work-phase6-c4-addendum-draft-s23.md` §2/§5/§7 · `plans/phase6-c4-execution-checklist-s24.md` · `plans/work-p6-c4-d5-line-recheck-s24.md` · live `plans/phase-plan.md` L55/L57/L59/L63/L75/L86 · `plans/phase6-ops-docs.md` L101/L126 · `plans/stale-claims-recheck.md` §4 (L76/L86) · `plans/review-phase-plan-r4-staleness-20261212.md` L17/L75/L98 · `plans/phase6-execution-plan.md` L88–89/L137/L169–170 · `status.md:159` · `decisions.md` D-006 (L44–47).

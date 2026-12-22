# Work — P6 C4 gate amendments (s39, independent owner)

**Date:** 2026-12-20
**Owner:** Independent owner (terminal 74a71ce4), not the C4 executor.
**Scope:** Docs-only amendments to two files per the approved C4 gate decision
(`decisions.md` "2026-12-20 Phase 6 C4 gate opening").

## 1. Reference inputs read

| Source | Sections read |
|---|---|
| `decisions.md` tail entry "2026-12-20 Phase 6 C4 gate opening" | items 1–5, validator route, strict-link criterion |
| `plans/phase6-c4-execution-checklist-fix-s24.md` | §1 (gate items 1–5), Step 1/2/3, §3.2 |
| `plans/phase6-c4-validator-route-draft-fix-s27.md` | §6.2 (independent owner), §6.3 (strict-link conflict) |
| `plans/phase6-c4-prep-s23.md` | §3 predicates (P1/P2/P4), §1.3 addendum text (as referenced) |
| `plans/stale-claims-recheck.md` | §4 (D5 Deletion Status) |
| `plans/phase6-execution-plan.md` | §2 migration table rows 9/10, §3 check 2 |

## 2. Changes made

### 2.1 `plans/phase6-execution-plan.md` (3 line-level edits)

**Row 9 replacement text** (migration table, line 88):

- Before:
  `| 9 | \`plans/phase-plan.md\` D5 row | fix "READY, NOT DELETED" → files deleted | C4 | \`plans/stale-claims-recheck.md\` claim #6 (file \`plans/stale-claims-recheck.md\`, "### 6. D5 Deletion Status — ACTIVE"); re-grep exact line at exec (\`phase-plan.md\` numbering shifted under concurrent edits). |`
- After:
  `| 9 | \`plans/phase-plan.md\` D5 statements | insert dated D5 supersession addendum after the Phase 0 table's last row (historical D5 statements preserved, pre-insertion L55/L63/L75/L86; ops-docs L101/L126); no rewrite | C4 | fail-closed validator §3 of \`plans/phase6-c4-prep-s23.md\`; verify six-month-visible banner, three files absent, \`.cao-tasks/20261205-phase0-resume/\` absent |`

This matches the approved checklist §1 item 4 ("row 9 replacement text") and the
D5 supersession addendum mechanism (item 1).

**Check 2 wording** (acceptance checklist, line 137):

- Before: `…must be resolved **or** \`phase-plan.md\` archived.`
- After: `…must be **resolved by a dated supersession addendum** or \`phase-plan.md\` archived.`

This matches the approved checklist §1 item 4 ("check 2 wording").

**Row 10 owner** (migration table, line 89):

- Before: `| C4/C3 |`
- After: `| C3 |`

This matches the approved checklist §1 item 4 ("row 10 owner `C4/C3` → `C3`")
and the no-op BUMP confirmation (item 5): `plans/review-phase-plan-r4-staleness-20261212.md`
stays unedited (no-op BUMP), row-10 owner is C3.

### 2.2 `plans/stale-claims-recheck.md` §4 (1 addition, 0 historical lines rewritten)

Added a dated amendment blockquote immediately after the existing "Corrected sentence"
paragraph (line 86), before the `---` separator. The historical lines (claim, live
verification, status, corrected sentence) are preserved unrewritten per the approved
mechanism (dated supersession addendum, not rewrite).

**Added text (corrected per review CHANGES_REQUESTED 16d2edf9, fix-2):**

```
> **2026-12-20 amendment (independent owner, Phase 6 C4 gate).** The "copies remain in
> `.cao-tasks/20261205-phase0-resume/`" clause above is stale: `.cao-tasks/20261205-phase0-resume/`
> is absent from this checkout (verified absent, `phase6-c4-execution-checklist-fix-s24.md` Step 0.4).
> This D5 entry is **Resolved by dated supersession** addendum pending insertion in
> `plans/phase-plan.md` by the C4 executor (Step 1, `phase6-c4-execution-checklist-fix-s24.md` §1),
> per the supervisor decision recorded in `decisions.md` ("2026-12-20 Phase 6 C4 gate opening").
> The historical lines above are preserved unrewritten; once the C4 executor inserts the
> supersession addendum, it supersedes the stale "copies remain" clause. See also
> `plans/phase6-c4-prep-s23.md` §3 (P1/P2/P4) and the execution-plan amendment in
> `plans/phase6-execution-plan.md` row 9 / check 2.
```

This satisfies the independent-owner amendment (gate item 3): removes the stale
"copies remain in .cao-tasks/..." clause by recording that the D5 entry is
**Resolved by dated supersession** addendum (exact approved P6 marker per checklist
§3 P6: `amended = "supersession addendum" in recheck and "Resolved by dated
supersession" in recheck`), references the decision record, and does not rewrite
historical lines. The amendment does **not** claim the phase-plan addendum is already
inserted — it is worded as pending insertion by the C4 executor (Step 1).

### 2.3 Fix-2 corrections (review CHANGES_REQUESTED 16d2edf9)

Two issues were identified in the original §4 amendment and corrected:

1. **P6 marker:** the original said "resolved by the dated supersession addendum"
   (lowercase). The approved P6 predicate (`phase6-c4-execution-checklist-fix-s24.md`
   §3, line 218) requires the exact case-sensitive marker `Resolved by dated
   supersession` together with `supersession addendum`. Corrected to
   `**Resolved by dated supersession** addendum`.

2. **Premature insertion claim:** the original said the addendum was "inserted in
   `plans/phase-plan.md`". The phase plan is untouched (C4 executor owns Step 1
   insertion). Corrected to "pending insertion in `plans/phase-plan.md` by the C4
   executor".

## 3. Files NOT edited (verified untouched)

- `plans/phase-plan.md` — `git diff --stat` shows 0 changes; "READY, NOT DELETED" at L55 intact.
- `plans/review-phase-plan-r4-staleness-20261212.md` — no-op BUMP (unedited).
- No scripts, tests, or any other file touched.

## 4. Acceptance checks (exact commands and outputs)

### 4.1 `git diff --check`

```
$ git diff --check -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
rc=0   (no whitespace errors)
```

### 4.2 `git diff --stat`

```
$ git diff --stat -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
 plans/phase6-execution-plan.md |  6 +++---
 plans/stale-claims-recheck.md  | 11 +++++++++++
 2 files changed, 14 insertions(+), 3 deletions(-)
```

Only these two files changed.

### 4.3 Link checker

```
$ python3 scripts/check_relative_links.py --root . 2>&1 | grep -E "^OK=|^FAIL=|^WARN="
OK=595  WARN=0  FAIL=392
```

Baseline OK=595 WARN=0 FAIL=392 preserved — 0 new FAIL/WARN.

### 4.4 No new FAIL/WARN from changed files

```
$ python3 scripts/check_relative_links.py --root . 2>&1 | grep -E "phase6-execution-plan\.md|stale-claims-recheck\.md"
(no output — 0 FAIL/WARN from changed files)
```

### 4.5 phase-plan.md untouched

```
$ git diff --stat -- plans/phase-plan.md
(empty — no changes)

$ grep -n "READY, NOT DELETED" plans/phase-plan.md
55:| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` |
```

## 5. Changed files summary

| File | Change |
|---|---|
| `plans/phase6-execution-plan.md` | Row 9 replacement text (D5 supersession addendum), check 2 wording, row 10 owner C4/C3 → C3 |
| `plans/stale-claims-recheck.md` | §4: added dated amendment blockquote with exact P6 marker "Resolved by dated supersession" addendum pending C4 executor insertion; historical lines preserved |

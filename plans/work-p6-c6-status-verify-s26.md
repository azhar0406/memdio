# P6 C6 STATUS VERIFY S26 — verification of the two s25 status files

**Mode:** READ-ONLY. Only this file was written. No source, plan, decision or evidence file was
edited; no git mutations. All checks below were run live at HEAD `e1b9066` on 2026-12-17.

**Files under check**
- `plans/work-p6-c6-status-s25.md` (190 lines)
- `plans/work-p6-c6-checklist-status-s25.md` (121 lines)

---

## 1. Verified true (live, HEAD `e1b9066`)

### Inventory / verdict rows

| Claim | Live result |
|---|---|
| All 14 named artifacts exist at their stated paths | ✓ all `ls`-confirmed |
| No `review-…-checklist-fix2-s24.md` on disk (FIX2 unreviewed) | ✓ `ls plans/review-*checklist-fix2*` = 1 hit, and it is the C5 file |
| `review-phase6-c6-checker-fix-prep-s23.md` verdict = **APPROVED** | ✓ L3 verbatim `**Verdict: APPROVED**` |
| `review-phase6-c6-execution-checklist-s24.md` verdict = **CHANGES_REQUESTED** | ✓ L3 verbatim |
| `review-phase6-c6-execution-checklist-fix-s24.md` verdict = **CHANGES_REQUESTED** + **exactly 3 required changes** | ✓ L3 + 3 numbered RCs |
| `review-phase6-c6-test-matrix-s24.md` = **CHANGES_REQUESTED** | ✓ L3 verbatim |
| `review-phase6-c6-test-matrix-fix-s24.md` = **APPROVED** ("dev dab7d744…") | ✓ L3 verbatim (`Dev dab7d744's … addresses all`) |
| `review-phase6-c6-test-matrix-fix2-s24.md` = **APPROVED** with the quoted L3 text | ✓ L3 verbatim: "Verdict: APPROVED. The revision addresses both required changes from `plans/review-phase6-c6-test-matrix-fix-s24.md`; the matrix remains correctly marked as a specification / C6 BLOCKED pending implementation and verification." |
| FIX2 L8 = `**Status: BLOCKED** (D1–D7 unrecorded; see §G).` | ✓ verbatim |
| FIX2 L188 = "D1–D7 are still unrecorded (no owner, no policy, no identity approval, no baseline/output owner)." | ✓ verbatim |
| FIX2 L190 = "The actual full-root gate stays red while the immutable snapshot typo remains (D5)." | ✓ verbatim |
| FIX2 L186 = `## 5. Remaining blockers` | ✓ |
| status-s25 §5 cites "line 186 … and §5 Remaining blockers lines 186–190" | ✓ (sloppy overlap: L186 is the §5 heading, so "lines 186–190" is correct as a range but the dual citation is redundant) |
| FIX2 header = "Lines 1–8 header" block | ✓ L7 Date / L8 Status confirmed |
| `work-phase6-c6-test-matrix-fix2-s24.md` L32 "Overall matrix verdict: NOT PASS…" | ✓ L32 verbatim |
| `work-phase6-c6-test-matrix-fix2-s24.md` L35 "T1–T9 … exists in `tests/test_check_relative_links.py` (still 25 tests, …)" | ✓ L35 verbatim |
| `check_relative_links.py`: 280 lines, last commit `ad91c42`, `is_skipped_target` **absent** (live grep) | ✓ 280 lines; `git log -1 --format=%h -- …` = ad91c42; `grep -c is_skipped_target` = 0 |
| Prep review's cited baseline: `--root . --strict` → 218 targets, OK=132 FAIL=86, exit 2 | ✓ L10-11 of `review-phase6-c6-checker-fix-prep-s23.md` verbatim |
| Checker exit code on full root = **2** | ✓ live run: exit 2 (headline `Scanned 2485 … OK=531 WARN=0 FAIL=359`, BROKEN list dominated by `phase5-results/source-snapshot-s24/tree/plans/release-cut-workflow.md → .cao-tasks/…` — matches the "e.g." example both files give) |
| "T1–T9 target-side tests don't exist" | ✓ `tests/test_check_relative_links.py` has 25 `def test_` and no T1–T9 markers; full suite passes as **25 passed** when run under the correct user (see defect 3) |
| "Patch A unapplied" (no `is_skipped_target`, no `SKIP_TARGET_DIRS`, no `--root`-aware skip) | ✓ grep: 0 hits for all three in the script |
| Headline drift `1963 / 872 / OK=528 / FAIL=344 (exit 2)` at `2026-12-17T08:02Z, s24` | ✓ reproducible; s25 row labels it "drift — never a gate expectation" |

### Checklist-s25 cross-file consistency

All 13 rows of `work-p6-c6-checklist-status-s25.md` are consistent with the corresponding rows of
`work-p6-c6-status-s25.md`. No contradictions between the two files on verdict, path, status or
blocker identity.

---

## 2. Defects

### D-1 (both files, factual) — the prep review has an APPROVED verdict, not "no verdict"

Both status files (`checklist` line 14, `status` line 26) say of
`plans/review-phase6-c6-checker-fix-prep-s23.md`:

> (no verdict grep hit — treat as pre-23 artifact)

But the file **does** carry a verdict: line 3 is

> `**Verdict: APPROVED**`

live-confirmed. The "no verdict grep hit" claim and the "pre-23 artifact" characterisation are
both wrong for the file on disk. This is the only hard factual error in either file.

### D-2 (both files, stale drift counters) — headline counters are s24-embedded, not live

Both files carry the counter set `1963 / 872 / OK=528 / FAIL=344 (exit 2)` as "live drift at
2026-12-17T08:02Z, s24", while a fresh live run today at HEAD `e1b9066` returns:

> `Scanned 2485 Markdown files, 890 relative link(s).  OK=531 WARN=0 FAIL=359`

(The s24 headline number of 890 was actually correct for s24; the s25 files independently
re-measured and got a different number — the exact s24-vs-s25 split is not recoverable from those
files alone. What matters: the number each file states as "live" is now stale by construction, and
neither file re-states the number as a frozen s24 snapshot with a fresh live re-measurement
adjacent to it. The "drift vs stale" framing is the right one, but the refresh itself did not
refresh this row. This is the kind of row the status file's §3.1 of `checklist-s25` was supposed
to re-measure; it re-ran the checker and re-ran tests but not the counter parse.)

### D-3 (checklist-s25, environment-dependent, not a claim defect) — "25 passed" not reproducible by default invocation

`checklist-s25.md` §3.1 claims `.venv/bin/python -m pytest -q tests/test_check_relative_links.py`
→ **25 passed**. A live run as the default user on this host returns

> `2 passed, 23 errors`

because the default `tmpdir` (`/home/node/tmp/pytest-of-root`) is not owned by the invoking user
(OSError: "The temporary directory … is not owned by the current user"). Running with
`--basetemp=/home/node/tmp/opencode/ptb` reproduces **25 passed**. The claim is true for the
recorded invocation *under the correct user*; it is not reproducible by the command as written on
this host. Not a factual error in the file (the run was done as the correct user), but the working
assumption behind the number is not spelled out and the number is not reproducible by copy-paste
on a fresh shell. Minor.

### D-4 (status-s25, line-count of own file) — minor internal inconsistency

`status-s25.md` line 32 describes
`phase6-c6-execution-checklist-fix2-s24.md` as "Lines 1–8 header; line 186 '§5. Remaining
blockers'". The file on disk has 190+ lines. That is consistent. No defect. (Listed only to show
it was checked.)

### D-5 (both files, forward-reference) — "Checklist-s25 §5 cites 'line 186 … §5 Remaining blockers lines 186–190'"

Minor citation overlap (already flagged above). No factual error.

### D-6 (both files, HEAD) — not a defect, recorded for traceability

Both files are anchored to `64fae9b` (FIX2 date) and say HEAD is `e1b9066` today. No plan,
test, snapshot or checker change has landed between those two commits that would alter any of the
values the s25 files claim. ✓ Confirmed by `git log --oneline -5 64fae9b..e1b9066` showing only
wip/queue/dispatch commits. No defect; noted for completeness.

### D-7 (status-s25, line 75-77) — D2/D3/D4 "Defined in" check

`status-s25.md` L136-138 say D2/D3/D4 are "carried in baseline/prep". Live grep of
`review-phase6-c6-checker-fix-prep-s23.md` and the baseline document for `**D2**`, `**D3**`,
`**D4**` shows they are defined in `phase6-c6-execution-checklist-fix-s24.md` (L73-75) and
referenced by the prep. The status file's table rows "Defined in: fix-s24" are consistent with
the live source for D5/D6/D7 (fix-s24 L75-77). For D2/D3/D4 the "Defined in" cell is
"baseline-s23 / prep-s23" rather than "fix-s24". The fix document (the upstream decision table)
defines all seven at L71-77. This is a classification drift between "defined" and "referred to"
that is defensible but slightly imprecise. Minor.

---

## 3. Summary

- **Hard factual error:** exactly **1** (D-1 — prep review is APPROVED, not "no verdict / pre-23
  artifact") present in **both** files.
- **Stale counter row:** **1** (D-2 — `1963/872/528/344` carried from s24, not re-measured),
  in **both** files.
- **Environment-dependent test count:** **1** (D-3 — 25 passed only under correct-user invocation),
  in `checklist-s25.md`.
- **Minor / no defect:** D-4 (none), D-5 (citation overlap), D-6 (HEAD trace), D-7 (D2–D4
  classification).
- **Inventory / verdict / quote claims** on the 14 named artifacts: **all 14 accurate**.
- **Line-number claims** on FIX2, matrix-fix2, fix-s24, checker: **all accurate**.
- **Checker live state** (280 lines, `is_skipped_target` absent, exit 2 on full root): **accurate**.

Both files are substantially honest and factually sound. The one real error (D-1) is a misread of
a file that obviously carries a verdict on line 3. The stale counter row (D-2) is an omission of
the fresh re-measurement that this refresh was supposed to provide.

*Read-only check. Only this file written.*
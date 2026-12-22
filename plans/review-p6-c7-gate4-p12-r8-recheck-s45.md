# Review: P12 fresh R8-style re-check — s45

## Verdict: CHANGES_REQUESTED

The row census, missing-tree findings, R8 dispositions, and **NOT CONFIRMED** conclusion
are reproduced. Three next-action statements need correction; the core verdict stands.

Review UTC: 2026-12-21T06:23:49Z–06:26:41Z; HEAD `27f04b542db2f4f19d0581036f00d34c14fad7a8`.
Only this repo file was written; checker: `/home/node/tmp/opencode/p12-review-check.py`.

## Required changes

### RC1 — Do not call both backing trees gitignored (report lines 50–53)

The report says “These are gitignored” after naming both trees. Independent results:

```text
git check-ignore -v .cao-tasks/20261205-phase0-resume
-> .gitignore:174:.cao-tasks/ ... ; rc 0
git check-ignore -v docs/history/artifacts-2026-12-11
-> no output ; rc 1 (NOT ignored)
```

Correct the wording to distinguish them. The archive directory is also absent,
has zero entries in `git ls-tree -r HEAD`, and produced no `git log --all` path
history; a capture-based recovery may still be appropriate, but not because that
directory is gitignored.

### RC2 — Remove the stale 691/697 expectation (report line 54)

The proposed next step says to re-run “this checker” and expect `~691/697 OK`.
The current index and checker have **702 rows**, not 697. Replace this with a
re-check of all 702 current rows and investigation of every missing/mismatched
row after restoration; the historical 691/697 R8 result is not a valid expected
pass count for the repaired index.

### RC3 — Replace the undefined “P2-P4” reference (report line 58)

`All of P2-P4 require...` is the only such phrase under `plans/` and does not
identify this task's inputs (P7/P8/P11/P12) or its three numbered next actions. Use “all of the above P12 re-check steps” (or equivalent). Keep the statement
that P12 itself was not modified.

## Independently verified evidence

Independent checker run: 06:26:07Z, **rc 0**, with these exact results:

```text
sections: 2=9, 3=27, 4=21, 5=322, 6=159, 7=138, 8=14, 9=12
total=702; file rows=690; directory rows=12
delta vs R8: section 2 +5; every other section +0
duplicate (section,path) keys={}; unclassified table rows=[]
existing=0; missing=702; existing files=0/690; existing dirs=0/12
section-2 archived rows=9, unique names=9; archived files present=0/9
INDEX.md exists=False
```

Thus the counts are correct: R8 had section 2=4/697 total; the +5/702 delta is
fully explained by section 2 now listing all nine roots.
No duplicate or dropped current row was found. The parser followed P12 line 23
and R8 lines 13–16: section 2 is repo-root-based; sections 3–9 use
`.cao-tasks/20261205-phase0-resume/`.

Both backing directories return `ls` rc 2 (absent); `docs/history/` contains only
`legacy-plans/`. Therefore no current path or byte size can be confirmed. The
three R8 broken-path defects are textually repaired as bare task-relative rows
(current lines 200, 236, 504), all nine archive rows exist at lines 46–54, and
line 34 now says repo root 0. The three formerly mismatched sizes contain R8's
later observed values, but fresh size verification remains impossible. The
report appropriately does not claim a fresh on-disk resolution.

P12 line 5 is stale as reported: actual short HEAD is `27f04b5`, `v0.2.0` exists,
and it is the only tag. The developer explicitly left origin `6f7ba48` as an
unfetched historical claim rather than asserting it as current; no false current-
origin claim was found. Local `origin/phase6-archive` is `48c3ee3`, one behind HEAD.

The report is 58 lines/4351 bytes, mtime 06:22:03.400417573Z. Its scratch checker
was rerun read-only at 06:25:55Z and returned rc 0. `git status --short` shows
only its new report plus pre-existing/unrelated entries; `status.md` was already
modified. P12 is byte-identical to HEAD (`git diff --exit-code HEAD -- ...` rc 0).
`git diff --check HEAD` returned **rc 0** before and after this review.

## r2 addendum — Verdict: APPROVED

The r1 CHANGES_REQUESTED verdict and evidence above remain as history. RC1–RC3
are accurately resolved; no further change is required in this task scope.

Re-review UTC: 2026-12-21T06:32:12Z–06:32:24Z; HEAD remained `27f04b5`.
The revised report is 61 lines/4682 bytes, mtime 06:29:01.488437509Z.

- Mechanical reconstruction of the r1 report restored exactly **58 lines/4351
  bytes**. Current lines 1–49 and the stale-size action are unchanged; only the
  requested recovery/next-action block differs. Thus all counts, R8
  dispositions, stale-header facts, and NOT CONFIRMED verdict were retained.
- **RC1:** `.cao-tasks/...` check-ignore returned rc 0 at `.gitignore:174`;
  `docs/history/artifacts-2026-12-11` returned rc 1. Its HEAD ls-tree and
  `git log --all` path-history counts are both 0. Lines 50–54 now state these
  facts accurately and no longer call both trees gitignored.
- **RC2:** lines 55–57 now require re-checking all **702 current rows** and
  investigating each missing/mismatch. `expect ~691/697` is absent; line 35
  retains 691/697 solely as the historical R8 result.
- **RC3:** `P2-P4` is absent. Lines 60–61 correctly say “all of the above P12
  re-check steps” and retain that P12 itself was not modified.
- Independent checker rerun at 06:32:24Z returned **rc 0**: section counts
  9/27/21/322/159/138/14/12, 690 files + 12 directories = 702, no duplicate
  section/path keys, 0/702 existing, and 0/9 archived roots present.
- `git diff --exit-code HEAD -- plans/evidence-index.md` returned rc 0;
  `git diff --check HEAD` returned **rc 0**. Status contains only the disclosed
  report, this review, and the same pre-existing/unrelated entries as r1. No
  commit, push, U-item, or other repository edit was performed.

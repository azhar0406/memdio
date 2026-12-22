# Review — P7-5 untracked scratch census (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Work reviewed:** `plans/work-p7-scratch-inventory-s40.md`  
**Authority:** APPROVED Phase 7 plan, chunk P7-5

Read-only review except for this file. The retained 20:33:24Z porcelain dump and the 34 census rows match exactly in
raw order, with no missing, extra, or duplicate path. No snapshot path has been deleted, and all active owner files
are excluded from deletion candidacy. Approval is withheld for two report corrections: one proposed-deletion row is
actually a cited, approved KEEP LIVE artifact, and the 20:37Z post-capture addendum omits an already-existing r2
review and undercounts the then-current `??` entries.

## 1. Exact artifact and original census equality PASS

At **20:38:12Z**, with the same report hash reconfirmed at **20:39:26Z**:

```text
SHA-256 8dd2603834a2d5347a4e6b7d8b25717bd9833ef71634ab50538b36c1841016b1
plans/work-p7-scratch-inventory-s40.md: 86 lines, 7573 bytes
birth=2026-12-20 20:34:05Z; mtime=2026-12-20 20:37:52Z
Git status: ?? plans/work-p7-scratch-inventory-s40.md
```

The retained external dump is present at `/home/node/tmp/opencode/p75-porcelain-s40.txt`:

```text
mtime=2026-12-20T20:33:24.846734Z
SHA-256 c098f9b94e2d8e1292e0068327f3c5768f5fd6afa7551962f8e41a64e1139ab2
41 lines = 34 ?? + 7 tracked M; no other status kinds
```

An independent parser compared each raw `??` path with table rows #1–#34. Results:

```text
table_rows=34; indices_exact=true; duplicate_paths=0
raw_table_exact_order=true
missing_from_table=[]; extra_in_table=[]
class_counts={proposed-deletion:13, retain-for-review:8,
              concurrently-owned:13, out-of-scope:0}
rollup_index_sets_exact=true
proposed_subset_nonowned=true
```

Thus the report's **same-minute count-equality assertion holds exactly**. The seven tracked modifications are the
same seven paths listed in the report and are correctly outside an untracked-only census. The four-class schema and
`proposed-deletion ⊆ ?? minus concurrently-owned` set algebra are implemented correctly.

All 34 snapshot paths still exist. A correct independent `git status --porcelain` shows none of the original 34 has
left the untracked set, and a tracked-deletion search returns no matches (expected no-match rc 1). No deletion was
executed.

## 2. Required change 1 — reclassify `plans/s33-worker-test.txt`

Row #18 calls this file “single-line worker echo test … no evidentiary value” and puts it in proposed-deletion.
That factual basis is contradicted by retained repository evidence:

- `plans/c3-archive-manifest.json` records the path as **KEEP LIVE**, approval status
  **HOLD — PENDING USER SIGN-OFF**, with **3 inbound references** from `status.md` and rationale “Cited … in live
  docs: status.md.”
- `status.md:3908` records creation of the diagnostic marker.
- `status.md:3909` cites it in the worker-dispatch diagnosis.
- `status.md:3910` records independent reviewer approval that it contains exactly one line `OK`.

It therefore has retained diagnostic/approval provenance and is not self-evident no-value scratch. Under the report's
own rules it belongs in **retain-for-review**, pending owner/user disposition. No deletion occurred, so this is a
census-classification correction, not remediation of destructive action.

**Required correction:** move #18 to retain-for-review and preserve its cited/approved history in the basis. Update
all dependent totals and text consistently:

- proposed-deletion: **12**;
- retain-for-review: **9**;
- concurrently-owned: **13**;
- out-of-scope: **0**;
- total remains **34 = 34**;
- §3 becomes 12 of 21 non-owned entries proposed for deletion, with the other 9 retained for review.

The other 12 proposed paths have no records in that archive manifest; this review found no equivalent KEEP LIVE
contradiction for them. Every actual removal remains U9-blocked regardless of classification.

## 3. Required change 2 — correct the 20:37Z post-capture addendum

The addendum says a 20:37Z re-count found **36 `??`**, consisting of the original 34, the census, and only
`plans/review-p7-doc-drift-s40-r2.md`. Filesystem birth evidence proves another review already existed:

```text
plans/review-p7-doc-drift-s40-r2.md
  birth=2026-12-20 20:34:21.378736149 +0000
plans/review-p7-needs-user-s40-r2.md
  birth=2026-12-20 20:35:38.726739837 +0000
plans/work-p7-scratch-inventory-s40.md
  birth=2026-12-20 20:34:05.803735406 +0000
  final addendum mtime=20:37:52Z
```

Consequently a re-count after 20:35:38Z had **37**, not 36: original 34 + census + two r2 reviews. The omitted
P7-3 r2 review is also concurrently owned and not a deletion candidate.

The current independent status at 20:39Z likewise has **37 `??` + 7 ` M`**, with exactly those three post-snapshot
arrivals and no original path missing. (This review file is created afterward and is not charged to the developer's
20:37 count.)

**Required correction:** amend the addendum to include both review artifacts and the correct count for its stated
capture time, or take a fresh timestamped re-count and list every arrival then present. Keep the original 20:33:24Z
34/34 census unchanged as the historical snapshot; do not backdate later arrivals into it.

## 4. Active-owner boundary and no-action guarantees PASS

`NEEDS_USER.md`, `scripts/doc_drift_sweep.py`, the P7-1 fix5 plan, Phase 7 plan, P7-2 report, and all listed review
files are concurrently owned, not proposed for deletion. The P7-2 script handoff is correctly described as
independent tooling rather than C7 execution. The fix5 r2 review is likewise treated as a separate reviewer artifact,
not silently disposed of by the census.

The eight originally retained evidence files are sensibly held for owner review, including the cautious treatment of
`verdict-tally-s26.txt`. Proposed scratch paths remain proposals only. The report repeatedly and accurately states
that **no delete is authorized or executed**, and no commit/push/tag/release/remote action is claimed or implied.

The only file created/edited by the P7-5 stream is its declared new report. Concurrent P7-2/P7-3 reviews are not P7-5
edits. Current tracked modifications are byte-for-byte the same seven paths as in the snapshot; there are no tracked
deletions.

## 5. Gates and independent evidence ledger

Fresh checks at **20:39:26Z**:

```text
python3 scripts/check_relative_links.py --root . --strict
Scanned 7636 Markdown files, 556 relative link(s).
OK=556  WARN=0  FAIL=0
strict_gate_exit=0

git diff --check
diff_check_exit=0
```

HEAD remains `8b052b28375a1addfd6e1c9c9285cd720d6ca7d4`. `git diff --check` also returned rc 0 at 20:38:12Z.

| Probe | UTC | rc | Result |
|---|---|---:|---|
| report SHA/stat | 20:38:12Z, 20:39:26Z | 0 | stable `8dd26038…`, 86 lines |
| raw dump versus 34 rows | 20:38Z | 0 | exact paths/order; 34=34; no duplicates |
| class/count/set algebra | 20:38Z | 0 | arithmetic matches report; semantic defect isolated to #18 |
| all snapshot paths exist | 20:38Z | 0 | no path deleted |
| correct current porcelain status | 20:38Z | 0 | 37 ?? + 7 M; three post-snapshot arrivals |
| s33 archive/status evidence | 20:38–20:39Z | 0 | KEEP LIVE/HOLD, 3 refs, approved marker |
| addendum birth-time comparison | 20:39Z | 0 | second r2 review predates addendum; count incomplete |
| strict link gate | 20:39:26Z | 0 | OK=556 WARN=0 FAIL=0 |
| `git diff --check` | 20:38:12Z, 20:39:26Z | 0 | clean |

A `memdio search` attempt at review start returned `database is locked`; the review continued with direct retained
repository/filesystem evidence, and no memory result was relied upon. A pre-report `memdio encode` attempt also
returned `database is locked`; this review file is the durable verdict record.

## Final decision

**CHANGES_REQUESTED.** Preserve the exact original 34-row snapshot and all no-delete/owner-boundary behavior. Move
`plans/s33-worker-test.txt` to retain-for-review and update the rollup to 12/9/13/0, then correct the 20:37Z addendum
for the already-present P7-3 r2 review and its true count. Strict links, diff-check, census equality, path retention,
and prohibition on user-only actions all pass. No deletion or other U9 action is needed to make these documentation
corrections.

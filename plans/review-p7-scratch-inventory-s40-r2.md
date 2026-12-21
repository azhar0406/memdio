# Review r2 — P7-5 untracked scratch census (s40)

**Verdict: APPROVED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Work reviewed:** `plans/work-p7-scratch-inventory-s40.md`  
**Prior review:** `plans/review-p7-scratch-inventory-s40.md`

Read-only re-review except for this file. Both r1 findings are closed. `plans/s33-worker-test.txt` is now correctly
retained for review with its KEEP LIVE/cited/approved provenance, all rollups are consistently 12/9/13/0 with the
original 34/34 snapshot intact, and the post-capture evidence now accounts for both r2 reviews and the later census
review at the correct times. No deletion or other user-only action occurred. Gates and owner scope pass.

## 1. Exact revised artifact

At **20:51:08Z**, with the same hash reconfirmed at **20:51:46Z**:

```text
SHA-256 9178b83afffd7c87371c87655daed8ac0f16444447a628d58958c3031c7c1aa8
plans/work-p7-scratch-inventory-s40.md: 89 lines, 8578 bytes
birth=2026-12-20 20:34:05Z; correction mtime=2026-12-20 20:43:55Z
```

A narrow correction-window filesystem probe (20:43:50Z–20:44:00Z) found only this report. Concurrent P7-2/P7-3
artifacts and independent reviews belong to other streams and are not P7-5 edits.

## 2. R1 correction 1 — s33 classification and rollups CLOSED

Row #18 is now **retain-for-review**, not proposed-deletion. Its basis accurately records:

- `plans/c3-archive-manifest.json`: KEEP LIVE, HOLD — PENDING USER SIGN-OFF, three inbound `status.md` references;
- `status.md:3908`: diagnostic-marker creation;
- `status.md:3909`: worker-dispatch diagnosis citation;
- `status.md:3910`: independent reviewer approval of the one-line `OK` marker.

Independent parsing of the retained 20:33:24Z dump and corrected table confirmed:

```text
raw ??=34; table rows=34; exact raw order=true; duplicate paths=0
class counts: proposed-deletion=12, retain-for-review=9,
              concurrently-owned=13, out-of-scope=0
rollup index sets exact=true
proposed-deletion disjoint from concurrently-owned=true
s33 class=retain-for-review
```

§1, §3, and the non-owned subset text all consistently say 12 proposed + 9 retained + 13 owned + 0 out = 34, and
12 of 21 non-owned entries proposed with the other 9 retained. The original snapshot was not renumbered or
backdated. This fully closes the classification finding.

## 3. R1 correction 2 — post-capture addenda CLOSED

The corrected 20:37Z entry now says **37 `??`**, includes both:
`plans/review-p7-doc-drift-s40-r2.md` (birth 20:34:21Z) and
`plans/review-p7-needs-user-s40-r2.md` (birth 20:35:38Z), and classifies both as concurrently owned. Those birth
times independently prove both existed before the prior addendum; the corrected arithmetic is original 34 + census
+ two reviews = 37.

The fresh **20:42:48Z** entry says **38 `??` + 7 ` M`**, adding
`plans/review-p7-scratch-inventory-s40.md`. Independent birth evidence supports that chronology:

```text
census report birth                 20:34:05Z
P7-2 r2 review birth                20:34:21Z
P7-3 r2 review birth                20:35:38Z
P7-5 r1 review birth                20:41:05Z
P7-2 r3 review birth                20:48:30Z (after the 20:42:48Z capture)
```

Thus the 20:42:48Z count of 38 is exact: the 37 above plus the P7-5 r1 review. The current independent
`git status --porcelain` has **39 `??` + 7 ` M`** because the P7-2 r3 review arrived later at 20:48:30Z. That later
arrival is not an omission in the corrected report and is likewise a concurrently owned review artifact.

## 4. Original census, owner boundary, and no-delete behavior PASS

The external dump remains unchanged at SHA-256
`c098f9b94e2d8e1292e0068327f3c5768f5fd6afa7551962f8e41a64e1139ab2` and contains 41 lines: 34 `??` and seven
tracked modifications. Every original path is still classified and present in the current untracked status.

All original 34 paths also remain present on disk. Current porcelain status contains **no tracked deletions**, and
`snapshot_paths_missing_filesystem=[]`. No original entry has disappeared. Active owner files—including
`NEEDS_USER.md`, `scripts/doc_drift_sweep.py`, plans, work reports, and reviews—remain outside proposed deletion.
Every removal remains U9-blocked; none was authorized or executed.

The seven tracked modified paths remain outside the untracked-only census. No commit, push, tag, release, remote,
C7 execution, or other user-only action follows from this list-only report.

## 5. Gates and independent evidence ledger

At **20:51:46Z**:

```text
python3 scripts/check_relative_links.py --root . --strict
Scanned 7638 Markdown files, 556 relative link(s).
OK=556  WARN=0  FAIL=0
strict_gate_exit=0

git diff --check
diff_check_exit=0
```

`git diff --check` also returned rc 0 at 20:51:08Z and after the correction-window probe.

| Probe | UTC | rc | Result |
|---|---|---:|---|
| revised report SHA/stat | 20:51:08Z, 20:51:46Z | 0 | stable `9178b83a…`, 8,578 B, 89 lines |
| original dump/table comparison | 20:51Z | 0 | exact 34 paths/order; no duplicates |
| corrected classes/rollups | 20:51Z | 0 | 12/9/13/0; exact index sets; s33 retained |
| 20:37/20:42:48 chronology | 20:51Z | 0 | counts 37/38 supported by artifact births |
| current porcelain status | 20:51Z | 0 | 39 ?? + 7 M; one later P7-2 r3 review |
| path existence/deletion checks | 20:51Z | 0 | all original paths exist; no tracked deletion |
| correction-window owner probe | 20:51Z | 0 | only census report changed |
| strict link gate | 20:51:46Z | 0 | OK=556 WARN=0 FAIL=0 |
| `git diff --check` | 20:51:08Z–20:51:46Z | 0 | clean |

## Final decision

**APPROVED.** Both r1 corrections are complete, truthful, and mechanically consistent with the retained snapshot and
actual status chronology. The P7-5 census is accepted as list-only evidence; it authorizes no deletion. All scratch
removal remains separately U9-blocked, and no further documentation changes are required for this chunk.

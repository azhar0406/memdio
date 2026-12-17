# P5/P6 s24 approved-review ledger, FIX 2 (session 24)

**Task:** revise `plans/work-p5-s24-approved-ledger-fix-s24.md` to satisfy the three required changes
of `plans/review-p5-s24-approved-ledger-fix-s24.md` (**CHANGES_REQUESTED**, 09:47:46Z):
RC1 reconciled census, RC2 complete content-verified approval mapping, RC3 successor/supersession
semantics.
**Mode:** READ-ONLY. No review, artifact, source, evidence or Git object was modified; no `git add`,
`commit`, `push`, `tag`, `checkout`, `restore` or fetch; no test, build, benchmark or sweep was run;
no network call. This file is the only write.
**Capture:** 2026-12-17T09:50–09:54Z, branch `phase5-parity`, HEAD `6a8e587` at 09:53:24Z (HEAD moves
under concurrent sessions; every figure below is recomputed from `plans/` mtimes and file content, not
from HEAD).
**Supersedes:** §1 (census numbers), §2 (mapping claims) and §3 (successor table) of the fix. The
audited ledger's method, the "mtime is not authorship" caveat, the directory cross-checks and the
"what this task did not do" section stand and are carried forward in §4.

**Verdict of this fix on the three review requirements:** RC1 — the census is recomputed by a
runnable UTC filter, the 155 is withdrawn as unreproducible, and the reconstruction is labelled as
such; RC2 — all 56 approvals in the refreshed census are mapped to an artifact with per-row evidence
basis and 8 flagged rows; RC3 — C6 fix2's supersession is recorded as artifact replacement (not as
review invalidation), the review-verdict conflict is left **unresolved**, and C1 fix2 is labelled
**UNKNOWN** rather than "unreviewed".

---

## 1. RC1 — reconciled, reproducible census

### 1.1 The three defects in the fix, stated exactly

1. **Self-contradictory total.** Fix L45 states `Total now (09:35Z, still moving) … **155**
   (APPROVED 56, CHANGES 97, BLOCKED 1 …)`. Its own components sum to **154**, not 155.
2. **Wrong delta.** Fix L111 states "Eighteen further approvals landed after 08:57:39Z". The approved
   counts are 40 (≤08:57:39Z) and 56 (≤09:35:19Z), so the delta is **16**, not 18.
3. **The "source of truth" command does not produce the claimed census.** The fix's command
   (L16–27) globs every `plans/review-*s24.md` with **no cutoff**, prints `HH:MM:SS`, filename and
   verdict, and therefore prints the *current* tree: it cannot reproduce the 09:35:19Z figure, its
   distribution, or any date. It also carries no mapping.

### 1.2 Recomputation (current-mtime reconstruction)

Recomputed in this task; counts are files with `st_mtime` ≤ the stated UTC cutoff:

| Cutoff (UTC) | Files | APPROVED | CHANGES_REQUESTED | BLOCKED | No verdict | Sum check |
|---|---:|---:|---:|---:|---:|---|
| **08:57:39Z** (original ledger cutoff) | **113** | **40** | 72 | 1 | 0 | 40+72+1 = 113 ✔ |
| **09:35:19Z** (fix's refreshed cutoff) | **154** | **56** | 97 | 1 | 0 | 56+97+1 = 154 ✔ |
| 09:53:08Z (as-of-now reference only) | 168 | 60 | 107 | 1 | 0 | 60+107+1 = 168 ✔ |

- The reviewer's independent figures (154 / 56 / 97 / 1 for 09:35:19Z; 113 / 40 / 72 / 1 for the
  earlier cutoff) **reproduce exactly**.
- Deltas: cut1→cut2 = **+41 files, +16 APPROVED, +25 CHANGES, +0 BLOCKED** (16+25 = 41 ✔).
  cut2→now = **+14 files, +4 APPROVED, +10 CHANGES** (4+10 = 14 ✔).
- The 40th historical approval is `review-p6-readiness-gate-table-s24.md`
  (mtime **08:56:58Z**, APPROVED; artifact `work-p6-readiness-gate-table-s24.md`, 08:26:44Z).

### 1.3 Why 154 replaces 155

There is **no saved capture** of a 09:35:19Z tree anywhere in the repository, so no immutable record
can be produced retroactively. Given the same mtimes, the filter below is deterministic and yields
154; the fix's 155 is therefore **unreproducible and withdrawn**. One file cannot be identified as
the "extra" one because the fix saved neither its list nor a capture: a double count, a boundary
file, or a file later rewritten all produce the same single-digit error and cannot be distinguished.
The 16-vs-18 delta is corrected for the same reason (it is pure subtraction of the two approved
counts; no ambiguity).

### 1.4 The runnable filter and counter (replaces fix L16–27)

```bash
cd /home/node/work/memdio
CUT="2026-12-17T09:35:19Z"          # or 2026-12-17T08:57:39Z; omit for the live tree
python3 - "$CUT" <<'PY'
import sys, pathlib, re, datetime
cut = datetime.datetime.strptime(sys.argv[1], '%Y-%m-%dT%H:%M:%SZ') \
        .replace(tzinfo=datetime.timezone.utc).timestamp()
pat = re.compile(r'Verdict\s*:?\s*\**\s*([A-Z][A-Z _-]{3,40})')
c = {'APPROVED': 0, 'CHANGES_REQUESTED': 0, 'BLOCKED': 0, 'NO VERDICT': 0}
n = 0
for p in pathlib.Path('plans').glob('review-*s24.md'):
    if p.stat().st_mtime > cut:                  # UTC epoch comparison
        continue
    n += 1
    m = pat.search(p.read_text(errors='ignore'))
    v = (m.group(1).strip().upper().replace('_', ' ') if m else '')
    if   v.startswith('APPROVED'): c['APPROVED'] += 1
    elif v.startswith('CHANGES'):  c['CHANGES_REQUESTED'] += 1
    elif v.startswith('BLOCK'):    c['BLOCKED'] += 1
    else:                          c['NO VERDICT'] += 1
ts = datetime.datetime.utcfromtimestamp(cut).strftime('%Y-%m-%dT%H:%M:%SZ')
print(ts, 'files=%d' % n, c, 'sum_ok=%s' % (n == sum(c.values())))
PY
```

Observed output of this exact script (this task, 2026-12-17T09:53Z):

```
2026-12-17T08:57:39Z files=113 {'APPROVED': 40, 'CHANGES_REQUESTED': 72, 'BLOCKED': 1, 'NO VERDICT': 0} sum_ok=True
2026-12-17T09:35:19Z files=154 {'APPROVED': 56, 'CHANGES_REQUESTED': 97, 'BLOCKED': 1, 'NO VERDICT': 0} sum_ok=True
```

(With `CUT` omitted the same loop prints the live tree; at 09:53:08Z that was 168 / 60 / 107 / 1.)

### 1.5 What the number is and is not

- It **is** a *current-mtime reconstruction* of a historical cutoff: reproducible while the mtimes
  hold, and labelled with the recomputation time.
- It is **not** a captured immutable snapshot: a file edited after the cutoff leaves the subset, and
  a file whose mtime is restored (copy/`touch`) enters it. Only a saved list (or a committed capture)
  would settle the historical question; none exists, and this task did not create one because it may
  write only this report.
- **Concurrent edits observed during this task:** the live count moved from 164 (09:52:49Z) to 168
  (09:53:08Z) — four new review files in 19 s. The 09:35:19Z reconstruction was unaffected (all four
  are later than the cutoff), which is the property the filter is designed to have.
- All verdicts parsed; **0 unparsable** files in every subset, so no row of the distribution is
  silently bucketed as "other".

---

## 2. RC2 — complete content-verified approval mapping (40 historical + 16 refreshed = 56)

### 2.1 Rules used, and how to read the basis column

Ranked mapping, applied to each of the 56 approvals in the 09:35:19Z subset:

1. an explicit `**Reviewed:** \`plans/…\`` line in the review header → *header `Reviewed:` line*;
2. the artifact basename cited in the review body **and** matching the review's filename →
   *filename + body citation*;
3. the artifact's own header naming the review it answers (e.g. "**Task:** revise … against
   `plans/review-…`") → *artifact header names …*;
4. the review's content describing the artifact (fix/recheck/revision of X) plus at least one
   consistent filename → *filename + content* or *title + content*;
5. the review's content describes the artifact but names **no path** → *content description*;
6. only the filename convention connects review and artifact → *FILENAME ONLY — flagged*; this is
   **not** content verification and is printed as a flag, not as a fact;
7. the artifact is a predecessor in a clearly named fix chain → *predecessor chain — flagged*.

`Cut` = **H** if the review is inside the original 08:57:39Z ledger (the 40 historical approvals),
**new** if it is one of the 16 approvals added by 09:35:19Z. "Artifact mtime" is the reviewed file's
own mtime (UTC) and is always earlier than the review's — checked: **0 rows** have an artifact newer
than its review.

### 2.2 The mapping

| # | Review (mtime UTC) | Reviewed artifact | Artifact mtime | Cut | Mapping basis |
|---|---|---|---|---|---|
| 1 | `review-p5-c14-command-check-s24.md` 06:47:05 | `plans/work-p5-c14-command-check-s23.md` | 04:21:37 | H | content names the durable reproduction file |
| 2 | `review-p5-c4-evidence-s24.md` 06:51:34 | `plans/work-p5-c4-evidence-s24.md` | 04:36:39 | H | filename + body citation |
| 3 | `review-p5-c5-evidence-s24.md` 06:53:07 | `phase5-results/c5-codec-determinism-s24.txt` | 06:50:58 | H | content names the evidence file |
| 4 | `review-p5-c2-snapshot-evidence-s24.md` 06:53:24 | `phase5-results/c2-byte-parity-s24.txt` | 06:51:53 | H | content names the evidence file |
| 5 | `review-p6-c1-execution-checklist-s24.md` 06:54:50 | `plans/phase6-c1-execution-checklist-s24.md` | 06:53:44 | H | content: checklist converting phase6-c1-prep-s23 |
| 6 | `review-phase6-c5-contingency-audit-fix2-s24.md` 06:59:20 | `plans/work-phase6-c5-contingency-audit-fix2-s24.md` | 06:56:28 | H | predecessor chain; no path cited |
| 7 | `review-p6-c2-q5-perf-table-fix-s24.md` 07:05:05 | `plans/phase6-c2-q5-perf-table-options-fix-s24.md` | 07:03:41 | H | sole existing "fix" variant; content (revised checklist) |
| 8 | `review-p5-c14-repro-fix2-s24.md` 07:15:24 | `plans/work-p5-c14-repro-fix2-s24.md` | 04:38:23 | H | artifact header names review-p5-c14-command-repro-s23.md |
| 9 | `review-p6-link-baseline-recheck-s24.md` 07:16:40 | `plans/work-p6-link-baseline-recheck-s24.md` | 06:54:23 | H | filename only — content cites no path |
| 10 | `review-p5-deferrals-note-s24.md` 07:42:38 | `plans/work-p5-deferrals-note-s24.md` | 06:56:05 | H | filename only — content cites no path |
| 11 | `review-p5-c10-c11-c15-verify-fix-s24.md` 07:44:44 | `plans/work-p5-c10-c11-c15-verify-fix-s24.md` | 07:15:52 | H | title + content; body cites predecessor …verify-s23 |
| 12 | `review-p5-c6-evidence-s24.md` 07:44:53 | `plans/work-p5-c6-evidence-s24.md` | 07:15:00 | H | filename + body citation |
| 13 | `review-p5-evidence-header-audit-fix-s24.md` 07:45:10 | `plans/work-p5-evidence-header-audit-fix-s24.md` | 07:13:47 | H | header `Reviewed:` |
| 14 | `review-phase6-c3-prep-fix-s24.md` 07:49:18 | `plans/phase6-c3-prep-fix-s24.md` | 04:39:31 | H | filename + body citation |
| 15 | `review-phase6-c3-live-inventory-fix-s24.md` 07:50:09 | `plans/phase6-c3-live-inventory-fix-s24.md` | 04:38:10 | H | header `Reviewed:` |
| 16 | `review-p5-c1-c2-rerun-fix2-s24.md` 07:50:56 | `plans/work-p5-c1-c2-rerun-fix2-s24.md` | 07:49:03 | H | content closes review-p5-c1-c2-rerun-fix |
| 17 | `review-phase6-c2-vote-prep-fix-s24.md` 07:51:47 | `plans/phase6-c2-vote-prep-fix-s24.md` | 06:49:13 | H | filename only — content cites no path |
| 18 | `review-p5-c8-ready-check-fix4-s24.md` 07:52:30 | `plans/work-p5-c8-ready-check-fix4-s24.md` | 07:50:16 | H | filename + body citation |
| 19 | `review-p5-tool-versions-audit-fix-s24.md` 07:56:35 | `plans/work-p5-tool-versions-audit-fix-s24.md` | 07:53:07 | H | content: revises the audit |
| 20 | `review-phase6-c6-test-matrix-fix-s24.md` 07:59:22 | `plans/work-phase6-c6-test-matrix-fix-s24.md` | 07:48:18 | H | filename + body citation |
| 21 | `review-p6-c3-recount-fix-s24.md` 08:01:37 | `plans/work-p6-c3-recount-fix-s24.md` | 07:47:19 | H | filename only — content cites no path |
| 22 | `review-phase6-execution-sequence-fix2-s24.md` 08:01:42 | `plans/work-phase6-execution-sequence-fix2-s24.md` | 07:58:02 | H | filename + body citation |
| 23 | `review-p5-c3-final-evidence-s24.md` 08:06:01 | `plans/work-p5-c3-final-evidence-s24.md` | 07:58:35 | H | filename + content |
| 24 | `review-p6-c2-q2-memdio-issues-recheck-s24.md` 08:14:30 | `plans/work-p6-c2-q2-memdio-issues-recheck-s24.md` | 08:08:54 | H | content: the recheck report |
| 25 | `review-phase6-c7-deferred-plan-fix-s24.md` 08:18:27 | `plans/phase6-c7-deferred-plan-fix-s24.md` | 08:04:37 | H | header `Reviewed:` |
| 26 | `review-p5-c11-evidence-inventory-s24.md` 08:20:52 | `plans/work-p5-c11-test-evidence-s24.md` | 07:59:58 | H | content: reviews the test-evidence report |
| 27 | `review-p5-c1-snapshot-evidence-fix-s24.md` 08:22:05 | `plans/work-p5-c1-snapshot-evidence-fix-s24.md` | 07:54:42 | H | content: fix of …-snapshot-evidence; cites both variants |
| 28 | `review-p6-c4-d5-line-recheck-fix2-s24.md` 08:22:35 | `plans/work-p6-c4-d5-line-recheck-fix2-s24.md` | 08:19:13 | H | content: "Fix2 answers both required changes" |
| 29 | `review-phase6-c5-execution-checklist-fix3-s24.md` 08:24:12 | `plans/phase6-c5-execution-checklist-fix3-s24.md` | 07:59:51 | H | header `Reviewed:` |
| 30 | `review-p5-c14-repro-recheck-fix-s24.md` 08:28:43 | `plans/work-p5-c14-repro-recheck-fix-s24.md` | 08:21:35 | H | header `Reviewed:` |
| 31 | `review-phase6-c4-execution-checklist-fix-s24.md` 08:30:46 | `plans/phase6-c4-execution-checklist-fix-s24.md` | 08:25:31 | H | content: "fix 2"; artifact supersedes checklist-s24 |
| 32 | `review-p6-c2-q2-link-check-audit-s24.md` 08:38:40 | `plans/work-p6-c2-q2-link-check-audit-s24.md` | 08:24:57 | H | content: audit of phase6-c2-q2 options fix2 |
| 33 | `review-p5-advisory-recheck-s24.md` 08:39:29 | `plans/work-p5-advisory-recheck-s24.md` | 08:06:10 | H | header `Reviewed:` |
| 34 | `review-p5-final-freeze-report-fix-s24.md` 08:42:28 | `plans/work-p5-final-freeze-fix-s24.md` | 08:10:14 | H | content: revises work-p5-final-freeze-s24 |
| 35 | `review-p5-c13-evidence-presence-audit-s24.md` 08:45:14 | `plans/work-p5-c13-final-presence-audit-s24.md` | 08:12:41 | H | content match; artifact filename differs from review title |
| 36 | `review-p6-c2-q2-final-note-s24.md` 08:47:50 | `plans/work-p6-c2-q2-final-note-s24.md` | 08:17:29 | H | filename only — content cites no path |
| 37 | `review-p5-index-audit-fix2-s24.md` 08:50:32 | `plans/work-p5-index-audit-fix2-s24.md` | 08:16:25 | H | header `Reviewed:` |
| 38 | `review-phase6-c2-q2-memdio-issues-options-fix3-s24.md` 08:54:40 | `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` | 08:23:36 | H | header `Reviewed:` |
| 39 | `review-p5-ci-capture-filenames-s24.md` 08:56:21 | `plans/work-p5-ci-capture-filenames-s24.md` | 08:26:13 | H | filename only — content cites no path |
| 40 | `review-p6-readiness-gate-table-s24.md` 08:56:58 | `plans/work-p6-readiness-gate-table-s24.md` | 08:26:44 | H | header `Reviewed:` |
| 41 | `review-p6-c2-disposition-final-table-fix-s24.md` 08:59:55 | `plans/work-p6-c2-disposition-final-table-fix-s24.md` | 08:45:26 | new | header `Reviewed:` |
| 42 | `review-phase6-c6-test-matrix-fix2-s24.md` 08:59:55 | `plans/work-phase6-c6-test-matrix-fix2-s24.md` | 08:24:23 | new | filename + content |
| 43 | `review-p6-c4-rewrite-followup-note-s24.md` 09:02:13 | `plans/work-p6-c4-rewrite-followup-note-s24.md` | 08:28:45 | new | header `Reviewed:` |
| 44 | `review-work-p5-c3-pairing-recheck-fix-s24.md` 09:02:45 | `plans/work-p5-c3-pairing-recheck-fix-s24.md` | 08:54:55 | new | content closes review-p5-c3-pairing-recheck |
| 45 | `review-p5-c14-hash-audit-s24.md` 09:04:00 | `plans/work-p5-c14-hash-audit-s24.md` | 08:31:19 | new | header `Reviewed:` |
| 46 | `review-p5-c16-truncation-audit-s24.md` 09:05:46 | `plans/work-p5-c16-truncation-audit-s24.md` | 08:32:52 | new | header `Reviewed:` |
| 47 | `review-p6-link-baseline-live2-fix-s24.md` 09:08:02 | `plans/work-p6-link-baseline-live2-fix-s24.md` | 08:33:24 | new | header `Reviewed:` |
| 48 | `review-p6-c2-q1-final-note-s24.md` 09:09:39 | `plans/work-p6-c2-q1-final-note-s24.md` | 08:36:32 | new | filename only — content cites no path |
| 49 | `review-p6-c5-contingency-final-note-s24.md` 09:10:03 | `plans/work-p6-c5-contingency-final-note-s24.md` | 08:36:41 | new | header `Reviewed:` |
| 50 | `review-p6-link-check-live3-s24.md` 09:10:57 | `plans/work-p6-link-check-live3-s24.md` | 08:37:16 | new | header `Reviewed:` |
| 51 | `review-p5-c16-completion-plan-s24.md` 09:14:00 | `plans/work-p5-c16-completion-plan-s24.md` | 08:38:33 | new | filename + content |
| 52 | `review-p5-c12-evidence-header-check-fix2-s24.md` 09:16:20 | `plans/work-p5-c12-evidence-header-check-fix2-s24.md` | 08:41:41 | new | content: the "259-line report" |
| 53 | `review-p5-evidence-file-audit-fix2-s24.md` 09:18:46 | `plans/work-p5-evidence-file-audit-fix2-s24.md` | 08:53:37 | new | content: the 49-check document |
| 54 | `review-p6-c1-checker-path-audit-fix2-s24.md` 09:21:05 | `plans/work-p6-c1-checker-path-audit-fix2-s24.md` | 09:00:32 | new | header `Reviewed:` |
| 55 | `review-p5-c16-decision-options-s24.md` 09:28:15 | `plans/work-p5-c16-decision-options-s24.md` | 09:00:06 | new | header `Reviewed:` |
| 56 | `review-p6-c4-linkgate-analysis-s24.md` 09:33:24 | `plans/work-p6-c4-linkgate-analysis-s24.md` | 09:03:23 | new | header `Reviewed:` |

### 2.3 What the mapping shows

| Basis class | Rows |
|---|---:|
| header `Reviewed:` line | 19 |
| content description, no path cited | 17 |
| filename + body citation (two signals) | 6 |
| filename + content description | 3 |
| title + content (no path cited) | 2 |
| artifact header names the answered review | 1 |
| **FILENAME ONLY — flagged** | **7** |
| **predecessor chain — flagged** | **1** |
| **Total** | **56** (40 H + 16 new) |

- The 7 flagged (filename-only) rows are: `review-phase6-c2-vote-prep-fix-s24.md`,
  `review-p6-link-baseline-recheck-s24.md`, `review-p5-deferrals-note-s24.md`,
  `review-p6-c3-recount-fix-s24.md`, `review-p6-c2-q2-final-note-s24.md`,
  `review-p5-ci-capture-filenames-s24.md`, `review-p6-c2-q1-final-note-s24.md`. Each review's body
  discusses the subject but never prints the artifact path; the mapping is the unique existing
  same-stem artifact, whose mtime precedes the review. **They are not content-confirmed and are
  labelled as such** rather than being presented as verified.
- The 1 flagged chain row is `review-phase6-c5-contingency-audit-fix2-s24.md` →
  `plans/work-phase6-c5-contingency-audit-fix2-s24.md` (the prior review covers `…-fix`, so "fix 2"
  is the successor; the body cites no path).
- Two approvals review **evidence files, not plan documents**:
  `review-p5-c5-evidence-s24.md` → `phase5-results/c5-codec-determinism-s24.txt` and
  `review-p5-c2-snapshot-evidence-s24.md` → `phase5-results/c2-byte-parity-s24.txt`. Mapping by
  filename alone would have produced the (existing but unreviewed) `work-p5-c5-evidence-s24.md` and
  `work-p5-c2-snapshot-evidence-s24.md`; the content check prevents that error.
- Two further traps caught by the content check: `review-p6-c1-execution-checklist-s24.md` reviews
  `phase6-c1-execution-checklist-s24.md` (it cites the *prep* `phase6-c1-prep-s23.md` as input), and
  `review-p5-c14-command-check-s24.md` reviews `work-p5-c14-command-check-s23.md` (it cites the
  checklist `work-p5-rerun-checklist-s23.md` only for a §7 cross-check).
- Four approvals exist **after** the 09:35:19Z cutoff (60 at 09:53:08Z) and are deliberately outside
  this mapping; they are the "concurrent edits" the review asks to account for, and are visible only
  via the §1.4 command.
- **No approval is inferred from a filename alone without a flag, and no missing artifact exists**
  (0 `ABSENT` rows): every mapped path resolves in the worktree at 09:53Z.

---

## 3. RC3 — successor and supersession semantics

### 3.1 Five cases, kept distinct

| Case | What changes | Effect on the approval |
|---|---|---|
| **Recheck** | independent re-verification of the same bytes | approval stands; confirmation noted |
| **Rework / fix** | a new version of the same artifact, reviewed on its own | the old approval stays true for the old version; the new version needs its own review |
| **Artifact supersession** | a successor declares it *replaces* the reviewed artifact | the **operative artifact** changes; the historical review is **not** invalidated, but it no longer covers what is in force, and its approval does **not** transfer |
| **Review-of-review** | a review whose artifact is another review | mapped as such; the reviewed review keeps its own verdict text |
| **Historical snapshot** | the reviewed bytes are a point-in-time capture | approval stands; numbers are historical |

This is the correction to fix §2: it had a single "Supersession" row that merged artifact
replacement with approval invalidation, which is exactly the confusion RC3 names.

### 3.2 C6: the explicit supersession, quoted

- `plans/work-phase6-c6-test-matrix-fix2-s24.md:8` — "**Supersedes:** `plans/work-phase6-c6-test-matrix-fix-s24.md` (which superseded `plans/work-phase6-c6-test-matrix-s23.md`)."
- `plans/review-phase6-c6-test-matrix-fix-s24.md:3` — "**Verdict: APPROVED.** Dev dab7d744's
  `plans/work-phase6-c6-test-matrix-fix-s24.md` addresses all four required changes of
  `plans/review-phase6-c6-test-matrix-s24.md`…" (mtime **07:59:22Z**).
- `plans/review-phase6-c6-test-matrix-fix2-s24.md:3–4` — "**Verdict: APPROVED.** The revision
  addresses both required changes from `plans/review-phase6-c6-test-matrix-fix-s24.md`…"
  (mtime **08:59:55Z**).

Ledger consequence, stated without ambiguity: the approval of 07:59:22Z is a **valid historical
review of `work-phase6-c6-test-matrix-fix-s24.md`**; since 08:24:23Z the **operative** artifact is
`work-phase6-c6-test-matrix-fix2-s24.md`, whose own approval is 08:59:55Z. The fix artifact's
approval is therefore **superseded as coverage of the operative document**, not "stale" as a review,
and not transferable to fix2.

### 3.3 The unresolved review-verdict provenance conflict (kept unresolved)

- `work-phase6-c6-test-matrix-fix2-s24.md:4` says it revises the fix "to satisfy both required
  changes in `plans/review-phase6-c6-test-matrix-fix-s24.md` (verdict **CHANGES_REQUESTED**)".
- That review's **only** version in Git (`dfdef82`, 08:28:07Z) reads **APPROVED**, and it has one
  version only: `git log -p -- plans/review-phase6-c6-test-matrix-fix-s24.md` shows a single added
  `+**Verdict: APPROVED.**` line and no earlier verdict.
- Its mtime (07:59:22Z) **precedes** fix2's (08:24:23Z), so the APPROVED text was on disk when fix2
  was written.
- The review of fix2 (08:59:55Z) repeats the citation ("both required changes from
  `review-phase6-c6-test-matrix-fix-s24.md`"), although that file lists no required changes.

Two explanations are consistent with the bytes — fix2 was drafted against an uncommitted earlier
draft of that review, or the citation is simply wrong — and nothing in the tree or Git distinguishes
them. The ledger therefore records: *the path `review-phase6-c6-test-matrix-fix-s24.md` is cited as
CHANGES_REQUESTED by two later documents but has been APPROVED since 07:59:22Z, and no
CHANGES_REQUESTED version exists in Git* — **unresolved**, to be settled by the author of fix2, not
by this ledger. No ledger row asserts a CHANGES_REQUESTED verdict for that path.

### 3.4 C1 inventory fix2: UNKNOWN, not "unreviewed"

- A **content search** (not a filename check) over `plans/*.md` for `readme-ref-inventory-fix2`
  returns five hits: `work-p6-readiness-gate-table-s24.md:35,55`,
  `work-p6-c1-checker-path-audit-s24.md:13,22`, `work-p6-phase2-scaffold-fix-s24.md:64,172`, and the
  audited ledger's own rows. None is a review, and none approves the artifact.
- No file `plans/review-phase6-c1-readme-ref-inventory-fix2-s24.md` exists.
- The phrase "approved by report" appears in `plans/review-p5-s24-approved-ledger-s24.md:9` and,
  quoting it, `plans/work-p5-open-review-triage-fix2-s24.md:1196`. **Neither cites the report or the
  review path**, and the "prior review" they refer to is not identified.

Correct ledger status for `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` (08:08Z):
**UNKNOWN** — *no review found by content search; an "approved by report" assertion exists but is
uncited.* It is neither "unreviewed" (absence of a filename is not evidence, §1.5 of the fix) nor
approved.

### 3.5 Successor statuses, qualified as of the refresh

All statuses below are **as of 09:35:19Z** unless a later time is given, with the dated source named.

| Successor artifact | Verdict & time | Source (mtime) |
|---|---|---|
| `plans/work-phase6-c6-test-matrix-fix2-s24.md` | APPROVED 08:59:55Z | `review-phase6-c6-test-matrix-fix2-s24.md` |
| `plans/phase6-c7-deferred-plan-fix3-s24.md` | CHANGES_REQUESTED 09:17:50Z (later than the cutoff; stated for lineage only) | `review-phase6-c7-deferred-plan-fix3-s24.md` |
| `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | UNKNOWN (no review; assertion uncited) | none |
| `plans/work-p5-c14-repro-recheck-fix-s24.md` | APPROVED 08:28:43Z | `review-p5-c14-repro-recheck-fix-s24.md` |
| `plans/work-p5-c10-c11-status-recheck-fix-s24.md` | CHANGES_REQUESTED 09:06:42Z (review of the fix; after the cutoff) | `review-p5-c10-c11-status-recheck-fix-s24.md` |
| `plans/work-p5-s24-approved-ledger-fix-s24.md` (this ledger's predecessor) | CHANGES_REQUESTED 09:47:46Z | `review-p5-s24-approved-ledger-fix-s24.md` |

No status above is presented as a present-tense fact beyond its source's mtime; each is a dated
record of a review verdict, and the tree kept moving after the cutoff (§1.5).

---

## 4. Limits (carried forward, with one addition)

- mtime is not authorship time; the tree moves concurrently (observed: 164 → 168 files in 19 s);
  staleness is judged by content lineage, not recency; approved ≠ exit criterion satisfied; BLOCKED
  and CHANGES_REQUESTED reviews are out of scope except for lineage checks.
- **Addition:** a census used as a ledger must either be filtered by a stated UTC cutoff with the
  §1.4 command and labelled a reconstruction, or be a saved capture. The audited ledger had neither,
  which is what produced 155 and 18.
- Seven mappings are flagged filename-only and one predecessor-chain; they are declared, not hidden.

## 5. Change map (review requirement → where addressed)

| Requirement | Where |
|---|---|
| **RC1** reconcile the refreshed census (155 vs 154 = 56+97+1; 56−40=16 not 18); label the cutoff as reconstruction or supply a capture; runnable UTC filtering/counting; no mtime filter presented as a snapshot | §1.1 (three defects, quoted lines), §1.2 (113/40/72/1 and 154/56/97/1 recomputed, deltas +41/+16/+25 and +14/+4/+10), §1.3 (155 withdrawn, no capture exists), §1.4 (runnable script + observed output), §1.5 (reconstruction vs snapshot; concurrent drift) |
| **RC2** complete content-verified mapping of 40 historical + 56 refreshed approvals; flag ambiguous/missing mappings; account for concurrent edits | §2.1 (ranked rules), §2.2 (56-row table with artifact, artifact mtime, H/new, basis), §2.3 (basis counts, the 7 flags, the 2 evidence-file artifacts, the 4 post-cutoff approvals) |
| **RC3** successor/supersession semantics: C6 fix2 supersedes the approved fix; distinguish artifact replacement from invalidating the historical review; unresolved verdict provenance; C1 fix2 "unreviewed"/"none found" replaced; qualify statuses as of refresh with dated sources | §3.1 (five cases), §3.2 (C6 quotes and the coverage rule), §3.3 (conflict left unresolved with Git and mtime facts), §3.4 (content search → UNKNOWN), §3.5 (dated successor table) |

*Read-only; only this report was written. No review, artifact, source, evidence or Git object was
modified; no test, build, benchmark or network call was made.*

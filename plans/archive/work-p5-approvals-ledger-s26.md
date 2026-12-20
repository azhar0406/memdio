# P5/P6 s24–s25 APPROVED-review ledger (s26)

**Task:** census of APPROVED reviews (`plans/review-*s24*.md`, `plans/review-*s25*.md`) mapped to their
reviewed artifacts, with timestamps and staleness flags.
**Mode:** READ-ONLY. No review, artifact, source, decision or evidence file was edited; no `git add`,
`commit`, `push`, `tag`, `checkout`, `restore` or fetch; no test, build or benchmark was run; no network
call. This file is the only write (plus this session's memdio notes).
**Capture:** cutoff 2026-12-17T13:10:24Z (scan start; scan completed 2026-12-17T13:10:25Z, single pass, both UTC). Branch `phase5-parity`,
HEAD `e1b9066` at write time. Every figure is computed from the live tree (content + mtimes), not from history.
**Supersedes for scope:** §1–§2 of `plans/work-p5-s24-approved-ledger-fix2-s24.md` (56 approvals at the
09:35:19Z cutoff); that ledger remains the content-verification source for its 56 rows.

## 1. Method (how each number was produced)

* **Population.** every file in `plans/` matching `review-*.md` whose name contains the session marker
  `s24` or `s25`, with `st_mtime` ≤ the cutoff. Snapshot copies under
  `phase5-results/source-snapshot-final-s24/tree/` are artifacts, not live reviews, and are excluded.
* **Verdict.** first match of `Verdict[^A-Z]{0,10}\**\s*:?\s*\**\s*([A-Z][A-Z _-]{3,40})` in the file
  (the repo marker `**Verdict: …**`), case-sensitive, spaces normalised to `_`.
* **Artifact mapping**, ranked: (1) the review's header `**Reviewed:** \`path\`` line; (2) a cited existing
  path in the review body sharing ≥ max(4, len(tokens)−2) filename tokens with the review name (body
  citations also beat same-stem candidates when they score strictly higher); (3) the same-name file
  `plans/<review-minus-review-prefix>.md` / `plans/work-<same>.md` — **filename only, flagged**, per the
  fix2 ledger's own rule that filename is not content verification; (4) the content-verified mapping of
  `plans/work-p5-s24-approved-ledger-fix2-s24.md` (56 rows) seeded and cross-checked: an auto-mapping that
  differs from a fix2 row is **overridden by fix2** and the divergence is recorded. 0 rows remained unmapped.
* **Staleness.** An artifact is *current* when its `st_mtime` ≤ the review's `st_mtime` (no write to disk
  after the review; every write, including a `git checkout`, refreshes mtime). If mtime were newer, git was
  to be consulted for a real post-review content change (`git log --format=%aI`, blob comparison).
  **Commit-time alone was rejected as a staleness signal:** every pre-cutoff file was committed in two batch
  pushes (08:28:07Z, 10:30:12Z), so commit times say nothing about content change — an earlier mtime-only
  commit-staleness pass mislabelled 34/75 rows for exactly this reason. Caveats (carried from the fix2
  ledger): mtime is not authorship time, and a `touch`-restored mtime can hide an edit; the git-blob check
  above covers what it can.
* **Supersession flag.** a newer file exists on disk extending the artifact's fix chain (`<core>-fix(N+1)…`
  with a strictly higher fix level, mtime after both review and artifact) or its s25 refresh. The flag means
  the approved artifact is no longer the latest revision; it does **not** assert any verdict on the successor.

## 2. Census at cutoff 2026-12-17T13:10:24Z

| Metric | Value |
|---|---:|
| Review files matched (`review-*s2[45]*.md`, mtime ≤ cutoff) | **249** |
| — s24-suffixed | 225 |
| — s25-suffixed | 24 |
| APPROVED | **77** |
| CHANGES_REQUESTED | 171 |
| BLOCKED | 1 |
| Unparsable verdicts | 0 |
| Sum check | 77 + 171 + 1 = 249 ✔ |

* APPROVED reviews by suffix: **75 s24-suffixed, 2 s25-suffixed** — the s25 approvals arrived late
  in this session's window; earlier s25-suffixed reviews all carry
  CHANGES_REQUESTED: 22 of 24 at this cutoff.
* The tree is under concurrent authoring: the matched population grew from 230 (12:55:42Z) to 249 (2026-12-17T13:10:24Z)
  while this census was built; no review file crossed the cutoff inside the final scan window.
  The approval set grew monotonically 56 → 77 across the session's runs as later approvals were
  first included.
* All 56 approvals of the fix2 ledger (≤ 09:35:19Z) are still APPROVED on the live tree; the 21 further
  approvals all postdate that cutoff. **0 approved artifacts have an mtime later than their review**.

## 3. The ledger — 77 APPROVED s24/s25 reviews

All times UTC on 2026-12-17. "current" = artifact not written after the review. "filename only — flagged"
rows match artifact by name convention (the fix2 ledger's own label); every other row is content-verified.

| # | Review | Review mtime | Reviewed artifact | Artifact mtime | Mapping basis | Staleness |
|---|---|---|---|---|---|---|
| 1 | `review-p5-c14-command-check-s24` | 06:47:05Z | `plans/work-p5-c14-command-check-s23.md` | 04:21:37Z | fix2 + independent | current |
| 2 | `review-p5-c4-evidence-s24` | 06:51:34Z | `plans/work-p5-c4-evidence-s24.md` | 04:36:39Z | fix2 + independent | current |
| 3 | `review-p5-c5-evidence-s24` | 06:53:07Z | `phase5-results/c5-codec-determinism-s24.txt` | 06:50:58Z | fix2 (auto differed) | current |
| 4 | `review-p5-c2-snapshot-evidence-s24` | 06:53:24Z | `phase5-results/c2-byte-parity-s24.txt` | 06:51:53Z | fix2 (auto differed) | current |
| 5 | `review-p6-c1-execution-checklist-s24` | 06:54:50Z | `plans/phase6-c1-execution-checklist-s24.md` | 06:53:44Z | fix2 only | current |
| 6 | `review-phase6-c5-contingency-audit-fix2-s24` | 06:59:20Z | `plans/work-phase6-c5-contingency-audit-fix2-s24.md` | 06:56:28Z | fix2 + independent | current |
| 7 | `review-p6-c2-q5-perf-table-fix-s24` | 07:05:05Z | `plans/phase6-c2-q5-perf-table-options-fix-s24.md` | 07:03:41Z | fix2 only | current |
| 8 | `review-p5-c14-repro-fix2-s24` | 07:15:24Z | `plans/work-p5-c14-repro-fix2-s24.md` | 04:38:23Z | fix2 + independent | current |
| 9 | `review-p6-link-baseline-recheck-s24` | 07:16:40Z | `plans/work-p6-link-baseline-recheck-s24.md` | 06:54:23Z | fix2 + independent | current |
| 10 | `review-p5-deferrals-note-s24` | 07:42:38Z | `plans/work-p5-deferrals-note-s24.md` | 06:56:05Z | fix2 + independent | current |
| 11 | `review-p5-c10-c11-c15-verify-fix-s24` | 07:44:44Z | `plans/work-p5-c10-c11-c15-verify-fix-s24.md` | 07:15:52Z | fix2 + independent | current |
| 12 | `review-p5-c6-evidence-s24` | 07:44:53Z | `plans/work-p5-c6-evidence-s24.md` | 07:15:00Z | fix2 + independent | current |
| 13 | `review-p5-evidence-header-audit-fix-s24` | 07:45:10Z | `plans/work-p5-evidence-header-audit-fix-s24.md` | 07:13:47Z | fix2 + independent | current |
| 14 | `review-phase6-c3-prep-fix-s24` | 07:49:18Z | `plans/phase6-c3-prep-fix-s24.md` | 04:39:31Z | fix2 + independent | current |
| 15 | `review-phase6-c3-live-inventory-fix-s24` | 07:50:09Z | `plans/phase6-c3-live-inventory-fix-s24.md` | 04:38:10Z | fix2 + independent | current |
| 16 | `review-p5-c1-c2-rerun-fix2-s24` | 07:50:56Z | `plans/work-p5-c1-c2-rerun-fix2-s24.md` | 07:49:03Z | fix2 + independent | current |
| 17 | `review-phase6-c2-vote-prep-fix-s24` | 07:51:47Z | `plans/phase6-c2-vote-prep-fix-s24.md` | 06:49:13Z | fix2 + independent | current |
| 18 | `review-p5-c8-ready-check-fix4-s24` | 07:52:30Z | `plans/work-p5-c8-ready-check-fix4-s24.md` | 07:50:16Z | fix2 + independent | current |
| 19 | `review-p5-tool-versions-audit-fix-s24` | 07:56:35Z | `plans/work-p5-tool-versions-audit-fix-s24.md` | 07:53:07Z | fix2 + independent | current |
| 20 | `review-phase6-c6-test-matrix-fix-s24` | 07:59:22Z | `plans/work-phase6-c6-test-matrix-fix-s24.md` | 07:48:18Z | fix2 + independent | current; superseded by `plans/work-phase6-c6-test-matrix-fix2-s24.md` |
| 21 | `review-p6-c3-recount-fix-s24` | 08:01:37Z | `plans/work-p6-c3-recount-fix-s24.md` | 07:47:19Z | fix2 + independent | current |
| 22 | `review-phase6-execution-sequence-fix2-s24` | 08:01:42Z | `plans/work-phase6-execution-sequence-fix2-s24.md` | 07:58:02Z | fix2 + independent | current |
| 23 | `review-p5-c3-final-evidence-s24` | 08:06:01Z | `plans/work-p5-c3-final-evidence-s24.md` | 07:58:35Z | fix2 + independent | current |
| 24 | `review-p6-c2-q2-memdio-issues-recheck-s24` | 08:14:30Z | `plans/work-p6-c2-q2-memdio-issues-recheck-s24.md` | 08:08:54Z | fix2 + independent | current |
| 25 | `review-phase6-c7-deferred-plan-fix-s24` | 08:18:27Z | `plans/phase6-c7-deferred-plan-fix-s24.md` | 08:04:37Z | fix2 + independent | current; superseded by `plans/phase6-c7-deferred-plan-fix3-s24.md`, `plans/phase6-c7-deferred-plan-fix4-s24.md`, `plans/phase6-c7-deferred-plan-fix2-s24.md` |
| 26 | `review-p5-c11-evidence-inventory-s24` | 08:20:52Z | `plans/work-p5-c11-test-evidence-s24.md` | 07:59:58Z | fix2 + independent | current |
| 27 | `review-p5-c1-snapshot-evidence-fix-s24` | 08:22:05Z | `plans/work-p5-c1-snapshot-evidence-fix-s24.md` | 07:54:42Z | fix2 (auto differed) | current |
| 28 | `review-p6-c4-d5-line-recheck-fix2-s24` | 08:22:35Z | `plans/work-p6-c4-d5-line-recheck-fix2-s24.md` | 08:19:13Z | fix2 + independent | current |
| 29 | `review-phase6-c5-execution-checklist-fix3-s24` | 08:24:12Z | `plans/phase6-c5-execution-checklist-fix3-s24.md` | 07:59:51Z | fix2 + independent | current |
| 30 | `review-p5-c14-repro-recheck-fix-s24` | 08:28:43Z | `plans/work-p5-c14-repro-recheck-fix-s24.md` | 08:21:35Z | fix2 + independent | current |
| 31 | `review-phase6-c4-execution-checklist-fix-s24` | 08:30:46Z | `plans/phase6-c4-execution-checklist-fix-s24.md` | 08:25:31Z | fix2 + independent | current |
| 32 | `review-p6-c2-q2-link-check-audit-s24` | 08:38:40Z | `plans/work-p6-c2-q2-link-check-audit-s24.md` | 08:24:57Z | fix2 + independent | current |
| 33 | `review-p5-advisory-recheck-s24` | 08:39:29Z | `plans/work-p5-advisory-recheck-s24.md` | 08:06:10Z | fix2 + independent | current |
| 34 | `review-p5-final-freeze-report-fix-s24` | 08:42:28Z | `plans/work-p5-final-freeze-fix-s24.md` | 08:10:14Z | fix2 only | current |
| 35 | `review-p5-c13-evidence-presence-audit-s24` | 08:45:14Z | `plans/work-p5-c13-final-presence-audit-s24.md` | 08:12:41Z | fix2 only | current |
| 36 | `review-p6-c2-q2-final-note-s24` | 08:47:50Z | `plans/work-p6-c2-q2-final-note-s24.md` | 08:17:29Z | fix2 + independent | current |
| 37 | `review-p5-index-audit-fix2-s24` | 08:50:32Z | `plans/work-p5-index-audit-fix2-s24.md` | 08:16:25Z | fix2 + independent | current |
| 38 | `review-phase6-c2-q2-memdio-issues-options-fix3-s24` | 08:54:40Z | `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` | 08:23:36Z | fix2 + independent | current |
| 39 | `review-p5-ci-capture-filenames-s24` | 08:56:21Z | `plans/work-p5-ci-capture-filenames-s24.md` | 08:26:13Z | fix2 + independent | current |
| 40 | `review-p6-readiness-gate-table-s24` | 08:56:58Z | `plans/work-p6-readiness-gate-table-s24.md` | 08:26:44Z | fix2 + independent | current |
| 41 | `review-p6-c2-disposition-final-table-fix-s24` | 08:59:55Z | `plans/work-p6-c2-disposition-final-table-fix-s24.md` | 08:45:26Z | fix2 + independent | current |
| 42 | `review-phase6-c6-test-matrix-fix2-s24` | 08:59:55Z | `plans/work-phase6-c6-test-matrix-fix2-s24.md` | 08:24:23Z | fix2 + independent | current |
| 43 | `review-p6-c4-rewrite-followup-note-s24` | 09:02:13Z | `plans/work-p6-c4-rewrite-followup-note-s24.md` | 08:28:45Z | fix2 + independent | current |
| 44 | `review-work-p5-c3-pairing-recheck-fix-s24` | 09:02:45Z | `plans/work-p5-c3-pairing-recheck-fix-s24.md` | 08:54:55Z | fix2 + independent | current |
| 45 | `review-p5-c14-hash-audit-s24` | 09:04:00Z | `plans/work-p5-c14-hash-audit-s24.md` | 08:31:19Z | fix2 + independent | current |
| 46 | `review-p5-c16-truncation-audit-s24` | 09:05:46Z | `plans/work-p5-c16-truncation-audit-s24.md` | 08:32:52Z | fix2 + independent | current |
| 47 | `review-p6-link-baseline-live2-fix-s24` | 09:08:02Z | `plans/work-p6-link-baseline-live2-fix-s24.md` | 08:33:24Z | fix2 + independent | current |
| 48 | `review-p6-c2-q1-final-note-s24` | 09:09:39Z | `plans/work-p6-c2-q1-final-note-s24.md` | 08:36:32Z | fix2 + independent | current |
| 49 | `review-p6-c5-contingency-final-note-s24` | 09:10:03Z | `plans/work-p6-c5-contingency-final-note-s24.md` | 08:36:41Z | fix2 + independent | current |
| 50 | `review-p6-link-check-live3-s24` | 09:10:57Z | `plans/work-p6-link-check-live3-s24.md` | 08:37:16Z | fix2 + independent | current |
| 51 | `review-p5-c16-completion-plan-s24` | 09:14:00Z | `plans/work-p5-c16-completion-plan-s24.md` | 08:38:33Z | fix2 + independent | current |
| 52 | `review-p5-c12-evidence-header-check-fix2-s24` | 09:16:20Z | `plans/work-p5-c12-evidence-header-check-fix2-s24.md` | 08:41:41Z | fix2 + independent | current |
| 53 | `review-p5-evidence-file-audit-fix2-s24` | 09:18:46Z | `plans/work-p5-evidence-file-audit-fix2-s24.md` | 08:53:37Z | fix2 + independent | current |
| 54 | `review-p6-c1-checker-path-audit-fix2-s24` | 09:21:05Z | `plans/work-p6-c1-checker-path-audit-fix2-s24.md` | 09:00:32Z | fix2 + independent | current; superseded by `plans/work-p6-c1-checker-path-audit-fix3-s24.md` |
| 55 | `review-p5-c16-decision-options-s24` | 09:28:15Z | `plans/work-p5-c16-decision-options-s24.md` | 09:00:06Z | fix2 + independent | current |
| 56 | `review-p6-c4-linkgate-analysis-s24` | 09:33:24Z | `plans/work-p6-c4-linkgate-analysis-s24.md` | 09:03:23Z | fix2 + independent | current; superseded by `plans/work-p6-c4-linkgate-analysis-fix-s24.md` |
| 57 | `review-work-p5-c12-replayability-check-fix-s24` | 09:38:36Z | `plans/work-p5-c12-replayability-check-fix-s24.md` | 09:35:45Z | filename only — flagged | current |
| 58 | `review-work-p5-citations-noncn-fix-s24` | 09:40:31Z | `plans/work-p5-citations-noncn-fix-s24.md` | 09:16:44Z | filename only — flagged | current |
| 59 | `review-p5-index-update-proposal-retry-fix-s24` | 09:45:39Z | `plans/work-p5-index-update-proposal-retry-fix-s24.md` | 09:34:31Z | header Reviewed: | current; superseded by `plans/work-p5-index-update-proposal-retry-fix2-s24.md` |
| 60 | `review-work-p5-snapshot-final-integrity-fix2-s24` | 09:45:57Z | `plans/work-p5-snapshot-final-integrity-fix2-s24.md` | 09:21:34Z | filename only — flagged | current |
| 61 | `review-p5-c14-live-fixture-manifest-s24` | 09:53:25Z | `plans/work-p5-c14-live-fixture-manifest-s24.md` | 09:41:27Z | header Reviewed: | current |
| 62 | `review-work-p5-c9-c10-c15-status-fix-s24` | 09:53:59Z | `plans/work-p5-c9-c10-c15-status-fix-s24.md` | 09:49:39Z | filename only — flagged | current |
| 63 | `review-work-p5-c16-truncation-status-note-s24` | 10:11:56Z | `plans/work-p5-c16-truncation-status-note-s24.md` | 10:05:38Z | header Reviewed: | current; superseded by `plans/work-p5-c16-truncation-status-note-fix-s24.md` |
| 64 | `review-work-p5-open-reviews-fresh-census-fix-s24` | 10:19:39Z | `plans/work-p5-open-reviews-fresh-census-fix-s24.md` | 10:13:22Z | filename only — flagged | current |
| 65 | `review-work-p5-c13-jobid-raw-facts-s24` | 10:21:35Z | `plans/work-p5-c13-jobid-raw-facts-s24.md` | 10:14:17Z | header Reviewed: | current |
| 66 | `review-work-p5-evidence-citation-spotcheck-prep-s24` | 10:23:38Z | `plans/work-p5-evidence-citation-spotcheck-prep-s24.md` | 10:19:15Z | header Reviewed: | current |
| 67 | `review-work-p6-c1-current-checker-state-verify-s24` | 10:23:46Z | `plans/work-p6-c1-current-checker-state-verify-s24.md` | 10:20:47Z | filename only — flagged | current |
| 68 | `review-work-p5-evidence-workflow-env-check-fix-s24` | 10:25:43Z | `plans/work-p5-evidence-workflow-env-check-fix-s24.md` | 10:21:11Z | filename only — flagged | current |
| 69 | `review-work-p5-s24-ledger-fix2-verify-s24` | 10:26:14Z | `plans/work-p5-s24-ledger-fix2-verify-s24.md` | 10:13:47Z | filename only — flagged | current |
| 70 | `review-work-p5-c16-d3ecc-decision-scope-fix-s24` | 10:28:45Z | `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md` | 10:23:54Z | header Reviewed: | current |
| 71 | `review-work-p6-c1-readme-zero-link-proof-s24` | 10:31:32Z | `plans/work-p6-c1-readme-zero-link-proof-s24.md` | 09:53:24Z | filename only — flagged | current |
| 72 | `review-work-p5-snapshot-missing-extra-s24` | 10:34:42Z | `plans/work-p5-snapshot-missing-extra-s24.md` | 09:58:04Z | filename only — flagged | current |
| 73 | `review-work-p6-c1-exec-plan-link-audit-s24` | 11:32:23Z | `plans/work-p6-c1-exec-plan-link-audit-s24.md` | 10:39:48Z | filename only — flagged | current; refreshed as `plans/work-p6-c1-exec-plan-link-audit-s25.md` |
| 74 | `review-work-p6-c2-q2-fix3-prep-fix-s24` | 11:40:41Z | `plans/work-p6-c2-q2-fix3-prep-fix-s24.md` | 10:37:22Z | filename only — flagged | current |
| 75 | `review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24` | 11:40:55Z | `plans/work-p5-c13-capture-acceptance-fix3-s24.md` | 10:36:37Z | body citation | current |
| 76 | `review-work-p5-c2-byte-parity-s25` | 13:04:23Z | `plans/work-p5-c2-byte-parity-s25.md` | 11:42:17Z | filename only — flagged | current |
| 77 | `review-work-p5-c6-loader-parity-s25` | 13:07:09Z | `plans/work-p5-c6-loader-parity-s25.md` | 11:46:21Z | filename only — flagged | current |

## 4. Summary of bases and staleness

| Mapping basis | Rows |
|---|---:|
| fix2 + independent | 49 |
| filename only — flagged | 14 |
| header Reviewed: | 6 |
| fix2 only | 4 |
| fix2 (auto differed) | 3 |
| body citation | 1 |
| **Total** | **77** |

| Staleness | Rows |
|---|---:|
| current | 70 |
| superseded/refreshed | 7 |

Flagged rows in detail:
* `review-phase6-c6-test-matrix-fix-s24` — superseded by `plans/work-phase6-c6-test-matrix-fix2-s24.md`.
* `review-phase6-c7-deferred-plan-fix-s24` — superseded by `plans/phase6-c7-deferred-plan-fix3-s24.md`, `plans/phase6-c7-deferred-plan-fix4-s24.md`, `plans/phase6-c7-deferred-plan-fix2-s24.md`.
* `review-p6-c1-checker-path-audit-fix2-s24` — superseded by `plans/work-p6-c1-checker-path-audit-fix3-s24.md`.
* `review-p6-c4-linkgate-analysis-s24` — superseded by `plans/work-p6-c4-linkgate-analysis-fix-s24.md`.
* `review-p5-index-update-proposal-retry-fix-s24` — superseded by `plans/work-p5-index-update-proposal-retry-fix2-s24.md`.
* `review-work-p5-c16-truncation-status-note-s24` — superseded by `plans/work-p5-c16-truncation-status-note-fix-s24.md`.
* `review-work-p6-c1-exec-plan-link-audit-s24` — refreshed as `plans/work-p6-c1-exec-plan-link-audit-s25.md`.

Two approvals review **evidence files, not plan documents** (rows 3 and 4):
`phase5-results/c5-codec-determinism-s24.txt` and `phase5-results/c2-byte-parity-s24.txt`; a filename-only
rule would have produced the existing-but-unreviewed `plans/work-p5-c5-evidence-s24.md` /
`plans/work-p5-c2-snapshot-evidence-s24.md` instead. Three rows are fix2 overrides of the same family of
trap (a same-stem sibling outranking the true artifact — the evidence-file pair above and
`plans/work-p5-c1-snapshot-evidence-fix-s24.md` vs its unreviewed `-fix` sibling), which is why the seeded
ledger outranks the auto-mapper.

## 5. What this ledger is not

* Not a claim that the successors named in supersession flags are themselves approved — only that a later
  revision exists on disk; several successors have their own (sometimes still CHANGES_REQUESTED) reviews.
* Not a snapshot of verdict *history*: an APPROVED review file can later be rewritten (the fix2 ledger
  documents exactly one such flip). Current mtimes, current content only.
* The verdict marker is read from the review file's first marker line; reviews quoting *other* verdicts
  (tables like `plans/work-p6-c6-status-s25.md`) are work files, not review files, and are out of population.

## 6. What this task did not do

No source, plan, decision or evidence file was edited; no git mutation; no benchmark, test, build or
sweep; no network call; no verdict was re-derived by re-running the reviewed work. This report is the only
file written.

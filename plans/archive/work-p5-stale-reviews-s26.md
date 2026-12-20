# P5 — reviews whose reviewed artifact changed after the review (s26)

**Task:** P5-STALE-REVIEWS-S26 — list reviews whose reviewed artifacts changed after the review and
therefore need re-review.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence or fixture
edit; no Git mutation; no test, build, benchmark or network call. Commands used: `ls`, `stat`,
`sha256sum`-equivalent Python hashing, `grep`, `sed`, `wc`, `git status/log/rev-parse`.
**Capture:** 2026-12-17T13:30–13:48Z. **Worktree:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

---

## 0. What counts as a stale review here

A review is **stale** when the bytes it adjudicated are no longer the bytes on disk, so its verdict
cannot be cited for the current artifact. Three independent tests were applied; a review is listed if
any one fires.

| Test | Rule | Result |
|---|---|---|
| **A — exact-name mtime** | `plans/review-<stem>.md` ↔ `plans/<stem>.md`; stale if the artifact's mtime is later than the review's by >1 s | 142 exact-name pairs; **7 stale** |
| **B — declared target mtime** | review names *no* same-stem artifact but declares its target in the first 12 lines (`` `plans/…` `` / `` `phase5-results/…` ``); stale if that target is newer | **7 stale** |
| **C — pinned-identity mismatch** | review quotes a full SHA-256 (with size/line count) for the artifact it adjudicates; stale if the current file's hash differs | 89 cited hashes → 19 raw mismatches → **5 genuine** (§3) |

**Why mtime alone is not enough.** Many tracked files carry a bulk checkout timestamp
`2026-12-16 12:27` and several artifacts were rewritten while keeping it, so test C (content hash)
catches stale reviews that test A misses (e.g. `plans/phase3-wheel-matrix.md` is still 61 lines but is
66 bytes longer than the reviewed version). Conversely, a bare mtime bump with identical bytes is not
listed as stale unless the review also pins an identity that no longer matches.

Corpus: 411 `plans/review-*.md` files at capture.

---

## 1. Test A — exact-name pairs whose artifact is newer (7)

| Review (verdict, review time) | Artifact (current size / mtime) | Gap | State of the review's finding |
|---|---|---|---|
| `review-phase6-readiness-s23` — CHANGES_REQUESTED, 12-16 18:53 | `phase6-readiness-s23.md` — 25,712 B / 343 L, 12-17 03:45 | +31,902 s | Artifact rewritten from 4.5 KB-scale draft to 25.7 KB; the CR text addresses the old draft |
| `review-phase6-link-baseline-s23` — CHANGES_REQUESTED, 03:33 | `phase6-link-baseline-s23.md` — 46,269 B / 443 L, 04:21 | +2,847 s | Baseline re-captured after the review |
| `review-phase6-link-checker-audit-s23` — CHANGES_REQUESTED, 03:41 | `phase6-link-checker-audit-s23.md` — 21,418 B / 377 L, 04:02 | +1,237 s | Parser/CLI audit revised after the review |
| `review-phase6-c4-prep-s23` — CHANGES_REQUESTED, 03:34 | `phase6-c4-prep-s23.md` — 28,881 B / 410 L, 03:52 | +1,086 s | C4 prep revised after the review |
| `review-phase6-archive-summary-prep-s23` — CHANGES_REQUESTED, 03:53 | `phase6-archive-summary-prep-s23.md` — 2,285 B / 40 L, 04:06 | +724 s | Prep reduced to a 40-line note after the review |
| `review-phase6-c5-prep-s23` — CHANGES_REQUESTED, 03:29 | `phase6-c5-prep-s23.md` — 76,002 B / 750 L, 03:38 | +512 s | The C5 prep grew to 750 lines; its CR was later restated by `review-phase6-c5-prep-fix-s24` (also CR) |
| `review-phase6-c3-live-inventory-s23` — CHANGES_REQUESTED, 03:59 | `phase6-c3-live-inventory-s23.md` — 8,086 B / 127 L, 04:06 | +370 s | Inventory refreshed after the review |

No later review with the same stem exists for any of the seven — the changed artifact was never
re-reviewed under its own name.

---

## 2. Test B — declared-target pairs whose target is newer (7)

| Review (verdict, time) | Declared target (current size / mtime) | Gap | Note |
|---|---|---|---|
| `review-phase3-linux-workflow-20261212` — **no verdict marker**, 12-16 12:27 | `plans/phase3-linux-targets.md` — 24,432 B / 378 L, 12-17 03:52 | +55,495 s | Review predates a full rewrite of the targets doc; no verdict to re-issue, but its findings no longer describe the file |
| `review-phase3-linux-workflow-r2-20261212` — **no verdict marker**, 12-16 12:27 | same file | +55,495 s | Second review of the same predecessor state |
| `review-phase6-execution-plan-s23` — CHANGES_REQUESTED, 12-16 18:49 | `plans/phase6-execution-plan.md` — 22,875 B / 276 L, 12-17 03:42 | +32,008 s | The governing Phase 6 plan changed after its s23 review |
| `review-p5-c12-finish-s24` — CHANGES_REQUESTED, 06:50 | `phase5-results/c12-rust-verification-loop.txt` — 6,875 B / 107 L, `743c2444edc7`, 07:46 | +3,359 s | Review judged the pre-toolchain-fix capture; the current PASS transcript was written 56 min later |
| `review-p5-untracked-classification-s23` — CHANGES_REQUESTED, 04:01 | `phase5-results/INDEX.md` — 8,095 B / 83 L, `d4801f33c4d9`, 04:36 | +2,110 s | INDEX.md rewritten after the review (and it is itself unreliable — see `plans/work-p5-evidence-map-s26.md`) |
| `review-p5-c13-script-draft-s23` — CHANGES_REQUESTED, 03:48 | `plans/work-p5-c13-script-draft-s23.md` — 22,196 B / 519 L, 03:56 | +465 s | Script draft expanded 4.5 KB → 22 KB after the review |
| `review-p5-c11-test-evidence-s24` — **BLOCKED**, 07:54 | `plans/work-p5-c11-test-evidence-s24.md` — 14,451 B / 197 L, 07:59 | +347 s | The review's verdict says the file "does not exist"; it was created 5 min later, so the BLOCKED verdict cannot be applied to the current content |

---

## 3. Test C — reviews that pin an identity the artifact no longer has (5)

| Review (time) | Artifact | Identity the review pins | Current bytes | Verdict |
|---|---|---|---|---|
| `plans/review-phase3-wheel-matrix-20261212.md` (12-16 12:27) | `plans/phase3-wheel-matrix.md` | 61 L / 11,360 B / `22abc713cc7d…f4176` | 61 L / 11,426 B / `feb8f81f231d…` | review's "reviewed file" line no longer reproduces |
| `plans/review-r12-phase-plan-r4.md` (12-16 12:27) | `plans/phase-plan-r4.md` | 44,073 B / `240f88bb73a6…b4f1f` | 44,420 B / `4e6f42b1c879…` | file changed after the review's own hash table |
| `plans/review-phase4-run_repeats-20261212.md` | `memdio-rs/bench/run_repeats.py`, `memdio-rs/bench/test_run_repeats.py` | `b828ad3c7efe…`, `0d11fb3104e6…` | 76,024 B / `771cd858bfc6…` (runner), `0ff194da967a…` (test) | both code files changed after review |
| `plans/review-phase4-run_repeats-r2-20261212.md` | same two files | `ce7c82abc23b…`, `d073c822bef7…` | as above | same |
| `plans/review-phase4-run_repeats-r3-20261212.md` | same two files | `ce498b5e822f…`, (test hash not pinned) | as above | same |

The three run_repeats reviews form a supersession chain whose final member still does not cover the
current runner; the file has since been extended to 76 KB.

---

## 4. Raw hash mismatches that are **not** stale (14) — filtered out

19 cited-hash mismatches were found; 14 were parser artifacts and were manually cleared:

- `b3944c7e104e…` is the digest of `phase5-results/source-snapshot-final-s24/manifest.json` (523,936 B),
  not of the file on the same line — so `review-p5-final-freeze-audit-s24`,
  `review-p5-final-freeze-s24`, `review-p5-snapshot-final-integrity-s24` and
  `review-p5-evidence-file-audit-s24` are quoting a *different* object than the one my scan attached
  the hash to.
- `d31c9daebd1f…` is the 14-line/1,360 B addendum block shared by three documents, not a whole-file
  hash — the `review-p6-c4-addendum-verify-s24` / `review-work-p6-c4-addendum-verify-s24` hits are
  scanner mis-attribution. (Those two reviews do differ in wording but both are CHANGES_REQUESTED
  against the same 6,612 B work file.)
- `8828a0f0326a…` is the current C14 fixture digest and is quoted *correctly* by
  `review-work-p5-c14-hash-crosscheck-s24`; the mismatch was to a different path on the same line.
- `f8c77bdc7f50…` is the current C16 evidence digest, quoted correctly by
  `review-work-p5-c16-preservation-check-s25`.
- `1b37e275efef…` in `review-p5-c14-repro-recheck-s24:16` is the digest the *checklist* recorded, not
  the fixture's; that review is reporting the checklist's stale hash, and the follow-up
  `review-p5-c14-repro-recheck-fix-s24` (APPROVED, 08:28) already adjudicated the correction.
- The remaining hits are line-local citations of review files, plans, or `decisions.md` whose hashes
  legitimately anchor a quoted excerpt rather than the current file.

---

## 5. Related but **not** stale (superseded evidence approvals)

Phase 5 evidence approvals that name an *earlier generation* of the same criterion are not stale in the
strict sense (the approved file is byte-unchanged), but a criterion-level verdict taken from them does
not bind the current final file. This affects C1 (`c1-goldens-check-s24.txt` vs
`c1-goldens-check-final-s24.txt`) and C2 (`c2-byte-parity-s24.txt` vs `c2-byte-parity-final-s24.txt`);
the per-criterion binding status is recorded in `plans/work-p5-evidence-map-s26.md` and is not repeated
here.

---

## 6. Re-review queue (priority order)

1. **`review-p5-c11-test-evidence-s24`** — a BLOCKED verdict attached to a file that did not exist when
   the review ran; the current 197-line artifact has never been reviewed at all.
2. **`review-p5-c12-finish-s24`** — the reviewed transcript was replaced by the toolchain-fix PASS
   capture; C12 has no criterion-level approval (see the evidence map), so this review cannot stand in.
3. **`review-phase6-execution-plan-s23`** — the governing Phase 6 plan changed; any later chunk plan
   that leans on its CR findings rests on a superseded text.
4. **`phase3-linux-workflow(-r2)`** — no verdicts, both predate the current targets doc; they can be
   closed as historical once a verdict-bearing review of the current file exists.
5. **The five Phase 6 s23 preps** (readiness, link-baseline, link-checker-audit, c4-prep,
   archive-summary-prep, c3-live-inventory, c5-prep) — each CR was issued against a smaller or older
   draft that was then rewritten without a same-name re-review.
6. **The five Test-C items** — wheel-matrix, phase-plan-r4 and the run_repeats chain; lower urgency
   because their artifacts are phase3/phase4 history, but they cannot be cited as covering current
   bytes.

---

## 7. Method, limits and reproducibility

- Census: 411 `plans/review-*.md`; verdict read from the first verdict-marker line within 10 lines;
  mtimes from `stat`; hashes from a full SHA-256 read.
- 142 reviews pair by exact name; 269 do not. For the 269, the declared-target test resolved 7 stale
  cases; the remaining 138 declare no resolvable `plans/…`/`phase5-results/…` target in their opening
  lines (they adjudicate evidence or work products by prose), so their staleness was assessed only via
  pinned-hash citations (test C).
- mtime is a proxy: a same-byte rewrite is not flagged, and a bulk checkout timestamp can hide a real
  edit — the run_repeats, wheel-matrix and phase-plan-r4 cases were caught by hash, not mtime.
- The tree is concurrently edited by other workers; all sizes, hashes and times above are scoped to
  13:30–13:48Z, 2026-12-17.
- Re-check any row with: `stat -c '%y %s %n' <artifact> <review>` and `sha256sum <artifact>`.

---

## 8. Read-only statement

Only `plans/work-p5-stale-reviews-s26.md` was created. No other file was written or modified; no Git
mutation, no test/build/benchmark, no network.

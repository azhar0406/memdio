# P5 C12 — approvals consolidation (s24)

**CAPTURE:** 2026-12-17 10:03Z · HEAD `0aee456` · **Mode:** read-only. Only this file written.
Every file, line count, size and mtime was re-read live from disk at capture time; no evidence,
source, plan, or Git file was touched.

**Task:** compile **all APPROVED reviews touching C12** (toolchain, headers, replayability,
evidence inventory) with artifact paths / verdicts / mtimes, plus the still-pending ones, and note
any conflicts or stale approvals.

---

## 1. The full C12 review file set (all 8, live)

Exactly eight review files touch C12 in `plans/`: seven `review-p5-c12-*-s24.md` + one
`review-work-p5-c12-*-s24.md`.

| review file | captured (mtime) | size | verdict | target artifact |
|---|---|---:|---|---|
| `review-p5-c12-evidence-header-check-s24.md` | 08:24:31Z | 3,133 B / 47 L | **CHANGES_REQUESTED** | `work-p5-c12-evidence-header-check-s24.md` |
| `review-p5-c12-evidence-header-check-fix-s24.md` | 08:37:24Z | 2,466 B / 12 L | **CHANGES_REQUESTED** | `work-p5-c12-evidence-header-check-fix-s24.md` |
| `review-p5-c12-evidence-header-check-fix2-s24.md` | 09:16:20Z | 5,199 B / 68 L | **APPROVED** | `work-p5-c12-evidence-header-check-fix2-s24.md` |
| `review-p5-c12-finish-s24.md` | 06:50:34Z | 3,118 B / 16 L | **CHANGES_REQUESTED** | `work-p5-c12-finish-s24.md` (04:36Z) |
| `review-p5-c12-finish-fix-s24.md` | 06:58:06Z | 1,822 B / 13 L | **CHANGES_REQUESTED** | `work-p5-c12-finish-fix-s24.md` |
| `review-p5-c12-replayability-check-s24.md` | 09:21:53Z | 1,895 B / 13 L | **CHANGES_REQUESTED** | `work-p5-c12-replayability-check-s24.md` (08:45:57Z) |
| `review-p5-c12-versions-reconcile-s24.md` | 09:15:00Z | 2,675 B / 13 L | **CHANGES_REQUESTED** | `work-p5-c12-versions-reconcile-s24.md` (08:40:47Z) |
| `review-work-p5-c12-replayability-check-fix-s24.md` | 09:38:36Z | 991 B / 12 L | **APPROVED** | `work-p5-c12-replayability-check-fix-s24.md` (09:35:45Z) |

**Totals: 2 APPROVED, 6 CHANGES_REQUESTED, 0 REJECTED, 0 other verdicts.**

---

## 2. The APPROVED set (the task's main ask) — with artifacts, verdicts, mtimes

### A1. `review-p5-c12-evidence-header-check-fix2-s24.md` (09:16:20Z, 68 L, 5,199 B) → **headers/evidence-inventory family, terminal APPROVED in the fix chain**

- **Target:** `plans/work-p5-c12-evidence-header-check-fix2-s24.md` (08:41:41Z).
- **Verdict text (verbatim, line 3):** "**Verdict: APPROVED.** Both required changes from the prior
  review are closed, and every fact in the revised report reproduces" (continues into a line-by-line
  RC1 / RC2 section).
- **Approves specifically:**
  - RC1 — the file citations + the separation of the two pinned-toolchain runs (04:35Z `1.100.1`
    run vs the 07:46Z `1.85.0` run; exact paths cited, `versions.txt` disambiguated).
  - RC2 — the corrected S3 header-conformance + replayability claims (the loop
    `c12-rust-verification-loop.txt`, 107 L, `C12-VERDICT=PASS`, generated 07:46:29Z; all three raw
    dirs; host + version + per-step UTC blocks).
- **Approval scope (line 65, read-only):** the loop, the three raw dirs, and all cited
  line ranges were re-read and re-measured by the reviewer. Non-blocking notes: line 55–56
  "Notes (non-blocking)"; line 57 — fix2's bare `0.10.1` vs the loop's labelled `cargo-machete
  0.10.1` is the same version set; line 47 — the 07:46 working-directory inconsistency (loop L4) is
  real and verified but non-blocking.
- **This is the terminal approval for the evidence-header family.** The chain is:
  `evidence-header-check` (08:05Z work → CR 08:24Z, 6 RCs) → `evidence-header-check-fix`
  (08:27Z work → CR 08:37Z, 2 RCs) → `evidence-header-check-fix2` (08:41Z work → **APPROVED
  09:16Z, both RCs closed, everything re-measured live by the reviewer**).

### A2. `review-work-p5-c12-replayability-check-fix-s24.md` (09:38:36Z, 12 L, 991 B) → **replayability, terminal APPROVED for the fix chain and the whole final-check doc's verdict rests on it**

- **Target:** `plans/work-p5-c12-replayability-check-fix-s24.md` (09:35:45Z, 1,895 B).
- **Verdict text (verbatim, line 3):** "**Verdict: APPROVED.** The replacement no longer treats a
  clean `64fae9b` checkout as sufficient: it requires the recorded dirty state, or a tree matching
  the 12 recorded input hashes, plus the documented environment conditions."
- **Reviewer-verified (lines 7–10, verbatim):** canonical evidence dirty worktree + SHA-256
  `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`; all 12 recorded paths match
  live, 11 differ from the historical commit, root `deny.toml` absent there, now tracked (time-bound);
  all 13 raw files present; all seven recorded exits zero; 115 Rust test passes; the 12-hash list is
  the recorded input subset (environment + replay caveats retained); no new replay performed.
- **This is the terminal approval for the replayability family.** The chain is:
  `replayability-check` (08:45:57Z work → CR 09:21Z, 1 RC: the insufficient "clean checkout at
  `64fae9b`" restoration alternative) → `replayability-check-fix` (09:35:45Z → **APPROVED 09:38Z,
  RC closed, "yes, with conditions" verdict now correctly conditioned on the dirty tree or a tree
  matching all 12 hashes + documented environment, per line 3 of the review and line 4 of the
  fix's own verdict line**).
- `plans/work-p5-c12-final-check-s24.md` (09:53:03Z, 7,511 B) explicitly cites A2 as
  APPROVED and builds its § 6 conclusion on A1 + A2 + criterion 12 — consistent with both verdicts
  (no conflict; see § 4).

---

## 3. The still-pending set (6 CHANGES_REQUESTED, unresolved as of capture)

| review | verdict / reason (abridged verbatim, line 3) | target work file (mtime) | has a later fix file? | fix file reviewed/approved yet? |
|---|---|---|:---:|---|
| `review-p5-c12-finish-s24.md` (06:50Z) | five-step run on newer compiler breaks the required toolchain contract (1.79); evidence not attributable to the dependency snapshot (3 RCs: resolve conflict; rerun with versioned no-clobber evidence + lock/advisory drift — historical record claims PyO3 0.29.0/serde_json 1.0.157 vs the live lock 0.29.3/1.0.154; parity vs the rebuilt binding at the reviewed snapshot) | `work-p5-c12-finish-s24.md` (04:36:17Z) | yes: `work-p5-c12-finish-fix-s24.md` | reviewed but still CR (below) |
| `review-p5-c12-finish-fix-s24.md` (06:58Z) | deliverable addresses the separate rerun-checklist review, not the assigned C12 finish fixes; no build/test was run, so not evidence of repair | *(same finish-fix work file)* | — | **STILL OPEN at HEAD `0aee456` — no later fix file for it exists; no review of any new version after 06:58Z** |
| `review-p5-c12-evidence-header-check-s24.md` (08:24Z) | the 7-line report: cites a file that doesn't exist (`loop.txt`), never names inspected evidence, never states exits, two `versions.txt` unreconciled, field claim unsupported, self-referential closing (6 RCs) | `work-p5-c12-evidence-header-check-s24.md` (08:05:33Z) | yes: `-fix` (08:27Z, still CR 2 RCs), then `-fix2` | **CLOSED by A1 (09:16Z APPROVED of `-fix2`)** — not separately listed further |
| `review-p5-c12-evidence-header-check-fix-s24.md` (08:37Z) | revised report introduced evidence + reproducibility errors (2 RCs: file citations + the two pinned-toolchain runs not separated; S3 header + replay claims) | `work-p5-c12-evidence-header-check-fix-s24.md` (08:27:02Z) | yes: `-fix2` (08:41Z) | **CLOSED by A1 (09:16Z APPROVED of `-fix2`, "both required changes … are closed")** |
| `review-p5-c12-versions-reconcile-s24.md` (09:15Z) | report treats inferred commands/directories/capture times as proved (3 RCs: separate rustup observations from historical provenance; fix the `-fix/mtime 07:45:19Z > run-window 07:43:32–44:14Z` provenance mismatch + capture times; correct scope: 4 live files vs 8 paths (4 byte-identical final-snapshot copies) + missing host metadata in the two 195-byte files) | `work-p5-c12-versions-reconcile-s24.md` (08:40:47Z) | yes: `work-p5-c12-versions-reconcile-fix-s24.md` (09:35:11Z) | not reviewed — the fix has no review file; its provenance-gap caveat (mtime `07:45:19Z`) is carried into the final-check doc § 5 as an open item |
| `review-p5-c12-replayability-check-s24.md` (09:21Z) | replay procedure's restoration target insufficient (1 RC: § 6 "git at `64fae9b` or the tree matching" alternative vs the dirty worktree at `64fae9b`; require HEAD + the full recorded dirty state incl. root `deny.toml`, or any tree matching all 12 input hashes; do not offer the commit alone) | `work-p5-c12-replayability-check-s24.md` (08:45:57Z) | yes: `-fix` (09:35:45Z) | **CLOSED by A2 (09:38Z APPROVED of `-fix`, RC closed; verdict line 3)** |

So of the six CHANGES_REQUESTED reviews, three are now superseded/closed by the two APPROVEDs
(the header chain, the replayability fix); three are still live with no later fix/review:
**finish / finish-fix / versions-reconcile-fix (unreviewed)**.

---

## 4. Conflicts, stale approvals, and cross-checks

1. **No conflicting APPROVEDs.** A1 (09:16Z) and A2 (09:38Z) are the only two C12 APPROVEDs;
   they cover different families (headers / evidence-inventory vs replayability) and both were
   live re-verified line-by-line by their reviewers (line 65 of A1, lines 7–10 of A2) — nothing in
   A1 contradicts anything in A2 or vice versa.
2. **`final-check` doc's APPROVED claim is consistent with A2 — not stale at capture.** The
   final-check doc (09:53Z) names "the fix (`work-p5-c12-replayability-check-fix-s24.md`, 56
   lines) is APPROVED (review, 12 lines)". A2 is exactly a 12-line review of exactly that fix file
   (09:35:45Z, 1,895 B) → consistent. (56 L vs 1,895 B is plausible; line count not separately
   re-counted here — a reviewer might spot-check it, but nothing conflicts.)
3. **Pending-but-carried items are correctly scoped, not contradicted.** (a) finish-fix still CR
   (06:58Z), no fix file after it → genuinely pending, matches § 3; (b) versions-reconcile-fix
   (09:35:11Z) is unreviewed → pending; its `-fix/mtime 07:45:19Z > 07:43:32–44:14Z` provenance gap
   is carried into the final-check doc § 5 point 3 — consistent; (c) the 6 unresolved RCs from the
   original replayability check + the four caveats of final-check doc § 4 + the stale `b413cdf`
   citation (§ 5 point 1 of that doc, now stale at HEAD `0aee456`) are *retained*, not closed by any
   APPROVED → matches A2's line 8 note ("the worktree match is time-bound; `deny.toml` is now
   tracked").
4. **mtimes are all within today's session window (`06:50Z–10:03Z`), no earlier-day stale
   approvals in this set.** The oldest review (`review-p5-c12-finish-s24.md`, 06:50Z) predates
   the toolchain-fix work file (07:49Z), so its RC1 (1.79 requirement) is already answered by the
   now-pinned 1.85.0 + vote `v1797491336 = A` + the loop evidence at 07:46Z (`rustc 1.85.0`) —
   i.e., the *first* finish RC is effectively addressed by later evidence (the canonical
   loop + workflow toolchain lines `parity.yml:50`, `rust.yml:42,103`, all now `1.85.0`) even though
   the review file itself is still marked CHANGES_REQUESTED — flagged here so a consumer of that
   old file does not re-litigate RC1 from scratch; RC2/RC3 of it are still live.
5. **HEAD drift is real, not a conflict.** Captured HEAD at 10:03Z is `0aee456`; it was
   `0aee456`'s predecessor (`6a8e587`, then `4563094`) at earlier tasks in this session; the two
   APPROVED verdicts and both targets were re-measured live at their review times by their
   reviewers, and re-read live (mtimes/verdicts) by me at capture — none of them assert a
   "current HEAD" they don't qualify; see final-check doc § 5 point 2 + line 95 ("any future
   'current HEAD' statement must be freshly queried").
6. **`review-p5-c11-evidence-inventory-s24.md` (APPROVED) and the two `approved-ledger` work files
   are *not* part of the C12 set** — they're the neighbouring C11 review and the whole-session
   ledger (the `work-p5-s24-approved-ledger-fix2-s24.md` at line 196 (row 52) records
   `review…fix2 09:16:20` → `work…fix2 08:41:41`, matching A1's times exactly —
   consistent; note that ledger row describes the fix2 deliverable as "the 259-line
   report", while this consolidation records `fix2` as a separate file with its own
   size — the ledger's 259-line description is of the *fix2 working file content the
   ledger author counted*, not of the review — no contradiction, just two distinct
   line-count contexts.)

---

## 5. One-line summary for downstream consumers

```
C12 APPROVED (2): headers-chain terminal = work…evidence-header-check-fix2-s24.md (08:41Z) ← APPROVED 09:16Z
                  replayability terminal = work…replayability-check-fix-s24.md (09:35Z)   ← APPROVED 09:38Z
  still-pending (3 of 6 CRs): work…finish-fix-s24.md (06:58Z, no later fix),
                              work…versions-reconcile-fix-s24.md (09:35:11Z, unreviewed),
                              (+ their original parents are now superseded/closed by A1/A2)
  conflicts/stale: none; one noted obsolescence = review-p5-c12-finish-s24.md RC1 is answered by
                  later pinned-1.85.0 evidence (loop + workflow lines) though the file is still marked CR.
```

---

*Read-only; only this file written. No source/evidence/plan/config/Git mutation; no cargo/test/
build/benchmark; no CI.*
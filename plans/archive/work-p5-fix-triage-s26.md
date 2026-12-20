# P5 — ordered fix list from open CHANGES_REQUESTED reviews (s26)

**Task:** P5-FIX-TRIAGE-ORDER-S26 — compile an ordered fix list from the open CHANGES_REQUESTED
reviews, with the latest state of each reviewed artifact.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence or fixture
edit; no Git mutation; no test, build, benchmark or network call. Commands used: `ls`, `stat`,
`grep`, `sed`, `wc`, `git status/log/rev-parse`, plus a Python census over `plans/review-*.md`.
**Capture:** 2026-12-17T13:48–14:05Z. **Worktree:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

---

## 0. Definitions and census

- **CR review** = a `plans/review-*.md` whose first verdict-marker line (within 10 lines) contains
  `CHANGES_REQUESTED`. Corpus at capture: 411 reviews, **254 CR** overall (30 have no verdict marker,
  119 APPROVED, 1 BLOCKED, 8 other). P5-named reviews: 166, of which **110 CR**.
- **Reviewed artifact** = `plans/<stem>.md` for an exact-name pair `review-<stem>.md`; otherwise the
  first existing `` `plans/…` `` / `` `phase5-results/…` `` path declared in the review's first 12 lines.
- **Closed** = a later APPROVED review whose *own reviewed artifact* is the fix of this one (matched by
  artifact stem and confirmed by reading the review's opening lines). Merely mentioning the artifact is
  not closure — five candidates (§7) were checked by hand and four were rejected on that basis.
- **Census result:** 110 P5 CRs = **38 with no resolvable declared target** (historical; the subject is
  gone or cited only in prose) + **72 with a target**. Of those 72, exactly **one** is closed by a later
  APPROVED review of its own fix artifact (`review-p5-c13-script-draft-s23` →
  `review-p5-c13-script-draft-fix-s23`, APPROVED 04:08) and **71 are open**. The 71 split into **25 s25
  reports** (12:52–13:13Z, the live directive set) and **46 older s23/s24 reports**.

Caveat carried into every row: for roughly a dozen older CRs the subject is a *bundle* of evidence
files, so the declared-target resolver picks the first path mentioned (e.g.
`review-p5-commit-staging-plan-s24` resolves to `c2-byte-parity-s24.txt`). Those rows are marked
**ambiguous** and must be read from the review body, not from the resolved path.

---

## 1. Ordered fix list — wave 1: the records that define the rest (3 items)

Fix these first: every other document's claim about "open reviews / index state / evidence tree" is
derived from them, and one of them is known to have produced a wrong open-review queue.

| Order | Open CR | Latest artifact state | Required (from the review) |
|---|---|---|---|
| **1** | `review-work-p5-open-review-census-s25` — CR 13:11 | `plans/work-p5-open-review-census-s25.md`, 15,743 B, 13:11 | 5 changes; lead item: **"Fix verdict parsing and retract the 38-stamp queue"** — the census mis-classified verdicts and stamped 38 artifacts as needing review |
| **2** | `review-work-p5-index-refresh-s25` — CR 13:13 | `plans/work-p5-index-refresh-s25.md`, 9,055 B, 13:13 | 1 change: a reproducible command's commented output is wrong. Matters because `phase5-results/INDEX.md` (`d4801f33c4d9`, 8,095 B) has stale rows for C2/C5/C6/C7/C9/C10/C11/C12/C15/C16 |
| **3** | `review-work-p5-evidence-tree-s25` — CR 13:13 | `plans/work-p5-evidence-tree-s25.md`, 5,570 B, 13:13 | 6 changes (lead parse hit "4 passed", i.e. an evidence line; the review lists the tree defects in its required-changes section) |

Ordering rationale: the census fix (#1) withdraws 38 spurious open flags, which changes the size of
this very list; the index (#2) is the lookup table used to cite evidence; the tree (#3) is the
per-criterion inventory.

---

## 2. Wave 2 — criterion status reports that overstate the evidence (10 items)

Shared root cause: the C4–C9 evidence was captured at `64fae9b`, but current HEAD is `e1b9066` and the
DSP/parity sources changed after `64fae9b`; these reports present present-tense PASS without the
stale-HEAD qualification. Fix them as one pass.

| Order | Open CR | Latest artifact state | Lead required change |
|---|---|---|---|
| 4 | `review-work-p5-c7-status-s25` — CR 13:07 | `work-p5-c7-status-s25.md`, 1,155 B | Restate the Conclusion as evidence-carry-forward at `64fae9b`, not fresh verification; fix the review-scope overstatement |
| 5 | `review-work-p5-c4-recheck-s25` — CR 13:05 | `work-p5-c4-recheck-s25.md`, 8,188 B | Correct the provenance and PASS conclusions (4 changes) |
| 6 | `review-work-p5-c5-determinism-s25` — CR 13:06 | `work-p5-c5-determinism-s25.md`, 5,237 B | Remove the claim that the warning was present in the s24 run (2) |
| 7 | `review-work-p5-c8-status-s25` — CR 13:08 | `work-p5-c8-status-s25.md`, 9,152 B | Untracked-file count wrong in §2.1/§8 (1) |
| 8 | `review-work-p5-c2-inventory-s25` — CR 13:05 | `work-p5-c2-inventory-s25.md`, 8,165 B | "At current HEAD `df4d6f9`" is false; commit date, tree-clean claim, PARITY.md size, §4 citation, category framing (6) |
| 9 | `review-work-p5-c1-golden-check-s25` — CR 13:02 | `work-p5-c1-golden-check-s25.md`, 5,162 B | §5 row 1 time range `03:23–03:27Z` → `03:23:47–03:23:59Z` (1) |
| 10 | `review-work-p5-c1-inputs-s25` — CR 12:53 | `work-p5-c1-inputs-s25.md`, 9,209 B | Comparison semantics and cross-version explanation (2) |
| 11 | `review-work-p5-c9-c10-c11-c15-recheck-s25` — CR 13:09 | `work-p5-c9-c10-c11-c15-recheck-s25.md`, 5,110 B | Executable commands and exit-code convention (3) |
| 12 | `review-work-p5-c10-c15-status-s25` — CR 12:54 | `work-p5-c10-c15-status-s25.md`, 4,962 B | `git log -1 -- PARITY.md` result is misquoted (2) |
| 13 | `review-work-p5-c11-conditional-check-s25` — CR 12:56 | `work-p5-c11-conditional-check-s25.md`, 5,861 B | "HEAD is wrong", plus five further corrections (6) |

---

## 3. Wave 3 — C12 (4 items; the criterion with no approval)

| Order | Open CR | Latest artifact state | Lead required change |
|---|---|---|---|
| 14 | `review-work-p5-c12-status-s25` — CR 12:54 | `work-p5-c12-status-s25.md`, 11,286 B | Restrict hash/HEAD claims to the recorded subset (5) |
| 15 | `review-work-p5-c12-versions-s25` — CR 12:55 | `work-p5-c12-versions-s25.md`, 1,238 B | Distinguish host default toolchain from the project pin (3) |
| 16 | `review-work-p5-c12-raw-log-audit-s25` — CR 12:52 | `work-p5-c12-raw-log-audit-s25.md`, 2,418 B | Correct the test-log verdict and cite the full file (5) |
| 17 | `review-work-p5-c12-replayability-recheck-fix-s24` — CR 10:39 | `work-p5-c12-replayability-recheck-fix-s24.md`, 10,132 B | Correct the analogous-review claim and recheck references (1) |

Context: C12's transcript `phase5-results/c12-rust-verification-loop.txt` (6,875 B,
`743c2444edc7…`) says `C12-VERDICT=PASS`, but the only approvals are header-scope
(`review-p5-c12-evidence-header-check-fix2-s24`) and replayability-scope
(`review-work-p5-c12-replayability-check-fix-s24`); 13 of 15 criterion-scoped C12 reviews are CR.
Every doc fix here is worthless until a criterion-level reviewer signs the transcript.

---

## 4. Wave 4 — C13, C14, C16 document set (10 items)

| Order | Open CR | Latest artifact state | Lead required change |
|---|---|---|---|
| 18 | `review-work-p5-c13-artifact-names-s25` — CR 13:02 | `work-p5-c13-artifact-names-s25.md`, 4,417 B | Cell count 8 → 16, plus five more (6) |
| 19 | `review-work-p5-c13-workflow-audit-s25` — CR 12:56 | `work-p5-c13-workflow-audit-s25.md`, 1,805 B | §3 "Positive Control" mislabelled (5) |
| 20 | `review-work-p5-c13-capture-acceptance-fix2-s24` — CR 10:30 | `work-p5-c13-capture-acceptance-fix2-s24.md`, 8,035 B | RC1 cardinality predicate wrong (2) |
| 21 | `review-work-p5-c13-ci-capture-runbook-verify-s24` — CR 10:39 | `work-p5-c13-ci-capture-runbook-verify-s24.md`, 5,790 B | Endpoint rationale, plus three (4) |
| 22 | `review-work-p5-c14-cli-contract-s25` — CR 12:56 | `work-p5-c14-cli-contract-s25.md`, 5,699 B | Seed behaviour, plus four (5) |
| 23 | `review-work-p5-c14-fixture-census-s25` — CR 12:57 | `work-p5-c14-fixture-census-s25.md`, 8,418 B | Make the reproduction command enforce the claimed verification (1) |
| 24 | `review-work-p5-c14-round-consistency-s25` — CR 13:03 | `work-p5-c14-round-consistency-s25.md`, 3,456 B | `claim_eligible` is wrong (2) |
| 25 | `review-work-p5-c16-preservation-check-s25` — CR 13:02 | `work-p5-c16-preservation-check-s25.md`, 7,850 B | Correct the "every artifact" authorization claim (2) |
| 26 | `review-work-p5-c16-ecc-probe-s25` — CR 13:02 | `work-p5-c16-ecc-probe-s25.md`, 8,388 B | §6.1 "12 of 14 lengths" → "11 of 14" (1) |
| 27 | `review-work-p5-c16-completion-sections-s25` — CR 12:59 | `work-p5-c16-completion-sections-s25.md`, 8,897 B | Restore the approved A–H specification (5) |

C13 remains **BLOCKED on evidence, not on prose**: `phase5-results/c13-parity-ci-run.json` and
`phase5-results/ci/` do not exist; the only completed runs are an all-cancelled/partial run and a
failed run. C16 remains **truncated** (15,496 B, no D5, no verdict) — the preservation/ECC reports are
support documents for a document that cannot yet be completed without D5 authority.

---

## 5. Wave 5 — last s25 report (1 item)

| Order | Open CR | Latest artifact state | Lead required change |
|---|---|---|---|
| 28 | `review-work-p5-c16-user-brief-status-s25` — CR 13:02 | `work-p5-c16-user-brief-status-s25.md`, 7,978 B | Rust caller's failure paths are wrong (5) |

Count check: orders 1–28 hold the **25 s25 open reviews** plus **3 older s24 reviews** (orders 17, 20,
21). 25 + 3 = 28 rows above, and 25 + 46 = 71 = the resolvable-target CRs (72) minus the one closed CR
(§7).

---

## 6. Wave 6 — older s23/s24 open CRs (order 30+, 46 items)

These are historical corrections to reports whose artifacts mostly still exist. They should be fixed
only after waves 1–5, because several of them are the *sources* the s25 reports cite, and a doc fix
must not "repair" a stale citation into a different wrong claim. Representative rows (full list in
§7):

| Order | Open CR (time) | Artifact state | Note |
|---|---|---|---|
| 30 | `review-work-p5-c16-truncation-context-s24` (09:53) | 7,205 B | C16 context notes |
| 31 | `review-work-p5-c16-manual-sync-s24` (09:55) | 5,450 B | D1–D5 comparison |
| 32 | `review-work-p5-c16-crosscheck-audit-s24` (10:06) | 7,703 B | D4 historical claim |
| 33 | `review-work-p5-c16-evidence-roster-s24` (10:07) | 20,073 B | review coverage/version binding |
| 34 | `review-work-p5-c16-truncation-repair-plan-fix-s24` (10:12) | 24,357 B | carry forward ECC divergence |
| 35 | `review-work-p5-c16-d3ecc-decision-scope-s24` (10:18) | 10,779 B | scope of D3/ECC decision |
| 36 | `review-work-p5-c16-user-brief-s24` (10:33) | 3,218 B | D3 Rust control flow |
| 37 | `review-work-p5-c14-hash-crosscheck-s24` (10:28) | 3,774 B | `[S24_LIVE_HASH]` placeholders |
| 38 | `review-work-p5-c14-fixture-hash-final-census-s24` (11:38) | 4,837 B | census arithmetic |
| 39 | `review-work-p5-c14-hash-fix-verify-prep-s24` (11:42) | 12,958 B | placeholder count |
| 40 | `review-work-p5-c14-hash-crosscheck-fix-s24` (11:46) | 14,379 B | equivalent-digest command |
| 41 | `review-work-p5-c12-replayability-recheck-s24` (10:16) | 6,304 B | erroneous recount |
| 42 | `review-work-p5-c12-replayability-recheck-fix-prep-s24` (11:50) | 3,746 B | correction identification |
| 43 | `review-work-p5-c12-doc-link-check-s24` (10:13) | 3,564 B | 22-document census |
| 44 | `review-work-p5-c11-interpretation-crosscheck-s24` (10:01) | 4,998 B | c8 green trigger |
| 45 | `review-work-p5-c9-c10-c15-status-s24` (09:45) | 6,397 B | `64fae9b → a10cb34` drift text |
| 46 | `review-work-p5-evidence-header-audit-final-fix-s24` (10:01) | 12,772 B | per-run leading-header conformance |
| 47 | `review-work-p5-index-root-inventory-check-s24` (09:58) | 8,091 B | reproducible root census |
| 48 | `review-work-p5-evidence-workflow-env-check-s24` (10:16) | 5,417 B | E1 endpoint field |
| 49 | `review-work-p5-open-reviews-fresh-census-s24` (10:09) | 41,836 B | superseded by the s25 census |
| 50 | `review-p5-snapshot-final-integrity-fix-s24` (09:06) | 18,238 B | historical drift table |
| 51–76 | remaining older rows in §7 | — | unchanged |

---

## 7. Full open set (67) with artifact state

**s25 (25):** `work-p5-open-review-census-s25` 15,743 B · `work-p5-index-refresh-s25` 9,055 B ·
`work-p5-evidence-tree-s25` 5,570 B · `work-p5-c7-status-s25` 1,155 B · `work-p5-c4-recheck-s25`
8,188 B · `work-p5-c5-determinism-s25` 5,237 B · `work-p5-c8-status-s25` 9,152 B ·
`work-p5-c2-inventory-s25` 8,165 B · `work-p5-c1-golden-check-s25` 5,162 B · `work-p5-c1-inputs-s25`
9,209 B · `work-p5-c9-c10-c11-c15-recheck-s25` 5,110 B · `work-p5-c10-c15-status-s25` 4,962 B ·
`work-p5-c11-conditional-check-s25` 5,861 B · `work-p5-c12-status-s25` 11,286 B ·
`work-p5-c12-versions-s25` 1,238 B · `work-p5-c12-raw-log-audit-s25` 2,418 B ·
`work-p5-c13-artifact-names-s25` 4,417 B · `work-p5-c13-workflow-audit-s25` 1,805 B ·
`work-p5-c14-cli-contract-s25` 5,699 B · `work-p5-c14-fixture-census-s25` 8,418 B ·
`work-p5-c14-round-consistency-s25` 3,456 B · `work-p5-c16-preservation-check-s25` 7,850 B ·
`work-p5-c16-ecc-probe-s25` 8,388 B · `work-p5-c16-completion-sections-s25` 8,897 B ·
`work-p5-c16-user-brief-status-s25` 7,978 B.

**older (46, all still on disk):** `review-p5-evidence-c123-s23`
2,831 B · `review-p5-c4-c7-mapping-s23` 4,983 B · `INDEX.md` 8,095 B (four CRs: untracked-classification
s23, index-audit s24, index-update-proposal-a7cccead s24, index-update-proposal-retry s24) ·
`c12-rust-verification-loop.txt` 6,875 B · `c2-byte-parity-s24.txt` 4,249 B (two CRs) ·
`work-p5-c13-status-s24` 8,289 B · `local-evidence.md` 17,082 B · `c1-goldens-check-s24.txt` 1,264 B ·
`work-p5-gap-table-s24` 16,989 B · `c16-divergence-review.md` 15,496 B (two CRs) ·
`work-p5-c3-pairing-recheck-s24` 10,205 B · `work-p5-c1-snapshot-evidence-s24` 837 B ·
`work-p5-snapshot-final-integrity-fix-s24` 18,238 B · `phase5-ci-capture-recipe-fix-s24` 27,262 B ·
`work-p5-index-update-proposal-s24` 23,123 B · `review-p6-readiness-gate-table-s24` 1,873 B ·
`work-p5-c9-c10-c15-status-s24` 6,397 B · `work-p5-evidence-header-audit-final-s24` 14,989 B ·
`work-p5-c16-truncation-context-s24` 7,205 B · `work-p5-c16-manual-sync-s24` 5,450 B ·
`work-p5-index-root-inventory-check-s24` 8,091 B · `work-p5-c11-interpretation-crosscheck-s24` 4,998 B ·
`work-p5-evidence-header-audit-final-fix-s24` 12,772 B · `work-p5-c16-crosscheck-audit-s24` 7,703 B ·
`work-p5-c16-evidence-roster-s24` 20,073 B · `work-p5-open-reviews-fresh-census-s24` 41,836 B ·
`work-p5-c16-truncation-repair-plan-fix-s24` 24,357 B · `work-p5-c12-doc-link-check-s24` 3,564 B ·
`work-p5-c16-manual-sync-fix-verify-s24` 10,150 B · `work-p5-c12-replayability-recheck-s24` 6,304 B ·
`work-p5-evidence-workflow-env-check-s24` 5,417 B · `work-p5-c16-d3ecc-decision-scope-s24` 10,779 B ·
`work-p5-c14-hash-crosscheck-s24` 3,774 B · `work-p5-c13-capture-acceptance-fix2-s24` 8,035 B ·
`work-p5-c16-user-brief-s24` 3,218 B · `work-p5-c12-replayability-recheck-fix-s24` 10,132 B ·
`work-p5-c13-ci-capture-runbook-verify-s24` 5,790 B · `work-p5-c14-fixture-hash-final-census-s24` 4,837 B ·
`work-p5-c14-hash-fix-verify-prep-s24` 12,958 B · `work-p5-c14-hash-crosscheck-fix-s24` 14,379 B ·
`work-p5-c12-replayability-recheck-fix-prep-s24` 3,746 B.

**Closed (1):** `review-p5-c13-script-draft-s23` — its fix artifact was approved by
`review-p5-c13-script-draft-fix-s23` (`**Verdict: APPROVED**`, 04:08), which states it reviewed the
updated draft. Four other CRs that a looser scan would call closed
(`review-p5-c1-c2-rerun-s23`, `review-p5-c12-finish-s24`, `review-p5-final-evidence-citation-check-s24`,
`review-p5-index-update-proposal-fix-s24`) are **not** closed: the later APPROVED reviews merely mention
their artifacts in passing.

**No resolvable target (38):** these CRs (mostly s23/s24 evidence-bundle reviews such as
`review-p5-evidence-c123-s23`, `review-p5-rerun-checklist-s23`, `review-p5-c8-ready-check-s23`,
`review-p5-c13-status-s24`, `review-p5-c16-crosscheck-s24`) name no single artifact of record. They
cannot be "closed" by editing one file; they are superseded by the s25 reports above or are obsolete.
One of them, `review-p5-c11-test-evidence-s24`, is already void: it returned BLOCKED because the file
did not exist, and the file was created five minutes later.

---

## 8. Non-P5 context (not in this list)

254 CR reviews exist corpus-wide; the 144 non-P5 ones are Phase 3/4/6 and P6 reviews (e.g. the six
open Phase 6 C5/C6 checklist CRs). They are out of scope here and are covered by
`plans/work-p6-c5-prereqs-s26.md` and `plans/work-p6-c6-gaps-s26.md` where relevant.

---

## 9. Ordering rationale in one paragraph

Waves 1–2 come first because they are cheap, share one root cause (stale `64fae9b` evidence presented
as current `e1b9066` fact), and the s25 reports are the artifacts other workers are about to cite.
Wave 3 (C12) is next because it is the only criterion whose transcript is PASS but which has **no**
criterion-level approval; the documents around it are worthless until a reviewer signs the transcript.
Wave 4 (C13/C14/C16) is substantive but partly blocked on things no report edit can supply (a green CI
run for C13, D5 authority for C16). Wave 5 and 6 are historical hygiene. The two items that no
document can fix — the C13 CI evidence and the C16 D5 completion — are tracked in
`plans/work-p5-evidence-map-s26.md` and `plans/work-p5-c13-ci-status-s26.md`.

---

## 10. Read-only statement

Only `plans/work-p5-fix-triage-s26.md` was created. No other file was written or modified; no Git
mutation, no test, no benchmark, no network. Sizes, timestamps, verdicts and counts are scoped to
2026-12-17T13:48–14:05Z on a concurrently edited worktree; 411 reviews and 110 P5 CRs were present at
capture and new reviews may have appeared since.

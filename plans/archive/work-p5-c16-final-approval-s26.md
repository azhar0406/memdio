# P5 C16 — pending status and approval blockers (s26)

**Task:** summarize criterion 16's pending status and its approval blockers, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, evidence, plan,
decision, companion or review file was edited, created, moved or deleted; no Git mutation; no test,
build or benchmark; no network.
**Capture:** 2026-12-17T14:45–14:52Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `idx :N` =
`phase5-results/INDEX.md`; `ev` = `phase5-results/c16-divergence-review.md`; `led` =
`plans/phase5-exception-ledger.md`; `opt` = `plans/work-p5-c16-unblock-options-s26.md`;
`ls26` = `plans/work-p5-c16-latest-state-s26.md`; `ap` = `plans/work-p5-c16-approval-status-s26.md`.

---

## 0. Bottom line

**Criterion 16 is PENDING and BLOCKED — not PASS, not FAIL — and it has no approval to bind.**
Its evidence of record exists and is tracked, but it is **truncated mid-sentence inside deviation
D5**: no D5 analysis, no final D1–D5 register, no overall verdict. Only plan/scope documents carry
APPROVED verdicts; no review approves the evidence file as complete, `decisions.md` contains no
C16/ECC exception entry, and the outstanding choices (O1 vs O2 vs defer, D3/D4/D5 classification,
the gated companion) are user-only.

| Question | Answer | Citation |
|---|---|---|
| Criterion text | "No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**" | `exit :20` |
| INDEX status | **PENDING** — "Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land."; C16 also listed among "entirely missing" | `idx :26,50` |
| Evidence of record | `ev` — 15,496 B, 243 terminated lines + 1 unterminated line (content ends `#[`), sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, tracked blob `5c94186…`, commit `dfdef82`, mtime 04:28:24Z | `stat`/`wc`/`sha256sum`/`git`; `ls26 :39` |
| Why it cannot be bound | **Truncated**: D5 heading at `ev :242`, blank `:243`, fragment `:244`; header records the older HEAD `c1ec536`; no overall verdict | `ev :2,242–244`; `ls26 :40–41` |
| Deviations | D1 `:38` and D1′ `:76` UNDOCUMENTED-DEVIATION; **D2 APPROVED (N1)** `:80`; D3 `:110` OPEN (blocks C16); D3-ECC OPEN; D4 `:178` severe, historical claim unverified; **D5 UNCLASSIFIED** `:242` | `ev`; `ls26 :44` |
| Exception ledger | Rows **E1–E5 only**, none C16/ECC; "No exception entries have been recorded for any open deviation" | `led :9–13,19` |
| `decisions.md` | **0** word-bounded matches for `C16`, `E7`, `E8` | live `grep` |
| Companion | **None** in `phase5-results/`; drafts live under `plans/`; draft review CHANGES_REQUESTED 10:37:40Z; the 45,572 B draft fix is unreviewed | `ls26 :42`; §5 |
| Review census | **27 C16 reviews: 8 APPROVED, 19 CHANGES_REQUESTED, 0 BLOCKED**; newest verdict CR 14:12:23Z | §4 |
| Deciding party | **User** — U1–U6 rulings plus a supervisor evidence-register gate (U7) | §6 |

---

## 1. What criterion 16 requires

`exit :20` has two conjuncts: (a) a recorded manual code-path review, and (b) an approved
`decisions.md` entry for **every** intentional deviation, recorded in Phase 5 evidence. The ledger
restates the rule: "No exception may be recorded unless the user approves. An open deviation with
no user-approved `decisions.md` entry blocks exit (§16)" (`led :5`). The criterion is explicitly
local-only — no CI run is needed — so its blocker is documentary and adjudicative, not
infrastructural.

## 2. The evidence of record

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` (the only `phase5-results/c16-*` file) |
| Size / lines | 15,496 B; `wc -l` 243, with an unterminated final line → 244 content lines |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git | tracked, blob `5c941869a5bed11544ccabb68090d2b9f5bef388`, committed `dfdef82` (08:28:07 +0000), clean |
| mtime | 2026-12-17T04:28:24Z |
| Header | creation-time HEAD `c1ec536` — an older commit than live `e1b9066` (`ev :2`) |
| Deviation register | D1 `:38` UNDOCUMENTED-DEVIATION; D1′ `:76`; D2 `:80` **APPROVED (N1)**; D3 `:110`; D4 `:178`; D5 `:242` heading only |
| End state | ends inside §D5 with `` `#[ `` — no D5 analysis, no consolidated register, no overall verdict |

Because D5 is unclassified and the register is incomplete, the file cannot satisfy conjunct (b)
even before the decision question: the review does not yet enumerate every deviation, and the
missing ones are exactly the ones that need rulings.

## 3. Approval bindings — nothing binds the criterion

No review approves `ev` as complete, and no review certifies criterion 16. The 8 APPROVED C16
reviews approve plan, scope or brief documents only:

| # | mtime (UTC) | Review | Size | What it binds |
|---|---|---|---|---|
| 1 | 09:05:46 | `review-p5-c16-truncation-audit-s24.md:3` | 1,535 B | the truncation audit (a finding, not a closure) |
| 2 | 09:14:00 | `review-p5-c16-completion-plan-s24.md:3` | 4,272 B | the completion **plan** |
| 3 | 09:28:15 | `review-p5-c16-decision-options-s24.md:3` | 2,394 B | the **decision options** frame |
| 4 | 10:11:56 | `review-work-p5-c16-truncation-status-note-s24.md:3` | 2,063 B | a truncation **status note** |
| 5 | 10:28:45 | `review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:3` | 2,645 B | the D3-ECC **decision scope** |
| 6 | 13:38:25 | `review-work-p5-c16-ecc-probe-replay-s26.md:3` | 1,737 B | a probe **replay** record |
| 7 | 13:58:29 | `review-work-p5-c16-user-brief-status-fix-s25.md:3` | 3,834 B | the user-brief status fix |
| 8 | 13:58:48 | `review-work-p5-c16-user-brief-verify-s26.md:3` | 2,861 B | the user-brief verification |

Every one of them is an approval of a subordinate deliverable. None names `ev` as an approved
record of the criterion, and the approval-status document states the same conclusion explicitly
(`ap :57`: "**NOT APPROVED** … **n/a** (nothing to bind)").

## 4. Latest review verdicts (criterion-16 census)

Scope: `plans/review-*c16*.md` — 27 files.

| Grouping | Count |
|---|---|
| APPROVED | 8 (listed in §3) |
| CHANGES_REQUESTED | 19 |
| BLOCKED | 0 |
| **Total** | **27** |

**Newest verdict:** CHANGES_REQUESTED, `plans/review-work-p5-c16-ecc-probe-fix-s25.md:3`
(14:12:23Z, 1,965 B), on `plans/work-p5-c16-ecc-probe-fix-s25.md` (8,440 B, 13:14:52Z), with three
required changes: correct the fallback partial-block mechanism (`:80`), limit claims to what the
probe actually measures (`:76,82–84`), and correct a verbatim-output label with trailing
whitespace (`:19–42`).

**Runner-up:** CHANGES_REQUESTED, `plans/review-work-p5-c16-preservation-check-fix-s25.md:3`
(14:05:18Z, 3,069 B).

**Newest APPROVED:** `plans/review-work-p5-c16-user-brief-verify-s26.md:3` (13:58:48Z) — a brief
verification, not a criterion approval. The s26 documents that carry the substantive state —
`ls26` (35,429 B, 14:04:59Z), `ap` (18,779 B, 14:20:58Z), `plans/work-p5-c16-latest-check-s26.md`
(11,566 B, 14:27:45Z) — are **unreviewed**.

## 5. The gated companion

The completion plan requires a companion document that carries the consolidated register and the
user rulings. Today:

- **no** `*completion*` or `*companion*` file exists under `phase5-results/` (`ls26 :42`);
- the draft lives in `plans/` (`phase5-c16-truncation-companion-draft-s24.md`, 37,000 B,
  10:30:53Z) and its review is **CHANGES_REQUESTED**
  (`plans/review-phase5-c16-truncation-companion-draft-s24.md:3`, 10:37:40Z, 2,198 B);
- a 45,572 B draft **fix** exists (`plans/phase5-c16-truncation-companion-draft-fix-s24.md`,
  11:38:43Z) with **no review**;
- a short `phase5-c16-truncation-companion-draft-fix-s24-report.md` (2,966 B, 11:38:57Z) also has
  no review.

So the companion is neither approved nor even present in the evidence tree — the second conjunct's
delivery vehicle does not yet exist where the criterion expects it.

## 6. The approval blockers (user and supervisor decisions)

`opt` lays out the decision map; nothing in it is decided.

| ID | Decision | Options | Owner |
|---|---|---|---|
| U1 | C16 / D3-ECC route (`opt :66`) | **O1** fix the Rust fallback to match native; **O2** record a user-approved exception; **defer**; or a reviewed no-divergence finding | **USER** |
| U2 | If O1: sub-choice (`opt :82–90`) | `O1-s` strip-only (length only, correction capability still differs) vs `O1-c` add correction (must re-verify rejection/boundary behaviour) | **USER** |
| U3 | If O2: exception scope (`opt :111–124`) | `O2-core` (fallback `ecc_decode` only) vs `O2-extended` (also D3 and/or D5, each named and evidenced) vs `O2-declined` | **USER vote** |
| U4 | D3 — corrupt trailing-partial-block boundary (`opt :134`) | classification / repair route | **USER** |
| U5 | D4 — historical silent-substitution claim (`opt :152`) | verify or withdraw; the historical claim is currently unverified | **USER** |
| U6 | D5 — export/surface asymmetry (`opt :168`) | classify the PyO3-export gap | **USER** |
| U7 | Evidence-register gate (`opt :191`) | accept the register form before the companion is written | **SUPERVISOR** |

Supporting facts: `decisions.md` has **0** word-bounded matches for `C16`, `E7` and `E8` (live
`grep`), so no ruling exists to cite; the ledger has **no** C16/ECC row (`led :9–13`); and the
outstanding items are recorded as "D3-ECC OPEN, blocks C16; D3 OPEN; D4 unverified; D5 UNCLASSIFIED;
D1 open reconciliation; D2 approved (N1)" (`ls26 :44`).

## 7. What would close C16

1. **User rulings U1–U6** (with the O1-vs-O2 disposition and, if O2, its scope), recorded in
   `decisions.md` with ids the criterion can cite.
2. **A completed evidence record**: the truncation repaired, D5 analysed and classified, the full
   D1–D5 register closed, and an overall verdict — regenerated against the current HEAD rather than
   the stale `c1ec536` header.
3. **A reviewed companion** in `phase5-results/` that carries the register and the rulings, with the
   pending draft-fix review delivered.
4. **U7** supervisor acceptance of the register form.
5. Then an APPROVED review that names the final evidence/companion (path, size, hash) and certifies
   criterion 16 — which does not exist today.

Nothing in this report decides any of those items, and no verdict was created here; every verdict
quoted is read from the review's own verdict line.

## 8. Read-only statement

No file other than this report was written; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git ls-files -s`, `git log -1 --format`,
`git status`, `sed`, `nl`, `grep`, `ls` and `date -u`. Caveats: (a) the worktree is shared, so
mtimes and untracked counts are capture-bound; (b) the evidence truncation is a byte fact verified
at capture, and the file is clean against `dfdef82`; (c) the verdict census is capture-bound at
14:45–14:52Z.

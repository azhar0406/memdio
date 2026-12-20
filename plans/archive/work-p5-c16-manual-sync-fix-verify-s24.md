# P5 C16 manual-sync fix — verification (s24)

**Task:** read `plans/work-p5-c16-manual-sync-fix-s24.md` and
`plans/review-work-p5-c16-manual-sync-s24.md`; verify read-only the 3 RCs (D1–D5 accurate citations
including D2; D3 vs D3-ECC / D5 distinction; removal of the prescribed E6 approval).

**Mode:** READ-ONLY. No source, evidence, review, `decisions.md`, ledger, or Git file was modified;
only this report was written. No test, build, benchmark, or GitHub call. Verification time
`2026-12-17T10:10:52Z`.

## 0. BLOCKING FINDING — the fix artifact does not exist

`plans/work-p5-c16-manual-sync-fix-s24.md` is **absent**: it is not at the expected path, is not
tracked in Git, and a `find` over the whole worktree returned no copy. The only manual-sync files
present are `plans/work-p5-c16-manual-sync-s24.md` (the 36-line original that the review rejected) and
`plans/review-work-p5-c16-manual-sync-s24.md` (13 lines, **CHANGES_REQUESTED**).

Consequence: there is no fixed artifact to verify. The three RCs below are therefore **NOT VERIFIED
AS APPLIED** — nothing was written to satisfy them. This report instead does two useful read-only
things: (a) confirms against source material that the review's three RCs are each well-founded and
states precisely what a fix must contain, and (b) records that the original work file still carries
every defect the review flagged. No `cao-ctl report ... approved` is warranted while the fix is absent.

---

## 1. RC1 — D1–D5 comparison with accurate citations, an included D2 row, and correct review status

**Verdict on RC1: NOT MET (no fix); review finding CONFIRMED as valid.**

The original `work-p5-c16-manual-sync-s24.md:5–20` is defective in exactly the ways the review
describes:

- **Mis-cited crosscheck lines.** Its row attributes to `work-p5-c16-crosscheck-s24.md` "L374 'Why
  D3 is the Only Critical Risk'; L377 D1 retracted; L380 D4 pre-H8; L385 D5 intentional". Read live,
  `:374–383` are the **"To mitigate the critical risk of D3"** steps (add E6, document, update ledger,
  re-run C16); `:385` is "### Future Steps"; `:387` is "User must approve D3 as an approved exception".
  None of those are the claimed D1/D4/D5 quotations — the line numbers are wrong.
- **No D2 row.** The manual-sync table and both inconsistency tables (D1, D3, D4, D5, Decisions.md)
  contain no D2 row at all. RC1 requires adding one.
- **D3 misattributed.** The original says "manual calls D3 UNDOCUMENTED-DEVIATION severe, open, blocks
  C16" and treats that as conflicting with the disposition fix. But the source manual review
  (`work-p5-c16-manual-review-s24.md:29`, F3) explicitly says D3 is **"Documented as
  behaviour-equivalent: both reject via the identical zlib gate… the heading is stale"**; `:9` says
  D3 is an "unresolved 'severe'" *finding in the stale evidence record*, not the manual reviewer's own
  conclusion. The sources agree more than the sync table allows.
- **D5 misattributed.** The original says "manual: Intentional design choice, not forbidden" and
  "no conflict — all agree D5 is an asymmetry/definitions-only". But the manual review F5
  (`:31`) says the heading "should be corrected to 'not a deviation'" and that D5 is a non-shipped-
  path helper — nuanced, not a flat "intentional" claim.
- **Crosscheck review status omitted.** The original never identifies `review-p5-c16-crosscheck-s24.md`
  as **CHANGES_REQUESTED** (it is). That review's RC1 (D3 control flow), RC3 (D5 scope, H8 ledger),
  RC4 (D2 numbers) are the caveats RC1 wants surfaced.

**What a compliant fix must do:** rebuild the D1–D5 table from the actual lines; add a D2 row with
corrected numbers (approved plan §3 / crosscheck RC4: Python 960 @ 48 kHz → **481 bins @ 50 Hz** at
`__init__.py:323`; Rust pad to pow2 ≥ 4×960 = **4096** → **2049 bins @ 11.71875 Hz** at
`dsp.rs:204–222`; the "480/1024/46.875 Hz" figures are wrong); separate the old primary review's
D1/D4 retractions/rescissions from the disposition fix's residual reconciliation requirement; treat
consistent open/documentation statements as agreement, not conflict; and label the crosscheck review
CHANGES_REQUESTED with its D3/D5/H8 caveats.

---

## 2. RC2 — correct D3 vs D3-ECC and D5, retain C16 PENDING without a sole-exception claim

**Verdict on RC2: NOT MET (no fix); review finding CONFIRMED as valid.**

- **D3 vs D3-ECC.** The original collapses D3 into one "undocumented severe" item and attributes a
  "missing decisions.md entry" as the blocker. The disposition fix draws a real distinction that the
  original omits (`work-p5-c16-deviation-disposition-fix-s24.md:205–207`):
  - D3 (corrupt partial-block `Err` arm) — "Unchanged: same-surface confirmation still required; N2
    is not approval" (`:206`).
  - **D3-ECC (new, demonstrated)** — "OPEN, blocks C16 — valid partial-codeword length divergence +
    correction-semantics divergence; fix or explicit ruling; **source-matched rebuild before
    attributing to frozen source**" (`:207`). The fix §1 (`:45–46`) states the required `maturin build`
    from `dfdef82e` with the new `.so` hash **has not been run**.
  A compliant fix must carry this separation and the unproven/outcome-vs-observation caveat; the
  crosscheck review RC1 adds that neither "both do not attempt correction" nor "Python appends
  trailing partial verbatim" is accurate, and that no asserted different `Ok(String)` follows without
  a valid same-input example.
- **D5 not unanimously outside C16.** The original asserts "No conflict — all agree D5 is an
  asymmetry/definitions-only, not a criterion violation" and "D5 out-of-scope export declaration".
  The disposition fix §4 (`:183–200`) is more cautious: the "tested" claim overstates evidence (the
  tests are **definitions**, no executed run cited), closing requires exact helper-pair output
  equivalence plus a decision that the names are internal/harness interfaces; the decision-options
  doc keeps D5 a separate open item (`:39`). D5 is therefore **not settled as out-of-C16**.
- **C16 not solely blocked by a missing exception.** The original's Verdict says the only blocker is
  "the missing approved `decisions.md` entry for D3 (critical risk)". The crosscheck review RC2
  explicitly rejects this: three distinct resolutions exist (corrective parity fix + verification;
  reviewed finding of no divergence; separately user-approved exception). A compliant fix must retain
  C16 **PENDING/BLOCKED** while explaining D3/D3-ECC and D5 openness without naming a missing
  exception as the single blocker.

---

## 3. RC3 — remove the prescribed E6 approval and destructive rewrite

**Verdict on RC3: NOT MET (no fix); review finding CONFIRMED as valid.**

The original `work-p5-c16-manual-sync-s24.md` ends with five "Required actions" that are exactly what
the review says to remove:
1. "Add **E6** approved entry in `decisions.md` for D3 … APPROVED/N2 … user vote ID TBD".
2. "Reconcile D1: decide keep/remove from active count".
3. "Update `phase5-exception-ledger.md` to reflect D3 approval".
4. "**Rewrite** Phase 5 evidence (`phase5-results/c16-divergence-review.md`) at current HEAD without
   retractions/stale headings".
5. "Re-run criterion 16 verification after adding the entry".

Read-only source checks confirm each is an overreach:
- The E6 prescription is lifted from the **crosscheck**, whose own review is CHANGES_REQUESTED and
  whose RC2 says do not pre-authorize an exception. The disposition fix row `:205–207` that the
  original cites as demanding E6 actually says D3 is OPEN, fix *or explicit ruling*, with a
  source-matched rebuild — no pre-filled approval. `decisions.md` has no E6 and no pre-authorized
  exception (Ruling A; the manual review `:9` says "there is no exception entry at all, by design").
- The destructive rewrite contradicts the approved completion plan and repair fix: the truncated
  primary review must be **preserved byte-exact** (`f8c77bdc…`, 15,496 B) and any completion is a
  separate companion written only under explicit authorization (completion plan `:147–150`;
  repair fix `:85–102,370–379`). The original's "rewrite … at current HEAD" must be replaced with a
  reference to the approved companion plan, write subject to separate authorization.
- The generic "re-run C16 after adding the entry" must be replaced by **precise conditional
  verification gates** (source-matched rebuild + probe + new `.so` hash for D3-ECC; helper-pair
  equivalence + recorded run for D5; independent reviewer finding for D3) rather than a blanket rerun.

A compliant fix must preserve all three distinct routes (corrective fix / reviewed no-divergence /
user-approved exception) without choosing, ranking, or prefilling one; must not direct a
`decisions.md` or ledger edit; must keep the truncated review as evidence; and must reference the
approved companion completion plan with authorization caveat.

---

## 4. Summary and conclusion

| RC | Review requires | Fix present? | Review finding valid? |
|---|---|---|---|
| 1 | Accurate D1–D5 citations incl. a D2 row; correct crosscheck status (CHANGES_REQUESTED) | **No fix file** | **Yes** — original mis-cites `:374–387`, omits D2, mislabels D3/D5, omits review status |
| 2 | D3 vs D3-ECC distinction; D5 not unanimously out-of-C16; C16 PENDING not sole-exception | **No fix file** | **Yes** — original omits D3-ECC/rebuild caveat and treats D5 as settled/exception as sole blocker |
| 3 | Remove prescribed E6 approval + destructive rewrite; keep three routes; conditional gates | **No fix file** | **Yes** — original's Required actions 1–5 prescribe E6, ledger edit, rewrite, and generic rerun |

All three RCs are well-founded against live source material, but the fix artifact that should address
them does not exist, so **none can be verified as applied**. The original `work-p5-c16-manual-sync-s24.md`
still contains every flagged defect. C16 remains **PENDING/BLOCKED**; no exception is authorized.
Read-only; no edits, tests, benchmarks, or GitHub.

---

*Prepared for P5-C16-MANUAL-SYNC-FIX-VERIFY (s24). Read-only; no benchmark.*

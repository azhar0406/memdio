# Review — P6 C3 live inventory final (developer a7cccead, retry), s24

**Verdict: CHANGES_REQUESTED.** The fresh census is accurate, self-consistent, and its embedded
script reproduces — but three internal cross-references point to a section that does not exist
(§6; the script is in §4). One-line fix; everything else verifies.

## The census verifies

- **The script runs clean** (I re-ran the §4 script at 08:48Z: 606 top-level entries / 605 files /
  604 md — drift +85 since the 08:17:40Z snapshot, exactly the behaviour the file predicts with
  "counts drift; re-run before any decision").
- **All §1 arithmetic checks out:** 521 = 520 files + 1 dir; 520 = 519 md + 1 non-md (the tracked
  `.tmp-d10-plans-state.json`); 519 = 189 tracked + 330 untracked; 520 = 190 + 330 (the 190th
  tracked file is the JSON); 507 = 181 + 326; 519 − 507 = 12 live; 224 = 99 + 125; 156 = 0 + 156.
- **The 12-file live set matches exactly** (9 explicit exclusions + `stale-claims-*` +
  `readme-link-check-*` patterns → the same 12 names the file lists) ✓.
- **Pairing reconciles:** 224 reviews = 69 paired + 155 orphan; 156 works = 69 paired + 87
  orphan ✓. The dangling reference is stable across time: `review-phase6-merge-map-fix5-s24.md`
  exists, its `work-` partner is absent ✓.
- **All ten sample files verify:** the five orphan reviews exist without `work-` partners; the
  five orphan works exist ✓.
- **Archive:** 1 entry (`CONSOLIDATION-SUMMARY.md`), 0 collisions in both scopes ✓.
- **Composition:** 224 + 156 + 48 + 62 + 17 = 507 ✓.
- **Vocabulary / authorization claims** match `work-p6-c3-recount-fix-s24.md` §2 (L69–77:
  KEEP LIVE / ARCHIVE CANDIDATE / DEFER-USER-GATED, "none is approved today", the old filter is a
  census aid, every unresolved file held) and that fix is APPROVED ✓ — the "no approval / no
  moves" framing is correct.
- **Historical comparisons verify:** the recount fix's 427→429 (07:45–07:46Z) and its review's
  469 md / 280 untracked (07:59Z) are quoted correctly and labelled historical ✓.
- **Drift/self-exclusion is honest:** the 331-untracked follow-up is plausible for the instant;
  the file excludes itself from its own snapshot; HEAD `64fae9b` was true at capture (`dfdef82`
  landed 08:28:07Z, after). The `prep §2.1` references are correct (prep L30–32) ✓.

## The one defect

- **Three stale `§6` cross-references** — L18 "re-run the script in §6 before any decision",
  L70 "regenerate with §6", L92 "using the script in §6" — while the file has only §1–§5 and the
  script lives in **§4**. Fix: `§6` → `§4` (three occurrences). Same class as earlier reviews that
  flagged a citation pointing at a nonexistent target.

## Minor notes (non-blocking)

1. The §1 table's "Tracked / untracked among `plans/*.md`" row is the most drift-sensitive
   measure (the index grew 189→587 tracked within the hour via checkpoint commits); a one-line
   "tracked = git index at capture" note would help future readers.
2. §2's pairing method paragraph is good; the sample lists are correctly marked "not exhaustive".

*Read-only review: the embedded script re-run once, arithmetic re-checked, samples and the
dangling ref verified, recount-fix §2 re-read; no edits, no git mutations.*

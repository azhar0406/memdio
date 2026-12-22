# P5/P6 s24–s25 APPROVED-review ledger (s26) — FIX

**Task:** resolve the four required changes in `plans/review-work-p5-approvals-ledger-s26.md` (CHANGES_REQUESTED) against `plans/work-p5-approvals-ledger-s26.md` (not modified).
**Mode:** READ-ONLY. No review, artifact, source, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), cutoff 2026-12-17T13:10:24Z (the s26 ledger's scan cutoff).

## 0. Corrections made

| RC | Defect in the s26 ledger | Correction |
|---|---|---|
| 1 | Older mtime treated as reviewed-byte identity | Renamed to "mtime-order" and bounded (§1); two known version mismatches flagged |
| 2 | 8 seed-flagged mappings promoted to "fix2 + independent" with no recorded evidence | Carried forward as flagged; basis summary recalculated (§2) |
| 3 | A higher-numbered file called "superseded by" | Relabelled "later candidate"; supersession only where declared (§3) |
| 4 | Census described as historical fact | Labelled an mtime reconstruction at scan time (§4) |

## 1. Approval/version identity is bounded, not proven

The s26 ledger's "current = artifact not written after the review" only measures **mtime order**. It does not show that the artifact on disk is the byte version the review read. Two counter-examples exist in the same ledger:

| Artifact | Lines the review reports | Lines on disk now | Evidence |
|---|---:|---:|---|
| `plans/work-p5-c16-decision-options-s24.md` | 134 | 205 (`wc -l`; 206 lines when the unterminated last line counts) | `plans/review-work-p5-c16-decision-options-s24.md` |
| `plans/work-p5-c16-truncation-audit-s24.md` | 123 | 140 (141 with the last line) | `plans/review-p5-c16-truncation-audit-s24.md:4` ("(123 lines)") |

Neither artifact was written after its review by mtime, yet both are larger than what the review describes. Changed/restored mtimes, in-place rewrites that kept an old mtime, or partial reads by the review can all explain this; the live tree cannot decide which. **Approval identity for these rows is UNKNOWN**, and the mtime condition must not be read as "still the approved version". Rows with a recorded reviewed hash in the fix2 ledger or a review header quoting a hash keep their identity; the rest are "mtime-current, identity unverified".

## 2. Mapping confidence: the seed flags are carried forward

`plans/work-p5-s24-approved-ledger-fix2-s24.md:216–225` labels 7 mappings filename-only and 1 predecessor-chain-only. The s26 ledger labels all 8 "fix2 + independent", but records no independent content evidence for them. The 8 rows:

`review-phase6-c2-vote-prep-fix-s24`, `review-p6-link-baseline-recheck-s24`, `review-p5-deferrals-note-s24`, `review-p6-c3-recount-fix-s24`, `review-p6-c2-q2-final-note-s24`, `review-p5-ci-capture-filenames-s24`, `review-p6-c2-q1-final-note-s24`, `review-phase6-c5-contingency-audit-fix2-s24`.

Spot-check: these review bodies discuss their subject but do not print the artifact path (e.g. the vote-prep and recount reviews cite no same-stem artifact). Without a per-row citation or hash comparison, they stay **flagged**, as in the seed ledger.

Revised basis summary (still 77 rows):

| Mapping basis | Rows |
|---|---:|
| fix2 + independent (content evidence recorded) | 41 |
| flagged: filename only / predecessor chain | 22 |
| header Reviewed: | 6 |
| fix2 only | 4 |
| fix2 (auto differed) | 3 |
| body citation | 1 |
| **Total** | **77** |

(14 filename-only rows were already flagged in s26; 8 seed-flagged rows were wrongly promoted and are now returned: 14 + 8 = 22; 49 − 8 = 41.)

## 3. Supersession: later candidates, not proven replacements

The 7 "superseded/refreshed" rows are relabelled **later candidate**: a higher fix number or an s25 refresh on disk shows a newer file, not that it replaces the approved artifact. Replacement is confirmed only where a successor or governing decision says so. Example: `review-phase6-c7-deferred-plan-fix-s24` lists three successors (`fix2`–`fix4`); the ledger gave no evidence which (if any) supersedes. Historical approval of the reviewed artifact stays valid until a declared replacement.

## 4. The census is an mtime reconstruction

The counts (249 = 225 s24 + 24 s25; 77 APPROVED, 171 CHANGES_REQUESTED, 1 BLOCKED) are computed from **present files filtered by present mtimes and present verdict text**. A rewrite, a `touch`-restored mtime, or a deleted review changes the reconstructed past. The 230 → 249 growth and 56 → 77 approval growth are therefore **reconstructions at scan time**, not a saved record of the set at earlier cutoffs, and monotonic arrival is not proven. The arithmetic reproduces (77 + 171 + 1 = 249), and all 77 listed paths exist with the shown mtimes.

## 5. Verdict

The ledger's arithmetic and path/mtime listings reproduce, but its identity, confidence and supersession labels were overstated. With §1–§4 applied: 41 rows content-verified, 22 flagged, 7 later candidates, and the approved-version identity of the mtime-current rows is unverified.

## 6. Commands used (read-only)

```bash
wc -l plans/work-p5-c16-decision-options-s24.md plans/work-p5-c16-truncation-audit-s24.md
grep -n '123' plans/review-p5-c16-truncation-audit-s24.md
sed -n '210,230p' plans/work-p5-s24-approved-ledger-fix2-s24.md
grep -F '| <review-name>' plans/work-p5-approvals-ledger-s26.md
grep -F '| filename only — flagged |' plans/work-p5-approvals-ledger-s26.md
```

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-approvals-ledger-fix-s26.md` | created (this report) |

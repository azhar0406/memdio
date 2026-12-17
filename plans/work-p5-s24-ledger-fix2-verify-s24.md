# P5 s24 approved-review ledger, FIX2 verification (s24)

**Task:** verify `plans/work-p5-s24-approved-ledger-fix2-s24.md` (346 lines) and its source review
`plans/review-p5-s24-approved-ledger-fix-s24.md` (CHANGES_REQUESTED, 09:47:46Z): census arithmetic,
approval-mapping completeness, supersession semantics, against live review files.
**Mode:** READ-ONLY. This file is the only write.
**Capture:** 2026-12-17T10:1xZ · branch `phase5-parity` · HEAD moving.

## 1. Census arithmetic

Ran the fix2 §1.4 filter verbatim with `CUT=2026-12-17T09:35:19Z`:

```
files=154 {'APPROVED': 56, 'CHANGES_REQUESTED': 97, 'BLOCKED': 1, 'NO VERDICT': 0} sum_ok=True
```

| Check | fix2 claim | Live reproduction | Verdict |
|---|---|---|---|
| Total at 09:35:19Z | 154 | 154 | ✅ |
| 56 + 97 + 1 | 154 (the 155 is withdrawn) | 154 | ✅ |
| 56 − 40 | 16 (not 18) | pure subtraction | ✅ |
| Sum invariant | `n == sum(c.values())` | True | ✅ |

The withdrawn 155 is correctly labelled unreproducible; the reconstruction label and the mtime
caveat are present.

## 2. Approval mapping completeness

Parsed the 56 mapping rows of §2.2 and resolved each review and artifact path live:

| Check | Result |
|---|---|
| Mapping rows | **56** |
| Review paths that exist | 56 / 56 |
| Artifact paths that exist | 56 / 56 (0 ABSENT) |
| Review mtime ≤ 09:35:19Z cutoff | 56 / 56 (consistent with the census of 56 approvals) |
| Artifact newer than its review | **0** |
| Rows flagged as non-content-verified | 8 declared (7 filename-only + 1 predecessor chain), not hidden |

The basis classes (header `Reviewed:` 19, content 17, filename+body 6, filename+content 3, title+
content 2, artifact header 1, flagged 8) sum to 56. The two evidence-file approvals and the trap
cases (c1 execution checklist, c14 command check) were spot-checked and resolve as stated.

## 3. Supersession semantics

- C6: `work-phase6-c6-test-matrix-fix2-s24.md:8` does say it **supersedes** `…-fix-s24.md`; the
  reviews are APPROVED at 07:59:22Z (fix) and 08:59:55Z (fix2). fix2's split — artifact replacement
  vs invalidation of the historical review, approval **not transferable** to fix2 — is correct.
- Review-verdict provenance conflict: `git log -p` on `plans/review-phase6-c6-test-matrix-fix-s24.md`
  shows exactly **one** added verdict line (APPROVED, commit `dfdef82`); no CHANGES_REQUESTED version
  exists in Git. fix2 keeps this **unresolved** rather than asserting either explanation. ✅
- C1 inventory fix2: no `plans/review-phase6-c1-readme-ref-inventory-fix2-s24.md` exists; content
  hits are non-review documents. "UNKNOWN (uncited 'approved by report' assertion)" is the right
  status, not "unreviewed". ✅

## 4. Notes

- The mapping's `H`/`new` split (40/16) is defined against the 08:57:39Z cutoff; re-running against
  the 09:35:19Z cutoff puts all 56 rows inside it (as expected). No contradiction.
- All counts are point-in-time: the tree drifts under concurrent writers; the cutoff filter is
  designed to ignore later files, which was confirmed (all rows ≤ cutoff).

**Verdict: consistent.** Arithmetic reproduces exactly, the mapping is complete (56/56, no absent
artifact, no artifact newer than its review), and the supersession handling is correct and honest.

*Read-only; no review, artifact or git object was modified.*

# P5 C16 — live check of `plans/work-p5-c16-companion-shas-s26.md` (s26)

**Task:** verify the claims in `plans/work-p5-c16-companion-shas-s26.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no test/build, no benchmark, no network.
**Cutoff:** 2026-12-17 **14:38:33–14:39:14Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Target doc: 6,609 B, 181 L, mtime
**14:15:11Z**, unreviewed at cutoff (`review-work-p5-c16-companion-shas-s26.md` absent).

## 1. Census and scope — correct

Criterion cite holds: `plans/phase5-exit-criteria.md:20` — "**No divergent shipped path or
unapproved exception remains.** Proof: record manual code-path review and confirm every
intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5
evidence. **Local-only.**" ✓ (matches the doc's §Verification-Mode quote; `plans/phase5-ci-evidence-plan.md:39`
row 16 = human review, no CI artifact). "Total C16 companion files: 4" (all with
`c16-truncation-companion-draft` in the name) ✓ — live `ls plans | grep -c
'c16-truncation-companion-draft'` = **4**; a 5th adjacent file,
`work-p5-c16-truncation-companion-preflight-s24.md`, lacks `-draft` and is correctly out of the
doc's stated set (noted for navigation). All 5 companion-named files live under `plans/`; no
copies outside `plans/` (snapshot trees excluded). Version distribution 1 original / 2 fix / 1
review ✓ by name.

## 2. Per-file verification — hashes ✅, mtimes ✅, permissions ✅, **sizes ✗ (4/4)**

Live at 14:38:51Z (`stat` + `sha256sum`):

| File | SHA-256 claimed | SHA-256 live | mtime claimed | mtime live | size claimed | **size live** |
|---|---|---|---|---|---|---|
| `phase5-c16-truncation-companion-draft-fix-s24-report.md` | `aa2c27e5…4f4d317` | **match** | 11:38 UTC | **11:38 ✓** | 2,918 B | **2,966 B** ✗ |
| `phase5-c16-truncation-companion-draft-fix-s24.md` | `cfc6e668…8546b72e` | **match** | 11:38 UTC | **11:38 ✓** | 45,056 B | **45,572 B** ✗ |
| `phase5-c16-truncation-companion-draft-s24.md` | `7fd5e929…7385af01` | **match** | 10:30 UTC | **10:30 ✓** | 37,888 B | **37,000 B** ✗ |
| `review-phase5-c16-truncation-companion-draft-s24.md` | `931b24c8…54ea35f4` | **match** | 10:37 UTC | **10:37 ✓** | 2,048 B | **2,198 B** ✗ |

- All four SHA-256 strings match **exactly**, so the §76–81 summary table and §111–129
  integrity statements ("valid 64-char hex, computed successfully") hold.
- All four exact byte-size claims are **wrong**, yet every file mtime (10:30–11:38Z) predates
  the doc's own mtime (14:15:11Z) — the files did not change after the doc measured them, so
  "File Size … ✅ VERIFIED" (§28/41/54/67) never held: the sizes were mis-recorded at capture.
  The rounded "2.9K/45K/37K/2.0K" display is only coarsely consistent (e.g. 45,572 B = 45.6 KB).
  The §96–101 distribution table ("< 5K: 2 | 35K–45K: 2") is qualitatively right on the live
  values but its upper bound mislabels 45,572 B under a decimal reading.
- Permissions `rw-r--r--` claimed → live mode **644** on all four ✓.

## 3. Context the doc omits (no contradiction, worth recording)

Git states differ across the set: `phase5-c16-truncation-companion-draft-s24.md` is **tracked**;
the fix, fix-report and review files are **untracked**. The doc records no Git column, so no
claim fails — but "✅ VERIFIED" on a hash of an untracked draft pins content, not provenance
(same caveat class as the C1/C5/C6 binding-gap findings).

## 4. Bottom line

`work-p5-c16-companion-shas-s26.md` is correct on its core subject — **all four companion-file
SHA-256 hashes reproduce exactly**, with matching paths, counts, version split, permissions and
timestamps — but its "Final Result: PASS" overstates: **0 of 4 exact byte-size claims match the
live files** (off by +48, +516, −888, +150 B against claims), while the mtimes rule out
post-capture drift. A corrected re-capture of the size column (or removal of "✅ VERIFIED" on
sizes) is needed before the doc itself is review-clean; it is unreviewed at this cutoff. No
verdicts created or inferred.

## 5. Read-only compliance

Commands: `date`, `git rev-parse`, `git ls-files --error-unmatch`, `ls`, `find`, `stat`,
`grep`, `sha256sum` (`sha256sum`), `sed`, `awk`, `wc`. Only this file written; no edits
elsewhere, no Git mutation, no tests, no benchmark, no network.

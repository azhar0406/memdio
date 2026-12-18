# P6-C3-MOVES-CHECK-S26 — Revised: historical leads AND LIVE_SET verified separately (fix)

**Task:** verify historical leads and `LIVE_SET` existence live.

**Fix note:** this is a revised copy of `plans/work-p6-c3-moves-check-s26.md`, produced per
`plans/review-work-p6-c3-moves-check-s26.md` (Verdict: CHANGES_REQUESTED). The original **conflated two
distinct sets**: it verified the 12 files of the `LIVE_SET` but mislabeled them "historical leads".
This revision separates them:

- **9 historical leads** — defined at `plans/work-p6-c3-move-set-s26.md:38–46` and
  `plans/work-p6-c3-prep-final-recheck-s24.md` §3.1 (`:82–101`); these are the files that *should be moved*
  to `plans/archive/`. Now verified live below (existence + tracked + clean + SHA-256).
- **12-file `LIVE_SET`** — defined at `plans/work-p6-c3-prep-final-recheck-fix3-s24.md:230–238` and
  recorded with hashes at `plans/work-p6-c3-live-set-s26.md:11–22`; these are the core plan documents
  *kept* (candidate exclusions from the old archive filter). Relabeled correctly; the original's
  verified existence claims are retained.

**Mode:** READ-ONLY. Only this revised report file was written. No source, test, evidence, review,
plan, index, decision or fixture file was edited; no Git mutation; no test, build, benchmark or
network call.

**Capture:** 2026-12-17T17:18:17Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

---

## 1. The 9 historical leads (NEW — previously not verified)

Source: `plans/work-p6-c3-move-set-s26.md:38–46` (table of 9 leads) and
`plans/work-p6-c3-prep-final-recheck-s24.md` §3.1 (`:82–101`, "9 Files That Should Be Moved"). All nine
live at `plans/`; none has been moved to `plans/archive/` (the prep recheck's DRIFT verdict).

| # | File (`plans/…`) | Exists | Tracked | Clean | Size (B) | SHA-256 | Matches move-set-s26.md:38–46 |
|---:|---|:---:|:---:|:---:|---:|---|:---:|
| 1 | `e6-acceptance-checklist.md` | yes | yes | yes | 9,758 | `aeafc29ad492aa9689e912ad1aba67a15259bfbdd8676711a04b05e6944fd7bd` | ✅ (`aeafc29ad492…`, 9,758) |
| 2 | `e6-verify-completion.md` | yes | yes | yes | 15,172 | `98d9bd1858301b77dd811bbd3e57c3e70d9738e35d99c958d3fea93a87dacf74` | ✅ (`98d9bd185830…`, 15,172) |
| 3 | `phase3-abi3-decision.md` | yes | yes | yes | 22,008 | `c2556350562fb31b1ae98e925c5041e5769ab19657d05ec975421a4a160757c8` | ✅ (`c2556350562f…`, 22,008) |
| 4 | `phase3-linux-targets.md` | yes | yes | yes | 24,432 | `e9ca134b534666615ca34740c01a8b83bd350764c3ced8ac8c9a46af71e10bad` | ✅ (`e9ca134b5346…`, 24,432) |
| 5 | `phase3-wheel-matrix.md` | yes | yes | yes | 11,426 | `feb8f81f231d75a4fb7d5ec67b85eb7c312879c383a54104c2db77168d6a6346` | ✅ (`feb8f81f231d…`, 11,426) |
| 6 | `phase4-orchestration-spec.md` | yes | yes | yes | 32,121 | `ee31bc31a1fe63b93f19fba97133ed28e02bf9e8a554e1620fa4361edf35768b` | ✅ (`ee31bc31a1fe…`, 32,121) |
| 7 | `phase4-runbook-mac.md` | yes | yes | yes | 25,892 | `d1e716cc1cbfaff98342f81833b9f96c26d14c4bf911b95589af5a6600527d25` | ✅ (`d1e716cc1cbf…`, 25,892) |
| 8 | `release-cut-workflow.md` | yes | yes | yes | 12,448 | `297ae3d601f47e98996ae2e6affc30cec0936671b1f73114888bd060ba61ef15` | ✅ (`297ae3d601f4…`, 12,448) |
| 9 | `review-phase3-ci-matrix-analysis-20261212.md` | yes | yes | yes | 3,619 | `667559a91cd7ca572ed03922371b04429e292aadfaa2ec3854bb8023cb63590c` | ✅ (`667559a91cd7…`, 3,619) |

**Result:** all **9/9 historical leads exist, are git-tracked, are clean** (empty `git status --porcelain`
for each), and their live SHA-256 short prefixes and sizes match `move-set-s26.md:38–46` exactly. The
review's own finding ("all 9 historical leads also exist on disk and are tracked") is corroborated,
with the missing hash/clean detail now supplied. These are distinct from the `LIVE_SET` below.

## 2. The 12-file `LIVE_SET` (relabeled, not "historical leads")

Source: the literal `LIVE_SET` at `plans/work-p6-c3-prep-final-recheck-fix3-s24.md:230–238`, with hashes
recorded at `plans/work-p6-c3-live-set-s26.md:11–22`. These 12 core plan documents are *kept* (the
"historical leads" label in the original report was wrong). All 12 re-verified live:

| File (`plans/…`) | Exists | Tracked | Clean | SHA-256 matches live-set-s26.md |
|---|:---:|:---:|:---:|:---:|
| `phase-plan.md` | yes | yes | yes | ✅ `62490148…ee8b` |
| `phase-plan-r5.md` | yes | yes | yes | ✅ `5c61b795…f1b16` |
| `phase6-execution-plan.md` | yes | yes | yes | ✅ `6ee16d97…3860` |
| `phase6-docs-consolidation-plan.md` | yes | yes | yes | ✅ `d52802d0…289a` |
| `phase6-ops-docs.md` | yes | yes | yes | ✅ `21a122e4…4630` |
| `phase6-dryrun-path-audit.md` | yes | yes | yes | ✅ `87cf234e…9774` |
| `phase6-readiness-s23.md` | yes | yes | yes | ✅ `fce8f25c…b8a5e` |
| `phase6-c2-rulings-brief.md` | yes | yes | yes | ✅ `43bbb12e…3406` |
| `phase6-c3-prep-s23.md` | yes | yes | yes | ✅ `a7dba379…00cb` |
| `stale-claims-inventory.md` | yes | yes | yes | ✅ `4b769153…772c` |
| `stale-claims-recheck.md` | yes | yes | yes | ✅ `d8cb4063…870d7` |
| `readme-link-check-20261212.md` | yes | yes | yes | ✅ `5104b68f…a553` |

**Result:** all **12/12 `LIVE_SET` files exist, are tracked, clean, and hash-match**
`work-p6-c3-live-set-s26.md` exactly. The original report's verified existence claims are accurate
and retained (it merely used the wrong label and omitted the 9-file set).

## 3. What the original report got wrong (and what was right)

- **Wrong (fixed):** the original §1 called the 12 `LIVE_SET` files "historical leads" and §2 claimed
  "the 'historical leads' refer to the `all_md - LIVE_SET` filter". Both conflate two distinct sets.
  The `LIVE_SET` is the 12 kept plan documents (`fix3-s24.md:230–238`); the historical leads are the
  9 files that should be moved (`move-set-s26.md:38–46`, prep §3.1). This revision verifies both and
  labels them correctly.
- **Right (retained):** all 12 `LIVE_SET` paths exist at the current HEAD and their hashes match;
  that part of the original report stands.

## Conclusion

Two distinct sets are verified live at `e1b9066`: **9/9 historical leads** (files slated for archive;
exist, tracked, clean, SHA-256 matching `move-set-s26.md:38–46`) and **12/12 `LIVE_SET` files**
(core kept documents; exist, tracked, clean, SHA-256 matching `work-p6-c3-live-set-s26.md`). The
conflation identified by the review is corrected by separating and fully verifying the two sets. No
files were moved or modified. This was a read-only verification.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-moves-check-fix-s26.md` | created (this revised report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.

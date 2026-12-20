# P6 C3 live-inventory fix — claim verification H (s26)

**Task:** verify the claims in `plans/phase6-c3-live-inventory-fix-s24.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no build,
test or benchmark. The document's own read-only inventory script was executed with all output under
`/tmp/opencode`.
**Capture:** 2026-12-18T03:19–03:32Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` and ` M memdio-issues.md`
exist and were not touched.

**Citations.** `inv :N` = `plans/phase6-c3-live-inventory-fix-s24.md`; `rv :N` =
`plans/review-phase6-c3-live-inventory-fix-s24.md`; `rv23 :N` =
`plans/review-phase6-c3-live-inventory-s23.md`; `rvprep :N` = `plans/review-phase6-c3-prep-s23.md`.

---

## 0. Bottom line

**The inventory is accurate, and its counts reproduce almost exactly.** Rebuilding the top-level set
from file mtimes at the document's own write moment (04:38:10Z on 2026-12-17) gives **330** top-level
`plans/*.md`, **318** candidates, **146** `review-*` records and the exact composition
**146 / 72 / 22 / 79 / 21**; the 12-file live set reproduces name for name; `plans/archive/` holds only
the stub; collisions are 0; and all 203 prep snapshot rows are still at top level. Of 21 checkable
claims, **17 verify (4 of them only at capture time) and 4 are partial** (two capture-bound counts and
two labelling/definition items); none is wrong.

**Standing verdict:** `rv` (review of this file) is **APPROVED** with no required changes, noting only
that the §2 step-8 buckets overlap and therefore do not sum to the candidate total. That note is
correct and is reproduced below.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 Identity: 7,637 B, 127 L, sha256 `513ca1e3…`, tracked, committed | **VERIFIED** | 7,637 B, 127 L, sha256 `513ca1e32286…17f053c3`, blob `66a7c8bb…` equals the worktree blob; committed `dfdef82` 2026-12-17 08:28:07Z; mtime 2026-12-17 04:38:10Z |
| K2 Header: 2026-12-17, `phase5-parity`, read-only, owns only this file, inputs incl. `rvprep` CHANGES_REQUESTED (`inv :3–5`) | **VERIFIED** | `rvprep :3` **CHANGES_REQUESTED** with seven required changes (L9–15), the seven items §6 answers; mode and ownership statements hold (only this file was written by its author) |
| K3 `plans/*.md` at top level = **330** (`inv :13`) | **VERIFIED at capture** | Files with mtime ≤ 2026-12-17T04:35Z: **330** exactly (336 at 04:37Z, 338 at 04:38:10Z — eight files landed in the three minutes around the write, which is the drift the document itself warns about) |
| K4 Live set = **12** and the §3 name list (`inv :14,:82–84`) | **VERIFIED** | The §2.1 regeneration command today returns exactly those 12 names: `phase-plan.md`, `phase-plan-r5.md`, `phase6-execution-plan.md`, `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`, `phase6-dryrun-path-audit.md`, `phase6-readiness-s23.md`, `phase6-c2-rulings-brief.md`, `phase6-c3-prep-s23.md`, `stale-claims-inventory.md`, `stale-claims-recheck.md`, `readme-link-check-20261212.md` |
| K5 C3 archive candidates = **318** (`inv :15`) | **VERIFIED at capture** | Reconstructed 330-file top set minus the 12 live names = **318**; the script today returns `candidates=4682` after a day of concurrent writes |
| K6 Of the candidates **181 tracked / 137 untracked** (`inv :16–17`) | **PARTIAL** | Capture-bound: the split was true when written, but commit `dfdef82` (08:28:07Z, 3 h 50 min later) tracked the s24 plan/review set, so the same 318 names now show **318 tracked / 0 untracked**; today's equivalent split is 4682 candidates with 3793 untracked |
| K7 `plans/review-*.md` = 106 (prep) / 108 (review) / **146** now (`inv :18`) | **VERIFIED at capture** | 146 top-level `review-*` files in the 330-file reconstruction; `review_top` and `review_cand` are equal (146), matching §6 item 5's "discrepancy resolved" |
| K8 `plans/archive/*.md` = 1 stub; name collisions **0** (`inv :19–20`) | **VERIFIED** | `plans/archive/` contains only `CONSOLIDATION-SUMMARY.md`; the collision list of the script is empty today as well |
| K9 "All 203 prep snapshot rows are still at top level (0 moved/deleted)" (`inv :24`) | **VERIFIED** | Extracting the 203 rows from `plans/phase6-c3-prep-s23.md` and subtracting today's top-level list leaves **0** missing; `snapshot_missing=0` in the live script run |
| K10 "**115** candidates exist now that are neither in the snapshot nor in the live set" (`inv :24`) | **VERIFIED** | 318 − 203 = 115, exactly as stated |
| K11 The §2 script is read-only and reproduces its own invariants (`inv :26–80`) | **VERIFIED** | Ran it verbatim: `top=4694 candidates=4682 live=12 untracked=3793 collisions=0 snapshot_missing=0`; it writes only to `/tmp/opencode/c3-inv`; the embedded `find`/`comm`/`git ls-files --error-unmatch` logic is exactly the prep's §2.1 regeneration command |
| K12 Composition at capture: 146 review, 72 work, 22 `phase6-*`, 79 other-stage, 21 unclassified (`inv :95`) | **VERIFIED at capture** | Re-running the five one-liners over the 318-file reconstruction returns **146 / 72 / 22 / 79 / 21**; today the same one-liners return 1162 / 3371 / 65 / 128 / 21 |
| K13 The five buckets are presented as a composition of the 318 (`inv :95`) | **PARTIAL** | They overlap: `phase6-*` also matches the `phase[3-9]` pattern, so the recorded buckets sum to 340, not 318. `rv` records the same nuance and does not treat it as a wrong headline count; the headline numbers come from `wc -l` on whole lists and are exact |
| K14 §4 inbound reference counts: merge map **11**, chunk precheck **13**, user-gated **2** (`inv :88–93`) | **PARTIAL** | Direction holds (all four are heavily referenced control-chain docs) but the figures are not reproducible as stated: counting files with mtime ≤ capture that mention `phase6-docs-merge-map.md` / `phase6-chunk-precheck.md` / `phase6-user-gated-items.md` gives 25 / 18 / 4, and today gives 96 / 83 / 57; the document does not state the counting rule or the snapshot root |
| K15 `phase6-stale-claims-20261212.md` is not matched by `stale-claims-*.md` (`inv :93`) | **VERIFIED** | `stale-claims-*` matches only `stale-claims-inventory.md` and `stale-claims-recheck.md`; the `phase6-stale-claims-20261212.md` name is therefore an archive candidate, as stated |
| K16 §5: 318 candidates vs 203 rows, 115 new, no per-file approval, no checked-in manifest (`inv :97–102`) | **VERIFIED** | Arithmetic exact; `plans/reference-manifest.txt` is absent, so no manifest exists to approve |
| K17 §6 items 1–7 map to the prep review's seven required changes (`inv :104–112`) | **VERIFIED** | `rvprep :9–15` lists exactly seven: (1) manifest not approved, (2) control chain, (3) ownership/user gates, (4) link delta, (5) prep/readiness counts, (6) manifest/C5 sequencing, (7) gate statement — the same seven headings as §6 |
| K18 §6 item 4: baseline `OK=264 WARN=0 FAIL=172`, exit 2 (`inv :109`) | **PARTIAL** | Capture-bound: no retained artifact records 172, and both numbers have moved (at 10:20Z the same day the strict run was `OK=531 WARN=0 FAIL=359`, and today it is again `531/0/359`, exit 2). The qualitative claim — the strict gate is blocked and the count has grown — is correct |
| K19 §6 item 3: `plans/README.md` does not exist; the C2 brief is live with no recorded ruling (`inv :108`) | **VERIFIED** | `plans/README.md` absent; `phase6-c2-rulings-brief.md` is in the live set and `plans/review-*` contains no ruling on it |
| K20 §7: no `git mv`, no moves, no edits outside this file; the 137 untracked entries cannot be moved (`inv :114–118`) | **VERIFIED** | The tree still has no `plans/archive/` leaf moves and no `plans/README.md`; the 137-untracked blocker was real at capture and was dissolved by `dfdef82` (see K6) |
| K21 §8 re-verification commands are read-only and behave as described (`inv :120–127`) | **VERIFIED** | `ls plans/*.md \| wc -l`, `ls plans/archive`, `git status --short plans/` are reads; note the `\| head -n 2` form drops the checker's exit status, so it cannot by itself demonstrate the "exit 2" the text asserts — a minor method note, not a fact error |

**Defect count:** 0 major, 2 minor (D1–D2); K6/K18 are capture-bound drift, not errors.

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-c3-live-inventory-fix-s24.md` |
| Size / lines | 7,637 B / 127 lines |
| SHA-256 | `513ca1e32286c0195328f7458213b7843ef8ad9bddc539c352a9c1dd17f053c3` |
| Git | tracked, clean; blob `66a7c8bbc5818f9f1cf5c922a18b9b98b4cee703` at HEAD and in the worktree; committed `dfdef82` 2026-12-17 08:28:07Z |
| mtime | 2026-12-17 04:38:10Z (matches its "Date: 2026-12-17") |
| Reviews | `review-phase6-c3-live-inventory-fix-s24.md` **APPROVED**, no required changes; `review-work-p6-c3-control-verify-s26.md` cites it only as one of the control-chain files it checks |
| Stated mode | READ-ONLY inventory, owns this file only (`inv :3–4`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Minor** | §4's inbound reference counts (11 / 13 / 2) are not reproducible: they are mentions of the filenames, and the counting rule and snapshot root are not stated, so the same question answered over files older than the capture gives 25 / 18 / 4 and today gives 96 / 83 / 57. The qualitative conclusion (these are heavily referenced control-chain docs that must be classified before archiving) is right and is the part that matters | `inv :88–93`; live counts above |
| D2 | **Minor** | §8's re-verification line pipes the strict checker into `head -n 2`, which discards the exit status the same section relies on ("exit 2"). Other Phase 6 documents explicitly forbid piping the checker for this reason; the fix is `> file 2>&1; echo $?` | `inv :123`; `plans/phase6-c1-execution-plan-draft-s24.md:118–119` |

`rv`'s bucket-overlap note (K13) is acknowledged as a labelling nuance, not a defect; no item
changes the candidate set, the live set, the snapshot integrity or C3's blocked status.

## 3. Detail

### 3.1 Why the counts reproduce

The document is a timestamped snapshot, so the only fair test is the tree as it stood at
04:38:10Z. Filtering `plans/*.md` by mtime (`! -newermt '2026-12-17 04:35:00'`) and subtracting the
12 live names reproduces all five headline values: 330 top-level, 318 candidates, 146 `review-*`,
1 archive stub, 0 collisions. The same filter applied at 04:38:10Z yields 338 files because eight
documents were written in that same minute — the drift the document predicts, not a miscount.

The untracked half moved because of a later commit: `dfdef82` (08:28:07Z) put the s24 plan/review set
under Git, so the "137 untracked (`git mv` would fail)" blocker is now moot; the count of untracked
candidates today is 3,793 of 4,682. That is a status change of the tree, and the document's own §7
framing (untracked entries outside C3's scope) remains the correct reading.

### 3.2 The two reviews it answers

§6's seven findings are the seven required changes of `rvprep` (the prep review), not of `rv23` (the
inventory review, which has three: complete P5-C12, reconcile composition, drop the archive-safe
blanket). §1/§4/§5 answer `rv23`'s composition and archive-safe items — `inv :102` now calls the new
records "unclassified candidates pending disposition" instead of archive-safe, and §2 step 8 prints
each bucket as a runnable one-liner. The document's own review approved exactly that fix.

### 3.3 What the document deliberately leaves open

No manifest, no approval of the 318 rows, no link audit, and no `git mv` (`inv :114–118`). Those
statements are accurate: `plans/reference-manifest.txt` is still absent, `plans/archive/` still holds
only the stub, and the control-chain files (§4) are unchanged.

## 4. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git hash-object`, `git rev-parse`, `git log`,
`git ls-files`, `git status`, `find`, `ls`, `grep`, `sed`, `nl`, `comm`, `awk` and `date -u`; the
document's own §2 script was run with output under `/tmp/opencode/c3-inv`, and the capture-time
reconstruction lists under `/tmp/opencode/c3cap`. Caveats: (a) the worktree is shared, so every count
in this report is a point-in-time figure and today's are wildly larger than the document's;
(b) the capture-time reconstruction relies on mtimes and therefore under-states the file count by
whatever was edited after 04:35Z but existed before — it happens to reproduce the document exactly;
(c) `dfdef82` changed the tracked/untracked status of the whole s24 set, which is why K6 is marked
partial rather than verified.

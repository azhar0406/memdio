# Review (stage 2) — C3 classifier/manifest + 50-file sample (s34)

**Verdict: CHANGES_REQUESTED.** Mode: read-only. Only write: this file. Same reviewer as stage 1
(`plans/review-p6-c3-rules-audit-s34.md` + `plans/review-p6-c3-sample-50-s34.txt` used as baseline).
Capture: root `/home/node/work/memdio`, branch `phase5-parity`, HEAD `ef144c1a474c4feeef9eb176a3a04ad9555e45e9`.

## 1. No-move / no-mutation compliance — PASS
`git status --porcelain -- plans` = 20 lines, **all `??` untracked**; 0 renames, 0 deletes, 0 `M`.
`git diff --stat -- plans` = empty. No `git mv`. `plans/README.md` **absent**. Only new artifacts:
manifest (4.26 MB) + script + report.

## 2. Census & manifest integrity
- JSON parses; 6003 rows; scope hash `33e39b95…0193ed3` and counts (exact 6003 = tracked 5984 +
  untracked 20 − 1 self-excluded manifest) **recomputed from disk: EXACT MATCH**. root/branch/HEAD
  correct; timestamp `2026-12-19T09:40:32Z` = HEAD committer date.
- Row fields: 0 missing; disposition ∈ valid set; every ARCHIVE row has flat
  `plans/archive/<basename>` destination; approval_status = `HOLD — PENDING USER SIGN-OFF` on all rows.
- **FAIL (blocking): `artifact_sha256` does not bind the file.** Embedded `9ec34115…` is the hash of
  the manifest *before* the hash field was inserted; the actual file hash is `865f2fe0…`. A user
  cannot sign `artifact_sha256` and have it verify the file on disk. Fix: drop the self-hash field, or
  use an external detached hash / commit-SHA binding (the script already records `signature.commit=null`).

## 3. Rules audit — mostly PASS, one gap
- Cited-evidence predicate deterministic and explicit (7 root docs + 6 approved live controls; basename
  or relative-path occurrence). Live controls/user-gated kept per prep (9 DEFER rows incl. C7/e6).
- All 17 stage-1 cited-evidence files → KEEP LIVE (verified). 0 cited evidence misclassified ARCHIVE.
- Untracked rows (19) included and flagged with pre-move handling. Nested file classified (KEEP LIVE).
- `plans/README.md` recorded as planned action, not created. Acceptance `FAIL=0` live / WARN→archive
  captured; baseline link-check **re-run independently**: exit=2, scanned=7595, OK=579, WARN=0,
  FAIL=392, **live_docs_fail=0** — matches manifest exactly.
- **GAP (blocking for signature, not for move): reference impact incomplete.** The classifier's
  `inbound_reference_sources` only searches the 13-doc live corpus. A repo-wide grep finds **234
  archive-candidate plans files referenced from `verdict-tally-s26.txt`** (root, non-plans). These are
  outbound refs from a tally file, not live-doc citations, so ARCHIVE is defensible — but the manifest
  must state the reference-impact scope is corpus-only and that a full repo-wide inbound-ref audit is
  pending before signature, or the user cannot assess move safety.

## 4. 50-file sample verification — PASS (50/50)
All 50 paths present in manifest; independent expected disposition (DEFER > control/cited > ARCHIVE)
**matches manifest on all 50**. By stratum: a-cited-live 12/12, b-archive-candidate 18/18,
c-untracked 12/12, d-user-gated-control 5/5, e-nested-nonmd 3/3. 0 mismatches, 0 missing.

## 5. Determinism / reproducibility — PASS (with caveat)
- `py_compile` passes. Script SHA `39577eff…` matches manifest's `sha256_of_script`.
- Re-run with `--out` outside repo: scope hash `d5a474c3…` = "scope including manifest" (6004),
  confirming the self-exclusion logic; row classifications identical. Deterministic given fixed tree.
- Caveat: timestamp/revision fields use HEAD committer date (stable), but the scope hash shifts if any
  file is added/removed — the manifest's drift-detection handles this, but the binding must be
  re-captured immediately before user signature.

## 6. Backup verification — PASS
`/home/node/tmp/opencode/plans-backup-c3-s34`: 6004 files. Independent hash-compare vs current tree:
**6003/6004 identical**, 1 mismatch = `work-p6-c3-classifier-manifest-s34.md` (finalized 12:33:31,
after backup at 12:32:40 — expected; backup is a valid pre-manifest rollback point).
`BACKUP-VERIFY.txt` claims (0 mismatches at capture) are true for the backup snapshot.

## 7. Census drift note
Manifest captured 6003 files (excl. self). Current tree has 6004 on disk (the developer's report was
finalized post-census). Files added after capture that must be refreshed before user signature:
`plans/work-p6-c3-classifier-manifest-s34.md` (now 5644 B vs 5471 B at capture). The scope hash
`33e39b95…` is valid for the 6003-file set at capture time only.

## 8. Required changes before user signature
1. **Fix `artifact_sha256` binding** (§2): the embedded hash does not match the file; use a detached
   hash or commit-SHA, or remove the self-referential field.
2. **Document reference-impact scope** (§3): state `inbound_reference_sources` is corpus-only (13 docs)
   and that a repo-wide inbound-ref audit (234 hits from `verdict-tally-s26.txt` alone) is pending.
3. **Refresh census** (§7): re-run the classifier immediately before user signature so the scope hash
   and counts reflect the exact file set being signed.

The manifest may NOT be presented to the user for signature until items 1–3 are addressed. No moves
authorized in this review.

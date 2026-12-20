# P5-C7-MANIFEST-DIFF-AB-S26 — s24 vs final-s24 manifest entries for c7 evidence files

**Task:** Compare the `c7` evidence-file entries in the two snapshot manifests (`source-snapshot-s24`
04:34Z and `source-snapshot-final-s24`) and list every difference.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. Both manifests were
parsed in-memory; the on-disk c7 evidence files were re-hashed live.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Manifest entry sets (live parse)

| Manifest | Total entries | `c7*` evidence entries (`phase5-results/c7-*`) | other `c7` matches |
|---|---:|---:|---|
| `source-snapshot-s24/manifest.json` (04:34Z freeze) | 691 | **0** | 4 (plans only) |
| `source-snapshot-final-s24/manifest.json` (FINAL, 07:51:12Z freeze) | 1,542 | **1** | 15 (plans) |

## 2. The single difference: c7 evidence entry

| Aspect | s24 (04:34Z) | final-s24 (07:51:12Z) |
|---|---|---|
| `phase5-results/c7-optout-leg-s24.txt` | **absent (0 entries)** | **present (1 entry)** — size 1,256, sha `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, origin `untracked` |

This is the **only c7 evidence-file entry that differs between the two manifests**. There is exactly
one such entry universe-wide, and it lives only in the FINAL manifest.

## 3. On-disk verification of that file (re-measured live)

`find` (excluding `.venv`) returns exactly **2 copies**, both byte-identical and git-tracked/clean:

| # | Path | Size | SHA-256 (prefix) | Git | mtime |
|---:|---|---:|---|---|---|
| 1 (live) | `phase5-results/c7-optout-leg-s24.txt` | 1,256 B | `7cf06505…3ca58` | tracked | 2026-12-17 06:51:55Z |
| 2 (final-s24 tree) | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` | 1,256 B | (identical) | tracked | same |

- Matches the FINAL manifest entry on both size (1,256) and SHA-256 (`7cf06505…`).
- Consistent with the earlier header-B audit of this very file (1,256 B / 16 L, sha `7cf06505…`).

## 4. Why absent from the s24 manifest (timing)

- Recorded UTC / mtime of `c7-optout-leg-s24.txt`: **2026-12-17T06:51:55Z**.
- s24 snapshot captured at **04:34Z** — ≈2 h 18 min **before** the file existed → 0 c7 evidence
  entries, no tree copy (none exists on disk under `source-snapshot-s24/tree/…`).
- FINAL snapshot captured at **07:51:12Z** — **after** → 1 manifest entry + one tree copy.
- Same timing story (two seconds earlier: 06:51:53Z) as `c2-byte-parity-s24.txt` — both were recorded
  together in the same run window, after the 04:34Z freeze and before the FINAL freeze.

## 5. The shared c7 plans/* matches (context, no diff)

4 `plans/…c7*.md` files appear in **both** manifests with identical size+sha (the c23-era
c4/c7-mapping pair and its reviews): `work-p5-c4-c7-mapping-s23.md` (16,281 B),
`review-p5-c4-c7-mapping-s23.md` (4,983 B), `work-p5-c7-mapping-verify-s23.md` (9,286 B),
`review-p5-c7-mapping-verify-s23.md` (5,178 B) — present at both freeze times, unchanged.
(final-s24 additionally lists later c7-adjacent plans such as `work-p5-c7-evidence-s24.md` and the
phase6-c7-deferred-plan pair — post-s24 captures, not part of the evidence-file diff.)

## 6. Conclusion

s24 (04:34Z, 691 entries) has **0** and FINAL (07:51:12Z, 1,542 entries) has **1** c7 evidence entry —
the **single difference between the manifests for c7 evidence files**:
`phase5-results/c7-optout-leg-s24.txt`, 1,256 B, sha
`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`. It was recorded at 06:51:55Z —
after the 04:34Z freeze (hence absent from s24), before the FINAL freeze (hence present + tree copy,
both byte-identical, tracked/clean, matching live). The 4 shared `plans/*c7*.md` entries are identical
in both manifests. **0 unexpected entries; 1 entry, FINAL-only, explained by timing.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
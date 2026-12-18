# P5-C1-SNAPSHOT-COPIES-U-S26 — all snapshot copies of c1-goldens-check-final-s24.txt

**Task:** Locate all snapshot copies of `phase5-results/c1-goldens-check-final-s24.txt` and record
their sizes and SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. All matches and
re-hashes are static reads.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. All copies (exact name `c1-goldens-check-final-s24.txt`), re-measured live

A live `find` (excluding `.venv`) returns **exactly 1** copy:

| # | Path | Size | Lines | SHA-256 | Git | mtime |
|---:|---|---:|---:|---|---|---|
| 1 (live) | `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 B | 80 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | tracked | 2026-12-17 07:52:11Z |

There is **no** copy of this exact file under any snapshot tree (`source-snapshot-s24/tree/…`,
`source-snapshot-final-s24/tree/…`, or nested).

## 2. Manifest membership (final-s24 manifest)

Querying `source-snapshot-final-s24/manifest.json` for paths ending in
`c1-goldens-check-final-s24.txt` found **0 entries**.

## 3. Why singular (and absent from both manifests)

- The **final** snapshot freeze was captured at `2026-12-17T07:51:12Z` (snapshot_id
  `p5-final-s24-20261217T075112Z-faa149c6`).
- This C1 `--check` evidence was recorded **after** that timestamp: its `# UTC evidence header
  captured:` line is `2026-12-17T07:52:11Z` (≈59 s after the freeze anchor) and the file mtime
  matches (07:52:11Z).
- Therefore the C1 `--check` evidence is a **post-final-freeze** artifact: it was **never** included
  in `source-snapshot-final-s24` (0 manifest entries) and, by the same capture logic, does not appear
  in the 04:34Z `source-snapshot-s24` either.
- It stands alone as a **live, tracked** (git) artifact whose provenance is established by git, not
  by a snapshot-manifest listing.

## 4. Conclusion

`c1-goldens-check-final-s24.txt` has **exactly 1 on-disk copy** — the live tracked file at
`phase5-results/c1-goldens-check-final-s24.txt`, **5,093 B / 80 L**, SHA-256
`0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` (git-tracked, clean). It is **not
present in any snapshot manifest** (the final-s24 freeze at 07:51:12Z predates this file's
07:52:11Z creation), so it is a **post-final-freeze** live artifact, not a snapshot-listed file.
**0 unexpected copies; 0 snapshot entries (by design, post-freeze).**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
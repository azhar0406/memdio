# P5-C2-EVIDENCE-COPIES-U-S26 — all copies of c2-byte-parity-s24.txt

**Task:** Locate all copies of `phase5-results/c2-byte-parity-s24.txt` and record their sizes and
SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. All matches and
re-hashes are static reads.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. All copies (exact name `c2-byte-parity-s24.txt`), re-measured live

A live `find` (excluding `.venv`) returns **exactly 2 copies**, both **byte-identical**:

| # | Path | Size | Lines | SHA-256 | Git | mtime |
|---:|---|---:|---:|---|---|---|
| 1 (live) | `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | 102 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | tracked | 2026-12-17 06:51:53Z |
| 2 (final-s24 tree) | `…/source-snapshot-final-s24/tree/phase5-results/c2-byte-parity-s24.txt` | 4,249 B | 102 | (identical) | tracked | same |

Both copies share SHA-256 `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12`
(4,249 B / 102 L) and are git-tracked and clean.

> Note: this is the **`-s24-`** (4,249 B) variant, **not** the `-final-s24-` (7,551 B) variant. The
> `-final-` file is singular and is handled separately.

## 2. Manifest membership

| Manifest | Entries for this exact name |
|---|---|
| `source-snapshot-final-s24/manifest.json` (FINAL, 07:51:12Z) | **1** — `phase5-results/c2-byte-parity-s24.txt`, 4,249 B, sha `4d16dd2f…` |
| `source-snapshot-s24/manifest.json` (04:34Z) | **0** |

## 3. Why 2 copies (and why the s24 manifest has 0)

- **Timing:** `c2-byte-parity-s24.txt` was recorded at **2026-12-17T06:51:53Z** (its mtime).
- **04:34Z s24 snapshot** (`source-snapshot-s24`) was captured at **04:34Z** — *before* this file
  existed — so it contains **0** entries and **no tree copy**.
- **FINAL snapshot** (`source-snapshot-final-s24`) was captured at **07:51:12Z** — *after* this
  file was recorded — so it contains **1** entry (the live path) and **one** tree copy
  (`source-snapshot-final-s24/tree/…`).
- Hence there are exactly **2** on-disk copies: the live file and its FINAL-snapshot tree copy, both
  byte-identical. No 04:34Z copy exists because the file post-dates that freeze.

## 4. Conclusion

`c2-byte-parity-s24.txt` has **exactly 2 on-disk copies** — the live file and the
`source-snapshot-final-s24/tree/…` copy — both **byte-identical** at 4,249 B / 102 L / SHA-256
`4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12`, both git-tracked and clean.
The FINAL-s24 manifest lists it (1 entry); the 04:34Z s24 manifest does not (0 entries) because the
file was recorded at 06:51:53Z, after the 04:34Z freeze. **0 divergent copies; 1 true snapshot pair
(live ↔ final-s24 tree).**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
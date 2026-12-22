# P5-C2-MANIFEST-ENTRIES-AG-S26 — both C2 entries in the final-s24 manifest match live

**Task:** Verify that **both** C2 evidence entries in the `source-snapshot-final-s24` manifest match
the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The manifest was parsed in-memory;
each listed path was re-hashed and re-sized live.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. The two top-level C2 entries in `source-snapshot-final-s24/manifest.json`

| # | Manifest path | manifest size | live size | size match | manifest SHA-256 | live SHA-256 | SHA match | origin |
|---:|---|---:|---:|:---:|---|---|:---:|---|
| 1 | `phase5-results/c2-byte-parity-s24.txt` | 4,249 | 4,249 | ✅ | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | (identical) | ✅ | `untracked` |
| 2 | `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | 4,538 | ✅ | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | (identical) | ✅ | `untracked` |

**Both entries match live on both size and SHA-256 (0 / 2 mismatches).**

## 2. Live re-measure of all on-disk c2* files (for context)

`find` (excluding `.venv`) returns 7 on-disk files across the C2 family:

| # | Path | Size | SHA-256 (prefix) | Git | mtime | in final-s24 manifest? |
|---:|---|---:|---|---|---|---|
| 1 | `phase5-results/c2-byte-parity-s24.txt` | 4,249 | `4d16dd2f…` | tracked | 2026-12-17 06:51:53 | **yes** (entry #1 above) |
| 2 | `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | tracked | 2026-12-17 03:28:32 | **yes** (entry #2 above) |
| 3 | `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050…` | tracked | 2026-12-17 07:52:13 | **no** — post-frozen |
| 4 | `…/source-snapshot-final-s24/tree/phase5-results/c2-byte-parity-s24.txt` | 4,249 | `4d16dd2f…` | tracked | same as #1 | tree copy of entry #1 |
| 5 | `…/source-snapshot-final-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | tracked | same as #2 | tree copy of entry #2 |
| 6 | `…/final-s24/tree/…/source-snapshot-s24/tree/…/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | tracked | same as #2 | nested s24 copy of entry #2 (re-embedded) |
| 7 | `…/source-snapshot-s24/tree/…/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | tracked | same as #2 | s24-only copy (still tracked in freeze) |

- All on-disk copies of manifest-listed files are **byte-identical** to the manifest-recorded bytes.
- `c2-byte-parity-final-s24.txt` (7,551 B / `b3edf050…`) is **absent** from the final-s24 manifest —
  it was recorded at 07:52:13Z, ≈61 s **after** the 07:51:12Z FINAL freeze anchor, so it is a
  post-final-freeze artifact (matches the tasks `work-p5-c2-snapshot-copies-s-s26.md` and
  `work-p5-c2-manifest-entries-u-s26.md`).

## 3. Conclusion

Both C2 evidence entries in `source-snapshot-final-s24/manifest.json` —
`c2-byte-parity-s24.txt` (4,249 B / `4d16dd2f…`) and `c2-byte_parity-ubuntu.txt` (4,538 B /
`f9304987…`) — **match live** on both size and SHA-256. Every on-disk copy of those two files (2 live +
2 final-s24 tree + 2 s24/tree/nested) is byte-identical to the manifest. **0 mismatches.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
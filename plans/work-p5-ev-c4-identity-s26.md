# P5-EV-C4-IDENTITY-S26 — C4 evidence file sizes, line counts and SHA-256 (live)

**Task:** Verify the sizes, line counts and SHA-256 of both C4 evidence files live.
**Mode:** READ-ONLY. Only this report file is written. No source edits, no Git mutations, no
network, no test/build/benchmark run. All facts are static byte reads and `git` references.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Live measurement (both files)

| Field | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `...USE_RUST1.txt` |
|---|---|---|
| Size (bytes) | **2,818** | **2,817** |
| Lines (`wc -l`) | **34** | **34** |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |
| mode | 0644 | 0644 |
| git-tracked | yes (`git ls-files` succeeds) | yes |
| `git status --porcelain` | empty (clean) | empty (clean) |
| last touching commit | `dfdef82 wip(s24): …` | `dfdef82 wip(s24): …` |

**All values byte-exact.** The 1-byte size difference (2,818 vs 2,817) is because the two header
command lines differ by the single `0`/`1` digit in `USE_RUST`; the remaining 33 lines are identical
(including `12 passed` and `Exit code: 0`).

## 2. Source report cross-check (work-p5-c4-approval-status-s26.md §1 table)

The source report's table records exactly:

- `USE_RUST0.txt`: 2,818 B / 34 lines / sha `8787971e…748b` ✓
- `USE_RUST1.txt`: 2,817 B / 34 lines / sha `8d94c63b…f246` ✓
- committed by `dfdef82` ✓
- UTC `2026-12-17T04:35:06Z` (L5 of each file) ✓ (live `sed -n '5p'` gives the same)
- L20 12 dots `[100%]`, L21 `12 passed in 14.66s` (RUST0) / `12 passed in 9.34s` (RUST1),
  L23 `Exit code: 0`, L25 `PASS. 12 passed / 0 failed / 0 skipped / 0 errored` ✓ (live)
- No source pin in the header (no HEAD/commit/snapshot/sha256 token) ✓

**6/6 reported values reproduce live. 0 defects.**

## 3. External pin (snapshot manifest)

`source-snapshot-final-s24/manifest.json` (523,936 B, sha prefix `b3944c7e…`, snapshot id
`p5-final-s24-…faa149c6`, 1542 file entries) lists both evidence files with exact sizes and
SHA-256. Live re-hash of both files (within the manifest, not the header) confirms:

- `USE_RUST0.txt`: manifest size **2818**, manifest sha **`8787971e98844e41…`**, live re-hash **match**
- `USE_RUST1.txt`: manifest size **2817**, manifest sha **`8d94c63ba0a6a146…`**, live re-hash **match**

Both files are byte-identical to their frozen snapshot-tree copies (identity digest `faa149c6…`).
This is the external pin the source report references (`work-p5-c4-pins-s26.md:35-42,163-171`).

## 4. Conclusion

Both C4 evidence files are present, tracked, clean, and byte-identical to their frozen
snapshot-tree copies. Sizes 2,818 / 2,817 B, 34 lines each, SHA-256 `8787971e…` / `8d94c63b…`
reproduce exactly as recorded in the source report. The snapshot manifest confirms the external
pin. **0 defects.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test/build/benchmark run.*
# P5-C9-EVIDENCE-FACTS-AR-S26 — facts and exit line of `c9-no-tolerance-grep.txt`

**Task:** verify size, SHA-256, line count and exit line of `phase5-results/c9-no-tolerance-grep.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size | 720 B |
| Lines | 13 |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Tracked | yes; porcelain empty (clean) |

Both manifests record 720 B / `a3e5cb7486198bbc…`, matching live.

## Exit line (L11, verbatim)

```
Exit code: 0 (expected: inverted grep found no matches)
```

Exit 0 is the criterion-9 proof: the inverted grep over the criterion-9 file set found no matches (empty output, L13). The raw non-negated grep exits 1 with 0 lines, consistent with this.

## Result

720 B, 13 lines, SHA-256 `a3e5cb74…09e1d`, tracked and clean; exit line `Exit code: 0 (expected: inverted grep found no matches)` at L11. All facts consistent with both manifests.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-evidence-facts-ar-s26.md` | created (this report) |

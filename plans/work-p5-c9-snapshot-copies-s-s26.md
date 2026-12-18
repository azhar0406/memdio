# P5-C9-SNAPSHOT-COPIES-S-S26 — all snapshot copies of c9-no-tolerance-grep.txt

**Task:** Locate all snapshot copies of `phase5-results/c9-no-tolerance-grep.txt` and record their
sizes and SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. All matches and
re-hashes are static reads.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. All copies (exact name `c9-no-tolerance-grep.txt`), re-measured live

A live `find` (excluding `.venv`) returns **4 copies**, all **byte-identical**:

| # | Path | Size | Lines | SHA-256 | Git | mtime |
|---:|---|---:|---:|---|---|---|
| 1 (live) | `phase5-results/c9-no-tolerance-grep.txt` | 720 B | 13 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | tracked | 2026-12-16 18:45:20Z |
| 2 | `…/source-snapshot-s24/tree/phase5-results/c9-no-tolerance-grep.txt` | 720 B | 13 | (identical) | tracked | same |
| 3 | `…/source-snapshot-final-s24/tree/phase5-results/c9-no-tolerance-grep.txt` | 720 B | 13 | (identical) | tracked | same |
| 4 | `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c9-no-tolerance-grep.txt` | 720 B | 13 | (identical) | tracked | same |

**Every copy** carries the same SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`
(720 B / 13 L). All 4 are git-tracked and clean.

## 2. Manifest membership (final-s24 manifest)

Querying `phase5-results/source-snapshot-final-s24/manifest.json` for paths ending in
`c9-no-tolerance-grep.txt` found **2 entries**, both 720 B / sha `a3e5cb74…`:

1. `phase5-results/c9-no-tolerance-grep.txt` (= copy #1, live canonical)
2. `phase5-results/source-snapshot-s24/tree/phase5-results/c9-no-tolerance-grep.txt` (= copy #2)

So the final-s24 manifest lists the **live** copy and the **s24-snapshot-tree** copy. The two
additional on-disk copies (#3 and #4) are the final-s24 tree's own nesting of the live path (#3) and
of the nested s24 path (#4) — i.e. they are the *contents* already enumerated at #1 and #2. None is
a divergent re-record.

## 3. Why the live file has no separate "final" variant

`c9-no-tolerance-grep.txt` (the live canonical) was recorded before the final freeze
(2026-12-16T18:45Z mtime). Since then it has not been re-recorded, so the live bytes **are** the
final bytes. That is why all 4 on-disk copies share one SHA — there is no divergent `-final-`
rewrite (unlike some other families). No snapshot contains a *different* version of this file.

## 4. Conclusion

`c9-no-tolerance-grep.txt` has **4 on-disk copies** — one live (`phase5-results/c9-no-tolerance-grep.txt`)
and three under snapshot trees — and **all 4 are byte-identical** at 720 B / 13 L / SHA-256
`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, all git-tracked and clean. The
final-s24 manifest lists 2 of them (#1 live and the s24-tree copy #2); the other two on-disk paths
are the final-s24 tree's re-embedding of those same bytes. **0 divergent copies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
# Review — P5 C9 snapshot-copy inventory T (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Qualify the historical claim that the file “was never re-recorded.”** The live mtime is 2026-12-16T18:45:20Z and all copies have the same bytes; the snapshot manifests establish the captured versions. Those facts do not, on their own, prove that the file was never rewritten/re-recorded after that time (for example, a rewrite could preserve the timestamp). State the observable facts—that the current canonical file and all snapshot copies are byte-identical and that the final manifest records the same digest—or cite authoritative history for the “never re-recorded” assertion. Avoid inferring that the file is “final” solely from mtime.

## Verified

- Exact-name enumeration outside `.git` and `.venv` finds four paths: one canonical and three snapshot-tree copies. Each is 720 bytes / 13 lines, SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, tracked and clean.
- The final-s24 manifest lists exactly the two stated paths (canonical and s24-tree copy) with the matching size and digest. The other paths are the final snapshot's copies/nesting of the same bytes.
- `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.

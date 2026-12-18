# Review — P5 C2 evidence lines 1–19 (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Qualify the snapshot chronology at `plans/work-p5-c2-l1-19-bg-s26.md:32–34,121`: the timestamps and missing manifest entries/tree copies are observable, but a current filesystem timestamp alone does not establish why the snapshot omitted the file.
2. Bound the exhaustive claim at `:124` that no document records a different size or hash. State the documents or search checked rather than making an unsupported repository-wide assertion.

## Verified

The 19-line raw excerpt is exact; file hashes, size, 148-line count, blob and per-line byte offsets match. Both cited snapshot manifests lack the entry and copies. No source or Git state was changed; no benchmarks were run. Memdio search and both note-saving attempts failed because its database was locked.

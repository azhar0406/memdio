# Review — P5 C8 red evidence lines 61–120 (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct path uniqueness at `plans/work-p5-c8-red-l61-120-bj-s26.md:12–15`: three snapshot-tree copies share the basename, as the report itself recognizes at lines 33–35. Identify the canonical target instead.
2. Correct the byte descriptions at `:206–210`: the single quotes around `maturin build` have no backslash escapes in the evidence, and line 101 has `{key}`, not `{{key}}`.
3. Replace the unexpanded `{span:,}` at `:268` with the verified 3,211-byte span. Bound the repository-wide no-conflicting-document claim at `:257` to an identified search.

## Verified

The 60-line raw excerpt, whitespace, offset table, size, line count and hashes match. No source or Git state was changed; no tests or benchmarks were run. Memdio search worked, but saving the review note failed twice because its database was locked.

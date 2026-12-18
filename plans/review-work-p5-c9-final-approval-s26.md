# Review — P5 C9 final approval (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c9-final-approval-s26.md` (6,640 B; SHA-256
`f915c48a9b5f6a2b16b9f74e83b6b8383def7792c0f6c18689f6c14ce9e3ae48`) against the live artifact,
criterion/scope records, status/INDEX rows, and the complete seven-review cutoff census.

## Required changes

1. **Replace the false hash-search and required-change claim at report `:30`.** Among the seven
   C9-scoped reviews at the cutoff, none contains the literal lowercase string `sha256`. The named
   14:06:43Z review contains `SHA-256` only at `:11`, referring to “both cited report sizes and
   ... hashes,” not to this artifact's identity. Its sole required change at `:7` is to make the
   **C15 set check error-aware**; it does **not** demand a C9 path+size+hash binding. Substantiate
   the binding gap with the actual review census instead: the approved s23 audit names and verifies
   the artifact but records no size/hash, and the other approved reviews likewise do not pin all
   three identity fields. The no-approved-artifact-hash-binding conclusion can remain.

2. **Correct the 14:06:43Z review summary at report `:43`.** “Demanded reproducible/time-bounded
   census, revalidated leads, restored gates” is not what
   `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` requires. Its only RC is to make the C15 set
   check error-aware by checking inputs/readability, nonempty globs, and producer statuses rather
   than trusting `diff` alone. Use that requirement, or move any differently sourced phrases to
   their actual review with a citation. The successor fix2 was still unreviewed at 14:41:45Z; its
   later review at 16:46:32Z does not alter that cutoff fact.

3. **Correct the snapshot ID quoted at report `:31`.** `status.md:951` records
   `p5-stable-s24-20261217T043400Z-07a76158`, not
   `p5-stable-s24-202617T043400Z-07a76158`. Restore the missing `12` in the date component.

## Independently verified

- `phase5-results/c9-no-tolerance-grep.txt` is **720 B**, SHA-256
  `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, tracked and clean, with
  mtime 2026-12-16T18:45:20Z. Its exact command, tool versions, UTC, scope note, exit marker, and
  empty-output statement match. It is the only top-level C9 artifact.
- Criterion `:13` and `decisions.md:161–162` establish the exact local-only file set and exclusion.
  `INDEX.md:19` still has the quoted stale untracked/wrong-command assessment.
- Exactly seven C9-scoped reviews existed before the cutoff. Their timestamps and verdicts match,
  including the newest APPROVED exit-marker review at 14:36:41Z with no required changes. That
  review reran all three exact commands and explicitly limits its conclusion to the recorded scopes
  and inverted-grep interpretation.
- The 13:53:43Z approval and 14:17:03Z session report contain the stated green observations. No
  approved review in the cutoff census pins the artifact's 720-B size and `a3e5cb74…` hash together.

The binding-gap and latest-verdict conclusions are supportable after these corrections. No test
bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written.

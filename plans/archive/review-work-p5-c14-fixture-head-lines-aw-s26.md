# Review — P5 C14 fixture head lines AW (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c14-fixture-head-lines-aw-s26.md` (9,057 B / 165 lines; SHA-256
`0c3f4715138e3fd296a64a944a72096a12044a1d5ad48d66a80b81bffc2fd31f`) against the raw JSON, all 24
offset rows, snapshot trees/manifests, Git metadata, and cited records. The requested quotation and measured
facts are exact; three broader statements need correction or qualification.

## Required changes

1. **Correct the unique-basename claim at report `:12–16`.** There are **four** files with basename
   `c14-phase4-schema-fixture.json`: the live canonical file and the three snapshot copies listed later in
   this same report. Replace “the single file in the tree with that basename” with “the single canonical
   non-snapshot match.” The absence of a root-level file and the selected canonical path are correct.

2. **Scope “No file was created” at `:17`.** The report's own Files table says it was created. State that
   no source/evidence path was created, moved, or renamed while resolving the assignment; only the report
   was created.

3. **Qualify “No document states a different size or hash for this path” at `:141`.** Historical documents
   do record other hashes in connection with this path: `review-p5-c14-repro-recheck-s24.md:16` records
   `1b37e275…`, and `work-p5-c14-fixture-hash-final-census-s24.md:39,45` records `d424815f…` as a mismatch.
   Later records identify such values as provenance errors rather than alternative live JSON hashes. Replace
   the universal statement with “None of the above cited records disputes the measured live identity,” and
   disclose the historical misattributions if broader coverage is intended.

## Independently verified

`phase5-results/c14-phase4-schema-fixture.json` is pure ASCII, **9,403 B**, with **275 LF bytes and 276
physical lines**; L276 is an unterminated `}`. SHA-256 is
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`, MD5 is
`02e3f82f70c7dc30296e0f759c0eb889`, and the reported blob, tracked/clean state, single commit, timestamps,
and mode match. All three snapshot copies are byte-identical; final-s24 has two matching manifest entries
and stable-s24 one, all with the stated size/hash/mode/origin.

The fenced block reproduces **L1–L24 exactly**. Every character/byte count, inclusive offset, and
leading/trailing-space value matches. Content bytes 0–567 total 568 B and L24's LF is at byte 568. The JSON
parses strictly, has ten CLI options, four fixtures with five round-doc paths each, seven entries in each
`checks` array plus a separate passing reaggregation check, and top-level `overall: "PASS"` immediately
before the final `}`. The cited records support the limited claims made about them.

No proof command, fixture check, test body, build, benchmark, network call, source edit, evidence edit, or
Git mutation was performed. Only this review file was written. `memdio search` succeeded.

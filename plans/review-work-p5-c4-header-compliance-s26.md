# Review — P5 C4 header compliance (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c4-header-compliance-s26.md` (SHA-256
`f937637bd17c53cc11a9045748ad2c2b3e2af2c886d833498c73915374f25736`) read-only against both live
C4 artifacts, the cited recheck/review, the six-field header audit, S3, and the approved C4 header-gap
review at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

Both files contain the quoted criterion and exact command, Debian 12 host plus `uname`, one absolute
UTC stamp, and no HEAD/snapshot/manifest/source hash. Their live SHA-256 values remain `8787971e…748b`
and `8d94c63b…f246`. The recorded exit code is 0.

## Required changes

1. **Withdraw the false tool-version gap (`:22`).** Both files have explicit header lines
   `# Interpreter: Python 3.11.2 …` at L9 and `# pytest: pytest 9.2.0` at L10. These satisfy the
   audit's tool rule (`work-p5-evidence-header-audit-final-s24.md:19`), which requires an explicit
   version, not a literal `# tool` label. Header lines being comments does not make them absent.
   Move tool version to the present-field list.

2. **Replace the gap list with the accurate, standard-specific assessment (`:18–25`).** Under the
   established six-field audit, these files are **5/6**: command, tool, host, absolute UTC, and exit
   code are present; **snapshot id/hash is the only wholly absent field**. Qualify that UTC is only a
   compose-time stamp (“runs executed minutes earlier”), not actual per-run start/end as S3
   (`work-p5-rerun-checklist-s23.md:38`) requests, and that exit 0 is at footer L23 (which the
   six-field audit permits). Separately note the absent HEAD and input/source hashes. Do not conflate
   the six-field snapshot requirement with a claim that every standard independently requires both a
   bare HEAD and a snapshot hash.

3. **Rewrite the conclusion and attribution, including removal of the meaningless `"la- la"` text.**
   The cited recheck `:79–83` says C4 is substantively complete against its own approved review
   standard and calls the missing pins a newer-convention consistency gap, not a violation of that
   review standard. Its CHANGES_REQUESTED review requires historical/provenance caution, while the
   later approved recheck-fix keeps C4 as a historical observation without fresh current acceptance.
   State precisely: the four basic CI-plan fields are present; the files are nonconforming with the
   newer six-field snapshot/source-freeze convention and incomplete against stricter S3 start/end and
   reviewed-input-pin expectations. This header finding alone neither invalidates the historical C4
   evidence approval nor establishes fresh current-HEAD acceptance.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.

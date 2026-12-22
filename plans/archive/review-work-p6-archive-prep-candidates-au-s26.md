# Review — P6 archive prep candidates AU (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-archive-prep-candidates-au-s26.md` (3,529 B / 61 lines; SHA-256
`aac06a3e7216b86c93671776e34edcd144561f4bc569f01f738d126827298b03`) against the live filename census,
raw file bytes, and per-file Git state. Every listed candidate row is correct; two scope/status statements
need correction.

## Required changes

1. **Rewrite the read-only confirmation at report `:47–52`.** Raw `git status --porcelain` includes
   untracked files—including the two listed work reports and this report—so it does not show “only” the
   two tracked baseline modifications. “No file was created” also contradicts “The only new artifact is
   this report.” Scope the status statement to tracked files and state that no pre-existing file was
   modified; only the report was created.

2. **Make the four-file census explicitly capture-scoped and self-excluding at `:12–13` and `:56–60`.**
   The output report's own filename contains both `archive` and `prep`, so an unqualified “all live”
   filename filter does not literally yield only the four listed inputs. State that the census covers
   **four pre-existing input files at capture, excluding the output report itself**. Later-created matches
   such as `work-p6-archive-summary-prep-s23-lines-au-s26.md` and
   `review-work-p6-archive-prep-lines-ar-s26.md` postdate this report and are not original omissions; an
   explicit as-of/self-exclusion avoids incorrectly demanding an endlessly changing census.

## Independently verified

The four listed files all have the reported byte sizes, LF/physical line counts, and full SHA-256 values:
2,285 B/40 L/`152012a3…99ee`, 5,709 B/29 L/`fffbd029…9353`, 11,259 B/98 L/`ed754b8d…f046`, and
1,252 B/27 L/`eac9e527…cd59`. All four are LF-terminated. The first two are tracked and clean; the two work
reports are untracked with the expected `??` status. The pairing family and
`plans/archive/CONSOLIDATION-SUMMARY.md` are correctly excluded under the stated basename-token rule.
The stated branch and HEAD match.

No test bodies, builds, benchmarks, network calls, source edits, plan edits, evidence edits, or Git
mutations were performed. Only this review file was written. The initial `memdio search` encountered a
database lock; verification proceeded from live evidence.

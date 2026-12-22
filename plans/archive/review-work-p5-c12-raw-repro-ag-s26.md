# Review — P5 C12 raw repro AG (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-raw-repro-ag-s26.md` (5,246 B / 80 lines; SHA-256
`01f95bf85c9bfd1f3b3eb06685395e14af55981571c1264c95138a3196de94f3`) against the live raw directory,
all input hashes, per-file Git/ignore state, earlier revisions, and cited census records. The requested
13/6/7 measurements and technical evidence are exact; one universal historical claim needs qualification.

## Required change

**Scope “every count previously recorded for it is still correct” at report `:77–78` to the census reports
actually cited, or disclose the known counterexample.** `plans/work-p5-c12-l91-107-bg-s26.md:136` states
that `c12-raw-final-s24-fix2/` contains “exactly those 12 files” and marks that statement ✅. The list on
that same line comprises **13 files**—seven logs plus six non-logs—and the live count is also 13. The four
earlier census citations in this AG report do agree with 13/6/7, so a scoped claim is supported; the
unqualified statement about every previous count is not.

## Independently verified

`phase5-results/c12-raw-final-s24-fix2/` is flat, with **13 ordinary files, zero subdirectories/symlinks,
10,771 total bytes, six tracked files, and seven ignored `.log` files**. Every per-file size, second-level
mtime, and tracked/ignored label matches. Each ignored log resolves to `.gitignore:66` `*.log`; path-specific
porcelain output is empty. The directory mtime and `end_utc.txt` agree at 07:46:11Z, and empty `fmt.log` is
included in the count.

`results.tsv` has seven four-column, headerless rows with the stated step names/timestamps and seven zero
exits in monotone order. All **12/12** `input-hashes.txt` entries match live SHA-256 values. The canonical
loop's L99–L100 cites this raw directory and its contents. The four earlier revision counts are exactly
12/6, 11/5, 6/1, and 6/1, with tracked counts equal to non-log counts. All six cited census/review lines
support the limited claims made about them.

No Rust command, proof step, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was written. `memdio search` succeeded.

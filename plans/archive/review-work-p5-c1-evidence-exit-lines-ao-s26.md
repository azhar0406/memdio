# Review — P5 C1 evidence exit lines AO (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c1-evidence-exit-lines-ao-s26.md` (7,316 B / 115 LF bytes; SHA-256
`313d659cb13c6009347d42af89cce6cbb89a0fb679718d3d15f7527338c6c1a4`) against the raw canonical evidence,
both named C1 variants, Git metadata, and every cited live document. This supersedes the existing approval,
which missed three citation/explanation errors. The requested three-line answer itself is exact.

## Required changes

1. **Correct the L3 scan explanation at report `:61`.** The stated pattern is
   `exit|verdict|PASS|FAIL|ok|result|drift` (case-insensitive). L3 matches **`result` in
   `phase5-results`**, not “check”: `check` is absent from the pattern and does not contain `ok`.

2. **Repair the nonexistent citation at `:89`.** `plans/work-p5-review-status-check-s26.md` does not exist.
   The intended live source is **`plans/work-p5-c1-review-status-check-s26.md:70`**, which does record the
   stated 3,003 B / 51 L / mtime / hash-prefix / tracked / `dfdef82` facts.

3. **Correct the final-s24 summary location at `:75`.** In `c1-goldens-check-final-s24.txt`, the heading
   **`VERIFY SUMMARY:` is L77**; L78–L79 are its run-1/run-2 detail lines. The primary per-run exit lines
   are correctly identified as L61 and L72.

## Independently verified

`phase5-results/c1-goldens-check.txt` is tracked and clean, **3,003 B / 51 LF-terminated lines**, with zero
CR bytes, SHA-256 `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`, HEAD blob
`4dea9ae1ac7a85b49de786a116e95de40463f2fb`, last commit `dfdef82`, mode 644, and the stated mtime/birth.

Exactly three result lines are quoted correctly: L33 `Exit code     : 0  →  PASS`, L37
`--check OK: no drift`, and L38 `EXIT=0`. Their character/byte counts and inclusive zero-based offsets all
reproduce: **26/28 at 1900–1927**, **20/20 at 2106–2125**, and **6/6 at 2127–2132**. L33 has five spaces
after `Exit code` and two on each side of the arrow; none has leading/trailing whitespace. The broad scan
returns exactly L2, L3, L4, L33, L37, and L38, and uppercase `FAIL` occurs zero times.

The one-run/UTC/HEAD/dirty-worktree description, historical-note citations, C1 variant sizes, other
cross-checks, and INDEX row are supported. The proof command was not rerun.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was replaced. The initial `memdio search` encountered a database lock;
verification proceeded from live evidence.

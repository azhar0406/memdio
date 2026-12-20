# Review — P6 C4 rewrite fix3 review prep, s24

**Verdict: CHANGES_REQUESTED.** The prep captures the strict-gate RC and useful review questions, but incorrectly tells the reviewer that the historical snapshot-layer breakdown is wrong.

## Required change

**Correct the snapshot classification and historical-count characterization** (`plans/work-p6-c4-rewrite-fix3-prep-note-s24.md:69–93,153–158,162–166`). The retained 09:50 JSON has three distinct scanned tree layers with 86 failures each: the standalone s24 tree, the final snapshot's own plans, and the s24 tree nested within the final snapshot. Counting 172 recursively under the final snapshot *includes* its nested layer; it is not evidence of only two layers or a contradiction of 3×86. Also, fix3 explicitly dates its 2,111-file count to the 08:56 capture and calls counts time-bound; do not describe the later 2,224-file count as proving the historical value is restated as current. Preserve a request to rerun for current totals without retroactively invalidating the earlier capture.

## Verified

The retained scan records 2,224 files, 890 targets and 531/0/359; the 258/100/1 partition and strict warning semantics reproduce. The controlling-review RC requires acceptance-owner authorization for a WARN-tolerant non-strict route and keeps L3 distinct. No source/evidence edits, Git mutation, tests or benchmarks were performed.

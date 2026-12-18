# Phase 5 INDEX Criterion 11 row vs. live evidence identity (s26)

**Scope:** Read-only comparison of Criterion 11's `phase5-results/INDEX.md` entry against the
current evidence file and Git identity. No source, evidence, or index file was changed.

## Live evidence identity

The expected evidence file exists at `phase5-results/c11-no-conditional-ecc-grep.txt`. Live
`wc`/SHA-256 checks give **399 bytes, 9 lines**, SHA-256
`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`; it is Git-tracked and has
no working-tree status entry. Its copy under the frozen s24 snapshot exists and is byte-identical.
The identity and tracking facts are also captured in the C11 identity report
(`plans/work-p5-ev-c11-identity-s26.md:6–17`; `plans/work-p5-c11-header-s26.md:12–18`). The live
evidence contains the expected inverted-grep command, required tool/host/time header, exit 0, and
empty output (`phase5-results/c11-no-conditional-ecc-grep.txt:1–9`).

## INDEX comparison

`phase5-results/INDEX.md:21` names the expected evidence basename plus a “pointer to c4” and marks the
entry **PRESENT**. The filename and presence claim match the live file. The row does not publish a
size, line count, hash, or tracking claim, so there is no row-level identity value for those fields
to contradict. Its generic C4 pointer can be resolved by the adjacent Criterion 4 entry, which names
the two local codec-matrix evidence files (`phase5-results/INDEX.md:14`).

**Mismatch in the INDEX's C11-related identity/accounting text:** its global presence-check note says
that `git ls-files phase5-results` lists only `local-evidence.md` and `INDEX.md` as committed and
groups `c11` among the untracked files (`phase5-results/INDEX.md:5`). That claim is false for the
current tree: `git ls-files --stage` lists
`phase5-results/c11-no-conditional-ecc-grep.txt` (mode `100644`, blob
`004f8a83f6d800016d71de4d8e8e76616075dcbd`), and `git status --porcelain` for the evidence file is
empty. Treat the line-5 tracking inventory as stale/inaccurate for C11; it does not invalidate the
row-21 **PRESENT** locator.

## Boundary

This is an evidence-identity comparison, not criterion approval. Criterion 11 requires the inverted
grep to exit 0 **and** the parity tests to pass (`plans/phase5-exit-criteria.md:15`). The latest exit
table still labels C11 “PASS (local) — condition met, not re-approved,” and the current conditional
status report says a fresh review must re-issue the criterion verdict
(`plans/work-p5-exit-table-s26.md:77,100`; `plans/work-p5-c11-conditional-s26.md:15–28`). The INDEX's
PRESENT status therefore reports artifact presence, not C11 approval.

## Conclusion

**Row 11's evidence filename and PRESENT status match the live C11 artifact.** The concrete mismatch
is the INDEX line-5 inventory, which incorrectly calls the tracked, clean C11 evidence file
untracked. The row itself does not encode the file's size/hash, and this comparison makes no change
to the index or evidence.

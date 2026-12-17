# Review — Phase 5 C1 snapshot evidence, session 24

**Verdict: CHANGES_REQUESTED.** Both golden checks genuinely pass and the output/header facts are accurate, but this file is a live-worktree observation, not evidence attributable to the cited stable snapshot. A later project record already classifies it as historical and supersedes it with a separately frozen run.

## Required change

**Correct the evidence attribution and final-acceptance status.** The commands execute `memdio-rs/tests/gen_parity_goldens.py` and its live input/golden paths under `/home/node/work/memdio`; they do not execute under `phase5-results/source-snapshot-s24/tree/`. Recording the snapshot manifest's SHA-256 does not prove that the live inputs matched those snapshot bytes at 07:45, and the record has no before/after hashes for the generator and golden inputs/outputs. Accordingly:

- Label `phase5-results/c1-goldens-check-s24.txt` and `plans/work-p5-c1-snapshot-evidence-s24.md` as **historical live-tree checks; snapshot hash cited for reference only**, not final snapshot-attributed C1 acceptance evidence.
- Reconcile them with `plans/work-p5-c1-c2-rerun-fix2-s24.md:43,340–342`, which explicitly gives that historical classification and names the later 07:47:58Z C12-frozen-state run as its C1 evidence. Point to that reviewed frozen evidence or capture a durable C1 result with the same before/after frozen input hashes, exact run identity, complete output and exit codes. Do not infer retroactive snapshot provenance from the manifest digest alone.

## Independently verified

From `/home/node/work/memdio`, I reran the exact command twice; each printed `--check OK: no drift` and exited 0. HEAD remains `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, and the live snapshot manifest still hashes to `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`, matching the header. The evidence contains both output lines and both zero exit codes. These reproductions validate current golden determinism, not the claimed 07:45 snapshot attribution. No source or Git state was modified and no benchmark was run.

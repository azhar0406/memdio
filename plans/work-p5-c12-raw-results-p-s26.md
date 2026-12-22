# P5-C12-RAW-RESULTS-P-S26 — sha256 and size of `phase5-results/c12-raw-final-s24/results.tsv` and its fix2 copy (live)

**Task:** Verify the sha256 and size of `phase5-results/c12-raw-final-s24/results.tsv` and the fix2 copy
(`phase5-results/c12-raw-final-s24-fix2/results.tsv`) live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `nl`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both `results.tsv` files were re-measured live. Each is **tracked and clean**, and the recorded
sizes / line counts / SHA-256 hashes are reproduced exactly.

## Evidence files

### 1. `phase5-results/c12-raw-final-s24/results.tsv`

| Property | Value |
|---|---|
| Size (bytes) | **336** |
| Lines (`wc -l`) | 7 |
| SHA-256 | `7a4bc8de32f36256b224dca99a41c2721fd18ae447c24a959c0884dc043dc1bb` |
| Git blob | `32a49a39cc95a91e34d17b29c7b5ca7df016dd00` |
| Tracked / clean | yes / 0 changes |

Content (TSV, columns `step\tstart_utc\tend_utc\texit`): rows for `fmt`, `clippy`, `test`, `machete`,
`deny`, `chain_all_five` — all `exit 0`.

### 2. `phase5-results/c12-raw-final-s24-fix2/results.tsv` (the fix2 copy)

| Property | Value |
|---|---|
| Size (bytes) | **352** |
| Lines (`wc -l`) | 7 |
| SHA-256 | `283d66a7fe05a339e2efab7a31ccf88113bb830630ee4db069ce37468fadaf50` |
| Git blob | `de1e1ba803de5efd0ed7681ab0dd230593310e6c` |
| Tracked / clean | yes / 0 changes |

Content (TSV, columns `step\tstart_utc\tend_utc\texit`): rows for `fmt`, `clippy`, `test`, `machete`,
`deny`, `maturin`, `pytest` — all `exit 0`.

## Cross-check

- The two files are distinct: different byte counts (336 vs 352), different SHA-256, and different step
  sets (s24 has a `chain_all_five` row; fix2 has `maturin` + `pytest` rows). Their blobs differ,
  confirming they are separate tracked objects.
- Both are committed (`git ls-files --error-unmatch` succeeds for each; `git rev-parse HEAD:<path>`
  resolves a blob), so the hashes are the committed-tree hashes, not just working-tree values.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file under `phase5-results` was created, moved, deleted, or
modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Both `results.tsv` files were recorded live: `c12-raw-final-s24/results.tsv` is **336 B / 7 L**
(sha256 `7a4bc8de…dc1bb`), and its fix2 copy `c12-raw-final-s24-fix2/results.tsv` is **352 B / 7 L**
(sha256 `283d66a7…daf50`). Both are tracked and clean; the values reproduce exactly.

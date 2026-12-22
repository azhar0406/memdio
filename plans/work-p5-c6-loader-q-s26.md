# P5-C6-LOADER-Q-S26 — Line count and sha256 of `tests/test_loader_pipeline_parity.py` (live)

**Task:** Verify the line count and SHA-256 of `tests/test_loader_pipeline_parity.py` live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_loader_pipeline_parity.py` was measured live. It is **485 lines** / **18,049 bytes** with
SHA-256 `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0`, and it is **tracked and
clean** (blob `de8c8cfc…`).

## Identity

| Property | Value |
|---|---|
| Path | `tests/test_loader_pipeline_parity.py` |
| Lines (`wc -l`) | 485 |
| Bytes | 18,049 |
| SHA-256 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` |
| Git blob | `de8c8cfcf0edd2028d40666793c0dd1dd332a47a` |
| Tracked / clean | yes / 0 changes |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run;
no test or benchmark was executed. The only new artifact is this report.

## Conclusion

`tests/test_loader_pipeline_parity.py` is **485 lines / 18,049 bytes**, SHA-256
`ce94813c…76d0`, tracked and clean. The values were reproduced live with `wc` and `sha256sum`.

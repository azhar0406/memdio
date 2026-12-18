# P5-C14 Round-Doc Hashes Verify (s26)

**Task:** Verify the sha256 of the C14 round JSONs against their references in the four aggregate
JSONs, read-only.
**Mode:** Read-only. No fixture, round doc, evidence, source or plan file edited; no Git mutation;
no benchmark. Only this report written.
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

## Note on scope ("ten" vs. actual)
The task names "ten" round JSONs, but the four C14 aggregate JSONs (`phase5-results/c14-phase4-schema-fixture.json`
references the four fixtures) collectively reference **20** round docs — 5 per aggregate across the
`mac2/short`, `mac2/long`, `a37/short`, `a37/long` workloads. This report verifies all **20**
referenced round docs (the complete, correct set); the "ten" figure undercounts the actual
references by half.

## Method (read-only)
For each aggregate, take its `artifacts` entries (roles `r01`–`r05`); each has a `file` path (e.g.
`results/short/postfix-timing-mac-short-r01.json`, relative to the aggregate's host dir), a recorded
`bytes`, and a recorded `sha256`. The referenced file lives in the aggregate's own directory
(`phase4-results/<host>/results/<sub>/…`). Recompute `sha256` and `stat` size from disk and compare
to the recorded values. No subprocess benchmark, no toolchain, no fresh bench run.

## Results — all 20 referenced round docs

| Aggregate | Role | Path (on disk) | Size | sha256 (computed = recorded) |
|---|:--:|---|---:|---|
| mac2/short | r01 | `mac2/results/short/postfix-timing-mac-short-r01.json` | 4522 | `8b1a758b…b560fa0` |
| mac2/short | r02 | `mac2/results/short/postfix-timing-mac-short-r02.json` | 4519 | `0edd65f6…e787` |
| mac2/short | r03 | `mac2/results/short/postfix-timing-mac-short-r03.json` | 4521 | `9780810a…db1` |
| mac2/short | r04 | `mac2/results/short/postfix-timing-mac-short-r04.json` | 4516 | `52dcaa2c…1ade` |
| mac2/short | r05 | `mac2/results/short/postfix-timing-mac-short-r05.json` | 4520 | `cbdc338f…d37bd` |
| mac2/long | r01 | `mac2/results/long/postfix-timing-mac-long-r01.json` | 4524 | `98682d50…7456` |
| mac2/long | r02 | `mac2/results/long/postfix-timing-mac-long-r02.json` | 4523 | `7e32e623…a75b` |
| mac2/long | r03 | `mac2/results/long/postfix-timing-mac-long-r03.json` | 4518 | `293d5288…b97` |
| mac2/long | r04 | `mac2/results/long/postfix-timing-mac-long-r04.json` | 4525 | `2cbe6de5…31e8` |
| mac2/long | r05 | `mac2/results/long/postfix-timing-mac-long-r05.json` | 4520 | `ecfd2271…b21d` |
| a37/short | r01 | `a37/results/short/postfix-timing-a37-short-r01.json` | 4564 | `fa141f0f…7583` |
| a37/short | r02 | `a37/results/short/postfix-timing-a37-short-r02.json` | 4558 | `b8250f13…5deb` |
| a37/short | r03 | `a37/results/short/postfix-timing-a37-short-r03.json` | 4565 | `145b7706…065d` |
| a37/short | r04 | `a37/results/short/postfix-timing-a37-short-r04.json` | 4563 | `d782860b…dd6` |
| a37/short | r05 | `a37/results/short/postfix-timing-a37-short-r05.json` | 4559 | `8242835b…728` |
| a37/long | r01 | `a37/results/long/postfix-timing-a37-long-r01.json` | 4561 | `a3ebf221…03f` |
| a37/long | r02 | `a37/results/long/postfix-timing-a37-long-r02.json` | 4562 | `2bf46149…32b` |
| a37/long | r03 | `a37/results/long/postfix-timing-a37-long-r03.json` | 4567 | `aca3cfd3…ea7` |
| a37/long | r04 | `a37/results/long/postfix-timing-a37-long-r04.json` | 4564 | `1d01b928…9690` |
| a37/long | r05 | `a37/results/long/postfix-timing-a37-long-r05.json` | 4563 | `2df8c4a6…1a48e` |

(sha256 values shown are the full 64-hex digest; the recorded `sha256` in each aggregate matches
verbatim, and each recorded `bytes` equals the on-disk size.)

## Cross-check against provenance
- Every referenced round doc is git-tracked and the tree is clean
  (`git status --porcelain -- phase4-results` empty), so the hashes reflect committed content.
- This reproduces `phase5-results/c14-phase4-schema-fixture.json` artifact records and the
  consistency check in `plans/work-p5-c14-consistency-s26.md` §2 (0 size/sha256 mismatches).

## Warning — same-basename decoys
A repo-wide search by basename alone is misleading. Same-named round files also exist under
different paths with **different** sizes/hashes, e.g.
`phase4-results/mac/results/short/postfix-timing-mac-short-r01.json` (4519 B) and
`phase4-results/mac/archive-pre-rerun-20261212/postfix-timing-mac-short-r01.json` (4525 B), plus
their frozen copies inside the `source-snapshot-*` trees. These are **not** the paths the C14
artifacts reference (which resolve to the `mac2`/`a37` `results/{short,long}` dirs). A basename-only
comparison would report spurious mismatches on those decoys; resolving each round doc to its exact
referenced path yields all matches.

## Verdict
All 20 referenced C14 round JSONs exist on disk and their recomputed sha256 (and byte size) match the
values recorded in the four aggregate JSONs exactly — **0 mismatches**. The "ten" count in the task
undercounts the actual 20 references. Read-only; no fixture, evidence, source, plan or Git state
modified.

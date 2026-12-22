# P5-C6-MATRIX-S26 — Do any of the 16 c6-loader-contract matrix files exist? (read-only)

**Task:** Check, read-only, whether any of the 16 expected
`c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` CI-matrix evidence files
exist in the live tree.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network; no cargo/pytest/benchmark run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. The 16 expected names (canonical expansion)

`c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` expands to 2 × 4 × 2 =
**16** names:

```
c6-loader-contract-USE_RUST0-py311-ubuntu.txt   c6-loader-contract-USE_RUST0-py312-ubuntu.txt
c6-loader-contract-USE_RUST0-py313-ubuntu.txt   c6-loader-contract-USE_RUST0-py314-ubuntu.txt
c6-loader-contract-USE_RUST0-py311-macos.txt    c6-loader-contract-USE_RUST0-py312-macos.txt
c6-loader-contract-USE_RUST0-py313-macos.txt    c6-loader-contract-USE_RUST0-py314-macos.txt
c6-loader-contract-USE_RUST1-py311-ubuntu.txt   c6-loader-contract-USE_RUST1-py312-ubuntu.txt
c6-loader-contract-USE_RUST1-py313-ubuntu.txt   c6-loader-contract-USE_RUST1-py314-ubuntu.txt
c6-loader-contract-USE_RUST1-py311-macos.txt    c6-loader-contract-USE_RUST1-py312-macos.txt
c6-loader-contract-USE_RUST1-py313-macos.txt    c6-loader-contract-USE_RUST1-py314-macos.txt
```

(Same 16-name set is enumerated in `plans/work-p5-c4-c7-mapping-s23.md` rows C01–C16, C6 column,
and in `phase5-ci-evidence-plan.md` §L59.)

## 2. Live existence check

| Search scope | Command | Result |
|---|---|---|
| `phase5-results/c6-loader-contract-*` | `ls` | **no match** |
| whole repo (excl `.venv`) | `find . -name 'c6-loader-contract*'` | **0 files** (find exit 1 = none) |
| `git ls-files` (tracked) | — | none of the 16 tracked |

**Count of the 16 names present live: 0 / 16.**

## 3. What does exist for C6

The live tree has exactly **one** C6 evidence file:
- `phase5-results/c6-loader-pipeline-parity-s24.txt` — 1,895 B, SHA-256
  `f157e654…08c0`, a single local run of
  `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py`
  (`12 passed`, `EXIT CODE: 0`), captured at HEAD `64fae9b` on host `a7yr9xquq7` (Debian
  py3.11). This is the **local-only** loader-contract evidence, **not** one of the 16
  `{USE_RUST}×{py3x}×{os}` CI matrix files.

## 4. INDEX.md state

`phase5-results/INDEX.md` row 6 (Loader contract) reads:
`c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt (16)` — **PENDING**.
This is consistent with the live tree: none of the 16 matrix files are present. (INDEX row 6 is
therefore accurate on the "0 of 16 present / PENDING" point; the local
`c6-loader-pipeline-parity-s24.txt` is a separate local-only artifact not counted among the 16.)

## Conclusion

**0 of the 16** `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` matrix
files exist in the live tree (live `phase5-results/` and tracked index). The only C6 evidence on
disk is the single local run `c6-loader-pipeline-parity-s24.txt` (1,895 B, 12 passed, exit 0),
which is not a member of the 16-cell matrix. The C6 16-file CI matrix remains **PENDING /
not-yet-produced**, matching `INDEX.md:16`.
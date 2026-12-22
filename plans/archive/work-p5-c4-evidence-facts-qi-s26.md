# P5 C4 — evidence-file facts QC (qi, s26)

**Task:** verify live that the C4 RUST0 and RUST1 evidence records are 2,818 B and 2,817 B, both 34
lines, and write `plans/work-p5-c4-evidence-facts-qi-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark or pytest run.
**Capture:** 2026-12-18T03:32Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**Both records exist live with exactly the stated sizes and line counts.**

| File | Bytes | Lines | Verdict |
|---|---:|---:|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818** | **34** | **VERIFIED** |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817** | **34** | **VERIFIED** |

| Property | RUST0 | RUST1 |
|---|---|---|
| Absolute bytes (`stat -c %s`) | 2,818 | 2,817 |
| `wc -l` / `wc -c` | 34 / 2,818 | 34 / 2,817 |
| `awk END{NR}` (independent count) | 34 | 34 |
| Trailing newline | yes (`\n`) | yes (`\n`) |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob (`git ls-files -s`) | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | yes / yes (`git status --porcelain` empty) | yes / yes |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z | same commit |
| Final-snapshot copy | present, 2,818 B, identical SHA-256 | present, 2,817 B, identical SHA-256 |
| s24-snapshot copy | absent (0 files) | absent (0 files) |

The two files differ by exactly one byte, which matches their only structural difference: the
`MEMDIO_USE_RUST=0` vs `=1` command line and header title are the same length, while the pytest
wall-clock differs (`12 passed in 14.66s` vs `12 passed in 9.34s` — 9 vs 8 characters, +1 byte in
RUST0). Both are 34 lines.

## 1. Content facts (read, not executed)

| Claim in the files | Live check |
|---|---|
| `Recorded (UTC): 2026-12-17T04:35:06Z` | mtimes 04:35:42Z / 04:35:51Z — consistent ("runs executed minutes earlier") |
| Interpreter `Python 3.11.2` (`.venv/bin/python`) | `.venv/bin/python --version` → `Python 3.11.2` |
| `pytest 9.2.0` | `.venv/bin/python -c "import pytest;print(pytest.__version__)"` → `9.2.0` |
| Command `MEMDIO_USE_RUST={0,1} MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | the referenced test file exists (22,337 B) and defines **12** test functions |
| 12 required test names | the 12 names listed in each record match the 12 `def test_*` functions in `tests/test_codec_parity_matrix.py` |
| `12 passed` / exit code 0 | inside the `--- BEGIN FULL OUTPUT ---` … `--- END FULL OUTPUT ---` block both records print `12 passed` and `Exit code: 0` |
| "the string `skipped` does not appear anywhere in the run output" | scoped to the output block: **0** occurrences in each file; the three whole-file occurrences are the author's own footer lines (`0 skipped`, the skip-policy sentence) |
| Two files are the whole C4 local set | `phase5-results/c4-*` = exactly these two; `phase5-results/INDEX.md:14` lists the same pair as **PRESENT (local Debian py3.11)** |

No range check, pytest re-run or timing re-measurement was performed — the task is the size/line fact
set, and re-running would create new evidence rather than verify the recorded ones.

## 2. Notes

- **Snapshot asymmetry (not a defect of the evidence):** the copies live in
  `phase5-results/source-snapshot-final-s24/tree/phase5-results/` (2 files, byte-identical) but not in
  `phase5-results/source-snapshot-s24/tree/` (0 files). The earlier snapshot predates the C4 capture,
  which is consistent with the recorded 2026-12-17 04:35Z timing.
- **Pairing:** C4 is recorded as local-only Debian py3.11 evidence (`INDEX.md:14`, `:50`); the two
  files are the complete local pair, and no other C4 cell exists in the tree.
- The s24 worktree also contains two stray copies at the repository root (`tmp_c4_rust0.txt`,
  `tmp_c4_rust1.txt`); they are outside `phase5-results/` and were not treated as evidence.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git ls-files -s`, `git log`, `git status`,
`ls`, `find`, `awk`, `sed`, `grep`, `od`, `.venv/bin/python --version` and a read-only
`import pytest` version print. Caveats: (a) the worktree is shared and volatile; (b) sizes and line
counts are as of 2026-12-18T03:32Z and the files are tracked and clean, so any later change would
show in `git status`.

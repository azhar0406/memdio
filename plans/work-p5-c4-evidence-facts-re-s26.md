# P5 C4 — codec-matrix evidence facts, second dedicated pass (re, s26)

**Task:** verify live that `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` is 2,818 B
and `…-USE_RUST1.txt` is 2,817 B, each 34 lines; write `plans/work-p5-c4-evidence-facts-re-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark or pytest run.
**Capture:** 2026-12-18T03:43:39Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

| File | Bytes | Lines | SHA-256 (first 8) | Verdict |
|---|---:|---:|---|---|
| `…USE_RUST0.txt` | **2,818** | **34** | `8787971e` | **VERIFIED** |
| `…USE_RUST1.txt` | **2,817** | **34** | `8d94c63b` | **VERIFIED** |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 RUST0 = 2,818 B | **VERIFIED** | `stat -c %s`, `wc -c` and `git cat-file -s HEAD:…` all return 2,818 |
| K2 RUST0 = 34 lines | **VERIFIED** | `wc -l` 34, `awk END{NR}` 34, `grep -c ""` 34; last byte `\n` |
| K3 RUST1 = 2,817 B | **VERIFIED** | `stat -c %s`, `wc -c` and `git cat-file -s HEAD:…` all return 2,817 |
| K4 RUST1 = 34 lines | **VERIFIED** | `wc -l` 34, `awk END{NR}` 34, `grep -c ""` 34; last byte `\n` |
| K5 SHA-256 / blob identities | **VERIFIED** | `8787971e9884…d42b748b` (blob `46270b04…`) and `8d94c63ba0a6…3485f246` (blob `0b56d602…`) |
| K6 Tracked, committed, clean, mtimes | **VERIFIED** | Both from `dfdef82` (2026-12-17 08:28:07Z); porcelain empty; mtimes 04:35:42Z and 04:35:51Z |
| K7 Final-snapshot copies byte-identical; earlier s24 snapshot has none | **VERIFIED** | `source-snapshot-final-s24/tree/phase5-results/` holds both at 2,818 / 2,817 B with the same digests; `source-snapshot-s24/tree/…` holds **0** c4 files (captured 04:34Z, one minute before the runs) |
| K8 The pair is the complete local C4 set | **VERIFIED** | `phase5-results/c4-*` expands to exactly these two files; `phase5-results/INDEX.md:14` lists the same pair as **PRESENT (local Debian py3.11)** |
| K9 Content: the two records differ only in `USE_RUST=0`/`=1`, the file name echo and the wall-clock | **VERIFIED** | `diff` reports four changed line pairs (L1, L2, L8, L21); L1/L2/L8 differ only by the `0`/`1` digit, L21 is `12 passed in 14.66s` vs `12 passed in 9.34s` |
| K10 The one-byte size delta is fully explained | **VERIFIED** | `14.66s` is 6 characters and `9.34s` is 5, so RUST0 is exactly one byte longer; no other line changes length |
| K11 Recorded interpreter/pytest match the environment | **VERIFIED** | Both record `Python 3.11.2`, `pytest 9.2.0`; `.venv/bin/python --version` → 3.11.2, `import pytest` → 9.2.0 |
| K12 Both records show the 12-test matrix passing under the hard-fail gate | **VERIFIED as recorded** | Each output block prints `12 passed`, a `12 passed in …s` summary and `Exit code: 0`; the 12 `test_…` names in each block are exactly the 12 `def test_*` functions of `tests/test_codec_parity_matrix.py` (the only other test-prefixed token is the `pytest_asyncio/plugin.py` warning path), and `MEMDIO_PARITY_REQUIRE=1` removes the skip path |

**Count:** 12 of 12 claims verified (K12 as recorded text — the suite was not re-run), 0 partial,
0 wrong. Two minor notes (D1–D2).

## 1. Identity

| Property | RUST0 | RUST1 |
|---|---|---|
| Bytes / lines | 2,818 / 34 | 2,817 / 34 |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / dirty | yes / no | yes / no |
| mtime (UTC) | 2026-12-17 04:35:42 | 2026-12-17 04:35:51 |
| Committed | `dfdef82` 08:28:07Z | same commit |
| Final-snapshot copy | present, 2,818 B, same digest | present, 2,817 B, same digest |
| s24-snapshot copy | absent | absent |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The evidence records prove the pass by transcript only: neither run was repeated here (a re-run would produce a new record rather than verify these), so K12 rests on the recorded `12 passed` / exit 0, the exact 12 test-function names in `tests/test_codec_parity_matrix.py`, and the fact that `MEMDIO_PARITY_REQUIRE=1` makes the native extension mandatory. The wall-clock figures (`14.66s`, `9.34s`) are likewise unverifiable without re-running and are not part of the criterion |
| D2 | Minor | C4 is recorded as **local-only** Debian py3.11 evidence (`INDEX.md:14`, `:50`), so the pair proves criterion 4 on one cell only; the repo-root scratch copies `tmp_c4_rust0.txt` / `tmp_c4_rust1.txt` are outside `phase5-results/` and are not indexed, which leaves two unlabelled near-copies of the same output in the tree |

Nothing in the identity set depends on a snapshot copy or on the index: both files are tracked and
clean, so the sizes, line counts, digests and blobs resolve directly in the live worktree, and the
one-byte difference between the pair is explained character for character by the pytest timing line.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and no pytest execution. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`,
`git ls-files -s`, `git log`, `git status`, `diff`, `ls`, `find`, `grep`, `awk`, `od`,
`.venv/bin/python --version` and a read-only `import pytest` version print. Caveats: (a) the worktree
is shared and volatile, so every count is point-in-time; (b) both files are tracked and clean, so any
later change would appear in `git status`; (c) the s24 snapshot predates the C4 capture by one minute,
which is why only the final snapshot carries the pair.

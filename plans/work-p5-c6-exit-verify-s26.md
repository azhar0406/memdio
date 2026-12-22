# P5-C6-EXIT-VERIFY-S26 — C6 loader-contract exit code & pass counts (live re-run)

**Task:** Verify the C6 evidence exit code and test pass counts live.
**Criterion 6 (loader contract):** `tests/test_loader_pipeline_parity.py` must pass in required
native parity mode — recorded evidence `phase5-results/c6-loader-pipeline-parity-s24.txt`.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report was written. Read-only commands used: `pytest --collect-only`,
`pytest` (full run), version/UTC/HEAD queries, `git status`/`git ls-files`.
**Capture:** 2026-12-17T13:58:05Z UTC · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**The live C6 re-run reproduces the recorded evidence exactly.** Exit code **0**, **12 passed,
0 failed, 0 skipped** — matching `phase5-results/c6-loader-pipeline-parity-s24.txt`. No regression,
no defect.

## 1. Recorded C6 evidence (source of truth to check against)

File: `phase5-results/c6-loader-pipeline-parity-s24.txt` (1,895 B, git-tracked, clean; snapshot
`p5-final-s24-20261217T075112Z-faa149c6`).

| Field | Recorded value |
|---|---|
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| Head | `64fae9be…` (prior snapshot state; test file is git-tracked and unchanged at current HEAD) |
| Python | 3.11.2 |
| Pytest | 9.2.0 |
| Host OS | Debian GNU/Linux 12 |
| **Exit** | **0** |
| **Result** | **12 passed, 0 skipped, 0 failed** |

## 2. Live re-run (this session)

```
$ MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest tests/test_loader_pipeline_parity.py
...
12 passed in ~12–13s
============================= 12 passed in 12.50s ==============================
$ echo exit        ->  exit=0
```

- **Interpreter:** `.venv/bin/python` → Python 3.11.2 (the system `python` is not on PATH and
  `python3` lacks `numpy`; the venv holds the Rust extension and all deps, as established in prior
  C1/C2/C6 sessions).
- **`--collect-only`** (independent count check): **12 tests collected**, exit 0.
- **Full run:** `12 passed`; summary line `============================= 12 passed in 12.50s ==============================`.
- **Exit code:** `0` (confirmed on a separate run redirected to `/dev/null`).
- Tool versions reproduce the record: **Python 3.11.2, pytest 9.2.0, Debian 12**.
- The only stderr output is a `pytest_asyncio` `PytestDeprecationWarning` (unset
  `asyncio_default_fixture_loop_scope`) — cosmetic, does not affect pass/fail counts.

## 3. Cross-check

| Check | Recorded | Live | Match |
|---|---|---|:---:|
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` | identical | ✓ |
| Exit code | 0 | 0 | ✓ |
| Passed | 12 | 12 | ✓ |
| Failed | 0 | 0 (no failures reported) | ✓ |
| Skipped | 0 | 0 (none reported) | ✓ |
| Tests collected | 12 | 12 | ✓ |
| Python / pytest / OS | 3.11.2 / 9.2.0 / Debian 12 | 3.11.2 / 9.2.0 / Debian 12 | ✓ |

The test file `tests/test_loader_pipeline_parity.py` is git-tracked and unmodified relative to HEAD
(the only tracked change in the worktree is the pre-existing `status.md`), so the 12-test contract
held at the recorded `64fae9b` holds identically at current `e1b9066`.

## 4. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline,
present before this task and untouched by it). No new tracked-file change; the only new artifact is
this report. No source, plan, decision or evidence file was modified; no Git-mutating command was
run. (The test run is the verification itself — not a performance benchmark.)

## 5. Note on INDEX.md

`phase5-results/INDEX.md:16` still lists C6 as **PENDING** (expecting 16
`c6-loader-contract-USE_RUST{0,1}-…` files), while a C6 evidence file is already on disk and the
loader-contract test passes. The INDEX row is stale relative to the evidence on disk (noted in the
prior hash-verification session); it is an index housekeeping item, not a C6 pass/fail concern.

## 6. Conclusion

C6's exit code and test pass counts are verified live and reproduce the recorded evidence exactly:
**exit 0, 12 passed, 0 failed, 0 skipped**, 12 tests collected, on Python 3.11.2 / pytest 9.2.0 /
Debian 12. The loader-contract criterion remains green.

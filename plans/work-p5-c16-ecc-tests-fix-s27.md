# work-p5-c16-ecc-tests-fix-s27 — fix report for review CHANGES_REQUESTED (s27, session 29)

**Date:** 2026-12-18 · **Applies:** `plans/review-work-p5-c16-ecc-tests-s27.md` items 1–2.
**Mode:** read-only otherwise — no source or test edits, no Git mutation, no commit.
Only files written by this fix: this report and
`plans/work-p5-c16-ecc-tests-fix-s27-9file-run.txt` (raw pytest output).
Re-verified live in this session: `tests/test_ecc_decode_contract.py` sha256 is still
`2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd` (matches the review and the
verification §1), so the tested artifact itself needed no change.

## 1. Corrected scope / dirty-set statement (review item 1)

Tree: branch `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (live
`git rev-parse`-checked as `e1b9066`; nothing staged — `git diff --cached --name-only` empty).

True scope of the C16 ECC-test work vs HEAD:

- **New untracked file:** `tests/test_ecc_decode_contract.py` (the deliverable).
- **Companion doc edit:** modified `PARITY.md` — one line added to §4 “Claimed Test Targets”,
  `- \`tests/test_ecc_decode_contract.py\``, at working-tree `PARITY.md:154` (diff hunk
  `@@ -152,4 +152,5 @@`; mtime 09:11Z per `plans/work-p5-c16-ecc-tests-verify-s27.md:58`).
  This is part of the same C16 work, recorded here as a distinct companion change, exactly as
  the independent verification at `plans/work-p5-c16-ecc-tests-verify-s27.md:56-59` found.

Complete tracked dirty set at this fix's capture (live `git diff --name-only` equivalent,
7 modified tracked files — the original s27 header at `plans/work-p5-c16-ecc-tests-s27.md:4-7`
enumerated only six and omitted `PARITY.md`):

| Modified tracked file | Nature |
|---|---|
| `PARITY.md` | companion §4 listing for the new test file (this C16 work) |
| `decisions.md` | pre-existing sibling work |
| `memdio-issues.md` | pre-existing sibling work |
| `memdio-rs/README.md` | pre-existing sibling work |
| `memdio_rs/__init__.py` | the C16 ECC fix itself (pre-existing at this report's capture) |
| `plans/phase5-exception-ledger.md` | pre-existing sibling work |
| `status.md` | pre-existing sibling work |

Plus untracked `tests/test_ecc_decode_contract.py`. The s27 claim “no other source or test file
touched” remains literally true (the missed file is the doc `PARITY.md`, not code), but its
explicit enumeration was incomplete; the accurate statement is above. The `PARITY.md` listing does
not break C15 set equality: that check filters the listed tests through
`fnmatch('tests/test_*parity*.py')`, so a non-`test_*parity*`-named entry is ignored
(`plans/work-p5-c16-ecc-tests-verify-s27.md:54`).

Post-run note: the nine-file pytest run below only refreshed gitignored caches
(`.pytest_cache`, `__pycache__` — live `git check-ignore` verified); the tracked dirty set is
identical before and after.

## 2. Repaired baseline citations (review item 2)

The two section labels cited at `plans/work-p5-c16-ecc-tests-s27.md:45-47,56-58` into
`plans/work-p5-postfix-parity-run-s27.txt` do not exist — the 50-line log contains only runs
(1), (1b), (2), (3). Replaced with live, line-anchored citations:

- **Eight-file baseline command:** `plans/work-p5-postfix-parity-run-s27.txt:4` (run (1)).
- **101-pass baseline:** same file, run (1b), lines 18–26:
  `5 failed, 101 passed, 1 skipped in 39.71s`; the five pre-existing
  `tests/test_rust_loader_optin.py` failures are named at lines 20–24 — they predate and are
  independent of the new test file.
- **Pre-existing loader failure, proven without the bad in-log pointer:**
  (a) the failure names above stand on their own in the baseline log;
  (b) live unmodified-HEAD proof, re-checked in this session:
  `/home/node/tmp/opencode/c16-head-check/test_rust_loader_optin.py` hashes to git blob
  `b6d86de6a98db917da0ff9da50fe82672fa64589` — identical to `git rev-parse
  e1b9066:tests/test_rust_loader_optin.py` — and
  `/home/node/tmp/opencode/c16-head-check/memdio_rs/__init__.py` has sha256
  `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd`, identical to
  `git show e1b9066:memdio_rs/__init__.py` (i.e. the pre-ECC-fix HEAD blob, not the fixed
  working-tree blob `79db5302…`). The directory carries pytest-run artifacts
  (`.pytest_cache/`, `__pycache__/test_rust_loader_optin.cpython-311-pytest-9.2.0.pyc`,
  mtime 08:57Z) proving the suite ran against those unmodified HEAD sources;
  (c) the same five `KeyError: 'memdio_rs._loader'` failures reproduced independently in
  `plans/work-p5-c16-ecc-tests-verify-s27.md:47`.
- **Nine-file run evidence, retained:** raw output of the exact eight-baseline-files + new-file
  run attached at `plans/work-p5-c16-ecc-tests-fix-s27-9file-run.txt` (captured
  2026-12-18, this session):
  - run (A), default basetemp (`:4`, `:346-347`): `5 failed, 139 passed, 1 skipped, 4 errors in
    28.73s`, EXIT=1 — the four ERRORs are the documented stale
    `/home/node/tmp/pytest-of-root` uid-ownership fixture issue (same shape as baseline run (1)
    at `plans/work-p5-postfix-parity-run-s27.txt:11-14`), not new failures;
  - run (B), retry with the prescribed `--basetemp=/home/node/tmp/opencode/pytest-basetemp-s29`
    (`:349`, `:578-584`): **`5 failed, 143 passed, 1 skipped in 27.63s`, EXIT=1**, the five
    FAILED names (`:578-582`) byte-identical to baseline lines 20–24. No new failures.
  - Arithmetic holds: 143 = 101 (baseline 1b) + 42 (new file 42/42 green).
- **Timing note:** the s27-quoted `34.81s` run had no saved raw log; wall time varies
  (verification re-run: 31.63s, `plans/work-p5-c16-ecc-tests-verify-s27.md:47,60`). The counts
  (5 failed / 143 passed / 1 skipped) stand; the 27.63s run with its attached raw log now
  supersedes the unlogged 34.81s run as the citable nine-file evidence.

## 3. Acceptance check (this fix)

```
test -f plans/work-p5-c16-ecc-tests-fix-s27.md                    → PASS
test -f plans/work-p5-c16-ecc-tests-fix-s27-9file-run.txt         → PASS
grep -q 'PARITY.md' plans/work-p5-c16-ecc-tests-fix-s27.md         → PASS
the two nonexistent section labels quoted in s27 appear nowhere in this report → PASS (see §2)
grep -q 'failed' plans/…-9file-run.txt                             → PASS (:346, :583)
```

C16 remains PENDING overall: fix + tests + the `PARITY.md` §4 line are still uncommitted and
unreviewed; review/approval is the supervisor's call.

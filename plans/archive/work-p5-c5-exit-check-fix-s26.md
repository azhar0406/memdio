# P5-C5-EXIT-CHECK-S26 — C5 determinism evidence: exit marker + test count (live) [revised / fix]

**Task:** Verify, live and read-only, the criterion-5 (codec determinism) evidence file's exit marker
and test count.

**Fix note:** this is a revised copy of `plans/work-p5-c5-exit-check-s26.md` (original SHA-256
`757f76253c1d253709371199071bf769bc3691309d7ea943ef3d32ee1e6fd007`), produced per
`plans/review-work-p5-c5-exit-check-s26.md` (Verdict: CHANGES_REQUESTED). Four corrections are applied:
(1) the criterion-5 citation is `:9`, not `:5` (which is criterion 1); (2) a passing current-HEAD
rerun at `e1b9066` is acknowledged — but **not** treated as criterion closure; (3) the
"unchanged source" statement is narrowed to precise blob-level facts; (4) the plain-status assertion
is corrected to distinguish tracked modifications from untracked files. All other verified facts are
unchanged (evidence 858 B / 19 lines / sha `9e2b1353…`; test file 222 lines / 7,668 B / blob
`5c4c1eb6…`; `phase5-results/INDEX.md:15` PENDING).

**Mode:** READ-ONLY. Only this revised report file was written. No source, plan, decision, or evidence
file was edited; no Git mutation; no network. Pytest was run with `--collect-only` only in the
original (no test bodies executed, no benchmark); no test was run for this fix.

**Capture:** original 2026-12-17 (UTC, session 26); fix re-check 2026-12-17T17:21:03Z UTC · root
`/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At fix time the tracked modifications were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing).

## Verdict

**The C5 exit marker and test count are confirmed live and reproduce the recorded evidence exactly.**
The single C5 artifact `phase5-results/c5-codec-determinism-s24.txt` records `exit_code=0`,
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`, and `4 passed in 2.42s`. The recorded
test count **4** agrees three ways: the evidence file, the 4 `def test_` in
`tests/test_codec_determinism.py`, and a read-only `--collect-only` re-collection (4 items, exit 0).
Separately, a live full rerun at the current HEAD `e1b9066` already passed (§5); formal closure is out
of scope here.

## 1. Evidence file — live, re-measured

`phase5-results/c5-codec-determinism-s24.txt` — the **only** C5 evidence artifact in the live tree
(no additional `c5-*` files outside the source snapshots).

| Property | Value | Live value | Match |
|---|---|---|:---:|
| Bytes | 858 | 858 | ✓ |
| Lines | 19 | 19 | ✓ |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | `9e2b1353…` | ✓ |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8` | `45398588…` | ✓ |
| Tracked / clean | yes | `git status --porcelain -- <path>` empty | ✓ |
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` | (recorded) | — |

## 2. Exit marker (verbatim, lines 16–19)

```
16: 4 passed in 2.42s
18: exit_code=0
19: skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

Green verdict: **exit 0, 0 skipped, 0 failed, 4 passed.** This is the criterion-5 proof line.

**Criterion citation (CORRECTED — change 1):** the determinism requirement is at
`plans/phase5-exit-criteria.md:9` — "5. **Determinism passes.** Proof:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process
hashes and seed/order goldens. **Local-only.**" The original citation to `:5` was wrong: line 5 is
criterion **1** (golden vectors: `gen_parity_goldens.py --check` exits 0). The quoted determinism
text belongs to line 9.

## 3. Test count — three-way agreement on 4

| Source | Value | Live check |
|---|---|---|
| Evidence pass summary (`4 passed in 2.42s`) | **4** | recorded |
| Evidence skip/failure line (`4 passed, 0 skipped, 0 failed`) | PASS | recorded |
| `tests/test_codec_determinism.py` `def test_` count (`grep -c`) | **4** | ✓ |
| Live `--collect-only -q` re-collection | **4 collected, exit 0** | ✓ |

The 4 tests (live line numbers):

| Line | Test |
|---|---|
| 108 | `test_ecc_reedsolo_equals_handrolled` |
| 181 | `test_codec_fresh_processes_have_identical_sha256` |
| 189 | `test_bench_ordering_matches_h1_goldens` |
| 205 | `test_native_ecc_matches_both_python_implementations` |

A read-only `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q --collect-only
tests/test_codec_determinism.py` collected exactly these **4** items and exited **0** (no test bodies
executed).

## 4. Test file (context)

`tests/test_codec_determinism.py`: 222 lines, 7,668 bytes, git blob
`5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9` (content SHA-256
`e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e`); 4 `def test_` — the source
behind the recorded count.

## 5. Scope / freshness note (corrected — changes 2 and 3)

**Change 2 — a passing current-HEAD rerun already exists.** The original report said a live
`MEMDIO_PARITY_REQUIRE=1` execution at `e1b9066` "would still be required to re-close C5". That is no
longer merely a future requirement: `plans/work-p5-c5-determinism-s25.md:5–6,20–24,39–49,71–82`
records the exact required command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` run at
**11:43:12–15Z, HEAD `e1b9066`, 4 passed in 2.41 s, exit 0**. Its stdout+stderr was preserved at
`/home/node/tmp/opencode/c5-determinism-s25.txt` (792 B, ending `4 passed in 2.41s`). **This passing
rerun is acknowledged.** Formal criterion closure is deliberately **not** claimed here: the rerun
report has **two documentation-required changes** (`plans/review-work-p5-c5-determinism-s25.md:9–11`
— an unsupported claim that the deprecation warning was present in the s24 run, and a
read-only/no-write wording conflict over pytest's ignored cache), and `phase5-results/INDEX.md:15`
still lists the 16-file C5 evidence set as **PENDING**. This report verifies the evidence artifact's
exit marker and test count; it does not close C5.

**Change 3 — unchanged-source statement narrowed.** The original said "the 4-test source is unchanged
between them (still 4 `def test_`)". The precise facts are: the test blob at `64fae9b` is
`09b29e23229e9acc04cf6fa0e34d34d6e95d6871`, while the current blob is
`5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9`; the **only** difference is removal of the module-level
`import hashlib` line (`git diff 64fae9b -- tests/test_codec_determinism.py` shows a single deleted
line). The **four test definitions and bodies are unchanged** (a function-local `import hashlib`
remains), so the unchanged count is not inferred merely from "still 4 `def test_`". The current file
is byte-identical (SHA-256 `e572c857…0653e`) to **both** preserved snapshot copies
(`phase5-results/source-snapshot-s24/tree/tests/test_codec_determinism.py` and the copy under
`source-snapshot-final-s24`). The determinism surface is stable across the four tests.

The s24 evidence is local-only; the 16-cell C5 CI matrix in `INDEX.md:15` remains PENDING, and C5
remains local-only (criterion 13 covers CI).

## 6. Read-only confirmation (corrected — change 4)

**Correction:** plain `git status --porcelain` lists **untracked files as well as tracked
modifications**. At this report's original creation multiple untracked `plans/*-s26*.md` reports
already existed, so plain `git status --porcelain` could **not** have shown only ` M status.md`. If a
tracked-only observation is intended, the correct command is `git status --porcelain
--untracked-files=no`, which at fix time shows only the pre-existing tracked modifications
` M memdio-issues.md` and ` M status.md` (shared-worktree baseline, present before this task). Plain
`git status --porcelain` additionally lists many untracked concurrent-session `plans/*` files
(including the s26 reports). **Narrower claim retained:** this task made **no tracked source or
evidence edit** and no Git-mutating command; the only new artifact is this report (and, for the fix,
the revised report file). No source, plan, decision, or evidence file was modified; no test bodies
were executed and no benchmark ran (pytest was `--collect-only` only).

## 7. Conclusion

C5 determinism evidence is verified live: the single evidence file is 858 B, 19 lines, tracked, with
exit marker `exit_code=0` and test count **4** (4 passed / 0 skipped / 0 failed). The count agrees
across the evidence file, the 4 `def test_` in the source, and a read-only `--collect-only`
re-collection (4 items, exit 0) at HEAD `e1b9066`. Criterion 5 is defined at
`phase5-exit-criteria.md:9` (not `:5`). A separate live rerun at `e1b9066` passed (§5), but formal
closure is out of scope: the rerun report has two documentation-required changes and `INDEX.md:15`
is still PENDING.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-exit-check-fix-s26.md` | created (this revised report) |

No other workspace file was created or changed by this task. At fix time the tracked modifications
were ` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here;
plain `git status --porcelain` also lists many untracked concurrent-session files.

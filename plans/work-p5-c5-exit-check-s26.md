# P5-C5-EXIT-CHECK-S26 — C5 determinism evidence: exit marker + test count (live)

**Task:** Verify, live and read-only, the criterion-5 (codec determinism) evidence file's exit marker
and test count.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence file
edited; no Git mutation; no network. Pytest was run with `--collect-only` only (no test bodies
executed, no benchmark).
**Capture:** 2026-12-17 (UTC, session 26), root `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

**The C5 exit marker and test count are confirmed live and reproduce the recorded evidence exactly.**
The single C5 artifact `phase5-results/c5-codec-determinism-s24.txt` records `exit_code=0`,
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`, and `4 passed in 2.42s`. The recorded
test count **4** agrees three ways: the evidence file, the 4 `def test_` in
`tests/test_codec_determinism.py`, and a read-only `--collect-only` re-collection (4 items, exit 0).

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

Green verdict: **exit 0, 0 skipped, 0 failed, 4 passed.** This is the criterion-5 proof line
(`plans/phase5-exit-criteria.md:5`: the `test_codec_determinism.py` run exits 0, including fresh-process
hashes and seed/order goldens; local-only).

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
`5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9`; 4 `def test_` — the source behind the recorded count.

## 5. Scope / freshness note

This is a re-read of the s24 evidence file plus a live read-only `--collect-only` re-collection, **not**
a gate re-execution. The evidence was captured at HEAD `64fae9b`; the current HEAD is `e1b9066`. The
4-test source is unchanged between them (still 4 `def test_`), so the determinism surface is stable.
A live `MEMDIO_PARITY_REQUIRE=1` execution at `e1b9066` would still be required to re-close C5 at the
current HEAD. The s24 evidence is local-only; the 16-cell C5 CI matrix in `INDEX.md` remains PENDING.

## 6. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision, or evidence file was modified; no Git-mutating command was run; no test
bodies were executed and no benchmark ran (pytest was `--collect-only` only).

## 7. Conclusion

C5 determinism evidence is verified live: the single evidence file is 858 B, 19 lines, tracked, with
exit marker `exit_code=0` and test count **4** (4 passed / 0 skipped / 0 failed). The count agrees
across the evidence file, the 4 `def test_` in the source, and a read-only `--collect-only` re-collection
(4 items, exit 0) at HEAD `e1b9066`.

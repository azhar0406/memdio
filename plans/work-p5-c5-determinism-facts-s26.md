# P5-C5-DETERMINISM-FACTS-S26 — C5 determinism evidence: exit marker + test count (live)

**Task:** Verify, live and read-only, the criterion-5 (codec determinism) evidence file's exit
marker and test count.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network. Pytest used `--collect-only` only (no test bodies, no
benchmark).
**Capture:** 2026-12-17T13:53:48Z (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. The single C5 evidence file (live, re-measured)

`phase5-results/c5-codec-determinism-s24.txt` — there is exactly **one** C5 evidence artifact in
the live tree (no additional `c5-*` files outside the source snapshots).

| Fact | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Bytes | **858** |
| Lines | 19 |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Tracked | ✓ (`git ls-files --error-unmatch` clean) |
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |
| Capture window (UTC) | 2026-12-17T06:50:49Z → 06:50:52Z |
| Capture HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| Host | `a7yr9xquq7`, Linux 7.0.0-38-generic x86_64, glibc2.36 |
| Python / pytest | Python 3.11.2 / pytest 9.2.0 |

## 2. Exit marker (verbatim from the evidence file)

```
skip_or_failure_check = PASS (4 passed, 0 skipped, 0 failed)
exit_code = 0
```

Pass summary line: `4 passed in 2.42s`. The recorded verdict is green (exit 0, 0 skipped, 0
failed, 4 passed).

## 3. Test count references

| Reference | Value | Live check |
|---|---|---|
| Evidence pass count (`4 passed in 2.42s`) | **4** | — |
| Evidence skip/failure line | `4 passed, 0 skipped, 0 failed` (PASS) | — |
| Evidence exit marker | `exit_code=0` | — |
| `tests/test_codec_determinism.py` `def test_` count | **4** | ✓ `grep -c` = 4 |
| Live read-only re-collect (`--collect-only -q`) | **4 tests collected, exit 0** | ✓ (13:53:48Z) |

The count of 4 is consistent across all three sources: the evidence file records 4 passed / 4
collected, the test source defines exactly 4 `def test_` functions, and a live read-only
`--collect-only` re-collection confirms 4 items collectible and importable at HEAD `e1b9066`:

```
tests/test_codec_determinism.py::test_ecc_reedsolo_equals_handrolled          (L108)
tests/test_codec_determinism.py::test_codec_fresh_processes_have_identical_sha256 (L181)
tests/test_codec_determinism.py::test_bench_ordering_matches_h1_goldens        (L189)
tests/test_codec_determinism.py::test_native_ecc_matches_both_python_implementations (L205)
```

## 4. Note on scope / freshness

- This is a re-read of the single s24 evidence file plus a live re-collection of the source, not a
  gate re-run. The evidence was captured at HEAD `64fae9b`; the current HEAD is `e1b9066`. The
  4-test source is unchanged between them (still 4 `def test_`), so the determinism test surface
  is stable. A live `MEMDIO_PARITY_REQUIRE=1` execution at `e1b9066` is still required to close C5
  at the current HEAD (tracked elsewhere as gap G8 = no HEAD re-execution).
- No other C5 evidence artifacts exist (no `USE_RUST` matrix cells, no `c5-determinism-*.txt`
  16-cell CI matrix files); the single local-only run recorded here is the on-disk C5 record.

## 5. Summary table

| Item | Live fact |
|---|---|
| C5 evidence file | 1 file: `c5-codec-determinism-s24.txt` (858 B, 19 L, tracked) |
| Recorded exit marker | `exit_code=0` |
| Recorded skip/failure | `PASS (4 passed, 0 skipped, 0 failed)` |
| Recorded test count | 4 |
| Test source `def test_` | 4 (L108, L181, L189, L205) |
| Live re-collect | 4 collected, exit 0 |

## Conclusion

The C5 evidence file exists (the only C5 artifact), is 858 B, 19 lines, tracked, with exit
marker `exit_code=0` and test count **4** (4 passed / 0 skipped / 0 failed). All 4 count
references agree: the evidence file, the live 4 `def test_` in `test_codec_determinism.py`, and a
read-only `--collect-only` re-collection (4 items, exit 0) at HEAD `e1b9066`.
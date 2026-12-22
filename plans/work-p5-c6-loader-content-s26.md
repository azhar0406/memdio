# P5-C6-LOADER-CONTENT-S26 — C6 evidence: exit marker + test-count references (live)

**Task:** Record, live and read-only, the criterion-6 (loader pipeline parity) evidence exit
marker and the test-count references it makes.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network; no benchmark; no test bodies executed (live re-check
used `--collect-only` only).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## C6 evidence file

`phase5-results/c6-loader-pipeline-parity-s24.txt` — re-measured live:

| Fact | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| SHA-256 (live) | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Lines | 24 |
| Bytes | 1,895 |
| capture window | 2026-12-17T07:14:38Z → 07:14:50Z |
| capture HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |

## Exit marker (verbatim, from the evidence file)

```
Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```

The full-test block also shows `12 passed in 11.59s` with a single line of 12 dots, so the exit
marker, skip/failure line and pass count are internally consistent (green, 0 skipped, 0 failed).

## Test-count references

| Reference | Value | Live check |
|---|---|---|
| Evidence file pass count | `12 passed in 11.59s` | — |
| Evidence file skip/failure | `0 skipped, 0 failed` | — |
| Evidence file exit marker | `Exit code: 0` | — |
| `tests/test_loader_pipeline_parity.py` `def test_` count | **12** | ✓ `grep -c` = 12 |
| Evidence file command target | `tests/test_loader_pipeline_parity.py` | single-file scope |

The evidence's `12` exactly matches the 12 `def test_` occurrences in the (tracked)
`tests/test_loader_pipeline_parity.py`, confirming the runner collected and passed the whole
module, not a subset.

## Live read-only re-collection at HEAD `e1b9066`

```text
.venv/bin/python -B -m pytest -p no:cacheprovider --collect-only -q tests/test_loader_pipeline_parity.py
→ 12 tests collected, exit 0 (UTC 2026-12-17T13:42:24Z)
```

12 tests are still collectible and importable at the current HEAD; the module is unchanged
(12 tests at HEAD `64fae9b` and still 12 now). Note this is a collection re-check, not a
gate re-run: closing C6 at HEAD `e1b9066` still requires a live `MEMDIO_PARITY_REQUIRE=1`
run (tracked as gap G8 elsewhere).

## Conclusion

C6 evidence exit marker is `Exit code: 0` with `0 skipped, 0 failed` and `12 passed in 11.59s`.
The test-count reference (12) is consistent with the 12 `def test_` definitions in the single
target module. All references are live and internally consistent; the evidence file's hash,
size (24 L / 1,895 B) and 12-test scope are intact and reproducible in read-only mode.
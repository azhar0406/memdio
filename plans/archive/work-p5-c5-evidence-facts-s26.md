# P5-C5-EVIDENCE-FACTS-S26 — C5 evidence exit marker + test count, cross-checked vs latest reports (live)

**Task:** Verify, live and read-only, the C5 (codec determinism) evidence exit marker and test
count, per the latest C5 reports.
**Mode:** READ-ONLY. Only this file was written. No source, plan, decision, or evidence file
edited; no Git mutation; no network; no benchmark. Pytest used `--collect-only` only (no test
bodies).
**Capture:** 2026-12-17T14:05:45Z (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. The C5 evidence file (live, re-measured)

`phase5-results/c5-codec-determinism-s24.txt` — the single C5 evidence artifact.

| Fact | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Bytes | **858** |
| Lines | 19 |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8` |
| Tracked | ✓ |
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |

## 2. Exit marker (live, verbatim, lines 16–19)

```
 L16  4 passed in 2.42s
 L18  exit_code=0
 L19  skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

Green: exit 0, 0 skipped, 0 failed, 4 passed.

## 3. Test count (live, three-way)

| Source | Value |
|---|---|
| Evidence file pass count (`4 passed in 2.42s`) | **4** |
| Evidence skip/failure line | `4 passed, 0 skipped, 0 failed` |
| `tests/test_codec_determinism.py` `def test_` count (live `grep -c`) | **4** |
| Live `--collect-only -q` re-collection (14:05:45Z) | **4 collected, exit 0** |

All three agree on **4**.

## 4. Cross-check vs the latest C5 reports

The latest C5 reports all state the same facts; every one of them reproduces live:

| Report (newest first) | Recorded fact | Live re-check |
|---|---|---|
| `work-p5-c5-determinism-facts-s26.md` | 858 B, 19 L, `exit_code=0`, 4 passed/0 skipped/0 failed, count 4 | ✓ identical |
| `work-p5-c5-evidence-ls-s26.md` | 858 B, 19 L, `9e2b1353…`, `4 passed in 2.42s`, `exit_code=0` | ✓ identical |
| `work-p5-c5-hash-s26.md` | 858 B, `4 passed in 2.42s`, `exit_code=0`, `PASS (4 passed,0 skipped,0 failed)` | ✓ identical |
| `work-p5-c5-test-file-s26.md` | test file 222 L, 7,668 B, blob `5c4c1eb6…` | ✓ (test file re-measured: 222 L / 7,668 B / blob `5c4c1eb6589e8337…`) |
| `work-p5-c5-test-exist-s26.md` | test file 222 L, exit-code-0 command | ✓ |

- **Test file** `tests/test_codec_determinism.py`: 222 lines, 7,668 bytes, blob
  `5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9`, 4 `def test_` — matches `work-p5-c5-test-file-s26.md`.
- **Evidence file**: 858 B, 19 L, `9e2b1353…` — matches the other four reports.

## 5. Verdict

**Exit marker and test count confirmed live and consistent with the latest reports:**
- Exit marker: `exit_code=0`, `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`,
  `4 passed in 2.42s`.
- Test count: **4** (agrees across the evidence file, the 4 `def test_` in the source, and a live
  read-only `--collect-only` re-collection of 4 items, exit 0).
- All five latest C5 reports are mutually consistent and reproduce against the live tree.

Note (carried from the reports): the s24 C5 evidence is **local-only**; the 16-cell
`USE_RUST{0,1}×py3{11-14}×{ubuntu,macos}` C5 CI matrix in `INDEX.md` remains PENDING. This
re-read does not constitute a gate re-execution at HEAD.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no benchmark.*
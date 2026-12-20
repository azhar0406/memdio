# WORK — P5 C2/C6 test evidence hash verification (session 26, read-only)

**Task:** verify the C2 and C6 test evidence file hashes against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. `pytest --collect-only` was run for C6; no test suite was executed. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Files and hashes

Reference: `phase5-results/source-snapshot-final-s24/manifest.json` (snapshot `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha256 `b3944c7e…`). Only the four files below exist under `phase5-results/` for C2/C6.

| File | Size | Live sha256 | In final-s24 manifest | Verdict |
|---|---:|---|---|---|
| `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 B | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | **no** (not among the 757 `phase5-results/` entries) | ⚠ not snapshot-pinned |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | yes, identical | ✅ |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | yes, identical (also in the earlier `source-snapshot-s24` tree) | ✅ |
| `phase5-results/c6-loader-pipeline-parity-s24.txt` | 1,895 B | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | yes, identical | ✅ |

All four are git-tracked (`git ls-files` returns each), clean, and last committed by `dfdef82`.

## 2. Why `c2-byte-parity-final-s24.txt` is not in the manifest

Its mtime is 2026-12-17 07:52:13Z, 61 s after the final-s24 capture (07:51:12Z), so it was written after the snapshot was taken. It carries its own header (`HEAD 64fae9b`, pinned toolchain 1.85.0) and a self-verification footer (`C2-VERDICT=PASS`, run 1 exit 0), and its content (72 passed, 0 failed) agrees with the other C2 records, but it is not content-pinned by any snapshot.

## 3. Content checks

- **C2:** all three files report `72 passed; 0 failed; 0 ignored`. `final-s24` has `C2-VERDICT=PASS`; the other two and the s26 live rerun agree (see `plans/work-p5-c2-parity-facts-s26.md`).
- **C6:** `c6-loader-pipeline-parity-s24.txt` records command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`, UTC 07:14:38–07:14:50Z, HEAD `64fae9b`, manifest sha256 `dbaf5a1d…` (the earlier snapshot), Python 3.11.2, pytest 9.2.0, Debian 12, exit 0, 12 passed, 0 skipped, 0 failed. Live `--collect-only` → 12 tests collected. ✅
- **INDEX.md disagreement:** `phase5-results/INDEX.md:16` still says C6 is **PENDING** with 16 expected `c6-loader-contract-USE_RUST{0,1}-…` files, while a C6 evidence file exists. `INDEX.md:12` lists C2 as ubuntu-only with macOS pending. The index rows are stale relative to the files on disk.

## 4. Defects / notes

1. The final C2 record is the only C2/C6 file not covered by a snapshot manifest; it should be pinned in a later snapshot if it is meant to be acceptance evidence.
2. `INDEX.md` rows 2 and 6 do not reflect the existing evidence files (C6 "PENDING" is wrong; C2 row omits the final and s24-local records).
3. Sizes and hashes of the three pinned files match exactly; no corruption was found.

## 5. Verdict

Three of the four evidence files are byte-identical to their snapshot-pinned hashes; `c2-byte-parity-final-s24.txt` is intact and self-consistent but was written after the snapshot and is not pinned. No hash mismatch was found.

## 6. Commands used (read-only)

```bash
sha256sum phase5-results/c2-*.txt phase5-results/c6-*.txt
stat -c '%s %y %n' phase5-results/c2-*.txt phase5-results/c6-*.txt
python3 -c "import json; m=json.load(open('phase5-results/source-snapshot-final-s24/manifest.json')); …"   # path/sha per entry
git ls-files phase5-results/c2-byte-parity-final-s24.txt phase5-results/c6-loader-pipeline-parity-s24.txt
git status --porcelain phase5-results/c2-*.txt phase5-results/c6-*.txt
grep -n -E '\| (2|6) \|' phase5-results/INDEX.md
.venv/bin/python -m pytest -q --collect-only tests/test_loader_pipeline_parity.py
```

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-c6-test-hashes-s26.md` | created (this report) |

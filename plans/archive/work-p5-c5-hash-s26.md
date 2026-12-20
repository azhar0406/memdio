# P5-C5-HASH-S26 — sha256 and size of the C5 evidence file

**Date:** 2026-12-17 · **Mode:** read-only (no source, plan, decision or evidence file edits; no git mutations).

## Evidence file
- **Path:** `phase5-results/c5-codec-determinism-s24.txt` (absolute: `/home/node/work/memdio/phase5-results/c5-codec-determinism-s24.txt`)
- **Size:** 858 bytes
- **sha256:** `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`
- **md5 (context only):** `4b1b60b2f0515390b8c22dfe2790d6cd`
- **mtime:** 2026-12-17 06:50:58 +0000
- **git:** tracked (`git ls-files` lists the path); last touched by commit `dfdef82` ("wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans"); `git status --short phase5-results/c5-codec-determinism-s24.txt` shows no modifications.

## File contents (verbatim)
```
command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
cwd=/home/node/work/memdio
utc_start=2026-12-17T06:50:49Z
utc_end=2026-12-17T06:50:52Z
HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e
snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json
snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
host=a7yr9xquq7
uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
python_version=Python 3.11.2
pytest_version=pytest 9.2.0
python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36

--- full pytest output ---
....                                                                     [100%]
4 passed in 2.42s
--- end pytest output ---
exit_code=0
skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

## Notes
- Per `plans/review-p5-c5-evidence-s24.md` the evidence was APPROVED as local-only: exact command, passing output with 4 passed/0 skipped, UTC interval, host, interpreter/pytest, HEAD and snapshot manifest SHA. Manifest hash was verified at review time; no re-verification was performed here (this task is read-only).
- Index note (`phase5-results/INDEX.md` line 15/50/55): c5 is still listed as PENDING in the final INDEX matrix (the s24 evidence is local-only and the matrix rerun is pending) — the hash above describes the file on disk as of this task and does not itself mark the criterion complete.
- md5 is recorded for convenience only; sha256 is the authoritative integrity value.

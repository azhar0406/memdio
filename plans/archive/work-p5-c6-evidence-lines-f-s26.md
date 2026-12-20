# P5-C6-EVIDENCE-LINES-F-S26 — size, lines and sha256 of c6-loader-pipeline-parity-s24.txt

**Task:** Record the size, line count and SHA-256 of `phase5-results/c6-loader-pipeline-parity-s24.txt`
live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the C6 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Lines (`wc -l`) | **24** |
| Bytes (`wc -c` / `stat %s`) | **1,895** |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| mtime | 2026-12-17 07:15:00Z |
| mode | 0644 |
| Git | tracked; `git status --porcelain` empty (clean) |

## 2. Key recorded content (cross-check)

- **L1–L3:** banner — "Criterion 6 evidence: loader pipeline parity passes in required native
  parity mode".
- **L4:** command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
  tests/test_loader_pipeline_parity.py`.
- **L5:** working dir `/home/node/work/memdio`.
- **L6:** UTC start `2026-12-17T07:14:38Z`.
- **L22** (12 dots + `[100%]`); **L23:** `12 passed in 11.59s`.
- **L24** / exit region: `Exit code: 0`; skip/failure check `0 skipped, 0 failed`.

(The requested fields are size / lines / sha256 of §1; the content lines above are recorded only to
corroborate that this is the canonical C6 evidence artifact — 12 passed, exit 0.)

## 3. Consistency note

- **12** (L23) equals the live count of `def test_` in `tests/test_loader_pipeline_parity.py`
  (12 functions) — consistent with the P5-C6 evidence already recorded in this session.
- mtime (07:15:00Z) is a few seconds after the recorded UTC start (07:14:38Z), consistent with a
  run that finished and was captured at 07:15:00Z.

## 4. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **1,895 bytes / 24 lines** with SHA-256
`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`; it is git-tracked and clean,
mtime 2026-12-17 07:15:00Z. **Values recorded exactly: 1,895 B / 24 L / the full 64-hex digest
above.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark or command re-run.*
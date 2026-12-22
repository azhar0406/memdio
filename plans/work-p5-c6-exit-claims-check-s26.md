# P5-C6-EXIT-CLAIMS-CHECK-S26 — Verify C6 exit claims in `work-p5-c6-exit-claims-s26.md` (live)

**Task:** Verify the claims in `plans/work-p5-c6-exit-claims-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report was written. Read-only checks used `pytest --collect-only` (collects only;
**no test bodies executed** — not a benchmark), `grep`, `sha256sum`, `git status`/`ls-files`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**All six exit/pass/collect claims in `work-p5-c6-exit-claims-s26.md` are accurate and verified live.**
The canonical C6 evidence file `phase5-results/c6-loader-pipeline-parity-s24.txt` records
`Exit code: 0` / `12 passed` / `0 failed` / `0 skipped`, and the target report's cross-reference table
reproduces those values exactly. An independent live `--collect-only` re-collection at current HEAD
confirms **12 tests collected, exit 0**, matching the recorded pass count.

## 1. Evidence source audit (canonical C6 file)

| Item | Value |
|---|---|
| File | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Bytes | 1,895 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git | tracked, clean (`git status --porcelain -- <path>` empty) |
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| Recorded result (line 20) | `12 passed in 11.59s` |
| Recorded exit (line 23) | `Exit code: 0` |
| Recorded skip/failure (line 24) | `0 skipped, 0 failed` |

## 2. Claims in `work-p5-c6-exit-claims-s26.md` vs live evidence

| Claim (source §Verification table) | Recorded value in target report | Live evidence | Match |
|---|---|---|:---:|
| Exit Code | `0` | `Exit code: 0` (evidence L23) | ✓ |
| Pass Count | `12 passed` | `12 passed in 11.59s` (evidence L20) | ✓ |
| Failure Count | `0 failed` | `0 failed` (evidence L24) | ✓ |
| Skip Count | `0 skipped` | `0 skipped` (evidence L24) | ✓ |
| Test Collection | `12 tests` (12 collected) | `12 tests collected` live, exit 0 | ✓ |

## 3. Independent live count check

`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q --collect-only
tests/test_loader_pipeline_parity.py` → **12 tests collected, exit 0** (test bodies not executed; no
benchmark). The source defines exactly **12** `def test_` functions in `tests/test_loader_pipeline_parity.py`,
consistent with the recorded pass count and the collection.

## 4. Cross-report consistency

`work-p5-c6-exit-claims-s26.md` cross-references the target report `work-p5-c6-exit-verify-s26.md`,
which itself records the same `exit 0 / 12 passed / 0 failed / 0 skipped / 12 collected` result (and
notes the test file is git-tracked and unchanged between the recorded `64fae9b` and current `e1b9066`).
All three documents agree.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run; no test body
was executed and no benchmark ran (`--collect-only` only).

## 6. Conclusion

The C6 exit and pass claims made in `work-p5-c6-exit-claims-s26.md` are **accurate and verified live**:
exit `0`, `12 passed`, `0 failed`, `0 skipped`, `12 tests collected`. The canonical evidence file
records these values, the target report's cross-reference table reproduces them, and an independent live
`--collect-only` re-collection at HEAD `e1b9066` confirms 12 collected. The loader-contract criterion
remains green and consistent across all referenced documents.

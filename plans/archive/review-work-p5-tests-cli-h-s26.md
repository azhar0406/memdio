# Review — P5 CLI tests H (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-tests-cli-h-s26.md` (2,390 B / 58 lines; SHA-256
`868b2c9060ad48a4df2b0b1bc6f77c43e3cfd7fdd96b2b529b10ff88b896603b`) against the live module and
AST. The assigned count and file identity are correct; one fixture census is not.

## Required change

**Correct report `:47–49`.** Only **two** test functions take `mock_storage`:
`test_recall_command_returns_stored_content` (L50) and
`test_remember_no_extract_stores_retrievable_memory` (L58). One additional function,
`test_create_key_command` (L111), takes `monkeypatch` and `tmp_path`. Thus three functions use the
named fixtures in total, but the parenthetical **`mock_storage` ×3** is wrong. Replace it with
**`mock_storage` ×2, `monkeypatch`/`tmp_path` ×1**.

## Independently verified

- `tests/test_cli.py` is tracked and clean, **117 lines / 3,862 B**, with the reported SHA-256.
- AST confirms exactly **12** top-level tests at every reported line (29, 35, 42, 50, 58, 67, 75, 82,
  89, 100, 106, 111), with no classes or decorators. The textual count is also 12, and the reported
  collect-only total is consistent with this static inventory; collection was not rerun.

No test bodies, collection commands, builds, benchmarks, network calls, source edits, evidence edits,
or Git mutations were performed. Only this review file was written. `memdio search` succeeded.

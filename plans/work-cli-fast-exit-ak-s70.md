# Task AK — CLI fast exit (s67 proposal #6)

Date: 2026-12-24. Implements s67 proposal #6: at the end of CLI commands,
close the SQLite connection, flush stdout/stderr, then `os._exit(code)`
without waiting for interpreter teardown. Behavior (output order, exit codes,
committed rows) is unchanged. Local commit only; nothing pushed.

## Design

`memdio/cli/main.py`:

- `_ACTIVE_STORAGES` records every `StorageManager` returned by
  `_get_storage()`. `_close_active_storages()` closes them in reverse order
  (each `StorageManager.close()` closes its SQLite connection, which
  checkpoints WAL and releases locks), swallowing cleanup errors so the exit
  code is never changed by teardown.
- `_flush_streams()` flushes `sys.stdout` then `sys.stderr`.
- `_fast_exit(code)` runs `_close_active_storages()` -> `_flush_streams()` ->
  `os._exit(code)`.
- `app` is a `_FastExitTyper(typer.Typer)` overriding `__call__`. Console
  script `memdio` (`memdio.cli.main:app`), `python -m memdio.cli.main` and
  `app()` go through `__call__`: it awaits normal click/typer standalone
  handling and catches `SystemExit`, then maps the code exactly as CPython
  would (`None -> 0`, `int -> int`, non-int message printed to stderr -> 1)
  and calls `_fast_exit(code)`. A normal return also exits 0 (or the int
  result). Unexpected exceptions and `KeyboardInterrupt` are NOT converted:
  cleanup + flush run, then the exception is re-raised so tracing/exit stays
  as before.
- `CliRunner` / in-process tests call `app.main(...)` directly and bypass
  `__call__`, so existing `tests/test_cli.py` keeps normal return/exception
  semantics; no existing test was weakened or removed.

### Cleanup / exit ordering

1. click/typer finishes the command and produces the exit code (success 0,
   `typer.Exit` codes 1/3, usage error 2, `--help` 0).
2. `_close_active_storages()`: `StorageManager.close()` -> `sqlite3`
   `conn.close()` (committed WAL frames become durable/checkpointed, file
   locks released). Runs first for success and error paths.
3. `_flush_streams()`: flush `sys.stdout`, then `sys.stderr`.
4. `os._exit(code)`: skip Python interpreter teardown/GC (numpy, onnxruntime,
   fastembed module globals). No `atexit` handlers run; none of the CLI
   commands rely on them.

## Behaviour-preservation evidence

- Existing CLI tests (`tests/test_cli.py`, `test_rust_mc3m_wiring_s66.py`,
  `test_docs_optin_wired.py`, `test_first_run_model_notice_cli.py`) pass
  unchanged: 43 passed, 21 skipped (`-m "not slow"`) before adding new tests.
- New `tests/test_cli_fast_exit_ak_s70.py` (4 tests, all pass) runs the real
  `python -m memdio.cli.main` path against temp HOME stores:
  - success `encode`: rc 0, full 36-char ID line, row committed in
    `memories`, `journal_mode=wal`, `integrity_check=ok`, fresh writer can
    `BEGIN IMMEDIATE` / `wal_checkpoint(TRUNCATE)` succeeds; follow-up
    `decode` rc 0 returns the text.
  - error paths: missing `decode`/`delete` rc 1 with the same message, bad
    usage (`encode` without arg) rc 2; DB still `integrity_check=ok` and
    writable after the failed command.
  - no truncation: `list` piped to `cat` contains all 5 IDs; `list | head -n 2`
    yields the 2 complete first lines with empty real stderr; redirect to a
    file contains all 5 IDs; `encode ... | head -n 1` keeps the complete ID.
  - concurrency: 4 parallel CLI encodes on one temp store all rc 0, distinct
    IDs, all 4 rows present, `integrity_check=ok`.
- Slow concurrent-encode regression (s51 DB-lock, scratch dir outside repo,
  default 2000 prefill / 16 workers × 20 calls / 12 s lock holds):
  `MEMDIO_S51_TMP=/home/node/tmp/opencode/ak_s70/slow_tmp python3 -m pytest -q -m slow tests/test_cli_concurrent_encode_s50.py`
  -> `1 passed in 480.22s (0:08:00)`. No test skipped or deleted.

## Before/after timings

Harness (outside repo): `/home/node/tmp/opencode/ak_s70/run_timing*.sh`.
Same method as s67: wall clock via `date +%s%N` around
`HOME=$TH PYTHONPATH=$TREE memdio encode "Kickoff moved to Thursday standup room 3B" -t ak70`,
where `$TH` is a temp HOME whose `memdio/index.db` is a read-only online
backup (`mode=ro` + `backup()` API) of `/root/memdio/index.db`. Production
`index.db` mtime/size verified unchanged (1798099654 402006016 ->
1798099654 402006016). "old" = `git archive HEAD` of the pre-change tree
(22f317a) at `/home/node/tmp/opencode/ak_s70/old`; "new" = working tree with
this change. Each version had its own backup copy (385 MB, ~3,257 rows) and
writes went only to the temp HOME. PDF/env same: warm runs after 3 unrecorded
warm-ups each, cold runs preceded by `sync; echo 3 > /proc/sys/vm/drop_caches`
(root). Box was shared/noisy (load avg ~1.3-3.5), so interleaved runs used.

Interleaved harness (`run_timing2.sh`; warm n=9 each, cold n=4 each, every
cold run preceded by drop_caches, run order alternated):

| scenario | old median (min-max, spread) | new median (min-max, spread) | delta |
|---|---|---|---|
| warm CLI, n=9 | 1035 ms (977-1294, 317) | 1018 ms (913-1192, 279) | -17 ms |
| cold CLI, n=4 | 1680 ms (1649-1703, 54) | 1478 ms (1447-1507, 60) | -202 ms |

Second warm-only interleaved set (n=15 each): old median 899 ms
(806-1328, spread 522) vs new median 840 ms (790-1519, spread 729) ->
-59 ms (~6.6%). Early non-interleaved first pass was discarded because a
load spike inflated the new block (old warm 994 vs new 1309); timings above
are the interleaved ones. Warm saving is small and noisy on this box
(teardown/GC is partly overlapped with OS process exit); cold shows a larger
gain (~200 ms) because post-drop teardown faults cost more. All timed runs
printed `Memory stored with ID:` (all_ok=True).

What was timed: whole `memdio encode` CLI process wall clock from shell
spawn to exit (interpreter start, imports, StorageManager init, model load,
encode/store/relation scan, CLI exit/teardown).
What was NOT timed: individual phases; teardown isolated from process exit;
other CLI commands (list/decode/search/etc. get the same fast-exit path but
were not benchmarked); long-text encode; Rust codec path; production store
under concurrent API load; memory/RSS. No benchmark suite was run.

## Tests / full suite

- `ruff check memdio/cli/main.py tests/test_cli_fast_exit_ak_s70.py`: all
  checks passed.
- Fresh-clone full suite (`git clone` of the committed branch tip into
  `/home/node/tmp/opencode/ak_s70/clone`, fresh venv, `pip install -e
  '.[search,dev]'`, `HOME=$(mktemp -d) pytest -q -m "not slow"`):
  RESULT_PLACEHOLDER

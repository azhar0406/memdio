# P5 C1 snapshot evidence — session 24

**Result: PASS.** From `/home/node/work/memdio`, ran the parity golden `--check` command twice in
succession. Both reported `--check OK: no drift` and exited 0. Full command/output and run identity are
recorded in `phase5-results/c1-goldens-check-s24.txt`.

| Item | Value |
|---|---|
| Commands | Twice: `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` |
| UTC interval | `2026-12-17T07:45:11Z`–`2026-12-17T07:45:12Z` |
| HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| Snapshot manifest SHA-256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Python | 3.11.2 |
| Host | Debian GNU/Linux 12 (bookworm), Linux x86_64 |
| Exit codes | First: 0; second: 0 |

No source files were edited and no Git-mutating command was run. No benchmarks were run.

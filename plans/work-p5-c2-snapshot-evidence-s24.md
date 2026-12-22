# P5 C2 — byte-parity snapshot evidence (session 24)

**UTC:** 2026-12-17T06:51:06Z (pre-run metadata capture); evidence file written
2026-12-17T06:51:53Z.
**Branch / HEAD:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
**Mode:** READ-ONLY with respect to source and git. No source edits, no git-mutating commands.
Only the two evidence files were written (`phase5-results/c2-byte-parity-s24.txt` and this plan).

## Task

Criterion 2 rerun of the native byte-parity suite, with provenance pinned to the stable s24 source
snapshot manifest. I was the only worker running cargo for this task; another worker might have held
the build-cache lock briefly, so the run was given a 10-minute allowance. No lock contention or
blocking-wait message appeared in the output.

## Exact command

```bash
cd /home/node/work/memdio/memdio-rs
cargo test --locked --test byte_parity
```

## Environment / provenance

| field | value |
|---|---|
| command | `cd memdio-rs && cargo test --locked --test byte_parity` |
| working directory | `/home/node/work/memdio/memdio-rs` |
| cargo | `cargo 1.100.1 (3acc79c0c 2026-11-05)` |
| rustc | `rustc 1.100.1 (20ddd0171 2026-11-25)` |
| host | `a7yr9xquq7` |
| uname | `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`phase5-parity`) |
| snapshot manifest | `phase5-results/source-snapshot-s24/manifest.json` |
| manifest sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| snapshot id | `p5-stable-s24-20261217T043400Z-07a76158` |
| manifest identity digest | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |

Note: `memdio-rs/rust-toolchain.toml` now pins `channel = "stable"` (the earlier 1.79.0 pin was
raised because pyo3 0.29.0 declares `rust-version = 1.83`). The installed stable toolchain above is
what actually executed the test; the guide's 1.79.0 note is stale relative to the file on disk.

The test ran against the **live worktree** in `memdio-rs/`, not against a checkout extracted from
the snapshot. The snapshot was captured at this same HEAD (`manifest.repo.base_commit_HEAD =
64fae9be…`) and its manifest sha256 is recorded above as the provenance anchor.

## Result

- **Exit code: 0**
- Final summary line (verbatim):

```
test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s
```

- Build lines: `Compiling pyo3-ffi v0.29.3`, `Compiling pyo3 v0.29.3`,
  `Compiling memdio-rs v0.1.0 (...)`, `Finished 'test' profile [unoptimized + debuginfo] ... in 3.53s`.
- Test binary: `tests/byte_parity.rs` (72 tests, all `ok`); no warnings, no errors, no lock-wait
  message in the output.

The complete verbatim stdout+stderr (82 lines) is in
`phase5-results/c2-byte-parity-s24.txt`, together with the required header fields above and the
exit code.

## Reproduction commands used

```bash
# metadata
date -u '+%Y-%m-%dT%H:%M:%SZ'
uname -a
cd /home/node/work/memdio && git rev-parse HEAD
sha256sum phase5-results/source-snapshot-s24/manifest.json
jq '{snapshot_id, identity_digest, repo: (.repo|{base_commit_HEAD})}' \
   phase5-results/source-snapshot-s24/manifest.json
cd /home/node/work/memdio/memdio-rs && cargo --version && rustc --version

# test
cargo test --locked --test byte_parity
```

## Compliance

No `git add` / `commit` / `push` / `tag` / `checkout` / `fetch` was run; no Rust or other source
file was edited; no toolchain or `RUSTC_WRAPPER` setting was changed. The only writes were the two
new evidence files listed at the top.

# WORK — P5 C12 replayability check (session 24)

**Task:** verify the fmt/clippy/test/machete/deny commands recorded for C12 are replayable under pinned rustc 1.85.0 and record missing headers/output paths.
**Inputs:** `plans/work-p5-c12-toolchain-fix-s24.md`, `phase5-results/c12-rust-verification-loop.txt` (canonical, 6875 B, sha256 `743c2444…` re-hashed now = matches the digest recorded in the work file).
**Mode:** READ-ONLY. No cargo was run; no document edited; no Git mutation.
**Date:** 2026-12-17T08:42Z · **Host:** Debian GNU/Linux 12 (bookworm), x86_64, hostname `a7yr9xquq7`.

## 1. Verdict

**Replayable: yes, with conditions.** The five command lines are exact, the toolchain pin is exact, and every declared output log exists with the declared content. Replay depends on four environment facts the evidence records only partially (§4): 1.85.0 installed via rustup, kache shims first on `PATH`, the repo-root `deny.toml`, and `.venv` for maturin/pytest.

## 2. Recorded commands

From the evidence file "COMMANDS" block, working directory `memdio-rs/`:

| # | Command | Recorded exit |
|---|---|---:|
| 1 | `cargo fmt --check` | 0 |
| 2 | `cargo clippy --all-targets -- -D warnings` | 0 |
| 3 | `cargo test --locked` | 0 |
| 4 | `cargo machete` | 0 |
| 5 | `cargo deny check` | 0 |
| 6 | `../.venv/bin/maturin develop --locked` | 0 |
| 7 | `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` | 0 |

Note the path form differs between the COMMANDS block (`tests/…`) and the §4 result block (`../tests/…`); from `memdio-rs/` only `../tests/…` resolves (see M4 in §5).

## 3. Toolchain pin (observed facts)

- `memdio-rs/rust-toolchain.toml`: `channel = "1.85.0"`, `profile = "minimal"`, `components = ["rustfmt", "cargo", "clippy"]`; sha256 `c5d4a3a3…` matches the recorded input hash.
- `rustup show active-toolchain` inside `memdio-rs/` → `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`. The override works; the global default is `stable`.
- Installed toolchains include `1.79.0` and `1.85.0`, so the pin, not the default, selects the compiler here.
- `memdio-rs/Cargo.toml` line 8: `rust-version = "1.85"`.
- CI: `.github/workflows/rust.yml:42,103` and `parity.yml:50` all say `toolchain: "1.85.0"`.

Versions recorded in the evidence (and in `c12-raw-final-s24-fix2/versions.txt`): rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0. All binaries are present on this host except `maturin` on `PATH` (it exists at `.venv/bin/maturin`, 1.16.0).

## 4. Output paths and headers

Raw logs `phase5-results/c12-raw-final-s24-fix2/` (13 files) exist: `fmt.log` (0 B, empty = clean), `clippy.log`, `test.log`, `machete.log`, `deny.log`, `maturin-develop.log`, `pytest-native-parity.log`, `results.tsv`, `versions.txt`, `input-hashes.txt`, `native-provenance.txt`, `start_utc.txt` (07:45:57Z), `end_utc.txt` (07:46:11Z).

Present headers in the canonical file: repo/branch/HEAD, working directory, toolchain contract, dependency snapshot, input hashes, versions, host, commands, results with UTC windows and exits, output detail, native binding, parity, raw-log paths, evidence generation time, scope, verdict.

Cross-checks that reproduce:
- `results.tsv`: 7 rows, all exit 0, windows matching the evidence table.
- `test.log`: `test result:` lines 29+72+5+8+1+0+0 = 115 passed, 0 failed.
- `input-hashes.txt`: all 12 hashes match the files on disk now (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, lib.rs, dsp.rs, multichannel.rs, byte_parity.rs, dsp_parity_and_ecc.rs, deny.toml, rust.yml, parity.yml).
- `native-provenance.txt`: `.so` sha256 `d70bd1e9…`, 9188200 B, Build ID `142fc95a…`.
- The confirmation run `c12-raw-final-s24-toolchain-fix/` exists; the pre-fix canonical file `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` exists (23,812 B).

## 5. Gaps and risks (missing headers / documentation)

| # | Item | Assessment |
|---|---|---|
| M1 | **`deny.toml` location** | Only the repo root has one; the commands run from `memdio-rs/`, so cargo-deny must find it via its upward search. `deny.log` references `/home/node/work/memdio/deny.toml`, so it did. The evidence lists the file only as an input hash; it does not state this search behavior. |
| M2 | **kache shims** | `PATH` puts `/root/.local/lib/kache/shims` before `~/.cargo/bin`, so `cargo`, `rustdoc`, `cc`/`gcc`/`clang` resolve to kache shims. The evidence says "kache left configured as-is" but does not record the shim `PATH` or kache config. Shims change compiler invocation, not semantics; still an unrecorded replay input. |
| M3 | **`rustup` install line** | Recorded (`rustup toolchain install 1.85.0 --profile minimal --component rustfmt,clippy`, rustup 1.29.3) but not in the versions file; no `rustup --version` line in `versions.txt`. |
| M4 | **pytest path inconsistency** | COMMANDS says `tests/…`, §4 says `../tests/…`. From `memdio-rs/` only the latter resolves. Cosmetic but a literal copy of the COMMANDS line would fail. |
| M5 | **HEAD drift** | Evidence pins HEAD `64fae9b`; current HEAD is `b413cdf`. Working-tree input hashes still match, but a re-run at a different commit is not a byte-for-byte replay unless the tree is restored. |
| M6 | **No raw stdout of the five checks in one stream** | Each raw log exists individually, but no combined console transcript (the aggregated "Output detail" is a summary). `fmt.log` empty is consistent with exit 0. |
| M7 | **Timing plausibility** | The whole 7-step window is 14 s (test only 1 s) because the target dir was warm and kache cached; a cold replay will be much slower and may show different "Finished in" lines. The evidence does not say the run was warm. |
| M8 | **`cargo machete` version header** | `versions.txt` line reads bare `0.10.1` (no tool name), and `machete.log` lacks a version banner.
| M9 | **No `--locked` on fmt/clippy/machete/deny** | Only `cargo test --locked` and `maturin develop --locked` pin the lockfile; the others depend on the unchanged `Cargo.lock` hash (recorded, matching). |

## 6. Replay procedure (no cargo run here)

With the same tree (`git` at `64fae9b` or the working tree whose hashes match), 1.85.0 installed, the kache shim `PATH`, and `.venv` present:

```bash
cd memdio-rs
cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked \
  && cargo machete && cargo deny check
```

Expected on this tree: each step exit 0, 115 tests passing, machete clean, deny "advisories ok, bans ok, licenses ok, sources ok" with 3 non-fatal license-not-encountered warnings (0BSD, Unlicense, Zlib).

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-replayability-check-s24.md` | This report (new) |
| `plans/work-p5-c12-toolchain-fix-s24.md`, `phase5-results/c12-rust-verification-loop.txt`, `phase5-results/c12-raw-final-s24-fix2/*` | Read only |

Read-only. No cargo, no edit of checked documents, no Git mutation.

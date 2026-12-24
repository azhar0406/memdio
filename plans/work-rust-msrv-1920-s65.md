# Task AF — raise the pinned Rust toolchain 1.85.0 → 1.92.0 (s65)

Scope: toolchain pin files, CI workflows where needed, this note. No crate version
changes, no Python package version changes, no publish/tag/release, no push.

## Changes

| File | Change |
| --- | --- |
| `memdio-rs/rust-toolchain.toml` | `channel = "1.85.0"` → `"1.92.0"`; comment records the bump; history lines annotated `(1.85.0, now 1.92.0)` |
| `memdio-rs/Cargo.toml` | `rust-version = "1.85"` → `"1.92"` (MSRV contract must match the pin; mandatory, not a version bump) |
| `.github/workflows/rust.yml` | both `toolchain: "1.85.0"` → `"1.92.0"` (lines 59 and 132) |
| `.github/workflows/parity.yml` | `toolchain: "1.85.0"` → `"1.92.0"` (line 66); action SHA and `# stable` comment untouched (follow-up commit, reviewer CHANGES_REQUESTED) |

`rg -n "1\.85"` over all workflows and the two pin files returns nothing executable —
only the two intentional history/annotation comment lines in `rust-toolchain.toml`
(lines 12 and 15), which document the 1.79 → 1.85 → 1.92 progression. No stale workflow
pin remains.

Not changed:
- `decisions.md` (historical decision record) and `rust-ai-tooling.md` ("Confirm MSRV ≤
  1.85") are not in the allowed file list; `rust-ai-tooling.md:62` is now stale and
  should be updated by whoever owns that guide.
- `dtolnay/rust-toolchain` action SHAs untouched (same SHA, `# stable` comment); the
  action is pinned-by-SHA and takes the channel from the `toolchain:` input.

## Toolchain availability (checked first, nothing installed globally)

```
$ rustup toolchain list
stable-x86_64-unknown-linux-gnu (active, default)
1.79.0-x86_64-unknown-linux-gnu
1.85.0-x86_64-unknown-linux-gnu
$ cargo +1.92.0 --version
cargo 1.92.0 (344c4567c 2025-10-21)
```

1.92.0 was not preinstalled; the first `cargo +1.92.0 --version` auto-installed it into
the existing `/home/node/.rustup` toolchain dir via rustup's auto-install (no global
tool outside the existing rustup home, no system packages). It is now listed and is
selected by `rust-toolchain.toml`:

```
$ cd memdio-rs && rustup show active-toolchain
1.92.0-x86_64-unknown-linux-gnu (overridden by '.../memdio-rs/rust-toolchain.toml')
```

## Verification on this server

cargo build (release):

```
$ cd memdio-rs && cargo build --release
    Finished `release` profile [optimized] target(s) in 7.84s
```

cargo test: all suites green, 115 passed / 0 failed.

```
$ cd memdio-rs && cargo test
unittests src/lib.rs                     29 passed; 0 failed
tests/byte_parity.rs                     72 passed; 0 failed
tests/codec_roundtrip.rs                  5 passed; 0 failed
tests/dsp_parity_and_ecc.rs               8 passed; 0 failed
tests/dsp_roundtrip.rs                    1 passed; 0 failed
tests/parity_goldens.rs                   0 passed; 0 failed (ignored goldens, as before)
Doc-tests                                 0 passed; 0 failed
```

maturin wheel (throwaway venv under /home/node/tmp, no publish):

```
$ python3 -m venv /home/node/tmp/venv-msrv1920 && .../pip install maturin
maturin 1.17.0
$ cd memdio-rs && /home/node/tmp/venv-msrv1920/bin/maturin build --release \
      --interpreter /home/node/tmp/venv-msrv1920/bin/python
📦 Built wheel for CPython 3.11 to .../wheels/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl
```

That is the same command shape as the `build wheel (maturin, ...)` job in
`.github/workflows/rust.yml` (`maturin build --release --interpreter "$PYTHON_INTERPRETER"`).

zizmor 1.33.1, all three workflows (re-run after the parity.yml fix):

```
$ zizmor .github/workflows/ci.yml .github/workflows/parity.yml .github/workflows/rust.yml
No findings to report. Good job! (4 suppressed)
```

0 findings before and after the edits (the changed lines only replace a toolchain
string; action SHAs and permissions untouched).

## Parity workflow test (parity.yml fix follow-up)

The parity workflow's own `cargo test --locked --test byte_parity` step was run locally
on 1.92.0 (the toolchain `rust-toolchain.toml` selects):

```
$ cd memdio-rs && cargo test --locked --test byte_parity
test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out
```

## Fresh-clone full suite (branch tip after the last edit)

```
git clone /home/node/work/memdio /home/node/tmp/fc-msrv1920   # local clone of branch tip
python3 -m venv .../venv && pip install -e '.[search,dev]'
HOME=$(mktemp -d) .../pytest -q -m "not slow"
```

Result: **3420 passed, 112 skipped, 0 failed** (`3420 passed, 112 skipped in 91.14s`) —
identical to the baseline 3420/112/0. Local install imported the native extension
(`import memdio` on CPython 3.11.2).

## Commit

One local commit on the current branch; the hash is whatever `git rev-parse HEAD`
reports (it is not repeated here, since amending this note changes it).

```
 .github/workflows/rust.yml       |   4 +-
 memdio-rs/Cargo.toml             |   2 +-
 memdio-rs/rust-toolchain.toml    |   7 ++-
 plans/work-rust-msrv-1920-s65.md | note
```

Local only — nothing pushed, no tag, no release, no publish. Throwaway clone
(`/home/node/tmp/fc-msrv1920`), venvs (`/home/node/tmp/venv-fc`,
`/home/node/tmp/venv-msrv1920`) and the `mktemp -d` HOME were removed afterwards.

## Outcome

Pin raised to 1.92.0 in `rust-toolchain.toml`, `Cargo.toml` (MSRV), `rust.yml` and
`parity.yml`; cargo build/test, a maturin wheel and the parity `byte_parity` test are
green on 1.92.0; zizmor 0 findings; fresh-clone suite matches baseline. Tests in
`cargo test` are 115 passed total — the Python suite count is 3420/112/0. Two local
commits (initial pin + parity.yml follow-up); nothing pushed.

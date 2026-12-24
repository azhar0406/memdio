# Task AA — fix `test_cargo_build` fallback (s61)

## 1. Problem

`tests/test_rust_extension.py::TestRustSourceCompiles::test_cargo_build` falls
back (when `maturin` is not on PATH) to `cargo build --release` with RUSTFLAGS
hard-coded to macOS Homebrew flags:

```
-L native=/opt/homebrew/opt/python@3.14/Frameworks/Python.framework/Versions/3.14/lib -l python3.14
```

On Linux the `-l python3.14` flag makes `ld` fail with
`cannot find -lpython3.14: No such file or directory` for **every** crate build
script (crc32fast, quote, proc-macro2, libc, …), because no `libpython3.14`
exists on the default linker search path. The build never reaches the actual
extension crate. Reproduced on this server (Debian 12, Python 3.11.2) and on
Ubicloud `ubicloud-standard-4` runners.

## 2. ci.yml maturin findings

**The ci.yml test job does NOT install maturin.** Evidence:

- `ci.yml:29` — `python -m pip install ".[search,dev]"`.
- `pyproject.toml:43-54` — the `dev` extra lists pytest, pytest-asyncio,
  pytest-cov, ruff, mypy, openai. **No maturin.**
- `pyproject.toml:27-42` — the `search` and `bridge` extras have no maturin
  either.
- `ci.yml:34-37` — the Pytest step runs `python -m pytest -q -m "not slow"`.
  `test_cargo_build` carries no `slow` marker, so it IS collected.

Maturin IS installed, but only in the **separate** `rust.yml` rust-wheel job:
`rust.yml:130` — `python -m pip install --upgrade pip maturin` (the step name
is at `rust.yml:129`). That job builds wheels, not the pytest suite, so it
never helps `test_cargo_build`.

Conclusion: in the ci.yml test job, `shutil.which("maturin")` returns `None`,
and the test always takes the cargo fallback path — on every OS and runner.

## 3. Why GitHub `ubuntu-latest` passed

At the release head `3cbf557` (2026-12-22), ci.yml still ran on `ubuntu-latest`
(commit `d4e53fa` moved it to `ubicloud-standard-4` on 2026-12-23). GitHub API
check confirmed CI workflow run `50858531048` on `3cbf557` was
**completed/success** (`plans/release-readiness-s42.md:83-86`). The preceding
failed run `50853069353` on `d0268ba` was due to
`test_parity_native_locator.py` (fixed by `3cbf557`), **not** `test_cargo_build`
(`status.md:4301-4309`).

On GitHub `ubuntu-latest`, `cargo` IS on PATH (GitHub-hosted Ubuntu images ship
the Rust toolchain), so the test does not skip on cargo absence. Maturin is
absent (§2), so the cargo fallback runs. For the overall CI run to be success,
`test_cargo_build` must have **passed** (not skipped, not failed).

The macOS RUSTFLAGS fallback passes on Linux only if `-l python3.14` is
satisfiable by `ld` — i.e. `libpython3.14.so` is on the default linker search
path. Public upstream evidence makes this plausible for GitHub `ubuntu-latest`
in late 2026:

- `actions/runner-images` issue #14748 documents the October/November 2026
  migration of `ubuntu-latest` to Ubuntu 26.04 (Resolute).
- The runner-image documentation lists system Python 3.14.4 for Ubuntu 26.04,
  and its `install-python.sh` installs `python3-dev` (which pulls the dev
  package containing the shared library).
- Ubuntu Resolute's published `libpython3.14-dev` file list includes both
  `/usr/lib/x86_64-linux-gnu/libpython3.14.so` and `.a`.
- A nonexistent `-L native=/opt/homebrew/...` directory is silently ignored by
  `ld` (a missing search dir is non-fatal), so only the `-l python3.14` flag
  needs to resolve.

**Caveat (honesty bound):** this library mechanism is an *inference* from the
green historical run plus upstream image documentation, not a direct inspection
of that run's filesystem. The green CI API result proves `test_cargo_build`
passed (the overall job succeeded and there is no skip/xfail path for it), but
I did not reproduce a live `ubuntu-latest` runner or read the historical job
logs (GitHub returns HTTP 403 on unauthenticated log requests). The upstream
package evidence above is consistent with the inference but does not by itself
prove the exact runner image version used by run `50858531048`.

On this server (Debian 12 bookworm, system Python 3.11.2) and on
Ubicloud runners, `libpython3.14` is absent:

```
$ ldconfig -p | grep libpython3
    libpython3.11.so.1.0 (libc6,x86-64) => /lib/x86_64-linux-gnu/libpython3.11.so.1.0
    libpython3.11.so (libc6,x86-64) => /lib/x86_64-linux-gnu/libpython3.11.so
```

Only `libpython3.11` exists, so `-l python3.14` fails for every build script.

**Root cause**: the fallback RUSTFLAGS were macOS-specific but applied
unconditionally to all platforms. On GitHub `ubuntu-latest` the failure was
likely masked by the image shipping `libpython3.14` (inference, §3 above); on
Debian/Ubicloud it is exposed.

## 4. What changed

File: `tests/test_rust_extension.py`, method `test_cargo_build`.

The macOS-only RUSTFLAGS are now applied **only when `sys.platform == "darwin"`**.
On Linux the fallback runs plain `cargo build --release` with only
`PYO3_PYTHON=sys.executable` set — no RUSTFLAGS.

This was verified to work on Linux before committing: plain
`cargo build --release` with `PYO3_PYTHON` set exits 0 on this server
(pyo3 `extension-module` defers the libpython link, so no `-l` flag is needed).
The assertion (`returncode == 0`) is unchanged — the compile must still succeed
wherever the test runs. No test is weakened or skipped on Linux.

## 5. Server test results

### Before (unchanged test, this server)

```
.venv/bin/python -m pytest tests/test_rust_extension.py::TestRustSourceCompiles::test_cargo_build -q
→ FAILED
  error: linking with `cc` failed: exit status: 1
  /usr/bin/ld: cannot find -lpython3.14: No such file or directory
  error: could not compile `crc32fast` (build script) due to 1 previous error
  … (quote, proc-macro2, libc, target-lexicon — same error)
```

### After (fixed test, this server)

```
.venv/bin/python -m pytest tests/test_rust_extension.py -q
→ 18 passed in 0.35s
```

`test_cargo_build` now **passes** (not skipped) on Linux.

## 6. Full-suite numbers

Two environments are reported, because they are not directly interchangeable.

### Clean Task R venv (apples-to-apples baseline)

The pre-fix baseline is the Task R clean-venv run, recorded at
`/home/node/tmp/opencode/review-task-r.md:108-122` and `status.md:4532` /
`status.md:4535`:

```
venv/bin/python -m pytest -m "not slow" --tb=short -q
→ 1 failed, 3437 passed, 74 skipped in 221.80s
```

The one failure is explicitly `test_cargo_build` with
`ld: cannot find -lpython3.14` (review-task-r.md:122). After this fix, the
reviewer re-ran the same command in that same venv (which imports `memdio` and
`memdio_rs` from this repo) and observed:

```
/home/node/tmp/opencode/review-r-work/venv/bin/python -m pytest -m "not slow" --tb=short -q
→ 3438 passed, 74 skipped in 57.89s
```

| Metric | Before (Task R venv) | After (Task R venv) |
|--------|----------------------|---------------------|
| passed | 3437 | **3438** |
| failed | 1 (`test_cargo_build`) | **0** |
| skipped | 74 | 74 |

Delta: **+1 passed, −1 failed, unchanged skips**, no new failures. The known
cargo-link failure is gone. (Do NOT attribute the 3437/74/1 baseline to
`status.md:4303` — that line records 3419/74/1 from an older `3cbf557`
clean-venv run. The 3437 baseline is Task R's, at the citations above.)

### Current project `.venv`

This server's `.venv` has a different package set: it lacks `fastembed` and
`openai` but has an importable `memdio_rs_native`, which changes collection and
environment-dependent skips relative to the Task R venv. Its pre-fix baseline
(from prior tasks, `status.md:4298`) was 3482 passed / 4 skipped / 1 known
failure; after a later test addition the CI-style run reported 3494 passed /
1 failed / 6 skipped.

After this fix (`.venv`, `-m "not slow"` — the CI default):

| Metric | Before (this server `.venv`) | After (this server `.venv`) |
|--------|------------------------------|-----------------------------|
| passed | 3494 | **3495** |
| failed | 1 (`test_cargo_build`) | **0** |
| skipped | 6 | 6 |

```
.venv/bin/python -m pytest -q -m "not slow"
→ 3495 passed, 6 skipped, 1 warning in 102.90s
```

Confirmed via stash/pop A-B comparison: with the old test →
`1 failed, 3494 passed, 6 skipped`; with the new test →
`3495 passed, 6 skipped`. Delta: **+1 passed, −1 failed**, 0 new failures.

Both environments show the same fix effect: the cargo-link failure is
eliminated with no new failures.

## 7. zizmor

```
zizmor 1.33.1
→ No findings to report. Good job! (7 suppressed)
```

Run over `ci.yml`, `parity.yml`, `rust.yml`. ci.yml was not edited (no change
needed — the fix is test-only); all existing actions remain SHA-pinned and
`permissions: contents: read` is unchanged.

## 8. Files changed

- `tests/test_rust_extension.py` — macOS RUSTFLAGS gated behind
  `sys.platform == "darwin"`; Linux uses plain cargo build.
- `plans/work-ci-cargo-link-s61.md` — this file.

ci.yml was **not** edited: plain `cargo build --release` works on Linux without
maturin, so no `pip install maturin` is needed in the test job.

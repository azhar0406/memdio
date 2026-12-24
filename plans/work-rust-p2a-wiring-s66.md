# Task AG (s66) — P2a part 1: wire `MEMDIO_USE_RUST` into the MC3M codec path (s55 Option A)

- Repo: `/home/node/work/memdio`, branch `phase6-archive`. Local commit only; nothing
  pushed/tagged/published. The native wheel was built with maturin and INSTALLED into a
  throwaway venv under `/home/node/tmp/opencode/` only; the built artifact itself landed
  in the host's shared cargo target dir (`/home/node/cargo-target/wheels/
  memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`, because cargo config redirects
  `target-dir`) — a future rebuild should pin `maturin build --out <throwaway>` so the
  artifact also stays under `/home/node/tmp`. Workflows untouched. Date: 2026-12-24.
- Design source: `plans/work-rust-optin-wiring-s55.md` §5 (Option A), test plan T1–T7.
  Context on the native crate: `plans/work-rust-core-proto-s59.md`.

## What was implemented (Option A, as designed)

1. **`memdio_rs/_loader.py`** — added the MC3M selector alongside the existing MEM3
   surface (MEM3 exports untouched):
   - Imports `encode_to_signal_py`, `decode_from_signal_py`, `DSP_SAMPLE_RATE`,
     `DSP_SEGMENT_LENGTH` from `memdio_rs_native` (bindings already existed in
     `memdio-rs/src/lib.rs`; **no Rust change was needed**).
   - Runs a second round-trip self-check over the MC3M pair (ASCII + unicode samples:
     `decode_from_signal_py(encode_to_signal_py(sample)) == sample`) after the MEM3
     self-check passes.
   - New surface: `mc3m_backend()`, `mc3m_fallback_reason()`, `using_rust_mc3m()`,
     `mc3m_dsp_params()`, `encode_signal(text) -> np.ndarray(float64)`,
     `decode_signal(signal) -> str`, and the raw `native_encode_signal` /
     `native_decode_signal` callables (None unless active).
   - Fallback semantics: missing extension + opt-in → **one** stderr warning line,
     then the pure-Python codec (as before). The warning lost the now-false suffix
     "(the opt-in is NOT wired into memdio's codec path yet)"; the line is now
     `memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed; using pure Python`.
     An *installed* extension failing a self-check falls back **silently** (unchanged rule).
2. **`memdio/core/multichannel.py`** — `MultiChannelEncoder.encode/decode` became thin
   dispatchers over the unchanged pure-Python bodies (renamed `_encode_python` /
   `_decode_python`):
   - Reads `MEMDIO_USE_RUST` **once at module import** with the loader's vocabulary
     (`1/true/yes/on`); only then imports `memdio_rs._loader` (import failure = silent
     pure-Python, e.g. blocked/uninstalled `memdio_rs`). When unset, `memdio_rs*` is
     never imported at all — verified by import-log probe (T2).
   - Dispatch only when the loader reports `mc3m_backend() == "rust"` **and** the
     instance geometry matches the native DSP constants (`sample_rate == 48000 and
     segment_length == 960`; the native codec hard-codes them). Non-default instances
     (e.g. `retrieve()` decoding a blob at another sample rate) stay pure-Python.
   - Native decode errors are mapped to `DecodeError` (a `ValueError` subclass), the
     same contract the Python decoder enforces for corrupt payloads.
   - Scope kept as specified: signal encode/decode only. FLAC writing (soundfile),
     MC3M framing, SQLite schema and `encoder_version = 3` are unchanged; storage
     format is byte-identical across backends (proven below).
3. **Docs** — README opt-in paragraph rewritten (wheel is **not on PyPI**, build-from-source
   maturin commands, what the opt-in does/does not do, warning text); CHANGELOG entry under
   `## Unreleased` only. No version bumped. `docs/releases/v0.3.0/correction.md` left
   untouched (historical).

## Test implementation (T1–T7)

- **T1** `tests/test_rust_mc3m_wiring_s66.py` (loader unit, reload-isolated):
  opt-in spellings `1/true/TRUE/yes/On/yEs` vs `0/false/""/off/unset`; native-absent
  (meta-path-blocked) → exactly one warning + working Python fallback; installed-but-broken
  MC3M pair (patched `decode_from_signal_py`) → **silent** fallback with reason recorded;
  native surface (`mc3m_dsp_params() == (48000, 960)`, `__module__` under
  `memdio_rs_native`, ndarray float64 round-trip). Dispatcher unit tests with a fake
  loader: geometry gate (including `duration_per_slot=0.02001` mapping to the same
  960 segment), python-mode fallback, `ValueError`/`RuntimeError` → `DecodeError`.
- **T2** real-CLI subprocess with `HOME=<tmp>`: opt-in=1 + `memdio_rs_native` import-blocked
  → exit 0, round-trip, **exactly one** warning line on encode and on decode;
  opt-in `0`/`false`/unset + both packages blocked → exit 0, round-trip, zero warning,
  and the import-block log proves `memdio_rs` was never even attempted.
- **T3** real-CLI subprocess + in-process probe with the wheel installed: no warning;
  probe reports `mc3m == "rust"`, `using_rust` True, `native_module` starting with
  `memdio_rs_native`, and native-signal FLAC **byte-equal** to Python-signal FLAC;
  not-opted-in probe imports **zero** `memdio_rs*` modules.
- **T4** golden fixtures (`tests/fixtures/golden`, all 16 entries): native decode of each
  recorded blob equals the golden text and golden SHA-256; Python decoder cross-decodes
  the same signal; native re-encode → FLAC bytes identical to the pure-Python re-encode
  in the same venv (isolates codec parity from libsndfile version drift); each decoder
  also reads the *other* encoder's signal.
- **T5** CLI byte-parity: two fresh temp-HOME stores, same 4-text corpus (ASCII,
  unicode incl. Korean/emoji, ~300-char, 1-char) encoded via CLI with `MEMDIO_USE_RUST=0`
  vs `=1`; `flac_blob` bytes identical per text; cross-decode both directions.
- **T6** regression = full-suite runs below (test_cli, loader/parity/determinism suites).
  `parity.yml` was **not** touched (workflows are off-limits for this task), so the CI
  matrix cell that exercises the CLI path under `MEMDIO_USE_RUST=1` is still missing —
  flagged for the follow-up workflow task.
- **T7** `tests/test_docs_optin_wired.py` (replaces `test_docs_optin_not_wired.py`):
  README must say "not on PyPI", show the maturin build, and state the wheel-less opt-in
  is inert; loader source must no longer carry the stale "NOT wired … yet" wording;
  CHANGELOG guards kept (single 0.3.2 section, Unreleased ordering, historical
  correction wording preserved); CLI subprocess proof (one warning without the
  extension; total silence when not opted in).

Native-wheel-dependent tests (T3–T5, T1-native branches) skip cleanly via
`skipif(not importable)` when the wheel is absent — CI does not install it, and the
fresh-clone CI run confirms the skips (below).

## How to build the native wheel (throwaway, nothing published)

```bash
python3 -m venv /home/node/tmp/opencode/s66-native-venv    # python 3.11
/home/node/tmp/opencode/s66-native-venv/bin/pip install -e '.[search,dev]' maturin
cd memdio-rs && /home/node/tmp/opencode/s66-native-venv/bin/maturin build --release
# wheel: /home/node/cargo-target/wheels/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl
/home/node/tmp/opencode/s66-native-venv/bin/pip install --no-deps --force-reinstall <that .whl>
```
`maturin build` honours the pinned toolchain (`memdio-rs/rust-toolchain.toml`, 1.92.0).
The wheel's *distribution* name is `memdio_rs` while its *module* is `memdio_rs_native`,
which is why it never shadows the pure-Python `memdio_rs` fallback.

## Measurements — `memdio encode` end-to-end wall time (short text)

What was timed: **subprocess wall-clock of `memdio encode "meeting at 3pm with Alice
(run i)"`** (25-char base text `meeting at 3pm with Alice` plus a ` (run i)` suffix per
call) from the venv console script, per-backend fresh temp HOME. In each backend's loop
the first call (i=1) is a discarded warm-up (it grows the SQLite schema and warms the
embedding-model cache in the shared `XDG_CACHE_HOME`); calls i=2..6 are the 5 timed runs.
The number therefore includes
Python interpreter start + typer/imports + SQLite open + codec (Python or Rust) +
soundfile FLAC encode + embedding load/forward + SQLite write/commit. NOT timed:
codec-only micro-cost, decode, corpus-scale runs, cold first-download.

| env | runs (median of 5, 1 discarded warmup) | median wall |
|---|---|---|
| `MEMDIO_USE_RUST` unset (pure-Python codec) | 5 | **743 ms** |
| `MEMDIO_USE_RUST=1` + wheel installed (Rust codec) | 5 | **682 ms** |

Measured with a bash script (`/home/node/tmp/opencode/s66-timing.sh`): fresh temp HOME
per backend, one sequential loop of six `memdio encode` calls appending the suffix
` (run i)` (i = 1..6, same 25-char base text each call); iteration 1 is discarded as a
warm-up, the median of iterations 2..6 (5 timed runs) is reported,
`XDG_CACHE_HOME` shared across runs. The wall number
covers: interpreter start, typer/memdio imports, SQLite open + schema, MC3M codec
(Python or Rust), soundfile FLAC encode, fastembed model load + forward pass, and the
SQLite insert/commit — i.e. the real `memdio encode` command, not codec-only micros.
**End-to-end saving is only ~61 ms median** because the codec is a minority of the CLI
cost; the codec-only in-process medians (7 runs) for context, NOT the CLI number:
pure-Python `MultiChannelEncoder._encode_python` **69.8 ms** vs native
`encode_to_signal_py` **1.23 ms** (~57x on the codec step alone). Decode, corpus-scale
runs, and cold model-download were not timed.

## Verification runs (all with `HOME=$(mktemp -d)`, `-m "not slow"`)

- Fresh-clone CI run (branch tip, `pip install -e '.[search,dev]'`, **no** native
  wheel): see "CI result" below.
- Native venv (maturin wheel installed, opt-in unset): **3573 passed / 3 skipped /
  0 failed** in 1:53. The first such run showed one flake,
  `test_rust_extension.py::TestRustSourceCompiles::test_cargo_build`: cargo tried to
  rewrite a root-owned **read-only** `libpyo3_macros-*.so` left in the *shared*
  `/home/node/cargo-target` (kache-managed) by a concurrent build; the isolated
  rerun of that single test on a pre-change base clone passed (`1 passed`) and the
  whole-suite rerun here was clean. CI does not compile Rust at all, so CI is
  unaffected.
- Native venv, **`MEMDIO_USE_RUST=1` exported** (native MC3M dispatched for the
  whole suite wherever geometry allows): **3572 passed / 4 skipped / 0 failed** in
  1:31. The 4th skip (vs 3 above) is the pre-existing
  `test_rust_extension.py::TestLoader::test_default_backend_is_python_fallback`:
  its documented premise is "extension not importable **and** user has not opted
  in", which this run violates on purpose — under opt-in + wheel the loader is
  legitimately `"rust"` (the wiring doing its job). The test now skips when
  `using_rust()` is True instead of failing its own premise (test-only edit).
- Targeted files (`test_rust_mc3m_wiring_s66`, `test_rust_loader_optin`,
  `test_docs_optin_wired`, `test_rust_extension`, `test_golden_decode`):
  75 passed / 1 skipped (opt-in unset); 92 passed / 2 skipped (opt-in set).

### Reviewer fixes (follow-up commit on top of the original)

Reviewer 4de9586f (`/home/node/tmp/opencode/review-task-ag.md`) requested docs/test-only
corrections, applied in one follow-up commit: (1) README now installs the wheel maturin
actually builds (`memdio_rs-*.whl`, module `memdio_rs_native`) with `--out` pinning the
output dir, and the README guard asserts that exact name (rejecting the fictional
`memdio_rs_native-*.whl`); (2) the loader docstring now states the true silence rules
(no opt-in / self-check failure: silent; opt-in + missing extension: exactly one stderr
warning); (3) this note corrected: timed text is 25 chars (` (run i)` suffix per call),
the loop is sequential i=1..6 with iteration 1 discarded (not "alternating 1-char
suffixes"), and the wheel-artifact path vs throwaway-venv install location are
reconciled (shared cargo target dir, `--out` recommended going forward). No behavior
change; no version bump; nothing pushed.

### CI result (fresh clone of branch tip, no native wheel)

The CI venv (throwaway `s66-ci-venv`, `pip install -e '.[search,dev]'`) reports
`native absent: ModuleNotFoundError`, then `HOME=$(mktemp -d) pytest -q -m "not slow"`
gives **3443 passed / 133 skipped / 0 failed** (1:24). The baseline was 3420/112/0;
the delta (+23 passed, +21 skipped) is exactly the new files: the 21 native-dependent
tests in `tests/test_rust_mc3m_wiring_s66.py` (T1's two native branches, T3 both cases,
all 16 golden-parity T4 cases, T5) skip cleanly without the wheel, the remaining
T1/T1b/T2 tests and the rewritten docs guards pass, and one extra pass comes from the
docs-guard rewrite (5 -> 6 tests). Other agents landed commits on the branch between
the baseline recording and this run, so totals are reported as measured. **0 failed.**
(The CI run was launched from the pre-amend commit `6a52558`; the amend only filled
in this docs section afterwards, so the tested code is identical to the final commit.)

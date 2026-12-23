# Task I (s55) — Rust opt-in wiring: read-only findings and options note

- Repo: `/home/node/work/memdio`, branch `phase6-archive`, base HEAD `3349bf7`.
- Date: 2026-12-23. Scope: **read-only investigation**; the only repo change is this file (local commit).
- Raw evidence: `/home/node/tmp/opencode/task-i-evidence/` — `s55-repro-commands.txt`, `s55-truthfulness.txt`, `s55-doc-claims.txt`, `s55-git-history.txt`, `s55-provenance-harness.txt`, and `repro-s55/` (scripts + outputs).

## 0. Bottom line

1. `memdio_rs._loader` is **not imported anywhere in `memdio/`** on any branch or commit. With `MEMDIO_USE_RUST=1`, importing `memdio.cli.main`, `memdio.core.encoder`, `StorageManager` and running `memdio encode` / `memdio decode` loads **zero** `memdio_rs*` modules.
2. The `MEMDIO_USE_RUST` opt-in has **no effect** on CLI, REST, MCP or storage codec paths. `_loader.py` is correct in isolation but orphaned: only tests and benchmark scripts import it.
3. Git history proves it was **never wired** (not "wiring regressed"): no commit on any ref imported `_loader` or `memdio_rs` from `memdio/`.
4. README / CHANGELOG / release-notes opt-in claims are verbatim-present but **misleading**, since nothing in the runtime path activates the loader.
5. `docs/releases/phase0/provenance.md:32` is explained by the benchmark harness: it sets `MEMDIO_USE_RUST=1` itself around `import memdio_rs._loader` and imports `memdio_rs_native` directly. It says nothing about production `memdio encode/decode`.
6. Recommendation: **Option B now**, defer Option A to a separate reviewed change (it needs loader work for the MC3M codec, not a one-line import).

## 1. Reproduction and evidence-dir truthfulness (requirement 1)

Fresh checks re-run at HEAD `3349bf7`, fresh temp `HOME` under `repro-s55/home*`, fresh subprocesses, venv `/home/node/work/memdio/.venv` (`memdio_rs_native` IS installed there: `.venv/lib/python3.11/site-packages/memdio_rs_native/`).

- **sys.modules probe** (`repro-s55/probe_sys_modules.py`, output `repro-s55/probe_sys_modules.out.json`): `MEMDIO_USE_RUST=1`; after importing `memdio.cli.main`, `memdio.core.encoder`, `memdio.core.storage.StorageManager` and constructing `StorageManager(tmpdir)`, every snapshot `before_imports`, `after_memdio_cli_main`, `after_memdio_core_encoder`, `after_StorageManager_import`, `after_StorageManager_init` is `[]` for `memdio_rs*` / `memdio_rs_native*`. Loaded `memdio` modules: `memdio`, `memdio.cli`, `memdio.cli.main`, `memdio.core`, `memdio.core.encoder`, `memdio.core.storage`, `memdio.core.validators`.
- **CLI round-trip** (`repro-s55/cli_roundtrip.txt`): `MEMDIO_USE_RUST=1 memdio encode "hello opt-in repro s55"` exit 0, `memdio decode <id>` exit 0, content matches. stderr: encode = 86 bytes only the embedding-model notice (`No module named 'fastembed'`); decode = 0 bytes. No Rust warning line.
- **Valid import blocker** (`repro-s55/cli_roundtrip_blocked.txt`, blocker `repro-s55/blocker/sitecustomize.py` uses a proper `MetaPathFinder.find_spec(self, fullname, path=None, target=None)` raising `ImportError` for `memdio_rs*`/`memdio_rs_native*`): with `MEMDIO_USE_RUST=1` and `PYTHONPATH` pointing at the blocker, `memdio encode "blocked import test"` and `memdio decode <id>` both exit 0 and round-trip. => the CLI never even attempts to import `memdio_rs*`.
- **Static check** (`s55-repro-commands.txt`): `rg -n 'memdio_rs|_loader|MEMDIO_USE_RUST' memdio/` returns exactly one line, a **comment** at `memdio/core/encoder.py:240` ("matches memdio_rs._encode_bytes exactly"). `rg -n 'importlib|__import__' memdio/` returns nothing (no dynamic import either). `memdio/__init__.py` only sets `__version__`.

### Truthfulness of the pre-existing evidence dir

Checked `repro.txt`, `doc-claims-MEMDIO_USE_RUST.txt`, `probe3.stderr`, `blocker/`, `clitest/`, `optin-repro/`; details in `s55-truthfulness.txt`.

- `repro.txt` **PROBE 1** (sys.modules = NONE) is truthful and was reproduced.
- `repro.txt` **PROBE 2** is **not reliable as written**: the old `blocker/sitecustomize.py` defines `find_spec(self, name, path=None)` (2–3 positional args), but CPython calls `find_spec(name, path, target)` (4 args), so *any* import after sitecustomize raises `TypeError: _NoMemdioRs.find_spec() takes from 2 to 3 positional arguments but 4 were given`. Re-running `memdio decode` with the old blocker gives exit 1 and that traceback (`repro-s55/old_blocker_bug.txt`). `clitest/` is empty (no logs back the "CLI exit codes 0" line).
- `probe3.stderr` is that same TypeError from the old broken blocker, **not** a loader warning; it is not evidence about the v0.3.1 warning.
- The new valid blocker above supersedes Probe 2 and confirms exit 0 with `memdio_rs*` imports hard-blocked.
- `s55-verify.txt` (pre-existing) was captured at older commit `fa8b989`; consistent with the above, and re-verified fresh at `3349bf7`.

## 2. Documentation claims that the opt-in works (requirement 2.1)

Verbatim lines are in `s55-doc-claims.txt`. Every opt-in claim in the requested scope:

| File:line | Claim (abridged) | Status |
|---|---|---|
| `README.md:50-57` | PyPI wheel is pure-Python; separate `memdio_rs-*.whl`; "Set `MEMDIO_USE_RUST=1` with that wheel installed to activate the Rust codec (it passes a round-trip self-check first); without the wheel memdio prints one warning line on stderr and uses the bundled pure-Python fallback" | **Misleading**: `memdio encode/decode` never imports the loader, so nothing is activated and no warning is printed by the CLI. |
| `CHANGELOG.md:21-28` | v0.3.1 "Rust opt-in: no longer silent when the extension is missing"; `_loader.py` prints `memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed; using pure Python` once per process | **Misleading** for users: true only if someone imports `memdio_rs._loader` directly; the `memdio` CLI never does. |
| `CHANGELOG.md:49-50` | "the fallback wording updated (it is no longer silent under `MEMDIO_USE_RUST=1`)" | **Misleading** (same reason; silence is unchanged on the app path). |
| `CHANGELOG.md:57-78` | "Rust native extension with `MEMDIO_USE_RUST` opt-in"; `_loader.py` activates `memdio_rs_native` only when opt-in + self-check; `MEMDIO_USE_RUST=1` without wheel "simply falls back to the pure-Python codec (verified in a clean venv ... encode/decode round-trip OK)" | **Misleading**: `backend()/fallback_reason()` describe the loader only; encode/decode always run the pure-Python `memdio/core/multichannel.py` codec. |
| `docs/releases/v0.3.0/release-notes.md:10-19` | "Rust native extension, opt-in via `MEMDIO_USE_RUST`"; "Activation is opt-in and safety-checked: `memdio_rs/_loader.py` uses the native module only when `MEMDIO_USE_RUST` is truthy **and** a codec round-trip self-check passes"; "`backend()` / `using_rust()` / `fallback_reason()` expose which path is live" | **Misleading**: describes `_loader.py` in isolation; "which path is live" is never consulted by prod code. |
| `docs/releases/v0.3.0/release-notes.md:27-31` | "With `MEMDIO_USE_RUST=1` and no native wheel installed ... memdio silently falls back to pure Python — verified in a clean venv: `backend() → python-fallback`, `fallback_reason() → "No module named 'memdio_rs_native'"`, encode/decode round-trip OK" | **Misleading**: the venv check imported the loader directly; app encode/decode never changes path. |
| `docs/releases/phase0/provenance.md:32` | "`MEMDIO_USE_RUST` unset ... and the Rust backend active" | **Not about the app opt-in**; see Section 3 (bench harness sets the var and imports the loader/native directly). |

No other `MEMDIO_USE_RUST` claims exist under `docs/` (only `provenance.md:32` and the v0.3.0 release notes; `rg` in `s55-doc-claims.txt`).

Adjacent docs outside the requested scope, noted for completeness: `memdio-rs/README.md:27-28,62-63` tells users to run `python -c "import memdio_rs; from memdio_rs import _loader; print(_loader.backend())"` directly; `PARITY.md:44,179,187` documents the loader-parity tests and the `MEMDIO_USE_RUST` CI matrix. Neither claims app wiring, but both can reinforce the impression that the opt-in is live.

## 3. `docs/releases/phase0/provenance.md:32` — what made Rust active (requirement 2.2)

Line 32: "All runs used explicit `MEMDIO_ACCURACY_TOLERANCE=0.25`, `MEMDIO_USE_RUST` unset, proxy variables unset, and the Rust backend active. `semantic.python.proxy = false` in every run. ..."

Why that is not a contradiction, and what it does **not** imply (evidence `s55-provenance-harness.txt`):

- Provenance's tested source is `62096dd` (2026-12-11), harness `memdio-rs/bench/run_bench.py` MD5 `bd648092b2ddb460c0c6d392df47c6e6`; checked out at `62096dd` the MD5 matches, and the harness is **identical to HEAD** (`git diff 62096dd HEAD -- memdio-rs/bench/run_bench.py` empty). `memdio_rs/_loader.py` existed at `62096dd`.
- The **operator environment** had `MEMDIO_USE_RUST` unset. The harness itself made the Rust loader active: `main()` (lines 942-963) calls `_load_backend(use_rust=True)`; `_load_backend` (lines 162-175) deletes any cached `memdio_rs._loader`, sets `os.environ["MEMDIO_USE_RUST"] = "1"`, imports `memdio_rs._loader`, and returns `loader.encode, loader.decode, loader.backend()`. It then restores the env var afterwards. `report["backend"]["active"] = rust_backend` and `rust_active = rust_backend == "rust"` (lines 957-964).
- The harness also imports `memdio_rs_native` **directly**, bypassing the loader: `_native_module()` line 199, `_load_native_module()` line 214, `measure_semantic_rust()` line 635 (and binding checks `_require_native_binding`). The separate `memdio_rs-0.1.0-*.whl` was installed on both hosts (provenance lines 19-20).
- Archived artifacts confirm the recorded fields: all four `docs/releases/phase0/postfix-gate-*.json` contain `backend = {"active": "rust", "python": "python-fallback", "rust_active": true, "rust_reason": null}`, `tolerance = {"explicit": true, "value": 0.25}`, `semantic.python.proxy = false`, `semantic.rust.proxy = false`, `gate.checks.active_rust = true`.
- Caveat: the JSON artifacts do not record the env var itself (`rg MEMDIO_USE_RUST docs/releases/phase0/` hits only `provenance.md:32`). "`MEMDIO_USE_RUST` unset" is an operator assertion; "Rust backend active" is recorded.
- **What it does not mean**: the harness measures the loader's legacy MEM3 `encode`/`decode` functions directly; it does not exercise `StorageManager.store/retrieve` / `MultiChannelEncoder` (MC3M), and it does not show that `memdio encode` or any application path ever used the Rust backend. So provenance is not evidence that the opt-in is wired; it is evidence the harness worked around the missing wiring.

## 4. Git history: was it ever wired? (requirement 2.3)

**No — `memdio/` application code has NEVER imported `memdio_rs._loader` or `memdio_rs`, on any branch, in any commit.** This was not a regression or "wiring that stopped": it was never wired. Evidence (`s55-git-history.txt`):

```
$ git log --all --oneline -S "_loader" -- memdio/          # empty
$ git log --all --oneline -S "import memdio_rs" -- memdio/  # empty
$ git log --all --oneline -S "from memdio_rs" -- memdio/    # empty
$ git log --all --oneline -S "memdio_rs" -- memdio/
7817d95 feat(codec): byte-exact parity across Rust and Python codecs
$ rg -n 'memdio_rs' memdio/
memdio/core/encoder.py:240:        # t_segment[j] = j / sample_rate (matches memdio_rs._encode_bytes exactly).
```

`--all` covers local branches (`main`, `phase5-parity`, `phase6-archive`) plus all remotes and tags. `git grep` for `memdio_rs|_loader` in `memdio/` on `main`, `phase5-parity`, `phase6-archive`, `origin/main`: only that same comment on the last three (none on `main`, where the comment commit `7817d95` is not present). The `7817d95` hit is a **comment only** (`git show 7817d95 -- memdio/` adds the docstring/comment, no import).

### Timeline of `memdio_rs/_loader.py`

| Commit | Date | Change |
|---|---|---|
| `a015535` | 2026-12-10 | Created `memdio_rs/_loader.py` (117 lines) with `memdio-rs` crate, bindings, CI, tests. Touches zero files under `memdio/`. |
| `6f7ba48` | 2026-12-10 | Lint only (`_loader.py` 2 lines; other new modules). |
| `b2183c3` | 2026-12-22 | v0.3.1: `_loader.py` +16 lines (one stderr warning when opt-in and native absent); touches `README.md`, `CHANGELOG.md`, `memdio/core/storage.py` (+32 = first-run embedding-model notice only, **no loader import**), `memdio/__init__.py` (version sync), tests. |

`git log --all --oneline -- memdio_rs/_loader.py` returns exactly those three commits.

Who imports the loader today (all non-production): `tests/test_rust_loader_optin.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_rust_loader_selfcheck.py`, `tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py` (via helpers/parity vectors), `tests/_parity_native.py`, `tests/test_codec_determinism.py`, `tests/test_rust_extension.py`, `tests/test_rust_dsp_cross_language.py`, `memdio-rs/bench/run_bench.py`, `memdio_rs/benchmark*.py`. `parity.yml` sets `MEMDIO_USE_RUST` for those tests, which import the loader themselves — the CI matrix exercises the loader in isolation, **not** through `memdio encode/decode`, which is why the gap stayed green.

## 5. Option A — wire the loader into the real encode/decode path (requirement 2.4A)

**Goal**: `MEMDIO_USE_RUST=1` actually selects Rust for text<->signal (and FLAC storage uses that signal) in the production path used by `memdio encode`/`decode`, StorageManager, REST and MCP; storage format stays **MC3M v3 / SQLite schema unchanged**; default (`MEMDIO_USE_RUST` unset) stays pure Python.

**Important scope finding (why this is not a one-line import).** Production storage uses `MultiChannelEncoder` (**MC3M**, 4 channels, 48 kHz, 0.02 s slots; `memdio/core/multichannel.py`, called from `memdio/core/storage.py:546-550` in `store()` and `:621-624` in `retrieve()`, with `_signal_to_flac_blob`/`_flac_blob_to_signal` at `storage.py:95-107`). `memdio_rs/_loader.py` currently imports only the legacy **MEM3** single-channel API (`encode`/`decode`, `HEADER_MAGIC=b"MEM3"`, lines 62-76). The native extension also exposes the MC3M pipeline as `encode_to_signal_py`/`decode_from_signal_py` (plus `mc3m_encode_py`/`mc3m_decode_py`, `MultiChannelEncoder`), verified in `.venv`: `encode_to_signal_py("memdio optin probe")` returns a float64 array, length 23040, **byte-identical** to Python `MultiChannelEncoder().encode(...)` for that sample, and `decode_from_signal_py` round-trips. `memdio_rs` (pure-Python fallback package) has **no** MC3M implementation — the Python reference lives in `memdio/core/multichannel.py`.

**Design**:
1. Extend `memdio_rs/_loader.py` with an MC3M selector: try `memdio_rs_native.encode_to_signal_py`/`decode_from_signal_py` when `MEMDIO_USE_RUST` is truthy; run a self-check (`decode_from_signal_py(encode_to_signal_py(sample)) == sample` for ASCII + unicode samples) before trusting it; expose e.g. `encode_signal(text) -> np.ndarray` / `decode_signal(signal) -> str` plus `mc3m_backend()`. Keep the existing MEM3 exports untouched for benchmark/tests. Fallback = call Python `MultiChannelEncoder` (and keep existing warning semantics; warning emitted once per process on first loader use).
2. In `memdio/core/multichannel.py` `MultiChannelEncoder.encode`/`decode`, dispatch to loader `encode_signal`/`decode_signal` (or have `storage.py` pick), with the Python methods kept as the fallback/reference. Do not change the MC3M framing, FLAC writing, header, schema, or the legacy v1/v2 decode branches.
3. Keep `extract`/wrong-id behavior and CRC/DecodeError semantics identical (`decode_from_signal` raises on corrupt frames; map to `DecodeError` like Python).
4. Make the opt-in read once per process (import-time) as now; document that `MEMDIO_USE_RUST=1` + extension installed activates Rust and that no warning is printed when the extension is present.

**Test plan (all must pass before Option A lands)**:
- **T1 (unit loader, subprocess isolated)**: extend `tests/test_rust_loader_optin.py` with MC3M self-check pass/fail, opt-in spellings (`1/true/yes/on` vs `0/foo`/unset), missing native => fallback + exact one-line warning once; self-check failure => silent fallback.
- **T2 (CLI-level subprocess, missing extension)**: `env -i HOME=$TMPD PATH=<venv>/bin MEMDIO_USE_RUST=1 PYTHONPATH=<blocker>` `memdio encode "<text>"` and `memdio decode <id>`: exit 0, round-trip OK, stderr contains exactly one `memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed; using pure Python` line; repeat with `MEMDIO_USE_RUST=0`/unset: no Rust warning, no `memdio_rs` import (assert via a `sitecustomize` import hook or `-c` wrapper).
- **T3 (CLI-level subprocess, extension installed, Rust truly used)**: in the venv with `memdio_rs_native`, run `MEMDIO_USE_RUST=1` `memdio encode`/`decode`; assert stderr has no fallback warning, and in a same-process probe assert `memdio_rs._loader.using_rust() is True` and the MC3M callable is the native one (`__module__` under `memdio_rs_native`). Also compare `MEMDIO_USE_RUST=0` runs (pure Python).
- **T4 (byte parity on golden vectors, `/home/node/tmp/opencode/golden-vectors`)**: for all 214 vectors (or stratified subset first; full corpus before merge): (a) **read parity**: decode all 214 `store/index.db` blobs under Rust and Python, SHA-256 of decoded UTF-8 matches `golden-vectors.json` `decoded_sha256`; (b) **write parity**: re-encode each `content` under Rust and Python (`StorageManager.store(detect=False)`) and compare raw MC3M **signal bytes** and on-disk **`flac_blob` SHA-256** equal between backends (and vs golden `flac_blob_sha256`, noting `verify.py --reencode`; if libFLAC build differs use signal+payload bytes as the hard gate and note FLAC caveat); (c) **format unchanged**: store created by Rust is readable by Python-only run and vice versa; `encoder_version` stays 3, magic `MC3M`, SQLite schema unchanged.
- **T5 (CLI byte-identical output)**: two fresh temp stores, `MEMDIO_USE_RUST=0` vs `MEMDIO_USE_RUST=1`, same `memdio encode` inputs (a small fixed corpus incl. unicode): compare `SELECT flac_blob` bytes and decoded text; assert equal; then cross-decode.
- **T6 (regression)**: existing suites `test_cli.py`, `test_rust_loader_optin.py`, `test_loader_pipeline_parity.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `test_rust_dsp_cross_language.py`; update `parity.yml` so at least one cell invokes the CLI/StorageManager path with `MEMDIO_USE_RUST=1` (today it only imports loader/helper modules).
- **T7 (docs)**: adjust README/CHANGELOG/release-notes wording to match what is truly wired after Option A (if Option A lands).

## 6. Option B — correct docs and warning to say "not wired yet" (requirement 2.4B)

**Goal**: no production behavior change; make every user-facing statement truthful: `memdio_rs._loader` exists and works when imported directly, but `MEMDIO_USE_RUST` currently has **no effect** on `memdio encode/decode` / StorageManager / REST / MCP, and the CLI does not print the fallback warning because it never imports the loader.

Exact files/lines to change (current HEAD `3349bf7`):

1. **`README.md:50-57`** — replace the "Set `MEMDIO_USE_RUST=1` with that wheel installed to activate the Rust codec ... without the wheel memdio prints one warning line ..." paragraph. New text: extension is separate; `memdio_rs._loader` implements a `MEMDIO_USE_RUST` opt-in but it is **not yet wired** into memdio's codec path, so `MEMDIO_USE_RUST=1` currently changes nothing for `memdio encode/decode` (and produces no warning from the CLI); storage uses pure-Python MC3M.
2. **`CHANGELOG.md:21-28`** (v0.3.1 "Rust opt-in: no longer silent..."): qualify that the warning is emitted only when code imports `memdio_rs._loader` directly; add that the runtime does not import it, so `memdio` CLI output is unchanged by `MEMDIO_USE_RUST=1`. Update line 26 quoting the new message if the warning text changes (e.g. append "not yet wired into memdio's codec path").
3. **`CHANGELOG.md:49-50`** ("no longer silent under `MEMDIO_USE_RUST=1`"): reword to "no longer silent in `_loader.py` (not reached by `memdio` CLI; opt-in not wired yet)".
4. **`CHANGELOG.md:57-78`** (v0.3.0 opt-in entry): add a correction note in place (or a "Correction (2026-12-23)" bullet at the end of the section) stating the loader was never imported by application code on any release; lines 63-68 and 75-78 describe only direct loader use.
5. **`docs/releases/v0.3.0/release-notes.md:10-19, 27-31`**: add a correction note that `_loader.py` is not wired into `memdio`'s encode/decode path in 0.3.0/0.3.1; `backend()/using_rust()/fallback_reason()` report loader state only; the clean-venv check imported `memdio_rs._loader` directly, not `memdio` CLI.
6. **`docs/releases/phase0/provenance.md:32`**: append/clarify in one sentence that "Rust backend active" was the bench harness (`_load_backend(use_rust=True)` sets `MEMDIO_USE_RUST=1` around `import memdio_rs._loader`, plus direct `import memdio_rs_native`), not the application opt-in.
7. **`memdio_rs/_loader.py:1-15`** (module docstring, especially lines 3-4 "single import point ... implements the `MEMDIO_USE_RUST=1` opt-in") — state that the loader is not imported by `memdio` application code yet; **lines 98-101** warning text — if reworded, say the opt-in is not yet wired / extension not used; **`tests/test_rust_loader_optin.py:185-186`** exact-line assertion must be updated with it (and `CHANGELOG.md:26`).
   - Simpler alternative to minimize churn: leave the warning string unchanged (tests stay green) and add one sentence in `_loader.py` docstring + docs; the task says "correct the docs and warning", so preferable to update the warning text and the 2-line test assertion + CHANGELOG quote.

**Test plan for Option B**:
- **B1 (docs grep guard)**: a test (or a small script under `tests/` or `scripts/` run in CI) asserting README/CHANGELOG/release-notes contain the "not wired" disclaimer and do not claim activation; e.g. `tests/test_docs_optin_warning.py` checking exact wording strings and that `README.md` no longer contains "activate the Rust codec".
- **B2 (behavior proof test, subprocess)**: keep/strengthen an end-to-end assertion that `MEMDIO_USE_RUST=1` `memdio encode` then `decode` exits 0, round-trips, and prints **no** Rust warning; with the import blocker confirms no `memdio_rs` import. Add a test asserting the loader warning text (new wording) when `memdio_rs._loader` is imported directly with `memdio_rs_native` blocked, and absence without opt-in.
- **B3 (regression)**: `pytest tests/test_rust_loader_optin.py tests/test_loader_pipeline_parity.py tests/test_cli.py`; no code-path change so no parity-matrix change required. Verify `git grep` on `memdio/` still shows no loader import (docstring says so truthfully).

## 7. Recommendation

**Do Option B now** (docs + warning correction) as the immediate, low-risk fix: the current documentation tells users a `MEMDIO_USE_RUST=1` flag activates the Rust codec when no shipped path reads it, and the v0.3.1 warning claim is unreachable from the CLI. **Defer Option A** to its own reviewed change: it cannot be a one-line import because production encode/decode is MC3M v3 (`memdio/core/multichannel.py`) while `_loader.py` only exposes the legacy MEM3 `encode`/`decode`; wiring requires exposing/self-checking the native MC3M `encode_to_signal_py`/`decode_from_signal_py`, fallback adapters, and the full golden-vector byte-parity + CLI subprocess suite (T1–T7 above). If Option A is desired, treat it as a feature change with parity evidence; until then keep the opt-in documented as not wired.

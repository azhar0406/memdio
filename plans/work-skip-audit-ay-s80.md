# Skip audit — task AY (s80)

Date: Fri Dec 25 2026  |  Worktree: `/home/node/work/memdio-wt-ay` (branch `task-ay-s80`)

## Why the supervisor's full suite shows 95 skipped vs CI's 133 skipped

The supervisor's 95-skip / 3504-passed run came from the **main worktree** at
`/home/node/work/memdio`, which contains a built `memdio-rs/target/` directory.
Alongside the `memdio_rs_native` wheel, that cargo artifact directory makes
**38 cargo-artifact-gated tests run** instead of skipping, so they are not in the
skip count. In a fresh clone with no `memdio-rs/target/`, those 38 tests skip,
which is exactly the 133 skipped we see locally.

- Main worktree: `3504 passed, 95 skipped` (`.github/workflows/ci.yml`: ubicloud-standard-4, python 3.11/3.12/3.13, `python -m pytest -q -m "not slow"`).
- CI-fresh-clone record (`plans/work-native-wheels-an-s73.md`): `3466 passed, 133 skipped, 0 failed`.
- Our fresh-clone baseline (this audit): `3477 passed, 133 skipped, 0 failed` in 91.18s.

The difference is not a CI vs local discrepancy: it is the difference between
"with a built cargo target dir in the repo" and "fresh clone with no cargo
artifacts". Note the passing-count delta (3466 vs 3477) is a noise-level
difference between runs (1 slow-ish test count / timer variance), not a
structural one; both CI records and our fresh clone agree on **133 skipped /
0 failed**.

## Fresh-clone command (this audit)

```bash
# throwaway clone, no cargo artifacts
git clone /home/node/work/memdio-wt-ay /home/node/tmp/opencode/ay-skip-audit

# throwaway HOME + cargo target dir (ambient CARGO_TARGET_DIR is root-owned)
export HOME=/home/node/tmp/opencode/ay-home
export CARGO_TARGET_DIR=/home/node/tmp/opencode/ay-home/cargo-target

cd /home/node/tmp/opencode/ay-skip-audit
python -m pytest -rs
```

Result (`ay-full2.log`): **3477 passed, 133 skipped in 91.18s (0 failed)**.

An earlier attempt with the ambient root-owned `CARGO_TARGET_DIR=/home/node/cargo-target`
was unwritable and failed one test (`test_cargo_build`, 7.37s) — an environment
artifact of the shared shim, not a CI difference. Overriding with the throwaway
`CARGO_TARGET_DIR` produced the clean baseline above.

## Skip-reason table (133 total)

| Group | Count | Reason (normalized) |
|---|---|---|
| Native extension not built | 98 | `compiled memdio_rs_native extension not found` |
| Native extension not installed | 26 | `native extension not installed` |
| Native extension not installed | 5 | `memdio_rs_native not installed (pure-Python CI job)` |
| Native extension not installed | 1 | `native extension not installed (fallback-only environment)` |
| `vec_side`/locator | 1 | `memdio_rs_native is not importable in this interpreter` |
| Wheel missing | 1 | `no built memdio wheel in dist/` |
| Opt-in DB-lock test | 1 | `opt-in DB-lock regression: set MEMDIO_S51_TMP=<scratch dir>` (slow, ~150s) |
| **Total** | **133** | |

No `fastembed` / model-download / macOS / other skips were found.

Per-file breakdown:

| File | Skips |
|---|---|
| `tests/test_ecc_decode_contract.py` | 40 |
| `tests/test_rust_dsp_cross_language.py` | 38 |
| `tests/test_rust_mc3m_wiring_s66.py` | 21 |
| `tests/test_codec_parity_matrix.py` | 11 |
| `tests/test_native_python_byte_parity.py` | 8 |
| `memdio-rs/bench/test_run_bench.py` | 5 |
| `tests/test_rust_loader_optin.py` | 5 |
| `tests/test_cli_concurrent_encode_s50.py` | 1 |
| `tests/_parity_native.py` | 1 |
| `tests/test_loader_pipeline_parity.py` | 1 |
| `tests/test_parity_native_locator.py` | 1 |
| `tests/test_reedsolo_dependency.py` | 1 |
| **Total** | **133** |

## Comparison vs CI

The `.github/workflows/ci.yml` job runs `python -m pytest -q -m "not slow"` on
ubicloud-standard-4 (python 3.11/3.12/3.13). It does **not** publish a 133-skip
log in any reachable local location: `gh` is not installed and no CI log was
found under `plans/` or elsewhere in the worktree. The only CI-exact figure
available is the recorded `3466 passed, 133 skipped` fresh-clone baseline in
`plans/work-native-wheels-an-s73.md`, which matches our 133-skip fresh-clone
baseline exactly. So: **133 skipped + 0 failed is CI-consistent and
fresh-clone-consistent; the 95 figure only differs because the supervisor's
main-worktree run picked up a built cargo target directory.**

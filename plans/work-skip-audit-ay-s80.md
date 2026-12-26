# Skip audit — task AY (s80)

Date: Fri Dec 25 2026  |  Worktree: `/home/node/work/memdio-wt-ay` (branch `task-ay-s80`)

## Why the supervisor's full suite shows 95 skipped vs CI's 133 skipped

The supervisor's 95-skip / 3504-passed run came from the **main worktree** at
`/home/node/work/memdio`. The main worktree's repo `.venv` contains the compiled
`memdio_rs_native` extension (`/home/node/work/memdio/.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`,
~8.9 MB, Dec 21 04:46), and the locator in `tests/test_rust_dsp_cross_language.py::_iter_candidates()` discovers it: it globs the repo `.venv/lib/python*/site-packages/memdio_rs_native/... .so`, uv-managed site-packages under
`~/.local/share/uv/python/*/...`, and `memdio-rs/target/wheels/*/...` — **not** the `memdio-rs/target/` cargo build dir, which **does** exist in the main worktree (`debug/`, `release/`, `flycheck0/`, `maturin/`, `tmp/`, etc.). Only `memdio-rs/target/wheels/` does not exist (`ls: cannot access 'memdio-rs/target/wheels': No such file or directory`). Because the extension is found, **38 native-extension-gated tests run instead of skipping**, so they are not in the skip count.

In a fresh clone with no `.venv` extension, those 38 tests skip, which is exactly the 133 skipped we see locally.

- Main worktree: `3504 passed, 95 skipped` (`.github/workflows/ci.yml`: ubicloud-standard-4, python 3.11/3.12/3.13, `python -m pytest -q -m "not slow"`).
- CI-fresh-clone record (`plans/work-native-wheels-an-s73.md`): `3466 passed, 133 skipped, 0 failed`.
- Our fresh-clone baseline (this audit): `3477 passed, 133 skipped, 0 failed` in 91.18s.

The difference is not a CI vs local discrepancy: it is the difference between "extension present in the main worktree's `.venv`" and "fresh clone with no extension". The passing-count delta (3466 → 3477, +11) is real and deterministic — it is the three commits landed after the s73 baseline: `3999d58` (WAL first-run retry, +3 tests in `tests/test_storage_first_run_wal_ap_s74.py`), `141eb6a` (vec_side narrow scan, +7 tests in `tests/test_vec_side_table_at_s77.py`) and `46d2bd8` (release 0.3.3 prep, +1 test in `tests/test_release_version_s79.py`) — 3 + 7 + 1 = 11 new tests. Both CI records and our fresh clone agree on **133 skipped / 0 failed**.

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
| Native extension not built (includes `tests/_parity_native.py`) | 98 | `compiled memdio_rs_native extension not found` |
| Native extension not installed | 26 | `native extension not installed` (`test_rust_mc3m_wiring_s66.py` 21 + `test_rust_loader_optin.py` 4 + `test_parity_native_locator.py` 1) |
| Native extension not installed | 5 | `memdio_rs_native not installed (pure-Python CI job)` |
| Native extension not installed | 1 | `native extension not installed (fallback-only environment)` |
| `tests/test_loader_pipeline_parity.py` | 1 | `memdio_rs_native is not importable in this interpreter` |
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
main-worktree run picked up the pre-installed `.venv` native extension (the
38 unskips, not a cargo target dir).**

## Cleanup and disk

Cleanup completed before this audit was finalized; no `ay-*` artifacts remain.

- Stale `kache-engine` daemon PID 19612 (HOME=`/home/node/tmp/opencode/ay-home`) —
  was the leftover from the earlier failed ambient-`CARGO_TARGET_DIR` run. It is gone (verified dead at this audit). Multiple pre-existing root-owned `kache-engine` daemons remain running and were left untouched — none of them was ours.
- `/home/node/tmp/opencode/ay-home` (throwaway HOME + cargo target) — deleted. No
  `ay-home` or `ay-*` directory remains in `/home/node/tmp/opencode` (the `ay-skip-audit`
  clone was already gone).
- Reviewer temp dirs (`/home/node/tmp/opencode/ayr-*`) — already cleaned by the audit
  and the reviewer.
- Other agents' temp dirs under `/home/node/tmp/opencode` — untouched.

`df -h /home/node` before and after cleanup (the only disposable payload was the
~220 KiB `ay-home`; disk usage is effectively unchanged):

| | before | after |
|---|---|---|
| Filesystem | 49G | 49G |
| Used | 30G | 30G |
| Available | 20G | 20G |
| Use % | 60% | 60% |

Note: the s80 environment's `CARGO_TARGET_DIR` default (`/home/node/cargo-target`)
was root-owned/unwritable, so the fresh-clone baseline was run with the throwaway
`CARGO_TARGET_DIR` under `ay-home` as described above; that throwaway dir is now gone.

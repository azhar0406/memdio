# P5-LOW-TESTS-COUNT-W-S26 — files under tests/ (live count)

**Task:** Count files under `tests/` live and record the count.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report was written.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

`tests/` contains **85 files** on disk (`find tests -type f | wc -l`), of which:

- **43 non-`__pycache__` files** (all tracked by Git; `git status --porcelain --untracked-files=no -- tests` is clean and `git ls-files tests | wc -l` = 43):
  - 38 `test_*.py` test modules
  - `tests/__init__.py`, `tests/_parity_native.py`, `tests/conftest.py` (3 helper/init files)
  - `tests/parity_vectors/codec_vectors.json` (2,272,381 B)
  - `tests/parity_vectors/signals.bin` (829,440 B)
- **42 `tests/__pycache__/*.pyc` files** (Python bytecode cache; git-ignored — `git check-ignore` confirms) — NOT counted as source/test files.

Supporting numbers:

- Directories: `tests/`, `tests/parity_vectors/`, `tests/__pycache__/` (3 dirs, 1 non-cache)
- Total on-disk size: 4.5 M (4.5M `du -ch`; the two parity-vector files are 2.2M + 0.8M)
- `tests/parity_vectors/codec_vectors.json` sha256 `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` (2,272,381 B, mtime 2026-12-16 12:49:58Z)
- `tests/parity_vectors/signals.bin` sha256 `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` (829,440 B, mtime 2026-12-16 12:49:58Z)

Full non-pycache listing (43 files, `find tests -type f -not -path '*/__pycache__/*' | sort`):

```
tests/__init__.py
tests/_parity_native.py
tests/conftest.py
tests/parity_vectors/codec_vectors.json
tests/parity_vectors/signals.bin
tests/test_answer.py                    tests/test_check_relative_links.py
tests/test_api.py                       tests/test_cli.py
tests/test_atto_benchmark.py            tests/test_codec_determinism.py
tests/test_auth.py                      tests/test_codec_parity_matrix.py
tests/test_benchmark_base_dir_cleanup.py   tests/test_dates.py
tests/test_benchmark_empty_responses.py    tests/test_ecc.py
tests/test_benchmark_provenance.py         tests/test_encoder.py
tests/test_bridge.py                        tests/test_exhaustive_search.py
tests/test_ced_tagging_probe.py             tests/test_extract.py
tests/test_facts.py                         tests/test_llm.py
tests/test_loader_pipeline_parity.py       tests/test_mcp_server.py
tests/test_multichannel.py                  tests/test_native_python_byte_parity.py
tests/test_parity_native_locator.py        tests/test_pref_comparison.py
tests/test_preference.py                    tests/test_recall_resilience.py
tests/test_reedsolo_dependency.py           tests/test_rerank.py
tests/test_retrieval_v4.py                  tests/test_run_filter.py
tests/test_rust_dsp_cross_language.py      tests/test_rust_extension.py
tests/test_rust_loader_optin.py             tests/test_rust_loader_selfcheck.py
tests/test_storage.py                       tests/test_validators.py
```

Note: this is a live inventory/count record only — it confers no certification that the tests pass,
no coverage claim, and no statement about any test being current or meaningful.

---

**Report file:** `plans/work-p5-low-tests-count-w-s26.md`

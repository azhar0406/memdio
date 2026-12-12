# Phase 5 Rust/Python parity exit criteria

Run local commands from the repository root unless the command changes directory. A CI criterion requires recorded workflow results, not merely a local pass.

1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**
3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.**
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
14. **Phase 4 schema remains compatible.** Proof: feed the Phase 4 aggregate fixture to the documented aggregate path and verify `accuracy.python.status == "PASS"`, `accuracy.rust.status == "PASS"`, `wrong_fraction_max == 0.0`, `decode_errors_total == 0`, and `known_divergences == []`. The source plan gives only `python memdio-rs/bench/run_repeats.py aggregate ...`, so the concrete fixture/arguments and a reproducible check must be recorded in Phase 5 evidence. **Local-only; uses fixture/artifact, no benchmark host.**
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**

## May be deferred

- **Agent37 determinism evidence** may be deferred to the post-harness ops step; the harness chunk plan explicitly excludes benchmark hosts. If retained as a Phase 5 exit gate, the execution plan’s criterion 14 requires an Agent37 record and matching CI determinism hash, plus pytest exit 0.
- **Mac Mini parity run** is optional only with written authorization (source-plan OQ-6); otherwise record it as an open exit item. It is not required for the CI target matrix, which uses hosted macOS runners.
- **Cross-host hash equality involving Mac Mini** follows that authorization; do not claim remote evidence until the authorized host run and record exist.
- **Decode-side floating-point magnitude equality** and cross-host float-decode equality are explicitly out of scope. Require byte-exact framed/recovered data and roundtrip behavior instead.
- **Signal-level 1 MiB cases** are deferred; 1 MiB remains byte-layer only, while signal-level coverage is capped at 64 KiB in nightly testing.
- **Local green matrix execution before normalization pin H5 lands** is not acceptance; the plan allows the R3 test to remain red before H5, then requires it green for exit.

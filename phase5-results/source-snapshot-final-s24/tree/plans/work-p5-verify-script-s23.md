# P5-VERIFY-SCRIPT — report (session 23, 2026-12-17)

## Change
`scripts/phase5_verify.sh` rewritten to close every blocker in
`plans/review-phase5-verify-scope-session21.md`; only that script was edited.

| Review blocker | Resolution in script |
|---|---|
| 1. criterion 12 missing | Step "12." runs the COMPLETE chain `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check` from memdio-rs when all five tools exist, recording the transcript to `phase5-results/c12-rust-verification-loop.txt` with a `C12-VERDICT: PASS/FAIL` line. Tool-less hosts instead require the named recorded artifact: PASS only if it contains `C12-VERDICT: PASS`, otherwise the step is UNRESOLVED with the reason ("cargo-test-only pass is not criterion-12 proof"). |
| 2. criterion 13 not proven by YAML parse | Step 6 re-labelled "supporting syntax check; not criterion-13 proof"; new step "13." validates the parity.yml matrix STRUCTURE (ubuntu+macOS runners x Python 3.11-3.14 x MEMDIO_USE_RUST 0/1, cell count); criterion 13 is ALWAYS listed as EXTERNAL-PENDING with the required artifact (`phase5-results/c13-parity-ci-run.json`, gh-verified all-jobs-successful run). |
| 3. criterion 14 missing | Step "14." runs a local fixture gate: asserts no `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py` (`add_parser` absence + `--help` scan) with the documented flag set; loads each of the four committed Phase 4 fixtures (mac2/a37 x short/long, 5 round docs each), checks `schema == postfix-parity-v1` and all seven accuracy/re-aggregation checks per workload incl. "no flat accuracy.decode_errors_total" and byte-exact re-aggregation via `run_repeats.aggregate(round_docs)`; writes `phase5-results/c14-phase4-schema-fixture.json`. |
| 4. criterion 16 missing | Manual review stays manual; step "16" requires+references the evidence artifact `phase5-results/c16-divergence-review.md` (must cite decisions.md); absent/unlinked -> visibly UNRESOLVED entry. |
| 5. criterion 8 evidence retention | Red-leg pytest output now goes to `phase5-results/c8-red-leg-scratch-venv.txt` (header, setup, full pytest output, nonzero-exit note) and the successful native 5-file run to `phase5-results/c8-native-green-run.txt` (with exit line) — no more /dev/null; both written per run. |
| 6. overclaiming wording | Header says "Phase 5 local verification subset" with an explicit scope-honesty block; summary now prints `RESULT: PASS (all executed steps green; N exit criteria NOT PROVEN, see list)` + a "NOT PROVEN BY THIS SCRIPT (a script PASS is not Phase 5 exit approval)" list (always criterion 13; criterion 12/16 when their evidence is unresolved). |
| criterion 9 scope | Untouched: step "5." remains the verbatim grep over `tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`; the unused CRIT9_FILES array is kept as-is. |

## Verification
- `bash -n scripts/phase5_verify.sh` — exit 0.
- Full run (no benchmarks, no remote hosts): see RUN block below.
- Criterion-14 gate verified independently: `run_repeats.aggregate`
  reproduces the committed mac2/short accuracy block exactly.

## RUNS (logs in /tmp/opencode/phase5_verify_run{1,2,3}.log)
- Run 1: FAIL at step 1 — pre-existing golden drift, caused by `--check`
  comparing host provenance metadata (macOS/py3.14.6/zlib-1.2.12 goldens vs
  this Linux/py3.11.2/zlib-1.2.13 host); byte payloads identical (see
  plans/work-p5-golden-crosscheck-s23.md). Resolved by the concurrent
  `stable_document()` change to the generator (not this task's file).
- Run 2: steps 1-5 PASS, step 6 FAIL — `.venv` had no PyYAML (latent since
  the original script; step 6 previously never executed). Fixed the
  environment: `uv pip install --python .venv/bin/python pyyaml` ->
  PyYAML 6.0.5. Note: PyYAML is not declared in `pyproject.toml`; recommend
  adding it to the dev group so step 6/13 are reproducible.
- Run 3 (after pyyaml install): steps 1-8 and 10-11 PASS (c8 evidence files
  written; verbatim criterion-9 grep green). Step 12 then ran LIVE (sibling
  task installed machete/deny/clippy) and FAILed with
  `C12-VERDICT: FAIL`: `cargo clippy` hit a transient compiler-daemon
  "Broken pipe" (exit 101, no lint findings), and `cargo deny check` failed
  on `error[custom]: invalid character(s)` — root cause verified: the
  `[licenses]` entry `"MIT/Apache-2.0"` is an invalid SPDX identifier for
  cargo-deny 0.22.3; with that single entry removed,
  `cargo deny check licenses bans sources` exits 0. Both defects and the
  fix are documented in plans/work-p5-rust-warnings-reapply-s23.md and
  plans/work-p5-commit-plan-s23.md. The script behaved exactly as designed
  (recorded transcript + honest FAIL).


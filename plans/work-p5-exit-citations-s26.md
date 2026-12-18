# P5 Exit Criteria Citations (s26)

**Task:** List the exact criteria text and line references from `plans/phase5-exit-criteria.md`,
read-only.

**Mode:** READ-ONLY. The source file was only read (via `cat -n` line ranges and a direct Read). It
was not edited, moved, renamed or deleted; no git mutation; no benchmark. This is the only write.

**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

**Source:** `plans/phase5-exit-criteria.md` — 29 lines, titled *Phase 5 Rust/Python parity exit
criteria*.

---

## Structure

- **Line 1** — Title.
- **Line 3** — Preamble note (run local commands from repo root; a CI criterion requires recorded
  workflow results, not merely a local pass).
- **Lines 5–20** — Criteria **1 through 16** (one per line).
- **Line 22** — Section header `## May be deferred`.
- **Lines 24–29** — Six deferred items (bullets).

## Criteria 1–16 (exact text, line-referenced)

**Line 5 — Criterion 1.** **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**

**Line 6 — Criterion 2.** **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**

**Line 7 — Criterion 3.** **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**

**Line 8 — Criterion 4.** **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**

**Line 9 — Criterion 5.** **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**

**Line 10 — Criterion 6.** **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**

**Line 11 — Criterion 7.** **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**

**Line 12 — Criterion 8.** **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**

**Line 13 — Criterion 9.** **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.

**Line 14 — Criterion 10.** **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**

**Line 15 — Criterion 11.** **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**

**Line 16 — Criterion 12.** **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**

**Line 17 — Criterion 13.** **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**

**Line 18 — Criterion 14.** **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**

**Line 19 — Criterion 15.** **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no "approximate parity" wording. **Local-only.**

**Line 20 — Criterion 16.** **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**

## "May be deferred" (line 22) — deferred items (exact text)

**Line 24** — **Agent37 determinism evidence** may be deferred to the post-harness ops step; the harness chunk plan explicitly excludes benchmark hosts. If retained as a Phase 5 exit gate, the execution plan's criterion 14 requires an Agent37 record and matching CI determinism hash, plus pytest exit 0.

**Line 25** — **Mac Mini parity run** is optional only with written authorization (source-plan OQ-6); otherwise record it as an open exit item. It is not required for the CI target matrix, which uses hosted macOS runners.

**Line 26** — **Cross-host hash equality involving Mac Mini** follows that authorization; do not claim remote evidence until the authorized host run and record exist.

**Line 27** — **Decode-side floating-point magnitude equality** and cross-host float-decode equality are explicitly out of scope. Require byte-exact framed/recovered data and roundtrip behavior instead.

**Line 28** — **Signal-level 1 MiB cases** are deferred; 1 MiB remains byte-layer only, while signal-level coverage is capped at 64 KiB in nightly testing.

**Line 29** — **Local green matrix execution before normalization pin H5 lands** is not acceptance; the plan allows the R3 test to remain red before H5, then requires it green for exit.

---

## Summary

- **16 numbered exit criteria** (lines 5–20), of which criteria 1–12 and 15–16 are **Local-only** and
  criterion 13 is CI-runner-based (criterion 14 is local but fixture/artifact-based).
- **1 section header** "## May be deferred" (line 22) with **6 deferred items** (lines 24–29).
- All text reproduced verbatim with line references; no content altered.

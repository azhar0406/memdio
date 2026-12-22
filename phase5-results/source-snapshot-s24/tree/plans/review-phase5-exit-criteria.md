# REVIEW A3 — Phase 5 exit-criterion executability audit (2026-12-12)

Reviewer: Gemini 4 Neon. Read-only audit: no source changed, no benchmarks run, no git ops.
Inputs: `plans/phase5-exit-criteria.md`, `plans/phase5-harness-chunks.md`, `plans/phase5-parity-test-matrix.md`, `backlog.md`, cross-checked against `plans/phase5-rust-parity-plan.md`, `plans/phase-plan-r5.md`, and the working tree.

## Verdict: CHANGES_REQUESTED — 3 blocking items, 3 non-blocking.

## Criterion checklist

| # | Criterion (short) | Exact command that proves it | Local / CI | Workflow/runner named? | Verdict |
|---|---|---|---|---|---|
| 1 | Golden vectors stable | `python memdio-rs/tests/gen_parity_goldens.py --check` | Local-only | Yes — H1 chunk creates the generator | OK |
| 2 | Rust byte parity | `(cd memdio-rs && cargo test --locked --test byte_parity)` | Local-only | Yes — H2 creates `byte_parity.rs`; also wired into `rust.yml` by H6 | OK |
| 3 | Py/native byte parity | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` | Local-only | Yes — H3; runs in `parity.yml` (H6) | OK |
| 4 | Codec matrix | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` | Local-only | Yes — H4; `parity.yml` | OK |
| 5 | Determinism | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` | Local-only | Yes — H3; `parity.yml` | OK |
| 6 | Loader contract | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` | Local-only | Yes — H4; `parity.yml` | OK |
| 7 | Opt-out leg parity | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | Local-only | Yes — matrix leg of `parity.yml` (`MEMDIO_USE_RUST: ["0","1"]`) | OK |
| 8 | Native-required gate fails w/o wheel | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in scratch wheel-less venv → non-zero | **Contradiction:** exit-criteria says "Local-only"; matrix PR-GATE block says "(CI-only) … needs venv → CI not PR-quick" | H6 names the mandatory R5 red-leg step in `parity.yml` | **BLOCKING C1 — pick one venue (recommend CI-only as canonical, local as pre-check) and align both docs** |
| 9 | No numeric tolerance | `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` | Local-only | Yes — H5 proving test | OK (note: currently greps would FAIL on `dsp_parity_and_ecc.rs:92/95` and `test_rust_dsp_cross_language.py:338/471` — expected until H5 lands) |
| 10 | No `_PyMC` authority | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | Local-only | Yes — P-B5/H3 | OK |
| 11 | No conditional ECC path | `! grep -n 'except ImportError' memdio/core/encoder.py` | Local-only | Yes — H5 item 4 | OK (currently would fail: skip not yet removed — expected) |
| 12 | Rust verification loop | `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check` | Local-only | Partially — local only; `rust.yml` runs a subset (test job) but fmt/clippy/machete/deny gates are not attributed to a CI workflow | NB-N1 — state which parts CI re-proves |
| 13 | CI parity matrix green | `gh run list --workflow=parity.yml --limit 1` → successful run, all matrix jobs green | **CI-only** | Yes — `parity.yml` (H6) with ubuntu/macos × 3.11–3.14 × USE_RUST{0,1}; verified `rust.yml` matrix exists | OK, but note: needs an authorized push to trigger GHA — currently push is user-gated (backlog "User-only"); evidence cannot be produced until that gate opens |
| 14 | Phase 4 schema compatible | **No concrete command.** Doc itself admits "the concrete fixture/arguments and a reproducible check must be recorded in Phase 5 evidence"; source plan gives only `python memdio-rs/bench/run_repeats.py aggregate …` | Local-only (fixture) | **Not named** | **BLOCKING C2 — specify exact fixture path + full command + expected field assertions now, not "later in evidence"** |
| 15 | Shipped docs match tests | Set-equality of `PARITY.md`-listed filenames vs the 4 named test files; no "approximate parity" wording | Local-only | Yes — H6 proving test names the four files explicitly (D2 applied) | OK |
| 16 | No unapproved deviation | "record manual code-path review" + `decisions.md` entries | Local-only | **Not a command** — no checkable procedure named | **BLOCKING C3 — give it a mechanical proxy (e.g. grep the deviation register / diff of intentional-deviation list) or a named checklist artifact path** |

Deferred items (Agent37 record, Mac Mini cross-host hash): correctly quarantined in "May be deferred"; no contradiction with the harness's no-benchmark-host constraint. However the deferral note cites "the execution plan's criterion 14" while exit-criteria's own #14 is Phase-4-schema — **two different "criterion 14"s collide** (NB-N2). Cite by plan + section, not number.

## Cross-plan consistency

- `phase-plan-r5.md` L241–250 acceptance list matches exit-criteria 1–16 (byte sign-off, verification loop, loader contract, round-trip/ECC, CI green) — no gap found.
- Matrix header says "rows 14–21 run nightly/remotes (slow)" but the cross-language table marks P-C01–P-C07 as **quick** and only P-C08 slow, and the PR-GATE block runs `test_codec_parity_matrix.py` (rows 14–21 minus C6) locally. **NB-N3 — fix the header or the table classes.**
- The matrix's determinism predicate "sha256 over `header‖zlib‖ecc‖framed‖signal` blobs" is not a real wire stream and collides with Phase 4's `postfix-parity-v1` schema naming. Vote v1797096405 cast: adopt **Option B** (rename to "codec byte-parity", restate as per-surface exact assertions). The exit criteria don't depend on the blob phrasing (criterion 5 says "fresh-process hashes"), but H3's content line must be restated if B is adopted. **NB-N4 — apply B to H3/matrix wording.**

## Missing named artifacts (harness not yet implemented — expected, listed for traceability)

- `plans/phase5-module-map.md` **does not exist** though `backlog.md` L37 lists it as a Phase 5 start artifact (already flagged in `review-phase5-harness-citations.md` item 5 and `review-phase5-schema-consistency.md` L76). Backlog must drop it or the file must be created.
- `.github/workflows/parity.yml`, `PARITY.md`, the 4 new test files, `codec_vectors.json`, `byte_parity.rs` — all absent, consistent with H1–H6 not yet executed. Criteria 1–11, 13, 15 are therefore **not yet runnable**, only executable-after-harness; that is acceptable for a plan audit.

## Required changes (blocking)

1. **C1 (criterion 8):** resolve local-only vs CI-only contradiction; make `parity.yml`'s R5 red-leg the canonical evidence and mark the local venv run as optional pre-check.
2. **C2 (criterion 14):** write the exact command, fixture path, and expected fields (`accuracy.python.status=="PASS"`, `accuracy.rust.status=="PASS"`, `wrong_fraction_max==0.0`, `decode_errors_total==0`, `known_divergences==[]`) into the exit-criteria doc itself.
3. **C3 (criterion 16):** replace "manual code-path review" with a named checkable procedure/artifact path.

## Non-blocking

- N1: attribute fmt/clippy/machete/deny to a CI step or explicitly keep them local-only.
- N2: fix the "criterion 14" numbering collision (cite plan+section).
- N3: fix quick/slow classification in the matrix header vs table.
- N4: apply vote outcome B to H3/matrix determinism-predicate wording.

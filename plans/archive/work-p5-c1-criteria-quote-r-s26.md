# WORK — Verbatim quote of exit-criteria lines 5–20 with line numbers (s26-R)

**Task:** quote `plans/phase5-exit-criteria.md` lines 5–20 verbatim and record their line numbers.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/log`, `grep`, and in-memory Python. No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T15:40:13Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Source identity (live)

| Property | Live |
|---|---|
| File | `plans/phase5-exit-criteria.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Total lines / size | 29 lines / 6,116 B |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Commit / mtime | `c1ec536` / 2026-12-16T12:49:57Z |

The identity matches the s26 memory note for this file (29 lines / 6,116 B / SHA-256 `3f72eb3b…`,
tracked clean at `c1ec536`). Lines 5–20 are exactly criteria **1 through 16**, one criterion per line
(c1 = L5, c2 = L6, …, c16 = L20).

## Lines 5–20 — verbatim (line number + `|` prefix added only for display)

```
 5|1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
 6|2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**
 7|3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**
 8|4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
 9|5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
10|6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
11|7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
12|8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
13|9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
14|10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
15|11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
16|12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
17|13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
18|14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
19|15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
20|16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

## Line-number map

| Line | Criterion | Line | Criterion |
|---:|---|---:|---|
| 5 | 1 — Golden vectors stable | 13 | 9 — No numeric tolerance |
| 6 | 2 — Rust byte parity | 14 | 10 — No `_PyMC` framing authority |
| 7 | 3 — Python/native parity + ECC guards | 15 | 11 — No conditional ECC wire-format path |
| 8 | 4 — Codec matrix + signal normalization | 16 | 12 — Rust verification loop |
| 9 | 5 — Determinism | 17 | 13 — CI parity matrix green |
| 10 | 6 — Loader contract | 18 | 14 — Phase 4 schema compatibility |
| 11 | 7 — Opt-out/fallback leg | 19 | 15 — Shipped parity documentation |
| 12 | 8 — Native-required gate fails when absent | 20 | 16 — No divergent/unapproved exception |

## Consistency with existing citations

The line-number mapping agrees with the many reports that cite this file: C1 at `:5`
(`review-work-p5-c1-check-mode-s26.md:9`, `work-p5-c1-review-status-s26.md:30`), C7 at `:11`
(`review-work-p5-c7-status-fix2-s25.md:17`), C9 at `:13`
(`review-work-p5-c9-evidence-size-s26.md:20`), C12 at `:16`, C13 at `:17`
(`phase5-ci-workflow-audit.md:7`), and C14 at `:18`
(`review-p5-c14-repro-recheck-s24.md:13`). The verbatim C1 text quoted above also matches the exact
quote recorded in `review-work-p5-c1-check-mode-s26.md:9`. No conflicting citation found.

## Verdict

Lines 5–20 of `plans/phase5-exit-criteria.md` are quoted verbatim above with line numbers; they hold
criteria 1–16 one per line. Source file is 29 lines / 6,116 B / SHA-256 `3f72eb3b…`, tracked-clean at
`c1ec536`. This was a read-only quote and identity check — no test, build or benchmark run and no
file modified.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-criteria-quote-r-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.

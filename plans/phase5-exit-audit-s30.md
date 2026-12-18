# Phase 5 exit audit — s30 (post-refreeze; all cells complete)

**Audit snapshot:** branch `phase5-parity`, working tree at `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(e1b9066) **plus two uncommitted source files** — `memdio_rs/__init__.py` (worktree sha256
`79db5302…6ee4`, HEAD blob `3ba5d3b0…0fdd`) and `memdio-rs/README.md` (`2f99c7ad…84c8`).
Tracked-modified docs: PARITY.md, decisions.md, status.md, memdio-issues.md,
plans/phase5-exception-ledger.md. Capture: 15:05:45Z, host `a7yr9xquq7`
(Debian 12, Linux 7.0.0-38-generic). **Tooling:** `.venv/bin/python` 3.11.2, pytest 9.2.0,
GNU grep 3.8; no `gh` CLI on PATH. **Rust toolchain:** the root default is rustc/cargo
1.100.1, but `memdio-rs/rust-toolchain.toml:17-20` pins **1.85.0** (`channel = "1.85.0"`,
minimal + rustfmt/cargo/clippy) and `(cd memdio-rs && rustc --version)` / `cargo --version`
return **1.85.0 (4d91de4e4 / d73d2caf9)** — matching `phase5-results/c12-rust-verification-loop.txt:40-41`.
The live cargo commands reported below (C2 `cargo test`, C12a `cargo fmt --check`) ran inside
`memdio-rs` and therefore used the **pinned 1.85.0 toolchain, not the root 1.100.1**.

**Verdict definitions (as phase4):** **PASS/MET** = demonstrated by present, internally
consistent evidence + an APPROVED approval-of-record review + a command run live during this
audit with the stated exit. **BLOCKED** = required artifact/action does not exist and closing
it is reserved to the user.

## Criterion table (all 16 rows)

| # | Criterion (`plans/phase5-exit-criteria.md:5-20`) | Verdict | Evidence (path; sha256) | Approval-of-record | Live check → exit (run 2026-12-18) |
|---|---|---|---|---|---|
| 1 | Golden vectors stable | **PASS** | `phase5-results/c1-goldens-check-refreeze-s27.txt`; `b172ce12280fa86a860b26422975b05cc90695217ea8bd991201150f44d38960` | `plans/review-work-p5-refreeze-c1-c9-c10-c11-c15-s27.md:3-4` APPROVED | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` → `--check OK: no drift`, exit 0 |
| 2 | Rust byte parity | **PASS** | `phase5-results/c2-byte-parity-final-s24.txt`; `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | `plans/review-p5-c2-byte-parity-frozen-s30.md:3` APPROVED | `(cd memdio-rs && cargo test --locked --test byte_parity)` → `72 passed; 0 failed`, exit 0 |
| 3 | Python/native parity + authority/ECC guards | **PASS** | `phase5-results/c3-native-python-byte-parity-refreeze-s27.txt`; `1d8044bd208f4860971b029a13ad5c3dba2b00db2558f4fde8078d63e8854e82` | `plans/review-work-p5-refreeze-c3-c4-s27.md:3` APPROVED | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` → `11 passed`, exit 0 |
| 4 | Codec matrix (exact signal norm, MC3M framing) | **PASS** | `…USE_RUST0-refreeze-s27.txt` `18c235e7b2744cf5b9ac350291b836a510eb550a172484dff6435ac6ee81499a`; `…USE_RUST1-…` `1b6ef69b1215f29eb36b5d32b592b6bc05f8bb558d32b26d7ac89f4b7dc9581e` | `plans/review-work-p5-refreeze-c3-c4-s27.md:3` APPROVED | matrix pytest RUST=0 and =1 → `12 passed` each, exit 0 |
| 5 | Determinism | **PASS** | `…USE_RUST0-…` `b59dcfe517d39ba7c425f4990490b0495e420412a74e66aee323170870d77ca3`; RUST=1 `189b71e3c51f7f9a5d34eaaa01012289545047377d959462fde964f0f005bdd3` | `plans/review-work-p5-refreeze-c5-c6-c7-s27.md:3` APPROVED | determinism pytest both legs → `4 passed` each, exit 0 |
| 6 | Loader contract | **PASS** | `…USE_RUST0-…` `661978ecc41c5fa3fd0c7a3f0f81ac9c4b65f365eddcdb0ddf1f13085147118a`; RUST=1 `ede8e14d8744bb7747fa9703a3aa09ee26c67a7c5ed56430ebd1886f67c88d67` | `plans/review-work-p5-refreeze-c5-c6-c7-s27.md:3` APPROVED | loader-parity pytest both legs → `12 passed` each, exit 0 |
| 7 | Opt-out/fallback leg parity | **PASS** | `c7-optout-leg-local-debian-py3.11-refreeze-s27.txt`; `fbf226180122fa084d30e7350945b9995f7f9790beb7913d98b1117f7ded1718` | `plans/review-work-p5-refreeze-c5-c6-c7-s27.md:3` APPROVED | `MEMDIO_USE_RUST=0` matrix+determinism → `16 passed`, exit 0 |
| 8 | Native-required gate fails w/o extension | **PASS** | red `c8-red-leg-scratch-venv-refreeze-s27.txt` `0a9bd5e8730f968a2191fc199ef82d94270de6e6d302dd3109b693b1cdc70d5f`; green `c8-native-green-run-refreeze-s27.txt` `66c6ec41317cadfb24f1e11e69c2840f433c90ffe6d1c4ae769645662e7ae869` | `plans/review-work-p5-c8-red-leg-refreeze-s27.md:3` APPROVED (file name is `review-work-p5-c8-…`, not `review-work-p5-refreeze-c8-…`) | scratch-venv red re-run → `3 passed, 8 errors (NativeExtensionRequired)`, **rc=1 nonzero as required**; green control → `11 passed`, exit 0 |
| 9 | No numeric tolerance in parity tests | **PASS** | `c9-no-tolerance-grep-refreeze-s27.txt`; `61a57a572cf61ffe38ec236b3e5a596febb033c62922438f5fec7b892a9b7af4` | `plans/review-work-p5-refreeze-c1-c9-c10-c11-c15-s27.md:3-4` APPROVED | `! grep -rnE 'pytest\.approx|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` → empty, exit 0 |
| 10 | No `_PyMC` framing authority | **PASS** | `c10-no-pymc-grep-refreeze-s27.txt`; `2cce23872b558ad3a7593b6d817da81e26ec6ba2431627714e2f3788b98540a0` | `plans/review-work-p5-refreeze-c1-c9-c10-c11-c15-s27.md:3-4` APPROVED | `! grep -rn '_PyMC' … \| grep -v DSP` → empty after DSP filter, exit 0 (only DSP-scoped PARITY.md mentions remain) |
| 11 | No conditional ECC path | **PASS** | `c11-no-conditional-ecc-grep-refreeze-s27.txt` `bc8278b38bb1b88f02f466d1db7b5ec412a0936cffee94d1c1bcbf71f0ce6b51`; s24 marker `c11-no-conditional-ecc-grep.txt` `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | `plans/review-work-p5-refreeze-c1-c9-c10-c11-c15-s27.md:3-4` APPROVED; CR round closed in `plans/work-p5-c11-conditional-s26.md` (§5 reconciliation; overclaims removed) | `! grep -n 'except ImportError' memdio/core/encoder.py` → empty, exit 0 |
| 12 | Rust verification loop | **PASS** | `c12-rust-verification-loop.txt`; `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (raw logs `c12-raw-final-s24-fix2/`) | `plans/review-p5-c12-frozen-s30.md:3` APPROVED; CR round closed (`:37` L101→L103 fix + response note in `plans/work-p5-c12-l91-107-bo-s26.md`) | `cargo fmt --check` → exit 0 this audit; artifact records full loop `C12-VERDICT=PASS` (fmt/clippy/test/machete/deny/maturin/pytest), grep count 1 |
| 13 | CI parity matrix green | **BLOCKED (user-only)** | none on disk (`c13-parity-ci-run.json` absent; `ls phase5-results \| rg c13` → exit 1) | n/a — no CI run can exist before commit+push | `gh run list --workflow=parity.yml --limit 1` → exit 127 (`gh` absent here); matrix defined `.github/workflows/parity.yml:29-37` (ubuntu+macos × py3.11-3.14 × `rust: ["0","1"]` — the Rust axis is line 37) |
| 14 | Phase 4 schema compatible | **PASS** | `c14-phase4-schema-fixture.json`; `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | `plans/review-p5-c14-repro-recheck-fix-s24.md:3` APPROVED (census CR `review-work-p5-c14-fixture-census-s25.md` referenced) | `run_repeats.py --help` exit 0; `! grep -nE "add_parser\|'aggregate'" run_repeats.py` exit 0 (pure function, no subcommand); fixture parses, `overall: PASS` |
| 15 | Parity docs match test suite | **PASS** | `c15-parity-doc-set-equality-refreeze-s27.txt`; `d70bd4df5a1a454895f47ef55c31520cbb33a5e33768ca38a67256c547ca3d88` | `plans/review-work-p5-refreeze-c1-c9-c10-c11-c15-s27.md:3-4` APPROVED | set-equality script re-run → `SET EQUALITY: PASS` (7 files incl. `tests/test_ecc_decode_contract.py`), exit 0 |
| 16 | No divergent shipped path / unapproved exception | **APPROVED/MET** | primary `c16-divergence-review.md` `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; pinned companion `c16-divergence-review-completion-s24.md` `089670d8bf606f18793534d3e00914846d2a0023aa2483ba44b94606bcdc8acd`; sign-off `plans/work-p5-c16-final-signoff-fix-s30.md` `d586ed3a6748ae00e767b50262b7af12e2fb370430f6a5c29211178f9b94e34a` | `plans/review-phase5-c16-final-signoff-s30.md:3` **APPROVED** (re-review, all 3 required changes resolved); fix round `plans/review-work-p5-c16-final-signoff-fix-s30.md:3` **APPROVED**; §F superseded by the sign-off artifact, judged over the working tree at e1b9066 + the two uncommitted files | `rg -c "criterion 16.*MET" …/work-p5-c16-final-signoff-fix-s30.md` → 6, exit 0; `! rg -qi pending plans/phase5-exception-ledger.md` exit 0; companion sha re-check unchanged |

## C13 — exact user decisions required (user-only gate, `plans/work-p5-remaining-gate-s30.md:36`)

1. **Authorize the commit** of the uncommitted C16 fix set (`memdio_rs/__init__.py`,
   `memdio-rs/README.md`, plus related docs) onto `phase5-parity` (commit/push gated by D-003).
2. **Authorize the push** to `origin/phase5-parity`.
3. **Authorize the parity CI run** on `phase5-parity` (matrix: Ubuntu+macOS × Python 3.11–3.14 ×
   `MEMDIO_USE_RUST=0,1`, `.github/workflows/parity.yml`).
4. **Record the result** as `phase5-results/c13-parity-ci-run.json` from a green matrix
   (`gh run list --workflow=parity.yml --limit 1` → all matrix jobs successful, no target dropped).
   (Separate, optional: Mac Mini run per OQ-6 authorization — not required for C13.)

## Overall Phase 5 verdict

**15 of 16 criteria PASS/MET** on live re-verified evidence at `e1b9066` + the two uncommitted
fix files, each with an APPROVED approval-of-record review (s24 originals superseded by the
s27/s30 refreeze artifacts; all six s26 citation-CR items are closed — c2/c8/c10/c14 fixed in
tree 14:38–14:41Z, c11/c12 fixed this session). **C16 is APPROVED/MET**
(`review-phase5-c16-final-signoff-s30.md:3`). **C13 is BLOCKED user-only** (commit+push+authorized
CI run; decisions 1–4 above). **Phase 5 exit is certifiable the moment the C13 evidence lands;
no other criterion blocks the release.** Durability note: the C16 MET disposition is pinned to
worktree hashes above until the commit exists — C13's decision 1 also carries it.

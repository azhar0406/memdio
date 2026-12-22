# Phase 5 remaining-gate scan (read-only, s30)

**Task:** exit-readiness scan — read the exit-criteria file, the s27 matrix + refreeze plan, and
check `phase5-results/` live. **Mode:** READ-ONLY. This is the only file written; no evidence/source/
index/decision edit, no test/build/snapshot/network/git mutation. All checks are read-only (`ls`,
`rg`, `git status`, `stat`, `git diff`) at HEAD `e1b9066`, branch `phase5-parity`, 2026-12-18.

**Headline:** C16 = **APPROVED/Certified MET** (`plans/review-phase5-c16-final-signoff-s30.md`);
C13 = **user-only blocked** (CI-only + uncommitted fix). 11 criteria hold s24 evidence that is
**stale** (pre-fix; `memdio_rs/__init__.py` changed Dec 18 uncommitted) and need refreeze
re-execution. C2/C12/C14 are frozen-and-valid.

| C | Live state (evidence / approval) | Verify command |
|---|---|---|
| 1 | Evidence `c1-goldens-check-final-s24.txt` present (PASS) but **stale**: generated Dec 17, before the uncommitted `memdio_rs/__init__.py` fix (08:23:52Z) its golden test imports | `python memdio-rs/tests/gen_parity_goldens.py --check` |
| 2 | **Frozen/valid**: `c2-byte-parity-final-s24.txt` present; Rust `byte_parity.rs` unchanged (`git status` clean) | `(cd memdio-rs && cargo test --locked --test byte_parity)` |
| 3 | **Stale**: `c3-*-final-s24.txt` present but pre-fix; test treats `memdio_rs` as fallback authority (now modified) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` |
| 4 | **Stale**: both legs present, pre-fix (`test_codec_parity_matrix.py:36` imports `memdio_rs`) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` |
| 5 | **Stale**: `c5-...-s24.txt` present, one leg only; fallback+native determinism pre-fix | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` |
| 6 | **Stale**: `c6-...-s24.txt` present, pre-fix (loader imports `memdio_rs`) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` |
| 7 | **Stale**: `c7-...-s24.txt` present, pre-fix (`USE_RUST=0` fallback now modified) | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 8 | **Stale**: green+red pair present, pre-fix; must re-pair with new C3 | build scratch venv w/o wheel + `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`; expect nonzero in scratch, green with wheel |
| 9 | **Reproducible-as-is**: tests unchanged, grep clean; re-pin per refreeze (low risk) | `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| 10 | **Reproducible-as-is**: clean even after PARITY.md edit; re-pin per refreeze | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` |
| 11 | **Valid**: `encoder.py` unchanged, grep clean | `! grep -n 'except ImportError' memdio/core/encoder.py` |
| 12 | **Frozen/valid**: `c12-rust-verification-loop.txt` present; Rust inputs/pins unchanged | `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` |
| 13 | **BLOCKED (user-only)**: no `c13-parity-ci-run.json` on disk; CI-only + fix uncommitted (commit/push gated D-003) | `gh run list --workflow=parity.yml --limit 1` (CI runners) |
| 14 | **Frozen/valid**: `c14-phase4-schema-fixture.json` present; Phase 4 fixtures unchanged | `rg 'aggregate' memdio-rs/bench/run_repeats.py` (none) + assert the four fixtures' 7 checks |
| 15 | **Stale**: `c15-...-set-equality.txt` present but PARITY.md modified (+1 line adding `tests/test_ecc_decode_contract.py`, lists 7 vs evidence's 6) | `diff <(grep -oE 'tests/test_[a-z0-9_]+\.py' PARITY.md | sort -u) <(ls tests/test_*parity*.py | xargs -n1 basename | sort -u)` |
| 16 | **APPROVED/Certified MET**: `review-phase5-c16-final-signoff-s30.md` (all 3 required changes resolved); companion pinned, ledger reconciled (no `PENDING`), D3/D5 settled in `decisions.md:223-244` (residual: fixes uncommitted → durability needs commit) | `rg 'PENDING' plans/phase5-exception-ledger.md; echo exit=$?` (expect 1) |

## Remaining work (concrete)
1. **Commit the uncommitted fix** (`memdio_rs/__init__.py`, `memdio-rs/README.md`; `decisions.md`, `phase5-exception-ledger.md` already reconciled) — **user-gated** — so C16-MET is durable and C1–C8/C15 evidence runs against a committed tree.
2. **Refreeze re-execution (11 criteria):** regenerate C1, C3–C8, C15 as new `-refreeze-s30` artifacts (`work-p5-refreeze-plan-s27.md` §2). C9/C10/C11 only re-pin (inputs unchanged). C2/C12/C14 stay frozen on input-equality proof.
3. **C15:** reconcile `PARITY.md` file-set (drop/re-add `test_ecc_decode_contract.py`), then regenerate the set-equality proof.
4. **C13:** user commits + pushes the fix, then authorizes a CI run on `phase5-parity`; capture `c13-parity-ci-run.json` from the green matrix.
5. **C16:** no action to close (already MET); optionally commit `__init__.py`+`README.md` to lock the MET disposition.

**Not done:** no test/build/snapshot/benchmark/network/git-write; evidence/plan/source untouched except this file.

# Review — P5 tool-versions audit (s24)

**Verdict: CHANGES_REQUESTED.** The pyproject/uv.lock and matrix portions are accurate and were
confirmed live, but the audit's central toolchain story is stale (misses the 1.79.0 → 1.85.0 MSRV
bump recorded in vote v1797491336), the parity.yml "blank line breaks YAML" finding is false, and
three of the five "missing pins" are mis-attributed to the wrong lockfile.

## Verified correct (live re-checks)

- pyproject.toml: `requires-python >=3.11`, memdio 0.2.0, and every lower bound quoted
  (typer/numpy/scipy/soundfile/fastapi/pydantic/reedsolo/mcp/uvicorn, fastembed/sqliteai-vector
  extras) match the file.
- uv.lock: all quoted versions confirmed — memdio 0.2.0 (editable), numpy 2.4.6 (<3.12) / 2.5.5
  (≥3.12), scipy 1.17.1/1.18.1 with the same markers, fastapi 0.168.1, mcp 1.30.0, pydantic
  2.14.4, reedsolo 1.7.0, soundfile 0.14.0, typer 0.29.3, starlette 1.10.0.
- uv.lock genuinely has no `pyo3`, `flate2`, or `maturin` entries (grep = 0) — the observation is
  right even though the attribution is wrong (see below).
- parity.yml matrix: 2 OS × Python 3.11–3.14 × rust 0/1 = 16 cells confirmed, with the
  interpreter-guard step; ci.yml (ubuntu, 3.11–3.13) and rust.yml job split described accurately.

## Required changes

1. **Fix the stale toolchain story (§3, §4, §6).** The audit says rust.yml uses `stable (1.79.0)`
   and "pyo3 0.29 aligns with toolchain 1.79.0". Live state: `memdio-rs/rust-toolchain.toml`
   pins `channel = "1.85.0"` (explicit approved MSRV exception, vote v1797491336 = Decision A,
   `decisions.md:190+`), and all three workflows pin `toolchain: "1.85.0"` (rust.yml:42,103;
   parity.yml:50). pyo3 0.29 declares `rust-version = 1.83`, so it does **not** align with 1.79 —
   that is precisely why the bump happened. The c12 evidence (`phase5-results/c12-rust-verification-loop.txt`)
   records rustc/cargo 1.100.1 with the note "rust-toolchain.toml bumped from 1.79.0". The audit
   must reconcile these three sources instead of asserting the pre-bump state; note also that
   1.85.0 (pin) vs 1.100.1 (c12 execution) is itself an unresolved consistency question the audit
   should surface, not hide.
2. **Withdraw or fix finding §6.1 (parity.yml blank line).** The claim "blank line … breaks YAML
   parsing, and inflates step count" is false: `parity.yml` parses cleanly (`.venv/bin/python -c
   "import yaml; yaml.safe_load(...)"` → OK), and the diff around the interpreter-guard step shows
   a blank line *removed* plus real content changes (shell: bash, set -euo pipefail), not a stray
   empty step. Either drop the finding or restate it against the actual diff.
3. **Re-attribute the "missing pins" (§2, §3, §6.2).** `uv.lock` is the **pypi** lock; `flate2`,
   `pyo3`, `pyo3-build-config` and `maturin` are Rust/build-side and belong to
   `memdio-rs/Cargo.lock` / workflow pins, where they are present and consistent: Cargo.lock has
   `pyo3 0.29.3` and `flate2 1.1.11` (matching Cargo.toml's `1.1.11` + zlib feature); maturin is
   installed via pip in the workflows rather than lock-pinned (consistent, not a gap). Rewrite the
   three ⚠️ rows as "expected absent from uv.lock; verified in Cargo.lock/workflows" so the summary
   stops counting them as unresolved gaps.

## Notes (non-blocking)

- The pip/setuptools/wheel ⚠️ row and the "python (pypi) entry" row are speculative; the resolution-markers
  observation is fine but should say "not applicable" rather than "assumed resolved".
- The audit predates (06:58Z) nothing relevant — rust-toolchain.toml was last modified 07:15Z,
  i.e. possibly after the audit was written; regardless, the audit's own text never mentions 1.85.0
  or the vote, so required change 1 stands on the file contents as submitted.

*Read-only review; no Git mutations; no benchmarks.*

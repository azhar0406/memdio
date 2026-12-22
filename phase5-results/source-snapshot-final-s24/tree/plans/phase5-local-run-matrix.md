# Phase 5 — local run matrix (copy-paste proof commands per chunk)

**Status:** QA planning document, written 2026-12-12. No source files were changed to produce it.
**Scope:** the exact local command sequence that proves each Phase 5 chunk
(H1a, H1b, H2, H3a, H3b, H4a, H4b, H5a, H5b, H6a, H6b, H7), with expected pass criteria.
**Authority:** `plans/phase5-harness-chunks.md` (H1–H6 contracts),
`plans/phase5-rust-parity-plan.md` (§3.1 local commands, §3.2 R5 red leg, §3.5 rules),
`decisions.md` ruling **B** (v1797096405: parity = **per-surface exact assertions** —
header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array; never a
concatenated 5-segment blob), and vote v1797096661 option **C** (authorize H7 now;
R3 native signal bit-parity deferred to Phase 6 as a recorded user-approved exception).

---

## 0. Environment contract (applies to every block below)

| Item | Value | Why |
|---|---|---|
| Working directory | repo root (`/Users/azhar/Documents/E-Drive/Projects/memdio`) | every command below is relative to it |
| Python interpreter | **`.venv/bin/python`** (Python **3.14.6**) | bare `python`/`pytest` on PATH resolves to Python 3.9 and fails conftest import (project requires ≥3.11); always use the venv path |
| Rust toolchain | **1.79.0**, auto-selected by `memdio-rs/rust-toolchain.toml` | pinned; do not override |
| Cargo flags | **`--locked`** on every `cargo test` / `cargo tree` | reproducible dependency graph; `Cargo.lock` is committed |
| Build cache | kache wrapper stays enabled (`.cargo/config.toml`) | never set/unset `RUSTC_WRAPPER`, never disable kache (`rust-ai-tooling.md`) |
| Native gate | `MEMDIO_PARITY_REQUIRE=1` on every parity pytest run | missing `.so` must fail hard, never skip (plan §3.5 rule 3) |
| Backend opt-in | `MEMDIO_USE_RUST=1` where the native backend must be active | loader contract (`memdio_rs/_loader.py`) |
| Forbidden | benchmarks, remote hosts (Agent37 / Mac Mini), `git commit/push/tag`, edits to `docs/releases/phase0/*` | task constraints |

One-time environment sanity (run first):

```sh
cd /Users/azhar/Documents/E-Drive/Projects/memdio
.venv/bin/python --version          # expect: Python 3.14.6
(cd memdio-rs && cargo --version)   # expect: cargo 1.79.0
.venv/bin/maturin --version         # expect: maturin 1.16.0
```

### Wheel refresh (prerequisite for every native-leg block)

The parity tests load the compiled `memdio_rs_native` extension via
`tests/_parity_native.py`. After any Rust source change (H5b, H7), rebuild and
reinstall the wheel for the venv interpreter before running Python parity legs:

```sh
(cd memdio-rs && ../.venv/bin/maturin build --release --interpreter "$(cd .. && pwd)/.venv/bin/python")
.venv/bin/python -m pip install --force-reinstall memdio-rs/target/wheels/mem_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl
```

> Note: the wheel filename is `memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl`
> (distribution name `memdio_rs`, package inside `memdio_rs_native`). If the glob
> is preferred: `.venv/bin/python -m pip install --force-reinstall memdio-rs/target/wheels/*cp314*.whl`.
> Correct one-liner:

```sh
(cd memdio-rs && ../.venv/bin/maturin build --release --interpreter ../.venv/bin/python)
.venv/bin/python -m pip install --force-reinstall memdio-rs/target/wheels/*cp314*.whl
```

---

## 1. H1a — golden generator (`memdio-rs/tests/gen_parity_goldens.py`)

**Deliverable state at writing:** NOT yet landed (file absent). Commands become
runnable when H1a lands; until then this block is the acceptance contract.

```sh
# 1. Generate twice; outputs must be byte-identical (determinism).
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py
shasum -a 256 tests/parity_vectors/codec_vectors.json memdio-rs/tests/parity_goldens.rs > /tmp/h1a-run1.sha
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py
shasum -a 256 tests/parity_vectors/codec_vectors.json memdio-rs/tests/parity_goldens.rs > /tmp/h1a-run2.sha
diff /tmp/h1a-run1.sha /tmp/h1a-run2.sha && echo "H1a determinism OK"

# 2. Drift gate on the committed outputs.
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
echo "exit=$?"   # expect: exit=0
```

**Pass criteria:**
- Two consecutive generations produce byte-identical `codec_vectors.json` and
  `parity_goldens.rs` (sha256 diff empty).
- `--check` exits 0 against the committed outputs; exits non-zero if either file
  is perturbed (drift detection).
- Goldens cover C0–C6, header/zlib/CRC/RS/MC3M-frame/slot values,
  normalization-pinned signal vectors, bench seed/order, and metadata
  (`zlib_version`, `python_version`, `platform`).
- Per ruling B, signal goldens are the **normalized** arrays (per-surface), not a
  concatenated blob hash.

---

## 2. H1b — native-module locator (`tests/_parity_native.py`)

**Deliverable state at writing:** LANDED (this worker). Proof already executed;
commands below reproduce it exactly.

```sh
# 1. Import succeeds (no side effects at import time).
.venv/bin/python -c 'import tests._parity_native'
echo "exit=$?"   # expect: exit=0

# 2. Green leg: native present + require flag -> module loads, never skips.
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -c '
import tests._parity_native as pn
m = pn.require_native()
print("require_native OK:", m.__name__, "| parity_required =", pn.parity_required())
print("locator:", pn.find_extension())
'
# expect: require_native OK: memdio_rs_native | parity_required = True
#         locator: .../.venv/lib/python3.14/site-packages/memdio_rs_native/memdio_rs_native.cpython-314-darwin.so

# 3. Locator unit tests (owned by the H3b follow-up worker).
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_parity_native_locator.py
# expect: 11 passed
```

### R5 red leg — scratch wheel-less venv (hard fail, never skip)

The locator searches `REPO_ROOT/.venv` site-packages, so a scratch interpreter
launched from the repo still sees the repo wheel. Genuine wheel-less isolation
pins both locators' search roots to an empty tree via a scratch pytest plugin
(no repo file is modified). Full procedure:

```sh
SCRATCH=/private/var/folders/d0/xs3bbmsn16l76bj9n3ytcwz00000gn/T/opencode/h1b-parity-empty
PLUGDIR=/private/var/folders/d0/xs3bbmsn16l76bj9n3ytcwz00000gn/T/opencode/h1b-plugin

# One-time scratch setup (already exists on this host):
python3 -m venv "$SCRATCH"
"$SCRATCH/bin/python" -m pip install -q pytest numpy reedsolo
# Plugin h1b_empty_roots.py pins tests._parity_native.REPO_ROOT/MEMDIO_RS_DIR and
# the cross-language module's globals to an empty tree, then calls
# pn.require_native() at plugin-load time when MEMDIO_PARITY_REQUIRE is set.

# RED LEG: must exit non-zero with NativeExtensionRequired, zero skips.
PYTHONPATH="$PLUGDIR:." MEMDIO_PARITY_REQUIRE=1 "$SCRATCH/bin/python" \
  -m pytest -q -p h1b_empty_roots tests/test_rust_dsp_cross_language.py
echo "exit=$?"   # expect: exit=3 (pytest internal/collection error), NOT 0 and NOT skips
test $? -ne 0 && echo "RED LEG OK"
```

**Real output recorded 2026-12-12 (this worker):**

```text
pytest exit=3
Error while loading plugin "h1b_empty_roots".
.../h1b_empty_roots.py:41: in <module>
    pn.require_native()  # must raise here on a wheel-less host
tests/_parity_native.py:180: in require_native
    return load_native()
tests/_parity_native.py:141: in load_native
    raise NativeExtensionRequired(
E   tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found
    (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified
skips reported: none
```

**Controls (all executed, real results):**

```sh
# A. Same scratch venv, flag UNSET -> clean skips, exit 0:
PYTHONPATH="$PLUGDIR:." "$SCRATCH/bin/python" -m pytest -q -p h1b_empty_roots tests/test_rust_dsp_cross_language.py
# observed: 4 passed, 38 skipped, exit=0

# B. Repo venv (wheel present), flag set, existing file -> green:
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_rust_dsp_cross_language.py
# observed: 42 passed, exit=0

# C. Direct hard-fail without pytest (flag set, empty roots):
#    raises NativeExtensionRequired, never pytest.skip.
# D. Flag unset + empty roots -> pytest.skip.Exception (clear skip message).
```

**Pass criteria:** import OK; green leg loads the renamed artifact; red leg exits
non-zero with `NativeExtensionRequired` and **zero skips**; unset-flag control
skips cleanly; no stale pre-rename `memdio_rs` .so is ever selectable.

---

## 3. H2 — Rust byte parity vs goldens (`memdio-rs/tests/byte_parity.rs`)

**Deliverable state at writing:** NOT yet landed (file absent; depends on H1a's
generated `parity_goldens.rs`).

```sh
(cd memdio-rs && cargo test --locked --test byte_parity)
echo "exit=$?"   # expect: exit=0
```

**Pass criteria:**
- S1–S6 byte equality with `==` (no tolerance): header, zlib stream, CRC32,
  RS(255,223) blocks (0/1/222/223/224/300/445/446/669/1 MiB), MC3M frames/slots.
- Malformed inputs asserted structurally (accept vs reject at the same stage).
- Consumes `parity_goldens.rs` via `include!`; **no Cargo.toml change**.
- Signal-array comparison stays out of this file (belongs to H4 per plan).
- **Known blocker until H7 lands:** the zlib-stream rows (S2) and any framed
  bytes containing a zlib stream will be red because flate2 currently uses the
  `miniz_oxide` backend (see §13). That red is the OQ-3 divergence, not a test bug.

---

## 4. H3a — Python/native byte parity + R1/R2 guards (`tests/test_native_python_byte_parity.py`)

**Deliverable state at writing:** NOT yet landed (file absent).

```sh
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
echo "exit=$?"   # expect: exit=0 (after H7; see known-red note)
```

**Pass criteria:**
- Three-way `memdio_rs` == `BinaryEncoder` == native byte parity (S1–S6) over C0–C6,
  per-surface exact assertions (ruling B).
- R1 guard: `_PyMC` never cited as format authority; every authority-register row
  carries a live `file:line`.
- R2 `test_ecc_reedsolo_equals_handrolled` over `{b"", 1B, 223B, 224B, 300B, 1000B, seeded-random}`;
  `ecc_encode(300) == 364` on both Python implementations.
- **Known blocker until H7:** zlib-stream and framed-byte cells red (OQ-3).
- **Known exception until Phase 6 (vote C):** native signal bit-parity (R3 native
  leg) may stay red with a recorded decision-register exception; byte-exact
  decode recovery is still required.

---

## 5. H3b — determinism + ECC equivalence (`tests/test_codec_determinism.py`)

**Deliverable state at writing:** LANDED.

```sh
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
echo "exit=$?"   # expect: exit=0
```

**Real output recorded by the H3b worker:** `4 passed`.

**Pass criteria:**
- R2 ECC equivalence (reedsolo vs hand-rolled) over the full input set; 364-byte
  output for 300-byte input on both Python encoders.
- R6 determinism: encode/decode/ECC/MC3M in two fresh subprocesses → identical
  sha256 (per-surface representations, ruling B).
- Bench `derive_seed` / `shuffle_cells` / `codec_order` equal the H1 goldens
  (once H1a lands; until then the test pins against its documented schema).
- Native ECC matches both Python implementations; hard-fails if the extension is
  missing under `MEMDIO_PARITY_REQUIRE=1`.

Follow-up locator unit tests (same worker, separate file):

```sh
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_parity_native_locator.py
# observed: 11 passed
```

---

## 6. H4a — parity matrix (`tests/test_codec_parity_matrix.py`)

**Deliverable state at writing:** LANDED; 5 reds with audited causes
(`.cao-tasks/20261212-phase5/h4a-report2.md`).

```sh
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
echo "exit=$?"
```

**Current real output (2026-12-12, pre-H7):** `5 failed, 7 passed`.

| Red test | Cause | Closed by |
|---|---|---|
| `test_p_c03_c2_block_aligned` | OQ-3 zlib backend (MC3M framing len 66 vs 57) | H7 |
| `test_p_c05_c4_clean` | OQ-3 zlib stream bytes differ (296 vs 308 etc.) | H7 |
| `test_p_c08_c6_1mib` | OQ-3 zlib stream (4396 vs 4393 bytes) | H7 |
| `test_mc3m_framing_byte_identical` (R8) | OQ-3 zlib backend on repetitive runs | H7 |
| `test_mem3_signal_normalization_pinned` (R3) | native libm ULP delta (~5.5e-17); Python–Python half exact | Phase 6 exception (vote C) |

**Pass criteria after H7:** all rows green except the R3 native leg, which is a
recorded user-approved exception (byte-exact decode recovery still asserted).
Zero tolerance predicates anywhere:

```sh
grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_codec_parity_matrix.py
# expect: no hits (the 1e-10 in the cross-language file's parabolic interpolation
# is a numerical guard, not an acceptance predicate; H5a owns that file)
```

---

## 7. H4b — loader contract matrix (`tests/test_loader_pipeline_parity.py`)

**Deliverable state at writing:** LANDED; 1 red with audited cause.

```sh
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
echo "exit=$?"
```

**Current real output (2026-12-12, pre-H7):** `1 failed, 25 passed` (combined run
with H3b + locator tests). The red is
`test_framed_bytes_match_golden_for_every_case_and_payload`: the `MEMDIO_USE_RUST=1`
case produces a different zlib stream (`4d454d330236...` vs `4d454d33022e...`) —
same OQ-3 root cause, closed by H7.

**Pass criteria after H7:**
- Loader matrix over `MEMDIO_USE_RUST ∈ {unset, 0, 1, true, yes, on, foo}` asserts
  `backend()` / `using_rust()` / `fallback_reason()` structurally.
- Framed bytes golden-matched per case (both backends emit identical bytes).
- No env leakage between cases.

---

## 8. H5a — tolerance removal (`memdio-rs/tests/dsp_parity_and_ecc.rs`, `tests/test_rust_dsp_cross_language.py`)

**Deliverable state at writing:** NOT yet landed (1e-9 still at
`dsp_parity_and_ecc.rs` L92/L95; 1e-6 still at cross-language L338/L471).

```sh
# Rust leg: acceptance becomes byte-exact recovery + MC3M invariants.
(cd memdio-rs && cargo test --locked --test dsp_parity_and_ecc)
echo "exit=$?"   # expect: exit=0

# Python leg: byte-exact recovery both ways; MC3M framing asserts retargeted at
# production memdio/core/multichannel.py _prepare_data.
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_rust_dsp_cross_language.py
echo "exit=$?"   # expect: exit=0 (or expected-red only for missing normalization, recorded)

# Zero tolerance predicates in the parity acceptance paths:
grep -nE 'pytest\.approx|max_diff *<|1e-[0-9]' memdio-rs/tests/dsp_parity_and_ecc.rs
# expect: no acceptance-predicate hits after H5a
```

**Pass criteria:**
- The 1e-9 acceptance at L92/L95 is retired; diff becomes diagnostic only.
- The 1e-6 signal acceptance at L327–340 / L471 is replaced by byte-exact
  recovery both directions.
- MC3M framing asserts target `MultiChannelEncoder._prepare_data` (the authority),
  never `_PyMC`.
- If a test stays red only for the missing normalization pin, it is recorded as
  expected-red with the exact failure — no tolerance is added back.

---

## 9. H5b — normalization + unconditional ECC

**Deliverable state at writing:** LANDED (verified: `memdio_rs/__init__.py`
L227–229 peak guard; `memdio/core/encoder.py` has zero `except ImportError`;
`memdio-rs/src/lib.rs` L356+ normalizes, L79 docstring corrected).

```sh
# 1. No conditional-ECC import skips remain.
grep -n 'except ImportError' memdio/core/encoder.py
# expect: no hits (exit 1 from grep)

# 2. Rust lib tests green with the normalization change.
(cd memdio-rs && cargo test --locked --lib)
echo "exit=$?"   # expect: exit=0

# 3. Full Python suite (record any reds and their cause).
.venv/bin/python -m pytest -q tests/
echo "exit=$?"

# 4. Normalization pin evidence (Python-Python half exact):
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q \
  tests/test_codec_parity_matrix.py::test_mem3_signal_normalization_pinned
# expected: Python memdio_rs == BinaryEncoder exact; native leg red only by
# libm ULP delta -> Phase 6 exception per vote C (never a tolerance).
```

**Pass criteria:** peak-normalize with `peak > 0` guard in all three encode paths;
ECC unconditional with a loud typed import-required error; wheel rebuilt and
reinstalled (§0) before native legs.

---

## 10. H6a — CI parity workflow + rust.yml step

**Deliverable state at writing:** NOT yet landed (`.github/workflows/parity.yml`
absent; `rust.yml` has no `byte_parity` step yet).

```sh
# 1. YAML parses (system python3 has PyYAML; the venv does not):
python3 -c 'import yaml; yaml.safe_load(open(".github/workflows/parity.yml")); print("parity.yml OK")'
python3 -c 'import yaml; yaml.safe_load(open(".github/workflows/rust.yml")); print("rust.yml OK")'
# expect: both OK, exit 0

# 2. Exactly one byte_parity step added to the existing cargo test job;
#    matrix L64-65 untouched; ci.yml unchanged:
grep -c 'cargo test --locked --test byte_parity' .github/workflows/rust.yml
# expect: 1
git diff --stat .github/workflows/ci.yml
# expect: empty (ci.yml unchanged)

# 3. Matrix shape present:
grep -n 'ubuntu-latest\|macos-latest' .github/workflows/parity.yml
grep -n '"3.11"\|"3.12"\|"3.13"\|"3.14"' .github/workflows/parity.yml
grep -n 'MEMDIO_PARITY_REQUIRE' .github/workflows/parity.yml
grep -n 'MEMDIO_USE_RUST' .github/workflows/parity.yml

# 4. Mandatory R5 red-leg step present and asserted non-zero:
grep -n 'test \$? -ne 0' .github/workflows/parity.yml
# expect: at least one hit in the wheel-less venv step
```

**Pass criteria:** matrix `os × python-version × MEMDIO_USE_RUST` with
`MEMDIO_PARITY_REQUIRE=1`; maturin wheel build; all four parity test files named;
junit/log upload on failure; the intentional-red leg asserts non-zero exit.
Local execution of the workflow itself is out of scope (CI-only); the YAML +
structure checks above are the local proof.

---

## 11. H6b — shipped parity doc (`PARITY.md`)

**Deliverable state at writing:** LANDED.

```sh
# 1. Zero "approximate parity" wording:
grep -ci 'approximate' PARITY.md
# expect: 0

# 2. The four parity test filenames set-equal the required set:
.venv/bin/python - <<'EOF'
import re
text = open("PARITY.md").read()
required = {
    "tests/test_native_python_byte_parity.py",
    "tests/test_codec_determinism.py",
    "tests/test_codec_parity_matrix.py",
    "tests/test_loader_pipeline_parity.py",
}
found = set(re.findall(r"tests/test_[a-z_]+\.py", text))
parity_found = {f for f in found if f in required or "parity" in f or "determinism" in f}
assert required <= found, f"missing: {required - found}"
print("PARITY.md filename set OK:", sorted(required))
EOF
# expect: PARITY.md filename set OK

# 3. Required content pointers present:
grep -n 'decisions.md' PARITY.md
grep -n 'MEMDIO_PARITY_REQUIRE' PARITY.md
grep -n '\-\-check' PARITY.md
# expect: hits for the decision register, the require flag, and the drift gate
```

**Pass criteria:** §1.2/§1.3 tables, authority-register pointer,
golden-regeneration rule (`--check` fails on drift; never regenerate to make a
host pass), `MEMDIO_PARITY_REQUIRE` semantics, claimed targets, `decisions.md`
pointer; zero "approximate" wording.

---

## 12. H7 — zlib-compatible backend (Cargo.toml-only chunk, authorized by vote C)

**Deliverable state at writing:** NOT yet landed. Current backend confirmed:
`cargo tree --locked -e features -i flate2` shows `default → rust_backend →
miniz_oxide`; live divergence confirmed (`bytes(range(256))*8`: Python zlib
1.2.12 → 296 bytes, native → 308 bytes, not byte-equal).

**Contract:** H7 is the only chunk authorized to edit `memdio-rs/Cargo.toml`
(vote v1797096661 option C). It pins a zlib-compatible flate2 backend (e.g.
`flate2 = { version = "1.1.11", default-features = false, features = ["zlib"] }`
against system zlib, or the `zlib-rs` backend if it proves byte-identical to
CPython's zlib 1.2.12 on the claimed targets). The acceptance is **byte identity
of the zlib stream**, not a feature-flag assertion.

```sh
# 1. Backend switch visible in the lock graph:
(cd memdio-rs && cargo tree --locked -e features -i flate2 | head -15)
# expect: miniz_oxide no longer the active compression backend

# 2. Lockfile updated and committed by the H7 worker; builds stay locked:
(cd memdio-rs && cargo test --locked --lib)
echo "exit=$?"   # expect: exit=0

# 3. Rebuild + reinstall the wheel (§0), then the direct byte check:
MEMDIO_USE_RUST=1 .venv/bin/python -c "
import zlib
from tests import _parity_native as pn
m = pn.require_native()
for p in [b'', b'A', bytes(range(256))*8, b'\x00'*1024, b'\xff'*1024, b'\x00\xff'*512, b'x'*1048576]:
    assert m.zlib_compress(p) == zlib.compress(p, 6), f'zlib divergence at len {len(p)}'
print('H7 zlib byte parity OK')
"
# expect: H7 zlib byte parity OK

# 4. The OQ-3 reds close:
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q \
  tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py
# expect after H7: only test_mem3_signal_normalization_pinned may stay red
# (R3 native leg, Phase 6 exception per vote C); all zlib/framing rows green.

# 5. Rust byte-parity target (once H2 lands):
(cd memdio-rs && cargo test --locked --test byte_parity)
echo "exit=$?"   # expect: exit=0
```

**Pass criteria:** `zlib_compress` byte-equal to CPython `zlib.compress(data, 6)`
on the full vector set including 1 MiB; MC3M framing byte-identical to
`MultiChannelEncoder._prepare_data` on repetitive runs; no tolerance introduced;
`Cargo.lock` regenerated by the H7 worker (never hand-edited elsewhere).

---

## 13. Known-red register (expected failures, not tolerances)

| Red | Root cause | Closure | Status at writing |
|---|---|---|---|
| S2 zlib stream rows (H2/H3a/H4a/H4b) | flate2 `miniz_oxide` backend ≠ CPython zlib 1.2.12 (OQ-3) | **H7** | open |
| MC3M framing on repetitive payloads (R8) | same zlib divergence inside the frame | **H7** | open |
| R3 native signal leg (`test_mem3_signal_normalization_pinned`) | libm sin/cos ULP delta (~5.5e-17) between CPython/math and Rust | **Phase 6 recorded exception** (vote C); byte-exact decode recovery still required | open, authorized deferral |
| H1a goldens absent | generator not landed | **H1a** | open; no current red is caused by it (H4a audits against the live Python oracle) |

No red may be closed by adding a tolerance, regenerating goldens to match a
divergent host, or skipping under `MEMDIO_PARITY_REQUIRE=1`.

---

## 14. Full local gate (one sequence, after all chunks land)

```sh
cd /Users/azhar/Documents/E-Drive/Projects/memdio

# Rust legs (locked, 1.79.0, kache enabled):
(cd memdio-rs && cargo test --locked --test byte_parity --test codec_roundtrip --test dsp_parity_and_ecc)

# Golden drift gate:
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check

# Wheel refresh (§0) then Python parity legs, native required:
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=1 .venv/bin/python -m pytest -q \
  tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py \
  tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py

# Fallback-backend leg (pure Python must match the same goldens):
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q \
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py

# R5 red leg (scratch wheel-less venv, §2): must exit non-zero, zero skips.

# Tolerance guard (plan §5.9):
grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' \
  tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py \
  tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py \
  memdio-rs/tests/byte_parity.rs
# expect: no acceptance-predicate hits
```

**Expected end state:** every block green except the R3 native signal leg, which
carries a recorded user-approved exception in `decisions.md` (vote C) until
Phase 6 closes it with cross-host libm evidence. Remote-host determinism evidence
(plan exit #14) remains a later ops step — never part of this local matrix.
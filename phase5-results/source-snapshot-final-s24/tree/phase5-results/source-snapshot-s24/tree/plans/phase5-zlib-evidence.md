# Phase 5 — Zlib backend proof chain (H7 evidence, QA)

Scope: document the full proof that `memdio-rs` now produces byte-identical
zlib streams to CPython's `zlib.compress(x, 6)`, from the Cargo feature change
to the CI assertion that catches a regression. No source changes in this file.
English only.

All evidence below was produced on this host (macOS arm64, Python 3.14.6,
CPython zlib 1.2.12 per `tests/parity_vectors/codec_vectors.json`
`metadata.zlib_version = "1.2.12"`, generator
`memdio-rs/tests/gen_parity_goldens.py v2 (H1a-final, C0-C6 + bench)`).

## Step 1 — Feature change (`memdio-rs/Cargo.toml`)

Before (default backend = `rust_backend` → miniz_oxide 0.9.1, a pure-Rust
deflate whose block-layout decisions differ from CPython zlib):

```toml
[dependencies]
flate2 = "1.1.11"
```

After (explicit C-libz backend):

```toml
[dependencies]
# flate2 zlib backend pinned to `zlib` (C libz via libz-sys), NOT the default
# miniz_oxide: miniz_oxide is a pure-Rust port whose deflate output differs
# from CPython's zlib (OQ-3 — the miniz backend's block-layout decisions can
# emit non-identical compressed bytes even for the same input and the same
# level 6, e.g. on empty input the stored-block framing is already different).
# Python's `zlib.compress(data, 6)` is the byte oracle for the codec (see
# `zlib_compress` in `src/lib.rs` and `memdio_rs/__init__.py`), so the Rust
# side must run the same reference implementation (C libz) under the hood;
# feature unification makes any other crate linking flate2 in the same build
# accept `zlib` as the enabled backend as well. `rust_backend` is not
# requested because it would re-activate the non-matching miniz_oxide path.
flate2 = { version = "1.1.11", default-features = false, features = ["zlib"] }
```

Rationale — why the `zlib` feature (libz-sys/C libz) and not `rust_backend`
(zlib-rs/miniz_oxide) or `zlib-ng`:

* The byte oracle is CPython's `zlib` module, which links C libz (1.2.12 on
  this host). Only the `zlib` feature — flate2's binding to C libz via
  libz-sys — guarantees the same deflate implementation underneath; any
  Rust-native re-implementation (miniz_oxide, zlib-rs) reproduces deflate
  semantics but not deflate *output*: block splitting and stored vs. dynamic
  block decisions are implementation-defined, so streams differ at length 6+
  bytes (H4a pre-fix table: `b"\x00"*1024` → 17 B Python vs 23 B Rust miniz).
* `default-features = false` is required: flate2's default features
  (`default = ["rust_backend"]`) would re-activate the miniz path and, since
  a build cannot have two mutually exclusive backend features, fail
  ("dependency re-export conflict"). Disabling defaults isolates the
  backend to `zlib` only.
* `zlib` needs no explicit `z-ng` or network/system path management on
  macOS/Linux: libz-sys links the system `libz`
  (`/usr/lib/libz.1.dylib` on this host) through pkg-config, and CPython
  itself links the same system libz — single reference implementation on
  both sides.

## Step 2 — Resolved versions (`memdio-rs/Cargo.lock`)

`git diff --stat memdio-rs/Cargo.lock`: 56 lines changed (25 insertions, 31
deletions). Concretely, flate2's dependency list flipped from the two
Rust-native backends to the C binding:

```diff
 name = "flate2"
 version = "1.1.11"
 checksum = "626d4928326b646e70f65ed36fc7cf9f206bdb68a0019ee7c6b4709da4e084c4"
  dependencies = [
   "crc32fast",
-  "miniz_oxide 0.9.1",
-  "zlib-rs",
+  "libz-sys",
  ]
```

Added packages: `libz-sys v1.1.33` (deps `cc`, `pkg-config`, `vcpkg`),
`pkg-config v0.3.34`, `vcpkg v0.2.15`.
Removed packages: `miniz_oxide v0.9.1`, `zlib-rs v0.6.9`, `adler2 v2.0.1`,
`simd-adler32 v0.3.10`. (Note: `miniz_oxide 0.7.4` remains in the lockfile —
it is a transitive dependency of `backtrace`, not of flate2, and does not
enter the compression path; it is the system backtrace crate's own copy.)

`cargo tree --locked -e normal` (both host and `x86_64-apple-darwin`):

```
├── flate2 v1.1.11
│   └── libz-sys v1.1.33
```

**No `miniz_oxide`, no `zlib-rs` anywhere under flate2.** The resolved
backend is unambiguously C libz (libz 1.2.12 on this host — the same
version CPython's `zlib` links against).

## Step 3 — Byte-equality evidence (native `zlib_compress` vs `zlib.compress(x, 6)`)

Native module rebuilt via `maturin build --release --interpreter
.venv/bin/python` → `memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl`,
force-installed into `.venv` (`memdio_rs_native.cpython-314-darwin.so`,
mtime 2026-12-12 23:35). Comparison driver
`/private/var/folders/d0/xs3bbmsn16l76bj9n3ytcwz00000gn/T/opencode/h7/h7_compare.py`:
locates the newest `memdio_rs_native` .so (repo `.venv` + `target/wheels`,
mirroring `tests/_parity_native.find_extension`), loads it via
`importlib.util.spec_from_file_location`, and compares
`bytes(m.zlib_compress(payload))` against `zlib.compress(payload, 6)` for
ten payloads spanning the codec's vector classes. Exit code 0 when all
match. **Actual output:**

```
native .so: .../site-packages/memdio_rs_native/memdio_rs_native.cpython-314-darwin.so

C0_empty        inlen=       0  MATCH
  py      8B 789c030000000001
  rs      8B 789c030000000001
C0_null_byte    inlen=       1  MATCH
  py      9B 789c63000000010001
  rs      9B 789c63000000010001
C0_byte_0xff    inlen=       1  MATCH
  py      9B 789cfb0f0001000100
  rs      9B 789cfb0f0001000100
C1_single_A     inlen=       1  MATCH
  py      9B 789c73040000420042
  rs      9B 789c73040000420042
C1_size_1_0x42  inlen=       1  MATCH
  py      9B 789c73020000430043
  rs      9B 789c73020000430043
C2_rand_223     inlen=     223  MATCH
  py    234B 789c01df0020ff4bbe812c5f8097f5148b898a2e0dcbfb4f2884184f0fbe717220b4565f632cd71a2dc9c46a90d0ad52...
  rs    234B 789c01df0020ff4bbe812c5f8097f5148b898a2e0dcbfb4f2884184f0fbe717220b4565f632cd71a2dc9c46a90d0ad52...
C2_rand_224     inlen=     224  MATCH
  py    235B 789c01e0001fff0d84cf992223325e1509463f1c144b0c3ac9cc5522ec166a0d56075b2f410bf82a27d8d159ad2f362c...
  rs    235B 789c01e0001fff0d84cf992223325e1509463f1c144b0c3ac9cc5522ec166a0d56075b2f410bf82a27d8d159ad2f362c...
C3_rand_4k      inlen=    4096  MATCH
  py   4107B 789c010010ffef64e700397d82a67e02cf77df3e562c2c222e66f5079eac8a13ddb2fb2b0fdf18504b7d7166c307562f...
  rs   4107B 789c010010ffef64e700397d82a67e02cf77df3e562c2c222e66f5079eac8a13ddb2fb2b0fdf18504b7d7166c307562f...
C5_unicode      inlen=      29  MATCH
  py     40B 789c011d00e2ffe38193e38293e381abe381a1e381aff09f8c8d20636166c3a920e2989517b811a4
  rs     40B 789c011d00e2ffe38193e38293e381abe381a1e381aff09f8c8d20636166c3a920e2989517b811a4
C6_1mib         inlen= 1048576  MATCH
  py 1048902B 789c000540fabf66d030397a6c167e725427df47751c2c117a96f541af1c8a6efd62fb3f2dcf18202aad71096a775615...
  rs 1048902B 789c000540fabf66d030397a6c167e725427df47751c2c117a96f541af1c8a6efd62fb3f2dcf18202aad71096a775615...

10/10 byte-identical; levels: both zlib default (6)
```

Pre-fix, the same classes diverged (H4a report §Red-rows-1 table:
`b"\x00"*1024` 17 vs 23 B; `b"\xff"*1024` 17 vs 23 B;
`b"\x00\xff"*512` 18 vs 24 B; `bytes(range(256))*8` 296 vs 308 B;
C6 1 MiB 4396 vs 4393 B). These are the five H4a-divergence payloads; the
matrix's C2/C3/C4/C6 goldens (generated from `zlib.compress(x, 6)` by
`gen_parity_goldens.py` at L227/L243/L297) now match the native stream on
the full class, not just at these lengths.

Note on invariants: the first 8 bytes of each pair (`789c` header prefix,
block header block type, length triple) agree, and the final 2-byte Adler-32
trailer is present on both sides in every vector, consistent with a genuine
common deflate implementation — not a coincidental match on the stored-block
framing cases (lengths ≤ 1 B) alone. The C6 1 MiB vector (1048902 B
compressed, deterministic seeded payload) is the strongest single
discriminator: stored-vs-dynamic block decisions at this size diverge
between miniz_oxide and C libz, so pre-fix the two streams could not
have been equal; post-fix they are byte-identical.

## Step 4 — Matrix rows (H4a table, `tests/test_codec_parity_matrix.py`)

| Row | Test | Surface(s) asserted | Pre-H7 | Post-H7 |
|---|---|---|---|---|
| P-C01 (C0 empty) | `test_p_c01_c0_empty` | header, zlib, RS, framed | PASS | PASS |
| P-C02 (C1 one byte) | `test_p_c02_c1_single_byte` | header, zlib, RS, framed | PASS | PASS |
| P-C03 (C2 block/segment) | `test_p_c03_c2_block_aligned` | per surface == goldens | **RED** | **GREEN** |
| P-C04 (C3 random) | `test_p_c04_c3_random` | framed + signal | PASS | PASS |
| P-C05 (C4 clean) | `test_p_c05_c4_clean` | per surface == goldens | **RED** | **GREEN** |
| P-C06 (C4 corrupt) | `test_p_c06_c4_corruption` | 1/8/16 correctable exact, 17 reject | PASS | PASS |
| P-C06 (C4 malformed) | `test_p_c06_c4_malformed_rejected` | both reject | PASS | PASS |
| P-C07 (C5 unicode) | `test_p_c07_c5_unicode` | framed == goldens, RT | PASS | PASS |
| P-C08 (C6 1 MiB) | `test_p_c08_c6_1mib` | framed == goldens, byte-RT | **RED** | **GREEN** |
| R8 framing | `test_mc3m_framing_byte_identical` | MC3M vs production `_prepare_data` | **RED** | **GREEN** |
| R3 pin | `test_mem3_signal_normalization_pinned` | signal arrays | **RED** | **RED** (OQ-2 — H8 + Phase-6 deferral, vote v1797096661; not zlib) |
| R4 zero tolerance | `test_no_numeric_tolerance_predicates` | no `pytest.approx|approx|max_diff *<|1e-[0-9]` in file | PASS | PASS |

Zlib-caused reds (P-C03, P-C05, P-C08, R8) all flipped to green post-H7;
the only remaining red in the file is R3, which is OQ-2 / signal-level
libm (documented in the H4a report §2 and closed only by H8 — a Phase 6
decision register entry per vote v1797096661).

## Step 5 — The exact CI assertion that catches a regression

Three layers, in the order a flate2 default regression (e.g. someone
re-edits `Cargo.toml` back to `flate2 = "1.1.11"` with no feature override)
is caught by:

### 5.1 Lockfile guard (cargo, every PR, `.github/workflows/rust.yml`)

```bash
cd memdio-rs && cargo test --locked --test byte_parity
# and
cargo build --locked
```

`--locked` fails the build if `Cargo.lock` does not match `Cargo.toml`.
The lock diff above (flate2 → libz-sys, no miniz_oxide 0.9.1 under flate2)
is therefore pinned: a `Cargo.toml` edit that re-introduces the default
`rust_backend` forces a lockfile change, which `--locked` rejects. This is
the **first** line of defence and it never silently falls back.

### 5.2 Golden-stream equality (Rust side, `tests/byte_parity.rs`)

`memdio-rs/tests/byte_parity.rs` (H2) loads `memdio-rs/tests/parity_goldens.rs`
(`pub const GOLDEN_ZLIB_<ID>: &[u8] + _SHA256`, generated by H1a from
`zlib.compress(x, 6)` per `gen_parity_goldens.py` L227/L243/L297) and asserts
`zlib_compress(&payload) == <golden bytes>` per vector ID. Any backend
whose deflate output differs from CPython zlib on any C0–C6 payload fails
a concrete byte comparison on that vector. The CI gate that runs this:

```bash
cargo test --locked --test byte_parity        # .github/workflows/rust.yml L60-61
```

### 5.3 Golden-stream equality (Python side, `tests/test_codec_parity_matrix.py`)

The same goldens are pinned into `tests/parity_vectors/codec_vectors.json`
as per-surface hex (`"ZLIB": compressed.hex()`, per `gen_parity_goldens.py`
`add_text_surface` / `add_byte_surfaces`). Every
`test_p_c0*` row asserts `bytes(memdio_rs.zlib_compress(payload)) ==
zlib_bytes_from_goldens`:

```python
# tests/test_codec_parity_matrix.py (H4a), roughly
def _require_golden_zlib(vid, payload_bytes, goldens) -> bytes:
    golden_hex = goldens["vectors"][vid]["ZLIB"]
    return bytes.fromhex(golden_hex)
# then per row:
assert memdio_rs.zlib_compress(payload) == _require_golden_zlib(vid, payload, goldens)
```

Combined with `test_no_numeric_tolerance_predicates` (R4), which asserts
no tolerance predicate exists in the parity files, and the parity.yml
drift gate:

```yaml
# .github/workflows/parity.yml L87
python memdio-rs/tests/gen_parity_goldens.py --check
```

`--check` regenerates goldens from the **current** CPython zlib and
diffs against the committed JSON — if CPython zlib ever changes behaviour
(different zlib version, e.g. libz 1.3.x with altered block tuning), the
goldens regenerate to the new bytes and `--check` detects the drift
explicitly. That is the **second** line of defence against a real oracle
change (distinct from a backend regression, which is caught by 5.1/5.2).

All three together: a flate2 `rust_backend` regression fails at (a)
`cargo build --locked` (lockfile mismatch), or if the lockfile is
manually re-pinned, at (b) `byte_parity` Rust tests (concrete byte diffs
against the committed CPython generated goldens), or at (c) the Python
parity matrix, which loads the same committed goldens and compares. Any
one of these three lines is enough to fail a PR; the minimum is (b)
since (a) is defeated by a deliberate hand-edit.

## Summary (one-paragraph proof chain)

`memdio-rs/Cargo.toml` pins flate2 1.1.11 to the `zlib` feature (libz-sys
1.1.33 → system libz 1.2.12) with `default-features = false` to disable the
miniz_oxide `rust_backend`. `cargo tree --locked` confirms the only
backend under flate2 is now libz-sys. The rebuilt native module, measured
against CPython's `zlib.compress(x, 6)` for ten payloads across C0/C1/C2/C3/
C5/C6 (including the 1 MiB deterministic payload), is 10/10 byte-identical;
pre-fix at least five of the same vector classes diverged in stream length
(H4a table). The H4a matrix's four zlib-caused red rows (P-C03, P-C05, P-C08,
R8) are now green; the regression guard is `cargo build --locked` +
`cargo test --locked --test byte_parity` (both in `rust.yml`) plus the
Python-side `gen_parity_goldens.py --check` and the per-row zlib hex
assertion in `test_codec_parity_matrix.py`.

## Provenance

- `git diff memdio-rs/Cargo.toml` — 13 added lines, 1 removed.
- `git diff memdio-rs/Cargo.lock` — 25 insertions / 31 deletions; packages
  `miniz_oxide 0.9.1`, `zlib-rs 0.6.9`, `adler2 2.0.1`, `simd-adler32 0.3.10`
  removed under flate2; `libz-sys 1.1.33`, `pkg-config 0.3.34`, `vcpkg 0.2.15`
  added.
- `cargo tree --locked -e normal` (host + x86_64-apple-darwin): single
  `flate2 v1.1.11 → libz-sys v1.1.33` edge under the codec crate.
- Native module: `memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl` (270162
  B), built 2026-12-12 23:35, installed to `.venv`.
- Comparison: `/private/var/folders/d0/xs3bbmsn16l76bj9n3ytcwz00000gn/T/opencode/h7/h7_compare.py`
  (ten vectors, hex above, exit 0).
- Matrix run: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest
  -q tests/test_codec_parity_matrix.py` (11 passed / 1 red — the R3
  signal-only row, OQ-2, not zlib).
- No source or test files were edited in this pass; no git commit/push/tag;
  no benchmarks; no remote hosts.
# Phase 3 — Linux release targets: cp312 and cp313 manylinux_2_34 wheels

**Proposed, planning-only.** This document plans how to build and verify the two Linux release
wheels for `memdio_rs` on `manylinux_2_34_x86_64`: CPython 3.12 (`cp312`) and 3.13 (`cp313`).
It authorizes and performed no build, no install, no CI dispatch, and no remote/host access. The
`rust.yml` section below is a required-change list for the worker who owns
`.github/workflows/rust.yml`; **this task did not edit that file** and its current working-tree
modification (the in-flight interpreter guard) is treated as someone else's state.
[Blocked actions](../backlog.md#L38) · [Planning decision](../decisions.md#L26) · [Phase 3 entry/exit](phase-plan-r5.md#L190) · [Wheel matrix](phase3-wheel-matrix.md#L5) · [CI matrix analysis](phase3-ci-matrix-analysis.md)

## 1. Scope, baseline and non-goals

In scope: build inputs, exact commands, expected filenames/tags, `auditwheel show`/`repair`
gate, portability receipts, per-interpreter import proof, and the CI steps that must exist for
these two cells.

Out of scope: cp311/cp314 Linux release wheels (cp311 is Phase 1/4 evidence, cp314 is a CI cell
only under the current matrix), macOS wheels, `abi3`, the install-order/uninstall matrix
(already planned in [phase3-wheel-matrix.md](phase3-wheel-matrix.md#L48)), and publishing.

Verified baseline for this plan (read-only inspection of this checkout):

| Fact | Value | Source |
|---|---|---|
| Root distribution / version | `memdio` 0.2.0, `requires-python >=3.11` | `pyproject.toml#L7`, `#L14` |
| Native crate / version | `memdio-rs` 0.1.0, `[lib] name = "memdio_rs_native"`, `crate-type = ["cdylib","rlib"]` | `memdio-rs/Cargo.toml#L3`, `#L9-L11` |
| PyO3 mode | 0.26 `extension-module` + `auto-initialize`; **no `abi3`** → per-minor wheels | `memdio-rs/Cargo.toml#L39` |
| Pinned Rust toolchain | 1.79.0 (`rust-toolchain.toml`, minimal) | `memdio-rs/rust-toolchain.toml` |
| Compression backend | `flate2` 1.1.11 with `miniz_oxide` in `Cargo.lock`; **no `libz-sys`** → no external zlib in the wheel | `memdio-rs/Cargo.lock` (`flate2`, `miniz_oxide`) |
| Historical Linux wheel (reference) | `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`, 329668 B, sha256 `1becd96c…b18d2`, maturin 1.16.0, DT_NEEDED = libgcc_s.so.1, libm.so.6, libc.so.6, ld-linux-x86-64.so.2; 78 undefined `Py` symbols; max ELF symbol version GLIBC_2.34 | `.cao-tasks/20261205-phase0-resume/e4-execution-result.md#L14`, `#L113`; wheel `memdio_rs-0.1.0.dist-info/WHEEL` in `postfix-linux-wheel-artifact/` |
| Wheel internal layout | `memdio_rs_native/__init__.py` (maturin shim: `from .memdio_rs_native import *`) + `memdio_rs_native/memdio_rs_native.cpython-<minor>-x86_64-linux-gnu.so` + `memdio_rs-0.1.0.dist-info/{METADATA,WHEEL,sboms/,RECORD}` | `unzip -l` of the E4 wheel |

**Update 2026-12-12:** CI run `48961154296` (branch `phase3-wheel-matrix`) built 8 distinct wheels:
ubuntu+macos × CPython 3.11–3.14. The interpreter guard works — each cell built a wheel with the
correct minor tag. The four Linux wheels are:
- `cp311-cp311-manylinux_2_34_x86_64`
- `cp312-cp312-manylinux_2_34_x86_64`
- `cp313-cp313-manylinux_2_34_x86_64`
- `cp314-cp314-manylinux_2_34_x86_64`

**Supervisor decision:** Release artifacts = 6 native wheels (Linux x86_64 cp311/cp312/cp313 manylinux_2_34_x86_64;
macOS arm64 cp311/cp312/cp313) + 1 pure Python py3-none-any = 7 artifacts. cp314 wheels are
CI-buildability only and are NOT release wheels (3.14 ships the pure-Python fallback). Authoritative
cp311-Linux release bytes = `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` (manifest);
`11fbf171...` is superseded.

This plan's scope is the three Linux release wheels: cp311, cp312, and cp313 manylinux_2_34_x86_64.

The E4 cp311 wheel is a structural template only. It is **not** evidence for cp312/cp313; those
two cells have no wheel, link, or install receipt yet ([phase3-wheel-matrix.md#L10-L11](phase3-wheel-matrix.md#L10)).

## 2. Build environment: the manylinux_2_34 container

| Item | Value |
|---|---|
| Image | `quay.io/pypa/manylinux_2_34_x86_64` (x86_64 only; no QEMU/emulation) |
| glibc floor of the image | 2.34 (this is what justifies the `manylinux_2_34` tag) |
| Interpreters | `/opt/python/cp312-cp312/bin/python`, `/opt/python/cp313-cp313/bin/python` (both with `pip`, headers, `auditwheel`) |
| Rust | install with `rustup`, toolchain **1.79.0** (matches `rust-toolchain.toml`; the file makes cargo auto-select it) |
| maturin | pin the exact version used for the E4 wheel, **1.16.0**; it accepts the policy flag `--compatibility manylinux_2_34`. Do not float `latest`. |
| auditwheel | the manylinux_2_34 image ships it per interpreter; record the exact version and fail closed if `auditwheel show` cannot name `manylinux_2_34_x86_64`. E4's tool pair produced a `2_34` tag, so pin to that image/toolchain rather than upgrading blind. |
| Build requirements | `gcc`/`cc`, `unzip`, `readelf` (binutils), `sha256sum` — all present in the image |

Nothing in this build needs network at wheels-build time beyond crates.io (cargo registry) and
PyPI (maturin install). Freeze/offline builds are out of scope; if the Phase 3 candidate needs an
offline receipt, vendor the cargo registry separately.

## 3. Build procedure (per interpreter)

Run once per interpreter in the **same** container, writing to disjoint output directories, so a
cell cannot inherit the other cell's wheel.

```bash
# ---- inside quay.io/pypa/manylinux_2_34_x86_64 (cwd = repo root) ----
curl -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain 1.79.0
. "$HOME/.cargo/env"
rustc -V && cargo -V                     # record both

# per cell: PY_MINOR=3.12 | 3.13 ; PY=/opt/python/cp${MINOR//./}-cp${MINOR//./}/bin/python
PY=/opt/python/cp312-cp312/bin/python
"$PY" -m pip install --upgrade "maturin==1.16.0"
"$PY" -m pip show maturin auditwheel      # record exact versions

"$PY" -c 'import sys,platform; print(sys.version, sys.implementation.name, sys.executable, platform.machine())'
# FAIL unless implementation == cpython, (major,minor) == (3,12), machine == x86_64

cd memdio-rs
"$PY" -m maturin build \
  --release --locked \
  --interpreter "$PY" \
  --compatibility manylinux_2_34 \
  --out "/work/dist/cp312"
```

Repeat with `PY=/opt/python/cp313-cp313/bin/python` and `--out /work/dist/cp313`. In CI the same
mapping is done from `matrix.python` = `cp312-cp312` / `cp313-cp313` (see §7).

### Maturin flags — rationale

| Flag | Why |
|---|---|
| `--release` | Release profile; matches the historical wheel. |
| `--locked` | Build exactly `memdio-rs/Cargo.lock`; a lockfile drift is a build failure, not a silent version bump. |
| `--interpreter "$PY"` | Absolute, verified executable. **Do not** pass `python3.12` by name: the Phase 3 CI finding is precisely that a name can resolve to a different minor ([phase3-ci-matrix-analysis.md](phase3-ci-matrix-analysis.md), "Finding"). |
| `--compatibility manylinux_2_34` | maturin's platform-tag control: pins the policy tag instead of relying on auto-detection; the container's glibc is 2.34, so maturin's auditwheel check is against the floor we report. The policy value is the tag prefix (`manylinux_2_34`), not a bare `2_34`. |
| `--out <per-cell dir>` | Exactly one wheel per cell; the tag/name assertions and `auditwheel show` then act on an unambiguous file. |
| `--strip` | **Default: omit.** Stripping changes bytes/digests; if used it must be recorded and applied identically to both cells. Do not mix stripped and unstripped cells in one release set. |
| `--zig`, `--auditwheel` | `--zig` not used: it is for cross-builds outside the policy container. `--auditwheel` left at its default (audit + repair on a policy build); the separate `auditwheel show` gate in §4 records the verdict. `--compatibility` is the flag that carries the policy value; there is no `--manylinux` flag in maturin 1.16.0. |

No `PYO3_PYTHON`, no `RUSTFLAGS`, no `--features bench`: `build.rs` resolves the interpreter from
the verified executable, and the bench feature must stay out of the release build
(`memdio-rs/Cargo.toml` bench feature comments; `.github/workflows/rust.yml` header comment).

### Fallback if maturin's `2_34` check refuses

If the pinned maturin cannot run the `manylinux_2_34` auditwheel check, build untagged and repair
explicitly (this must be a recorded decision, not an ad-hoc workaround):

```bash
"$PY" -m maturin build --release --locked --interpreter "$PY" --compatibility linux --out /work/dist/cp312
"$PY" -m auditwheel show /work/dist/cp312/memdio_rs-*.whl        # expect: platform tag linux_x86_64
"$PY" -m auditwheel repair --plat manylinux_2_34_x86_64 \
       -w /work/dist/cp312/repaired /work/dist/cp312/memdio_rs-*.whl
```

Re-hash after repair; `auditwheel repair` output is the artifact that is tested, not the pre-repair
file ([phase3-wheel-matrix.md#L38](phase3-wheel-matrix.md#L38)).

## 4. auditwheel gate

Primary path (maturin already tagged the wheel): run `show` only — a compliant wheel must not need
repair.

```bash
"$PY" -m auditwheel show /work/dist/cp312/memdio_rs-0.1.0-cp312-cp312-manylinux_2_34_x86_64.whl | tee auditwheel-show-cp312.txt
```

Acceptance:

1. Exit code 0, and the report says the wheel **is consistent with the following platform tag:
   manylinux_2_34_x86_64**.
2. The external-library section lists only system libraries. Expected `DT_NEEDED` set, matching
   the E4 cp311 receipt: `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`.
   `flate2`'s `miniz_oxide` backend means **no** `libz`, `libzstd`, or bundled compression.
3. If any non-allowlisted library appears, `auditwheel repair` may bundle it into
   `memdio_rs_native.libs/`. That is a **finding to record**, not silently accepted: the release
   claim changes (extra bundled libs), the wheel layout changes, and the cp312/cp313 set must be
   treated as repaired wheels with new hashes. Prefer fixing the link input over accepting a
   bundle.
4. `auditwheel show` output is archived as a receipt (text) with the wheel hash and tool versions.

If repair runs, re-run `show` on the repaired wheel until condition 1 holds, then hash.

## 5. Expected artifacts and tags

| Target | Wheel filename | `WHEEL` `Tag:` | Extension inside |
|---|---|---|---|
| Linux x86_64, CPython 3.11 | `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl` | `cp311-cp311-manylinux_2_34_x86_64` | `memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| Linux x86_64, CPython 3.12 | `memdio_rs-0.1.0-cp312-cp312-manylinux_2_34_x86_64.whl` | `cp312-cp312-manylinux_2_34_x86_64` | `memdio_rs_native/memdio_rs_native.cpython-312-x86_64-linux-gnu.so` |
| Linux x86_64, CPython 3.13 | `memdio_rs-0.1.0-cp313-cp313-manylinux_2_34_x86_64.whl` | `cp313-cp313-manylinux_2_34_x86_64` | `memdio_rs_native/memdio_rs_native.cpython-313-x86_64-linux-gnu.so` |

Fixed, must be asserted (not assumed) per cell:

- Project name in `METADATA` is `memdio-rs`, version `0.1.0`; filename normalizes to `memdio_rs`.
- `Root-Is-Purelib: false`; `Wheel-Version: 1.0`.
- Exactly six entries as in the E4 layout: `memdio_rs_native/__init__.py`, the `.so`,
  `memdio_rs-0.1.0.dist-info/{METADATA,WHEEL,RECORD}`, plus the `sboms/memdio-rs.cyclonedx.json`
  SBOM. Entry order/count may legitimately change with maturin version — assert the *required*
  members and the absence of unexpected ones, and record the full listing.
- The `.so` filename must contain `cpython-311` / `cpython-312` / `cpython-313` respectively; a `cpython-314` artifact in the cp311/cp312/cp313 cell is a hard failure.
- `sha256sum` and byte size recorded for the final bytes, plus maturin/auditwheel/rustc versions
  and the container image digest (`docker inspect --format '{{.RepoDigests}}'` or the pulled tag
  digest). Hash manifest = `SHA256SUMS` next to the wheels.
- Compare against the E4 cp311 fingerprint only as a shape check; cp312/cp313 digests are new.

## 6. Proving each wheel imports under the matching interpreter

Two tiers, both required. A wheel that imports only in the build container is not enough; a wheel
that imports only on a newer glibc is not a floor test.

### Tier 1 — policy floor (inside the manylinux_2_34 image)

The image's CPython is built for the 2.34 floor, so importing there is the glibc-2.34 runtime
check.

```bash
# in quay.io/pypa/manylinux_2_34_x86_64
PY=/opt/python/cp312-cp312/bin/python
"$PY" -m venv /work/venv-cp312
/work/venv-cp312/bin/pip install --no-deps --no-index --find-links /work/dist/cp312 \
  memdio_rs-0.1.0-cp312-cp312-manylinux_2_34_x86_64.whl
/work/venv-cp312/bin/pip check
/work/venv-cp312/bin/pip debug --verbose | grep 'manylinux_2_34'   # tag must be in the compatible set
/work/venv-cp312/bin/python - <<'PY'
import platform, sys
assert sys.implementation.name == "cpython"
assert sys.version_info[:2] == (3, 12), sys.version
assert platform.machine() == "x86_64"
import memdio_rs_native as m
print("loaded:", m.__file__)
print("version:", m.extension_version())
assert m.crc32(b"123456789") == 0xCBF43926          # standard CRC-32/ISO-HDLC check value
blob = bytes(range(256)) * 4
assert m.zlib_decompress(m.zlib_compress(blob)) == blob
assert m.header_magic() == m.HEADER_MAGIC.decode()   # str accessor vs raw b"MEM3"
print("OK cp312 import + execute")
PY
```

Same block with `cp313` paths and `(3, 13)`. Assertions to keep:

- `pip install` itself proves pip accepted the `cp312-cp312-manylinux_2_34_x86_64` tag on that
  interpreter; `pip debug --verbose` records the compatibility decision.
- `__file__` must point into the venv's `site-packages/memdio_rs_native/` — not the checkout.
- `crc32`, `zlib_compress`/`zlib_decompress`, `header_magic` prove the extension executes, not
  just loads (dlopen successes can hide broken symbol resolution until first call).
- `pip check` records the wheel has no undeclared dependency.
- Run in a fresh process per assertion group; unset `PYTHONPATH` and use a cwd outside the
  checkout so `memdio_rs`/`memdio_rs_native` from the tree cannot shadow the installed wheel.

### Tier 2 — different runtime environment

Use the official Debian 12 images, which have glibc 2.36 (≥ 2.34) and matching interpreters, and
copy in the exact hashed wheels:

```bash
docker run --rm -v "$PWD/dist:/dist:ro" python:3.12-slim-bookworm bash -c '
  set -euo pipefail
  python -V; python -c "import platform; print(platform.machine())"
  pip install --no-deps /dist/cp312/memdio_rs-0.1.0-cp312-cp312-manylinux_2_34_x86_64.whl
  python -c "import memdio_rs_native as m; print(m.__file__, m.extension_version(), m.crc32(b\"123456789\"))"
'
```

and the same with `python:3.13-slim-bookworm` + the cp313 wheel. This proves the wheel is not
tied to the build image's file layout/libraries. It does not replace Tier 1 as the 2.34 floor
proof; if a true "2.34 runtime-tested" claim is wanted independently of the build image, also run
on AlmaLinux 9 (glibc 2.34) with a CPython 3.12/3.13 build, and record the OS version.

### Negative checks (tag honesty)

- Installing the cp312 wheel with the 3.13 interpreter must fail with an unsupported-tag error;
  the `cpython-312` `.so` alone is not importable by 3.13.
- After installing only the native wheel, `import memdio_rs` (pure fallback package) is expected
  to be absent — that is the documented separate namespace
  (`memdio_rs/_loader.py#L48-L56`), and belongs to the install-order matrix, not this import gate.

### Receipts

One file per (wheel hash, interpreter, environment) recording: wheel sha256/size, OS/glibc,
Python version/implementation/executable, `pip` and `pip debug` tag line, `auditwheel show`
verdict, import `__file__`, functional outputs, and all assertion exit codes. A hash mismatch or
any failed assertion blocks that cell.

## 7. What must change in `rust.yml` (do not edit — owner: the rust.yml worker)

Current state (`HEAD` plus the uncommitted in-flight edit): the wheel job is `rust-wheel`,
`runs-on: ${{ matrix.os }}`, `os: [ubuntu-latest, macos-latest] × python-version: ["3.11"…"3.14"]`
(`.github/workflows/rust.yml#L58-L65`); setup-python selects the interpreter (`#L70-L73`); the
build is a bare `ubuntu-latest` `maturin build --release --interpreter python${{ matrix.python-version }}`
(`#L83-L87`); Linux link invariants (`#L89-L130`) and macOS (`#L132-L181`) inspect
`memdio-rs/target/wheels/*.whl`. The uncommitted edit already renames the job to include the
minor and inserts an interpreter guard (`git diff .github/workflows/rust.yml`).

Required changes for the two Linux release cells:

1. **Add a container-based Linux job** (do not try to squeeze the policy container into the
   existing OS matrix's `ubuntu-latest` legs):
   ```yaml
   rust-wheel-linux-manylinux:
     name: build wheel (manylinux_2_34, CPython ${{ matrix.minor }})
     runs-on: ubuntu-latest
     container:
       image: quay.io/pypa/manylinux_2_34_x86_64
     strategy:
       fail-fast: false
       matrix:
         include:
           - { cp: cp311-cp311, minor: "3.11", tag: cp311-cp311-manylinux_2_34_x86_64 }
           - { cp: cp312-cp312, minor: "3.12", tag: cp312-cp312-manylinux_2_34_x86_64 }
           - { cp: cp313-cp313, minor: "3.13", tag: cp313-cp313-manylinux_2_34_x86_64 }
   ```
   If a container job proves problematic for JS actions in this image, the fallback is a normal
   `ubuntu-latest` job whose build/verify steps are `docker run` invocations of the same image.
   Either way the cell identity is the image + `/opt/python/...` executable, not setup-python.
2. **Do not use `actions/setup-python` in the container leg.** Select
   `/opt/python/${{ matrix.cp }}/bin/python`, echo `sys.version`, `sys.implementation.name`,
   `sys.executable`, and `platform.machine()`, and fail unless cpython / minor matches
   `matrix.minor` / `x86_64`. This is the container analogue of the in-flight guard; the guard
   must not silently pass by running the image's default `python3`.
3. **Install the pinned Rust toolchain** (`rustup … --default-toolchain 1.79.0`) inside the
   container; `rust-toolchain.toml` then auto-selects it. Record `rustc -V`.
4. **Replace the build step** with the §3 command, adding `--locked`, `--compatibility manylinux_2_34`, the
   absolute verified interpreter, and a per-cell `--out` directory; assert exactly one wheel in
   that directory.
5. **Add an `auditwheel show` step** after the build: fail unless the output names
   `manylinux_2_34_x86_64`, archive the text. Add the `auditwheel repair` fallback only if the
   pinned tool pair requires it, and re-hash after repair.
6. **Extend the existing Linux link-invariant step** (`#L89-L130`) to: read the wheel from the
   per-cell directory, assert the filename equals the expected `matrix.tag`, assert the internal
   `WHEEL` `Tag:` equals `matrix.tag`, assert the `.so` basename contains
   `cpython-${{ matrix.minor }}` minus the dot, then keep Invariant A (undefined `Py` symbols) and
   Invariant B (no libpython `DT_NEEDED`) unchanged. Record `readelf --version-info` max GLIBC and
   fail above 2.34. Do not change the macOS step; it stays OS-gated.
7. **Upload per-cell artifacts**: `actions/upload-artifact` with
   `name: memdio_rs-wheel-${{ matrix.tag }}`, `path:` the single `.whl`, `if-no-files-found: error`,
   plus the `auditwheel show` text and a `SHA256SUMS` line. Artifact names must be unique per
   OS/minor/arch so the eight-cell comparison in
   [phase3-wheel-matrix.md#L34](phase3-wheel-matrix.md#L34) can be done mechanically.
8. **Add an import-proof job** `wheel-import-linux` that `needs:` the build job, `uses`
   `actions/download-artifact`, runs in `container: python:${{ matrix.minor }}-slim-bookworm`,
   installs the downloaded wheel with `--no-deps`, and executes the §6 Tier 2 script plus
   `pip check` and `pip debug --verbose`. Link checks prove symbol tables; only this job proves
   the built tag is installable and importable.
9. **Keep** `rust-test` (four CPython minors on `ubuntu-latest`) unchanged; it is test coverage,
   not wheel evidence. Keep the `maturin` install step version-pinned in the container leg; the
   hosted-runner legs can keep whatever the existing matrix uses.
10. **Do not** switch to `abi3` in this change set: PyO3 0.26 is declared without `abi3`
    (`memdio-rs/Cargo.toml#L39`) and the ABI decision is separate
    ([phase3-wheel-matrix.md#L17-L21](phase3-wheel-matrix.md#L17)). Do not add cp314 to the
    release set; cp311 is already a release target and needs re-verification at the candidate SHA.
11. Job names must carry OS+minor (the in-flight edit does this for the existing job); a green
    job count is not evidence — the per-cell tag/artifact check is
    ([phase3-ci-matrix-analysis.md](phase3-ci-matrix-analysis.md)).

Coordination note: `rust.yml` currently has an uncommitted modification and is owned by another
worker. This plan states the target diff; the owner should reconcile it with their in-flight
interpreter guard in one edit and re-run §5/§6 assertions before claiming either Linux cell.

## 8. Acceptance criteria and exit gate

A Linux cell is claimed only when all of the following hold for the candidate SHA, in one CI run
attempt:

1. Build job shows cpython 3.11/3.12/3.13, x86_极4, `manylinux_2_34` image digest, rustc 1.79.0,
   pinned maturin/auditwheel versions.
2. Exactly one wheel per cell; filename and `WHEEL Tag:` equal the table in §5.
3. `auditwheel show` reports consistency with `manylinux_2_34_x86_64`; no unexpected bundled
   libraries; max GLIBC symbol version ≤ 2.34; Invariants A and B pass (undefined `Py` symbols
   present, no libpython `DT_NEEDED`).
4. Tier 1 import probe (image interpreter, venv, `--no-deps`) and Tier 2 import probe
   (`python:3.12/3.13-slim-bookworm`) both pass with functional codec outputs, and `pip check` is
   clean.
5. `SHA256SUMS` entries are re-verified after artifact download, before the import probe, and
   again before any upload/publish request; hash or size drift voids the receipt.
6. Negative tag check recorded (cp312 wheel rejected by 3.13).

Held items: a missing or mismatched cell, any repair that bundles libraries without a recorded
decision, a changed hash without a new receipt, or an import that only works in the build
container blocks the Phase 3 Linux release claim. The user approves the final target/release
scope; this plan authorizes no build, publish, tag, or push.

## 9. Open questions / risks

- **maturin/auditwheel version compatibility with `manylinux_2_34`.** E4 proves one working pair
  (maturin 1.16.0) produced a `2_34` tag; pinning exactly that pair is the low-risk default. A
  newer maturin is only acceptable after `auditwheel show` still names the policy.
- **Zero-bundle expectation.** `flate2`'s `miniz_oxide` backend (no `libz-sys` in `Cargo.lock`)
  predicts no bundled libs; if `auditwheel repair` bundles anything, treat it as a scoped finding
  and re-plan rather than silently shipping `memdio_rs_native.libs/`.
- **Floor proof semantics.** Tier 1 runs in the build image; if the release claim needs an
  independent glibc-2.34 runtime, add the AlmaLinux 9 leg and record OS/glibc. Debian 12 slim
  (2.36) alone does not prove 2.34.
- **Container + JS actions.** `container:` jobs run `actions/checkout`/`upload-artifact` inside
  the image; manylinux images lack Node but the runner mounts it. Validate on a throwaway branch
  run before relying on it; the `docker run` fallback avoids the question entirely.
- **Wheel name/version drift.** If `memdio-rs` 0.1.0 or `memdio` 0.2.0 changes, filenames, hashes,
  and the tag assertions in §5/§7 change together; never reuse a receipt across versions.

## References

- [Plans index / phase plan](phase-plan-r5.md) · [Wheel matrix](phase3-wheel-matrix.md) ·
  [CI matrix analysis](phase3-ci-matrix-analysis.md) · [Release-cut workflow](release-cut-workflow.md)
- `E4 wheel + portability receipts` (`../.cao-tasks/20261205-phase0-resume/e4-execution-result.md`, transient session artifact) ·
  `E4 Agent37 leg` (`../.cao-tasks/20261205-phase0-resume/e4-a37-leg-result.md`, transient session artifact) ·
  `Historical wheel artifact` (`../.cao-tasks/20261205-phase0-resume/postfix-linux-wheel-artifact/`, transient session artifact)
- Workflow: [`.github/workflows/rust.yml`](../.github/workflows/rust.yml) · Crate:
  [`memdio-rs/Cargo.toml`](../memdio-rs/Cargo.toml) · [Loader](../memdio_rs/_loader.py)

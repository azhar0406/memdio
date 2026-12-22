# Phase 3 Install-Matrix Test Plan (D-9)

**Status:** Planning only. No implementation; read-only specification of post-build verification per target. This task did not build, install, or run anything on a remote host or in CI. Output: plans/phase3-install-matrix-test-plan.md.

**Authorization Notice:** All wheel builds, CI workflow execution, remote host access, and Agent37 instance creation are NOT authorized by this document. Any execution or deployment steps require Phase 3 approval and explicit user authorization. Runbooks referenced in this document are for documentation only; read-only inspection is permitted without authorization, but creating, starting, or deleting instances is not.

## Overview

This document defines the post-build verification matrix for each release target established in Phase 3. The install-matrix tests verify that memdio's Rust extension (distributed as a separate `memdio_rs_native` wheel) can be installed alongside or instead of the pure-Python `memdio` package (which includes the `memdio_rs` fallback), that both installation orders work correctly, and that graceful fallback to the pure-Python implementation occurs when the native extension is absent or uninstalled.

**Key design principle enforced by the loader:** The native extension (`memdio_rs_native`) and the pure-Python fallback (`memdio_rs`) live in separate top-level namespaces. This means they can be co-installed without name collisions, and the native wheel is optional—memdio always has a working Python fallback. The loader (`memdio_rs._loader`) chooses between them based on:
1. Whether `memdio_rs_native` is importable
2. Whether `MEMDIO_USE_RUST=1` is set (opt-in)
3. Whether the native codec passes a round-trip self-check

**Scope:** Define the test files, functions, and commands. Do NOT create them yet. This is a planning document for the executors to implement.

## Proposed Release Targets

**Supervisor Decision (Phase 3 release matrix): Release artifacts = 6 native wheels + 1 pure Python wheel = 7 total artifacts. CI testing cells = 8 (4 minors × 2 OS); cp314 wheels are for CI buildability only and are NOT release wheels. CPython 3.14 ships the pure-Python fallback only.**

| Platform | Architecture | CPython | Expected wheel tag | Role | Status |
|----------|--------------|---------|-------------------|------|--------|
| Linux | x86_64 | 3.11 | `cp311-cp311-manylinux_2_34_x86_64` | **RELEASE** | E4 wheel recorded; authoritative SHA256 `1becd96c...` (manifest); 11fbf171... superseded. Re-verify Phase 3 candidate. |
| Linux | x86_64 | 3.12 | `cp312-cp312-manylinux_2_34_x86_64` | **RELEASE** | E4 wheel recorded; re-verify candidate |
| Linux | x86_64 | 3.13 | `cp313-cp313-manylinux_2_34_x86_64` | **RELEASE** | E4 wheel recorded; re-verify candidate |
| Linux | x86_64 | 3.14 | `cp314-cp314-manylinux_2_34_x86_64` | CI buildability only | CI builds successfully; NOT a release wheel. Pure-Python fallback ships for 3.14. |
| macOS | arm64 | 3.11 | `cp311-cp311-macosx_11_0_arm64` | **RELEASE** | CI builds successfully; verify candidate |
| macOS | arm64 | 3.12 | `cp312-cp312-macosx_11_0_arm64` | **RELEASE** | E4 wheel recorded; re-verify candidate |
| macOS | arm64 | 3.13 | `cp313-cp313-macosx_11_0_arm64` | **RELEASE** | CI builds successfully; verify candidate |
| macOS | arm64 | 3.14 | `cp314-cp314-macosx_11_0_arm64` | CI buildability only | CI builds successfully; NOT a release wheel. Pure-Python fallback ships for 3.14. |
| All platforms | - | 3.11–3.14 | `py3-none-any` (pure Python companion) | **RELEASE** | E4 wheel recorded; verify with candidates |

**Release artifacts (7 total):** 6 native wheels (Linux 3.11/3.12/3.13, macOS 3.11/3.12/3.13) + 1 pure Python wheel. All release wheels require install-matrix verification.

**CI testing cells (8 total):** 4 CPython minors (3.11, 3.12, 3.13, 3.14) × 2 OS (Linux, macOS). The two cp314 cells verify CI buildability but do not produce release wheels; CPython 3.14 users receive only the pure-Python fallback.

**Testing requirement:** Minimum 12 fresh environments (2 scenarios × 6 native release targets). Each environment tests both install orders (pure → native, native → pure), plus uninstall verification. The two cp314 CI cells require runtime verification of pure-Python fallback behavior only (no native wheel to install).

## Installation Scenarios Per Target

**Authorization Required:** For each native target wheel, the following execution steps require Phase 3 approval and explicit user authorization. Docker container use, remote host access, and CI workflow execution are not authorized by this planning document.

For each native target wheel, execute two installation orders in separate fresh virtual environments:

### Scenario A: Pure wheel → Native wheel

| Step | Action | Expected backend state |
|------|--------|------------------------|
| 1 | Install pure wheel `memdio-0.2.0-py3-none-any.whl` | `backend() == "python-fallback"`, `using_rust() == False`, `fallback_reason()` indicates "No module named 'memdio_rs_native'" |
| 2 | Verify fallback mode: codec roundtrip works | `memdio_rs.decode(memdio_rs.encode("ASCII test")) == "ASCII test"` and same for Unicode "café ☕ 123" |
| 3 | Install native wheel (e.g., `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`) | `backend() == "python-fallback"` (default unchanged), `using_rust() == False` |
| 4 | Verify opt-in activation: `MEMDIO_USE_RUST=1 python | `backend() == "rust"`, `using_rust() == True`, `fallback_reason() == None` |
| 5 | Verify native codec roundtrip | Same ASCII/Unicode roundtrip passes; CRC32/zlib/ECC functions produce expected outputs |
| 6 | Uninstall native wheel: `pip uninstall -y memdio-rs` | Gracefully reverts to Python fallback; `backend() == "python-fallback"`, `fallback_reason()` indicates missing `memdio_rs_native` |
| 7 | Verify fallback still works | Roundtrip passes; no crashes; no import errors |

### Scenario B: Native wheel → Pure wheel

| Step | Action | Expected backend state |
|------|--------|------------------------|
| 1 | Install native wheel only | `memdio_rs._loader` unavailable until dependencies installed; install succeeds |
| 2 | Install pure wheel (which brings in numpy, etc.) | `backend() == "python-fallback"` (opt-in not set), `using_rust() == False` |
| 3 | Verify opt-in activation: `MEMDIO_USE_RUST=1 python` | `backend() == "rust"`, `using_rust() == True` |
| 4 | Verify functional parity with Scenario A step 5 | Same results as Scenario A |
| 5 | Uninstall native wheel: `pip uninstall -y memdio-rs` | Same graceful fallback as Scenario A step 6 |

**Key assertion:** Both orders produce identical backend selection and behavior. No order-dependency exists. The default (opt-in unset) is always Python fallback, regardless of whether the native wheel is installed.

## Test Coverage Requirements

### 1. Fresh Environment Isolation

Each test environment must:
- Be created as a clean virtual environment (`python -m venv <path>`)
- Start with no memdio packages installed
- Have `PYTHONPATH` unset to avoid shadowing source tree
- Use a working directory outside the memdio checkout (e.g., `/tmp/phase3_target_test_<site>`)

Dependency installation: The pure wheel declares its runtime dependencies in `pyproject.toml`. Installing the pure wheel first automatically pulls in numpy, scipy, soundfile, etc. When installing native first, the subsequent pure wheel install supplies those dependencies.

### 2. Module Namespace Coexistence

Verify that both packages are importable when both wheels are installed:
- `import memdio_rs` succeeds (pure fallback)
- `import memdio_rs_native` succeeds (native extension, when installed)
- The two have separate `__name__` and `__file__` paths
- No `ImportError` due to namespace collision

### 3. Backend Selection Probes

At each checkpoint (fresh install, after both installs, with opt-in, after uninstall), probe:

```python
import memdio_rs._loader as loader

# Diagnostic probes
backend = loader.backend()
using_rust = loader.using_rust()
fallback_reason = loader.fallback_reason()

# Expected assertions
assert backend in ("rust", "python-fallback")
assert isinstance(using_rust, bool)
assert (fallback_reason is None) or (isinstance(fallback_reason, str) and fallback_reason)

# When Rust is active, verify native symbols are used
if using_rust:
    assert loader.encode.__module__.startswith("memdio_rs_native")
else:
    assert loader.encode.__module__.startswith("memdio_rs")
```

Use a fresh Python process for each probe to avoid module cache masking backend changes.

### 4. Codec Functional Verification

#### 4.1 Full Pipeline Round-trip

Test both ASCII and Unicode text:

```python
import memdio_rs

samples = [
    "ASCII test string with numbers 12345",
    "café ☕ Unicode emoji 🌍 日本語",
]

for sample in samples:
    signal = memdio_rs.encode(sample)
    decoded = memdio_rs.decode(signal)
    assert decoded == sample, f"Round-trip failed for: {sample}"
    print(f"OK: {sample[:30]}...")
```

#### 4.2 Individual Codec Components

```python
import memdio_rs
import zlib

# CRC32: Must match Python's zlib.crc32 (mask applied)
test_data = b"MEM3 header payload"
assert memdio_rs.crc32(test_data) == (zlib.crc32(test_data) & 0xFFFFFFFF)

# Zlib round-trip
original = b"compress this data " * 50
compressed = memdio_rs.zlib_compress(original)
assert memdio_rs.zlib_decompress(compressed) == original
assert len(compressed) < len(original)  # Compression reduces size

# ECC encode/decode (RS(255, 223) with 32 parity symbols)
payload = b"0123456789" * 30  # 300 bytes -> 2 chunks (223 + 77)
encoded = memdio_rs.ecc_encode(payload)
# Expected: full_chunk=255, short_final_chunk=77+32=109, total=364
assert len(encoded) == 364
decoded = memdio_rs.ecc_decode(encoded)
assert decoded == payload
```

#### 4.3 Constants and Configuration

```python
import memdio_rs

# Header magic and size
assert memdio_rs.header_magic() == "MEM3"
assert memdio_rs.HEADER_SIZE == 13  # struct.calcsize("<4sBII")

# Audio encoding constants
assert memdio_rs.SAMPLE_RATE == 48000
assert memdio_rs.SEGMENT_LENGTH == 960  # 48k * 0.02s per byte
```

### 5. Fallback Graceful Degradation

After uninstalling the native wheel, verify:

- `import memdio_rs` still succeeds (pure fallback remains)
- `backend() == "python-fallback"`
- `fallback_reason()` honestly reports `"No module named 'memdio_rs_native'"` or equivalent
- All codec round-trips still pass (fallback is byte-identical to Rust where defined)
- No `ModuleNotFoundError`, `ImportError`, or crashes

## Test Files to Add

### File 1: `tests/test_install_matrix.py`

Purpose: End-to-end install-order and fallback tests per target. Uses parametrization over the target wheel set and installation orders.

**Authorization Required:** Implementing and running these tests requires Phase 3 approval. Test execution in CI, remote execution, or use of Agent37 instances is NOT authorized by this planning document. Local execution in fresh virtual environments requires explicit user authorization.

Key test functions (names tentative; finalize during implementation):

```python
"""Install-matrix verification for memdio native extension.

Tests per-target wheel installation in both orders (pure→native, native→pure),
plus graceful fallback on uninstall. Requires pre-built wheel files and fresh
virtual environments. This file is read-only planning; implement separately.
"""

import subprocess
import sys
import tempfile
from pathlib import Path
import pytest

# Parametrization: (target_wheel_filename, cpython_version, platform_tag)
TARGET_WHEELS = [
    ("memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl", "3.11", "linux-x86_64"),
    ("memdio_rs-0.1.0-cp312-cp312-manylinux_2_34_x86_64.whl", "3.12", "linux-x86_64"),
    ("memdio_rs-0.1.0-cp313-cp313-manylinux_2_34_x86_64.whl", "3.13", "linux-x86_64"),
    ("memdio_rs-0.1.0-cp311-cp311-macosx_11_0_arm64.whl", "3.11", "macos-arm64"),
    ("memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl", "3.12", "macos-arm64"),
    ("memdio_rs-0.1.0-cp313-cp313-macosx_11_0_arm64.whl", "3.13", "macos-arm64"),
]

PURE_WHEEL = "memdio-0.2.0-py3-none-any.whl"

PURE_WHEEL = "memdio-0.2.0-py3-none-any.whl"

def _create_fresh_venv(python_exe, venv_dir):
    """Create a clean virtual environment for testing."""
    subprocess.run([python_exe, "-m", "venv", str(venv_dir)], check=True)
    return Path(venv_dir) / "bin" / "python"

def _pip_install(venv_python, wheel_path):
    """Install a wheel into the venv, return stdout/stderr."""
    result = subprocess.run(
        [venv_python, "-m", "pip", "install", "-q", str(wheel_path)],
        capture_output=True, text=True, check=True
    )
    return result.stdout, result.stderr

def _probe_backend(venv_python, env_vars=None):
    """Run a fresh Python process to probe backend state."""
    code = """
import sys; sys.path.insert(0, 'lib/python*/site-packages')
import memdio_rs._loader as L
print(f"backend={L.backend()}")
print(f"using_rust={L.using_rust()}")
print(f"fallback_reason={L.fallback_reason()}")
"""
    env = dict(os.environ)
    if env_vars:
        env.update(env_vars)
    result = subprocess.run(
        [venv_python, "-c", code],
        capture_output=True, text=True, check=True, env=env
    )
    return result.stdout.strip()


# Test 1: Pure → Native order, full lifecycle
@pytest.mark.parametrize("wheel_file,python_ver,platform_tag", TARGET_WHEELS)
def test_scenario_pure_then_native(wheel_file, python_ver, platform_tag):
    """Scenario A: Install pure wheel first, then native wheel.
    Verify fallback, opt-in activation, and graceful degradation on uninstall.
    """
    pytest.skip("Not implemented yet - planning phase only")
    # Steps:
    # 1. Create fresh venv
    # 2. Install pure wheel
    # 3. Probe backend: expect python-fallback
    # 4. Verify fallback codec roundtrip
    # 5. Install native wheel
    # 6. Probe backend: still python-fallback (no opt-in)
    # 7. Probe with MEMDIO_USE_RUST=1: expect rust
    # 8. Verify native codec roundtrip
    # 9. Uninstall native wheel
    # 10. Probe backend: revert to python-fallback
    # 11. Verify fallback still works
    pass


# Test 2: Native → Pure order, full lifecycle
@pytest.mark.parametrize("wheel_file,python_ver,platform_tag", TARGET_WHEELS)
def test_scenario_native_then_pure(wheel_file, python_ver, platform_tag):
    """Scenario B: Install native wheel first, then pure wheel.
    Verify identical behavior to Scenario A (no order-dependency).
    """
    pytest.skip("Not implemented yet - planning phase only")
    # Same steps as scenario A, but install order reversed
    # Expect identical backend selection and functional results
    pass


# Test 3: Namespace coexistence
@pytest.mark.parametrize("wheel_file,python_ver,platform_tag", TARGET_WHEELS)
def test_namespace_coexistence(wheel_file, python_ver, platform_tag):
    """Verify memdio_rs (fallback) and memdio_rs_native (extension) coexist
    as separate packages when both wheels are installed.
    """
    pytest.skip("Not implemented yet - planning phase only")
    # 1. Install both wheels
    # 2. Import both modules without error
    # 3. assert memdio_rs.__name__ != memdio_rs_native.__name__
    # 4. assert separate __file__ paths
    pass


# Test 4: Fallback-only behavior (native never installed)
def test_fallback_only_behavior():
    """Verify memdio works with only the pure wheel installed.
    The fallback should be the default and fully functional.
    """
    pytest.skip("Not implemented yet - planning phase only")
    # 1. Create venv, install pure wheel only
    # 2. Probe backend: python-fallback
    # 3. Run full codec verification (roundtrip, CRC32, zlib, ECC)
    # 4. No crashes, no import errors
    pass
```

### File 2: `tests/test_install_matrix_utils.py` (optional helper module)

Purpose: Shared utilities for install-matrix testing. Not a test file itself.

```python
"""Utility functions for install-matrix testing.

Provides helpers for venv management, wheel installation, backend probing,
and codec verification. These are reused across install-matrix test scenarios.
"""

import subprocess
import sys
import os
from pathlib import Path
from typing import Tuple, Optional


def create_fresh_venv(python_exe: str, venv_dir: Path) -> Path:
    """Create a clean virtual environment at venv_dir.
    Returns the path to the venv's Python executable.
    """
    subprocess.run([python_exe, "-m", "venv", str(venv_dir)], check=True)
    bin_dir = venv_dir / "bin" if os.name != "nt" else venv_dir / "Scripts"
    return bin_dir / "python"


def pip_install(venv_python: Path, wheel_path: Path, quiet: bool = True) -> Tuple[str, str]:
    """Install wheel_path into the venv.
    Returns (stdout, stderr). Raises on failure.
    """
    cmd = [str(venv_python), "-m", "pip", "install"]
    if quiet:
        cmd.append("-q")
    cmd.append(str(wheel_path))
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return result.stdout, result.stderr


def pip_uninstall(venv_python: Path, package_name: str) -> None:
    """Uninstall package from venv. Silently ignores if not present."""
    cmd = [str(venv_python), "-m", "pip", "uninstall", "-y", package_name]
    subprocess.run(cmd, capture_output=True, check=False)


def probe_backend(venv_python: Path, env_vars: Optional[dict] = None) -> dict:
    """Probe backend state in a fresh Python process.
    Returns dict with keys: backend, using_rust, fallback_reason.
    """
    code = """
import sys, os
sys.path.insert(0, 'lib/python' + ('3.' + str(sys.version_info[1])) + '/site-packages')
import memdio_rs._loader as L
print(f"backend={L.backend()}")
print(f"using_rust={L.using_rust()}")
print(f"fallback_reason={L.fallback_reason()}")
"""
    env = dict(os.environ)
    if env_vars:
        env.update(env_vars)
    result = subprocess.run(
        [str(venv_python), "-c", code],
        capture_output=True, text=True, check=True, env=env
    )
    output = result.stdout.strip()
    parsed = {}
    for line in output.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            parsed[key] = value
    return parsed


def codec_roundtrip(venv_python: Path, text: str) -> bool:
    """Test memdio_rs codec round-trip in the venv.
    Returns True if decoded == text, raises on failure.
    """
    code = f"""
import sys
sys.path.insert(0, 'lib/python' + ('3.' + str(sys.version_info[1])) + '/site-packages')
import memdio_rs
decoded = memdio_rs.decode(memdio_rs.encode({repr(text)}))
assert decoded == {repr(text)}, f"Round-trip failed: {{repr(decoded)}} != {{repr(text)}}"
print("OK")
"""
    result = subprocess.run(
        [str(venv_python), "-c", code],
        capture_output=True, text=True, check=True
    )
    return "OK" in result.stdout


def verify_fallback_functional(venv_python: Path) -> dict:
    """Run comprehensive codec verification (CRC32, zlib, ECC, roundtrip).
    Returns dict with test results: crc32_ok, zlib_ok, ecc_ok, roundtrip_ok.
    """
    code = """
import sys; sys.path.insert(0, 'lib/python' + ('3.' + str(sys.version_info[1])) + '/site-packages')
import memdio_rs
import zlib

# CRC32
crc32_ok = memdio_rs.crc32(b"MEM3") == (zlib.crc32(b"MEM3") & 0xFFFFFFFF)

# Zlib roundtrip
data = b"test " * 50
zlib_ok = memdio_rs.zlib_decompress(memdio_rs.zlib_compress(data)) == data

# ECC roundtrip
payload = b"0123456789" * 30  # 300 bytes
encoded = memdio_rs.ecc_encode(payload)
ecc_ok = len(encoded) == 364 and memdio_rs.ecc_decode(encoded) == payload

# Full pipeline
roundtrip_ok = memdio_rs.decode(memdio_rs.encode("café ☕ 123")) == "café ☕ 123"

print(f"crc32_ok={crc32_ok}")
print(f"zlib_ok={zlib_ok}")
print(f"ecc_ok={ecc_ok}")
print(f"roundtrip_ok={roundtrip_ok}")
"""
    result = subprocess.run(
        [str(venv_python), "-c", code],
        capture_output=True, text=True, check=True
    )
    parsed = {}
    for line in result.stdout.strip().splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            parsed[key] = value == "True"
    return parsed


def get_installed_packages(venv_python: Path) -> list:
    """Return list of installed package names in the venv."""
    result = subprocess.run(
        [str(venv_python), "-m", "pip", "list", "--format=freeze"],
        capture_output=True, text=True, check=True
    )
    packages = []
    for line in result.stdout.strip().splitlines():
        if "==" in line:
            packages.append(line.split("==", 1)[0])
    return packages
```

### Integration with Existing Tests

The install-matrix tests complement and extend the existing test suite:

- **`tests/test_rust_extension.py`**: Tests the Rust codec functions (CRC32, zlib, ECC, encode/decode) against known outputs. These tests run in the current environment (not across install orders).
- **`tests/test_rust_loader_optin.py`**: Tests the loader's opt-in/fallback logic by reloading the module under different `MEMDIO_USE_RUST` environment settings within a single environment. These do not verify actual pip install/uninstall behavior.
- **`tests/test_install_matrix.py`** (to be added): Tests the complete installation lifecycle—fresh venvs, both install orders, pip operations, and graceful uninstall fallback. This is the Phase 3 deliverable.

## Installation Commands Per Target

### Per-Target Command Sequence (Scenario A)

Replace `TARGET_WHEEL` and `PYTHON_VER` with actual values per test run.

```bash
# Setup: create fresh venv
python${PYTHON_VER} -m venv /tmp/phase3_${TARGET}_scenario_a
cd /tmp/phase3_${TARGET}_scenario_a
source bin/activate  # or use bin/python directly on non-shell runners

# Install pure wheel
pip install -q /path/to/memdio-0.2.0-py3-none-any.whl

# Probe backend (expect python-fallback)
bin/python -c "
import sys
sys.path.insert(0, 'lib/python${PYTHON_VER}/site-packages')
import memdio_rs._loader as L
print('backend:', L.backend())
print('using_rust:', L.using_rust())
print('fallback_reason:', L.fallback_reason())
"
# Expected: backend: python-fallback, using_rust: False, fallback_reason: No module named 'memdio_rs_native'

# Verify fallback roundtrip
bin/python -c "
import sys
sys.path.insert(0, 'lib/python${PYTHON_VER}/site-packages')
import memdio_rs
assert memdio_rs.decode(memdio_rs.encode('ASCII test')) == 'ASCII test'
assert memdio_rs.decode(memdio_rs.encode('café ☕ 123')) == 'café ☕ 123'
print('fallback roundtrip OK')
"

# Install native wheel
pip install -q /path/to/${TARGET_WHEEL}

# Probe backend (still python-fallback without opt-in)
bin/python -c "
import sys
sys.path.insert(0, 'lib/python${PYTHON_VER}/site-packages')
import memdio_rs._loader as L
print('backend:', L.backend())
print('using_rust:', L.using_rust())
"
# Expected: backend: python-fallback, using_rust: False

# Probe with opt-in (expect rust)
MEMDIO_USE_RUST=1 bin/python -c "
import sys
sys.path.insert(0, 'lib/python${PYTHON_VER}/site-packages')
import memdio_rs._loader as L
print('backend:', L.backend())
print('using_rust:', L.using_rust())
print('fallback_reason:', L.fallback_reason())
"
# Expected: backend: rust, using_rust: True, fallback_reason: None

# Verify native roundtrip
MEMDIO_USE_RUST=1 bin/python -c "
import sys
sys.path.insert(0, 'lib/python${PYTHON_VER}/site-packages')
import memdio_rs
import zlib

# Full pipeline
assert memdio_rs.decode(memdio_rs.encode('native test')) == 'native test'

# CRC32 matches Python
assert memdio_rs.crc32(b'MEM3') == (zlib.crc32(b'MEM3') & 0xFFFFFFFF)

# Zlib roundtrip
data = b'compress test' * 100
assert memdio_rs.zlib_decompress(memdio_rs.zlib_compress(data)) == data

# ECC roundtrip (300 bytes -> 364 bytes encoded)
payload = b'0123456789' * 30
encoded = memdio_rs.ecc_encode(payload)
assert len(encoded) == 364
assert memdio_rs.ecc_decode(encoded) == payload

print('native verification OK')
"

# Uninstall native wheel
pip uninstall -y memdio-rs

# Probe backend (revert to python-fallback)
bin/python -c "
import sys
sys.path.insert(0, 'lib/python${PYTHON_VER}/site-packages')
import memdio_rs._loader as L
print('backend:', L.backend())
print('using_rust:', L.using_rust())
print('fallback_reason:', L.fallback_reason())
"
# Expected: backend: python-fallback, using_rust: False, fallback_reason: No module named 'memdio_rs_native'

# Verify fallback still works
bin/python -c "
import sys
sys.path.insert(0, 'lib/python${PYTHON_VER}/site-packages')
import memdio_rs
assert memdio_rs.decode(memdio_rs.encode('test')) == 'test'
print('fallback still OK')
"

# Teardown
deactivate
rm -rf /tmp/phase3_${TARGET}_scenario_a
```

### Per-Target Command Sequence (Scenario B)

```bash
# Setup: create fresh venv
python${PYTHON_VER} -m venv /tmp/phase3_${TARGET}_scenario_b
cd /tmp/phase3_${TARGET}_scenario_b

# Install native wheel first (may have missing deps until pure wheel)
pip install -q /path/to/${TARGET_WHEEL}

# Install pure wheel (brings in numpy, etc.)
pip install -q /path/to/memdio-0.2.0-py3-none-any.whl

# From here: same probes as Scenario A steps 4-7
# Expected identical results to Scenario A

# Uninstall and verify fallback (same as Scenario A steps 8-9)

# Teardown
rm -rf /tmp/phase3_${TARGET}_scenario_b
```

## Install Receipt Format

After each target's test run, record an install receipt keyed by:

- OS/architecture: `linux-x86_64`, `macos-arm64`
- CPython version: `3.11`, `3.12`, `3.13`
- Installation order: `pure-then-native`, `native-then-pure`
- Pure wheel SHA256 and filename
- Native wheel SHA256 and filename

Receipt structure (JSON):

```json
{
  "test_id": "phase3-install-matrix-<os>-<arch>-cp<major><minor>-<order>",
  "timestamp": "2026-12-12T<T>Z",
  "target": {
    "os": "linux" | "macos",
    "arch": "x86_64" | "arm64",
    "python": "3.11" | "3.12" | "3.13",
    "wheel_tag": "cp311-cp311-manylinux_2_34_x86_64.whl"
  },
  "wheels": {
    "pure": {
      "filename": "memdio-0.2.0-py3-none-any.whl",
      "sha256": "<hash>",
      "bytes": 61538
    },
    "native": {
      "filename": "memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl",
      "sha256": "<hash>",
      "bytes": 329668
    }
  },
  "results": {
    "order": "pure-then-native" | "native-then-pure",
    "step_pure_install": {
      "backend": "python-fallback",
      "using_rust": false,
      "fallback_reason": "No module named 'memdio_rs_native'",
      "roundtrip_pass": true,
      "crc32_match": true,
      "zlib_roundtrip": true,
      "ecc_roundtrip": true
    },
    "step_native_install_no_optin": {
      "backend": "python-fallback",
      "using_rust": false,
      "fallback_reason": "opt-in disabled (MEMDIO_USE_RUST not set)"
    },
    "step_native_install_with_optin": {
      "backend": "rust",
      "using_rust": true,
      "fallback_reason": null,
      "roundtrip_pass": true,
      "crc32_match": true,
      "zlib_roundtrip": true,
      "ecc_roundtrip": true
    },
    "step_native_uninstall": {
      "backend": "python-fallback",
      "using_rust": false,
      "fallback_reason": "No module named 'memdio_rs_native'",
      "roundtrip_pass": true,
      "no_crashes": true,
      "no_import_errors": true
    }
  },
  "environment": {
    "python_implementation": "CPython",
    "python_full_version": "<e.g., 3.11.11>",
    "os_version": "<e.g., Debian 12 / macOS 14.x>",
    "pip_version": "<version from pip --version>",
    "vcs_checkout_sha": "<optional: if testing in fresh checkout>"
  }
}
```

Store receipts under `.cao-tasks/20261205-phase0-resume/phase3-install-receipts/` or a similar location.

## Known Issues and Historical Observations

### ECC Short-Chunk Parity Issue

Historical Phase 0 evidence (`e4-execution-result.md`) observed an ECC short-chunk behavior difference between the Rust codec and the Python `reedsolo` library:

- Rust / pure-Python fallback implementation: Short final chunks (not padded to `RS_DATA_SIZE` = 223 bytes) produce `len(chunk) + RS_NSYM` encoded blocks.
- `reedsolo.RSCodec(32)` on some versions: May pad short final chunks or treat them differently.

If reproduced during install-matrix verification, document this as a **separate parity issue**, not a failure of the install-matrix tests. The install-matrix tests verify that **the same Python code (numpy + reedsolo Re implementation in `memdio_rs/__init__.py`)** is used consistently, whether via fallback or via the Rust extension which mirrors that logic. Byte-identity between the pure-Python fallback and the Rust extension is the invariant; reedsolo crate behavior is out-of-scope.

### Wheel Naming Convention

The existing wheels use the package name `memdio-rs` (with hyphen) for the native extension distribution, but the import is `memdio_rs_native` (with underscore, no hyphen). This is correct: pip package names can differ from import names. The distribution name is `memdio-rs`; the Python package installed into site-packages is `memdio_rs_native`. Verify this in install receipts: `pip show memdio-rs` should show the distribution, and `import memdio_rs_native` should succeed when installed.

### Release vs. CI Buildability Policy

**Release artifacts (7 total):** 6 native wheels + 1 pure Python wheel. Native wheels ship for CPython 3.11, 3.12, and 3.13 on both Linux x86_64 and macOS arm64. CPython 3.14 users receive only the pure-Python fallback; no cp314 native wheel is released.

**CI testing cells (8 total):** 4 CPython minors (3.11, 3.12, 3.13, 3.14) × 2 OS (Linux, macOS). The two cp314 cells verify CI buildability and runtime behavior of the pure-Python fallback on 3.14, but do not produce release artifacts.

**Python Version Floor:** The pure wheel declares `requires-python = ">=3.11"` in `pyproject.toml`. Phase 3 release targets: Linux x86_64 (3.11, 3.12, 3.13) and macOS arm64 (3.11, 3.12, 3.13). All 6 native release wheels now build successfully in CI and require install-matrix verification.

## Exit Criteria

Phase 3 install-matrix testing is complete when:

1. **All six native release targets** have receipts for both installation orders (pure→native and native→pure)
2. **Each receipt** demonstrates:
   - Python fallback works with only the pure wheel
   - Native extension activates with `MEMDIO_USE_RUST=1` and passes self-check
   - Both backends pass codec verification (roundtrip, CRC32, zlib, ECC)
   - Graceful fallback after uninstall (no crashes)
3. **Both orders** produce identical backend selection and functional results
4. **Installation receipts** are recorded with SHA256 hashes for all wheels
5. **No unexplained crashes, import errors, or order-dependencies**

Any blocked target (missing wheel, failed install, failed verification, or missing receipt) must be reported and remedied before Phase 3 can proceed.

## Next Steps (for Executors)

**Authorization Required:** All execution steps below require Phase 3 approval and explicit user authorization. Wheel builds, CI workflow execution, remote access, or Agent37 instance creation are NOT authorized by this planning document.

1. Implement `tests/test_install_matrix.py` with the parametrized scenarios defined above.
2. Implement `tests/test_install_matrix_utils.py` (optional, for code reuse).
3. Populate `TARGET_WHEELS` with actual wheel file paths from the build artifacts (requires Phase 3 approval for building wheels from frozen source).
4. Run install-matrix tests for each target, collecting receipts (requires explicit user authorization for CI workflow execution or local test execution).
5. Aggregate receipts and verify exit criteria.
6. Report any issues: missing wheels, failed installs, backend selection problems, or inconsistent fallback behavior.

---

**References:**
- Phase 3 wheel matrix: `plans/phase3-wheel-matrix.md`
- Loader implementation: `memdio_rs/_loader.py`
- Pure-Python fallback: `memdio_rs/__init__.py`
- Existing codec tests: `tests/test_rust_extension.py`
- Existing loader opt-in tests: `tests/test_rust_loader_optin.py`
- Historical install evidence: `.cao-tasks/20261205-phase0-resume/distribution-followup-result.md`

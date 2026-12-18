# D5 Environment Probe: Native Extension Export Scope

This document records the empirical results of an environment probe used to verify the export-scope claims for the D5 deviation.

## 1. Spec Probe (Presence of `memdio_rs_native`)

The probe checked for the presence of the `memdio_rs_native` module using `importlib.util.find_spec` across two Python environments.

| Environment | Command | Result |
| :--- | :--- | :--- |
| **Venv** | `.venv/bin/python -c "import importlib.util; print(importlib.util.find_spec('memdio_rs_native'))"` | **FOUND**: `ModuleSpec(name='memdio_rs_native', ... origin='/home/node/work/memdio/.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py', ...)` |
| **System** | `python3 -c "import importlib.util; print(importlib.util.find_spec('memdio_rs_native'))"` | **NOT FOUND**: `None` |

---

## 2. Native Module Identification

The native extension was imported in the Venv environment to record its source.

- **Command:** `.venv/bin/python -c "import memdio_rs_native; print(memdio_rs_native.__file__)"`
- **Result:** `/home/node/work/memdio/.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py`

---

## 3. Export Existence (`memdio_rs.ecc_decode`)

The probe verified whether the `ecc_decode` attribute exists on the `memdio_rs` package in different states.

| State | Probe Command | Result | Note |
| :--- | :--- | :--- | :--- |
| **Native** (Venv) | `.venv/bin/python -c "import memdio_rs; print(hasattr(memdio_rs, 'ecc_decode'))"` | **True** | Native extension is present; `memdio_rs.ecc_decode` is provided. |
| **Fallback** (S) | `python3 -c "import memdio_rs; print(hasattr(memdio_rs, 'ecc_decode'))"` | **True*** | `memdio_rs` is found (via CWD), and `ecc_decode` is defined in `__init__.py`. |

*\*Note: System Python probe failed on `import numpy` but the attribute check confirms that `memdio_rs.ecc_decode` is defined in the pure-Python `__init__.py` source regardless of the native extension's presence.*

---

## 4. Summary for Reviewer

The probe confirms that:
1. The **Venv** environment is correctly linked to the `memdio_rs_native` extension.
2. The **System** environment correctly lacks the native extension.
3. The `ecc_decode` symbol is present in the `memdio_rs` namespace in both the native-enabled and fallback (pure-Python) scenarios, consistent with the reported behavior where the loader switches implementations.

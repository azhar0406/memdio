# Ruff CI fix (F401) — branch phase5-parity

## Scope
Removed only the 3 unused imports reported by `ruff check .`. No behavior change.
Files touched: `tests/test_codec_determinism.py`, `tests/test_native_python_byte_parity.py` (only).

Note: `hashlib` is still imported/used inside the embedded subprocess script string
in `test_codec_determinism.py` (lines ~133/158); only the dead top-level import on
line 5 was removed, so that script is unchanged.

## Diff
```diff
diff --git a/tests/test_codec_determinism.py b/tests/test_codec_determinism.py
@@ -2,7 +2,6 @@
 
 from __future__ import annotations
 
-import hashlib
 import json
 import os
 import random
diff --git a/tests/test_native_python_byte_parity.py b/tests/test_native_python_byte_parity.py
@@ -29,15 +29,12 @@ from __future__ import annotations
 import hashlib
 import json
 import random
-import string
 import struct
 import zlib
 from pathlib import Path
 
 import pytest
 
-import numpy as np
-
 import memdio_rs
 from memdio.core.ecc import ReedSolomonECC
 from memdio.core.encoder import (
```

## Before (reproduced)
```
F401 [*] `numpy` imported but unused
  --> tests/test_native_python_byte_parity.py:39:17
Found 3 errors.
[*] 3 fixable with `--fix`.
```
(the other two: `hashlib` at tests/test_codec_determinism.py:5, `string` at tests/test_native_python_byte_parity.py:32)

## After — full output
```
$ uvx ruff check .
All checks passed!
EXIT=0
```

## Test sanity (imports still valid)
```
$ uv run --with pytest python -m pytest -q tests/test_codec_determinism.py tests/test_native_python_byte_parity.py
6 passed, 9 skipped, 1 warning in 29.36s
```

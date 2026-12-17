# P5-RUFF-REAPPLY — reapply 3 F401 removals (session 23)

**Task:** reapply the 3 unused-import removals recorded in `plans/work-ruff-fix.md`;
`uvx ruff check .` must exit 0. Branch `phase5-parity`, HEAD `64fae9b`.
**Window:** 2026-12-16 18:55–18:56 UTC. **Mode:** two test files + this report only.

## State found (why this is a re-apply)

The working tree at 18:55Z still contained all three imports, i.e. the fix recorded in
`plans/work-ruff-fix.md` was **not present** in the live files:

```
tests/test_codec_determinism.py:5:        import hashlib
tests/test_native_python_byte_parity.py:32: import string
tests/test_native_python_byte_parity.py:39: import numpy as np
```

No cause was investigated (shared worktree; other sessions edit concurrently). No
`git checkout/reset/restore/stash/clean/switch/commit` was run — only read-only
`git status`, `git diff`, `git rev-parse` and file reads.

## Edits applied (exactly the 3 removals)

`tests/test_codec_determinism.py` — removed the dead **top-level** `import hashlib`
(line 5). The `hashlib` inside the embedded subprocess script string is untouched
(now L132 `import hashlib`, L157 `print(hashlib.sha256(`).

`tests/test_native_python_byte_parity.py` — removed `import string` (line 32) and
`import numpy as np` (line 39, plus the now-empty separator line). After the edit,
`grep -n "import string\|numpy" tests/test_native_python_byte_parity.py` returns nothing.

Net diff (verified with `git diff`; matches `plans/work-ruff-fix.md` byte-for-byte):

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
```

`git diff --stat`: `2 files changed, 4 deletions(-)` — no other change in either file.

## Required check

```
$ uvx ruff check .
All checks passed!
EXIT=0
```

Tool versions: `uv 0.13.5`, `ruff 0.17.7` (via `uvx`). Command run from the repo root.

## Sanity (beyond the required check, read-only)

- `pytest --collect-only tests/test_codec_determinism.py tests/test_native_python_byte_parity.py`
  → **15 tests collected**, no import errors.
- Full run of both files: `.venv/bin/python -m pytest -q tests/test_codec_determinism.py
  tests/test_native_python_byte_parity.py` → **15 passed, exit 0** (4.02 s). The native
  extension is installed in `.venv` (built earlier this session), so the native parity
  leg executes rather than skipping.

## Files touched

- `tests/test_codec_determinism.py` (1 line removed)
- `tests/test_native_python_byte_parity.py` (3 lines removed)
- `plans/work-p5-ruff-reapply-s23.md` (this report)

No other file was edited; no git state was rewritten.

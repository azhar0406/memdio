# REVIEW - work-p5-c8-red-l1-19-bh-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** `phase5-results/c8-red-leg-scratch-venv.txt` = 35,134 B / 634 lines, sha256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, HEAD blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`, tracked-clean. Exact.
- **The 19 numbered lines:** every one of L1-L19 is byte-identical to live, including the full CMD and setup lines.
- **Non-ASCII census:** em dash U+2014 on L2 and two middle dots U+00B7 on L19 - the only non-ASCII code points in the window. Exact.
- **Window description:** the header-block summary (timestamp, title, path, four CMD lines, scratch-venv setup, host/source/version) matches live.

## Required change
1. **The read-only confirmation misstates `git status --porcelain`.** It says plain porcelain "shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md` and ` M status.md`". Live, plain porcelain prints 4,237 lines (thousands of untracked files, plus ` M decisions.md`). Only `git status --porcelain --untracked-files=no` reduces to the tracked modifications. Either quote that command and say so, or describe the full output honestly.

## Why changes
The quote, identity and non-ASCII inventory are exact, but one stated verification result does not reproduce.

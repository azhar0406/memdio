# REVIEW — work-p5-c8-red-header-e-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Evidence identity (§1):** `c8-red-leg-scratch-venv.txt` = 35,134 B / 634 lines, sha256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:45:28.117095Z, mode 644. Exact.
- **Header (§2):** `:1` UTC line, `:2-3` criterion-8 title, `:4-7` the four CMD lines, `:18` host, `:19` repo/branch/HEAD `64fae9b` (a real commit), `:20` capture-time dirty list, `:21-25` four source hashes (`01aacb2c…baaa`, `1b7c3a75…5379`, `a13ee10e…cddf`, `67d66590…7b4a`) - all four match live `sha256sum` exactly, and `:26-29` Python 3.11.2 / pytest 9.2.0 / numpy 2.4.6 match live. Exact.
- **Criterion citation:** `plans/phase5-exit-criteria.md:12` is criterion 8 with the whole-file command (`:5`); `:7` matches criterion 3's proof file. Exact.
- **Host line:** live `uname -a` is the same kernel string; the header drops hostname and build date only. Exact.
- **Scratch paths:** all three `/tmp/opencode/p5-c8-rerun-*` paths are absent, so the "capture-provenance only" label is correct.
- **Exit markers (§3):** `:107` exit 1 (1 error, `:94` NativeExtensionRequired, `:106` summary), `:421` exit 1 (`:420` 3 passed / 8 errors), `:437` exit 0 (1 skipped, `:436`), `:449` exit 0 (`:448` 11 passed, `:450` .so path); rc block `:456-460` agrees; second block `:617-621` agrees; `:484-485` venv/pip rc 0. Exact.
- **D1:** `:30` says `reedsolo : 1.7.0` while `:490` says `reedsolo: unknown`. The repo `.venv` reports 1.7.0 via `pip show`/metadata but `reedsolo.__version__` is absent, which explains the driver's "unknown". The defect is real and correctly rated medium; the scratch venv is gone so it cannot be re-measured.
- **D2:** `:56`/`:111` label A = single test, B = whole file, while `:515`/`:547` label A = whole file, B = single test - the swap is real; rc names stay unambiguous. Correctly rated low.

## Required changes
None. The header, every exit marker, the identity and both defects reproduce; the caveats are properly scoped.

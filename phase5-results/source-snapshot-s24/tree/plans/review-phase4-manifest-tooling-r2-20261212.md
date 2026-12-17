# Re-review R2: Phase 4 manifest tooling (`verify_manifest.py`)

**Date:** 2026-12-12 · **Verdict: APPROVED** (for the tooling; the long-manifest artifact issue is ruled an artifact/relocation defect to be handled by the documented artifact process — no tool change required)
Re-review against `plans/review-phase4-manifest-tooling-20261212.md`. All empirical cases were created under `$TMPDIR`, never in the repo. Read-only; only this report was written.

## Per-finding verdicts (previous review → current code)

### F1 (was BLOCKER) — intermediate-directory symlink escape — RESOLVED
- `verify_manifest.py:120-133` adds `_resolve_within_root()`: every path is resolved against the resolved root and rejected unless `resolved.is_relative_to(root_resolved)`; called before any read (`verify_manifest.py:157`). A final-component symlink is still rejected outright (`:158`).
- Empirical (under `$TMPDIR`): intermediate symlink `sub/link -> outside/` with manifest line `sub/link/secret.txt` → **FAIL "path escapes --root via symlink", exit 2**; the outside file is never hashed. Final-component symlink pointing outside root → **FAIL, exit 2**. An intermediate symlink that stays *inside* the resolved root is allowed (documented choice, `test_intermediate_symlink_dir_inside_root_allowed`, `test_verify_manifest.py:231`).
- Tests added: `test_intermediate_symlink_dir_outside_root_rejected` (`:203`), `test_final_symlink_outside_root_rejected` (`:247`), `test_intermediate_symlink_dir_inside_root_allowed` (`:231`), plus `test_root_option_cannot_escape` (`:188`).

### F1-related exit codes (2. missing-file / hash-mismatch) — PASS
Empirical under `$TMPDIR`: missing file → FAIL "(missing file)", **exit 2**; sha256 mismatch → FAIL "(sha256 mismatch)", **exit 2**; size mismatch covered by `test_size_mismatch` (`:59`). Exit 3 malformed line (`:203` return) and exit 4 manifest-not-found (`:195`) / empty (`:206`) are implemented and now distinguished consistently with the docstring (`verify_manifest.py:19-20`).

### F2 — README layout accuracy — RESOLVED
`bench-results/README.md` now documents the real `phase4-results/<host>/results/<workload>/` layout (`README:5-16`), `COMMAND.txt` is required at host level and **does exist** (`phase4-results/mac/COMMAND.txt`), the `--root` example matches the manifests' host-relative paths (`README:49-56`), symlink containment is stated accurately (`README:64-67`), and the long-manifest stale-path situation is documented with the "do not change --root to hide the mismatch" rule (`README:58-62`). Checked against the real tree: `phase4-results/mac/{COMMAND.txt,.bench-host-ok.json,archive-pre-rerun-20261212/,results/{short,long}/}` — all accurate.

### F3 — docstring duplicate wording — RESOLVED
`verify_manifest.py:13-14` now reads "A duplicate path with identical content only warns; a conflicting duplicate … fails", matching the code and the README.

### F4 — dead `VALID_ROLES` / exit-4 ambiguity — RESOLVED
`grep VALID_ROLES` finds nothing in the tool; role validation is single-sourced. Exit 4 now covers both manifest-not-found and empty manifest and says so in the docstring (`verify_manifest.py:20`).

### Tooling verification
- `.venv/bin/python -m pytest memdio-rs/bench/test_verify_manifest.py -q` → **27 passed**.
- `.venv/bin/python -m ruff check memdio-rs/bench/verify_manifest.py memdio-rs/bench/test_verify_manifest.py` → **All checks passed**.
- Real short manifest re-verified today with `--root phase4-results/mac` → exit 0 (7 OK).

## Ruling 1 — long MANIFEST records paths without `long/`; all 7 hashes match the relocated files

**Ruling: artifact/relocation defect, not a tool defect — and "documentation alone" is NOT sufficient as the end state.**

Reasoning:
- The tool is behaving correctly and by design: it verifies paths as written against `--root`, and a manifest whose paths do not resolve must fail (exit 2). Relaxing the tool (e.g. fuzzy path matching, or a `--relocate` flag) would weaken the tamper-evidence contract for every future manifest and is rejected.
- The defect originates in the run/relocation process: the long cell ran at `2026-12-12T12:03:36Z`, before the per-cell out-dir fix, so `run_repeats.py` wrote `results/<file>` paths against the then-flat layout; the files were later moved to `results/long/` without regenerating the manifest (`phase4-results/mac/results/long/RELOCATION.md`, which is accurate and hash-verified — all 7 sha256 match the relocated files, and the short cell's 7 do too).

What exactly must change (and in what order):
1. **Regenerate the long-cell `postfix-MANIFEST.txt` through the approved artifact process** so its 7 paths read `results/long/<file>` (same sha256/size/utc values — the contents are unchanged; only the path column changes to match the actual layout). This is what `bench-results/README.md:58-62` already prescribes. Do **not** hand-edit the existing manifest in place outside that process, and do **not** change `--root`.
2. **Fix the long parity envelope's `artifacts[].file` entries** (and, if it echoes manifest paths, `postfix-parity-summary.md`) so they name the actual per-cell paths; per `artifact-schema-check.md` D1, the summary currently echoes the wrong paths too.
3. Keep `RELOCATION.md` as the audit trail of why the paths differ and when the correction was made, but it documents a transitional state, not a permanent exception — the Phase 4 exit condition should be "long manifest verifies with exit 0 under `--root phase4-results/mac`", matching the short cell.

## Ruling 2 — "unseen raw-gate dirs in manifests"

**Ruling: a defect of the manifest producer / spec pair, not of `verify_manifest.py`.**
The verifier can only verify what the manifest lists; it has no mandate to walk the tree and complain about unlisted files. The gap is that `bench-results/README.md` lists `raw-<host>-<workload>-rNN-<alias>/` as required per cell while protocol §7.4's role set (`rNN|summary`) makes it impossible for `run_repeats.py` to manifest those 10 files per cell. As `artifact-schema-check.md` D2 says: either (a) add a `raw-rNN` role and have `run_repeats.py` emit manifest lines for `raw-*/bench_gate.{json,md}`, or (b) state explicitly in README + §7.4 that raw dirs are outside manifest scope and covered by the host-level `SHA256SUMS`. No change to `verify_manifest.py` is required either way; the tool already verifies any role-validated line it is given.

## Summary table

| Item | Verdict |
|---|---|
| F1 intermediate + final symlink rejected, exit 2 | PASS (empirically proven) |
| Missing-file / hash-mismatch exit codes | PASS (both exit 2) |
| F2 README layout vs real tree | PASS |
| F3 docstring duplicates wording | PASS |
| F4 dead code / exit-4 coverage | PASS |
| pytest 27/27, ruff clean | PASS |
| Long-manifest path ruling | Artifact/relocation defect; regenerate via approved artifact process (manifest paths + parity `artifacts[].file`), keep RELOCATION.md; no tool change |
| Raw-gate dirs ruling | Producer/spec defect (D2), not a tool defect; add a raw role or document out-of-scope |

No new blocking findings in the tool. The long-manifest regeneration is an artifact-process action tracked by the existing documentation, not a tooling change, so the tooling itself is APPROVED.

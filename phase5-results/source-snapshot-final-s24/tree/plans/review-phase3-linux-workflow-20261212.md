CHANGES_REQUESTED

# Review — plans/phase3-linux-targets.md + plans/phase3-workflow-verification.md (task R-3, 2026-12-12)

**Reviewed files (read-only, not modified):**
- `plans/phase3-linux-targets.md` (22,820 B, SHA-256 `81e5e59d…3884ec`)
- `plans/phase3-workflow-verification.md` (7,332 B, SHA-256 `250ccb2e…7b05e`)

**Scope:** the three correctness questions asked — (1) manylinux container/tags, (2) auditwheel expectations, (3) whether the proposed matrix simulation actually proves distinct wheel tags. Evidence checked against the live crate, `.github/workflows/rust.yml` (HEAD + the uncommitted interpreter guard), the E4 receipts, and the installed `maturin 1.16.0` (the exact version the plan pins). No builds, installs, remote access, benchmarks, or edits to the reviewed files. One file written: this review.

---

## Blocking

### B1 — `--manylinux 2_34` is not a valid maturin 1.16.0 invocation, and the flag history is stated backwards

`plans/phase3-linux-targets.md` builds each cell with `maturin build … --manylinux 2_34` (L75, L276) and its fallback with `--manylinux off` (L104), and asserts (L44) that maturin 1.16.0 "is known to accept `--manylinux 2_34`", and (L92) that "`--compatibility` is the older maturin spelling superseded by `--manylinux`".

This is wrong on both the flag name and the direction:

- `maturin 1.16.0 build --help` (verified against the installed `.venv/bin/maturin`, which reports `maturin 1.16.0`) lists `--compatibility` (help line 45) and `--auditwheel` (line 62), and **no `--manylinux` flag at all** (`grep -cE '^\s+--manylinux'` → 0). `--manylinux` is a removed/hidden legacy flag, not the current spelling.
- The documented value format is `manylinux_2_34` (help example is `manylinux_2_24`; the binary's policy enum contains `off`, `manylinux1`, `manylinux2010`, `manylinux2014`, `manylinux_2_5`…`manylinux_2_42`, `musllinux_…`). A bare `2_34` (no `manylinux_` prefix) does not match any accepted value and would trip the binary's "invalid manylinux option" path on Linux (the flag is ignored/unvalidated on macOS, which is why a local macOS probe does not reject it).

The E4 wheel the plan cites as its reference was in fact built with **no** manylinux flag at all — bare `maturin build --release --interpreter /usr/bin/python3.11 --out …` (`.cao-tasks/20261205-phase0-resume/linux-rebuild-result.md` L77; `linux-wheel-preflight.md` L77), relying on auditwheel auto-detection on a Debian 12 host (glibc 2.36). So the claim "known to accept `--manylinux 2_34`" is unsupported by the very evidence the plan points to.

**Fix:** replace `--manylinux 2_34` with `--compatibility manylinux_2_34` (and `--manylinux off` with `--compatibility off`), or state that the tag is left to in-container auditwheel auto-detection and asserted post-hoc via `auditwheel show`. Correct L44, L75, L89, L92, L104, L276, and the §7 item-4 wording. The `--compatibility`/`--zig`/`--manylinux` rationale row (L92) must be reversed: `--compatibility` is the current flag; `--manylinux` is the legacy spelling.

### B2 — The offline "matrix simulation" script contradicts the actual workflow and would fail against it

`plans/phase3-workflow-verification.md` L54 asserts:

```
require(r"--interpreter \"\$WHEEL_PYTHON\"", "maturin exact executable")
```

but the actual workflow (`.github/workflows/rust.yml` L110) invokes maturin with:

```
run: (cd memdio-rs && maturin build --release --interpreter "${{ steps.python-guard.outputs.interpreter }}")
```

`$WHEEL_PYTHON` / `steps.wheel-python.outputs.executable` are the variable names from `plans/phase3-ci-matrix-analysis.md`'s *proposed* YAML (L43–44), which was never implemented in that form. The live (uncommitted) workflow uses id `python-guard` and output `interpreter`. The script is also internally inconsistent: its own guard-capture assertion (L53) matches the live `interpreter=$interpreter` (workflow L92), yet its maturin-consumption assertion (L54) expects `$WHEEL_PYTHON` — two different, incompatible variable names in adjacent lines. Running the script against the current workflow raises `AssertionError("missing maturin exact executable: …")` even though the workflow is correct.

**Fix:** align L54 with the live workflow (`--interpreter "${{ steps.python-guard.outputs.interpreter }}"`), and reconcile the `wheel-python`/`executable`/`WHEEL_PYTHON` naming in `phase3-ci-matrix-analysis.md` with the implemented `python-guard`/`interpreter` naming.

---

## Answers to the three review questions

### (1) manylinux container/tags — correct in substance, one flag error

The container choice and tag are right: `quay.io/pypa/manylinux_2_34_x86_64` with glibc 2.34 (L40–41), interpreters `/opt/python/cp312-cp312` and `/opt/python/cp313-cp313` (L42), expected filenames/tags `cp312-cp312-manylinux_2_34_x86_64` and `cp313-cp313-manylinux_2_34_x86_64` (§5). The glibc 2.34 floor justification is correct, and using a pinned container (rather than the floating `ubuntu-latest` glibc) is exactly the right correction to the reproducibility gap the older `phase3-wheel-matrix.md` plan left open. The only manylinux defect is B1's flag spelling.

### (2) auditwheel expectations — correct and thorough

§2 (L45), §3 fallback (L98–111), §4 gate (L113–136), and §7 item 5 are sound: `auditwheel show` as the primary gate (a compliant wheel must not need repair), the expected `DT_NEEDED` set (`libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`), the "no bundled libs" expectation derived from `flate2`/`miniz_oxide` (no `libz-sys`), the "repair must be a recorded finding, not silently accepted" rule, and re-hash-after-repair. All consistent with the E4 cp311 receipt (`e4-execution-result.md` L14). The `auditwheel repair --plat manylinux_2_34_x86_64` fallback spelling (L106) is correct.

### (3) Does the matrix simulation prove distinct wheel tags? — No (the offline simulation does not)

The offline script (`phase3-workflow-verification.md` L29–76) proves only that the workflow *declares* 8 cells and *contains* a guard. It greps for the matrix declaration and guard text, then runs a tautological `guard()` model — `for cell in expected_cells: assert guard(cell[1], cell[1])` (L66–67) compares each minor to itself and always passes, plus a single trivial negative case `guard("3.12", "3.13")` (L69) that exercises only the Python helper, not the workflow. It never produces or inspects a wheel, never maps an interpreter to a `cpNN` tag, and cannot distinguish "8 green jobs" from "8 distinct wheels" — which is precisely the 2-cell collapse the plan is meant to catch.

The distinct-tag proof actually lives in the *deterministic* check (L85–127), which is correct in design: L115 asserts 8 distinct `(python_tag, abi_tag, platform_tag)` tuples (4 CPython minors × 2 OS ⇒ 8 distinct tuples), and L118–120 asserts `python_tag == abi_tag == cpNN`, correct for a per-minor non-abi3 crate (`memdio-rs/Cargo.toml` L39 has no `abi3`). But this check requires a real CI run and per-job artifact retention, and the workflow has no `actions/upload-artifact` step — which the plan correctly acknowledges (L129–134) as a prerequisite it cannot satisfy offline. So the honest reading is: the *simulation* does not prove distinct tags; only the deterministic CI check (not yet executable) would.

---

## Non-blocking

### NB1 — Distinct-byte assertion conflates two claims
`phase3-workflow-verification.md` L116 (`assert len({r["sha256"] …}) == 8`) asserts distinct *bytes*, a stronger and different claim than distinct *tags* (L115). A correct-but-identical-byte rebuild or a legitimate shared artifact across cells would trip L116 even when tags are distinct. Keep both, but label L116 as a byte-uniqueness check distinct from the tag-distinctness check.

### NB2 — Three-way naming drift across the plan set
The interpreter-guard variable names now exist in three incompatible forms: `phase3-ci-matrix-analysis.md` proposes `steps.wheel-python.outputs.executable` / `WHEEL_PYTHON`; the live workflow implements `steps.python-guard.outputs.interpreter`; `phase3-workflow-verification.md`'s script mixes both (`interpreter=` for capture, `$WHEEL_PYTHON` for consumption). Beyond B2, the plan set should be reconciled so a single name is used throughout.

### NB3 — `phase3-linux-targets.md` L44's maturin provenance claim
Even corrected to "pin 1.16.0", the justification should cite the *actual* E4 command (bare `maturin build`, no manylinux flag) rather than assert a `--manylinux 2_34` capability that 1.16.0's `--help` does not document. The pin itself (1.16.0) is the right choice; only the supporting sentence is wrong.

---

## Verified correct (spot-checked against live files)

1. **V1 — E4 fingerprint matches.** cp311 `manylinux_2_34` wheel 329668 B / sha `1becd96c…b18d2`, 78 undefined `Py` symbols, `DT_NEEDED` = libgcc_s/libm/libc/ld-linux, max symbol version GLIBC_2.34 (`e4-execution-result.md` L14, L113) — plan L30 states these exactly.
2. **V2 — Target set is the genuinely-missing pair.** cp312/cp313 Linux are the two cells with no existing wheel/link/install receipt (`phase3-wheel-matrix.md` L10–11), consistent with the plan's scope (L17–19).
3. **V3 — No `abi3`.** PyO3 0.26 declared with `extension-module` + `auto-initialize`, no `abi3` (`memdio-rs/Cargo.toml` L39) → per-minor `cpNN-cpNN` tags, as the plan and the deterministic check both assume.
4. **V4 — Wheel layout and `cpython-312/313` `.so` assertion** (L142–154) match the E4 layout (`memdio_rs_native/__init__.py` shim + `memdio_rs_native.cpython-<minor>-x86_64-linux-gnu.so` + dist-info), plan L31.
5. **V5 — The deterministic check's tag arithmetic** (L115/L118–120) is correct: 8 distinct tuples and `cpNN` == abi for a non-abi3 per-minor wheel.
6. **V6 — The plan honestly flags its own limits**: no artifact-upload step (workflow-verification L129–134), container/JS-actions risk and `docker run` fallback (linux-targets L347–349), and the Debian-2.36-does-not-prove-2.34 caveat with the AlmaLinux 9 leg for a true floor claim (L220–222).

## Non-actions

The reviewed files were not modified (SHA-256 recorded above). No build, install, benchmark, remote-host access, or credential use; git read-only. Exactly one file written: `plans/review-phase3-linux-workflow-20261212.md`.

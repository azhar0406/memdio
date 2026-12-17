# P5-C8 review ready-check (session 23) — revision 2

**Task:** verify `phase5-results/c8-red-leg-scratch-venv.txt` (with `plans/work-p5-c8-rerun-s23.md`)
pairs with c3, includes dependencies / isolation / diagnostic / nonzero exit / controls, and record
remaining gaps before it goes to review.
**Mode:** read-only. No evidence file was modified; no git-mutating command was run.
**Revision 2 (2026-12-17):** applies all required changes from `plans/review-p5-c8-ready-check-s23.md`
(G6 selector correction, source-state/pairing qualification, review-readiness vs acceptance split,
reproduction insufficiency + safe recipe).
**Date:** 2026-12-17. Branch `phase5-parity`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
c8 and c3 name the same HEAD, but they disclose **different** dirty-state detail: c8 lists three
modified paths and four input sha256s, while c3 lists fifteen modified tracked paths plus tracked-source
blob identities. A shared working-tree snapshot is therefore **not proven** (§2). Both artifacts are
treated as historical observations, not as a verified stable snapshot for final acceptance.

## 0. Verdict

**SUBMITTED FOR REVIEW — reviewable, not accepted.** This check finds the manual evidence substantive
enough to hand to a reviewer, but it does **not** certify criterion 8, approve the Phase 5 gate, or
approve `scripts/phase5_verify.sh`. Two items stay explicitly open and are outside this task's ownership:
the `run_criterion8_red` script is still unsafe (it treats *any* nonzero pytest exit as the required red
leg, so an unrelated collection/import failure would also satisfy it — G4), and the source state is not
a verified stable snapshot with native-binary build provenance (§2, G3). What the evidence does show,
as recorded observations: a scratch venv without the built wheel, a nonzero red leg (exit 1) whose
captured output names the missing native extension, a flag-unset skip control (exit 0), and an in-file
native-present control (11 passed, exit 0). It does **not** show that c8 and c3 loaded one identical
binary, nor that a rerun would fail identically — that has not been tested. The reviewer should treat
G1–G6 below as the open list; G3/G4/G5 matter for final acceptance.

## 1. Requirement-by-requirement check

Evidence: `phase5-results/c8-red-leg-scratch-venv.txt` (634 lines; all line numbers below are in it).
Status values: PASS = the manual evidence records the required observation; OBSERVED/PARTIAL = the
observation is present but does not establish final-acceptance provenance.

| # | Requirement | Where in evidence | Status |
|---|---|---|---|
| R1 | **c3 pairing (observed; not a verified shared snapshot)** — result retained alongside a successful native run and cross-referenced to c3 | L440–451: in-file green control in repo `.venv` = `11 passed`, exit 0, with the located wheel path (`.venv/.../memdio_rs_native.cpython-311-x86_64-linux-gnu.so`); L441 + L451 name `phase5-results/c3-native-python-byte-parity.txt`, and c3 carries the reverse pairing note. Two of the four c8 input hashes are corroborated against c3: `tests/_parity_native.py` sha256 `01aacb2c…` and `tests/test_native_python_byte_parity.py` sha256 `1b7c3a75…` match the current files, whose git blob IDs `1915606…`/`ad87701…` equal c3's recorded blob identities. **Not proven:** the rest of the dirty set, the other two c8 hashes (`memdio/core/ecc.py`, `pyproject.toml`), or that c8's green loaded the same binary as c3 (c8 records no extension hash). | **OBSERVED / PARTIAL** — reviewable pairing; final-acceptance pairing unverified (§2) |
| R2 | **Dependencies** — scratch venv with pytest, numpy, reedsolo | L13–14: `python3 -m venv --clear … && pip install -q pytest numpy reedsolo`, `setup exit 0 (venv rc=0, pip rc=0)`; L28–30: pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0 | **PASS** (cosmetic G2) |
| R3 | **Isolation** — all locator search paths isolated (repo `.venv`, uv, wheel dirs) | L9–16: scratch **repo copy** `/tmp/opencode/p5-c8-rerun-repo` containing only `memdio memdio_rs pyproject.toml tests` (verified no `.venv`, no `memdio-rs/target`, no `*.so`, no `memdio_rs_native` package); isolated `HOME=/tmp/opencode/p5-c8-rerun-home`; `env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME`; `PYTHONNOUSERSITE=1`; L44/L506: `repo-.venv/target-wheels entries on sys.path: []`; venv built with `python3 -m venv` (not uv) and pip, so no uv-managed path is on the search surface. Note: the *current* locator (`tests/_parity_native.py` L120–121) consults **only `sys.path`**, so the sys.path-clean proof is complete for the locator under test (uv-cache wording in the earlier review referred to the older CI locator). | **PASS** |
| R4 | **Absence proven with the actual locator** | L49–53: `importlib.util.find_spec('memdio_rs_native') -> None`; `tests._parity_native.find_extension() -> None`; `load_native()` raises `NativeExtensionRequired: compiled memdio_rs_native extension not found …`; `locator-probe assertions: PASS`, `locator_probe_rc=0` | **PASS** |
| R5 | **Diagnostic for an identified native-dependent test** | Red leg A (L56–108): `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5`, `MEMDIO_PARITY_REQUIRE=1`, full traceback ending in `tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (…)`; `ERROR at setup of test_zlib_stream_c0_c5`. Red leg B (L111–422): whole file verbatim per criterion 8 → `3 passed, 8 errors`, all 8 setup errors are the same `NativeExtensionRequired` for the native-dependent tests. | **PASS** |
| R6 | **No collection/import errors** (gate trip is the missing-native reason, not an unrelated failure) | L469–473: `forbidden_ABSENT` for `ERROR collecting` / `ModuleNotFoundError` / `ImportError while importing` in **all four** logs (red-full, red-single, neg, green) | **PASS** |
| R7 | **Nonzero exit** | L107: `# exit: 1 (red_single_rc=1)`; L421: `# exit: 1 (red_full_rc=1)`; machine-readable block L456–460: `red_full_rc=1`, `red_single_rc=1` | **PASS** |
| R8 | **Negative control** — flag-unset skip | L424–437 / L597–607: same test with flag unset → `1 skipped, 1 warning`, `neg_rc=0` | **PASS** |
| R9 | **Native-present positive control** | L440–451 / L608–616: repo `.venv` with wheel → `11 passed`, `green_rc=0`, extension path printed (no binary hash recorded) | **PASS** (for the observed run) |
| R10 | **Reproducibility metadata** | L1–30: UTC window (start 03:39:13Z, end 03:44:23Z), host, HEAD, three-file dirty disclosure, sha256 of `tests/_parity_native.py`, `tests/test_native_python_byte_parity.py`, `memdio/core/ecc.py`, `pyproject.toml`, Python 3.11.2, per-leg commands at L4–7; L452–473 machine-readable assertions; L480–634 driver transcript. **Missing for final acceptance:** extension-binary sha256/build provenance, full dirty inventory, and the driver script itself (the transcript is excerpts). | **PARTIAL** — recorded, not sufficient for bit-for-bit reproduction (G3/G5) |

## 2. Cross-artifact consistency with c3 — observed, not a verified shared snapshot

- c3 (`phase5-results/c3-native-python-byte-parity.txt`): criterion 3 positive leg, exact command
  `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`,
  exit 0, `11 passed, 0 failed`; same HEAD `64fae9b…`, same Python 3.11.2 / pytest 9.2.0 / numpy 2.4.6.
- The in-file green control of c8 shows the same 11-test pass in the repo `.venv`; it is **observed**
  evidence, not proof that the two records used identical bytes or the same extension binary.
- `phase5-results/c8-native-green-run.txt` (81 passed across 5 parity files, exit 0) is additional
  native-present evidence, consistent with both.

### 2.1 What is corroborated

c8 records sha256 for four inputs. Two of them can be tied to c3's recorded blob identities:
`tests/_parity_native.py` = sha256 `01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa`
and `tests/test_native_python_byte_parity.py` =
sha256 `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`. The current files carry those
sha256 values, and `git hash-object` of them yields `1915606819a1f60c6d08483b72f55a939eff37f7` and
`ad877012337406fa48a776a18dfc2b794ed05a21`, exactly the blob identities c3 lists. As supplementary
corroboration (measured during this check, 2026-12-17), all nine tracked blobs c3 lists still match the
current tree, and the current repo extension sha256
`9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` equals the extension hash c3
records. This **strengthens** the pairing for the two key locator/test files and shows no drift since
c3 for the c3-listed sources; it does not complete it.

### 2.2 What is not established

c8 discloses only `M scripts/phase5_verify.sh`, `M tests/_parity_native.py`,
`M tests/test_native_python_byte_parity.py` and four input hashes, whereas c3 discloses fifteen `M` lines
(fourteen at capture start plus one docs file during the window) plus blob identities for the `memdio-rs`
sources, `memdio/core/encoder.py`, the parity vectors and the two test files. A common HEAD, filenames, interpreter (3.11.2), pytest (9.2.0) and the
11-test count do **not** establish that all relevant contents were identical, and c8 records **no hash
or build provenance for the extension binary** its green leg loaded (it prints only the path; the binary
identity above is an inference from c3 and the current tree). **Full shared-snapshot pairing and native
binary hash/build identity are therefore unverified for final acceptance.**

### 2.3 G1 — stale c3 timestamp citation

The c8 evidence (L441, L451) and the rerun report both cite c3 as "2026-12-16T18:48:06Z". The c3
artifact **on disk was regenerated on 2026-12-17** (capture start 03:36:38Z, per
`plans/work-p5-c3-rerun-s23.md`), minutes before this c8 evidence was produced. The pairing itself
remains plausible (same command, same 11 tests, same environment, bidirectional cross-references, and
the blob corroboration in §2.1), but the cited timestamp is the pre-regeneration one. Correcting it
requires the **authorized c8/c3 evidence owner** to regenerate or annotate the historical record; this
ready-check does not edit evidence.

### 2.4 Requirement for final paired evidence

When the pair is regenerated for acceptance it must be tied to **one identifiable, stable snapshot** —
a full dirty-state inventory or a committed/archived source tree — plus the **extension binary's sha256
and its build provenance** (maturin command, locked dependencies, interpreter ABI tag), consistent with
the existing C1–C3 review requirement. Until then the present c8/c3 artifacts are historical
observations.

## 3. Remaining gaps (recorded; G3–G5 open for final acceptance)

| # | Gap | Severity | Suggested owner / fix |
|---|---|---|---|
| G1 | c8/rerun cite c3's pre-regeneration timestamp (2026-12-16T18:48:06Z) while the c3 on disk is the 2026-12-17T03:36:38Z regeneration | Citation drift (cosmetic for review) | authorized c8/c3 evidence owner regenerates or annotates; reviewer reads the c3 on disk |
| G2 | Driver transcript line 490 prints `reedsolo: unknown` while the header (L30) records `reedsolo 1.7.0` — the in-driver version probe failed for reedsolo (header value evidently from pip metadata) | Cosmetic inconsistency | fix the probe (`pip show reedsolo`) in the driver script; no effect on R2 (proven by L13–14/L28–30) |
| G3 | Evidence is tied to **uncommitted** working-tree source and c8's disclosure is partial (three modified paths, four input hashes). c3 discloses fifteen modified paths plus blob identities; two of the four c8 hashes are corroborated (§2.1). c8 records no extension-binary hash. **Full shared-snapshot and binary hash/build identity are unverified for final acceptance.** | Blocking for final acceptance, not for review | regenerate final paired evidence against an identifiable stable snapshot with extension hash/build provenance (§2.4); treat the hashes as partial source pointers, not a complete record |
| G4 | `scripts/phase5_verify.sh` `run_criterion8_red` (~L127–155) still creates `.venv-scratch-crit8` from repo `$PY` and installs only `pytest numpy` — no reedsolo, no locator probe, no negative control, and it **accepts any nonzero pytest exit** as the required red leg (an unrelated collection or import failure would pass it). Running it today could repeat the old false-positive path (see evidence L476–478 and rerun report "Script discrepancy"). | Open follow-up, pre-existing; blocks script/gate approval | align `run_criterion8_red` with item 3/item 7 (or have it call the controlled runner); make it assert the `NativeExtensionRequired` diagnostic and forbid collection/import errors before it is relied on |
| G5 | Scratch repo/venv/home live under `/tmp/opencode/` (ephemeral). The evidence file holds headers, per-leg excerpts and a driver *transcript*, not the driver script, and does not record every exact copy/log-capture/package-resolution command, so **the recorded output alone is insufficient for bit-for-bit reproduction**. The driver now on disk is `/tmp/opencode/c8_rerun_run.sh` (sha256 `722fd91723b17ed8bdfb04a135c9649901ac2260edc940970c7caf0732d67520`); §3.1 reconstructs the exact safe recipe from it. | Reproducibility note | recreate scratch via §3.1; re-verify the four c8 input hashes before running; do not assume a rerun fails identically — that has not been tested |
| G6 | Workflow selector `-k "not test_c6_1mib"` (`.github/workflows/parity.yml` L117) is a **no-op**: neither 1 MiB test ID (`tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib`, `tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib`) contains the contiguous substring `test_c6_1mib`, so the selector excludes nothing; a prior collect-only run of the four files with it reported 39 tests including both 1 MiB IDs (`plans/review-p5-c4-c7-mapping-s23.md` item 5). CI and the red leg therefore select the same 1 MiB tests — there is **no CI-versus-red selection difference** to record. | Open workflow issue, separately owned | resolve the selector by decision and regenerate test IDs/counts (`plans/review-p5-c4-c7-mapping-s23.md` item 5); do not infer a CI exclusion from this selector |

### 3.1 Exact safe reproduction recipe (reconstructed; scratch-only)

The evidence transcript alone does not specify the full sequence, so this recipe comes from the driver
script now on disk (`/tmp/opencode/c8_rerun_run.sh`, sha256 above) plus the evidence headers. It creates
and deletes **only** `/tmp/opencode` scratch paths; it never touches the repository except to read and
copy source. Run from a shell at `$ROOT`; capture each `rc`; the red legs are expected to be nonzero and
the controls are expected to be skip/0 and 11 passed — but a rerun has **not** been tested to fail
identically, so record actual results rather than assuming them. Note the evidence file labels the
single-test leg "A" and the whole-file leg "B", while the driver script labels them the other way round;
the labels below follow the evidence file.

```bash
ROOT=/home/node/work/memdio
BASE=/tmp/opencode
REPO=$BASE/p5-c8-rerun-repo; VENV=$BASE/p5-c8-rerun-venv; HOME_DIR=$BASE/p5-c8-rerun-home
LOGDIR=$BASE/c8-rerun-logs
rm -rf "$REPO" "$VENV" "$HOME_DIR" "$LOGDIR"        # scratch only; never a repo path
mkdir -p "$REPO" "$HOME_DIR" "$LOGDIR"
cd "$ROOT"
# 0) confirm the source state matches the recorded c8 hashes before running
sha256sum tests/_parity_native.py tests/test_native_python_byte_parity.py memdio/core/ecc.py pyproject.toml
#    expect 01aacb2c… / 1b7c3a75… / a13ee10e… / 67d66590… (repo == scratch copy at capture)
#    for final evidence also record: sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
#    plus the maturin build command and interpreter ABI tag
cp -a memdio memdio_rs tests pyproject.toml "$REPO/"
python3 -m venv --clear "$VENV" > "$LOGDIR/venv-setup.log" 2>&1
"$VENV/bin/pip" install -q pytest numpy reedsolo >> "$LOGDIR/venv-setup.log" 2>&1
"$VENV/bin/python" -c 'import sys,pytest,numpy,reedsolo; print(sys.version, pytest.__version__, numpy.__version__, getattr(reedsolo,"__version__","unknown"))'
cd "$REPO"
# locator probe (must assert: no repo .venv/target-wheels on sys.path, find_spec None,
# find_extension() None, load_native() raises NativeExtensionRequired)
env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME HOME="$HOME_DIR" PYTHONNOUSERSITE=1 \
  "$VENV/bin/python" - <<'PY'
import importlib.util
from tests._parity_native import find_extension, load_native, NativeExtensionRequired
assert importlib.util.find_spec("memdio_rs_native") is None
assert find_extension() is None
try:
    load_native(); raise SystemExit("load_native() unexpectedly succeeded")
except NativeExtensionRequired as exc:
    print("NativeExtensionRequired:", exc)
print("locator probe PASS")
PY
# red leg B: whole file (evidence L111–422) — expect nonzero with NativeExtensionRequired
env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME HOME="$HOME_DIR" PYTHONNOUSERSITE=1 MEMDIO_PARITY_REQUIRE=1 \
  "$VENV/bin/python" -m pytest -q tests/test_native_python_byte_parity.py
# red leg A: identified test (evidence L56–108) — expect nonzero with NativeExtensionRequired
env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME HOME="$HOME_DIR" PYTHONNOUSERSITE=1 MEMDIO_PARITY_REQUIRE=1 \
  "$VENV/bin/python" -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# negative control: flag unset (evidence L424–437) — expect 1 skipped, exit 0
env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME="$HOME_DIR" PYTHONNOUSERSITE=1 \
  "$VENV/bin/python" -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# paired green control in the repo .venv (evidence L440–451) — expect 11 passed, exit 0
cd "$ROOT"
env -u PYTHONPATH MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
env -u PYTHONPATH .venv/bin/python -c "from tests._parity_native import find_extension; print(find_extension())"
```

The scripted form (with log capture and the assertion block) is the driver above; its sha256 is pinned
so the recipe can be checked, but it is ephemeral and not part of the evidence, which is why the
transcript is not by itself a reproduction specification.

## 4. Bottom line

- Pairing with c3: **observed, partial** — bidirectional cross-references plus an in-file 11-passed green
  control; two of four c8 input hashes corroborated against c3 blob identities and all nine c3-listed
  blobs still match the current tree, but the full shared snapshot and the extension binary hash/build
  identity are **unverified for final acceptance** (§2, G3); one stale c3 timestamp citation (G1).
- Dependencies / isolation / diagnostic / nonzero exit / controls: **present and internally verified**
  (R2–R9 PASS; forbidden-pattern checks clean in all four logs) for the observed run.
- Review-readiness: **hand to the reviewer** with G1–G6 recorded. Acceptance, script approval and
  stable-state verification stay **open** (G3, G4, G5). G4 (unsafe `run_criterion8_red`) is the only
  outstanding code work item named here; G6 is a separately owned workflow issue.

# Phase 5 Rerun Checklist — S24 fix2 (revised checklist)

**Task:** revise `plans/work-p5-rerun-checklist-s23.md` in response to
`plans/review-p5-rerun-checklist-fix-s24.md` (verdict: CHANGES_REQUESTED), using
`plans/work-p5-rerun-checklist-fix-s23.md` as the prior work record.
**Date:** 2026-12-17. **Branch/HEAD at capture:** `phase5-parity` /
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
**Mode:** procedure/documentation only. Producing this file did **not** run a build, test,
benchmark, `gh` command, source edit, or Git-mutating command.
**Supersedes:** `plans/work-p5-rerun-checklist-s23.md` (retained as history; its verified c14
checker is reused verbatim in §8). Criteria are `plans/phase5-exit-criteria.md` c1–c16.

## 0. Revision map and observed state

| S24 review requirement | Fixed in |
|---|---|
| 1. Correct local-versus-CI acceptance; c4–c7 are local-only, not 16/16/16/8 local records; CI's filtered command differs | §4 |
| 2. Finish stable-snapshot and native provenance; enumerate/hash all inputs, include staged changes, error on missing required paths, capture loaded binary hash/path and build identity; match c13 to the reviewed snapshot | §1, §3, §7.4 |
| 3. Make c8 an executable causal recipe; unset an inherited `MEMDIO_PARITY_REQUIRE` for the control; assert the specific setup error | §5 |
| 4. Remove the prohibited `RUSTC_WRAPPER= …` wrapper bypass | §6 |
| 5. Harden evidence capture (errexit, metadata before publication, no-clobber stdout/stderr/JSON) and c13 verification (conclusion, 16 jobs, attempts, guard/red-leg logs, artifacts vs logs, BLOCKED) | §2, §7 |

**Observed state at capture (must be replaced by a fresh snapshot at execution; not a result):**

- Host: Debian GNU/Linux 12 (bookworm), x86_64; `.venv` interpreter Python 3.11.2.
- `gh` is **not installed** in this environment, so c13 cannot be executed here and stays
  **BLOCKED** until an authenticated `gh` is available.
- `.github/workflows/parity.yml` and `scripts/phase5_verify.sh` are modified (`M`) in the
  worktree, and `deny.toml` is untracked (`??`). These are therefore part of the reviewed
  working-tree snapshot but **cannot** be covered by a CI run at `HEAD` (§7.4).
- `.cargo/config.toml` and `memdio-rs/.cargo/config.toml` do **not** exist in this checkout
  (`find` returned none). §1.2 records that as an explicit `ABSENT`, not a silent skip.

---

## 1. Gate and stable-input snapshot

A rerun is not accepted because `git status` exits zero or a HEAD SHA exists. Identity means:
HEAD + exact worktree/index state + SHA-256 of **all** relevant inputs + tool versions +
the loaded native binary's path/hash + the build-input identity. Record all of it in the
evidence artifact and re-check it after the run.

### 1.1 Inputs that must be enumerated

Include at least: `.github/workflows/parity.yml`; all of `memdio-rs/src/`, `memdio-rs/tests/`,
`memdio-rs/bench/`; `memdio-rs/Cargo.toml`, `memdio-rs/Cargo.lock`, **`memdio-rs/build.rs`**,
`memdio-rs/rust-toolchain.toml`; `memdio-rs/bench/run_repeats.py` (imported by the determinism
test, so it is a real input even though it lives under `bench/`); `deny.toml`; all of `memdio/`,
`memdio_rs/`, `tests/` (including `tests/parity_vectors/`), `scripts/`; `pyproject.toml`,
`uv.lock`, `PARITY.md`, `decisions.md`, `phase4-results/`. Documented build-config paths
`.cargo/config.toml` and `memdio-rs/.cargo/config.toml` are recorded explicitly as present or
absent; they are never silently skipped.

### 1.2 Snapshot commands (read-only)

```bash
git rev-parse HEAD
git status --porcelain=v2 --untracked-files=all
# diff against HEAD includes staged AND unstaged changes; --cached shows the staged subset.
git diff HEAD --stat
git diff --cached --stat
git diff HEAD -- .github/workflows/parity.yml memdio-rs memdio memdio_rs tests scripts \
  pyproject.toml uv.lock PARITY.md decisions.md deny.toml phase4-results
git ls-files --others --exclude-standard
```

Hash every input. This walk deliberately includes `scripts/` and `memdio-rs/bench/`, so new
build/test scripts are covered without editing the list. A listed **required** input that is
missing makes the script exit 2; only VCS/cache directories are skipped.

```bash
python3 - <<'PY'
from pathlib import Path
import hashlib, sys

root = Path(".")
files = [
    ".github/workflows/parity.yml",
    "memdio-rs/Cargo.toml", "memdio-rs/Cargo.lock", "memdio-rs/build.rs",
    "memdio-rs/rust-toolchain.toml",
    "deny.toml", "pyproject.toml", "uv.lock", "PARITY.md", "decisions.md",
]
dirs = [
    "memdio-rs/src", "memdio-rs/tests", "memdio-rs/bench",
    "memdio", "memdio_rs", "tests", "scripts", "phase4-results",
]
documented_build_config = [".cargo/config.toml", "memdio-rs/.cargo/config.toml"]
skip_parts = {".git", ".venv", "target", "__pycache__", "node_modules", "dist",
              ".cao-tasks", ".venv-scratch-crit8"}

missing, rows = [], []
def add(p):
    if any(part in skip_parts for part in p.parts):
        return
    rows.append((hashlib.sha256(p.read_bytes()).hexdigest(), p.as_posix()))

for rel in files:
    p = root / rel
    add(p) if p.is_file() else missing.append(rel)
for rel in dirs:
    p = root / rel
    if not p.exists():
        missing.append(rel)
        continue
    for f in sorted(p.rglob("*")):
        if f.is_file():
            add(f)
for rel in documented_build_config:
    p = root / rel
    print(("PRESENT " if p.is_file() else "ABSENT (documented; recorded) ") + rel)
    if p.is_file():
        add(p)

if missing:
    print("MISSING REQUIRED INPUT:", ", ".join(missing), file=sys.stderr)
    sys.exit(2)
for digest, rel in sorted(rows, key=lambda x: x[1]):
    print(digest, rel)
PY
```

Worktree bytes are authoritative for what the run consumes. The `git diff HEAD` review is what
makes **staged** changes visible; a plain `git diff` would hide them. If the index and worktree
differ for an input, record that fact.

### 1.3 Tool and environment capture

Record `uv --version`, `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`,
`rustc --version`, `cargo --version`, `.venv/bin/maturin --version` (or `maturin --version`),
host (`uname -srmo`, `platform.platform()`, `/etc/os-release` `ID`/`VERSION_ID`), UTC
start/end, exact command, working directory, and exit code. Do not copy old test counts as
expected invariants.

### 1.4 Native binary and build-input identity (captured after the §3 build)

```bash
SO="$(.venv/bin/python - <<'PY'
import memdio_rs_native
print(memdio_rs_native.__file__)
PY
)"
printf 'loaded_extension: %s\n' "$SO"
sha256sum "$SO"
.venv/bin/python -c 'import sys, sysconfig; print("abi_suffix:", sysconfig.get_config_var("EXT_SUFFIX")); print("python:", sys.version)'
(cd memdio-rs && rustc --version && cargo --version)
.venv/bin/python -m maturin --version
```

Also record the exact `maturin develop --locked` command, the Rust toolchain pin from
`rust-toolchain.toml`, and the hashes of the build inputs (`Cargo.toml`, `Cargo.lock`,
`build.rs`, `rust-toolchain.toml`, `memdio-rs/src/`). A native binary hash without the build
inputs, or build inputs without the loaded binary hash, is insufficient provenance.

---

## 2. Safe evidence capture (all local criteria)

### 2.1 Why the S23 sample was unsafe

The S23 sample ran the command and then read `RC=$?` with only `set -u`. If the caller had
`set -e`, a failing command aborted the shell **before** `RC=$?` was read, so a failing run
could lose its exit status or skip capture. The sample also merged streams and added several
metadata fields only after naming the output. §2.2 fixes all three: errexit is disabled around
the command and restored; stdout, stderr and metadata are written to unique temporaries before
publication; and publication is a hard-link no-clobber operation that refuses an existing path.

### 2.2 `capture` function (no-clobber, correct exit, separate streams)

```bash
#!/usr/bin/env bash
set -u
OUT_DIR="${OUT_DIR:-phase5-results}"
mkdir -p "$OUT_DIR"

# capture LABEL -- command args...
# Produces LABEL.stdout, LABEL.stderr, LABEL.txt (metadata + both streams, published last).
# Returns the command's exit code. Wrap calls as `capture ... || true` when the caller has
# set -e and must continue to later criteria regardless of this result.
capture() {
  local label="$1"; shift
  local base="$OUT_DIR/$label"
  local out="$base.txt"
  for f in "$base.txt" "$base.stdout" "$base.stderr"; do
    if [ -e "$f" ]; then echo "REFUSE (no-clobber): $f exists" >&2; return 2; fi
  done

  local t_out t_err t_meta t_comb
  t_out="$(mktemp "$OUT_DIR/.${label}.stdout.XXXXXX")" || return 2
  t_err="$(mktemp "$OUT_DIR/.${label}.stderr.XXXXXX")" || return 2
  t_meta="$(mktemp "$OUT_DIR/.${label}.meta.XXXXXX")" || return 2
  t_comb="$(mktemp "$OUT_DIR/.${label}.comb.XXXXXX")" || return 2

  local had_e=0; case "$-" in *e*) had_e=1;; esac
  set +e
  local start end rc
  start="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  "$@" >"$t_out" 2>"$t_err"
  rc=$?
  end="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  [ "$had_e" -eq 1 ] && set -e

  {
    echo "label: $label"
    echo "utc_start: $start"
    echo "utc_end: $end"
    echo "host: $(uname -srmo)"
    echo "working_directory: $PWD"
    echo "command: $*"
    echo "exit_code: $rc"
    echo "head: $(git rev-parse HEAD 2>/dev/null || echo n/a)"
    echo "interpreter: ${PY_INTERPRETER:-.venv/bin/python}"
    echo "python_version: $(${PY_INTERPRETER:-.venv/bin/python} --version 2>&1 || true)"
    echo "snapshot_hashes: see the companion snapshot artifact"
  } >"$t_meta"

  { cat "$t_meta"; echo "----- stdout -----"; cat "$t_out";
    echo "----- stderr -----"; cat "$t_err"; } >"$t_comb"

  if ! ln "$t_out" "$base.stdout"; then echo "REFUSE: $base.stdout appeared" >&2; return 2; fi
  if ! ln "$t_err" "$base.stderr"; then echo "REFUSE: $base.stderr appeared" >&2; return 2; fi
  if ! ln "$t_comb" "$out"; then echo "REFUSE: $out appeared" >&2; return 2; fi
  rm -f "$t_out" "$t_err" "$t_meta" "$t_comb"
  return "$rc"
}
```

`ln` is the no-clobber step: it fails if the destination exists, so old evidence is never
overwritten. The `rm` removes only the unique temporaries created by this invocation.

### 2.3 JSON evidence pattern

For a JSON producer, keep the JSON in its own file, validate it **before** publication, and
publish stderr/meta as sidecars (never prepend a text header to JSON):

```bash
OUT_DIR=phase5-results
label="c14-phase4-schema-fixture-$(date -u +%Y%m%dT%H%M%SZ)"
t_json="$(mktemp "$OUT_DIR/.${label}.json.XXXXXX")"
t_err="$(mktemp "$OUT_DIR/.${label}.stderr.XXXXXX")"
set +e
uv run python - <<'PY' >"$t_json" 2>"$t_err"
# ... producer ...
PY
rc=$?
set -e
if ! python3 -m json.tool "$t_json" >/dev/null; then
  echo "INVALID JSON; refusing publication" >&2
  rc=3
fi
if [ ! -e "$OUT_DIR/${label}.json" ]; then ln "$t_json" "$OUT_DIR/${label}.json"; else echo "REFUSE: exists" >&2; fi
if [ ! -e "$OUT_DIR/${label}.stderr.txt" ]; then ln "$t_err" "$OUT_DIR/${label}.stderr.txt"; else echo "REFUSE: exists" >&2; fi
rm -f "$t_json" "$t_err"
exit "$rc"
```

### 2.4 Rules

- Never overwrite existing evidence; review it first and choose a new dated/versioned name, or
  obtain explicit authorization to replace it.
- Capture stdout and stderr separately **and** the exit code, including on failure.
- Every artifact must carry the reviewed snapshot identity, interpreter/tool versions, host,
  UTC window, exact command, working directory and exit code.
- For matrix runs use a distinct filename per actual `(OS, Python, MEMDIO_USE_RUST)` tuple;
  never label a local cell as another host/version.
- Update `phase5-results/INDEX.md` only after reviewing output, metadata, exit code and
  no-overwrite status. Do not claim files are committed.

---

## 3. Native build setup (and build-input identity)

A native-dependent positive run must use the selected interpreter's environment. After
reviewing/authorizing a build, from repository root:

```bash
. .venv/bin/activate
python --version
python -m maturin --version
(cd memdio-rs && python -m maturin develop --locked)
python -c 'import memdio_rs_native; print(memdio_rs_native.__file__)'
python - <<'PY'
from tests._parity_native import find_extension
p = find_extension()
print(f"tests._parity_native.find_extension() -> {p!r}")
assert p is not None
PY
MEMDIO_PARITY_REQUIRE=1 python -m pytest -q tests/test_native_python_byte_parity.py
```

Immediately capture §1.4 (loaded `.so` path + sha256, ABI suffix, maturin command, Rust
toolchain, build-input hashes). Rebuild when Rust implementation, Cargo manifest/lockfile,
`build.rs`, build config, Python/native binding, or interpreter/ABI changes. A test-only edit
does not inherently require a rebuild unless it changes build inputs or the observed extension
is stale. A rebuilt extension does not establish other matrix cells.

---

## 4. c1–c3 and c4–c7: local versus CI acceptance

### 4.1 c1–c3 (local-only proofs, exact commands)

- **c1:** `python memdio-rs/tests/gen_parity_goldens.py --check` from root; exit 0, no drift.
  Pin the reviewed interpreter explicitly (e.g. `.venv/bin/python ...`) and record it. Check
  mode only; do not run the generator's write mode here.
- **c2:** `(cd memdio-rs && cargo test --locked --test byte_parity)`; exit 0 on the actual host.
- **c3:** with the correct native extension built and the locator verified (§3):
  `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`;
  exit 0. Retain output, skips and warnings as observed.

### 4.2 c4–c7 are **local-only**, one host record each — not 16/16/16/8 local records

`plans/phase5-exit-criteria.md:8–11` marks criteria 4, 5, 6 and 7 **Local-only**:

| Criterion | Exit-criteria proof (run from repo root) | Local-only |
|---|---|---|
| c4 | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` | yes |
| c5 | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` | yes |
| c6 | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` | yes |
| c7 | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | yes |

Run with the reviewed interpreter pinned explicitly (`.venv/bin/python -m pytest`). One
successful local run per criterion, on the true host, is the acceptance. Do **not** require
16/16/16/8 local cell records; the 16-cell matrix is not a local proof obligation.

### 4.3 Name local evidence for the true host

Name each local artifact with the actual host token and mode, for example
`phase5-results/c4-codec-matrix-local-USE_RUST0-py3.11-debian12-x86_64.txt` (and
`USE_RUST1` if the optional second mode is run). Record `platform.platform()`,
`/etc/os-release` `ID`/`VERSION_ID`, `sys.executable`, `sys.version`, and the explicit
`MEMDIO_USE_RUST` value inside the artifact. Never label a Debian/Linux run as `ubuntu` or
`macos`; do not manufacture filenames for unrun cells.

### 4.4 CI's 16 cells are **criterion 13** evidence, and CI's command is filtered

The 16 hosted cells (OS `{ubuntu-latest, macos-latest}` × Python `{3.11,3.12,3.13,3.14}` ×
`MEMDIO_USE_RUST` `{0,1}`) are criterion 13 evidence, not c4–c7 local proof.

CI's parity job runs one combined, filtered command (`.github/workflows/parity.yml`, `Parity
pytest` step):

```bash
pytest -q tests/test_native_python_byte_parity.py \
         tests/test_codec_parity_matrix.py \
         tests/test_codec_determinism.py \
         tests/test_loader_pipeline_parity.py \
         -k "not test_c6_1mib" \
         --junitxml="$PWD/junit.xml"
```

That is **not** byte-identical to the exit-criteria full-file commands above. The filter
`-k "not test_c6_1mib"` is currently a **no-op**: the two 1 MiB IDs are
`tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib` and
`tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib`, neither of which contains the
contiguous substring `test_c6_1mib` (`plans/review-p5-c8-ready-check-s23.md` G6). It is an
open, separately-owned workflow issue; do not infer a CI exclusion from that selector either
way.

Regardless of the selector, **CI logs are not a substitute for the local c4–c7 proofs**. In
particular, CI does not establish the local c6 full-file result. Keep the CI job artifacts as
c13 evidence (§7) and the local full-file runs as c4–c7 evidence.

### 4.5 Optional extra local cells

Running both `MEMDIO_USE_RUST=0` and `=1` locally for c4–c6 is optional extra coverage. It must
not become an unstated acceptance gate; the required local proof is the exit-criteria command
in §4.2.

---

## 5. c8 — executable causal recipe (fresh tree, clean environment, specific failure)

This is the executable form. It creates/uses only uniquely named `/tmp/opencode` scratch paths
and never modifies the repository. Capture every `rc`; record actual results rather than
assuming them.

```bash
ROOT="$(pwd)"
BASE="$(mktemp -d /tmp/opencode/p5-c8-s24.XXXXXX)"
REPO="$BASE/repo"; VENV="$BASE/venv"; HOME_DIR="$BASE/home"; LOGDIR="$BASE/logs"
mkdir -p "$REPO" "$HOME_DIR" "$LOGDIR"
echo "scratch_root=$BASE" | tee "$LOGDIR/scratch-root.txt"

# 1) Complete isolated source copy (same set as the CI red leg: memdio memdio_rs tests pyproject.toml)
cp -a memdio memdio_rs tests pyproject.toml "$REPO/"
# Exclusions: no .venv, target, wheels, or installed native artifacts in the scratch tree.
if find "$REPO" \( -name '.venv' -o -name 'target' -o -name '*.so' -o -name '*.whl' \
     -o -name 'memdio_rs_native*' \) -print | grep -q .; then
  echo "FAIL: native/build artifact present in scratch tree" >&2
  find "$REPO" \( -name '.venv' -o -name 'target' -o -name '*.so' -o -name '*.whl' \
    -o -name 'memdio_rs_native*' \) -print >&2
  exit 3
fi

# 2) Hash the copied inputs and compare with the reviewed source snapshot.
( cd "$ROOT" && sha256sum tests/_parity_native.py tests/test_native_python_byte_parity.py \
    memdio/core/ecc.py pyproject.toml ) | tee "$LOGDIR/source-hashes.txt"
( cd "$REPO" && sha256sum tests/_parity_native.py tests/test_native_python_byte_parity.py \
    memdio/core/ecc.py pyproject.toml ) | tee "$LOGDIR/scratch-hashes.txt"
diff -u "$LOGDIR/source-hashes.txt" "$LOGDIR/scratch-hashes.txt"

# 3) Fresh venv with only Python test/runtime dependencies (no Rust wheel built here).
python3 -m venv --clear "$VENV" >"$LOGDIR/venv-setup.log" 2>&1
"$VENV/bin/pip" install -q pytest numpy reedsolo >>"$LOGDIR/venv-setup.log" 2>&1
"$VENV/bin/python" -c 'import sys,pytest,numpy,reedsolo; print(sys.version); print(pytest.__version__, numpy.__version__, getattr(reedsolo,"__version__","unknown"))' \
  | tee "$LOGDIR/versions.txt"

# 4) Locator/absence probe. Unset MEMDIO_PARITY_REQUIRE here too; it must not leak in.
cd "$REPO"
env -u PYTHONPATH -u PYTHONHOME -u PYTHONUSERBASE -u VIRTUAL_ENV -u CONDA_PREFIX \
    -u MEMDIO_USE_RUST -u MEMDIO_PARITY_REQUIRE \
    HOME="$HOME_DIR" PYTHONNOUSERSITE=1 PATH="$VENV/bin:/usr/bin:/bin" \
    "$VENV/bin/python" - <<'PY' 2>&1 | tee "$LOGDIR/locator.log"
import importlib.util
from tests._parity_native import find_extension, load_native, NativeExtensionRequired
assert importlib.util.find_spec("memdio_rs_native") is None, "find_spec found a native module"
assert find_extension() is None, find_extension()
try:
    load_native()
except NativeExtensionRequired as exc:
    print("NativeExtensionRequired:", exc)
else:
    raise SystemExit("load_native() unexpectedly succeeded")
print("locator probe PASS")
PY

# 5) Red leg B: whole file with the require flag; nonzero and the specific setup error.
set +e
env -u PYTHONPATH -u PYTHONHOME -u PYTHONUSERBASE -u VIRTUAL_ENV -u CONDA_PREFIX \
    -u MEMDIO_USE_RUST HOME="$HOME_DIR" PYTHONNOUSERSITE=1 PATH="$VENV/bin:/usr/bin:/bin" \
    MEMDIO_PARITY_REQUIRE=1 \
    "$VENV/bin/python" -m pytest -q tests/test_native_python_byte_parity.py \
    >"$LOGDIR/red-whole.log" 2>&1
rc_whole=$?
set -e
cat "$LOGDIR/red-whole.log"
echo "red-whole exit: $rc_whole" | tee -a "$LOGDIR/red-whole.log"
test "$rc_whole" -ne 0
grep -q "NativeExtensionRequired" "$LOGDIR/red-whole.log"
grep -q "compiled memdio_rs_native extension not found" "$LOGDIR/red-whole.log"
grep -q "ERROR at setup of" "$LOGDIR/red-whole.log"
! grep -q "ERROR collecting" "$LOGDIR/red-whole.log"
! grep -q "ModuleNotFoundError" "$LOGDIR/red-whole.log"

# 6) Red leg A: identified native-dependent test; nonzero and the same specific cause.
set +e
env -u PYTHONPATH -u PYTHONHOME -u PYTHONUSERBASE -u VIRTUAL_ENV -u CONDA_PREFIX \
    -u MEMDIO_USE_RUST HOME="$HOME_DIR" PYTHONNOUSERSITE=1 PATH="$VENV/bin:/usr/bin:/bin" \
    MEMDIO_PARITY_REQUIRE=1 \
    "$VENV/bin/python" -m pytest -q \
    "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5" \
    >"$LOGDIR/red-target.log" 2>&1
rc_target=$?
set -e
cat "$LOGDIR/red-target.log"
echo "red-target exit: $rc_target" | tee -a "$LOGDIR/red-target.log"
test "$rc_target" -ne 0
grep -q "NativeExtensionRequired" "$LOGDIR/red-target.log"
grep -q "compiled memdio_rs_native extension not found" "$LOGDIR/red-target.log"
grep -q "ERROR at setup of test_zlib_stream_c0_c5" "$LOGDIR/red-target.log"
! grep -q "ERROR collecting" "$LOGDIR/red-target.log"
! grep -q "ModuleNotFoundError" "$LOGDIR/red-target.log"

# 7) Flag-unset control: MEMDIO_PARITY_REQUIRE must be explicitly unset, not merely "not set".
set +e
env -u PYTHONPATH -u PYTHONHOME -u PYTHONUSERBASE -u VIRTUAL_ENV -u CONDA_PREFIX \
    -u MEMDIO_USE_RUST -u MEMDIO_PARITY_REQUIRE \
    HOME="$HOME_DIR" PYTHONNOUSERSITE=1 PATH="$VENV/bin:/usr/bin:/bin" \
    "$VENV/bin/python" -m pytest -q \
    "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5" \
    >"$LOGDIR/control.log" 2>&1
rc_control=$?
set -e
cat "$LOGDIR/control.log"
echo "control exit: $rc_control" | tee -a "$LOGDIR/control.log"
test "$rc_control" -eq 0
grep -qi "skipped" "$LOGDIR/control.log"
! grep -q "ERROR collecting" "$LOGDIR/control.log"
! grep -q "ModuleNotFoundError" "$LOGDIR/control.log"

# 8) Paired green control in the repo .venv (same snapshot/interpreter as c3).
cd "$ROOT"
env -u PYTHONPATH MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q \
  tests/test_native_python_byte_parity.py | tee "$LOGDIR/green.log"
test "${PIPESTATUS[0]}" -eq 0
env -u PYTHONPATH .venv/bin/python -c \
  "from tests._parity_native import find_extension; p=find_extension(); print(p); assert p" \
  | tee "$LOGDIR/green-extension.txt"
sha256sum "$(env -u PYTHONPATH .venv/bin/python -c \
  'from tests._parity_native import find_extension; print(find_extension())')" \
  | tee "$LOGDIR/green-extension.sha256"
```

Acceptance for c8: (a) locator probe proves `find_spec is None`, `find_extension() is None`,
and `load_native()` raises `NativeExtensionRequired`; (b) both red legs are nonzero **and** the
failure text is the specific native-required setup error, with no collection/import error;
(c) the flag-unset control exits 0 with a skip (and `MEMDIO_PARITY_REQUIRE` was explicitly
unset); (d) the paired green run on the repo `.venv` exits 0 and its extension hash/path is
recorded against the same snapshot/interpreter as c3. Any arbitrary nonzero is **not** proof.

The scratch root, venv and home are state-changing; keep them unique and retain the logs. Do
**not** clean up automatically. Cleanup requires separate authorization and may remove only the
uniquely named `$BASE` created by this run after verifying its exact path.

---

## 6. c12 — all five Rust gates, with **no** wrapper bypass

Criterion 12 is green **only if all five independent commands exit 0**, run sequentially in
`memdio-rs/`: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`,
`cargo test --locked`, `cargo machete`, `cargo deny check`. No optional tools, skipped steps,
partial passes, or "continue despite failure". Record each command, exact exit code,
stdout/stderr, versions, host and UTC interval.

**Wrapper diagnosis is restricted.** `rust-ai-tooling.md:25` says: "Never modify or disable
kache's wrapper configuration; never set/unset `RUSTC_WRAPPER`." Line 79 says environment
questions go to `ohmyrust audit` / `ohmyrust doctor` (the first diagnostic, "not manual wrapper
surgery"), and line 85 says "Never disable kache." Therefore:

- **Do not** run `RUSTC_WRAPPER= ...`, do not unset `RUSTC_WRAPPER`, and do not disable kache.
- Before the run, confirm no concurrent Cargo/rustc build is running and re-run sequentially.
  Diagnose with the permitted tooling (`ohmyrust doctor`, `ohmyrust doctor --probe`,
  `ohmyrust audit`, `kache stats`, `kache explain`) and capture that output.
- If a wrapper/infrastructure failure persists after permitted diagnosis, record it and leave
  **c12 BLOCKED**. A blocked gate is acceptable; a wrapper bypass is not.
- Do not edit source or config under this checklist. If clippy reports source lints, record
  paths/messages and report them before any authorized edit.

The current observed state must be re-verified, not repeated from S23. In particular, S23's
claim that `deny.toml` rejects a `"MIT/Apache-2.0"` expression is not current: the `deny.toml`
present on 2026-12-17 lists `MIT` and `Apache-2.0` as separate allowed entries (and is
untracked, `??`). Record the actual `cargo deny check` output before asserting any failure.

---

## 7. c13 — executable CI evidence gate (16 cells) with provenance matching

`gh run list --limit 1` is insufficient. c13 needs an authenticated `gh` and an immutable target
SHA equal to the reviewed snapshot, or the gate is **BLOCKED**.

### 7.1 Run lookup pinned to the reviewed SHA

```bash
EXPECTED_SHA="<reviewed snapshot HEAD>"
gh auth status
gh run list --workflow parity.yml --commit "$EXPECTED_SHA" \
  --json databaseId,headSha,event,status,conclusion,workflowName,url,attempt,createdAt \
  --limit 100 > /tmp/opencode/c13-run-list.json
```

Select a run whose `headSha` equals `EXPECTED_SHA`, workflow is Parity, and status is
completed. Do not silently select another branch/SHA or the newest unrelated run.

### 7.2 Run, jobs, artifacts and logs

```bash
RUN_ID="<selected databaseId>"
OWNER_REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner)"
gh api "repos/$OWNER_REPO/actions/runs/$RUN_ID"            > /tmp/opencode/c13-run.json
gh api "repos/$OWNER_REPO/actions/runs/$RUN_ID/jobs?per_page=100" > /tmp/opencode/c13-jobs.json
gh api "repos/$OWNER_REPO/actions/runs/$RUN_ID/artifacts?per_page=100" \
                                                           > /tmp/opencode/c13-artifacts.json
# Job logs are not artifacts: gh run download retrieves uploaded artifacts only.
gh run view "$RUN_ID" --log > /tmp/opencode/c13-run.log
# Per-job logs (including the guard/red-leg job) when needed:
# gh run view --job "$JOB_ID" --log > "/tmp/opencode/c13-job-$JOB_ID.log"
```

Download artifacts into a **fresh, non-existent** directory, then publish under
`phase5-results/ci/$RUN_ID/` only if that path does not already exist:

```bash
DEST="$(mktemp -d /tmp/opencode/c13-art.XXXXXX)"
gh run download "$RUN_ID" --dir "$DEST"
ls -laR "$DEST"
if [ -e "phase5-results/ci/$RUN_ID" ]; then
  echo "REFUSE (no-clobber): phase5-results/ci/$RUN_ID exists" >&2
else
  mkdir -p "phase5-results/ci"
  cp -a "$DEST" "phase5-results/ci/$RUN_ID"
fi
```

### 7.3 Executable validation

Run this against the saved JSON (it exits nonzero on any mismatch):

```bash
python3 - "$EXPECTED_SHA" /tmp/opencode/c13-run.json /tmp/opencode/c13-jobs.json <<'PY'
import json, re, sys
expected_sha, run_path, jobs_path = sys.argv[1], sys.argv[2], sys.argv[3]
run = json.load(open(run_path))
jobs = json.load(open(jobs_path))["jobs"]
errors = []

if run.get("head_sha") != expected_sha:
    errors.append(f"head_sha {run.get('head_sha')} != {expected_sha}")
if run.get("status") != "completed":
    errors.append(f"run status {run.get('status')} != completed")
if run.get("conclusion") != "success":
    errors.append(f"run conclusion {run.get('conclusion')} != success")

pattern = re.compile(r"^(ubuntu-latest|macos-latest) py(3\.1[1-4]) rust=([01])$")
expected = {(os_, py, rust)
            for os_ in ("ubuntu-latest", "macos-latest")
            for py in ("3.11", "3.12", "3.13", "3.14")
            for rust in ("0", "1")}
seen = {}
for job in jobs:
    m = pattern.match(job.get("name", ""))
    if not m:
        errors.append(f"unexpected job name: {job.get('name')!r}")
        continue
    key = (m.group(1), m.group(2), m.group(3))
    if key in seen:
        errors.append(f"duplicate target: {key}")
    seen[key] = job
    if job.get("status") != "completed":
        errors.append(f"{key}: status {job.get('status')} != completed")
    if job.get("conclusion") != "success":
        errors.append(f"{key}: conclusion {job.get('conclusion')} != success")
    if job.get("run_attempt") != run.get("run_attempt"):
        errors.append(f"{key}: run_attempt {job.get('run_attempt')} != run {run.get('run_attempt')}")

missing, extra = expected - set(seen), set(seen) - expected
if missing:
    errors.append(f"missing targets: {sorted(missing)}")
if extra:
    errors.append(f"extra/unknown targets: {sorted(extra)}")
if len(jobs) != 16:
    errors.append(f"job count {len(jobs)} != 16")

red = seen.get(("ubuntu-latest", "3.11", "0"))
red_step = None
if red:
    red_step = next((s for s in red.get("steps", [])
                     if s.get("name") == "Native-required gate (red leg)"), None)
if not red_step:
    errors.append("red-leg job/step not found (ubuntu-latest py3.11 rust=0)")
elif red_step.get("conclusion") != "success":
    errors.append(f"red-leg step conclusion {red_step.get('conclusion')} != success")

print(json.dumps({
    "ok": not errors,
    "errors": errors,
    "job_count": len(jobs),
    "observed_targets": sorted(f"{o} py{p} rust={r}" for (o, p, r) in seen),
}, indent=2))
sys.exit(0 if not errors else 1)
PY
```

The red leg is a step inside the `ubuntu-latest py3.11 rust=0` matrix job, not an extra matrix
cell. Inspect the red-leg step's success and its log (the step asserts the specific
native-required diagnostic; see §5) as the relevant guard evidence.

### 7.4 Provenance: the run SHA must match the reviewed snapshot

A dirty local snapshot plus `headSha == EXPECTED_SHA` does **not** establish that CI tested the
same inputs. Record:

```bash
git show "$EXPECTED_SHA:.github/workflows/parity.yml" | sha256sum
sha256sum .github/workflows/parity.yml
git diff --quiet "$EXPECTED_SHA" -- .github/workflows/parity.yml memdio-rs memdio memdio_rs \
  tests scripts pyproject.toml uv.lock PARITY.md decisions.md phase4-results; echo "diff_rc=$?"
git ls-files --others --exclude-standard
```

Rules:

- For every tracked input, `git diff --quiet "$EXPECTED_SHA" -- <input>` must exit 0 (no
  difference) for the run to represent the reviewed snapshot.
- **Untracked** inputs cannot exist in a CI checkout at all. If any reviewed input is untracked
  (this checkout has `deny.toml` untracked and workflow/verify-script modifications), CI at
  `EXPECTED_SHA` cannot cover it. Either commit the exact reviewed content and rerun CI at that
  SHA, or **label c13 as evidence for a different revision** and keep c13 BLOCKED for the dirty
  local snapshot. Do not claim c13 green for a dirty snapshot.
- The workflow file hash at `EXPECTED_SHA` must equal the local reviewed workflow hash; if it
  does not, the CI matrix/guards differ from the reviewed workflow and c13 is a different
  revision.

### 7.5 BLOCKED conditions

If `gh` is unavailable/unauthenticated, the run is missing, artifacts or job logs are
inaccessible, any target is missing/duplicate/failed/cancelled/in-progress, the run conclusion is
not `success`, the red-leg step is not successful, or the provenance in §7.4 fails, **c13 is
BLOCKED**, not green. A run conclusion alone or a green check mark is not enough.

---

## 8. c14 — Phase 4 fixture schema and CLI contract

Do not use the nonexistent `aggregate` CLI subcommand or top-level `accuracy` path. The current
fixtures store accuracy at `workloads.<short|long>.accuracy`; the four exact inputs are:

- `phase4-results/mac2/results/short/postfix-parity-mac.json`
- `phase4-results/mac2/results/long/postfix-parity-mac.json`
- `phase4-results/a37/results/short/postfix-parity-a37.json`
- `phase4-results/a37/results/long/postfix-parity-a37.json`

Use the direct committed-fixture proof below (no reaggregation). From repository root, capture
the output of this exact Python heredoc to a fresh non-existing
`phase5-results/c14-phase4-schema-fixture-<UTC>.json`; the script emits valid JSON including
command, interpreter, host, UTC, each path/result, exit status and overall verdict. It checks
both workload records and absence of flat `accuracy.decode_errors_total`, plus the CLI contract
that `run_repeats.py --help` offers options and no `aggregate` subcommand. Any failed assertion
yields exit 1 and JSON failure evidence, not a misleading text pass.

```bash
uv run python - <<'PY'
import datetime, json, platform, subprocess, sys
from pathlib import Path
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
paths = [
    ("phase4-results/mac2/results/short/postfix-parity-mac.json", "short"),
    ("phase4-results/mac2/results/long/postfix-parity-mac.json", "long"),
    ("phase4-results/a37/results/short/postfix-parity-a37.json", "short"),
    ("phase4-results/a37/results/long/postfix-parity-a37.json", "long"),
]
results, failures = [], []
for name, workload in paths:
    checks = {}
    try:
        data = json.loads(Path(name).read_text())
        acc = data["workloads"][workload]["accuracy"]
        checks = {
            "python_status_PASS": acc["python"]["status"] == "PASS",
            "rust_status_PASS": acc["rust"]["status"] == "PASS",
            "wrong_fraction_max_zero": acc["wrong_fraction_max"] == 0.0,
            "known_divergences_empty": acc["known_divergences"] == [],
            "python_decode_errors_zero": acc["python"]["decode_errors_total"] == 0,
            "rust_decode_errors_zero": acc["rust"]["decode_errors_total"] == 0,
            "flat_decode_errors_total_absent": "decode_errors_total" not in acc,
        }
    except Exception as exc:
        checks = {"parse_or_schema_error": f"{type(exc).__name__}: {exc}"}
    failed = [k for k, v in checks.items() if v is not True]
    if failed:
        failures.append({"path": name, "failed": failed})
    results.append({"path": name, "workload": workload, "checks": checks,
                    "verdict": "PASS" if not failed else "FAIL"})
help_run = subprocess.run([sys.executable, "memdio-rs/bench/run_repeats.py", "--help"],
                          text=True, capture_output=True)
help_text = help_run.stdout + help_run.stderr
cli = {"command": f"{sys.executable} memdio-rs/bench/run_repeats.py --help",
       "exit_code": help_run.returncode,
       "help_mentions_aggregate_subcommand": "aggregate" in help_text.lower(),
       "verdict": "PASS" if help_run.returncode == 0 and "aggregate" not in help_text.lower() else "FAIL"}
if cli["verdict"] != "PASS":
    failures.append({"path": "memdio-rs/bench/run_repeats.py --help", "failed": ["CLI contract"]})
end = datetime.datetime.now(datetime.timezone.utc).isoformat()
out = {"criterion": 14, "command": "uv run python - <<'PY' (c14 direct fixture schema check)",
       "python": sys.version, "executable": sys.executable, "host": platform.platform(),
       "utc_start": start, "utc_end": end, "fixtures": results, "cli_contract": cli,
       "failures": failures, "exit_code": 1 if failures else 0,
       "verdict": "FAIL" if failures else "PASS"}
print(json.dumps(out, indent=2, sort_keys=True))
sys.exit(out["exit_code"])
PY
```

Preserve the script's stdout as JSON and stderr separately; capture exit status without losing
it (see §2). Review that the saved artifact parses as JSON. This direct-fixture approach does
not claim reaggregation equality. If a future authorized c14 check instead calls
`run_repeats.aggregate(round_docs)`, it must compare the regenerated `accuracy` block exactly to
the committed aggregate block in addition to the six field checks and flat-field absence. There
is no `aggregate` CLI command.

---

## 9. c16 — manual divergence review

Review the shipped Python/native paths and relevant decisions for the exact stable source
snapshot. Record paths reviewed, intentional differences, rationale, approved `decisions.md`
entry IDs, and evidence references. A missing decision/evidence reference, unreviewed dirty
input, or unresolved divergence is not green. Capture a dated review note; do not alter
source/decisions in this step.

---

## 10. Conservative dependency map after changes

Reassess dependencies from the actual diff and test inputs; this map is a floor, not permission
to skip affected evidence. Any source/fixture/config/workflow/dependency change invalidates
prior evidence that consumes it. Rebuild the native extension when any native build input or
ABI/interpreter changes; rerun c3 and affected native-dependent tests. Rerun a fresh matching CI
run for any workflow, matrix, source, test, dependency, fixture, or build change that affects
c13.

| Changed input | Minimum affected evidence to reassess/rerun |
|---|---|
| Golden generator or golden vectors | c1; c2/c3/c4/c5/c6/c7/c8 and c13 if parity outputs, fixtures, or CI inputs may change. Recheck determinism hashes. |
| Rust source, bindings, Cargo manifest/lock, `build.rs`, Rust build config/toolchain | Rebuild native; c2, c3, c4, c5, c6, c7, c8 paired proof, c12; c13 fresh matching SHA. Also c1 if the generator's Rust side changes and c14/c16 if relevant. |
| Python implementation (`memdio/`, `memdio_rs/`, encoder/loader) or native locator/helper | c3, c4, c5, c6, c7, c8, plus c9/c10/c11 as relevant; rebuild only if native build inputs/ABI changed; c13 fresh run. Reassess c1, c14, c16 when applicable. |
| Any parity test/helper, pytest config, pyproject/dependencies/lockfile | Every criterion consuming the changed test/config/dependency, typically c3–c8 and c13; regenerate affected cell evidence. Rebuild native only if build inputs or ABI changed. Reassess c1/c9–c11/c14/c16 based on actual dependency. |
| CI workflow/matrix/tool setup/artifact upload | c13 always; inspect actual matrix/artifacts and rerun the workflow at the reviewed SHA. Reassess c1–c8/c12 if their execution or proof changed. |
| Phase 4 fixture, round file, aggregator code/schema | c14 including exact fixture set/CLI contract; if reaggregation used, compare output accuracy block exactly to the committed aggregate. Reassess c16. |
| `PARITY.md` or documented test-set filenames | c15 and c16; c13 only if workflow/test collection changed. |
| `decisions.md` or intentional exception | c16 and any criterion/evidence relying on that decision. |
| Rust formatting/lint/dependency policy config (`deny.toml`) | c12 all five steps; do not count a prior partial run. |

If impact is uncertain, rerun the broader affected criterion set rather than infer independence.
Preserve old logs; produce new versioned artifacts and update the index only after review.

---

## 11. Read-only versus state-changing actions; acceptance

Read-only: status/diff/hash review, version queries, fixture inspection, workflow/run metadata
queries, and reading existing evidence. State-changing: test/build commands (caches/targets),
`maturin develop` (active venv), package installs (environments), scratch copy/venv creation,
`gh run download` (artifacts), and evidence writes. Obtain authorization for those actions and
list them accurately in the run record. Do not state evidence is committed unless separately
verified with `git ls-files`/repository history; presence on disk is not commitment.

**Final acceptance requires:**

- A stable, reviewed input snapshot with the §1 hashes (including staged changes), tool
  versions and the loaded native binary hash/path/build identity.
- c1–c3 exact local exits.
- **c4–c7 as local-only proofs**: one successful run per criterion on the true host, named for
  that host, using the exact full-file commands in §4.2. **Do not require 16/16/16/8 local cell
  records**; the 16 hosted cells are c13 evidence.
- Paired causal c8: locator absence, specific native-required setup failures on both red legs,
  explicit `MEMDIO_PARITY_REQUIRE`-unset skip control, and a green control matching the c3
  snapshot/interpreter.
- c12 all five commands exit 0, with wrapper diagnosis restricted to permitted tooling; if the
  wrapper blocks the run, c12 is BLOCKED (never bypassed).
- c13 exact immutable `EXPECTED_SHA` equal to the reviewed snapshot, exactly 16 unique
  successful targets, run conclusion `success`, matching attempts, successful red-leg step,
  artifact inventory and separately fetched job logs, with the §7.4 provenance match. If the
  snapshot is dirty or the workflow/fixtures differ from the run SHA, c13 is labelled as a
  different revision and is BLOCKED for that snapshot.
- c14 valid JSON covering all four fixture/workload pairs and the CLI contract.
- c16 completed review.

Any missing evidence, skipped required test, stale/unmatched run, nonzero required exit,
invalid or clobbered evidence, or incomplete metadata is FAIL/BLOCKED, not PASS.

---

## References

- `plans/phase5-exit-criteria.md` (criteria 4–7 local-only at L8–11; c13 at L17; c14 at L18)
- `plans/review-p5-rerun-checklist-fix-s24.md` (this revision's input)
- `plans/work-p5-rerun-checklist-s23.md` (superseded history; c14 checker reused)
- `.github/workflows/parity.yml` (`Parity pytest` filter; red-leg step)
- `tests/_parity_native.py` (`find_extension`, `load_native`, `NativeExtensionRequired`)
- `memdio-rs/bench/run_repeats.py` (imported by the determinism test)
- `rust-ai-tooling.md` L25, L79, L85 (wrapper/kache rules)
- `plans/review-p5-c8-ready-check-s23.md` G6 (the `-k "not test_c6_1mib"` selector is a no-op)

**Status:** corrected rerun procedure; execution requires reviewed inputs and the applicable
authorization. **Date:** 2026-12-17.

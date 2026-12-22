# Phase 3 — Mac Mini remote build + verify runbook (D-7)

**Status: READ-ONLY RUNBOOK. NOT EXECUTED. NO BUILD AUTHORIZED.** No wheel was built, no benchmark
was run, no host was mutated, no secret was printed or persisted while writing this document. The
only remote work performed was one-shot, read-only SSH **inspection** (§1) used to ground the
preconditions and the toolchain-bootstrap wording. Process registration: none started.

**Authority boundary (supervisor ruling, 2026-12-12):**

- **No Agent37 instance may be created, started or deleted.** Agent37 creation is **not
  authorized; it requires explicit user approval.** Nothing in this document may be read as
  granting that.
- **Mac Mini SSH is read-only inspection** unless a task **explicitly** authorizes a build. No such
  authorization exists, so every command in §3–§8 below is **documentation of a contingent
  procedure, not permission to run it.**
- Running the build requires explicit user approval of the source SHA, the target cell and the
  external-machine access. Absent that approval: readers may run §1-style inspection only.

- **Scope (contingent, not authorized):** after explicit user approval, build one candidate native
  wheel for `macOS arm64 / CPython 3.12` on the Mac Mini, verify its provenance, portability and
  importability, pull the bytes back, then clean up. Until that approval, this section describes a
  procedure that must not be run.
- **Not in scope:** CI matrix cells, Linux wheel, pure-Python wheel, any benchmark, any gate
  run, any release upload, any source edit.
- **Companions:** [wheel matrix](phase3-wheel-matrix.md) ·
  [Phase 3 CI analysis](phase3-ci-matrix-analysis.md) ·
  `E4 build runbook` (`../.cao-tasks/20261205-phase0-resume/e4-wheel-rebuild-runbook.md`, transient session artifact) ·
  [E6 Mac verification](e6-verify-mac.md) ·
  `source hash manifest` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt`, transient session artifact).

## 0. Authorization gates — nothing runs before these

1. **User authorization — NOT currently granted.** External-machine access (Mac Mini) and the build
   itself must be explicitly authorized by the user before any command in §3–§8 is executed. Until
   then Mac Mini access is read-only inspection only, and Phase 3 remains planning-only. Agent37
   instance creation is **not authorized; it requires explicit user approval** (and is not needed
   for this runbook at all).
2. **Source SHA — proposed, not yet approved.** This runbook pins `v0.2.0` → commit `b2467acacb42`
   (annotated tag object `2e64101`). The operator's `HEAD` is deliberately not fixed: any later
   commit is acceptable as long as `git diff --name-only v0.2.0..HEAD` touches **no** path listed
   in the §4 Step 4 freeze table (`memdio-rs/` sources, `memdio_rs/_loader.py`,
   `memdio_rs/__init__.py`). Changes elsewhere — `pyproject.toml` (relevant only to the
   *pure-Python* wheel), `memdio/`, `tests/`, CI, `plans/` — are not native-wheel build inputs.
   **If that diff shows a freeze-table path, stop; and if the user approves a different SHA,
   recompute §4 Step 1's tarball SHA-256 and the §4 Step 4 MD5 table before running anything.**
3. **ABI policy** from `phase3-wheel-matrix.md` (per-minor CPython, no `abi3`). This runbook builds
   exactly one cell: `cp312-cp312-macosx_11_0_arm64`.
4. **No benchmark / no gate.** This is a packaging-and-link-check task only.

## 1. Observed target state (read-only, 2026-12-12)

| Item | Observed value | Consequence for this runbook |
|---|---|---|
| Key-based SSH | `ssh -o BatchMode=yes qoneqttesting@100.109.161.3` → **works**, `KEY_OK` | Primary transport for transfer **and** build (§2.1) |
| Host key | already in local `~/.ssh/known_hosts` | no `accept-new` needed; keep strict checking |
| Host / OS / arch | `Qoneqts-Mac-mini.local`, `100.109.161.3`, macOS **26.5**, **arm64**, 12 cores | matches the `macosx_11_0_arm64` cell |
| `HOME` | `/Users/qoneqttesting` | all paths below |
| Rust | `~/.cargo/bin/rustc` **1.79.0**, `cargo` **1.79.0**, `rustup default = 1.79.0-aarch64-apple-darwin` | **toolchain already bootstrapped** — §3 becomes verification-only |
| Rust extras present | `cargo-clippy`, `cargo-fmt`, `rust-analyzer`, `rls`, `miri`, `rustfmt` | full-ish install, not `--profile minimal` |
| `~/.cargo` | 125 MB, `registry/{cache,index,src}` populated | crates.io deps already cached (build offline-tolerant); no cleanup needed unless user asks |
| Network | `pypi.org/simple` → 200; `static.crates.io` reachable | `pip install maturin==1.16.0` possible |
| Project Python | `~/memdio/.venv/bin/python` → **3.12.13** | cp312 ABI source of truth |
| maturin | `~/memdio/.venv/bin/python -m maturin --version` → **1.16.0** | pinned version already present |
| Xcode / CLT | `xcode-select -p` → `/Applications/Xcode.app/Contents/Developer`; `otool`, `nm`, `shasum`, `md5`, `tar`, `rsync`, `scp` all present | verification tooling available; no install |
| Disk (`~`) | 460 Gi total, **153 Gi free** (64 % used) | ample (build + registry < 1 Gi) |
| Stale workspaces | `/tmp/macrebuild`, `/tmp/macout`, `/tmp/e6mac` all **absent** | fresh paths below are safe; use new names anyway |
| Running processes | `pgrep -fl 'maturin|cargo|run_bench'` → **empty** | clean host, no collision |
| `~/memdio` checkout | branch `pref_v3_rebased`, commit `e6d7044`, only 3 untracked `run_*.sh`; **no `memdio-rs/`** | must **not** be used as build source; source is transferred (§4) |

**Interpretation:** the preflight blocker "no Rust toolchain on the Mac" recorded on 2026-12-05 is
now stale. The Mac Mini can build the wheel itself. The runbook keeps the bootstrap procedure in
§3 so a rebuilt/reset host is still covered, but on the current host §3 only verifies.

## 2. Connection

### 2.1 Primary: key-based SSH (installed, verified)

```bash
MAC=qoneqttesting@100.109.161.3
ssh -o BatchMode=yes -o ConnectTimeout=15 "$MAC" 'echo SSH_OK; uname -m; sw_vers -productVersion'
```

- `BatchMode=yes` is mandatory for automation: a missing/denied key must fail fast instead of
  hanging on a password prompt.
- Do **not** add `-o PubkeyAuthentication=no` here (that is the password helper's flag, §2.2).
- Keep `StrictHostKeyChecking` at its default (host key already known). Do not disable it.
- Every remote command in this runbook is one-shot; **no interactive shells, no `tmux`, no
  `nohup`** unless §5.4's detached fallback is explicitly chosen.

### 2.2 Fallback: password auth via `mac_ssh.py`

```bash
cd /Users/azhar/Documents/E-Drive/Projects/memdio
ENV_TOKEN=... python3 .cao-tasks/20261205-phase0-resume/mac_ssh.py '<remote shell command>'
```

- Credentials are fetched at runtime from `http://127.0.0.1:8765/env` (`MAC_MINI_SSH_USER`,
  `MAC_MINI_SSH_HOST`, `MAC_MINI_SSH_PASSWORD`); the password is redacted from output
  (`mac_ssh.py` L56–57). **Never** echo, log, or copy it; `ENV_TOKEN` must come from the
  environment, never a file in the repo.
- The remote command is one single-quoted argument. Quote inner commands accordingly, e.g.
  `mac_ssh.py 'cd /tmp/macp3 && shasum -a 256 memdio-src-v0.2.0.tar.gz'`.
- The helper appends `__EXIT__=<rc>` to its output — **treat a missing or non-zero `__EXIT__` as a
  failure**, not as success-by-default.
- **Hard limits (two distinct caps).** `mac_ssh.py`'s expect script sets `set timeout 40`
  (`mac_ssh.py:35`): if the remote command produces **no output for 40 s**, expect reports `TIMEOUT`
  and exits 124 — long before any total cap. A quiet `pip install`, a first `cargo` compile with no
  progress output, or a model download will hit that. Separately, `subprocess.run(..., timeout=600)`
  (`mac_ssh.py:53`) caps the whole call at 600 s. The helper also forces
  `-o PubkeyAuthentication=no`, i.e. password-only. **Therefore the build leg uses key-based SSH
  (§2.1), which has neither cap.** Password auth is the fallback for short preflight/verification/
  cleanup commands only; if the build must run under password auth, use the detached pattern in
  §5.4 and register the process.

## 3. Toolchain bootstrap (idempotent; on the current host: verification only)

> **Not authorized as written.** The check block is read-only inspection and safe; the bootstrap
> block **mutates the host** (`~/.cargo`, `~/.rustup`) and therefore needs the same explicit user
> approval as §5. On the current host the toolchain is already present, so only the check block
> applies.

Run all three checks first; only install what is missing.

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
export PATH="$HOME/.cargo/bin:$PATH"
echo "--- rust"
if ! command -v rustc >/dev/null 2>&1; then echo "MISSING rustc"; else rustc --version; cargo --version; fi
command -v rustup >/dev/null 2>&1 && rustup show active-toolchain || echo "MISSING rustup"
echo "--- python/maturin"
PY="$HOME/memdio/.venv/bin/python"
"$PY" -V
"$PY" -m maturin --version 2>&1 | tail -1 || true
echo "--- xcode"
xcode-select -p
command -v otool nm shasum md5 tar
EOS
```

Expected (current host): `rustc 1.79.0`, `cargo 1.79.0`, active toolchain
`1.79.0-aarch64-apple-darwin`, `Python 3.12.13`, `maturin 1.16.0`, Xcode path resolved, all five
tools found. **If all match, skip the rest of §3.**

Bootstrap only if a check failed (this mutates the user's `~/.cargo` and was already done once):

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
# 1. Rust 1.79.0 via rustup (the repo pin in memdio-rs/rust-toolchain.toml auto-selects it).
if ! command -v rustup >/dev/null 2>&1; then
  curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain 1.79.0
fi
export PATH="$HOME/.cargo/bin:$PATH"
rustup toolchain install 1.79.0 --profile minimal
rustup default 1.79.0
rustc --version   # expect rustc 1.79.0
# 2. maturin 1.16.0 in the tool venv (see §5 Step 2 for the preferred fresh venv).
EOS
```

- Rationale for the pin: `memdio-rs/rust-toolchain.toml` pins `channel = "1.79.0"`, so `cargo` and
  `maturin` auto-select it. Do **not** upgrade Rust for this build; a different toolchain changes
  the artifact and invalidates the pin.
- Never install into, or upgrade, `~/memdio/.venv` as part of the build (that mutates an existing
  checkout environment). maturin is already 1.16.0 there, so **no install is needed**; use the
  fresh venv in §5 Step 2.
- If Homebrew/Xcode CLT were missing, `xcode-select --install` needs a GUI/console dialog and is
  **not** automatable — stop and report instead.

## 4. Source staging (fail closed)

### Step 1 — operator host: cut a deterministic tarball from the pinned SHA (pending approval)

```bash
set -euo pipefail
cd /Users/azhar/Documents/E-Drive/Projects/memdio
git fetch --tags --quiet || echo "note: fetch skipped/failed (offline); using local tag if present"
test "$(git rev-parse v0.2.0^{commit})" = "b2467acacb42c05c4db637a75cd5ad9ef7b521b9" \
  || { echo "FAIL: v0.2.0 does not point at b2467acacb42…21b9"; exit 1; }
git archive --format=tar v0.2.0 | gzip -n > /tmp/memdio-src-v0.2.0.tar.gz
shasum -a 256 /tmp/memdio-src-v0.2.0.tar.gz
```

Reference value computed on 2026-12-12 from this checkout (reproducible: same commit, same `git`,
`gzip -n` strips the timestamp; verified twice):

```
sha256 9731fa04258d1d0fd9926159af14f9aff7399cac53cefd20dfe18af2d4015119  memdio-src-v0.2.0.tar.gz
size   333518 B
```

A different value means a different source tree (different tag target, dirty `export-subst`
attributes, or a different compressor). **Stop and explain before continuing** — do not "just build
it anyway". Note the tarball is an archive of the *committed* tree only; untracked local files are
correctly excluded.

### Step 2 — push the tarball (works on both transports)

Key-based (preferred):

```bash
scp -o BatchMode=yes /tmp/memdio-src-v0.2.0.tar.gz qoneqttesting@100.109.161.3:/tmp/
```

Password fallback (`mac_scp.py` is **push-only** — see §7 finding):

```bash
cd /Users/azhar/Documents/E-Drive/Projects/memdio
ENV_TOKEN=... python3 .cao-tasks/20261205-phase0-resume/mac_scp.py \
  /tmp/memdio-src-v0.2.0.tar.gz /tmp/memdio-src-v0.2.0.tar.gz
```

`mac_scp.py` pushes `LOCAL` → `user@host:REMOTE` and prints `__EXIT__=`; its expect script sets
`set timeout 300` (`mac_scp.py:33`) and its `subprocess.run(..., timeout=320)` (`mac_scp.py:51`)
caps the call, so the **effective per-response limit is 300 s** — ample for 333 KB.

### Step 3 — Mac Mini: verify the transferred bytes, then extract into a fresh workspace

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
rm -rf /tmp/macp3 /tmp/macp3out
mkdir -p /tmp/macp3 /tmp/macp3out
cd /tmp
echo "9731fa04258d1d0fd9926159af14f9aff7399cac53cefd20dfe18af2d4015119  memdio-src-v0.2.0.tar.gz" \
  | shasum -a 256 -c -
tar -xzf /tmp/memdio-src-v0.2.0.tar.gz -C /tmp/macp3
ls /tmp/macp3
EOS
```

Expected `ls`: `memdio-rs`, `memdio_rs`, `memdio`, `pyproject.toml`, … If the checksum line prints
`FAILED`, stop; do not extract.

### Step 4 — Mac Mini: per-file freeze check on the extracted tree (fail closed)

Values are the **tag `v0.2.0` contents** (hex from `git show v0.2.0:<path> | md5 -q`, computed
2026-12-12). `_loader.py` / `__init__.py` deliberately differ from the older E4 manifest
(`f51a97ef…` / `4337c986…`) because the lazy-import change landed before the tag; the tag values
are the ones that matter here.

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
cd /tmp/macp3
while read -r want path; do
  got=$(md5 -q "$path") || { echo "FAIL: cannot hash $path"; exit 1; }
  [ "$got" = "$want" ] || { echo "FAIL: $path md5 $got != frozen $want"; exit 1; }
done <<'EOF'
8ecf0a8ea337d392625eb87882d64dca memdio-rs/build.rs
c3ab9fad24b76c8c9f5ac1b616bbb4fd memdio-rs/Cargo.toml
f9ab297218649f25379f9416366069ef memdio-rs/Cargo.lock
922b98ce0cbbf5a852d2b4621047f717 memdio-rs/rust-toolchain.toml
2d4695c4ffa1f90340366129f130f79e memdio-rs/src/lib.rs
d8c15e186a23e9796c1aefb133a15e69 memdio-rs/src/multichannel.rs
6023dca55fb74a0fb982b890daec167d memdio-rs/src/dsp.rs
bd648092b2ddb460c0c6d392df47c6e6 memdio-rs/bench/run_bench.py
0c5665b978ea35747f9a396e736b5883 memdio_rs/_loader.py
132eb58e0b8f70b01b77b82f4c7547de memdio_rs/__init__.py
80d9c4336e34ccdd66d060de94b41859 pyproject.toml
EOF
echo "ok: extracted tree matches tag v0.2.0 build inputs"
EOS
```

Also record `git`/toolchain inputs on the host in the same step (for the receipt):
`rustc -vV`, `cargo -V`, `"$PY" -V`, `maturin --version`, `uname -m`, `sw_vers`, `sysctl -n machdep.cpu.brand_string`.

## 5. Build

> **NOT AUTHORIZED — documentation only.** These commands are the contingent procedure to use
> *after* explicit user approval of the source SHA, the target cell and the external-machine access
> (§0.1). Running them without that approval is out of scope for this document.

### Step 1 — record the environment and start a clean log

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS' 2>&1 | tee /tmp/p3-mac-build.log
set -euo pipefail
export PATH="$HOME/.cargo/bin:$PATH"
cd /tmp/macp3/memdio-rs
echo "=== host ==="; uname -m; sw_vers -productVersion; sysctl -n hw.ncpu
echo "=== toolchain ==="; rustc -vV; cargo -V; rustup show active-toolchain
echo "=== python ==="; "$HOME/memdio/.venv/bin/python" -V
EOS
```

Expect `rustc 1.79.0` and active toolchain `1.79.0-aarch64-apple-darwin`. A newer toolchain is a
**stop** condition (the pin exists for reproducibility).

### Step 2 — a throwaway build venv (zero mutation of `~/memdio`)

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS' 2>&1 | tee -a /tmp/p3-mac-build.log
set -euo pipefail
BASE="$HOME/memdio/.venv/bin/python"
rm -rf /tmp/macp3venv
"$BASE" -m venv /tmp/macp3venv
/tmp/macp3venv/bin/python -V                     # MUST print 3.12.x
/tmp/macp3venv/bin/python -m pip install --quiet --upgrade pip
/tmp/macp3venv/bin/python -m pip install --quiet maturin==1.16.0
/tmp/macp3venv/bin/python -m maturin --version   # MUST print maturin 1.16.0
EOS
```

Fallback if venv creation is unavailable: use the existing `~/memdio/.venv/bin/maturin`
(already 1.16.0) and pass `PYO3_PYTHON=$HOME/memdio/.venv/bin/python`. **Do not** `pip install`
anything into `~/memdio/.venv`.

### Step 3 — build (one wheel, explicit interpreter)

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS' 2>&1 | tee -a /tmp/p3-mac-build.log
set -euo pipefail
export PATH="$HOME/.cargo/bin:$PATH"
PY=/tmp/macp3venv/bin/python          # cp312
# Build-only fallback: running an existing interpreter to *build* writes nothing into the
# checkout. Never install a wheel into it — see §6, which must use a /tmp venv.
[ -x "$PY" ] || PY="$HOME/memdio/.venv/bin/python"
cd /tmp/macp3/memdio-rs
time env PYO3_PYTHON="$PY" "$PY" -m maturin build --release --interpreter "$PY" --out /tmp/macp3out
echo "build finished, exit $?"
EOS
```

- Command is unchanged from the reviewer-verified E4 invocation: no `--compatibility`, no
  `--features bench` (benchmark criterion stays out of the wheel graph), no `--strip`.
- Expected: `/tmp/macp3out/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl`.
- Build is `cdylib` only; the Python package is not vendored into this wheel (matches the
  `memdio_rs_native` namespace design).

### Step 4 — fail-closed "exactly one wheel, right name"

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
shopt -s nullglob
built=(/tmp/macp3out/*.whl)
shopt -u nullglob
[ ${#built[@]} -eq 1 ] || { echo "FAIL: expected exactly 1 wheel in /tmp/macp3out, got ${#built[@]}"; ls -l /tmp/macp3out; exit 1; }
case "${built[0]}" in
  */memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl) echo "ok: ${built[0]}" ;;
  *) echo "FAIL: unexpected wheel name ${built[0]}"; exit 1 ;;
esac
shasum -a 256 "${built[0]}"
wc -c < "${built[0]}"
EOS
```

Any extra/renamed wheel is a **tag drift or stale out-dir** failure: delete `/tmp/macp3out`,
rebuild, and report if it recurs. Record the SHA-256 and byte size — they are the receipt values.

## 6. Verification (on the Mac Mini, before pulling)

All checks must pass; each one prints `ok:` or `FAIL:`. Run as one block so the first failure stops
everything (`set -euo pipefail`); never use `grep -q` / `find | head -1` here (SIGPIPE under
`pipefail`).

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS' 2>&1 | tee /tmp/p3-mac-verify.log
set -euo pipefail
W=/tmp/macp3out/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
[ -f "$W" ] || { echo "FAIL: wheel missing"; exit 1; }
PY=/tmp/macp3venv/bin/python
# The verification/install venv must live OUTSIDE the checkout: never install into
# ~/memdio/.venv (forbidden by the note below and by stop condition 9). If §5 Step 2's
# venv is gone, create a throwaway one in /tmp; fail if that is impossible.
if [ ! -x "$PY" ]; then
  "$HOME/memdio/.venv/bin/python" -m venv /tmp/macp3verify \
    || { echo "FAIL: cannot create a throwaway verification venv in /tmp"; exit 1; }
  PY=/tmp/macp3verify/bin/python
fi

# 1. wheel inventory: exactly one .so, one dist-info, WHEEL/METADATA/RECORD
echo "=== 1. zip inventory ==="
"$PY" - "$W" <<'PY'
import sys, zipfile
z = zipfile.ZipFile(sys.argv[1]); names = z.namelist()
sos = [n for n in names if n.endswith(".so")]
print("members:", len(names)); print("so:", sos)
assert len(sos) == 1, "expected exactly one .so"
so = sos[0]
assert so.startswith("memdio_rs_native/"), so
assert "/cpython-312-darwin.so" in so, so
wheel = [n for n in names if n.endswith(".dist-info/WHEEL")]
assert len(wheel) == 1, wheel
tags = [l.strip() for l in z.read(wheel[0]).decode().splitlines() if l.startswith("Tag:")]
print("WHEEL tags:", tags)
assert "Tag: cp312-cp312-macosx_11_0_arm64" in tags, tags
meta = z.read([n for n in names if n.endswith(".dist-info/METADATA")][0]).decode()
print("Name/Version:", [l for l in meta.splitlines() if l.startswith(("Name:","Version:"))])
PY
echo "ok: wheel inventory + internal tags"

# 2. Mach-O: arm64, macOS 11.0 deployment floor
echo "=== 2. mach-o ==="
rm -rf /tmp/macp3ext && mkdir -p /tmp/macp3ext && (cd /tmp/macp3ext && "$PY" -m zipfile -e "$W" .)
SO=$(find /tmp/macp3ext -name 'memdio_rs_native*.so' -print -quit)
[ -n "$SO" ] || { echo "FAIL: no .so after extract"; exit 1; }
lipo -info "$SO" | tee /tmp/p3-macp3-lipo.txt
grep -q 'arm64' /tmp/p3-macp3-lipo.txt || { echo "FAIL: not arm64"; exit 1; }
# Capture otool output to a FILE before matching: an early-exiting awk can SIGPIPE otool
# under `pipefail` and turn a good check into a spurious failure.
otool -l "$SO" > /tmp/p3-macp3-otool-l.txt
MINOS=$(awk '/LC_BUILD_VERSION/{f=1} f && /minos/{print $2; exit}' /tmp/p3-macp3-otool-l.txt)
echo "minos: ${MINOS:-<none>}"
[ "$MINOS" = "11.0" ] || { echo "FAIL: deployment floor is not 11.0"; exit 1; }
echo "ok: arm64 + minos 11.0"

# 3. Invariant B: no Python.framework / libpython load entry
echo "=== 3. otool -L ==="
DEPS=$(otool -L "$SO") || { echo "FAIL: otool -L failed"; exit 1; }
if printf '%s\n' "$DEPS" | awk 'NR>1 && (/Python\.framework/ || /libpython/) {found=1} END {exit !found}'; then
  echo "FAIL: extension links Python.framework/libpython"; printf '%s\n' "$DEPS"; exit 1
fi
echo "ok: no Python.framework/libpython dependency"

# 4. Invariant A: undefined CPython symbols present (extension-module convention)
echo "=== 4. nm -u ==="
N=$(nm -u "$SO" | grep -c 'Py') || true
echo "undefined Py symbols: $N"
[ "${N:-0}" -gt 0 ] || { echo "FAIL: no undefined Py symbols (static libpython?)"; exit 1; }
echo "ok: undefined CPython symbols"

# 5. import + functional smoke in the throwaway venv
echo "=== 5. import smoke ==="
"$PY" -m pip install --quiet --no-deps --force-reinstall "$W"
"$PY" - <<'PY'
import memdio_rs_native as n
t = "café ☕ 123"
sig = n.encode_to_signal_py(t)
assert len(sig) == 21120, len(sig)
assert n.decode_from_signal_py([float(x) for x in sig]) == t
print("ok: import + round-trip, signal len", len(sig))
PY
EOS
```

Notes:
- `zipfile -e` is used instead of `unzip` so the check does not depend on an `unzip` binary.
- The round-trip length `21120` and the `encode_to_signal_py` / `decode_from_signal_py` names are the
  E4-verified API for `memdio_rs_native` 0.1.0. If the API has changed, adjust the smoke test — but
  then the change itself needs a new receipt.
- The wheel is installed only into a `/tmp` venv (`/tmp/macp3venv`, or the §6 fallback
  `/tmp/macp3verify`); `~/memdio/.venv` is never written to.
- **Do not** run `pip check` here: the native wheel declares no deps and the tool venv has none;
  a `pip check` failure would be a false alarm.

## 7. Artifact pull (finding: `mac_scp.py` is push-only)

**Gap:** `.cao-tasks/20261205-phase0-resume/mac_scp.py` builds exactly one scp invocation,
`scp $LOCAL user@host:$REMOTE` (L34). It cannot pull: there is no direction flag, and passing a
remote `LOCAL` still makes the destination `user@host:…`. It is also password-only
(`PubkeyAuthentication=no`) with a 300 s expect timeout (`mac_scp.py:33`) and a 320 s
subprocess cap (`mac_scp.py:51`).

Use one of these instead; **A is recommended** because key auth is now installed:

**A. Key-based `cat` (byte-exact, no expect):**

```bash
set -euo pipefail
REMOTE=/tmp/macp3out/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
LOCAL=/tmp/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 "cat $REMOTE" > "$LOCAL"
ls -l "$LOCAL"; shasum -a 256 "$LOCAL"
```

The remote is a wheel, not a TTY stream, so `cat` over ssh is safe. Compare against the SHA-256 and
byte size recorded in §5 Step 4 — a mismatch is a **failed pull**, retry once, then stop (a
truncated transfer that hash-matches is impossible; a mismatch means corruption or a rebuild).

**B. Password fallback via the existing base64 helper:**

```bash
cd /Users/azhar/Documents/E-Drive/Projects/memdio
ENV_TOKEN=... python3 .cao-tasks/20261205-phase0-resume/pull_mac_file.py \
  /tmp/macp3out/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl \
  > /tmp/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
shasum -a 256 /tmp/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
```

`pull_mac_file.py` runs `base64 < <path>` through `mac_ssh.py` and decodes in Python. It is
correct for ~291 KB (≈389 KB base64) but its extraction is heuristic (it keeps base64-looking lines
≥ 16 chars), and the governing limit is **120 s**: `pull_mac_file.py:3` passes
`timeout=120` to its `mac_ssh.py` subprocess (the expect script's 40 s no-output timeout at
`mac_ssh.py:35` also applies while base64 streams). **Always** verify the SHA-256; on mismatch fall
back to A.

**C. Only if a single helper is mandated:** add a reverse mode to `mac_scp.py` (swapping source and
destination, plus a `-r` flag) — that is a **source change and needs separate authorization**; it is
out of scope here.

**Post-pull checks (operator host):**

```bash
cd /tmp
shasum -a 256 memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
python3 -c 'import zipfile;z=zipfile.ZipFile("memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl");print(z.testzip(), len(z.namelist()))'
```

Expected: hash equals the on-host value, `None` from `testzip()` (no corrupt member).

## 8. Cleanup (fail-visible)

> Run only inside a build session that was explicitly authorized (§0.1); it deletes remote `/tmp`
> paths on the Mac Mini.

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
rm -rf /tmp/macp3 /tmp/macp3out /tmp/macp3venv /tmp/macp3verify /tmp/macp3ext \
       /tmp/memdio-src-v0.2.0.tar.gz /tmp/p3-macp3-lipo.txt /tmp/p3-macp3-otool-l.txt
for d in /tmp/macp3 /tmp/macp3out /tmp/macp3venv /tmp/macp3verify /tmp/macp3ext \
         /tmp/memdio-src-v0.2.0.tar.gz /tmp/p3-macp3-lipo.txt /tmp/p3-macp3-otool-l.txt; do
  [ -e "$d" ] && { echo "FAIL: $d still exists"; exit 1; } || echo "removed: $d"
done
echo "--- processes"
pgrep -fl 'maturin|cargo|run_bench' && { echo "FAIL: process remains"; exit 1; } || echo "ok: none"
echo "--- checkout untouched"
cd /Users/qoneqttesting/memdio
git rev-parse --abbrev-ref HEAD; git rev-parse --short HEAD
git status --porcelain | head -5
EOS
```

Expected: every listed path `removed` (that includes the two §6 check outputs
`/tmp/p3-macp3-lipo.txt` and `/tmp/p3-macp3-otool-l.txt`, and the §6 fallback venv
`/tmp/macp3verify`), `ok: none`, checkout still `pref_v3_rebased` / `e6d7044` with
only the three pre-existing untracked `run_*.sh`. Also delete the local tarball
(`/tmp/memdio-src-v0.2.0.tar.gz`) and any local `/tmp/p3-mac*.log` copies once recorded.

**Deliberately kept:**
- `~/.cargo` (125 MB toolchain + registry cache): removing it would re-download Rust if another
  build is needed. Remove only if the user asks for a full revert (`rm -rf ~/.cargo ~/.rustup`).
- The pulled wheel + logs: archive them (§9), then remove local temp copies.

**Process registration:** none is required because every remote step is one-shot SSH. If the §5.4
detached fallback were used, the started process **must** be registered
(`cao-ctl track add mac-mini <pid-or-label> "<build reason>"`) and deleted after cleanup.

## 9. Evidence to record (receipt)

Create a **fresh** evidence directory on success; never reuse the E4/E6 artifact directories.

```
.cao-tasks/20261205-phase0-resume/phase3-mac-wheel-artifact/
  memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
  SHA256SUMS
  p3-mac-build.log        # §5 output
  p3-mac-verify.log       # §6 output
  receipt.md
```

`SHA256SUMS` line (fill from §5 Step 4 / §7):

```
<SHA256>  memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
```

`receipt.md` must record, at minimum:

| Field | Source |
|---|---|
| Source SHA / tag / tarball SHA-256 + size | §4 Step 1 |
| MD5 table result (`ok: extracted tree matches …`) | §4 Step 4 |
| `rustc -vV`, `cargo -V`, active toolchain, `maturin --version`, `python -V` | §5 Step 1–2 |
| Host: `uname -m`, `sw_vers -productVersion`, `sysctl -n hw.ncpu` | §5 Step 1 |
| Wheel filename, byte size, SHA-256 | §5 Step 4 |
| Internal tags + contained `.so` name/size | §6.1–§6.2 |
| `otool -L` result + undefined `Py` symbol count | §6.3–§6.4 |
| Import/round-trip result, signal length | §6.5 |
| Pull method (A/B) and local hash match | §7 |
| Cleanup confirmations (paths removed, no processes, checkout unchanged) | §8 |

**Exit criteria:** one wheel with the exact expected name, internal tag
`cp312-cp312-macosx_11_0_arm64`, no `Python.framework`/`libpython` dependency, >0 undefined `Py`
symbols, arm64 + minos 11.0, import + round-trip pass, pulled bytes hash-match the built bytes,
cleanup verified. Any failure **holds the artifact** — and note explicitly that a green build here
proves **one of the eight CI cells**, not the Phase 3 matrix.

## 10. Failure handling / stop conditions

Stop and report — do not improvise — if any of these occurs:

1. Source tarball SHA-256 ≠ `9731fa04…5119` (or the MD5 freeze check fails).
2. `rustc`/`cargo` ≠ 1.79.0, or `rustup` selects a different toolchain.
3. maturin ≠ 1.16.0, or the build venv's Python is not 3.12.x (wrong ABI → wrong wheel tag).
4. More than one wheel, or a wheel name other than the expected one (tag drift / stale out-dir).
5. `otool -L` shows `Python.framework`/`libpython`, or `nm -u | grep -c Py` is 0 (static link).
6. minos ≠ 11.0, or arch ≠ arm64.
7. Import fails, or the round-trip/length assertion fails.
8. Pulled SHA-256 ≠ built SHA-256 after one retry.
9. Any step would require mutating `~/memdio`, installing into its venv, or editing the repo.
10. A benchmark or gate run is requested mid-run (out of scope here).
11. Build exceeds ~15 min with no output growth, or `df` free space drops below 10 Gi.

**Shell-safety rules for these scripts:** `set -euo pipefail` everywhere; never `grep -q`,
`ls | head -1` or `find | head -1` (SIGPIPE + `pipefail` = spurious failures); use
`find … -print -quit` or glob arrays; capture `otool`/`nm` output before matching so tool errors
fail closed; every remote block is one-shot and must print an explicit `ok:`/`FAIL:` line.

## 11. Explicit non-actions (this document)

No build, no install, no benchmark, no gate run, no CI dispatch, no source/CI edit, no commit/push/
tag, no credential read into logs, no persistent remote session, no PASS claim. **No Agent37
instance was created, started or deleted — creation is not authorized and requires explicit user
approval.** The Mac Mini was contacted only for one-shot read-only inspection.

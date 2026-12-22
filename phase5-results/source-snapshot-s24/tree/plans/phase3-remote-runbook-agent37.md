# D-8 Phase 3 — Agent37 Remote Build Runbook (Linux cp311 `memdio_rs` wheel)

**Status: READ-ONLY RUNBOOK — NOT EXECUTED.** Documentation only. Nothing in this
runbook has been run: no instance created, no machine access, no credential read,
no wheel build, no source edit, no benchmark, no PASS claim. The Agent37 instance
list is **currently empty** and **no instance is to be created, started, or deleted
for this document** (creation is **not authorized**; requires explicit user approval).

- Date: 2026-12-12
- **Instance-creation authorization (supervisor correction, 2026-12-12):** Creating,
  starting, or deleting an Agent37 instance is **NOT AUTHORIZED** by this document.
  Every `create`/`list`/`get`/`exec`/`delete` example below is **documentation only**.
  To actually create an instance you must first obtain **explicit user approval**; until
  then, phrase any instance-creation step as "not authorized; requires explicit user
  approval." Mac Mini SSH (when used at all) is read-only inspection.
- Preceding phases (read for context, not executed here):
  - Phase 0 resumption (E1–E6), secrets contract, per-host provenance
    (`.cao-tasks/20261205-phase0-resume/`).
  - **E4 codec-target build** (`codec-target-build-result.md`) — the prior,
    independent Linux cp311 build that this runbook reproduces and generalizes.
  - **E5 per-host preflight** (`e5-preflight-runbook.md`) — the established
    secret-free lifecycle, base64 transfer method, and tooling conventions.
- Basis (verbatim): `codec-target-build-result.md` (Linux cp311 build + cleanup),
  `e5-preflight-runbook.md` §1/§5 (lifecycle, `a37.py` interface, transfer),
  `a37.py` / `pull_a37_file.py` in `.cao-tasks/20261205-phase0-resume/`.

## Scope

This runbook covers only the **build** of the Linux CPython 3.11 native wheel on a
fresh, isolated remote Agent37 instance. **Building requires a remote instance, and
creating/starting an Agent37 instance is NOT AUTHORIZED here — it requires explicit
user approval.** The steps below are documentation only:

1. Instance lifecycle with `a37.py` (`create` → `list`/`get` → `exec`/`exec-bg` → `delete`) — **all NOT AUTHORIZED; documentation only**.
2. Secret acquisition from the localhost env-server (`ENV_TOKEN`, never printed/persisted).
3. Linux toolchain bootstrap (rustup + maturin, pinned Rust 1.79.0).
4. `maturin build` → `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`.
5. Artifact pull back to the operator host.
6. **Mandatory cleanup**: instance deleted + `cao-ctl track` closed — **delete is NOT AUTHORIZED without approval**.

Out of scope (do not extend this runbook into these unless asked): full MC3M
preflight verification (E5), gate runs (E6), CI, benchmarks, publishing. A light
activation self-check (wheel loads + round-trip) is optional and listed as such.

---

## 1. Secret contract (read before anything)

The API key is **never stored in files or the repo**. It is fetched from the
localhost env-server **at run time only**:

- Endpoint: `http://127.0.0.1:8765/env`
- Auth header: `Authorization: Bearer $ENV_TOKEN`
- `$ENV_TOKEN` must be present in the operator environment. Helpers read it; they
  **never echo or persist it**.
- The key returned is used in-memory for the API calls below and discarded.

`a37.py` (`get_key()`) implements exactly this: if `AGENT37_API_KEY` is already in
the environment it uses it; otherwise it reads `$ENV_TOKEN`, queries the env-server,
and returns `data["AGENT37_API_KEY"]`. Never print `b`, the JSON body of a response
that may contain the key; never `git add` a file containing it.

> **Rule (carryover from Phase 0):** do not print secrets, never persist secrets,
> never leave a persistent SSH/session or background process on any host.

---

## 2. Files (operator host)

| File | Role |
|---|---|
| `.cao-tasks/20261205-phase0-resume/a37.py` | Agent37 API client — `create`, `list`, `get`, `delete`, `exec`, `exec-root`, `exec-bg` |
| `.cao-tasks/20261205-phase0-resume/pull_a37_file.py` | Pulls a remote file from an Agent37 instance to the operator host |
| `memdio-rs/` | Frozen native-source crate (build.rs, Cargo.toml/lock, rust-toolchain.toml, `src/*.rs`) — copied to the instance, **not** edited |
| `memdio_rs/`, `memdio/`, `tests/`, `pyproject.toml` | Python packages needed by an optional activation self-check |

Working directory for all operator commands below:
`.cao-tasks/20261205-phase0-resume/` (where `a37.py` and `pull_a37_file.py` live).

---

## 3. Instance lifecycle with `a37.py`

> **NOT AUTHORIZED — documentation only.** Creating, starting, or deleting an
> Agent37 instance is **not authorized** by this runbook and requires **explicit user
> approval** before any of the commands below may actually be run. The commands
> document the procedure an authorized executor would follow; do not run them now.

### 3.1 Commands

```bash
cd .cao-tasks/20261205-phase0-resume

a37.py create --name memdio-build-<date>     # CREATE — NOT AUTHORIZED; requires explicit user approval
a37.py list                                  # show instances; confirm target is present
a37.py get <ID>                              # poll until status: running
a37.py exec <ID> -- '<shell command>'        # run one command (through sh -c)
a37.py exec-bg <ID> -- '<shell command>'     # run a command in the background
a37.py exec-root <ID> -- '<shell command>'   # run as root (if needed)
a37.py delete <ID>                           # delete (permanent; ends billing) — NOT AUTHORIZED without approval
```

- `create` accepts `--name`, `--template`, `--cpu`, `--mem`, `--disk`. Defaults are
  `template=agent37-base`, `cpu=2`, `memory=4`, `disk=12`, `region=us`,
  `auto_sleep=True`, `idle_timeout_seconds=1800` (see `a37.py`'s `create` body).
  Use `--name memdio-build-<date>` (a unique name) so the instance is identifiable at
  cleanup and cannot be confused with another tenant's instance.
- `exec` runs through `sh -c`; `exec-bg` sets `"background": true` (for long builds
  that exceed a single `exec` lifetime); `exec-root` sets `"user": "root"`.
- `get`/`list` return raw `HTTP STATUS + JSON`. **Guard the JSON** — do not print it
  wholesale if it may contain the key; prefer grepping for `status:` / `id:` fields.

### 3.2 Record the instance id

> **NOT AUTHORIZED** — this only runs after an approved `create`.

Only once instance creation has been explicitly approved by the user, capture the
returned id:

```bash
set -euo pipefail
IID=$(a37.py create --name memdio-build-$(date +%Y%m%d) 2>/dev/null | python3 -c 'import sys,json;print(json.load(sys.stdin)["id"])' 2>/dev/null)
# Fallback if parsing fails: read the raw create output and extract the id field.
echo "IID=$IID"          # write this down; you will need it for exec + delete
```

> **Do not create an instance now.** The instance list is currently empty, and
> creating one is **not authorized** — requires explicit user approval.

### 3.3 Waiting for running

> **NOT AUTHORIZED** — only applicable after an approved `create`.

`create` may return before the instance is fully up. Poll `get` (not busy-waiting)
until `status: running`:

```bash
while ! a37.py get "$IID" | grep -q '"status": *"running"'; do
  sleep 5
done
```

```bash
while ! a37.py get "$IID" | grep -q '"status": *"running"'; do
  sleep 5
done
```

---

## 4. Env-server secret at run time (worked check)

To confirm the secret path works without exposing the secret:

```bash
python3 - <<'PY'
import json, os, urllib.request
token = os.environ["ENV_TOKEN"]                 # never print this
req = urllib.request.Request("http://127.0.0.1:8765/env",
                             headers={"Authorization": "Bearer " + token})
with urllib.request.urlopen(req, timeout=15) as r:
    data = json.load(r)
key = data["AGENT37_API_KEY"]
print("secret length:", len(key))              # length only — never the value
PY
```

`a37.py` performs this automatically; the snippet above is only for diagnostics.

---

## 5. Toolchain bootstrap (remote)

Run on the Agent37 instance via `a37.py exec <ID> -- '...'`. Target host facts
(recorded at E4/E5; verify first): **Debian 12, glibc 2.36, x86_64, CPython 3.11.2
at `/usr/bin/python3.11`** (`manylinux_2_34` requires glibc ≥ 2.34 — OK).

```bash
# 1. Confirm host facts BEFORE building.
a37.py exec "$IID" -- 'python3.11 -V && uname -m && ldd --version'
# expect: Python 3.11.2 / x86_64 / glibc 2.36

# 2. Install pip toolchain (system packages; --break-system-packages on Debian 12).
a37.py exec "$IID" -- 'python3.11 -m pip install --break-system-packages --quiet rustup maturin'

# 3. Pin Rust 1.79.0 (rust-toolchain.toml in memdio-rs also selects it; pin the
#    compiler explicitly so the ABI is reproducible).
a37.py exec "$IID" -- 'export RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo \
  && rustup toolchain install 1.79.0 --profile minimal \
  && rustup default 1.79.0 \
  && rustc --version'
```

Notes:

- apt's `rustup` needs glibc ≥ 2.38 on some distros; the PyPI `rustup` (installed
  above) is the reliable path on Debian 12 (glibc 2.36). This matches the E4
  codec-target build.
- Keep `RUSTUP_HOME`/`CARGO_HOME` under `/opt` (writable in the sandbox user) so the
  toolchain survives across separate `exec` calls. Re-export `PATH` in later commands
  (each `exec` is a fresh shell):
  `export PATH=/opt/rustup/toolchains/1.79.0-x86_64-unknown-linux-gnu/bin:$PATH`

---

## 6. Build (maturin, remote)

### 6.1 Stage the frozen source on the instance

Copy `memdio-rs/` (and, for the optional self-check, `memdio_rs/`, `memdio/`,
`tests/`, `pyproject.toml`) to a fresh, isolated workspace. **Do not edit source.**
Transfer the local tree to the instance. Two supported paths:

- **Recommended for small trees — base64 chunked `exec`** (established E4/E5 method;
  preserves canonical filenames — `pip`/`zipfile` reject renamed archives). Adapt
  `up()` from `e5-preflight-runbook.md` §5.1:

  ```bash
  up() {  # up <local-file> <remote-path>
    local src="$1" dst="$2" b64
    b64=$(mktemp /tmp/p3up.XXXXXX)
    base64 < "$src" > "$b64"
    a37.py exec "$IID" -- "rm -f $dst.b64"
    while IFS= read -r chunk; do
      a37.py exec "$IID" -- "printf '%s' '$chunk' >> $dst.b64"
    done < <(fold -w 48000 "$b64")
    a37.py exec "$IID" -- "base64 -d $dst.b64 > $dst && rm -f $dst.b64"
    rm -f "$b64"
  }
  mkdir -p /home/node/p3build && cd /home/node/p3build 2>/dev/null || true
  # (do this mkdir on-host first) then upload the needed files, e.g.:
  up memdio-rs/Cargo.toml /home/node/p3build/memdio-rs/Cargo.toml
  # ...repeat for every source file (use a tar via the same up() helper for the whole tree)
  ```

- For the whole tree at once, pack it locally (`tar -czf memdio-rs.tgz -C .. memdio-rs`),
  upload the single `.tgz` with `up()`, then `tar -xzf` on-host into `/home/node/p3build`.

Verify integrity on-host after transfer against known MD5s (from `postfix-SOURCE_HASHES.txt`
/ E4's frozen list), e.g. `lib.rs` → `91ec9acd…`, `Cargo.toml` → `31182713…`. Any
mismatch → re-transfer once; second mismatch → stop and report.

### 6.2 Run the build

```bash
a37.py exec "$IID" -- 'export RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo \
  && export PATH=/opt/rustup/toolchains/1.79.0-x86_64-unknown-linux-gnu/bin:$PATH \
  && cd /home/node/p3build \
  && PYO3_PYTHON=/usr/bin/python3.11 maturin build --release \
       --interpreter /usr/bin/python3.11 \
       --compatibility manylinux_2_34 \
       --out /home/node/p3out'
# expect: exit 0
```

- `--interpreter /usr/bin/python3.11` and `PYO3_PYTHON=/usr/bin/python3.11` pin the
  cp311 ABI (matches Agent37's CPython 3.11.2).
- **`--compatibility manylinux_2_34`** pins the policy deterministically so the output
  filename matches the existing artifact and the E5 finding F5 (plain `maturin build`
  may tag the host glibc 2_36 instead of 2_34). maturin supports this tag. If you omit
  it, verify the produced filename after the build (§6.3).
- If the build takes longer than a single `exec` timeout, run it under `exec-bg`
  (or a detached `nohup`) and poll until the output wheel exists.

### 6.3 Verify the artifact on-host

```bash
a37.py exec "$IID" -- 'ls -l /home/node/p3out \
  && sha256sum /home/node/p3out/*.whl'
```

Expected product:

- Filename: `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`
- Recorded SHA256 (E4 codec-target, from identical frozen source):
  `11fbf171e966d46e57094a50d82a8fce8faad344ad3c1a95c5360cc7e244df05`
  (size 330,336 B; contained `.so`
  `memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, 761,400 B).
- **The freshly-built SHA256 is the source-of-truth for this run.** Compare it to the
  recorded value as a sanity check; a mismatch means the source or toolchain drifted —
  investigate (re-check frozen MD5s, confirm Rust 1.79.0) before proceeding.

> Wheels are per-version and **not abi3**; `manylinux_2_34` requires glibc ≥ 2.34.
> The wheel is an unsigned, local test artifact — **not** published/distributable.

### 6.4 Optional — activation self-check (recommended, light)

Confirm the wheel loads and the full-codec bindings round-trip on the same instance
(a pure-Python `memdio-0.2.0` wheel provides the pure path). Run in a fresh isolated
venv so nothing is installed system-wide:

```bash
a37.py exec "$IID" -- 'python3.11 -m venv /home/node/p3venv \
  && /home/node/p3venv/bin/python -m pip install --quiet --no-deps \
       /home/node/p3out/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl memdio-0.2.0-py3-none-any.whl \
  && MEMDIO_USE_RUST=1 /home/node/p3venv/bin/python - <<PY
import memdio_rs_native as n
s = n.encode_to_signal_py("café ☕ 123")
print("backend", __import__("memdio_rs._loader", fromlist=["x"]).backend())
print("roundtrip", n.decode_from_signal_py(s) == "café ☕ 123")
PY'
# expect: backend rust ; roundtrip True
```

If you only need the build (not activation), skip this and go straight to §7.

---

## 7. Artifact pull (operator host)

Pull the built wheel back to the operator host with the provided helper (it reads the
secret path internally; never prints secrets):

```bash
cd .cao-tasks/20261205-phase0-resume
python3 pull_a37_file.py "$IID" /home/node/p3out/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl \
  ./phase3-linux-wheel-artifact/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl
```

- Create the destination directory first if it does not exist; use the `postfix`-style
  artifact dir convention (e.g. `phase3-linux-wheel-artifact/`), **not** any stale
  `linux-wheel-artifact/` name.
- Verify the pulled file matches the on-host SHA256 from §6.3:

  ```bash
  shasum -a 256 phase3-linux-wheel-artifact/*.whl
  ```

---

## 8. Cleanup (only after an authorized run)

> **NOT AUTHORIZED** — this section applies **only** if a build was explicitly
> approved and an instance was created. If no instance was created, there is nothing
> to clean up.

Once an instance has been created under explicit approval, cleanup is mandatory: an
unused instance keeps billing.

1. **Delete the instance** (permanent — `delete` is **NOT AUTHORIZED** without approval):

   ```bash
   a37.py delete "$IID"
   # confirm: a37.py get "$IID" -> 404 ; a37.py list -> empty data
   ```

2. **Close the track record** (otherwise `list`/audit still shows the instance):

   ```bash
   # Register at create time (NECESSARY — see gotcha below):
   cao-ctl track add agent37 "$IID" "Phase3 linux cp311 wheel build"
   # Then close at cleanup:
   cao-ctl track done agent37 "$IID"
   ```

3. Remove any local temp/extract dirs you created under `/tmp` and the pull
   destination is retained only as the local artifact archive (unsigned, local only).

### Gotcha — `cao-ctl track add` requires the reason argument

`cao-ctl track add agent37 <id>` **fails with a `set -u` unbound-variable error** at
line ~179 unless a 4th (reason) argument is supplied. Always run:

```bash
cao-ctl track add agent37 "$IID" "Phase3 linux cp311 wheel build"
```

---

## 9. Failure handling

- **`ENV_TOKEN` missing / env-server non-200** → stop; do not retry with a baked-in
  key. Confirm the env-server is up, then retry.
- **Build non-zero exit** → capture full `maturin` output; re-check frozen source MD5s
  and `rustc --version` (expect 1.79.0). If the toolchain drifted, re-pin (§5) and
  rebuild once; second failure → stop and report.
- **Wheel filename wrong (e.g. `manylinux_2_36`)** → rebuild with
  `--compatibility manylinux_2_34` (§6.2), or accept 2_36 if the target host glibc is
  confirmed ≥ 2.36 and the downstream consumer allows it — but prefer the pinned tag.
- **SHA256 mismatch vs §6.3** → treat as source drift: re-verify frozen MD5s before
  trusting the artifact; do not publish.
- **Never** run benchmarks, CI, or gate (E6) from this runbook. Never leave a
  background process or session behind. Never print/persist the API key.

## 10. Post-run checklist (for the authorized executor)

- [ ] `a37.py list` confirms instance deleted; `get <ID>` → 404.
- [ ] `cao-ctl track done agent37 <ID>` confirmed closed.
- [ ] Wheel SHA256 recorded in a local log; artifact stored under `phase3-linux-wheel-artifact/`.
- [ ] Optional activation self-check output recorded (backend `rust`, round-trip `True`).
- [ ] No temp files, no persistent sessions, no secrets left on host or disk.

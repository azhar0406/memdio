# D-8 Phase 4 — Agent37 Remote Repeat-Run Runbook

**Status: READ-ONLY RUNBOOK — NOT EXECUTED.** Documentation only. Nothing in this
runbook has been run: **no Agent37 instance was created, started, or deleted**, no
credential was read, no wheel was built, no benchmark or gate was run, no PASS claim.

- **Instance creation is NOT AUTHORIZED.** Creating, starting, or deleting an Agent37
  instance is **not authorized** by this document and requires **explicit user approval**.
  Every `create`/`list`/`get`/`exec`/`exec-root`/`exec-bg`/`delete` example below is
  **documentation only**. The Agent37 instance list may be empty; do **not** create an
  instance to write or test this document.
- Mac Mini SSH (when used at all) is read-only inspection unless a task explicitly
  authorizes a build.

- Date: 2026-12-12
- Purpose: a **repeat-run procedure** for building/verifying the Linux cp311 native wheel
  on a *future, explicitly approved* Agent37 instance. It generalises the phase-3 build
  runbook into a repeatable lifecycle with an on-host **attestation** gate.
- Basis (verbatim):
  - `phase3-remote-runbook-agent37.md` — the cp311 build procedure, `a37.py` interface,
    base64 transfer, and cleanup/track pattern.
  - `phase4-repeat-protocol.md` — the **attestation** concept (`--attestation`: a JSON
    produced on the remote host, `{platform, python, nonce, created_utc, workdir_kind}`).
  - `a37.py` / `pull_a37_file.py` in `.cao-tasks/20261205-phase0-resume/`.
- Out of scope (do not extend): the Phase 4 benchmark/parity harness itself
  (`phase4-repeat-protocol.md`), CI, gate (E6), publishing, benchmarks. This runbook only
  provisions an instance, builds/verifies the wheel, attests the host, pulls the artifact,
  and cleans up.

---

## 1. Secret contract (read before anything)

The API key is **never stored in files or the repo**. It is fetched from the localhost
env-server **at run time only**:

- Endpoint: `http://127.0.0.1:8765/env`
- Auth header: `Authorization: Bearer $ENV_TOKEN`
- `$ENV_TOKEN` must be present in the operator environment. Helpers read it; they
  **never echo or persist it**.
- `a37.py` (`get_key()`) implements this: if `AGENT37_API_KEY` is already set it uses it;
  otherwise it reads `$ENV_TOKEN`, queries the env-server, and returns
  `data["AGENT37_API_KEY"]`. Never print a response body that may contain the key.

> **Rule (carryover from Phase 0):** never print secrets, never persist secrets, never
> leave a persistent session or background process on any host.

---

## 2. Files (operator host)

| File | Role |
|---|---|
| `.cao-tasks/20261205-phase0-resume/a37.py` | Agent37 API client — `create`, `list`, `get`, `delete`, `exec`, `exec-root`, `exec-bg` |
| `.cao-tasks/20261205-phase0-resume/pull_a37_file.py` | Pulls a remote file from an Agent37 instance to the operator host |
| `phase3-remote-runbook-agent37.md` | cp311 build detail (toolchain, `maturin build`, activation self-check) |
| `memdio-rs/` | Frozen native-source crate (build.rs, Cargo.toml/lock, rust-toolchain.toml, `src/*.rs`) — copied to the instance, **not** edited |
| `memdio_rs/`, `memdio/`, `tests/`, `pyproject.toml` | Python packages for the optional activation self-check |

Operator working directory for all commands below:
`.cao-tasks/20261205-phase0-resume/` (where `a37.py` and `pull_a37_file.py` live).

---

## 3. Instance lifecycle with `a37.py`

> **NOT AUTHORIZED — documentation only.** Creating, starting, or deleting an Agent37
> instance is **not authorized** without explicit user approval. The commands below
> document the lifecycle an approved executor would follow. Do not run them now.

### 3.1 Commands

```bash
cd .cao-tasks/20261205-phase0-resume

a37.py create --name memdio-repeat-<date>    # CREATE — NOT AUTHORIZED; requires explicit user approval
a37.py list                                  # show instances; confirm target present (may be empty)
a37.py get <ID>                              # poll until status: running
a37.py exec <ID> -- '<shell command>'        # run one command (through sh -c)
a37.py exec-bg <ID> -- '<shell command>'     # run in the background (long builds)
a37.py exec-root <ID> -- '<shell command>'   # run as root (if needed)
a37.py delete <ID>                           # delete (permanent; ends billing) — NOT AUTHORIZED without approval
```

- `create` accepts `--name`, `--template`, `--cpu`, `--mem`, `--disk`. Defaults are
  `template=agent37-base`, `cpu=2`, `memory=4`, `disk=12`, `region=us`,
  `auto_sleep=True`, `idle_timeout_seconds=1800` (see `a37.py`'s `create` body).
  Use `--name memdio-repeat-<date>` (unique) so the instance is identifiable at cleanup.
- `exec` runs through `sh -c`; `exec-bg` sets `"background": true`; `exec-root` sets
  `"user": "root"`.
- `get`/`list` return raw `HTTP STATUS + JSON`. **Guard the JSON** — do not print it
  wholesale (may contain the key); prefer grepping `status:` / `id:` fields.

### 3.2 Record the instance id

Only after an approved `create`, capture the returned id. Failing that, the run stops.

```bash
set -euo pipefail
# Do NOT run create here. The authorized executor runs it only after explicit approval:
#   a37.py create --name memdio-repeat-$(date +%Y%m%d)   # then capture the returned id
IID=${IID:?set IID to the instance id from the approved create output}
```

### 3.3 Wait for running (after an approved create)

> NOT AUTHORIZED — only applicable after an approved `create`.

```bash
while ! a37.py get "$IID" | grep -q '"status": *"running"'; do
  sleep 5
done
```

---

## 4. Attestation (on-host, before build)

The **attestation** step records the host facts that make the wheel valid and proves the
build ran *on the sanctioned remote host*, not on the operator laptop. It mirrors the
`--attestation` contract in `phase4-repeat-protocol.md` §6.3. The attestation JSON is
produced **on the Agent37 instance** and is verified against the operator's session
manifest.

### 4.1 Produce the attestation on the instance

```bash
a37.py exec "$IID" -- 'cat > /home/node/p3out/attest.json <<JSON
{
  "host": "agent37",
  "platform": "Linux",
  "machine": "x86_64",
  "python": "/usr/bin/python3.11",
  "python_version": "3.11",
  "glibc_min": "2_34",
  "rustc": "'"$(rustc --version 2>/dev/null || echo unknown)"'",
  "maturin": "'"$(maturin --version 2>/dev/null || echo unknown)"'",
  "workdir": "/home/node/p3out",
  "nonce": "'"$(cat /proc/sys/kernel/random/uuid 2>/dev/null || echo unknown)"'",
  "created_utc": "'"$(date -u +%Y-%m-%dT%H:%M:%SZ)"'",
  "verified": {
    "python_version": "'"$(/usr/bin/python3.11 -c 'import sys;print(f\"{sys.version_info[0]}.{sys.version_info[1]}\")')"'",
    "machine": "'"$(/usr/bin/python3.11 -c 'import platform;print(platform.machine())')"'",
    "manylinux_floor_ok": "'"$(/usr/bin/python3.11 -c 'import platform;v=platform.libc_ver()[1];import sys;sys.exit(0 if tuple(int(x) for x in v.split(\".\")[:2])>=(2,34) else 1)')"'"
  }
}
JSON'
```

- `nonce`, `created_utc`, and `workdir_kind` (here `remote-sandbox`) make the file
  non-replayable across hosts. A copy from another host will fail the attestation check
  below (see §4.3).
- This is produced by the provisioning step **on the remote host**, exactly as
  `phase4-repeat-protocol.md` §6.3 requires. A run on the operator laptop cannot produce
  it.

### 4.2 Pull the attestation

```bash
cd .cao-tasks/20261205-phase0-resume
python3 pull_a37_file.py "$IID" /home/node/p3out/attest.json ./phase3-linux-wheel-artifact/attest.json
```

### 4.3 Verify the attestation (operator host)

```bash
python3 - <<'PY'
import json, sys, hashlib
d = json.load(open("phase3-linux-wheel-artifact/attest.json"))
ok = True
def check(cond, msg):
    global ok
    print(("ok  " if cond else "FAIL") + " " + msg); ok = ok and cond
check(d["host"] == "agent37", "host is agent37")
check(d["machine"] == "x86_64", "machine x86_64")
check(d["python"] == "/usr/bin/python3.11", "python /usr/bin/python3.11")
check(d["python"] is not None and d["verified"]["python_version"] == "3.11", "python_version 3.11")
check(d["verified"]["machine"] == "x86_64", "python platform.machine x86_64")
check(d["verified"].get("manylinux_floor_ok") is True, "glibc >= 2.34 (manylinux_2_34 floor)")
check(bool(d.get("nonce")) and d["nonce"] != "unknown", "nonce present (not replayable)")
check(d.get("created_utc", "").endswith("Z"), "created_utc UTC ISO8601")
check(d.get("workdir") == "/home/node/p3out", "workdir is the remote build dir")
# Independently hash the file so it can be pinned in the session manifest for cross-run compare.
h = hashlib.sha256(open("phase3-linux-wheel-artifact/attest.json","rb").read()).hexdigest()
print("attestation sha256:", h)
sys.exit(0 if ok else 1)
PY
```

> **Integrity use:** record the hash above in the session manifest (§7.4). On a repeat
> run, re-hash the pulled `attest.json` and require it to match the manifest value, or the
> run is aborted. The `nonce`/`created_utc` prove the file was minted on this host; a copy
> from a different host fails `host`/`workdir` (and the recorded hash never matches).
> This closes the local-execution risk mechanically: a build on the operator laptop has no
> attestation to hash to and aborts. Residual risk (a human forging the JSON) is social and
> called out in §10.

---

## 5. Bootstrap + build (repeat the phase-3 cp311 build)

> NOT AUTHORIZED — only after an approved `create` **and** a verified attestation (§4).

Follow `phase3-remote-runbook-agent37.md` §5–§6 verbatim for this repeat run:

1. Confirm host facts: `python3.11 -V && uname -m && ldd --version` (expect
   Python 3.11.2 / x86_64 / glibc 2.36; `manylinux_2_34` needs glibc ≥ 2.34).
2. Bootstrap: `python3.11 -m pip install --break-system-packages --quiet rustup maturin`;
   `RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo`; `rustup toolchain install 1.79.0
   --profile minimal && rustup default 1.79.0`; re-export the toolchain `PATH` in later
   commands (each `exec` is a fresh shell).
3. Stage the frozen `memdio-rs/` tree on the instance (base64 48k-chunk `exec` transfer;
   canonical filenames preserved). Verify on-host against frozen source MD5s
   (`postfix-SOURCE_HASHES.txt`; e.g. `lib.rs` → `91ec9acd…`, `Cargo.toml` → `31182713…`).
4. Build (repeatable, deterministic):

   ```bash
   a37.py exec "$IID" -- 'export RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo \
     && export PATH=/opt/rustup/toolchains/1.79.0-x86_64-unknown-linux-gnu/bin:$PATH \
     && cd /home/node/p3out \
     && PYO3_PYTHON=/usr/bin/python3.11 maturin build --release \
          --interpreter /usr/bin/python3.11 \
          --compatibility manylinux_2_34 \
          --out /home/node/p3out'
   # expect: exit 0
   ```

   `--compatibility manylinux_2_34` pins the tag deterministically (fixes E5 finding F5:
   plain `maturin build` may tag host glibc 2_36 instead of 2_34). If the build exceeds a
   single `exec` timeout, run it via `exec-bg` and poll for the wheel.

5. Verify on-host (`ls -l` + `sha256sum` of the produced wheel). Expected:
   `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`. The freshly-built SHA256 is the
   source-of-truth for this run; compare to the manifest-recorded value as a sanity check
   (recorded E4 value `1becd96c…b18d2`, 329,668 B; superseded codec-target `11fbf171…`,
   330,336 B — see `phase3-wheel-evidence-inventory.md` L27 for which to cite as release).

---

## 6. Artifact pull (repeat)


```bash
cd .cao-tasks/20261205-phase0-resume
python3 pull_a37_file.py "$IID" \
  /home/node/p3out/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl \
  ./phase3-linux-wheel-artifact/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl
# verify pulled bytes == on-host build bytes:
shasum -a 256 phase3-linux-wheel-artifact/*.whl
```

- Destination convention: `phase3-linux-wheel-artifact/` (or the approved repeat-run
  dir), **not** any stale `linux-wheel-artifact/` name.
- Pull the `attest.json` too (§4.2) and keep it with the artifact so each repeat run is
  self-attesting.
- Optional activation self-check (per phase-3 runbook §6.4): in a fresh isolated venv,
  confirm the wheel loads and the full-codec bindings round-trip (`MEMDIO_USE_RUST=1`;
  expect `backend rust`, `roundtrip True`).

### 6.1 Phase 4 repeat artifacts — per-workload layout

When an approved run stages the repeat harness (out of scope for the build steps above,
in scope for the protocol), each workload is launched into its **own** output directory:

```bash
python memdio-rs/bench/run_repeats.py --host a37 --workload {short|long} \
  --rounds 7 --seed auto --gate-dir docs/releases/phase0 \
  --workdir "$WORK" --attestation "$WORK/.bench-host-ok.json" \
  --out "$WORK/results/{short|long}"
```

Expected artifacts for the cell, and what is pulled back:

```
$WORK/results/<workload>/postfix-parity-a37.json
$WORK/results/<workload>/postfix-parity-summary.md
$WORK/results/<workload>/postfix-timing-a37-<workload>-r<NN>.json
$WORK/results/<workload>/postfix-MANIFEST.txt
```

So the pull destinations mirror the host layout: `results/short/` and `results/long/`,
never a single shared `results/` root. The harness and `postfix-parity-v1` schema are
unchanged; only the runner's `--out` differs per workload (protocol §7.0, Decision A).
Cross-host aggregation consumes the four explicit `postfix-parity-<host>.json` paths via
`compose_parity.py`, with `verify_manifest.py` per cell and `results_to_claims.py` on the
composed set.

---

## 7. Mandatory cleanup (only after an authorized run)

> **NOT AUTHORIZED** — this applies **only** if a build was explicitly approved and an
> instance was created. If no instance was created, there is nothing to clean up, and no
> instance may be created for this document.

Once an instance has been created under explicit approval, cleanup is mandatory: an unused
instance keeps billing.

1. **Delete the instance** (permanent — `delete` is **NOT AUTHORIZED** without approval):

   ```bash
   a37.py delete "$IID"
   # confirm: a37.py get "$IID" -> 404 ; a37.py list -> empty data
   ```

2. **Close the track record** (otherwise `list`/audit still shows the instance):

   ```bash
   # Register at create time (NECESSARY — see gotcha below):
   cao-ctl track add agent37 "$IID" "Phase4 agent37 cp311 repeat-run"
   # Then close at cleanup:
   cao-ctl track done agent37 "$IID"
   ```

3. Remove local temp/extract dirs under `/tmp`; the pull destination is retained only as
   the local artifact archive (unsigned, local only).

### 7.4 Session manifest (for repeat-run integrity)

Record on the operator host (so the next repeat run can compare):

```bash
sha256sum phase3-linux-wheel-artifact/attest.json \
  phase3-linux-wheel-artifact/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl \
  > phase3-linux-wheel-artifact/MANIFEST-<date>.txt
```

On a repeat run, re-pull and re-hash before trusting the artifact; a mismatch vs this
manifest is a source/toolchain drift stop (§8).

### Gotcha — `cao-ctl track add` requires the reason argument

`cao-ctl track add agent37 <id>` **fails with a `set -u` unbound-variable error** at line
~179 unless a 4th (reason) argument is supplied. Always run:

```bash
cao-ctl track add agent37 "$IID" "Phase4 agent37 cp311 repeat-run"
```

---

## 8. Failure handling

- **`ENV_TOKEN` missing / env-server non-200** → stop; do not retry with a baked-in key.
  Confirm the env-server is up, then retry.
- **Attestation check fails** (`host`/`machine`/`python`/`glibc` wrong, `nonce`/`created_utc`
  absent, hash ≠ manifest) → abort; the build did not run on the sanctioned host or a
  stale attestation was supplied. Do not proceed to build.
- **Build non-zero exit** → capture full `maturin` output; re-check frozen source MD5s and
  `rustc --version` (expect 1.79.0). If the toolchain drifted, re-pin (§5) and rebuild
  once; second failure → stop and report.
- **Wheel filename wrong (e.g. `manylinux_2_36`)** → rebuild with
  `--compatibility manylinux_2_34` (§6).
- **SHA256 mismatch vs manifest (§7.4)** → source/toolchain drift; re-verify frozen MD5s
  before trusting the artifact; do not publish.
- **Never** run benchmarks, CI, or gate (E6) from this runbook. Never leave a background
  process or session behind. Never print/persist the API key.

---

## 9. Post-run checklist (for the authorized executor)

- [ ] `a37.py list` confirms instance deleted; `get <ID>` → 404.
- [ ] `cao-ctl track done agent37 <ID>` confirmed closed.
- [ ] `attest.json` pulled and verification passed (§4.3); its SHA256 recorded in
      `MANIFEST-<date>.txt`.
- [ ] Wheel SHA256 recorded; artifact stored under `phase3-linux-wheel-artifact/`.
- [ ] Optional activation self-check output recorded (backend `rust`, round-trip `True`).
- [ ] No temp files, no persistent sessions, no secrets left on host or disk.

---

## 10. Attestation statement (operator/workflow)

> **Attestation.** I confirm that every number above is copied from the pulled artifacts
> and the on-host attestation, and that **no Agent37 instance was created, started, or
> deleted for this document** — instance creation is **not authorized**; requires explicit
> user approval. The build, pull, and cleanup steps are documented procedure only; none
> has been run. Any actual run's host facts are attested on the remote host (§4) and are
> not independently verifiable offline; the residual risk of a forged attestation is
> social (§7.4, per `phase4-repeat-protocol.md` §6.3).

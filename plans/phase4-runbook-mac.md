# Phase 4 — Mac Mini repeat-run runbook (harness `run_repeats.py`)

**Status: READ-ONLY RUNBOOK. NOT EXECUTED. NO BENCHMARK IS AUTHORIZED BY THIS DOCUMENT.**
Nothing here was run while writing it: no host was contacted, no source was built, no benchmark
executed, no file outside this one was edited. Process registration: none started.

**Authority boundary (supervisor rulings, 2026-12-12):**

- **No Agent37 instance may be created, started or deleted.** Agent37 creation is **not
  authorized; it requires explicit user approval.** This runbook does not need one.
- **Mac Mini SSH is read-only inspection** unless a task explicitly authorizes a run. Benchmark
  execution is **not currently authorized**; §0 is the gate that must be satisfied first.
- A benchmark on any host requires explicit user authorization of the host, the source commit, the
  workload cells and the round count. Absent that, this document is procedure only.

- **Scope (contingent):** stage a tested source commit on the Mac Mini, build a throwaway venv, run
  `memdio-rs/bench/run_repeats.py` for ≥5 (target 7) alternating rounds per workload, pull the
  artifacts, verify them against the frozen gate evidence, attest the environment, then remove
  every `/tmp` file.
- **Not in scope:** building or repairing wheels, changing `run_bench.py`, any gate verdict, any
  release action, Agent37, Linux, CI.
- **Companions:** [repeat protocol](phase4-repeat-protocol.md) ·
  [bench/parity program](phase4-bench-parity.md) ·
  [Phase 3 Mac runbook](phase3-remote-runbook-mac.md) ·
  [frozen provenance](../docs/releases/phase0/provenance.md) ·
  [open items](open-items-register.md).

## 0. Authorization gates and preconditions

1. **User authorization — NOT currently granted.** Explicit approval is required for: Mac Mini
   execution, the source commit, the cells (`mac` × `short`, `long`), the round count (≥5, default
   7) and the pull/archive location. Without it, only §1-style read-only inspection is allowed.
2. **Phase 4 entry condition.** `plans/phase4-bench-parity.md` requires the gate to be settled: the
   E6 runs are frozen and accepted under E3 = B, and the repeat program is **additive evidence
   only** (C3/C4). Repeats may never set, clear or annotate `gate.passed`.
3. **Harness implemented and reviewed.** `memdio-rs/bench/run_repeats.py` **does not exist in the
   tree as of 2026-12-12** (`plans/open-items-register.md` T9; `plans/phase4-bench-parity.md` §8
   confirms `run_bench.py` has no `--rounds`/median/IQR support). This runbook assumes the reviewed
   script and its `postfix-parity-v1` schema per `plans/phase4-repeat-protocol.md` §6–§7. **If the
   script is absent, stop at Step 4** — there is nothing to run.
4. **Frozen gate evidence present.** The four archived gate JSONs under `docs/releases/phase0/`
   must hash to the `provenance.md` table (read-only, locally checkable, §3 Step 1).
5. **No build.** Wheels are inputs, not outputs. If the macOS wheel or its extraction is missing,
   stop: building is a separate, separately authorized task (see Phase 3 runbook).

## 1. Protocol facts this runbook depends on (verified from the tree)

| Fact | Value | Source |
|---|---|---|
| Harness under test | `memdio-rs/bench/run_bench.py`, MD5 `bd648092b2ddb460c0c6d392df47c6e6` | `provenance.md:9`; recomputed at the pinned tag |
| Gate source revision | `62096dd` (branch `phase0-ci-verify`) | `provenance.md:8` |
| Gate JSONs (mac) | `postfix-gate-mac-short.json` 2491 B `bae307fe3434…b7ba`; `postfix-gate-mac-long.json` 2491 B `616a8f9d8b86…c448` | `provenance.md:37,39`; recomputed 2026-12-12 |
| Gate JSONs (a37) | `postfix-gate-a37-{short,long}.json` (not used on this host) | `docs/releases/phase0/` |
| Host / interpreter | `macOS-26.5-arm64-arm-64bit`, Python 3.12.13 | `provenance.md`; Phase 3 §1 |
| Round floor | 5 valid; target 7 | protocol §4.2 |
| Order rule | odd rounds `["python","rust"]`, even `["rust","python"]`; semantic always `["python"]` | protocol §4.2 |
| Seed | `int(sha256(gate JSON).hexdigest()[:8], 16)`, `--seed auto` | protocol §4.3 |
| Environment | `PYTHONPATH=$WORK:$WORK/ext`, `MEMDIO_ACCURACY_TOLERANCE=0.25`, `MEMDIO_USE_RUST` unset, proxies unset, backend `rust` | protocol §4.4 |
| Harness exit codes | `0` all valid, `3` some invalid but ≥5, `4` INSUFFICIENT_N, `5` integrity/environment abort | protocol §6.2 |
| Round exit code | a valid round under E3 = B **must exit 1**; exit `0` ⇒ `GATE_CONTRACT_CHANGED` | protocol §6.5 |

## 2. Connection and helper limits

### 2.1 Primary: key-based SSH (no cap; used for the run leg)

```bash
MAC=qoneqttesting@100.109.161.3
ssh -o BatchMode=yes -o ConnectTimeout=15 "$MAC" 'echo SSH_OK; uname -m; sw_vers -productVersion'
```

Key auth is installed and verified. `BatchMode=yes` fails fast instead of prompting. Keep the
default host-key checking.

### 2.2 Fallback: password auth via `mac_ssh.py`

```bash
cd /Users/azhar/Documents/E-Drive/Projects/memdio
ENV_TOKEN=... python3 .cao-tasks/20261205-phase0-resume/mac_ssh.py '<remote shell command>'
```

Credentials come from `http://127.0.0.1:8765/env` at runtime and are redacted from output. The
helper appends `__EXIT__=<rc>`; treat a missing or non-zero value as failure. It forces
`PubkeyAuthentication=no`.

### 2.3 Helper caps that decide the transport

| Helper | No-output cap | Total cap | Source |
|---|---|---|---|
| `mac_ssh.py` | **40 s per response** (`set timeout 40`) → `TIMEOUT`, exit 124 | 600 s | `mac_ssh.py:35`, `:53` |
| `mac_scp.py` | 300 s (`set timeout 300`) | 320 s | `mac_scp.py:33`, `:51` |
| `pull_mac_file.py` | inherits 40 s | **120 s** (passes `timeout=120`) | `pull_mac_file.py:3` |

**Consequence:** a repeat session runs for tens of minutes and prints little while a round is in
flight, so it will hit both the 40 s silence rule and the 600 s total cap under password auth.
The run leg therefore uses **key-based SSH (§2.1)**, launched detached with a completion marker
(§6), and the password helper is used only for short inspection/cleanup commands.

### 2.4 `mac_scp.py` is push-only

`mac_scp.py` is a single `scp $LOCAL user@host:$REMOTE` invocation (`mac_scp.py:34`), password-only
with the caps above. It **cannot pull**: there is no direction flag, and a remote `LOCAL` still
produces a remote destination. Pushes in §4 Step 3 use it; the pull in §7 does not (§7.1).

## 3. Preflight on the operator host (read-only)

### Step 1 — pin the source and verify the frozen gate bytes

```bash
set -euo pipefail
cd /Users/azhar/Documents/E-Drive/Projects/memdio

# PHASE4_REV is the reviewed commit that CONTAINS memdio-rs/bench/run_repeats.py.
# It is an input to this runbook; record it in the receipt. The comparability gate is
# the harness hash below, not the commit id.
: "${PHASE4_REV:?set PHASE4_REV to the reviewed harness commit}"
git rev-parse --verify "$PHASE4_REV^{commit}" >/dev/null
git cat-file -e "$PHASE4_REV:memdio-rs/bench/run_repeats.py" \
  || { echo "FAIL: PHASE4_REV has no memdio-rs/bench/run_repeats.py"; exit 1; }

# CC-9: run_bench.py must be the harness the gate used.
git show "$PHASE4_REV:memdio-rs/bench/run_bench.py" | md5 -q
# expect bd648092b2ddb460c0c6d392df47c6e6 — anything else means the session is not comparable

# CC-1 / VC-1: the four gate JSONs must match provenance.md exactly.
shasum -a 256 docs/releases/phase0/postfix-gate-{mac,a37}-{short,long}.json
```

Expected mac values (recomputed 2026-12-12, also in `provenance.md`): short
`bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba` (2491 B), long
`616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448` (2491 B). A mismatch is an
**evidence-integrity incident**: stop, do not "refresh" anything.

### Step 2 — cut a deterministic source tarball

```bash
cd /Users/azhar/Documents/E-Drive/Projects/memdio
git archive --format=tar "$PHASE4_REV" | gzip -n > /tmp/p4-src.tar.gz
shasum -a 256 /tmp/p4-src.tar.gz; wc -c < /tmp/p4-src.tar.gz
```

Record both values; the same digest is checked again after transfer. (`gzip -n` strips the
timestamp; the archive content is deterministic for a fixed commit.)

### Step 3 — record the operator-side inputs for the receipt

```bash
cd /Users/azhar/Documents/E-Drive/Projects/memdio
git rev-parse "$PHASE4_REV^{commit}"; git log -1 --format=%s "$PHASE4_REV"
shasum -a 256 memdio-rs/bench/run_repeats.py 2>/dev/null || \
  git show "$PHASE4_REV:memdio-rs/bench/run_repeats.py" | shasum -a 256
```

## 4. Staging on the Mac Mini

### Step 1 — read-only precondition check (no mutation)

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -eu
export PATH="$HOME/.cargo/bin:$PATH"
echo "arch: $(uname -m)"; sw_vers -productVersion
echo "python: $("$HOME/memdio/.venv/bin/python" -V 2>&1)"
echo "base python: $(/usr/bin/python3 -V 2>&1)"
for d in /tmp/p4mac /tmp/p4inbox /tmp/p4venv /tmp/p4logs /tmp/p4out; do
  [ -e "$d" ] && echo "STALE: $d" || echo "clean: $d"
done
pgrep -fl 'run_bench|run_repeats' || echo "ok: no run_repeats/run_bench process"
df -h "$HOME" | sed -n '2p'   # free space; abort if free < 10 Gi (stop condition 9)
xcode-select -p >/dev/null 2>&1 && echo "ok: CLT present" || echo "note: no CLT (not needed: no build)"
EOS
```

Any `STALE:` path must be removed **only after** confirming it belongs to an earlier authorized
session; otherwise stop and report. The run also requires network access for `pip` (deps) and the
FastEmbed model on first use.

### Step 2 — push the tarball

```bash
cd /Users/azhar/Documents/E-Drive/Projects/memdio
ENV_TOKEN=... python3 .cao-tasks/20261205-phase0-resume/mac_scp.py \
  /tmp/p4-src.tar.gz /tmp/p4-src.tar.gz
```

(Effective 300 s per-response limit from `mac_scp.py:33`; the tarball is ~330 KB.)

### Step 3 — verify the transfer and extract into a fresh workspace

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
# Replace <SHA256> and <BYTES> with the Step 2 values.
echo "<SHA256>  /tmp/p4-src.tar.gz" | shasum -a 256 -c -
[ "$(wc -c < /tmp/p4-src.tar.gz | tr -d ' ')" = "<BYTES>" ] || { echo "FAIL: size mismatch"; exit 1; }
rm -rf /tmp/p4mac /tmp/p4inbox
mkdir -p /tmp/p4mac /tmp/p4inbox
tar -xzf /tmp/p4-src.tar.gz -C /tmp/p4mac
mv /tmp/p4-src.tar.gz /tmp/p4inbox/
cd /tmp/p4mac
md5 -q memdio-rs/bench/run_bench.py      # expect bd648092b2ddb460c0c6d392df47c6e6
shasum -a 256 docs/releases/phase0/postfix-gate-mac-short.json docs/releases/phase0/postfix-gate-mac-long.json
ls memdio-rs/bench/run_repeats.py >/dev/null || { echo "FAIL: run_repeats.py missing"; exit 1; }
echo "ok: staged"
EOS
```

The gate JSON hashes must match §3 Step 1 again — the harness hashes them at session start (CC-1)
and again at the end (§6.3 step 4).

## 5. Throwaway venv and wheel extraction

`~/memdio/.venv` is **never written to**: it is only the source of a CPython 3.12 interpreter used
to create the throwaway venv. All installs go to `/tmp`.

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS' 2>&1
set -euo pipefail
BASE="$HOME/memdio/.venv/bin/python"
rm -rf /tmp/p4venv
"$BASE" -m venv /tmp/p4venv
PY=/tmp/p4venv/bin/python
"$PY" -V                                  # MUST print 3.12.x (cp312 gate cell)
"$PY" -m pip install --quiet --upgrade pip
# Gate dependency set (rebuild-readiness-checklist.md §4.2)
"$PY" -m pip install --quiet numpy scipy soundfile reedsolo fastembed sqliteai-vector
"$PY" -c 'import numpy, scipy, soundfile, reedsolo, fastembed, sqlite_vector; print("deps ok")'
EOS
```

- This is the only network-dependent step besides the FastEmbed model fetch. It can take minutes;
  run it under **key-based SSH** (§2.3).
- If `pip` or the model fetch fails, stop: a proxied or degraded semantic path is not a substitute
  (C5), and a failed import invalidates the session.

### Step 1 — place the frozen wheels and extract the native one

The wheels are **inputs from the frozen manifest** (`postfix-SOURCE_HASHES.txt`), not build
outputs: cp312 macOS `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl` (SHA256 `1b9f8aba…3fe3`)
and pure `memdio-0.2.0-py3-none-any.whl` (`48e58543…3df5`). Push them with `mac_scp.py` if they
are not already in `/tmp/p4inbox/`, then:

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
W=/tmp/p4inbox/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl
P=/tmp/p4inbox/memdio-0.2.0-py3-none-any.whl
shasum -a 256 "$W" "$P"
# expect 1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3 and
#        48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5
mkdir -p /tmp/p4mac/ext /tmp/p4mac/wheels
cp "$W" "$P" /tmp/p4mac/wheels/
/tmp/p4venv/bin/python -m zipfile -e "$W" /tmp/p4mac/ext
ls /tmp/p4mac/ext/memdio_rs_native/*.so >/dev/null || { echo "FAIL: native .so missing"; exit 1; }
echo "ok: wheels staged + extracted"
EOS
```

A wheel hash mismatch is a stop condition: the wheel set must be identical to the gate's (VC-8).

## 6. Run the repeats

### Step 1 — host attestation (produced on the host, by the provisioning step)

The harness refuses to run without an attestation file (`--attestation`), which is the mechanical
expression of the local-execution ban (protocol §6.3). Create it in the workspace, hash it, and put
the hash in the session note:

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
W=/tmp/p4mac
/tmp/p4venv/bin/python - "$W/.bench-host-ok.json" <<'PY'
import json, platform, secrets, sys
from datetime import datetime, timezone
att = {
    "platform": platform.platform(),            # must start with macOS-26.5-arm64
    "python": platform.python_version(),        # must be 3.12.x
    "nonce": secrets.token_hex(16),
    "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "workdir_kind": "remote-$WORK",
}
open(sys.argv[1], "w").write(json.dumps(att, sort_keys=True) + "\n")
print(json.dumps(att, sort_keys=True))
PY
shasum -a 256 "$W/.bench-host-ok.json"
EOS
```

Record the printed JSON and its SHA256 in the receipt. The file is **never committed** and is
deleted in §8. Its nonce is not a credential; it only binds this workspace to this session. Note
the residual risk the protocol states: an attestation can be forged by a human, so it is a process
control, not cryptography (§11 of the protocol).

### Step 2 — launch detached with a completion marker

A session is ~14 `run_bench.py` invocations; under password auth it would be killed by the 600 s
cap, so run over key-based SSH **detached** and poll for a marker instead of holding the connection:

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
W=/tmp/p4mac; L=/tmp/p4logs; mkdir -p "$L" "$W/results"
cd "$W"
unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy
export PYTHONPATH="$W:$W/ext"
export MEMDIO_ACCURACY_TOLERANCE=0.25
unset MEMDIO_USE_RUST
export PYTHONUNBUFFERED=1

# PHASE4_REV / script paths are fixed inside the staged tree.
nohup bash -c '
  /tmp/p4venv/bin/python memdio-rs/bench/run_repeats.py \
    --host mac --workload short --rounds 7 --seed auto \
    --gate-dir docs/releases/phase0 \
    --workdir "$PWD" \
    --attestation "$PWD/.bench-host-ok.json" \
    --out "$PWD/results/short"
  echo $? > "$PWD/../p4logs/repeats-mac-short.rc"
' > "$L/repeats-mac-short.log" 2>&1 &
echo $! > "$L/repeats-mac-short.pid"
echo "launched pid=$(cat "$L/repeats-mac-short.pid")"
EOS
```

Notes:

- **Contract check before running:** §6.1 of the protocol takes one `--workload` per invocation; if
  the reviewed implementation exposes a single-session form, use that form and record the realised
  cell order instead. Do not invent flags the script does not have.
- The `long` cell is launched the same way (`--workload long --out "$PWD/results/long"`)
  **after** `short` completes, or
  interleaved with a second host's cells if the session spans hosts (protocol §4.2: never batch by
  host). On this host alone the two cells run sequentially. Each workload writes only into its
  own `results/<workload>/` directory (protocol §7.0, Decision A).
- If a detached process is started, register it per the standing rule
  (`cao-ctl track add mac-mini <pid> "<phase4 repeat session>"`) and delete the entry in §8.

### Step 3 — poll (no busy loop)

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 \
  'L=/tmp/p4logs; tail -n 20 "$L/repeats-mac-short.log"; \
   kill -0 "$(cat "$L/repeats-mac-short.pid")" 2>/dev/null && echo RUNNING || echo DONE'
```

Poll at a sensible interval (e.g. every 2–5 minutes). Completion evidence is: the pid is gone
**and** the wrapper has written `$L/repeats-mac-short.rc`. Record both.

### Step 4 — read the harness exit status

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 \
  'L=/tmp/p4logs; [ -f "$L/repeats-mac-short.rc" ] && echo "rc=$(cat "$L/repeats-mac-short.rc")" || echo "rc=MISSING"; tail -n 5 "$L/repeats-mac-short.log"'
```

The `nohup bash -c '... ; echo $? > …rc'` wrapper in Step 2 records the harness exit code even
though the process is detached. Exit `0`, `3`, `4` or `5` are harness codes (protocol §6.2), not
gate codes. Under E3 = B each *round* must exit `1`; a round exiting `0` means
`GATE_CONTRACT_CHANGED` and aborts the session — do not "fix" it.

## 7. Artifact pull and verification

### Step 1 — bundle on the host, then pull (key-based `cat`)

`mac_scp.py` cannot pull (§2.4). Bundle first so the transfer is one byte-exact stream:

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
cd /tmp/p4mac
rm -f /tmp/p4-parity-mac.tar.gz
tar -czf /tmp/p4-parity-mac.tar.gz results .bench-host-ok.json
shasum -a 256 /tmp/p4-parity-mac.tar.gz; wc -c < /tmp/p4-parity-mac.tar.gz
EOS
```

```bash
set -euo pipefail
LOCAL=/tmp/p4-parity-mac.tar.gz
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'cat /tmp/p4-parity-mac.tar.gz' > "$LOCAL" 2>/tmp/p4-pull.err
shasum -a 256 "$LOCAL"; wc -c < "$LOCAL"
```

Compare against the on-host digest and size. On mismatch: retry once, then stop (the artifact is
untrustworthy). **Fallback** if only password auth is available: `pull_mac_file.py` base64-over-ssh,
bounded at **120 s** (`pull_mac_file.py:3`) — adequate for a small bundle, but always verify the
SHA-256.

Do **not** pull before the run has finished: an incomplete `postfix-parity-mac.json` in
either `results/short/` or `results/long/` is not a partial result, it is an invalid one.

### Step 2 — verify the pulled artefacts (VC-1 … VC-12)

```bash
cd /tmp && rm -rf /tmp/p4check && mkdir /tmp/p4check && tar -xzf /tmp/p4-parity-mac.tar.gz -C /tmp/p4check
cd /tmp/p4check
ls results results/short results/long
shasum -a 256 results/short/postfix-parity-mac.json results/short/postfix-MANIFEST.txt \
              results/long/postfix-parity-mac.json  results/long/postfix-MANIFEST.txt
python3 - <<'PY'
import json, hashlib, pathlib, sys
root = pathlib.Path("/tmp/p4check/results")
for wl in ("short", "long"):
    cell = root / wl                      # per-workload dir (protocol 7.0, Decision A)
    parity = json.loads((cell / "postfix-parity-mac.json").read_text())
    print(wl, "schema", parity["schema"], "status", parity["status"], "decision_grade", parity["decision_grade"])
    assert parity["schema"] == "postfix-parity-v1"
    assert parity["decision_grade"] is True, "mac must be decision-grade (protocol 4.1)"
    assert parity["gate_frozen"]["all_match_provenance"] is True
    assert parity["gate_frozen"]["untouched_after_session"] is True
    blk = parity["workloads"][wl]
    print(wl, "valid", blk["rounds_valid"], "seed", blk["seed"], "claim_eligible", blk["claim_eligible"])
    assert blk["rounds_valid"] >= 5, "INSUFFICIENT_N"
    files = {f: json.loads((cell / f).read_text()) for f in blk["round_files"]}
    for name, r in files.items():
        assert r["gate_run_ref"] == blk["gate_run_ref"], (name, "gate_run_ref")
        assert r["host_platform"] == "macOS-26.5-arm64-arm-64bit", (name, "platform")
        assert r["environment"]["accuracy_tolerance"] == 0.25, (name, "tolerance")
        assert r["environment"]["use_rust_env"] is None, (name, "use_rust_env")
        assert r["environment"]["proxy_vars_unset"] is True, (name, "proxy")
        assert r["environment"]["backend"]["active"] == "rust", (name, "backend")
        assert r["environment"]["backend"]["rust_active"] is True, (name, "backend")
    orders = [ (r["round"] % 2 == 1 and r["order"]["codec"] == ["python","rust"])
               or (r["round"] % 2 == 0 and r["order"]["codec"] == ["rust","python"])
               for r in files.values() ]
    assert all(orders), "order/alternation rule violated (VC-4)"
    assert all(r["order"]["semantic"] == ["python"] for r in files.values())
print("VC checks passed (gate hash comparison is §3 Step 1 + the parity gate_frozen block)")
PY
```

Then confirm:

- every manifest line matches `sha256(file)` and `bytes` for its artifact (VC-11);
- `results/<workload>/postfix-MANIFEST.txt` (one per cell) is append-only and has one line
  per artifact in the §7.4 format;
- no `gate.passed` key exists anywhere in the repeat artifacts (CC-5/VC-9) — a grep for
  `"gate"` should only find `gate_frozen`, `gate_run_ref`, `gate_artifact`, `gate_snapshot`;
- the `semantic` block is `NOT_MEASURED_SCOPE_B` and `semantic.python.proxy == false`;
- `claims[]` under E3 = B has no assertable semantic entry (VC-12).

Archive the bundle and its SHA-256; **never** commit the attestation or `$WORK` bundles
(protocol §7.5).

### Step 3 — attestation in the session record

The receipt must state: attestation file SHA256, platform/python it reported, session nonce
(if the protocol requires it in the note), harness script SHA256, `PHASE4_REV`, the gate hashes
verified in §3, and the harness exit codes. Keep it factual: this proves the workspace was
provisioned on the host, not that a human could not forge it.

## 8. Cleanup (all `/tmp` files, fail-visible)

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
rm -rf /tmp/p4mac /tmp/p4inbox /tmp/p4venv /tmp/p4logs /tmp/p4out /tmp/p4-parity-mac.tar.gz
for d in /tmp/p4mac /tmp/p4inbox /tmp/p4venv /tmp/p4logs /tmp/p4out /tmp/p4-parity-mac.tar.gz; do
  [ -e "$d" ] && { echo "FAIL: $d still exists"; exit 1; } || echo "removed: $d"
done
echo "--- processes"
pgrep -fl 'run_bench|run_repeats' && { echo "FAIL: process remains"; exit 1; } || echo "ok: none"
echo "--- checkout untouched"
cd "$HOME/memdio" && git rev-parse --abbrev-ref HEAD && git rev-parse --short HEAD
git status --porcelain | sed -n '1,5p'
EOS
```

Also remove the operator-side temporaries once the bundle is archived: `/tmp/p4-src.tar.gz`,
`/tmp/p4-parity-mac.tar.gz`, `/tmp/p4-pull.err`, and `/tmp/p4check`. If a detached run was
registered, delete the tracking entry (`cao-ctl track rm <id>`).

**Deliberately kept:** the pulled/archived artifacts and the receipt; `~/memdio` (untouched);
`~/.cargo` is not involved (no build). The run must leave **no** `/tmp` file behind on the host.

## 9. Evidence and receipt

```
docs/releases/phase4/                     # or the supervisor-designated archive path
  mac/short/
    postfix-parity-mac.json
    postfix-parity-summary.md
    postfix-timing-mac-short-rNN.json
    postfix-MANIFEST.txt
  mac/long/
    postfix-parity-mac.json
    postfix-parity-summary.md
    postfix-timing-mac-long-rNN.json
    postfix-MANIFEST.txt
  session-receipt.md
  SHA256SUMS
```

`session-receipt.md` must record:

| Field | Source |
|---|---|
| `PHASE4_REV` (commit + subject), harness `run_repeats.py` SHA256 | §3 Step 3 |
| `run_bench.py` MD5 == `bd648092…` | §3 Step 1 |
| Four gate JSON hashes == `provenance.md` | §3 Step 1, §4 Step 3 |
| Source tarball SHA256 + bytes | §3 Step 2, §4 Step 3 |
| Wheel SHA256s (native + pure) | §5 Step 1 |
| Host attestation JSON + SHA256 | §6 Step 1 |
| Per-cell: rounds requested/valid/invalid, harness exit code, wall clock | §6 Step 2–4 |
| Pulled bundle SHA256 + size; VC-1…VC-12 results | §7 |
| Cleanup confirmations (paths removed, no processes, checkout unchanged) | §8 |
| Explicit non-claims: single-run values are "descriptive single-run"; semantic ≥1.3× is withdrawn under E3 = B; no cross-host ratio | protocol §9 |

## 10. Stop conditions

1. Any gate JSON hash ≠ `provenance.md`, or `run_bench.py` MD5 ≠ `bd648092…`.
2. `PHASE4_REV` has no `run_repeats.py`, or the script's CLI does not match its review.
3. Any stale `/tmp/p4*` path from a previous session that cannot be attributed.
4. `pip`/model fetch failure, or `import fastembed/sqlite_vector` fails.
5. Wheel SHA256 mismatch, or the native `.so` is absent from `ext`.
6. Attestation missing, wrong platform, or non-3.12 interpreter.
7. Any round with `backend.active != "rust"`, `use_rust_env` set, `proxy_vars_unset` false, or
   tolerance ≠ 0.25 — reject that round; if it voids the cell, stop.
8. A round exits `0` (`GATE_CONTRACT_CHANGED`) or the harness exits `4`/`5`.
9. Free disk < 10 Gi, or a detached process still running at cleanup time.
10. Any step would write into `~/memdio`, commit an artifact, or require a build/Agent37 instance.

**Shell-safety rules:** `set -euo pipefail`; never `grep -q`, `ls | head -1`, `find | head -1` or
`git status | head` (SIGPIPE under `pipefail`) — use `sed -n '1,5p'`, `find … -print -quit` or glob
arrays; capture tool output before matching; every remote block prints explicit `ok:`/`FAIL:`.

## 11. Explicit non-actions (this document)

No benchmark, no build, no install, no remote execution, no Agent37 instance created/started/
deleted (creation is not authorized and requires explicit user approval), no gate run, no commit/
push/tag, no credential read into logs, no PASS claim.

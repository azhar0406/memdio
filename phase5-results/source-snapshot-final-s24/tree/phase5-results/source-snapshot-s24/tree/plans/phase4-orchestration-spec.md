# Phase 4 — remote orchestration spec (repeat driver)

**Status: DESIGN ONLY — READ-ONLY.** This document specifies an operator-side driver that
executes the Phase 4 repeat protocol on remote hosts. Nothing here was run: no benchmark, no
host contact, no credential read, no Agent37 instance created/started/deleted, no source file
edited outside this one. **Agent37 instance creation is NOT authorized and requires explicit
user approval**; Mac Mini SSH is read-only inspection unless a task explicitly authorizes a
run, and no such authorization exists today. Every command block below is documentation.
[Repeat protocol](phase4-repeat-protocol.md) · [Mac runbook](phase4-runbook-mac.md) ·
[Agent37 runbook](phase4-runbook-agent37.md) · [Bench/parity program](phase4-bench-parity.md) ·
[Backlog: blocked actions](../backlog.md#L38) · [User rulings](../decisions.md)

## 1. Purpose and boundary

The per-host runbooks say *how* to stage, run, pull and clean up on one host. This spec defines
the **driver layer** that sequences those procedures across hosts and cells, enforces the
authorization and attestation gates, and hands artifacts to `run_repeats.py`'s aggregation
contract without re-deriving any measurement.

Explicit non-goals:

- It does not measure, time, aggregate or interpret. Statistics and envelopes are produced
  **only** by `memdio-rs/bench/run_repeats.py` ([protocol §6](phase4-repeat-protocol.md#L250),
  §7). The driver validates and transports; it never edits a round JSON.
- It does not decide `gate.passed`, parity, or any claim; it must not contain the forbidden
  keys of [protocol §7.2](phase4-repeat-protocol.md#L554) anywhere in its own output.
- It does not create a new benchmark method. Round semantics, alternation, seed, n_ops and
  statistics are the protocol's, unchanged.
- It does not build wheels, change `run_bench.py`, or touch E6 artifacts.
- It does not create/start/delete an Agent37 instance as part of this document. The adapter
  implementation is specified as a **future, approval-gated** path only.

## 2. Gates: three independent controls

| Gate | What it proves | Artifact | Failure behavior |
|---|---|---|---|
| G1 — **user authorization** (operator-minted) | A human approved hosts, source commit, cells, rounds, pull location, and (if applicable) Agent37 lifecycle | `--authorization <path>` JSON; its sha256 recorded; never contains credentials | Refuse to plan; exit 10 |
| G2 — **host attestation** (host-minted) | The run executes in a provisioned remote workspace, not on the operator laptop ([protocol §6.3](phase4-repeat-protocol.md#L288)) | `$WORK/.bench-host-ok.json`, its sha256 recorded in the session note | Refuse to run; exit 13 |
| G3 — **evidence integrity** (frozen bytes) | Gate JSONs, `run_bench.py`, harness and wheels are the reviewed bytes | hashes vs `postfix-SOURCE_HASHES.txt` / provenance | Abort session; exit 12/14 |

G1 is new in this spec; the runbooks describe the approval in prose
([Mac runbook §0](phase4-runbook-mac.md), [Agent37 runbook §0](phase4-runbook-agent37.md)).
The driver makes it machine-readable so a stale or partial approval cannot silently authorize
a different host/commit/cell set. G1 never substitutes for G2: a forged authorization still
cannot satisfy the on-host attestation, and a valid attestation still cannot authorize a run
by itself.

### 2.1 Authorization record (G1) — schema

```json
{
  "schema": "phase4-authorization-v1",
  "authorized_by": "user",
  "recorded_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "expires_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "source_commit": "<full 40-hex reviewed commit>",
  "hosts": ["mac"],
  "agent37_lifecycle": {"create": false, "delete": false},
  "cells": [{"host": "mac", "workload": "short"}, {"host": "mac", "workload": "long"}],
  "rounds": 7,
  "pull_dir": "results/phase4/<session-id>",
  "notes": "wording copied verbatim from the user's approval message"
}
```

Rules: `hosts` must equal the cells' host set; `rounds` must be `>= 5` for any cell whose
summary will be `claim_eligible`; `agent37_lifecycle.create|delete` must be `true` **and** the
approval message must name the instance action, or the Agent37 adapter stays disabled; an
absent/expired/edited record fails closed. The record is committed (it holds no secrets) as
`docs/releases/phase4/authorization-<session-id>.json` only after the run completes and only
when separately authorized; the driver hashes it for the receipt.

## 3. Driver contract (proposed `tools/p4_orchestrator.py`)

The path does not exist; creating it is a separate, reviewed change. The driver is pure Python
(3.11+), operator-side, with no benchmark imports and no dependency on `run_bench.py` internals.

```
p4_orchestrator.py plan   --config <session.json> [--authorization <json>] [--dry-run]
p4_orchestrator.py run    --config <session.json> --authorization <json> [--resume <state>]
p4_orchestrator.py pull   --config <session.json> --state <state>
p4_orchestrator.py verify --config <session.json> --archive <dir>
p4_orchestrator.py clean  --config <session.json> --state <state> [--force-after-abandon]
p4_orchestrator.py inspect --host {mac|a37}          # read-only, no mutation
```

Design rules:

1. **One session id, one state file.** `state` lives in `/tmp/p4-orchestrator/<session>.json`
   (operator host, never committed). It records stage transitions, hashes and PIDs/markers —
   never credentials, never an Agent37 instance id (only `instance_nonce`).
2. **Idempotent stages.** Each stage checks remote state before mutating (`test -f marker`,
   `pgrep`, hash match) so a resumed run does not duplicate work or silently re-time a cell.
3. **Adapters behind one interface.** `stage()`, `attest()`, `start()`, `poll()`, `bundle()`,
   `pull()`, `cleanup()` per host; the Mac and Agent37 adapters implement the same calls with
   different transports. `--dry-run` prints the exact command plan and contacts no host.
4. **Driver never invokes `run_bench.py` directly.** It invokes `run_repeats.py` once per
   (host, workload) cell, so the harness owns round order, envelopes and aggregation
   ([protocol §6.1](phase4-repeat-protocol.md#L255)).
5. **Harness now exists; pin it.** `memdio-rs/bench/run_repeats.py` is in the tree. The driver
   resolves it at the reviewed commit and pins its SHA-256; it refuses to run if the file is
   missing or differs from the reviewed hash. Reconciliation is **not finished**: the harness
   test file currently reports **43 passed / 14 failed** (`python -m pytest -q
   memdio-rs/bench/test_run_repeats.py`, observed read-only 2026-12-12); the 14 pending tests
   must be reconciled before any authorized session. `--selftest` and `--dry-run` (below) are
   the harness's own offline checks; neither runs a benchmark.

### 3.1 Session config (proposed, committed with the results)

```json
{
  "schema": "phase4-session-v1",
  "session_id": "p4-20261212-a",
  "source_commit": "<full sha>",
  "harness": {"run_repeats_sha256": "<64-hex>", "run_bench_md5": "bd648092b2ddb460c0c6d392df47c6e6"},
  "gate_dir": "docs/releases/phase0",
  "cells": [
    {"host": "mac", "workload": "short", "rounds": 7},
    {"host": "mac", "workload": "long",  "rounds": 7}
  ],
  "hosts": {
    "mac": {"adapter": "ssh-key", "target": "qoneqttesting@100.109.161.3",
            "work": "/tmp/p4mac", "venv": "/tmp/p4venv", "logs": "/tmp/p4logs"},
    "a37": {"adapter": "a37-api", "work": "/home/node/p4rep", "venv": "/home/node/p4venv",
            "logs": "/home/node/p4logs", "template": "agent37-base"}
  },
  "retry": {"transport": 2, "transfer": 1, "round": 1},
  "timeouts_s": {"stage": 900, "short_run": 1800, "long_run": 5400, "pull": 600, "cleanup": 300},
  "pull_dir": "results/phase4/<session_id>"
}
```

The config is plain data; secrets are never fields. `target` is a host alias, not a password.

### 3.2 Harness CLI — exact contract (as implemented 2026-12-12)

The driver invokes exactly this interface; it does not pass undocumented flags:

```
python memdio-rs/bench/run_repeats.py \
  --host {mac|a37} --workload {short|long} --rounds 7 --seed auto \
  --gate-dir docs/releases/phase0 \
  --workdir "$WORK" --attestation "$WORK/.bench-host-ok.json" --out "$WORK/results/{short|long}"
```

| Flag | Required for a real run | Rule |
|---|---|---|
| `--host` | yes | `mac` \| `a37`; exact platform/py pins below |
| `--workload` | yes | `short` \| `long` |
| `--rounds` | no (default 7) | `< 5` fails with exit 5 before any run |
| `--seed` | no (default `auto`) | `auto` = `int(sha256(gate JSON)[:8],16)`; numeric only for a reproduced re-run |
| `--gate-dir` | no (default `docs/releases/phase0`) | gate JSONs are hash-checked against the pinned values |
| `--workdir` | no | `$WORK` on the remote host; the harness default output is `$WORK/results`, which the driver never relies on |
| `--attestation` | **yes** | real runs with no `--host`/`--workload`/`--attestation` exit 5 |
| `--out` | no | output directory; the driver passes the cell's own `$WORK/results/<workload>` (protocol §7.0) |
| `--dry-run` | — | synthetic provider; writes envelopes+summary, runs no benchmark; defaults to `mac`/`short` and needs no attestation |
| `--selftest` | — | pure-function assertions only, exit 0 |

`--dry-run`/`--selftest` are **harness** offline checks, distinct from the driver's own
`plan --dry-run` (which prints commands and contacts no host). The driver runs
`run_repeats.py --selftest` in preflight and `--dry-run` as a staging smoke test before any
real cell.

Exit codes (harness, per protocol §6.2; disjoint from the gate's `0/1/2`):

| Code | Meaning |
|---|---|
| `0` | all requested rounds valid; envelopes + summary written |
| `3` | one or more invalid rounds, but `rounds_valid >= 5` |
| `4` | `INSUFFICIENT_N` (`rounds_valid < 5`) |
| `5` | integrity/environment abort (attestation, gate hash, platform/python, tolerance, proxy, gate-contract change); a summary with `status: "GATE_CONTRACT_CHANGED"` may be written before returning 5 |

Attestation pins the harness enforces exactly (both hosts use `workdir_kind: "remote-$WORK"`):

| Field | mac | a37 |
|---|---|---|
| `platform` | `macOS-26.5-arm64-arm-64bit` | `Linux-4.19.0-gvisor-x86_64-with-glibc2.36` |
| `python` | `3.12.13` | `3.11.2` |
| `workdir_kind` | `remote-$WORK` | `remote-$WORK` |

## 4. State machine

```
PLAN ─> PREFLIGHT ─> STAGE ─> ATTEST ─> RUN ─> POLL ─> BUNDLE ─> PULL ─> VERIFY ─> CLEAN
  │         │           │        │        │      │         │        │        │        │
  └─────────┴───────────┴────────┴────────┴──────┴─────────┴────────┴────────┴────────┘
                        any failure jumps to CLEAN, then exits with its taxonomy code
```

Per cell the driver persists: `stage_ok`, `attestation_sha256`, `attestation_json`,
`run_pid_or_marker`, `run_rc`, `bundle_sha256`, `bundle_bytes`, `pulled_sha256`,
`envelope_files[]`, `cleanup_ok`. `VERIFY` fails the session if any check below fails; it
never "fixes" a file.

`PREFLIGHT` (operator host, read-only): resolve `source_commit`, verify
`git cat-file -e <rev>:memdio-rs/bench/run_repeats.py`, hash `run_bench.py` and require
`bd648092b2ddb460c0c6d392df47c6e6`, hash the four gate JSONs and require the provenance
values, then load G1 and require the sets to match. Any mismatch is an evidence incident:
stop, do not refresh ([Mac runbook §3](phase4-runbook-mac.md)).

## 5. Per-host command plans

All commands below are documentation. Mac uses key-based SSH
(`ssh -o BatchMode=yes qoneqttesting@100.109.161.3`); the password helpers
(`mac_ssh.py`, `mac_scp.py`, `pull_mac_file.py`) are the documented fallback and read
credentials only from the localhost env-server.

### 5.1 Mac adapter (adapter `ssh-key`)

Pinned paths from the Mac runbook: `$WORK=/tmp/p4mac`, venv `/tmp/p4venv`, inbox
`/tmp/p4inbox`, logs `/tmp/p4logs`, output `/tmp/p4out`.

```bash
# STAGE (idempotent; refuses to reuse a dirty tree)
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
for d in /tmp/p4mac /tmp/p4inbox /tmp/p4venv /tmp/p4logs /tmp/p4out; do
  [ -e "$d" ] && { echo "DIRTY: $d"; exit 20; }
done
mkdir -p /tmp/p4mac /tmp/p4inbox /tmp/p4logs /tmp/p4out
EOS
# transfer the deterministic tarball (scp helper), verify sha256 on host, extract, then:
#   - venv:    "$BASE" -m venv /tmp/p4venv
#   - wheel:   python -m pip install --no-deps <wheel> (or extract into $WORK/ext)
#   - deps:    the runbook's prepared dependency set
#   - gate:    four JSONs copied read-only into $WORK/docs/releases/phase0
# The exact tar/venv/wheel blocks are Mac runbook §4 Steps 2–3 and are not duplicated here.

# ATTEST — produced ON the host by provisioning, never by the operator
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
W=/tmp/p4mac
/tmp/p4venv/bin/python - "$W/.bench-host-ok.json" <<'PY'
import json, platform, secrets, sys
from datetime import datetime, timezone
att = {
    "platform": platform.platform(),          # must start with the gate host string
    "python": platform.python_version(),      # must be exactly 3.12.13 on mac
    "nonce": secrets.token_hex(16),
    "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "workdir_kind": "remote-$WORK",
}
open(sys.argv[1], "w").write(json.dumps(att, sort_keys=True) + "\n")
PY
shasum -a 256 "$W/.bench-host-ok.json"
EOS

# RUN — detached, one invocation per cell; marker + pid, never a held SSH session
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
W=/tmp/p4mac; L=/tmp/p4logs
cd "$W"
export PYTHONPATH="$W:$W/ext"
export MEMDIO_ACCURACY_TOLERANCE=0.25
unset MEMDIO_USE_RUST http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY NO_PROXY || true
nohup /tmp/p4venv/bin/python memdio-rs/bench/run_repeats.py \
  --host mac --workload short --rounds 7 --seed auto \
  --gate-dir docs/releases/phase0 \
  --workdir "$W" --attestation "$W/.bench-host-ok.json" \
  --out "$W/results/short" > "$L/repeats-mac-short.log" 2>&1 &
echo $! > "$L/repeats-mac-short.pid"
EOS

# POLL — marker file only, exponential backoff 15→60 s, budget from config
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 \
  'L=/tmp/p4logs; tail -n 20 "$L/repeats-mac-short.log"; \
   [ -f "$L/repeats-mac-short.rc" ] && echo "rc=$(cat "$L/repeats-mac-short.rc")" || echo rc=MISSING'
```

The launcher must write `echo $? > "$L/repeats-mac-<workload>.rc"` in the same shell so the
harness exit code survives the detached session. The exact `set -e`/marker pattern is
[Mac runbook §5 Step 2](phase4-runbook-mac.md).

### 5.2 Agent37 adapter (adapter `a37-api`) — disabled until approved

**Creating or deleting an instance is not authorized. The adapter is implemented only after a
G1 record with `agent37_lifecycle.create = true` names the lifecycle action, and the approval
must also cover deletion (cleanup) or the session cannot run at all.**

```bash
# Gated create — DOCUMENTATION ONLY
IID=$(python3 a37.py create --name "memdio-repeat-$(date +%Y%m%d)" | ...)   # capture id
cao-ctl track add agent37 "$IID" "phase4 repeat session <session-id>"
python3 a37.py get "$IID"        # poll status: running
# stage: base64 48k-chunk exec upload of the deterministic tarball; verify sha256 on host
python3 a37.py exec "$IID" -- 'cd /home/node && mkdir -p p4rep p4logs p4out'
python3 a37.py exec "$IID" -- 'tar -xzf /home/node/p4-src.tar.gz -C /home/node/p4rep'
# attestation minted on the instance (nonce from /proc, workdir_kind "remote-$WORK";
# platform must be Linux-4.19.0-gvisor-x86_64-with-glibc2.36, python 3.11.2)
python3 a37.py exec "$IID" -- 'python3 - <<PY ... PY'
# launch detached; one invocation per cell (interpreter = the instance's approved
# cp311 python, e.g. /home/node/p4venv/bin/python or python3.11 per the runbook)
python3 a37.py exec-bg "$IID" -- 'cd /home/node/p4rep && PYTHONPATH=$PWD:$PWD/ext \
  MEMDIO_ACCURACY_TOLERANCE=0.25 nohup /home/node/p4venv/bin/python \
  memdio-rs/bench/run_repeats.py --host a37 --workload short --rounds 7 --seed auto \
  --gate-dir docs/releases/phase0 --workdir "$PWD" --attestation "$PWD/.bench-host-ok.json" \
  --out "$PWD/results/short" > /home/node/p4logs/repeats-a37-short.log 2>&1; \
  echo $? > /home/node/p4logs/repeats-a37-short.rc'
# poll by reading the marker/log over exec; never busy-loop
python3 a37.py exec "$IID" -- 'cat /home/node/p4logs/repeats-a37-short.rc 2>/dev/null || echo MISSING'
```

Agent37 uses the cp311 interpreter/venv built for the instance; `platform.python_version()` in
the attestation must match that venv, and `platform.platform()` must equal the corresponding
gate `host` string or the round is rejected by VC-5. Transfer, dependency install and cleanup
details stay in [Agent37 runbook §3–§7](phase4-runbook-agent37.md); this spec does not restate
them.

## 6. Attestation file (G2)

One file per session per host, written **by the provisioning step on that host**, in `$WORK`:

```json
{
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "nonce": "<32+ hex, fresh per session>",
  "platform": "macOS-26.5-arm64-arm-64bit",
  "python": "3.12.13",
  "workdir_kind": "remote-$WORK"        // identical on a37; any other value is refused
}
```

Driver rules:

- Hash it on the host (`shasum -a 256` / `sha256sum`) and record hash + parsed JSON in the
  state, receipt and session note; pass the **file path** via `--attestation`, and the harness
  validates its contents (there is no hash flag — the hash is the operator's receipt, the
  content check is the harness's gate) ([protocol §6.3](phase4-repeat-protocol.md#L288)).
- Validate before `RUN` against the harness pins (it re-checks them and returns 5 on
  mismatch): `platform` must equal `macOS-26.5-arm64-arm-64bit` / `Linux-4.19.0-gvisor-x86_64-with-glibc2.36`,
  `python` must equal `3.12.13` / `3.11.2`, `workdir_kind` exactly `remote-$WORK`, `nonce`
  non-empty and unique across sessions.
- Also pass `--workdir` and `--out` exactly as staged, and keep the environment clean:
  `MEMDIO_ACCURACY_TOLERANCE=0.25`, `MEMDIO_USE_RUST` unset, all proxy variables unset — the
  harness returns 5 if any differs.
- Never commit the file ([protocol §10](phase4-repeat-protocol.md#L646)); the hash and JSON
  may be recorded in the session note because the nonce is not a credential.
- No retry with a reused nonce. A regenerate means a new session id and a new hash.

## 7. Repeat loop and alternation

- One `run_repeats.py` invocation per `(host, workload)` cell, `--rounds` from the approved
  config (floor 5, target 7). The harness performs the within-round `python→rust` /
  `rust→python` alternation by round parity and the paired sampling
  ([protocol §4.2](phase4-repeat-protocol.md#L149)); the driver must not reorder,
  merge or drop rounds.
- **Cross-cell order:** the driver alternates cells across hosts rather than batching one host
  (`mac-short, a37-short, mac-long, a37-long`). This is the driver-level reading of the
  protocol's "do not batch by host" rule. It cannot interleave individual rounds because one
  invocation owns a whole cell; that limitation is recorded in §12.
- `seed: auto` only, unless a reproduced re-run is explicitly approved with the numeric seed
  recorded identically ([protocol §6.1](phase4-repeat-protocol.md#L255)).
- The driver must not start the second workload on a host while the first is still running there
  (one active cell per host; otherwise CPU contention voids comparability).

## 8. Artifact pull and local archive

Pull **after** the completion marker, never before — an incomplete summary is not evidence
([Mac runbook §7](phase4-runbook-mac.md)).

```bash
# Mac: bundle on host, one byte-exact stream, verify hash+size on both sides
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
cd /tmp/p4mac
rm -f /tmp/p4-parity-mac.tar.gz
tar -czf /tmp/p4-parity-mac.tar.gz results .bench-host-ok.json
shasum -a 256 /tmp/p4-parity-mac.tar.gz; wc -c < /tmp/p4-parity-mac.tar.gz
EOS
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'cat /tmp/p4-parity-mac.tar.gz' > "$LOCAL"
```

Agent37 pulls each artifact with `python3 pull_a37_file.py "$IID" <remote-path> > <local>`
(base64 over exec; 120 s cap per file) and then verifies the same hashes. For a multi-file
bundle, prefer one tar.gz produced on the instance and pulled once.

Local layout (repo-relative, never absolute host paths):

```
results/phase4/<session-id>/
  driver-receipt.json
  session.json
  mac/short/{.bench-host-ok.json.readonly, postfix-parity-mac.json, postfix-parity-summary.md,
             postfix-timing-mac-short-r*.json, postfix-MANIFEST.txt}
  mac/long/{...same shape, timing files mac-long...}
  a37/short/{...same shape...}
  a37/long/{...same shape...}
```

Each pull destination mirrors the host's per-cell directory `results/<workload>/`
([protocol §7.0](phase4-repeat-protocol.md), Decision A): the four
aggregate files are `mac/short`, `mac/long`, `a37/short`, `a37/long`, and no workload can
overwrite another's `postfix-parity-<host>.json`.

Note: the attestation copy is archived **outside** the committed tree or under a git-ignored
path; it is never committed, and only its hash appears in committed notes. Every pulled file
is re-hashed against the manifest line before `VERIFY` accepts it
([protocol §7.4](phase4-repeat-protocol.md), §10).

## 9. Retry policy and failure taxonomy

| Condition | Retries | Rule |
|---|---|---|
| SSH connect/timeout before any mutation | 2, backoff 5 s/20 s | retry only if no mutating command ran; a mutation with unknown outcome requires a read-only state check first |
| Transfer hash/size mismatch | 1 | re-transfer once; second mismatch aborts (exit 15); never "repair" bytes |
| Attestation missing/mismatched | 0 | abort (exit 13), new session id if regenerated |
| Round invalid inside the cell | harness-owned | at most one retry per round (`attempt: 2`), original file kept; the driver adds no retries ([protocol §6.5](phase4-repeat-protocol.md#L303)) |
| Cell completes with `rounds_valid < 5` (harness rc `4`) | 0 | record `INSUFFICIENT_N`; do not re-run to "get to 5" under the same session id |
| `run_repeats.py` rc `0` | 0 | all requested rounds valid; proceed to pull/verify |
| `run_repeats.py` rc `3` | 0 | some invalid rounds but ≥5 valid; proceed, preserve invalid files, mark receipt degraded |
| `run_repeats.py` rc `4` | 0 | `INSUFFICIENT_N`; no claim; proceed to pull/verify, driver exits 14 at session end |
| `run_repeats.py` rc `5`, summary status not `GATE_CONTRACT_CHANGED` | 0 | integrity/environment abort; preserve round files, clean up, exit 14 |
| `run_repeats.py` rc `5`, summary status `GATE_CONTRACT_CHANGED` | 0 | gate contract changed under the program; clean up, exit 17 |
| `run_bench.py` exit `2`/unparseable JSON | harness-owned | invalid round, retained; no driver retry |
| Pull incomplete / process still running | 0 | wait/poll until timeout, then abort with partial evidence marked `INCOMPLETE` |
| Cleanup failure | 2 | re-run idempotent delete/remove; if still failing, exit 16 and report so billing/files are not left silently |

Driver exit codes (distinct from harness and gate codes): `0` session complete and verified;
`10` authorization missing/expired/mismatched; `11` host unreachable; `12` staging/source
hash mismatch; `13` attestation invalid; `14` run aborted (`INSUFFICIENT_N` or harness `5`);
`15` pull integrity failure; `16` cleanup incomplete; `17` gate contract changed; `18`
harness missing/not reviewed.

Never: re-run a finished cell to improve numbers, edit a round JSON, drop an invalid round
file, pool hosts, or compute a ratio outside `run_repeats.py`.

## 10. Cleanup

Cleanup runs in a `finally` path on success, failure and abort, after a successful pull (or an
explicit abandon that marks the archive `INCOMPLETE`). It is idempotent.

Mac:

```bash
ssh -o BatchMode=yes qoneqttesting@100.109.161.3 'bash -s' <<'EOS'
set -euo pipefail
rm -rf /tmp/p4mac /tmp/p4inbox /tmp/p4venv /tmp/p4logs /tmp/p4out /tmp/p4-parity-mac.tar.gz
for d in /tmp/p4mac /tmp/p4inbox /tmp/p4venv /tmp/p4logs /tmp/p4out; do
  [ -e "$d" ] && { echo "LEFTOVER: $d"; exit 1; }
done
pgrep -f 'run_bench.py|run_repeats.py' && { echo "PROCESS LEFT"; exit 1; } || true
echo CLEAN_OK
EOS
```

Agent37 (only if this session created the instance, and only under an approval that covers
deletion):

```bash
python3 a37.py delete "$IID"                 # expect {"deleted":true}
python3 a37.py get "$IID"                    # expect 404
python3 a37.py list                          # expect empty data
cao-ctl track done agent37 "$IID"
```

`~/memdio` on the Mac is deliberately untouched. The instance id is never written into a
committed artifact; the receipt records `instance_nonce`, `fresh_instance: true` and the
cleanup outcome only ([protocol §10](phase4-repeat-protocol.md#L646)).

## 11. How driver results map to `run_repeats.py` envelopes

The driver **produces no envelope fields**. It transports bytes and records transport facts.
The mapping is:

| Driver output | Envelope consumer | Field rule |
|---|---|---|
| host attestation JSON (hash + parsed values) | `postfix-timing-*.environment.platform` / `.python`; summary `environment.fresh_instance`, `.instance_nonce` | platform must equal gate `host`; python must equal the venv; nonce only for a37, id never present |
| staged wheel hashes | `environment.wheel_sha256.{memdio_rs,memdio}` in every round; summary `environment.wheel_sha256` | all rounds in a cell must agree (VC-8) |
| source commit + harness hash | `harness.script_sha256`, `harness.script_commit`, `harness.run_bench_md5` | commit is the reviewed `PHASE4_REV`; `run_bench_md5` is the pinned value |
| cell config (rounds, seed auto) | `rounds_total`, `seed`, `seed_source` | driver never overrides the harness |
| pulled round files | `postfix-timing-{host}-{workload}-r{NN}.json` | byte-identical to the host's file; hash verified after pull; read from `results/<workload>/` |
| pulled summary | `postfix-parity-{host}.json` + `postfix-parity-summary.md` | byte-identical; driver does not regenerate; one summary per `results/<workload>/` cell |
| driver receipt | **nothing** — not a v1 artifact | must avoid the forbidden keys of protocol §7.2 |

Aggregation and verification are deliberately outside the driver, on the pulled tree:
`compose_parity.py` merges the four explicit per-cell `postfix-parity-<host>.json` files
(`mac/short`, `mac/long`, `a37/short`, `a37/long`) into the cross-host view;
`verify_manifest.py` checks each cell's `postfix-MANIFEST.txt` and artifact hashes; and
`results_to_claims.py` emits release-note claims from the composed set (refusing when
`n < 5`, unstable speedup, proxy semantic samples, or a missing context triple). The
driver never re-derives aggregates, so the `postfix-parity-v1` schema and the reviewed
harness bytes remain authoritative.

Driver-side verification before handing off (mirrors VC-1…VC-8): every round's
`gate_run_ref` equals its gate hash; `host_platform` equals the gate `host`;
`order.codec` alternates by round parity and `order.semantic == ["python"]`;
`accuracy_tolerance == 0.25`, `use_rust_env == null`, `proxy_vars_unset == true`,
`backend.active == "rust"`; one wheel hash set and one interpreter per cell; `attempt <= 2`.
VC-9…VC-12 remain the reviewer's checks on the summary
([protocol §8](phase4-repeat-protocol.md#L598)).

### 11.1 Driver receipt (`driver-receipt.json`, not a benchmark artifact)

```json
{
  "schema": "phase4-driver-receipt-v1",
  "session_id": "p4-20261212-a",
  "source_commit": "<full sha>",
  "authorization_sha256": "<64-hex>",
  "hosts": {
    "mac": {
      "adapter": "ssh-key", "platform": "<attestation.platform>",
      "attestation_sha256": "<64-hex>", "fresh_instance": null, "instance_nonce": null,
      "stages": [{"name": "stage", "rc": 0, "utc": "..."}],
      "bundle_sha256": "<64-hex>", "bundle_bytes": 0,
      "pulled_sha256": "<64-hex>", "cleanup": {"ok": true, "utc": "..."}
    }
  },
  "cells": [{"host": "mac", "workload": "short", "harness_rc": 1,
             "round_files": ["postfix-timing-mac-short-r01.json"], "valid": true}],
  "outcome": "COMPLETE",
  "deviations": []
}
```

`outcome` values: `COMPLETE`, `INSUFFICIENT_N`, `ABORTED`, `GATE_CONTRACT_CHANGED`,
`CLEANUP_INCOMPLETE`. No `gate`, `verdict`, `pass`/`PASS` keys anywhere; a green driver
receipt is not a gate result and must never be cited as one.

## 12. Deviations and open questions (for review)

| # | Question / deviation | Proposed handling |
|---|---|---|
| D-1 | The protocol says not to batch by host, but one `run_repeats.py` invocation owns a whole 7-round cell | Order cells round-robin across hosts; document that round-level interleaving is not achievable in v1. Reviewer decides whether that satisfies the rule or requires a protocol amendment |
| D-2 | Harness exists but reconciliation is unfinished | `run_repeats.py` is in the tree; the harness tests are **43 passed / 14 failed** (observed 2026-12-12) pending reconciliation. The driver pins the reviewed harness hash and must not run an authorized session until the 14 tests are reconciled |
| D-3 | Agent37 role: functional/parity vs timing rounds | The harness has no `--rounds < 5` mode (it exits 5), so a functional pass still runs ≥5 rounds; it is cited as functional/parity evidence only and `decision_grade` stays `false` unless the user-authorized matched-condition rule holds |
| D-4 | Authorization format | A JSON record is proposed; the user's approval may be prose, in which case the operator copies it verbatim into `notes` and records the approval message hash — review needed |
| D-5 | Attestation can be forged by a human | Process control, not cryptography; residual risk stated as in [protocol §11](phase4-repeat-protocol.md#L662) |
| D-6 | Whether one session may cover both hosts | Yes (config `hosts`), but Agent37 requires its own G1 lifecycle approval; without it the session is Mac-only |
| D-7 | Pull location and commit policy | `results/phase4/<session-id>/`; committing results is a separate authorization, never implied by the run approval |

## 13. Acceptance checks for the driver itself (no host contact)

`plan --dry-run` must: print every command per stage with pinned paths; prove G1/G2/G3
checks would run; prove the harness hash and gate hashes match; run the harness's own
`run_repeats.py --selftest` and (on the staging host) `--dry-run` smoke test, which mint no
real measurement; prove no secrets are read in dry-run (no `ENV_TOKEN` access); and fail
closed on a mismatch. A fake-adapter test (`mac-fake`,
`a37-fake`) must exercise success, transport retry, hash mismatch, attestation mismatch,
harness rc 5, cleanup failure, and resume-after-interrupt, asserting the exit codes in §9.
The driver is reviewed and committed **before** any authorized session, so "reports
reproducible from committed scripts" holds without qualification
([protocol §10](phase4-repeat-protocol.md#L646)).

## 14. References

- [Phase 4 repeat protocol](phase4-repeat-protocol.md) — §5 statistics, §6 harness, §7 envelopes,
  §8 VC checks, §10 lifecycle/cleanup.
- [Mac repeat-run runbook](phase4-runbook-mac.md) — staging, attestation, detached launch,
  pull, cleanup commands.
- [Agent37 repeat-run runbook](phase4-runbook-agent37.md) — approval gate, `a37.py` lifecycle,
  on-host attestation, pull, delete verification.
- [Bench/parity program](phase4-bench-parity.md) — scope, host roles, decision-grade rules.
- [Open items register](open-items-register.md) — T9 (`run_repeats.py` implemented; 14 tests pending reconciliation).
- [Phase 3 Linux targets](phase3-linux-targets.md) — wheel artifact provenance used by a37
  sessions; [frozen provenance](../docs/releases/phase0/provenance.md) — gate host strings
  and hashes.
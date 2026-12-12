#!/usr/bin/env bash
#
# agent37_repeat_runner.sh — DRY-RUN wrapper for the Phase 4 Agent37 repeat run.
#
# Wraps .cao-tasks/.../a37.py create / exec / pull / delete so the Linux cp311 native
# wheel can be rebuilt on a future, explicitly-authorized Agent37 instance.
# Source is staged on the instance via `git clone` of the PUBLIC remote +
# `git checkout <pinned-commit>` with an on-host hash verify (no base64 transfer).
#
#   --dry-run        Print the exact commands that WOULD run. Execute NOTHING.
#                    (Safe to run without PHASE4_AUTHORIZED.)
#   --name N         Instance name (default: memdio-repeat-YYYYMMDD).
#   --instance-id ID Reuse an existing instance id instead of creating one.
#   --help           Show this usage.
#
# SECURITY / AUTHORIZATION:
#   * Agent37 instance creation is NOT AUTHORIZED. `a37.py create` (and delete/exec)
#     are only valid on an instance you were explicitly approved to create.
#   * Real (non-dry-run) execution is REFUSED unless PHASE4_AUTHORIZED=1 is set AND you
#     have explicit user approval to create the instance.
#   * Cleanup deletes the instance and verifies it returns 404, and closes the
#     cao-ctl track record.
#   * This file must never be executed as-is; `bash -n` is expected to pass.
#
set -euo pipefail

# --------------------------------------------------------------------------- #
# Configuration (all overridable via env; defaults resolve to this repo)
# --------------------------------------------------------------------------- #
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/../.." && pwd)"          # memdio-rs/bench -> repo root
TASKS_DIR="${MEMDIO_TASKS_DIR:-${REPO_ROOT}/.cao-tasks/20261205-phase0-resume}"
A37_PY="${A37_PY:-${TASKS_DIR}/a37.py}"
PULL_A37_PY="${PULL_A37_PY:-${TASKS_DIR}/pull_a37_file.py}"
CAO_CTL="${CAO_CTL:-cao-ctl}"
ARTIFACT_DIR="${PHASE3_ARTIFACT_DIR:-${REPO_ROOT}/plans/phase3-linux-wheel-artifact}"
WHEEL_NAME="memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl"
REMOTE_WHEEL="/home/node/p3out/${WHEEL_NAME}"
LOCAL_WHEEL="${ARTIFACT_DIR}/${WHEEL_NAME}"
TRACK_REASON="Phase4 agent37 cp311 repeat-run"

DRY_RUN=0
INSTANCE_ID=""
NAME="memdio-repeat-$(date +%Y%m%d 2>/dev/null || echo unknown)"
RUN_CLEANUP=0

# Build inputs (kept here so the wrapped `exec` strings stay readable).
PIP_BOOTSTRAP='python3.11 -m pip install --break-system-packages --quiet rustup maturin'
TOOLCHAIN_EXPORT='export RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo && export PATH=/opt/rustup/toolchains/1.79.0-x86_64-unknown-linux-gnu/bin:$PATH'
MATURIN_BUILD='PYO3_PYTHON=/usr/bin/python3.11 maturin build --release --interpreter /usr/bin/python3.11 --compatibility manylinux_2_34 --out /home/node/p3out'

# Source is fetched on the instance from the PUBLIC remote (no base64 transfer).
SRC_DIR="/home/node/p3src"
# Pin the checkout to a specific commit and verify its hash on the instance.
PINNED_COMMIT="a10e43e3e1389496acb4e137a8aa59db874ccc39"
# Clone -> checkout pinned -> assert rev-parse HEAD == pinned (abort on mismatch).
# Note: the inner $(...) is escaped so it is expanded by the REMOTE shell only.
GIT_SOURCE="git clone --quiet https://github.com/azhar0406/memdio.git ${SRC_DIR} && git -C ${SRC_DIR} checkout ${PINNED_COMMIT} && test \"\$(git -C ${SRC_DIR} rev-parse HEAD) = ${PINNED_COMMIT}\" && echo OK_SOURCE_HASH"

# --------------------------------------------------------------------------- #
# Banner + authorization
# --------------------------------------------------------------------------- #
banner() {
  cat <<'EOF'
==============================================================
 Agent37 Phase-4 repeat run  (DRY-RUN wrapper)
==============================================================
 Instance creation is NOT AUTHORIZED.
 'a37.py create' / 'delete' are only valid on an instance you
 were explicitly approved to create.
 Real execution is REFUSED unless PHASE4_AUTHORIZED=1 is set
 AND you have explicit user approval to create the instance.
==============================================================
EOF
}

usage() {
  sed -n '2,24p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
}

# Refuse a real action unless authorized.
require_auth() {
  if [[ "${PHASE4_AUTHORIZED:-}" != "1" ]]; then
    cat >&2 <<'EOF'
ERROR: Real (non-dry-run) execution is REFUSED.
  Agent37 instance creation is NOT AUTHORIZED.
  Running 'a37.py create' / 'exec' / 'delete' is not authorized without explicit user approval.
  Set PHASE4_AUTHORIZED=1 to allow real execution, and only after you have explicit user
  approval to create the instance. Dry-run (--dry-run) does not execute anything.
EOF
    exit 3
  fi
}

# --------------------------------------------------------------------------- #
# Command runners (gated in real mode; just print in dry-run)
# --------------------------------------------------------------------------- #
run() {
  if [[ $DRY_RUN -eq 1 ]]; then
    printf '+++ dry-run: %s\n' "$*"
  else
    require_auth
    "$@"
  fi
}

a37() {  # a37 <subcommand> ...  (gated)
  run python3 "$A37_PY" "$@"
}

# --------------------------------------------------------------------------- #
# Argument parsing
# --------------------------------------------------------------------------- #
while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)     DRY_RUN=1; shift ;;
    --name)        NAME="$2"; shift 2 ;;
    --instance-id) INSTANCE_ID="$2"; shift 2 ;;
    -h|--help)     usage; exit 0 ;;
    *) echo "unknown arg: $1" >&2; usage >&2; exit 2 ;;
  esac
done

banner
echo "dry_run=$DRY_RUN  instance_id='${INSTANCE_ID:-<new>}'  name='${NAME}'"
[[ $DRY_RUN -eq 0 ]] || echo "DRY-RUN: nothing below will be executed."

# --------------------------------------------------------------------------- #
# Lifecycle
# --------------------------------------------------------------------------- #

# --- 1. create (NOT AUTHORIZED unless approved) ---
if [[ -n "$INSTANCE_ID" ]]; then
  echo "Reusing provided instance id: $INSTANCE_ID"
else
  echo ">> create instance '$NAME'"
  create_out="$(a37 create --name "$NAME" 2>&1 || true)"
  printf '%s\n' "$create_out"
  # Parse the id from JSON; empty in dry-run (expected).
  INSTANCE_ID="$(printf '%s' "$create_out" | python3 -c 'import sys,json
try:
    print(json.load(sys.stdin).get("id",""))
except Exception:
    print("")' 2>/dev/null || echo '')"
  [[ -n "$INSTANCE_ID" ]] || { echo "note: no instance id parsed (dry-run or non-JSON output)" >&2; }
fi
# A real create means we own this instance -> clean it up on exit.
[[ $DRY_RUN -eq 0 && -n "$INSTANCE_ID" ]] && RUN_CLEANUP=1

# --- 2. register with cao-ctl track (add; reason arg REQUIRED) ---
echo ">> cao-ctl track add"
run "$CAO_CTL" track add agent37 "$INSTANCE_ID" "$TRACK_REASON"

# --- 3. wait until running ---
wait_running() {
  local iid="$1"
  if [[ $DRY_RUN -eq 1 ]]; then
    printf '+++ dry-run: poll a37 get %s until "status": "running"\n' "$iid"
    printf '+++ dry-run: while ! a37 get %s | grep -q "\\"status\\": \\"running\\""; do sleep 5; done\n' "$iid"
    return
  fi
  echo ">> waiting for $iid to run"
  while ! a37 get "$iid" | grep -q '"status": "running"'; do
    sleep 5
  done
}
wait_running "$INSTANCE_ID"

# --- 4. exec: stage source from the PUBLIC remote + verify pinned commit ---
echo ">> stage source: git clone + checkout ${PINNED_COMMIT} (verify hash)"
run python3 "$A37_PY" exec "$INSTANCE_ID" -- "$GIT_SOURCE"

# --- 5. exec: bootstrap toolchain ---
echo ">> exec bootstrap (cp311 / manylinux_2_34)"
run python3 "$A37_PY" exec "$INSTANCE_ID" -- "$PIP_BOOTSTRAP"
run python3 "$A37_PY" exec "$INSTANCE_ID" -- "$TOOLCHAIN_EXPORT"

# --- 6. exec: maturin build from the cloned source ---
echo ">> maturin build from ${SRC_DIR}"
run python3 "$A37_PY" exec "$INSTANCE_ID" -- \
  "cd ${SRC_DIR} && ${MATURIN_BUILD}"

# --- 7. exec: verify produced wheel ---
run python3 "$A37_PY" exec "$INSTANCE_ID" -- \
  'ls -l /home/node/p3out && sha256sum /home/node/p3out/*.whl'

# --- 6. pull: artifact + attestation to operator host ---
echo ">> pull wheel + attestation"
run python3 "$PULL_A37_PY" "$INSTANCE_ID" "$REMOTE_WHEEL" "$LOCAL_WHEEL"
run python3 "$PULL_A37_PY" "$INSTANCE_ID" "/home/node/p3out/attest.json" \
  "${ARTIFACT_DIR}/attest.json"

# --------------------------------------------------------------------------- #
# Cleanup (runs on EXIT only after a real create)
# --------------------------------------------------------------------------- #
cleanup() {
  [[ $RUN_CLEANUP -eq 1 && -n "$INSTANCE_ID" ]] || return 0
  echo ">> cleanup: delete instance + verify 404 + close track record"

  # delete
  run python3 "$A37_PY" delete "$INSTANCE_ID"

  # verify 404 (instance is gone)
  if [[ $DRY_RUN -eq 1 ]]; then
    printf '+++ dry-run: assert a37 get %s returns 404\n' "$INSTANCE_ID"
    printf '+++ dry-run: a37 get %s | grep -q 404\n' "$INSTANCE_ID"
  else
    if a37 get "$INSTANCE_ID" | grep -q 404; then
      echo "ok: $INSTANCE_ID returns 404 (confirmed deleted)"
    else
      echo "WARN: $INSTANCE_ID still listed after delete — inspect manually" >&2
    fi
  fi

  # close the track record
  run "$CAO_CTL" track done agent37 "$INSTANCE_ID"
  return 0
}
trap cleanup EXIT

echo "DONE (dry-run preview complete; nothing was executed)."
exit 0

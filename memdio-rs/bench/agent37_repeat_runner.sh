#!/usr/bin/env bash
# agent37_repeat_runner.sh — Phase 4 repeat session driver for the Agent37 Linux host.
# Mirrors mac_repeat_runner.sh (the reference implementation). STAGING MODEL: the repository
# is PUBLIC, so the instance clones it directly from GitHub at a pinned commit. The pin is
# verified before checkout (cat-file), after checkout (HEAD), and again immediately before
# each harness launch. NO wheel is built here: the frozen cp311 manylinux_2_34 wheel is
# pushed from .cao-tasks/20261205-phase0-resume/postfix-linux-wheel-artifact/ and its sha256
# is verified against the host-side copy. The pure py3-none-any wheel is staged alongside it
# because run_repeats.py requires exactly one native + one pure wheel under $WORK/wheels.
# WHAT IT DOES (in real mode)
#   1. resolves and hashes the pinned commit locally (harness present + run_bench.py md5 pin);
#   2. `a37.py create` and IMMEDIATELY `cao-ctl track add agent37 <id> "Phase4 repeat run"`;
#   3. polls `a37.py get` until status running;
#   4. `git clone <public repo>` on the instance, cat-file pin check, detached checkout,
#      HEAD == pin check, harness md5 + gate JSON sha256 checks on the host;
#   5. python3.11 venv in /tmp; pip install numpy scipy soundfile reedsolo fastembed
#      sqliteai-vector; push both frozen wheels, verify sha256 on host, then install the
#      native cp311 wheel by extracting it into $WORK/ext and activating it via
#      PYTHONPATH=$WORK:$WORK/ext (protocol §4.4; same activation model as the Mac);
#   6. writes the on-host attestation .bench-host-ok.json (platform/python pins for a37);
#   7. launches run_repeats.py --host a37 detached per cell into its OWN results/<workload>/
#      directory (protocol §7.0 Decision A: the short aggregate is never overwritten by long),
#      with rc + log capture, and polls until each cell finishes;
#   8. bundles results/<workload>/ + attestation, pulls via pull_a37_file.py, hashes both
#      sides, extracts, and verifies each selected cell's aggregate is present;
#   9. deletes the instance, verifies GET -> 404, `cao-ctl track done`, removes all /tmp
#      scratch (host and local). Cleanup runs from the EXIT trap even on failure.
# SAFETY
#   * `--dry-run` prints every command and the full remote scripts, then exits 0.
#     Nothing is executed, no API is contacted, no instance is created, nothing is written.
#   * Without `--dry-run`, the script FAILS CLOSED unless PHASE4_AUTHORIZED=1 is exported.
#     That variable is the operator's assertion that the user explicitly authorized this
#     benchmark session AND the Agent37 lifecycle (create + delete). It is not a credential.
#   * Fails closed on: missing authorization, missing wheel, pin drift, missing attestation,
#     missing artefacts, a delete that does not verify 404, or leftover /tmp scratch.
#   * The API key is read by a37.py from the localhost env-server at run time only
#     (ENV_TOKEN); it is never printed, stored or passed on a command line.
#   * The instance id is never written into pulled artefacts; only the harness's
#     instance_nonce appears there (protocol §4.4).
# USAGE
#   ./agent37_repeat_runner.sh --dry-run --rev <commit> [--rounds 7] [--workload both]
#   PHASE4_AUTHORIZED=1 ./agent37_repeat_runner.sh --rev <commit> --rounds 7
# FLAGS
#   --dry-run            print commands only; without it the script runs REAL mode (gated)
#   --rev <commit>       source revision (or PHASE4_REV); resolved to a full SHA
#   --rounds N           rounds per cell (integer >= 5, protocol floor; default 7)
#   --workload W         short | long | both (default both)
#   --name N             instance name (default memdio-repeat-YYYYMMDD)
#   --instance-id ID     reuse an existing instance instead of creating one
#   --keep               skip instance deletion (scratch is still removed; NOT recommended:
#                        an idle instance keeps billing; the track record stays open)
#   --pull-dir D         local artefact dir (default ./phase4-a37-artifacts)
#   --repo-url URL       clone URL (default https://github.com/azhar0406/memdio.git)
#   -h, --help           show this usage
# ENVIRONMENT
#   PHASE4_AUTHORIZED=1  required in real mode; absence/mismatch => exit 1
#   PHASE4_REV           default for --rev
#   PHASE4_REPO_URL      clone URL override
#   PHASE4_PULL_DIR      local artefact dir override
#   PHASE4_TIMEOUT       seconds to wait per cell (default 7200)
#   PHASE4_HELPER_DIR    helper-script dir (a37.py, pull_a37_file.py)
#   PHASE4_WHEEL_DIR     dir holding the frozen cp311 wheel (default postfix-linux-wheel-artifact)
#   PHASE4_PURE_WHEEL    path to the frozen py3-none-any wheel
#   ENV_TOKEN            needed by a37.py / pull_a37_file.py in real mode (never echoed)
# Exit codes: 0 ok (or dry-run); 1 usage/precondition/cleanup failure; 2 integrity failure;
#             the harness's own 3/4/5 are reported and returned as-is after pull + cleanup.
set -euo pipefail
readonly REPO_URL_DEFAULT="https://github.com/azhar0406/memdio.git"
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
DRY_RUN=0
REV="${PHASE4_REV:-}"
ROUNDS=7
WORKLOAD="both"
NAME="memdio-repeat-$(date +%Y%m%d)"
INSTANCE_ID=""
KEEP=0
REPO_URL="${PHASE4_REPO_URL:-$REPO_URL_DEFAULT}"
HELPER_DIR="${PHASE4_HELPER_DIR:-${REPO_ROOT}/.cao-tasks/20261205-phase0-resume}"
PULL_DIR="${PHASE4_PULL_DIR:-${PWD}/phase4-a37-artifacts}"
TIMEOUT_S="${PHASE4_TIMEOUT:-7200}"
WHEEL_DIR="${PHASE4_WHEEL_DIR:-${HELPER_DIR}/postfix-linux-wheel-artifact}"
PURE_WHEEL="${PHASE4_PURE_WHEEL:-${HELPER_DIR}/postfix-pure-wheel-artifact/memdio-0.2.0-py3-none-any.whl}"
A37_PY="${HELPER_DIR}/a37.py"
PULL_A37_PY="${HELPER_DIR}/pull_a37_file.py"
CAO_CTL="${CAO_CTL:-cao-ctl}"
TRACK_REASON="Phase4 repeat run"
WHEEL_NAME="memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl"
WHEEL_SHA256="1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2"
PURE_WHEEL_SHA256="48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5"
HARNESS_MD5="bd648092b2ddb460c0c6d392df47c6e6"
A37_PLATFORM="Linux-4.19.0-gvisor-x86_64-with-glibc2.36"
A37_PYTHON="3.11.2"
# Remote layout (all under /tmp, all removed at the end).
R_INBOX="/tmp/p4r-inbox"
R_WORK="/tmp/p4r-work"
R_VENV="/tmp/p4r-venv"
R_LOGS="/tmp/p4r-logs"
R_BUNDLE="/tmp/p4r-bundle.tar.gz"
# Local layout (created only in real mode, after the authorization gate).
L_TMP="${TMPDIR:-/tmp}/p4r-a37-local.$$"
L_BUNDLE="${L_TMP}/p4r-bundle.tar.gz"
CREATED=0   # becomes 1 after a real create; gates deletion in the trap
STAGED=0    # becomes 1 after the first remote write; gates remote scratch cleanup
PIN=""          # full commit SHA, resolved locally in real mode
SRC_LABEL=""    # human-readable rev label for logs
log()  { printf '[agent37_repeat_runner] %s\n' "$*" >&2; }
die()  { printf '[agent37_repeat_runner] ERROR: %s\n' "$*" >&2; exit 1; }
usage() { sed -n '2,66p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0; }
# Print (dry-run) or execute a local command.
run() {
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ '; printf '%q ' "$@"; printf '\n'
        return 0
    fi
    "$@"
}
# Run one shell command on the instance through a37.py exec. In real mode the HTTP status
# must be 200 and the command's own exit_code (when reported) must be 0; the response body
# is parsed with python3 so no secret-bearing field is ever echoed wholesale. With $2 = raw
# the remote stdout is returned verbatim (for polling / hashing); otherwise it is streamed.
aexec() {
    local cmd="$1" mode="${2:-stream}" out
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ python3 %q exec %q -- %q\n' "$A37_PY" "${INSTANCE_ID:-<instance-id>}" "$cmd"
        [ "$mode" = raw ] && printf 'DRYRUN\n'
        return 0
    fi
    out="$(python3 "$A37_PY" exec "$INSTANCE_ID" -- "$cmd")" || die "a37 exec failed: $cmd"
    printf '%s\n' "$out" | AEXEC_MODE="$mode" python3 -c '
import json, os, sys
lines = sys.stdin.read().split("\n", 1)
if lines[0].strip() != "200":
    sys.exit("FAIL: exec HTTP status " + lines[0].strip())
try:
    d = json.loads(lines[1]) if len(lines) > 1 else {}
except json.JSONDecodeError:
    d = {}
sys.stdout.write(d.get("stdout") or d.get("output") or "")
if os.environ.get("AEXEC_MODE") != "raw":
    ec = d.get("exit_code", d.get("exitCode", 0))
    if ec not in (0, None):
        sys.exit("FAIL: remote exit_code=%s" % ec)
' || die "remote command failed: $cmd"
}
# Push a local file to the instance via base64 chunks through exec (the E4/E5-recorded
# method; a37.py has no scp). 48000-char chunks stay under the exec command-size cap.
apush() {
    local src="$1" dst="$2" b64 i
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ # push %q -> %q via base64 48000-char exec chunks:\n' "$src" "$dst"
        printf '+ python3 %q exec %q -- %q\n' "$A37_PY" "${INSTANCE_ID:-<instance-id>}" "rm -f $dst.b64"
        printf '+ # for each 48000-char chunk: printf %%s <chunk> >> %s.b64\n' "$dst"
        printf '+ python3 %q exec %q -- %q\n' "$A37_PY" "${INSTANCE_ID:-<instance-id>}" "base64 -d $dst.b64 > $dst && rm -f $dst.b64"
        return 0
    fi
    [ -f "$src" ] || die "push source missing: $src"
    b64="$(base64 < "$src" | tr -d '\n')"
    aexec "rm -f '$dst.b64'"
    for ((i = 0; i < ${#b64}; i += 48000)); do
        aexec "printf '%s' '${b64:i:48000}' >> '$dst.b64'"
    done
    aexec "base64 -d '$dst.b64' > '$dst' && rm -f '$dst.b64'"
}
# Pull a remote file with the existing helper (writes raw bytes to stdout).
apull() {
    local remote="$1" local_path="$2"
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ python3 %q %q %q > %q\n' "$PULL_A37_PY" "${INSTANCE_ID:-<instance-id>}" "$remote" "$local_path"
        return 0
    fi
    [ -f "$PULL_A37_PY" ] || die "pull helper not found: $PULL_A37_PY"
    python3 "$PULL_A37_PY" "$INSTANCE_ID" "$remote" > "$local_path" \
        || die "pull failed: $remote"
}
cleanup() {
    local rc=$?
    if [ "$DRY_RUN" -eq 0 ] && [ "$STAGED" -eq 1 ]; then
        # Remote scratch: remove every /tmp path, then VERIFY absence (fail closed on leftovers).
        local scratch_out
        scratch_out="$(aexec "rm -rf '$R_INBOX' '$R_WORK' '$R_VENV' '$R_LOGS' '$R_BUNDLE'; for d in '$R_INBOX' '$R_WORK' '$R_VENV' '$R_LOGS' '$R_BUNDLE'; do [ -e \"\$d\" ] && echo \"CLEANUP_FAIL: \$d\" || echo \"removed: \$d\"; done; pgrep -fl 'run_bench|run_repeats' || echo 'ok: no repeat process'" raw)" || true
        printf '%s\n' "$scratch_out" >&2
        if printf '%s' "$scratch_out" | grep -q 'CLEANUP_FAIL'; then
            echo "[agent37_repeat_runner] CLEANUP_FAIL: /tmp scratch left on the instance" >&2
            rc=1
        fi
    fi
    if [ "$DRY_RUN" -eq 0 ] && [ -n "$INSTANCE_ID" ] && [ "$KEEP" -eq 0 ] && [ "$CREATED" -eq 1 ]; then
        log "cleanup: deleting instance $INSTANCE_ID"
        python3 "$A37_PY" delete "$INSTANCE_ID" >&2 || true
        # Fail closed: the delete must verify (GET -> 404).
        if python3 "$A37_PY" get "$INSTANCE_ID" 2>/dev/null | head -1 | grep -q '^404'; then
            log "ok: $INSTANCE_ID returns 404 (confirmed deleted)"
            "$CAO_CTL" track done agent37 "$INSTANCE_ID" >&2 || true
        else
            echo "[agent37_repeat_runner] CLEANUP_FAIL: $INSTANCE_ID still reachable after delete — inspect manually" >&2
            rc=1
        fi
    elif [ "$DRY_RUN" -eq 0 ] && [ -n "$INSTANCE_ID" ] && [ "$KEEP" -eq 1 ]; then
        log "--keep: instance $INSTANCE_ID left running (billing continues; track record stays open)"
    elif [ "$DRY_RUN" -eq 0 ] && [ -n "$INSTANCE_ID" ] && [ "$CREATED" -eq 0 ]; then
        log "reused instance $INSTANCE_ID left in place (not created by this run; track record stays open)"
    fi
    rm -rf "$L_TMP"
    exit "$rc"
}
trap cleanup EXIT INT TERM
while [ $# -gt 0 ]; do
    case "$1" in
        --dry-run)        DRY_RUN=1; shift ;;
        --rev)            [ $# -ge 2 ] || die "--rev needs a value"; REV="$2"; shift 2 ;;
        --rounds)         [ $# -ge 2 ] || die "--rounds needs a value"; ROUNDS="$2"; shift 2 ;;
        --workload)       [ $# -ge 2 ] || die "--workload needs a value"; WORKLOAD="$2"; shift 2 ;;
        --name)           [ $# -ge 2 ] || die "--name needs a value"; NAME="$2"; shift 2 ;;
        --instance-id)    [ $# -ge 2 ] || die "--instance-id needs a value"; INSTANCE_ID="$2"; shift 2 ;;
        --keep)           KEEP=1; shift ;;
        --pull-dir)       [ $# -ge 2 ] || die "--pull-dir needs a value"; PULL_DIR="$2"; shift 2 ;;
        --repo-url)       [ $# -ge 2 ] || die "--repo-url needs a value"; REPO_URL="$2"; shift 2 ;;
        -h|--help)        usage ;;
        *)                die "unknown argument: $1 (use --help)" ;;
    esac
done
case "$WORKLOAD" in both|short|long) ;; *) die "--workload must be both|short|long" ;; esac
case "$ROUNDS" in ''|*[!0-9]*) die "--rounds must be an integer" ;; esac
[ "$ROUNDS" -ge 5 ] || die "--rounds must be >= 5 (protocol floor)"
# --- Authorization gate (fail closed) ---------------------------------------
if [ "$DRY_RUN" -eq 0 ] && [ "${PHASE4_AUTHORIZED:-}" != "1" ]; then
    die "refusing to run: PHASE4_AUTHORIZED is not 1. A benchmark session requires explicit user
authorization (host, commit, cells, rounds) INCLUDING the Agent37 lifecycle (create + delete).
Re-run with --dry-run to inspect the commands, or export PHASE4_AUTHORIZED=1 only after that
authorization is recorded."
fi
[ -n "$REV" ] || die "no source revision: pass --rev <commit> or set PHASE4_REV"
if [ "$DRY_RUN" -eq 1 ]; then
    log "DRY RUN — printing commands only; nothing will be executed, no instance created"
fi
# --- Step 1: resolve and verify the pinned commit locally --------------------
if [ "$DRY_RUN" -eq 0 ]; then
    mkdir -p "$L_TMP"
    git -C "$REPO_ROOT" rev-parse --verify "${REV}^{commit}" >/dev/null 2>&1 \
        || die "unknown revision: $REV"
    PIN="$(git -C "$REPO_ROOT" rev-parse "${REV}^{commit}")"
    SRC_LABEL="$(git -C "$REPO_ROOT" log -1 --format='%h %s' "$PIN")"
    git -C "$REPO_ROOT" cat-file -e "${PIN}:memdio-rs/bench/run_repeats.py" 2>/dev/null \
        || die "$PIN has no memdio-rs/bench/run_repeats.py (Phase 4 harness not implemented/reviewed)"
    LOCAL_MD5="$(git -C "$REPO_ROOT" show "${PIN}:memdio-rs/bench/run_bench.py" | md5 -q)"
    [ "$LOCAL_MD5" = "$HARNESS_MD5" ] \
        || die "run_bench.py md5 $LOCAL_MD5 != frozen $HARNESS_MD5"
    log "pinned commit $PIN ($SRC_LABEL); run_bench.py md5 ok"
else
    PIN="<full-pinned-commit-sha>"
    SRC_LABEL="<resolved rev>"
    printf '+ git -C %q rev-parse --verify %q\n' "$REPO_ROOT" "${REV}^{commit}"
    printf '+ git -C %q cat-file -e %q   # run_repeats.py must exist at the pin\n' "$REPO_ROOT" "${REV}:memdio-rs/bench/run_repeats.py"
    printf '+ git -C %q show %q | md5 -q   # must equal %s\n' "$REPO_ROOT" "${REV}:memdio-rs/bench/run_bench.py" "$HARNESS_MD5"
fi
# --- Step 2: frozen wheels must exist locally (fail closed on missing wheel) --
LOCAL_WHEEL="${WHEEL_DIR}/${WHEEL_NAME}"
if [ "$DRY_RUN" -eq 0 ]; then
    [ -f "$A37_PY" ] || die "a37.py not found: $A37_PY"
    [ -f "$PULL_A37_PY" ] || die "pull_a37_file.py not found: $PULL_A37_PY"
    [ -f "$LOCAL_WHEEL" ] || die "frozen cp311 wheel missing: $LOCAL_WHEEL"
    [ -f "$PURE_WHEEL" ] || die "frozen pure wheel missing: $PURE_WHEEL"
    W_SHA="$(shasum -a 256 "$LOCAL_WHEEL" | awk '{print $1}')"
    [ "$W_SHA" = "$WHEEL_SHA256" ] || die "local wheel sha256 $W_SHA != frozen $WHEEL_SHA256"
    P_SHA="$(shasum -a 256 "$PURE_WHEEL" | awk '{print $1}')"
    [ "$P_SHA" = "$PURE_WHEEL_SHA256" ] || die "pure wheel sha256 $P_SHA != frozen $PURE_WHEEL_SHA256"
    log "frozen wheels verified locally (native sha256=$W_SHA)"
else
    printf '+ shasum -a 256 %q   # must equal %s\n' "$LOCAL_WHEEL" "$WHEEL_SHA256"
    printf '+ shasum -a 256 %q   # must equal %s\n' "$PURE_WHEEL" "$PURE_WHEEL_SHA256"
fi
# --- Step 3: create (or reuse) the instance; track it immediately ------------
if [ -n "$INSTANCE_ID" ]; then
    log "reusing provided instance id: $INSTANCE_ID"
    run "$CAO_CTL" track add agent37 "$INSTANCE_ID" "$TRACK_REASON"
else
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ python3 %q create --name %q\n' "$A37_PY" "$NAME"
        printf '+ # parse id from the create JSON, then IMMEDIATELY:\n'
        printf '+ %q track add agent37 <instance-id> %q\n' "$CAO_CTL" "$TRACK_REASON"
        INSTANCE_ID="<instance-id>"
    else
        CREATE_OUT="$(python3 "$A37_PY" create --name "$NAME")" || die "a37 create failed"
        printf '%s\n' "$CREATE_OUT" | head -1 >&2
        INSTANCE_ID="$(printf '%s\n' "$CREATE_OUT" | python3 -c '
import json, sys
lines = sys.stdin.read().split("\n", 1)
if lines[0].strip() not in ("200", "201"):
    sys.exit("FAIL: create HTTP status " + lines[0].strip())
d = json.loads(lines[1])
print(d.get("id") or d.get("instance", {}).get("id") or "")
')" || die "could not parse instance id from create output"
        [ -n "$INSTANCE_ID" ] || die "create returned no instance id"
        CREATED=1
        log "created instance $INSTANCE_ID (name=$NAME)"
        "$CAO_CTL" track add agent37 "$INSTANCE_ID" "$TRACK_REASON" \
            || die "track add failed for $INSTANCE_ID (instance exists; clean up manually)"
    fi
fi
# --- Step 4: wait until running ----------------------------------------------
if [ "$DRY_RUN" -eq 1 ]; then
    printf '+ # poll: python3 %q get %q until the JSON reports "status": "running" (sleep 5)\n' "$A37_PY" "$INSTANCE_ID"
else
    waited=0
    while ! python3 "$A37_PY" get "$INSTANCE_ID" | grep -q '"status": *"running"'; do
        [ "$waited" -lt 600 ] || die "instance $INSTANCE_ID not running after 600s"
        sleep 5
        waited=$((waited + 5))
    done
    log "instance $INSTANCE_ID is running"
fi
# --- Step 5: clone on the instance and check out the pinned commit -----------
aexec "mkdir -p '$R_INBOX' '$R_LOGS'"
STAGED=1
aexec "set -eu
rm -rf '$R_WORK' '$R_VENV'
git clone --quiet '$REPO_URL' '$R_WORK'
cd '$R_WORK'
# Verify BEFORE checkout: the pinned commit must exist in the clone.
git cat-file -e '${PIN}^{commit}' || { echo 'FAIL: pin not in clone'; exit 2; }
git checkout --quiet --detach '$PIN'
# Verify AFTER checkout: HEAD must be exactly the pin.
TEST_HEAD=\$(git rev-parse HEAD)
[ \"\$TEST_HEAD\" = '$PIN' ] || { echo \"FAIL: HEAD \$TEST_HEAD != pin\"; exit 2; }
[ -f memdio-rs/bench/run_repeats.py ] || { echo 'FAIL: run_repeats.py missing'; exit 2; }
[ \"\$(md5sum memdio-rs/bench/run_bench.py | awk '{print \$1}')\" = '$HARNESS_MD5' ] \
  || { echo 'FAIL: run_bench.py md5 drift in clone'; exit 2; }
sha256sum docs/releases/phase0/postfix-gate-a37-short.json docs/releases/phase0/postfix-gate-a37-long.json
echo 'ok: checked out $PIN'"
# --- Step 6: venv + deps + frozen wheels (sha256 verified against host copy) --
apush "$LOCAL_WHEEL" "$R_INBOX/$WHEEL_NAME"
apush "$PURE_WHEEL" "$R_INBOX/$(basename "$PURE_WHEEL")"
aexec "set -eu
# Throwaway venv: never install into any pre-existing environment.
python3.11 -m venv '$R_VENV'
PY='$R_VENV/bin/python'
\"\$PY\" -V
\"\$PY\" -m pip install --quiet --upgrade pip
\"\$PY\" -m pip install --quiet numpy scipy soundfile reedsolo fastembed sqliteai-vector
\"\$PY\" -c 'import numpy, scipy, soundfile, reedsolo, fastembed, sqlite_vector; print(\"deps ok\")'
mkdir -p '$R_WORK/ext' '$R_WORK/wheels'
cp '$R_INBOX'/*.whl '$R_WORK/wheels/'
# Verify the pushed wheels against the frozen sha256 pins ON the host.
echo '$WHEEL_SHA256  $R_WORK/wheels/$WHEEL_NAME' | sha256sum -c -
echo '$PURE_WHEEL_SHA256  $R_WORK/wheels/$(basename "$PURE_WHEEL")' | sha256sum -c -
NATIVE=\$(ls '$R_WORK'/wheels/memdio_rs-*-manylinux_2_34_x86_64.whl 2>/dev/null | sed -n '1p')
[ -n \"\$NATIVE\" ] || { echo 'FAIL: no cp311 manylinux_2_34 wheel'; exit 2; }
\"\$PY\" -m zipfile -e \"\$NATIVE\" '$R_WORK/ext'
ls '$R_WORK'/ext/memdio_rs_native/*.so >/dev/null || { echo 'FAIL: native .so missing'; exit 2; }
echo 'ok: wheels staged and verified'"
# --- Step 7: attestation produced ON the instance -----------------------------
aexec "set -eu
PY='$R_VENV/bin/python'
\"\$PY\" - '$R_WORK/.bench-host-ok.json' <<'PY'
import json, platform, secrets, sys
from datetime import datetime, timezone
att = {\"platform\": platform.platform(), \"python\": platform.python_version(),
       \"nonce\": secrets.token_hex(16),
       \"created_utc\": datetime.now(timezone.utc).strftime(\"%Y-%m-%dT%H:%M:%SZ\"),
       \"workdir_kind\": \"remote-\$WORK\"}
open(sys.argv[1], \"w\").write(json.dumps(att, sort_keys=True) + \"\n\")
print(json.dumps(att, sort_keys=True))
PY
[ -f '$R_WORK/.bench-host-ok.json' ] || { echo 'FAIL: attestation missing'; exit 2; }
# The harness pins these exactly; fail here rather than burn a round on a mismatch.
grep -q '$A37_PLATFORM' '$R_WORK/.bench-host-ok.json' || { echo 'FAIL: platform pin mismatch'; exit 2; }
grep -q '\"python\": \"$A37_PYTHON\"' '$R_WORK/.bench-host-ok.json' || { echo 'FAIL: python pin mismatch'; exit 2; }
sha256sum '$R_WORK/.bench-host-ok.json'
echo 'ok: attestation written'"
# --- Step 8: run repeats (detached, rc + log capture, polling) ----------------
run_cell() {
    local wl="$1"
    aexec "set -eu
cd '$R_WORK'
# Re-verify the pin immediately before launching: a run must never start on a moved HEAD.
[ \"\$(git rev-parse HEAD)\" = '$PIN' ] || { echo 'FAIL: HEAD moved before run'; exit 2; }
unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy NO_PROXY no_proxy
unset MEMDIO_USE_RUST
export PYTHONPATH='$R_WORK:$R_WORK/ext'
export MEMDIO_ACCURACY_TOLERANCE=0.25
export PYTHONUNBUFFERED=1
nohup bash -c '
  cd $R_WORK
  $R_VENV/bin/python memdio-rs/bench/run_repeats.py \\
    --host a37 --workload $wl --rounds $ROUNDS --seed auto \\
    --gate-dir docs/releases/phase0 \\
    --workdir \"\$PWD\" \\
    --attestation \"\$PWD/.bench-host-ok.json\" \\
    --out \"\$PWD/results\"
  echo \$? > $R_LOGS/repeats-a37-$wl.rc
' > '$R_LOGS/repeats-a37-$wl.log' 2>&1 &
echo \$! > '$R_LOGS/repeats-a37-$wl.pid'
echo \"launched $wl pid=\$(cat '$R_LOGS/repeats-a37-$wl.pid')\""
}
wait_cell() {
    local wl="$1" waited=0 state
    while :; do
        state="$(aexec "L='$R_LOGS'; if [ -f \"\$L/repeats-a37-$wl.rc\" ]; then echo DONE:\$(cat \"\$L/repeats-a37-$wl.rc\"); elif kill -0 \"\$(cat \"\$L/repeats-a37-$wl.pid\")\" 2>/dev/null; then echo RUNNING; else echo GONE_NO_RC; fi" raw)"
        case "$state" in
            DONE:*) log "$wl finished rc=${state#DONE:}"; return 0 ;;
            RUNNING) ;;
            GONE_NO_RC) die "$wl process vanished without writing its exit code" ;;
            *) die "unexpected poll response: $state" ;;
        esac
        [ "$waited" -lt "$TIMEOUT_S" ] || die "$wl exceeded PHASE4_TIMEOUT=${TIMEOUT_S}s"
        sleep 120
        waited=$((waited + 120))
    done
}
if [ "$DRY_RUN" -eq 1 ]; then
    for wl in short long; do
        [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
        run_cell "$wl"
        printf '+ # poll: kill -0 <pid> until %s/repeats-a37-%s.rc appears (timeout %ss)\n' "$R_LOGS" "$wl" "$TIMEOUT_S"
    done
else
    for wl in short long; do
        [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
        run_cell "$wl"
        wait_cell "$wl"
    done
fi
# --- Step 9: bundle + pull artifacts (fail closed on missing artefacts) -------
aexec "set -eu
cd '$R_WORK'
[ \"\$(git rev-parse HEAD)\" = '$PIN' ] || { echo 'FAIL: HEAD moved before bundling'; exit 2; }
[ -d results ] || { echo 'FAIL: results dir missing'; exit 2; }
[ -f .bench-host-ok.json ] || { echo 'FAIL: attestation missing'; exit 2; }
rm -f '$R_BUNDLE'
tar -czf '$R_BUNDLE' results .bench-host-ok.json
sha256sum '$R_BUNDLE'
wc -c < '$R_BUNDLE'"
if [ "$DRY_RUN" -eq 0 ]; then
    REMOTE_BUNDLE_SHA="$(aexec "sha256sum '$R_BUNDLE' | awk '{print \$1}'" raw)"
    REMOTE_BUNDLE_SHA="$(printf '%s' "$REMOTE_BUNDLE_SHA" | tr -d '[:space:]')"
    [ -n "$REMOTE_BUNDLE_SHA" ] || die "could not read remote bundle sha256"
    run mkdir -p "$PULL_DIR"
    apull "$R_BUNDLE" "$L_BUNDLE"
    LOCAL_SHA="$(shasum -a 256 "$L_BUNDLE" | awk '{print $1}')"
    [ "$LOCAL_SHA" = "$REMOTE_BUNDLE_SHA" ] \
        || die "pull hash mismatch: remote=$REMOTE_BUNDLE_SHA local=$LOCAL_SHA"
    run tar -xzf "$L_BUNDLE" -C "$PULL_DIR"
    run shasum -a 256 "$L_BUNDLE"
    [ -d "$PULL_DIR/results" ] || die "pulled bundle has no results/ (missing artefacts)"
    [ -f "$PULL_DIR/.bench-host-ok.json" ] || die "pulled bundle has no attestation (missing artefacts)"
    log "artifacts pulled to $PULL_DIR (bundle sha256=$LOCAL_SHA)"
else
    printf '+ python3 %q %q %q > %q\n' "$PULL_A37_PY" "$INSTANCE_ID" "$R_BUNDLE" "$L_BUNDLE"
    printf '+ shasum -a 256 %q  # must equal the remote digest\n' "$L_BUNDLE"
    printf '+ mkdir -p %q\n' "$PULL_DIR"
    printf '+ tar -xzf %q -C %q\n' "$L_BUNDLE" "$PULL_DIR"
    printf '+ # verify %q/results and %q/.bench-host-ok.json exist (fail closed otherwise)\n' "$PULL_DIR" "$PULL_DIR"
fi
# --- Step 10: report; the EXIT trap deletes the instance and all scratch ------
if [ "$DRY_RUN" -eq 1 ]; then
    printf '+ python3 %q delete %q\n' "$A37_PY" "$INSTANCE_ID"
    printf '+ python3 %q get %q   # must return 404 (fail closed otherwise)\n' "$A37_PY" "$INSTANCE_ID"
    printf '+ %q track done agent37 %q\n' "$CAO_CTL" "$INSTANCE_ID"
    printf '+ # EXIT trap: rm -rf %s %s %s %s %s (host) and %s (local)\n' \
        "$R_INBOX" "$R_WORK" "$R_VENV" "$R_LOGS" "$R_BUNDLE" "$L_TMP"
    log "DRY RUN complete — no commands were executed, no instance created, no API contacted"
    exit 0
fi
RC=0
for wl in short long; do
    [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
    r="$(aexec "cat '$R_LOGS/repeats-a37-$wl.rc' 2>/dev/null || echo MISSING" raw)"
    r="$(printf '%s' "$r" | tr -d '[:space:]')"
    log "cell a37/$wl harness rc=${r:-MISSING}"
    case "${r:-MISSING}" in
        MISSING) RC=1 ;;
        0) ;;
        *) RC="$r" ;;
    esac
done
log "artifacts in $PULL_DIR; instance deletion + /tmp scratch removal happen in the EXIT trap"
exit "$RC"
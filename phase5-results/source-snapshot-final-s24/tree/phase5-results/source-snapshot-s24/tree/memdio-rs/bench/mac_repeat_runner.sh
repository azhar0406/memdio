#!/usr/bin/env bash
# mac_repeat_runner.sh — Phase 4 repeat session driver for the Mac Mini (dry-run by default).
#
# STAGING MODEL: the repository is PUBLIC, so the Mac Mini clones it directly from GitHub at a
# pinned commit. There is no source tarball, no scp push and no base64 upload of the tree.
# The pinned commit is verified before checkout (it must exist in the clone) and after checkout
# (HEAD must equal it), and re-verified immediately before the harness launches.
#
# WHAT IT DOES (in real mode)
#   1. resolves and hashes the pinned commit locally (and checks the harness is present there);
#   2. `git clone <public repo>` on the Mac Mini and `git checkout <pinned sha>` with hash checks;
#   3. verifies the harness hash, the Phase 0 gate JSONs and the interpreter on the host;
#   4. creates a THROWAWAY venv in /tmp (never touches ~/memdio/.venv) and installs the gate deps;
#   5. writes the on-host attestation file `run_repeats.py` requires;
#   6. launches `run_repeats.py --host mac --attestation ...` detached, records its exit code and
#      polls until it finishes;
#   7. bundles the artifacts on the host and pulls them back (key-based ssh; no base64 helper);
#   8. removes every /tmp path it created (host) and its local temporaries.
#
# SAFETY
#   * `--dry-run` prints every local command and the full remote script, then exits 0.
#     Nothing is executed, no host is contacted, nothing is written.
#   * Without `--dry-run`, the script FAILS CLOSED unless PHASE4_AUTHORIZED=1 is exported.
#     That variable is the operator's assertion that the user explicitly authorized this
#     benchmark session (host, commit, cells, rounds). It is not a credential.
#   * NO Agent37 instance is created, started or deleted by this script, ever.
#   * The clone URL is public; no credential is used or stored. Private forks are out of scope:
#     the script does not accept a token in the URL.
#
# PULL NOTE
#   `.cao-tasks/.../mac_scp.py` is PUSH-ONLY (one `scp $LOCAL user@host:$REMOTE`). It is used here
#   only to push the OPTIONAL wheels. Artifacts are pulled with a key-based `ssh ... cat` of a
#   single tar bundle (byte-exact, no expect/600 s cap) and hashed on both sides. If the helper ever
#   grows a reverse mode (`--pull`), the script will detect it and use it instead.
#
# USAGE
#   ./mac_repeat_runner.sh --dry-run --rev <commit> [--rounds 7] [--workload both]
#   PHASE4_AUTHORIZED=1 ./mac_repeat_runner.sh --rev <commit> --rounds 7
#
# ENVIRONMENT
#   PHASE4_AUTHORIZED=1     required in real mode; absence/mismatch => exit 1
#   PHASE4_REV              default for --rev (any rev; resolved to a full commit SHA)
#   PHASE4_REPO_URL         clone URL (default: https://github.com/azhar0406/memdio.git)
#   PHASE4_WHEEL_DIR        optional dir with the two frozen wheels to push (no build happens here)
#   PHASE4_PULL_DIR         local artifact dir (default: ./phase4-mac-artifacts)
#   PHASE4_TIMEOUT          seconds to wait for the run (default: 7200)
#   PHASE4_HELPER_DIR       override for the helper-script directory
#   ENV_TOKEN               only needed by mac_scp.py when key auth is unavailable
#
# Exit codes: 0 ok (or dry-run); 1 usage/precondition/cleanup failure; 2 integrity failure;
#             the harness's own 3/4/5 are passed through and returned as-is after pull + cleanup;
#             an ssh transport failure may surface as 255.

set -euo pipefail

readonly HOST_DEFAULT="qoneqttesting@100.109.161.3"
readonly REPO_URL_DEFAULT="https://github.com/azhar0406/memdio.git"
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

DRY_RUN=0
REV="${PHASE4_REV:-}"
ROUNDS=7
WORKLOAD="both"
HOST="${PHASE4_HOST:-$HOST_DEFAULT}"
REPO_URL="${PHASE4_REPO_URL:-$REPO_URL_DEFAULT}"
HELPER_DIR="${PHASE4_HELPER_DIR:-${REPO_ROOT}/.cao-tasks/20261205-phase0-resume}"
PULL_DIR="${PHASE4_PULL_DIR:-${PWD}/phase4-mac-artifacts}"
TIMEOUT_S="${PHASE4_TIMEOUT:-7200}"
WHEEL_DIR="${PHASE4_WHEEL_DIR:-}"

# Remote layout (all under /tmp, all removed at the end).
R_INBOX="/tmp/p4r-inbox"
R_WORK="/tmp/p4r-work"
R_VENV="/tmp/p4r-venv"
R_LOGS="/tmp/p4r-logs"
R_BUNDLE="/tmp/p4r-bundle.tar.gz"

# Local layout (the temp dir is created only in real mode, after the authorization gate).
L_TMP="${TMPDIR:-/tmp}/p4r-local.$$"
L_BUNDLE="${L_TMP}/p4r-bundle.tar.gz"
STAGED=0   # becomes 1 after the first remote write; gates remote cleanup

PIN=""          # full commit SHA, resolved locally in real mode
SRC_LABEL=""    # human-readable rev label for logs
HARNESS_MD5="bd648092b2ddb460c0c6d392df47c6e6"
readonly WHEEL_SHA256="1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3"
readonly PURE_WHEEL_SHA256="48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5"

MAC_SCP="${HELPER_DIR}/mac_scp.py"

log()  { printf '[mac_repeat_runner] %s\n' "$*" >&2; }
die()  { printf '[mac_repeat_runner] ERROR: %s\n' "$*" >&2; exit 1; }
usage() { sed -n '2,66p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0; }

validate_repo_url() {
    case "$REPO_URL" in
        https://github.com/*) ;;
        *) die "invalid REPO_URL: must match https://github.com/<owner>/<repo>.git" ;;
    esac
    case "$REPO_URL" in
        *\'*) die "invalid REPO_URL: contains single quote" ;;
        *\"*) die "invalid REPO_URL: contains double quote" ;;
        *\`*) die "invalid REPO_URL: contains backtick" ;;
        *\$*) die "invalid REPO_URL: contains dollar sign" ;;
        *\\*) die "invalid REPO_URL: contains backslash" ;;
        *\;*) die "invalid REPO_URL: contains semicolon" ;;
        *[[:space:]]*) die "invalid REPO_URL: contains whitespace" ;;
        *@*) die "invalid REPO_URL: contains @ (embedded credentials are forbidden)" ;;
        *) ;;
    esac
    case "$REPO_URL" in
        https://github.com/[A-Za-z0-9._-]*/[A-Za-z0-9._-]*.git) ;;
        *) die "invalid REPO_URL: must match https://github.com/<owner>/<repo>.git" ;;
    esac
    local re='^https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+\.git$'
    [[ "$REPO_URL" =~ $re ]] \
        || die "invalid REPO_URL: must match https://github.com/<owner>/<repo>.git"
}

# Print (dry-run) or execute a local command.
run() {
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ '; printf '%q ' "$@"; printf '\n'
        return 0
    fi
    "$@"
}

# Print (dry-run) or execute a remote command over key-based ssh.
rrun() {
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ ssh -o BatchMode=yes %q %q\n' "$HOST" "$*"
        return 0
    fi
    ssh -o BatchMode=yes -o ConnectTimeout=15 "$HOST" "$@"
}

# Print (dry-run) or execute a remote bash script supplied on stdin.
rscript() {
    local body; body="$(cat)"
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ ssh -o BatchMode=yes %q %q <<'"'"'EOS'"'"'\n' "$HOST" "bash -s"
        printf '%s\n' "$body" | sed 's/^/  | /'
        printf 'EOS\n'
        return 0
    fi
    ssh -o BatchMode=yes -o ConnectTimeout=15 "$HOST" 'bash -s' <<<"$body"
}

# Push a local file to the remote host. Prefers key-based scp; uses mac_scp.py only when
# key auth is unavailable (that helper is password-only and has a 300 s expect cap).
push() {
    local src="$1" dst="$2"
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ scp -o BatchMode=yes %q %q\n' "$src" "$HOST:$dst"
        printf '  # fallback if key auth is unavailable:\n'
        printf '+ ENV_TOKEN=... python3 %q %q %q\n' "$MAC_SCP" "$src" "$dst"
        return 0
    fi
    if scp -o BatchMode=yes -o ConnectTimeout=15 "$src" "$HOST:$dst" 2>/dev/null; then
        return 0
    fi
    [ -f "$MAC_SCP" ] || die "push failed and mac_scp.py not found at $MAC_SCP"
    [ -n "${ENV_TOKEN:-}" ] || die "push failed and ENV_TOKEN is unset (needed by mac_scp.py)"
    python3 "$MAC_SCP" "$src" "$dst"
}

cleanup() {
    local rc=$? out=""
    # Remote scratch (best effort; never mask the original failure). Only if this invocation
    # actually wrote to the host: an unauthorized/failed-at-gate run must not touch the host.
    if [ "$DRY_RUN" -eq 0 ] && [ "$STAGED" -eq 1 ]; then
        out=$(ssh -o BatchMode=yes -o ConnectTimeout=15 "$HOST" 'bash -s' 2>&1 <<'EOS' || true
set -u
rm -rf /tmp/p4r-inbox /tmp/p4r-work /tmp/p4r-venv /tmp/p4r-logs /tmp/p4r-bundle.tar.gz
for d in /tmp/p4r-inbox /tmp/p4r-work /tmp/p4r-venv /tmp/p4r-logs /tmp/p4r-bundle.tar.gz; do
  [ -e "$d" ] && echo "CLEANUP_FAIL: $d" || echo "removed: $d"
done
pgrep -fl 'run_bench|run_repeats' && echo "CLEANUP_FAIL: repeat process still running" || echo "ok: no repeat process"
EOS
)
        printf '%s\n' "$out" >&2
        if printf '%s\n' "$out" | grep -q 'CLEANUP_FAIL'; then
            [ "$rc" -ne 0 ] || rc=1
        fi
    fi
    rm -rf "$L_TMP"
    exit "$rc"
}
trap cleanup EXIT INT TERM

while [ $# -gt 0 ]; do
    case "$1" in
        --dry-run)   DRY_RUN=1; shift ;;
        --rev)       [ $# -ge 2 ] || die "--rev needs a value"; REV="$2"; shift 2 ;;
        --rounds)    [ $# -ge 2 ] || die "--rounds needs a value"; ROUNDS="$2"; shift 2 ;;
        --workload)  [ $# -ge 2 ] || die "--workload needs a value"; WORKLOAD="$2"; shift 2 ;;
        --host)      [ $# -ge 2 ] || die "--host needs a value"; HOST="$2"; shift 2 ;;
        --repo-url)  [ $# -ge 2 ] || die "--repo-url needs a value"; REPO_URL="$2"; shift 2 ;;
        --pull-dir)  [ $# -ge 2 ] || die "--pull-dir needs a value"; PULL_DIR="$2"; shift 2 ;;
        -h|--help)   usage ;;
        *)           die "unknown argument: $1 (use --help)" ;;
    esac
done

validate_repo_url

case "$WORKLOAD" in both|short|long) ;; *) die "--workload must be both|short|long" ;; esac
case "$ROUNDS" in ''|*[!0-9]*) die "--rounds must be an integer" ;; esac
[ "$ROUNDS" -ge 5 ] || die "--rounds must be >= 5 (protocol floor)"

# --- Authorization gate (fail closed) ---------------------------------------
if [ "$DRY_RUN" -eq 0 ] && [ "${PHASE4_AUTHORIZED:-}" != "1" ]; then
    die "refusing to run: PHASE4_AUTHORIZED is not 1. A benchmark session requires explicit user
authorization (host, commit, cells, rounds). Re-run this script with --dry-run to inspect the
commands, or export PHASE4_AUTHORIZED=1 only after that authorization is recorded."
fi
[ -n "$REV" ] || die "no source revision: pass --rev <commit> or set PHASE4_REV"

if [ "$DRY_RUN" -eq 1 ]; then
    log "DRY RUN — printing commands only; nothing will be executed"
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

# --- Step 2: clone on the Mac Mini and check out the pinned commit ----------
rrun "mkdir -p '$R_INBOX'"
STAGED=1
if [ -n "$WHEEL_DIR" ]; then
    LOCAL_NATIVE=""
    LOCAL_PURE=""
    for w in "$WHEEL_DIR"/*.whl; do
        [ -e "$w" ] || die "no wheels in PHASE4_WHEEL_DIR=$WHEEL_DIR"
        h=$(shasum -a 256 "$w" | awk '{print $1}')
        case "$(basename "$w")" in
            *-macosx_11_0_arm64.whl)
                [ -z "$LOCAL_NATIVE" ] || die "more than one macOS arm64 wheel in PHASE4_WHEEL_DIR=$WHEEL_DIR"
                [ "$h" = "$WHEEL_SHA256" ] \
                    || die "native wheel $(basename "$w") sha256 $h != pinned $WHEEL_SHA256"
                LOCAL_NATIVE="$w"
                ;;
            *-py3-none-any.whl)
                [ -z "$LOCAL_PURE" ] || die "more than one pure py3-none-any wheel in PHASE4_WHEEL_DIR=$WHEEL_DIR"
                [ "$h" = "$PURE_WHEEL_SHA256" ] \
                    || die "pure wheel $(basename "$w") sha256 $h != pinned $PURE_WHEEL_SHA256"
                LOCAL_PURE="$w"
                ;;
            *) die "unexpected wheel in PHASE4_WHEEL_DIR: $(basename "$w") (only the pinned native + pure wheels are allowed)" ;;
        esac
    done
    [ -n "$LOCAL_NATIVE" ] || die "no macOS arm64 wheel (memdio_rs-*-macosx_11_0_arm64.whl) in PHASE4_WHEEL_DIR=$WHEEL_DIR"
    [ -n "$LOCAL_PURE" ] || die "no pure py3-none-any wheel in PHASE4_WHEEL_DIR=$WHEEL_DIR"
    log "wheel pins verified locally: native=$WHEEL_SHA256 pure=$PURE_WHEEL_SHA256"
    push "$LOCAL_NATIVE" "$R_INBOX/$(basename "$LOCAL_NATIVE")"
    push "$LOCAL_PURE" "$R_INBOX/$(basename "$LOCAL_PURE")"
fi

rscript <<EOS
set -euo pipefail
PIN='$PIN'
REPO_URL='$REPO_URL'
WORK='$R_WORK'
rm -rf "\$WORK" '$R_VENV' '$R_LOGS'
mkdir -p '$R_LOGS'

# Clone the PUBLIC repository; no credential is used.
git clone --quiet "\$REPO_URL" "\$WORK"

# Verify BEFORE checkout: the pinned commit must exist in the clone.
git -C "\$WORK" cat-file -e "\${PIN}^{commit}" || { echo "FAIL: pin \$PIN not in clone"; exit 2; }
git -C "\$WORK" checkout --quiet --detach "\$PIN"

# Verify AFTER checkout: HEAD must be exactly the pin (twice: now, and again before the run).
TEST_HEAD=\$(git -C "\$WORK" rev-parse HEAD)
[ "\$TEST_HEAD" = "\$PIN" ] || { echo "FAIL: HEAD \$TEST_HEAD != pin \$PIN"; exit 2; }
echo "ok: checked out \$PIN"

cd "\$WORK"
[ -f memdio-rs/bench/run_repeats.py ] || { echo "FAIL: run_repeats.py missing"; exit 2; }
[ "\$(md5 -q memdio-rs/bench/run_bench.py)" = '$HARNESS_MD5' ] \
  || { echo "FAIL: run_bench.py md5 drift in clone"; exit 2; }
shasum -a 256 docs/releases/phase0/postfix-gate-mac-short.json docs/releases/phase0/postfix-gate-mac-long.json

# Throwaway venv: never install into ~/memdio/.venv.
BASE="\$HOME/memdio/.venv/bin/python"
"\$BASE" -m venv '$R_VENV'
PY='$R_VENV/bin/python'
"\$PY" -V
"\$PY" -m pip install --quiet --upgrade pip
"\$PY" -m pip install --quiet numpy scipy soundfile reedsolo fastembed sqliteai-vector
"\$PY" -c 'import numpy, scipy, soundfile, reedsolo, fastembed, sqlite_vector; print("deps ok")'

# Optional frozen wheels: verify SHA256 then extract the native one into \$WORK/ext.
if [ -d '$R_INBOX' ] && ls '$R_INBOX'/*.whl >/dev/null 2>&1; then
  mkdir -p '$R_WORK/ext' '$R_WORK/wheels'
  cp '$R_INBOX'/*.whl '$R_WORK/wheels/'
  NATIVE=\$(ls '$R_WORK'/wheels/memdio_rs-*-macosx_11_0_arm64.whl 2>/dev/null | sed -n '1p')
  PURE=\$(ls '$R_WORK'/wheels/*-py3-none-any.whl 2>/dev/null | sed -n '1p')
  [ -n "\$NATIVE" ] || { echo "FAIL: no cp312 macOS wheel"; exit 2; }
  [ -n "\$PURE" ] || { echo "FAIL: no pure py3-none-any wheel"; exit 2; }
  NATIVE_H=\$(shasum -a 256 "\$NATIVE" | awk '{print \$1}')
  PURE_H=\$(shasum -a 256 "\$PURE" | awk '{print \$1}')
  echo "wheel native sha256=\$NATIVE_H pure sha256=\$PURE_H"
  [ "\$NATIVE_H" = '$WHEEL_SHA256' ] || { echo "FAIL: native wheel sha256 \$NATIVE_H != pinned $WHEEL_SHA256"; exit 2; }
  [ "\$PURE_H" = '$PURE_WHEEL_SHA256' ] || { echo "FAIL: pure wheel sha256 \$PURE_H != pinned $PURE_WHEEL_SHA256"; exit 2; }
  "\$PY" -m zipfile -e "\$NATIVE" '$R_WORK/ext'
  ls '$R_WORK'/ext/memdio_rs_native/*.so >/dev/null || { echo "FAIL: native .so missing"; exit 2; }
fi

# Attestation produced ON the host (the harness refuses to run without it).
"\$PY" - '$R_WORK/.bench-host-ok.json' <<'PY'
import json, platform, secrets, sys
from datetime import datetime, timezone
att = {"platform": platform.platform(), "python": platform.python_version(),
       "nonce": secrets.token_hex(16),
       "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
       "workdir_kind": "remote-\$WORK"}
open(sys.argv[1], "w").write(json.dumps(att, sort_keys=True) + "\n")
print(json.dumps(att, sort_keys=True))
PY
shasum -a 256 '$R_WORK/.bench-host-ok.json'
echo "ok: staged"
EOS

# --- Step 3: run repeats -----------------------------------------------------
run_cell() {
    local wl="$1"
    rscript <<EOS
set -euo pipefail
PIN='$PIN'
cd '$R_WORK'
# Re-verify the pin immediately before launching: a run must never start on a moved HEAD.
[ "\$(git rev-parse HEAD)" = "\$PIN" ] || { echo "FAIL: HEAD moved before run"; exit 2; }
unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy NO_PROXY no_proxy
unset MEMDIO_USE_RUST
export PYTHONPATH='$R_WORK:$R_WORK/ext'
export MEMDIO_ACCURACY_TOLERANCE=0.25
export PYTHONUNBUFFERED=1
nohup bash -c '
  cd /tmp/p4r-work
  /tmp/p4r-venv/bin/python memdio-rs/bench/run_repeats.py \
    --host mac --workload $wl --rounds $ROUNDS --seed auto \
    --gate-dir docs/releases/phase0 \
    --workdir "\$PWD" \
    --attestation "\$PWD/.bench-host-ok.json" \
    --out "\$PWD/results/$wl"
  echo \$? > '$R_LOGS/repeats-mac-$wl.rc'
' > '$R_LOGS/repeats-mac-$wl.log' 2>&1 &
echo \$! > '$R_LOGS/repeats-mac-$wl.pid'
echo "launched $wl pid=\$(cat '$R_LOGS/repeats-mac-$wl.pid')"
EOS
}

wait_cell() {
    local wl="$1" waited=0 state
    while :; do
        state=$(rrun "L='$R_LOGS'; if [ -f \"\$L/repeats-mac-$wl.rc\" ]; then echo DONE:\$(cat \"\$L/repeats-mac-$wl.rc\"); elif kill -0 \"\$(cat \"\$L/repeats-mac-$wl.pid\")\" 2>/dev/null; then echo RUNNING; else echo GONE_NO_RC; fi")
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
        printf '+ # poll: kill -0 <pid> until %s/repeats-mac-%s.rc appears (timeout %ss)\n' "$R_LOGS" "$wl" "$TIMEOUT_S"
    done
else
    for wl in short long; do
        [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
        run_cell "$wl"
        wait_cell "$wl"
    done
fi

# --- Step 4: pull artifacts --------------------------------------------------
rrun "cd '$R_WORK' && [ \"\$(git rev-parse HEAD)\" = '$PIN' ] && echo 'ok: HEAD still at pin' && rm -f '$R_BUNDLE' && tar -czf '$R_BUNDLE' results .bench-host-ok.json && shasum -a 256 '$R_BUNDLE' && wc -c < '$R_BUNDLE'"
if [ "$DRY_RUN" -eq 0 ]; then
    REMOTE_BUNDLE_SHA=$(ssh -o BatchMode=yes -o ConnectTimeout=15 "$HOST" "shasum -a 256 '$R_BUNDLE' | awk '{print \$1}'")
    run mkdir -p "$PULL_DIR"
    if [ -f "$MAC_SCP" ] && grep -q -- '--pull' "$MAC_SCP" 2>/dev/null; then
        # Only if the helper ever grows a reverse mode. Today it does not (push-only).
        log "mac_scp.py advertises a reverse mode; pulling through the helper"
        python3 "$MAC_SCP" --pull "$HOST:$R_BUNDLE" "$L_BUNDLE"
        LOCAL_SHA=$(shasum -a 256 "$L_BUNDLE" | awk '{print $1}')
        [ "$LOCAL_SHA" = "$REMOTE_BUNDLE_SHA" ] || die "mac_scp.py pull hash mismatch"
        run tar -xzf "$L_BUNDLE" -C "$PULL_DIR"
    else
        ssh -o BatchMode=yes -o ConnectTimeout=15 "$HOST" "cat '$R_BUNDLE'" > "$L_BUNDLE"
        LOCAL_SHA=$(shasum -a 256 "$L_BUNDLE" | awk '{print $1}')
        [ "$LOCAL_SHA" = "$REMOTE_BUNDLE_SHA" ] \
            || die "pull hash mismatch: remote=$REMOTE_BUNDLE_SHA local=$LOCAL_SHA"
        run tar -xzf "$L_BUNDLE" -C "$PULL_DIR"
        run shasum -a 256 "$L_BUNDLE"
        log "artifacts pulled to $PULL_DIR (bundle sha256=$LOCAL_SHA)"
    fi
else
    printf '+ # pull: mac_scp.py is push-only; use it only if it advertises --pull\n'
    printf '+ grep -q -- "--pull" %q && python3 %q --pull %q %q\n' "$MAC_SCP" "$MAC_SCP" "$HOST:$R_BUNDLE" "$L_BUNDLE"
    printf '+ ssh -o BatchMode=yes %q %q\n' "$HOST" "shasum -a 256 '$R_BUNDLE'"
    printf '+ ssh -o BatchMode=yes %q %q > %q\n' "$HOST" "cat '$R_BUNDLE'" "$L_BUNDLE"
    printf '+ shasum -a 256 %q  # must equal the remote digest\n' "$L_BUNDLE"
    printf '+ tar -xzf %q -C %q\n' "$L_BUNDLE" "$PULL_DIR"
fi

# --- Step 5: report and cleanup (trap removes everything, incl. on failure) ---
if [ "$DRY_RUN" -eq 1 ]; then
    log "DRY RUN complete — no commands were executed, no host contacted"
    exit 0
fi

RC=0
for wl in short long; do
    [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
    # The rc files live on the HOST; read them over ssh (a local cat would read the operator /tmp).
    r=$(rrun "cat '$R_LOGS/repeats-mac-$wl.rc' 2>/dev/null || echo MISSING")
    log "cell mac/$wl harness rc=${r:-MISSING}"
    case "${r:-MISSING}" in
        MISSING) RC=1 ;;
        0) ;;
        *) RC="$r" ;;
    esac
done
log "artifacts in $PULL_DIR; /tmp scratch will be removed by the EXIT trap"
exit "$RC"

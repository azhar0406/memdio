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
#   2. `a37.py create`, parses the instance id out of the REAL one-line `201 {json}` response,
#      and IMMEDIATELY `cao-ctl track add agent37 <id> "Phase4 repeat run"` — a track failure
#      aborts and the EXIT trap deletes the instance;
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
#   8. after EACH cell, gates on postfix-parity-v1: status COMPLETE, per-backend accuracy
#      PASS, decode_errors_total 0, wrong_fraction_max <= tolerance, rounds_valid ==
#      rounds_requested, and per-cell completeness (all timing JSONs + parity + summary +
#      MANIFEST); any violation aborts non-zero before the next cell;
#   9. bundles results/<workload>/ + attestation, pulls via pull_a37_file.py, hashes both
#      sides, extracts into a fresh run-stamped dir, re-runs the parity/completeness gate
#      locally, and verifies each selected cell's aggregate is present;
#  10. deletes the instance, requires GET -> 404, `cao-ctl track done`, removes all /tmp
#      scratch (host and local) only after no benchmark process remains, and requires
#      `cao-ctl cleanup check` to report CLEAN. Cleanup runs from an idempotent EXIT trap.
# REMOTE EXEC CONTRACT (B2) — the runner fails closed on this:
#   `a37.py exec` prints the HTTP status on its own line (`print(s)`), then the JSON body
#   (a37.py prints json.dumps(..., indent=1)). That body MUST be a JSON object containing
#   `stdout` (or `output`) and an integer `exit_code` (or `exitCode`). A missing,
#   non-integer or non-zero exit code is a HARD failure: defaulting a missing exit_code to
#   0 would silently turn every remote `exit 2` guard into a no-op. Remote stderr is echoed
#   to the runner's stderr on failure. The frozen pull_a37_file.py reports neither status
#   nor exit_code, so a pulled file is validated by an exit_code-gated remote existence
#   check plus sha256 equality of the pulled bytes, never by the puller's exit status.
# PARITY GATE (B3) — field names gated from postfix-parity-v1 (run_repeats.py aggregate):
#   status == COMPLETE; workloads.<wl>.accuracy.{python,rust}.status == PASS;
#   accuracy.<side>.decode_errors_total == 0; accuracy.<side>.wrong_fraction_max is numeric
#   and <= accuracy.tolerance + 1e-9; accuracy.known_divergences empty;
#   workloads.<wl>.rounds_valid >= 5 and == rounds_requested.
# SAFETY
#   * `--dry-run` prints every command and the full remote scripts, then exits 0.
#     Nothing is executed, no API is contacted, no instance is created, nothing is written.
#   * Without `--dry-run`, the script FAILS CLOSED unless PHASE4_AUTHORIZED=1 is exported.
#     That variable is the operator's assertion that the user explicitly authorized this
#     benchmark session AND the Agent37 lifecycle (create + delete). It is not a credential.
#   * Fails closed on: missing authorization, missing wheel, pin drift, missing attestation,
#     missing/incomplete artefacts, a parity or completeness failure, a delete that does not
#     verify 404, leftover /tmp scratch, a remaining remote process, or a non-CLEAN
#     `cao-ctl cleanup check`.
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
#   --pull-dir D         local artefact dir (default ./phase4-a37-artifacts-YYYYmmddTHHMMSS;
#                        an existing non-empty dir is refused — prior evidence is never
#                        overwritten, so reruns always get a fresh stamped directory)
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
# Exit codes: 0 ok (or dry-run); 1 usage/precondition/integrity/parity/cleanup failure; 2 is
#             used inside remote guard scripts; the harness's own 3/4/5 are reported and
#             returned as-is after pull + cleanup.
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
# Timestamped default: a rerun must never overwrite the previous run's evidence.
PULL_DIR="${PHASE4_PULL_DIR:-${PWD}/phase4-a37-artifacts-$(date +%Y%m%dT%H%M%S)}"
TIMEOUT_S="${PHASE4_TIMEOUT:-7200}"
WHEEL_DIR="${PHASE4_WHEEL_DIR:-${HELPER_DIR}/postfix-linux-wheel-artifact}"
PURE_WHEEL="${PHASE4_PURE_WHEEL:-${HELPER_DIR}/postfix-pure-wheel-artifact/memdio-0.2.0-py3-none-any.whl}"
A37_PY="${HELPER_DIR}/a37.py"
PULL_A37_PY="${HELPER_DIR}/pull_a37_file.py"
CAO_CTL="${CAO_CTL:-cao-ctl}"
TRACK_REASON="Phase4 repeat run"
HOST_ALIAS="a37"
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
L_TMP="${TMPDIR:-/tmp}"; L_TMP="${L_TMP%/}/p4r-a37-local.$$"
L_BUNDLE="${L_TMP}/p4r-bundle.tar.gz"
CREATED=0       # 1 after a real create (or a 2xx create whose id we could not parse)
TRACKED=0       # 1 after `cao-ctl track add` succeeded (gates `track done` in cleanup)
STAGED=0        # 1 after the first remote write; gates remote scratch cleanup
CLEANUP_DONE=0  # guards the EXIT/INT/TERM trap so cleanup runs exactly once
PIN=""          # full commit SHA, resolved locally in real mode
SRC_LABEL=""    # human-readable rev label for logs
log()  { printf '[agent37_repeat_runner] %s\n' "$*" >&2; }
die()  { printf '[agent37_repeat_runner] ERROR: %s\n' "$*" >&2; exit 1; }
usage() {
    sed -n '2,/^set -euo pipefail$/p' "${BASH_SOURCE[0]}" | sed '$d' | sed 's/^# \{0,1\}//'
    exit 0
}
# Print (dry-run) or execute a local command.
run() {
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ '; printf '%q ' "$@"; printf '\n'
        return 0
    fi
    "$@"
}
# Portable md5 of stdin (macOS: `md5 -q`; Linux: `md5sum`). Fails if neither exists.
md5_stdin() {
    if command -v md5sum >/dev/null 2>&1; then
        md5sum | awk '{print $1}'
    elif command -v md5 >/dev/null 2>&1; then
        md5 -q
    else
        echo "no md5 or md5sum on PATH" >&2
        return 127
    fi
}
# Run one shell command on the instance through a37.py exec. See REMOTE EXEC CONTRACT above:
# HTTP status 200 and an integer exit_code == 0 are mandatory; anything else fails closed.
# stdout of the remote command is written to this function's stdout.
aexec_try() {
    local cmd="$1" out
    out="$(python3 "$A37_PY" exec "$INSTANCE_ID" -- "$cmd")" || return 1
    printf '%s\n' "$out" | python3 -c '
import json, sys

raw = sys.stdin.read()
first, _, rest = raw.partition("\n")
status = first.strip()
if status != "200":
    sys.stderr.write("FAIL: exec HTTP status %r\n" % status)
    sys.exit(1)
body = rest.strip()
try:
    d = json.loads(body) if body else None
except json.JSONDecodeError as e:
    sys.stderr.write("FAIL: exec response is not JSON: %s\n" % e)
    sys.exit(1)
if not isinstance(d, dict):
    sys.stderr.write("FAIL: exec response is not a JSON object\n")
    sys.exit(1)
ec = d.get("exit_code", d.get("exitCode", "<missing>"))
if ec == "<missing>":
    sys.stderr.write(
        "FAIL: exec response carries no exit_code/exitCode; refusing to treat a missing "
        "exit code as success (a remote guard would become a no-op)\n")
    sys.exit(1)
try:
    ec = int(ec)
except (TypeError, ValueError):
    sys.stderr.write("FAIL: exec exit_code is not an integer: %r\n" % (ec,))
    sys.exit(1)
err = d.get("stderr") or d.get("error") or ""
if err:
    sys.stderr.write("remote stderr: " + str(err) + "\n")
stdout = d.get("stdout")
if stdout is None:
    stdout = d.get("output") or ""
sys.stdout.write(stdout)
if ec != 0:
    sys.stderr.write("FAIL: remote exit_code=%d\n" % ec)
    sys.exit(1)
'
}
aexec() {
    local cmd="$1"
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ python3 %q exec %q -- %q\n' "$A37_PY" "${INSTANCE_ID:-<instance-id>}" "$cmd"
        return 0
    fi
    aexec_try "$cmd" || die "remote command failed (see FAIL above): ${cmd%%$'\n'*}"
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
# Pull a remote file with the existing helper (writes raw bytes to stdout). The helper gives
# us no status/exit_code, so require the remote file exist under an exit_code-gated exec and
# verify the pulled bytes by sha256 (optionally against an expected remote digest).
apull() {
    local remote="$1" local_path="$2" want_sha="${3:-}" got
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ python3 %q %q %q > %q\n' "$PULL_A37_PY" "${INSTANCE_ID:-<instance-id>}" "$remote" "$local_path"
        return 0
    fi
    [ -f "$PULL_A37_PY" ] || die "pull helper not found: $PULL_A37_PY"
    aexec "test -f '$remote'" >/dev/null
    python3 "$PULL_A37_PY" "$INSTANCE_ID" "$remote" > "$local_path" \
        || die "pull failed: $remote"
    [ -s "$local_path" ] || die "pull produced an empty file: $remote"
    got="$(shasum -a 256 "$local_path" | awk '{print $1}')"
    if [ -n "$want_sha" ] && [ "$got" != "$want_sha" ]; then
        die "pull hash mismatch for $remote: remote=$want_sha local=$got"
    fi
}
# postfix-parity-v1 gate + per-cell completeness. argv: <parity-json> <workload> <rounds> <host>
# Gated field names are documented in the header (PARITY GATE). No single quotes / `$` here so
# the program can be embedded in a remote exec command safely.
PARITY_PY='import glob, json, os, sys

path, expect, want, host = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
errs = []
try:
    d = json.load(open(path))
except Exception as e:
    sys.stderr.write("PARITY_FAIL " + path + ": unreadable (" + str(e) + ")\n")
    sys.exit(3)
st = d.get("status")
if st != "COMPLETE":
    errs.append("status=" + repr(st))
wl = (d.get("workloads") or {}).get(expect)
if not isinstance(wl, dict):
    errs.append("missing workloads." + expect)
else:
    acc = wl.get("accuracy") or {}
    tol = acc.get("tolerance")
    for side in ("python", "rust"):
        b = acc.get(side) or {}
        if b.get("status") != "PASS":
            errs.append("accuracy." + side + ".status=" + repr(b.get("status")))
        de = b.get("decode_errors_total")
        if de != 0:
            errs.append("accuracy." + side + ".decode_errors_total=" + repr(de))
        wf = b.get("wrong_fraction_max")
        if not isinstance(wf, (int, float)):
            errs.append("accuracy." + side + ".wrong_fraction_max=" + repr(wf))
        elif isinstance(tol, (int, float)) and float(wf) > float(tol) + 1e-9:
            errs.append("accuracy." + side + ".wrong_fraction_max=" + repr(wf)
                        + " > tolerance " + repr(tol))
    if acc.get("known_divergences"):
        errs.append("accuracy.known_divergences=" + str(len(acc["known_divergences"])))
    rv = wl.get("rounds_valid")
    rr = wl.get("rounds_requested")
    if not isinstance(rv, int) or rv < 5:
        errs.append("rounds_valid=" + repr(rv))
    elif isinstance(rr, int) and rv != rr:
        errs.append("rounds_valid=" + repr(rv) + " != rounds_requested=" + repr(rr))
d_dir = os.path.dirname(os.path.abspath(path))
for n in range(1, want + 1):
    f = os.path.join(d_dir, "postfix-timing-" + host + "-" + expect + "-r%02d.json" % n)
    if not os.path.isfile(f) or os.path.getsize(f) == 0:
        errs.append("missing timing " + os.path.basename(f))
timings = glob.glob(os.path.join(d_dir, "postfix-timing-" + host + "-" + expect + "-r*.json"))
if len(timings) < want:
    errs.append("timing files=" + str(len(timings)) + " < rounds=" + str(want))
for name in ("postfix-parity-summary.md", "postfix-MANIFEST.txt"):
    f = os.path.join(d_dir, name)
    if not os.path.isfile(f) or os.path.getsize(f) == 0:
        errs.append("missing/empty " + name)
mf = os.path.join(d_dir, "postfix-MANIFEST.txt")
if os.path.isfile(mf):
    nlines = sum(1 for _ in open(mf))
    if nlines < want + 2:
        errs.append("manifest lines=" + str(nlines) + " < " + str(want + 2))
if errs:
    sys.stderr.write("PARITY_FAIL " + path + ": " + "; ".join(errs) + "\n")
    sys.exit(3)
print("parity+completeness PASS " + expect + " (" + path + ")")
'
parity_check_local() {  # <parity-json> <wl>
    python3 -c "$PARITY_PY" "$1" "$2" "$ROUNDS" "$HOST_ALIAS"
}
parity_check_remote() { # <wl>
    aexec "set -eu
'$R_VENV/bin/python' -c '$PARITY_PY' '$R_WORK/results/$1/postfix-parity-$HOST_ALIAS.json' '$1' '$ROUNDS' '$HOST_ALIAS'"
}
cleanup() {
    local rc=$? out last
    # Idempotent: INT/TERM and the subsequent EXIT must not run cleanup twice.
    if [ "$CLEANUP_DONE" -eq 1 ]; then
        return 0
    fi
    CLEANUP_DONE=1
    trap - EXIT INT TERM
    if [ "$DRY_RUN" -eq 0 ] && [ "$STAGED" -eq 1 ]; then
        # Stop any still-running benchmark BEFORE removing its workdir, then verify. The
        # `[r]un_...` bracket trick stops pgrep from matching this cleanup command itself.
        if out="$(aexec_try "set -u
L='$R_LOGS'
for f in \"\$L\"/repeats-a37-*.pid; do
  [ -f \"\$f\" ] || continue
  pid=\$(cat \"\$f\" 2>/dev/null || true)
  [ -n \"\$pid\" ] || continue
  kill -TERM \"\$pid\" 2>/dev/null || true
done
n=0
while [ \"\$n\" -lt 60 ]; do
  pgrep -f '[r]un_repeats\.py|[r]un_bench\.py' >/dev/null 2>&1 || break
  sleep 1; n=\$((n + 1))
done
if pgrep -f '[r]un_repeats\.py|[r]un_bench\.py' >/dev/null 2>&1; then
  pkill -KILL -f '[r]un_repeats\.py|[r]un_bench\.py' 2>/dev/null || true
  sleep 1
fi
if pgrep -f '[r]un_repeats\.py|[r]un_bench\.py' >/dev/null 2>&1; then
  echo 'CLEANUP_FAIL: remote benchmark process still running (workdir kept)'
  pgrep -fl '[r]un_repeats\.py|[r]un_bench\.py'
else
  echo 'ok: no benchmark process remains'
  rm -rf '$R_INBOX' '$R_WORK' '$R_VENV' '$R_LOGS' '$R_BUNDLE'
  for d in '$R_INBOX' '$R_WORK' '$R_VENV' '$R_LOGS' '$R_BUNDLE'; do
    if [ -e \"\$d\" ]; then echo \"CLEANUP_FAIL: \$d left\"; else echo \"removed: \$d\"; fi
  done
fi")"; then
            printf '%s\n' "$out" >&2
            case "$out" in
                *CLEANUP_FAIL*) rc=1 ;;
            esac
        else
            echo "[agent37_repeat_runner] CLEANUP_FAIL: remote scratch/process cleanup failed" >&2
            rc=1
        fi
    fi
    if [ "$DRY_RUN" -eq 0 ] && [ -n "$INSTANCE_ID" ] && [ "$KEEP" -eq 0 ] && [ "$CREATED" -eq 1 ]; then
        log "cleanup: deleting instance $INSTANCE_ID"
        if out="$(python3 "$A37_PY" delete "$INSTANCE_ID" 2>&1)"; then
            printf 'delete -> %s\n' "${out%%$'\n'*}" >&2
        else
            echo "[agent37_repeat_runner] CLEANUP_FAIL: delete command failed: $out" >&2
            rc=1
        fi
        # Fail closed: the delete must verify (GET -> 404).
        if out="$(python3 "$A37_PY" get "$INSTANCE_ID" 2>&1)"; then
            case "$out" in
                404*)
                    log "ok: $INSTANCE_ID returns 404 (confirmed deleted)"
                    if [ "$TRACKED" -eq 1 ]; then
                        if ! "$CAO_CTL" track done agent37 "$INSTANCE_ID" >&2; then
                            echo "[agent37_repeat_runner] CLEANUP_FAIL: cao-ctl track done failed for $INSTANCE_ID" >&2
                            rc=1
                        fi
                    else
                        log "no track record was created for $INSTANCE_ID; skipping track done"
                    fi
                    ;;
                *)
                    echo "[agent37_repeat_runner] CLEANUP_FAIL: $INSTANCE_ID still reachable after delete — inspect manually" >&2
                    rc=1
                    ;;
            esac
        else
            echo "[agent37_repeat_runner] CLEANUP_FAIL: GET $INSTANCE_ID failed; deletion unverified" >&2
            rc=1
        fi
    elif [ "$DRY_RUN" -eq 0 ] && [ -n "$INSTANCE_ID" ] && [ "$KEEP" -eq 1 ]; then
        log "--keep: instance $INSTANCE_ID left running (billing continues; track record stays open)"
    elif [ "$DRY_RUN" -eq 0 ] && [ -n "$INSTANCE_ID" ] && [ "$CREATED" -eq 0 ]; then
        log "reused instance $INSTANCE_ID left in place (not created by this run; track record stays open)"
    fi
    # Require the host-level cleanup view to be CLEAN. With --keep or a reused instance the
    # record is intentionally left open, so report the result but do not fail.
    if [ "$DRY_RUN" -eq 0 ]; then
        if out="$("$CAO_CTL" cleanup check 2>&1)"; then
            printf '%s\n' "$out" >&2
            last="${out##*$'\n'}"
            last="${last//[[:space:]]/}"
            if [ "$last" != "CLEAN" ]; then
                if [ "$KEEP" -eq 1 ] || [ "$CREATED" -eq 0 ]; then
                    log "WARNING: cao-ctl cleanup check is not CLEAN ($last); expected with --keep/reused instance"
                else
                    echo "[agent37_repeat_runner] CLEANUP_FAIL: cao-ctl cleanup check is not CLEAN (last line: $last)" >&2
                    rc=1
                fi
            else
                log "ok: cao-ctl cleanup check reports CLEAN"
            fi
        else
            echo "[agent37_repeat_runner] CLEANUP_FAIL: cao-ctl cleanup check failed" >&2
            rc=1
        fi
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
    LOCAL_MD5="$(git -C "$REPO_ROOT" show "${PIN}:memdio-rs/bench/run_bench.py" | md5_stdin)" \
        || die "could not compute run_bench.py md5 (need md5 or md5sum on PATH)"
    [ "$LOCAL_MD5" = "$HARNESS_MD5" ] \
        || die "run_bench.py md5 $LOCAL_MD5 != frozen $HARNESS_MD5"
    log "pinned commit $PIN ($SRC_LABEL); run_bench.py md5 ok"
else
    PIN="<full-pinned-commit-sha>"
    SRC_LABEL="<resolved rev>"
    printf '+ git -C %q rev-parse --verify %q\n' "$REPO_ROOT" "${REV}^{commit}"
    printf '+ git -C %q cat-file -e %q   # run_repeats.py must exist at the pin\n' "$REPO_ROOT" "${REV}:memdio-rs/bench/run_repeats.py"
    printf '+ git -C %q show %q | md5_stdin   # portable md5/md5sum; must equal %s\n' "$REPO_ROOT" "${REV}:memdio-rs/bench/run_bench.py" "$HARNESS_MD5"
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
# --- Step 3: create (or reuse) the instance; capture the id and track it ------
if [ -n "$INSTANCE_ID" ]; then
    log "reusing provided instance id: $INSTANCE_ID"
    run "$CAO_CTL" track add agent37 "$INSTANCE_ID" "$TRACK_REASON"
    TRACKED=1
else
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '+ python3 %q create --name %q\n' "$A37_PY" "$NAME"
        printf '+ # a37.py prints "201 {json}" on ONE line: split on the first status token,\n'
        printf '+ # take d["id"] (or d.instance.id / d.data.id), then IMMEDIATELY:\n'
        printf '+ %q track add agent37 <instance-id> %q\n' "$CAO_CTL" "$TRACK_REASON"
        INSTANCE_ID="<instance-id>"
    else
        CREATE_OUT="$(python3 "$A37_PY" create --name "$NAME")" \
            || die "a37 create failed (no instance created; nothing to clean up)"
        # Keep the raw response out-of-band so an unparseable id cannot lose the instance.
        TMPBASE="${TMPDIR:-/tmp}"; TMPBASE="${TMPBASE%/}"
        CREATE_EVIDENCE="${TMPBASE}/p4r-create-response.$$.json"
        CREATE_2XX=0
        case "$CREATE_OUT" in 200*|201*) CREATE_2XX=1 ;; esac
        printf '%s\n' "$CREATE_OUT" > "$CREATE_EVIDENCE"
        chmod 600 "$CREATE_EVIDENCE" 2>/dev/null || true
        PARSE_RC=0
        INSTANCE_ID="$(printf '%s\n' "$CREATE_OUT" | python3 -c '
import json, re, sys

raw = sys.stdin.read()
# Real a37.py: print(s, b) => "201 {json}" on one line. Accept a status-only first line too
# (body on the following line) and any whitespace between status and body.
m = re.match(r"\s*(\d{3})\s*(.*)\Z", raw, re.S)
if not m:
    sys.stderr.write("FAIL: create output has no leading HTTP status\n")
    sys.exit(1)
status = int(m.group(1))
body = m.group(2).strip()
if status not in (200, 201):
    sys.stderr.write("FAIL: create HTTP status %d (body: %s)\n" % (status, body[:300]))
    sys.exit(1)
try:
    d = json.loads(body) if body else {}
except json.JSONDecodeError as e:
    sys.stderr.write("FAIL: create body is not JSON: %s\n" % e)
    sys.exit(4)
if not isinstance(d, dict):
    sys.stderr.write("FAIL: create body is not a JSON object\n")
    sys.exit(4)
cands = [d.get("id")]
inst = d.get("instance")
if isinstance(inst, dict):
    cands += [inst.get("id"), inst.get("instance_id")]
data = d.get("data")
if isinstance(data, dict):
    cands += [data.get("id"), data.get("instance_id")]
cands += [d.get("instance_id"), d.get("uuid")]
for c in cands:
    if isinstance(c, str) and c.strip():
        sys.stdout.write(c.strip() + "\n")
        sys.exit(0)
sys.stderr.write("FAIL: create 2xx response has no instance id\n")
sys.exit(4)
' 2>"$L_TMP/create-parse.err")" || PARSE_RC=$?
        if [ "$PARSE_RC" -ne 0 ]; then
            if [ -s "$L_TMP/create-parse.err" ]; then
                sed -n '1,5p' "$L_TMP/create-parse.err" >&2
            fi
            if [ "$PARSE_RC" -eq 4 ] || [ "$CREATE_2XX" -eq 1 ]; then
                # The POST succeeded, so an instance exists; without an id we cannot delete it.
                CREATED=1
                die "create returned HTTP 2xx but no instance id was parsed; raw response kept at $CREATE_EVIDENCE — run 'a37.py list' and delete that instance by id"
            fi
            rm -f "$CREATE_EVIDENCE"
            die "a37 create did not return a usable instance (see FAIL above)"
        fi
        CREATED=1
        rm -f "$CREATE_EVIDENCE" "$L_TMP/create-parse.err"
        log "created instance $INSTANCE_ID (name=$NAME)"
        if ! "$CAO_CTL" track add agent37 "$INSTANCE_ID" "$TRACK_REASON"; then
            die "cao-ctl track add failed for $INSTANCE_ID; aborting — the EXIT trap deletes the instance"
        fi
        TRACKED=1
    fi
fi
# --- Step 4: wait until running ----------------------------------------------
if [ "$DRY_RUN" -eq 1 ]; then
    printf '+ # poll: python3 %q get %q until the JSON reports "status": "running" (sleep 5)\n' "$A37_PY" "$INSTANCE_ID"
else
    waited=0
    while :; do
        GET_OUT="$(python3 "$A37_PY" get "$INSTANCE_ID")" \
            || die "a37 get failed while waiting for instance $INSTANCE_ID"
        # No pipe into grep/head: avoid the `set -o pipefail` SIGPIPE hazard entirely.
        if [[ "$GET_OUT" =~ \"status\"[[:space:]]*:[[:space:]]*\"running\" ]]; then
            break
        fi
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
# Own output dir per workload (protocol §7.0 Decision A): the short aggregate is never
# overwritten by the long cell; both live under results/<workload>/.
nohup bash -c '
  cd $R_WORK
  $R_VENV/bin/python memdio-rs/bench/run_repeats.py \\
    --host a37 --workload $wl --rounds $ROUNDS --seed auto \\
    --gate-dir docs/releases/phase0 \\
    --workdir \"\$PWD\" \\
    --attestation \"\$PWD/.bench-host-ok.json\" \\
    --out \"\$PWD/results/$wl\"
  echo \$? > $R_LOGS/repeats-a37-$wl.rc
' > '$R_LOGS/repeats-a37-$wl.log' 2>&1 &
echo \$! > '$R_LOGS/repeats-a37-$wl.pid'
echo \"launched $wl pid=\$(cat '$R_LOGS/repeats-a37-$wl.pid')\""
}
wait_cell() {
    local wl="$1" waited=0 state
    while :; do
        state="$(aexec "L='$R_LOGS'; if [ -f \"\$L/repeats-a37-$wl.rc\" ]; then echo DONE:\$(cat \"\$L/repeats-a37-$wl.rc\"); elif kill -0 \"\$(cat \"\$L/repeats-a37-$wl.pid\")\" 2>/dev/null; then echo RUNNING; else echo GONE_NO_RC; fi")"
        case "$state" in
            DONE:*) log "$wl finished rc=${state#DONE:}"; return 0 ;;
            RUNNING) ;;
            GONE_NO_RC) die "$wl process vanished without writing its exit code" ;;
            *) die "unexpected poll response: $state" ;;
        esac
        [ "$waited" -lt "$TIMEOUT_S" ] || die "$wl exceeded PHASE4_TIMEOUT=${TIMEOUT_S}s"
        # Interruptible sleep: a TERM/INT during the wait must reach the cleanup trap promptly.
        sleep 120 & wait $! || true
        waited=$((waited + 120))
    done
}
if [ "$DRY_RUN" -eq 1 ]; then
    for wl in short long; do
        [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
        run_cell "$wl"
        printf '+ # poll: kill -0 <pid> until %s/repeats-a37-%s.rc appears (timeout %ss)\n' "$R_LOGS" "$wl" "$TIMEOUT_S"
        printf '+ # then gate results/%s/postfix-parity-%s.json (status COMPLETE, accuracy PASS,\n' "$wl" "$HOST_ALIAS"
        printf '+ #   decode_errors_total 0, wrong_fraction_max <= tolerance, rounds_valid == requested)\n'
        printf '+ # and completeness: %s timing JSONs + parity + summary + MANIFEST\n' "$ROUNDS"
    done
else
    for wl in short long; do
        [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
        run_cell "$wl"
        wait_cell "$wl"
        # B3: a parity-FAIL or incomplete cell aborts non-zero before the next cell.
        parity_check_remote "$wl"
        log "parity+completeness PASS for a37/$wl"
    done
fi
# --- Step 9: bundle + pull artifacts (fail closed on missing artefacts) -------
# Each selected cell must have written its OWN aggregate under results/<workload>/
# (protocol §7.0 Decision A); a missing one aborts before anything is pulled.
CELL_CHECKS=""
for wl in short long; do
    [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
    CELL_CHECKS="$CELL_CHECKS
[ -f results/$wl/postfix-parity-a37.json ] || { echo 'FAIL: results/$wl aggregate missing'; exit 2; }"
done
aexec "set -eu
cd '$R_WORK'
[ \"\$(git rev-parse HEAD)\" = '$PIN' ] || { echo 'FAIL: HEAD moved before bundling'; exit 2; }
[ -d results ] || { echo 'FAIL: results dir missing'; exit 2; }$CELL_CHECKS
[ -f .bench-host-ok.json ] || { echo 'FAIL: attestation missing'; exit 2; }
rm -f '$R_BUNDLE'
tar -czf '$R_BUNDLE' results .bench-host-ok.json
sha256sum '$R_BUNDLE'
wc -c < '$R_BUNDLE'"
if [ "$DRY_RUN" -eq 0 ]; then
    REMOTE_BUNDLE_SHA="$(aexec "sha256sum '$R_BUNDLE' | awk '{print \$1}'")"
    REMOTE_BUNDLE_SHA="$(printf '%s' "$REMOTE_BUNDLE_SHA" | tr -d '[:space:]')"
    [ -n "$REMOTE_BUNDLE_SHA" ] || die "could not read remote bundle sha256"
    # Never overwrite prior evidence: refuse a non-empty destination.
    if [ -d "$PULL_DIR" ] && [ -n "$(ls -A "$PULL_DIR" 2>/dev/null)" ]; then
        die "pull dir already exists and is non-empty: $PULL_DIR (refusing to overwrite prior evidence; pass a fresh --pull-dir)"
    fi
    run mkdir -p "$PULL_DIR"
    apull "$R_BUNDLE" "$L_BUNDLE" "$REMOTE_BUNDLE_SHA"
    LOCAL_SHA="$(shasum -a 256 "$L_BUNDLE" | awk '{print $1}')"
    [ "$LOCAL_SHA" = "$REMOTE_BUNDLE_SHA" ] \
        || die "pull hash mismatch: remote=$REMOTE_BUNDLE_SHA local=$LOCAL_SHA"
    run tar -xzf "$L_BUNDLE" -C "$PULL_DIR"
    run shasum -a 256 "$L_BUNDLE"
    [ -d "$PULL_DIR/results" ] || die "pulled bundle has no results/ (missing artefacts)"
    for wl in short long; do
        [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
        [ -f "$PULL_DIR/results/$wl/postfix-parity-a37.json" ] \
            || die "pulled bundle missing results/$wl/postfix-parity-a37.json (missing artefacts)"
        # Re-run the same parity + completeness gate on the pulled copy (defence in depth).
        parity_check_local "$PULL_DIR/results/$wl/postfix-parity-a37.json" "$wl" \
            || die "pulled parity/completeness gate failed for $wl (artifacts kept in $PULL_DIR)"
        log "pulled parity+completeness PASS for a37/$wl"
    done
    [ -f "$PULL_DIR/.bench-host-ok.json" ] || die "pulled bundle has no attestation (missing artefacts)"
    log "artifacts pulled to $PULL_DIR (bundle sha256=$LOCAL_SHA)"
else
    printf '+ python3 %q %q %q > %q\n' "$PULL_A37_PY" "$INSTANCE_ID" "$R_BUNDLE" "$L_BUNDLE"
    printf '+ shasum -a 256 %q  # must equal the remote digest\n' "$L_BUNDLE"
    printf '+ mkdir -p %q\n' "$PULL_DIR"
    printf '+ tar -xzf %q -C %q\n' "$L_BUNDLE" "$PULL_DIR"
    printf '+ # verify %q/results/<workload>/postfix-parity-a37.json for each selected cell and\n' "$PULL_DIR"
    printf '+ # %q/.bench-host-ok.json exist, then re-run the parity+completeness gate (fail closed)\n' "$PULL_DIR"
fi
# --- Step 10: report; the EXIT trap deletes the instance and all scratch ------
if [ "$DRY_RUN" -eq 1 ]; then
    printf '+ python3 %q delete %q\n' "$A37_PY" "$INSTANCE_ID"
    printf '+ python3 %q get %q   # must return 404 (fail closed otherwise)\n' "$A37_PY" "$INSTANCE_ID"
    printf '+ %q track done agent37 %q\n' "$CAO_CTL" "$INSTANCE_ID"
    printf '+ # EXIT trap: stop any surviving run_bench/run_repeats, verify, then rm -rf %s %s %s %s %s (host) and %s (local)\n' \
        "$R_INBOX" "$R_WORK" "$R_VENV" "$R_LOGS" "$R_BUNDLE" "$L_TMP"
    printf '+ %q cleanup check   # must report CLEAN (fail closed otherwise)\n' "$CAO_CTL"
    log "DRY RUN complete — no commands were executed, no instance created, no API contacted"
    exit 0
fi
RC=0
for wl in short long; do
    [ "$WORKLOAD" = "both" ] || [ "$WORKLOAD" = "$wl" ] || continue
    r="$(aexec "cat '$R_LOGS/repeats-a37-$wl.rc' 2>/dev/null || echo MISSING")"
    r="$(printf '%s' "$r" | tr -d '[:space:]')"
    log "cell a37/$wl harness rc=${r:-MISSING}"
    case "${r:-MISSING}" in
        MISSING) RC=1 ;;
        0) ;;
        *) RC="$r" ;;
    esac
done
log "artifacts in $PULL_DIR; parity/completeness passed; instance deletion + /tmp scratch removal + cao-ctl cleanup check happen in the EXIT trap"
exit "$RC"

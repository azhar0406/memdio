#!/usr/bin/env bash
# test_mac_runner_refusals.sh — hermetic refusal tests for the hardened Phase 4 Mac runner.
#
# Target: memdio-rs/bench/mac_repeat_runner.sh
#
# Guarantees: NO network and NO host contact.
#   * Every refusal that must happen "before any network" is exercised either in real mode at a
#     gate that precedes all remote I/O (URL validation, authorization), or in --dry-run mode
#     (wheel checks), which by construction executes nothing and contacts no host.
#   * A PATH sentinel is installed for ssh/scp/curl/wget/nc/telnet: each stub records the call and
#     exits non-zero. After every case we assert the sentinel is empty, proving the runner never
#     invoked a network tool. If any case trips the sentinel it FAILS.
#
# Cases (task 20261212-phase4):
#   1. hostile PHASE4_REPO_URL rejected            (real mode, URL gate precedes auth + network)
#   2. token-bearing URL rejected                  (real mode, URL gate; both userinfo and @ forms)
#   3. wrong wheel sha256 rejected before network  (--dry-run; sha256 gate reached, zero I/O)
#   4. missing wheel dir rejected                  (--dry-run; "no wheels" gate, zero I/O)
#   5. PHASE4_AUTHORIZED missing rejected          (real mode, fail-closed auth gate, pre-network)
#   6. dry-run accepted                            (--dry-run exits 0, "no host contacted")
#
# Ordering note (observation, not a failure): in REAL mode the runner issues its first remote
# `mkdir` (rrun) before the local wheel sha256 verification. The "before any network" wheel
# guarantee is therefore demonstrated here in --dry-run, which performs no I/O at all. See
# .cao-tasks/20261212-phase4/runner-refusal-tests.md for the full write-up.
#
# Exit: 0 if all cases pass, 1 otherwise.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
RUNNER="${REPO_ROOT}/memdio-rs/bench/mac_repeat_runner.sh"

if [ ! -f "$RUNNER" ]; then
    printf 'FATAL: runner not found at %s\n' "$RUNNER" >&2
    exit 1
fi

WORK="$(mktemp -d "${TMPDIR:-/tmp}/p4r-refusal-tests.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT

# --- Network sentinel: stub every network tool so any invocation is recorded and fails. --------
STUB_DIR="$WORK/bin"
mkdir -p "$STUB_DIR"
SENTINEL="$WORK/network-calls.log"
: > "$SENTINEL"
for t in ssh scp curl wget nc telnet; do
    cat > "$STUB_DIR/$t" <<STUB
#!/usr/bin/env bash
printf '%s %s\n' "$t" "\$*" >> "$SENTINEL"
exit 97
STUB
    chmod +x "$STUB_DIR/$t"
done
export PATH="$STUB_DIR:$PATH"

# --- Wheel fixtures ---------------------------------------------------------------------------
# A native-named wheel with WRONG content (its sha256 cannot match the pinned digest).
BAD_WHEEL_DIR="$WORK/bad-wheel-dir"
mkdir -p "$BAD_WHEEL_DIR"
printf 'this is not the frozen memdio_rs native wheel\n' \
    > "$BAD_WHEEL_DIR/memdio_rs-0.0.0-macosx_11_0_arm64.whl"
# A wheel dir that does not exist at all.
MISSING_WHEEL_DIR="$WORK/no-such-wheel-dir"

# --- Clean environment helper: drop every PHASE4_* / ENV_TOKEN so each case is deterministic. ---
clean_env() {
    env -u PHASE4_AUTHORIZED -u PHASE4_REPO_URL -u PHASE4_WHEEL_DIR -u PHASE4_REV \
        -u PHASE4_HOST -u PHASE4_PULL_DIR -u PHASE4_TIMEOUT -u PHASE4_HELPER_DIR \
        -u ENV_TOKEN \
        PHASE4_PULL_DIR="$WORK/artifacts" \
        "$@"
}

PASS=0
FAIL=0

# run_case NAME EXPECTED_RC EXPECTED_SUBSTRING -- <full command...>
# Runs the command, captures combined output, then asserts rc, substring, and empty sentinel.
run_case() {
    local name="$1" want_rc="$2" want_substr="$3"
    shift 3
    [ "${1:-}" = "--" ] && shift

    : > "$SENTINEL"
    local out="$WORK/$name.out" rc=0
    "$@" > "$out" 2>&1 || rc=$?

    local net=0
    [ -s "$SENTINEL" ] && net=1

    local ok=1
    [ "$rc" -eq "$want_rc" ] || ok=0
    if [ -n "$want_substr" ]; then
        grep -qF -- "$want_substr" "$out" || ok=0
    fi
    [ "$net" -eq 0 ] || ok=0

    if [ "$ok" -eq 1 ]; then
        PASS=$((PASS + 1))
        local evidence
        evidence="$(grep -F -- "$want_substr" "$out" | head -n 1)"
        printf 'PASS  %-28s rc=%s  no-network  | %s\n' "$name" "$rc" "$evidence"
    else
        FAIL=$((FAIL + 1))
        printf 'FAIL  %-28s rc=%s (want %s)  network_calls=%s  substr=%q\n' \
            "$name" "$rc" "$want_rc" "$net" "$want_substr"
        sed 's/^/      | /' "$out"
        if [ "$net" -ne 0 ]; then
            printf '      !! network sentinel tripped:\n'
            sed 's/^/      !! /' "$SENTINEL"
        fi
    fi
}

printf '== mac_repeat_runner refusal tests (hermetic: no network, no host contact) ==\n'
printf 'runner: %s\n\n' "$RUNNER"

# 1. Hostile PHASE4_REPO_URL (shell metacharacters) — refused at the URL gate, before auth/network.
run_case "hostile_repo_url" 1 "invalid REPO_URL" -- \
    clean_env PHASE4_REPO_URL='https://github.com/a/b.git; rm -rf /' \
    bash "$RUNNER" --rev HEAD

# 2a. Token-bearing URL (realistic userinfo form) — refused at the URL gate.
run_case "token_url_userinfo" 1 "invalid REPO_URL" -- \
    clean_env PHASE4_REPO_URL='https://ghp_faketoken123@github.com/azhar0406/memdio.git' \
    bash "$RUNNER" --rev HEAD

# 2b. Token-bearing URL that still starts with https://github.com/ — hits the embedded '@' guard.
run_case "token_url_at_guard" 1 "embedded credentials" -- \
    clean_env PHASE4_REPO_URL='https://github.com/azhar0406:ghp_faketoken@github.com/azhar0406/memdio.git' \
    bash "$RUNNER" --rev HEAD

# 3. Wrong wheel sha256 — refused at the local pin gate; --dry-run keeps it pre-network/zero-I/O.
run_case "wrong_wheel_sha256" 1 "!= pinned" -- \
    clean_env PHASE4_WHEEL_DIR="$BAD_WHEEL_DIR" \
    bash "$RUNNER" --dry-run --rev HEAD

# 4. Missing wheel dir — refused ("no wheels in PHASE4_WHEEL_DIR"); --dry-run, zero I/O.
run_case "missing_wheel_dir" 1 "no wheels in PHASE4_WHEEL_DIR" -- \
    clean_env PHASE4_WHEEL_DIR="$MISSING_WHEEL_DIR" \
    bash "$RUNNER" --dry-run --rev HEAD

# 5. PHASE4_AUTHORIZED missing — real mode fails closed at the auth gate, before any network.
run_case "missing_authorization" 1 "PHASE4_AUTHORIZED is not 1" -- \
    clean_env bash "$RUNNER" --rev HEAD

# 6. Dry-run accepted — exits 0 and explicitly reports no host contacted.
run_case "dry_run_accepted" 0 "no host contacted" -- \
    clean_env bash "$RUNNER" --dry-run --rev HEAD

printf '\n== summary: %s passed, %s failed ==\n' "$PASS" "$FAIL"
if [ "$FAIL" -ne 0 ]; then
    exit 1
fi
exit 0
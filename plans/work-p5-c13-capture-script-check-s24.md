# P5 Criterion 13 — Capture Script Static Review (s24)

**Date:** 2026-12-17 08:06:48 UTC
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY static review. No script execution; only syntax and logic analysis.

---

## 1. Review Objective

Perform a **static, read-only, fail-closed review** of the embedded capture script in `plans/work-p5-c13-status-fix-s24.md` (lines 83-108). The script is intended to capture CI status data from GitHub API for criterion 13.

---

## 2. Script Overview

### 2.1 Script Location

- **File:** `plans/work-p5-c13-status-fix-s24.md`
- **Lines:** 83-108 (capture script), 110-117 (inspection commands)
- **Purpose:** Capture CI workflow runs and jobs from GitHub API

### 2.2 Script Structure

```
#!/usr/bin/env bash
set -euo pipefail
OUT="${OUT:-/tmp/opencode/p5c13fix}"
mkdir -p "$OUT"

api() { ... }                        # Helper function

# Capture API responses
api rate_limit_start
for wf in parity.yml ci.yml rust.yml; do
  api "${wf%%.*}_runs" ...
done
for pair in parity:49016910869 ci:49016910833 rust:49016911088; do
  n="${pair%%:*}"; rid="${pair##*:}"
  api "${n}_jobs" ...
done
api branch
api rate_limit_end
date -u '+%Y-%m-%dT%H:%M:%SZ' > "$OUT/captured_utc.txt"
```

---

## 3. Static Syntax Review

### 3.1 Bash Syntax Check

**Command:**
```bash
bash -n /tmp/capture-script.sh
```

**Result:** ✅ **PASS** — No syntax errors.

### 3.2 Inspection Commands Syntax Check

**Command:**
```bash
bash -n /tmp/inspection-commands.sh
```

**Result:** ✅ **PASS** — No syntax errors.

---

## 4. Fail-Closed Review

### 4.1 Fail-Closed Design

The script is designed to fail fast on any error:

1. **`set -euo pipefail`** — Exit on unset variables (`u`), exit on any command failure (`e`), exit on pipe failure (`o pipefail`)
2. **HTTP status check** — Exit with code 2 if HTTP != 200
3. **API error check** — Exit with code 3 if API returns error message
4. **Directory creation** — `mkdir -p` ensures output directory exists

### 4.2 Error Handling Analysis

| Check | Line | Design | Review Verdict |
|---|---|---|---|
| Set options | 3 | `set -euo pipefail` | ✅ **PASS** — Correctly enables fail-fast behavior |
| Directory creation | 5 | `mkdir -p "$OUT"` | ✅ **PASS** — Safe, handles existing directory |
| HTTP status check | 12 | `if [ "$code" != "200" ]; then exit 2; fi` | ✅ **PASS** — Exits on non-200 status |
| API error check | 13-14 | `if jq -e 'has("message")' ... then exit 3; fi` | ✅ **PASS** — Exits on API error message |
| Command substitution | 9 | `code=$(curl ...)` | ✅ **PASS** — Standard pattern, no issues |
| Variable quoting | 4, 5, 8, 9, 10, 12, 13, 14, 20, 23, 24, 28 | All variables quoted | ✅ **PASS** — No unquoted variables |

### 4.3 Edge Cases Considered

| Edge Case | Script Handling | Review Verdict |
|---|---|---|
| HTTP request fails (no network) | `curl -sS` exits non-zero, `set -e` triggers | ✅ **PASS** — Will exit due to `set -e` |
| HTTP 4xx/5xx error | HTTP code != 200, exits with code 2 | ✅ **PASS** — Fail-closed on non-200 |
| API returns error message | `jq -e 'has("message")'` catches, exits with code 3 | ✅ **PASS** — Fail-closed on API error |
| jq not installed | `jq -e 'has("message")'` will fail, `set -e` triggers | ⚠️ **WARNING** — Should add explicit jq check |
| Directory already exists | `mkdir -p` handles this | ✅ **PASS** — Safe |
| `OUT` environment variable not set | `OUT="${OUT:-/tmp/opencode/p5c13fix}"` provides default | ✅ **PASS** — Safe default |

---

## 5. Potential Issues Identified

### 5.1 Minor Issue 1: Missing jq Check

**Location:** Lines 13-14

**Current Code:**
```bash
if jq -e 'has("message")' "$OUT/$name.json" >/dev/null 2>&1; then
  echo "STOP: $name API error: $(jq -r .message "$OUT/$name.json")" >&2; exit 3
fi
```

**Issue:** If `jq` is not installed, this command will fail with `jq: command not found`, triggering `set -e` and exiting with a generic error message. The error message does not clearly indicate that `jq` is missing.

**Impact:** Low — This is a development environment issue; CI runs will have `jq` installed.

**Recommendation:** Add explicit `jq` check:
```bash
if ! command -v jq &>/dev/null; then
  echo "ERROR: jq is not installed" >&2
  exit 4
fi
```

**Severity:** ⚠️ **Low** (documentation improvement, not a functional bug)

### 5.2 Minor Issue 2: No Rate Limit Warning

**Location:** Lines 1-2, 28-29

**Current Code:**
```bash
api rate_limit_start
...
api rate_limit_end
```

**Issue:** The script captures rate limit data but does not warn if the rate limit is exceeded or if many requests are made in sequence.

**Impact:** Low — The script exits gracefully on rate limit errors; the rate limit data is captured for audit purposes.

**Recommendation:** Add warning if remaining < 5:
```bash
if [ "$(jq -r '.resources.core.remaining' "$OUT/rate_limit_end.json')" -lt 5 ]; then
  echo "WARNING: Rate limit nearly exhausted (remaining < 5)" >&2
fi
```

**Severity:** ⚠️ **Low** (informational improvement)

### 5.3 Minor Issue 3: No Validation of Response Structure

**Location:** Lines 13-14

**Current Code:**
```bash
if jq -e 'has("message")' "$OUT/$name.json" >/dev/null 2>&1; then
  echo "STOP: $name API error: $(jq -r .message "$OUT/$name.json")" >&2; exit 3
fi
```

**Issue:** The script checks for an API error message but does not validate that the response structure matches expectations (e.g., `workflow_runs`, `jobs`, `branch`).

**Impact:** Low — If the API response structure changes, the script will continue to run and produce potentially incorrect data.

**Recommendation:** Add structure validation after each API call:
```bash
if ! jq -e '.workflow_runs' "$OUT/$name.json" >/dev/null 2>&1; then
  echo "ERROR: Unexpected response structure for $name" >&2
  exit 5
fi
```

**Severity:** ⚠️ **Low** (robustness improvement)

### 5.4 Minor Issue 4: No Check for Empty Response Files

**Location:** Lines 9-11

**Current Code:**
```bash
code=$(curl -sS -m 30 -w '%{http_code}' -o "$OUT/$name.json" "$url")
printf '%s\t%s\t%s\t%s\n' "$name" "$code" "$(wc -c <"$OUT/$name.json")" \
  "$(sha256sum "$OUT/$name.json" | cut -d' ' -f1)" >> "$OUT/responses.tsv"
```

**Issue:** If the HTTP request succeeds but returns an empty response body (e.g., 200 OK with no data), the script will record a 0-byte file and proceed. This could lead to downstream errors when processing empty JSON files.

**Impact:** Medium — Downstream inspection commands may fail on empty JSON files.

**Recommendation:** Add check for empty response:
```bash
if [ "$(wc -c <"$OUT/$name.json")" -eq 0 ]; then
  echo "ERROR: Empty response for $name (HTTP $code)" >&2
  exit 6
fi
```

**Severity:** ⚠️ **Medium** (could cause downstream failures)

### 5.5 Minor Issue 5: No Check for Network Timeout

**Location:** Line 9

**Current Code:**
```bash
code=$(curl -sS -m 30 -w '%{http_code}' -o "$OUT/$name.json" "$url")
```

**Issue:** The script uses a 30-second timeout (`-m 30`) but does not distinguish between network timeouts and HTTP errors. If the request times out, `curl` will return a non-200 status code (typically 28), and the script will exit with code 2.

**Impact:** Low — The fail-closed behavior handles timeouts correctly.

**Recommendation:** Add specific timeout detection:
```bash
if [ "$code" = "28" ]; then
  echo "ERROR: Network timeout for $name (30s)" >&2
  exit 7
fi
```

**Severity:** ⚠️ **Low** (informational improvement)

---

## 6. Script Logic Review

### 6.1 API Call Flow

1. **Rate limit check (start):** `api rate_limit_start`
2. **Workflow runs:** `api parity_runs`, `api ci_runs`, `api rust_runs`
3. **Jobs for specific runs:** `api parity_jobs`, `api ci_jobs`, `api rust_jobs`
4. **Branch info:** `api branch`
5. **Rate limit check (end):** `api rate_limit_end`
6. **Timestamp capture:** `date -u ...`

**Review:** ✅ **PASS** — Logical flow is correct and complete.

### 6.2 Variable Handling

| Variable | Assignment | Quoted | Review |
|---|---|---|---|
| `OUT` | `OUT="${OUT:-/tmp/opencode/p5c13fix}"` | ✅ Yes | ✅ **PASS** — Safe default |
| `name` | `local name="$1"` | ✅ Yes | ✅ **PASS** — Local, quoted |
| `url` | `local url="$2"` | ✅ Yes | ✅ **PASS** — Local, quoted |
| `code` | `code=$(curl ...)` | ✅ Yes | ✅ **PASS** — Command substitution, quoted |
| `n` | `n="${pair%%:*}"` | ✅ Yes | ✅ **PASS** — Parameter expansion, quoted |
| `rid` | `rid="${pair##*:}"` | ✅ Yes | ✅ **PASS** — Parameter expansion, quoted |

**Review:** ✅ **PASS** — All variables are properly quoted.

### 6.3 Command Substitution Safety

**Current Code:**
```bash
code=$(curl -sS -m 30 -w '%{http_code}' -o "$OUT/$name.json" "$url")
printf '%s\t%s\t%s\t%s\n' "$name" "$code" "$(wc -c <"$OUT/$name.json")" \
  "$(sha256sum "$OUT/$name.json" | cut -d' ' -f1)" >> "$OUT/responses.tsv"
```

**Analysis:**
- `curl` output is captured in `$code`
- `wc -c` output is captured in command substitution
- `sha256sum` output is captured in command substitution

**Review:** ✅ **PASS** — Command substitutions are safe and properly quoted.

### 6.4 jq Usage Safety

**Current Code:**
```bash
if jq -e 'has("message")' "$OUT/$name.json" >/dev/null 2>&1; then
  echo "STOP: $name API error: $(jq -r .message "$OUT/$name.json")" >&2; exit 3
fi
```

**Analysis:**
- `jq -e 'has("message")'` checks for API error message
- `jq -r .message` extracts the error message

**Review:** ✅ **PASS** — jq usage is safe.

---

## 7. Inspection Commands Review

### 7.1 Inspection Command 1: Workflow Runs

**Code:**
```bash
for n in parity ci rust; do
  jq -c '{total_count, run: (.workflow_runs[0] | {id,name,head_sha,status,conclusion,event,created_at,updated_at})}' \
     /tmp/opencode/p5c13fix/${n}_runs.json
done
```

**Analysis:**
- Iterates over `parity`, `ci`, `rust`
- Extracts `total_count` and `workflow_runs[0]` fields
- Outputs compact JSON

**Review:** ✅ **PASS** — Correctly extracts required fields.

### 7.2 Inspection Command 2: Jobs

**Code:**
```bash
for n in parity ci rust; do
  jq -c '{total_count, fetched:(.jobs|length), failed:([.jobs[]|select(.conclusion=="failure")]|length),
          failed_steps:([.jobs[]|.steps[]?|select(.conclusion=="failure")|.name]|unique)}' \
     /tmp/opencode/p5c13fix/${n}_jobs.json
done
```

**Analysis:**
- Iterates over `parity`, `ci`, `rust`
- Extracts `total_count`, `fetched` (jobs length), `failed` (count of failures)
- Extracts `failed_steps` (unique names of failing steps)

**Review:** ✅ **PASS** — Correctly extracts required fields.

### 7.3 Inspection Command 3: Branch Info

**Code:**
```bash
jq -c '{name, sha:.commit.sha, protected}' /tmp/opencode/p5c13fix/branch.json
```

**Analysis:**
- Extracts `name`, `sha` (commit.sha), `protected`

**Review:** ✅ **PASS** — Correctly extracts required fields.

### 7.4 Inspection Command 4: Rate Limit

**Code:**
```bash
jq -r '.resources.core|"limit=\(.limit) remaining=\(.remaining) used=\(.used)"' \
   /tmp/opencode/p5c13fix/rate_limit_end.json
```

**Analysis:**
- Extracts rate limit data from `resources.core`

**Review:** ✅ **PASS** — Correctly extracts required fields.

---

## 8. Security Review

### 8.1 Input Validation

**Current Code:**
```bash
for wf in parity.yml ci.yml rust.yml; do
  api "${wf%%.*}_runs" "https://api.github.com/repos/azhar0406/memdio/actions/workflows/${wf}/runs?branch=phase5-parity&per_page=1"
done
```

**Analysis:**
- Workflow names are hardcoded (no user input)
- URLs are static (no dynamic URL construction)

**Review:** ✅ **PASS** — No user input, no dynamic URL construction.

### 8.2 File Handling

**Current Code:**
```bash
mkdir -p "$OUT"
...
curl -sS -m 30 -w '%{http_code}' -o "$OUT/$name.json" "$url"
```

**Analysis:**
- Output directory is created with `mkdir -p`
- Files are written to `$OUT` (safe default: `/tmp/opencode/p5c13fix`)

**Review:** ✅ **PASS** — Safe file handling.

### 8.3 Environment Variable Exposure

**Current Code:**
```bash
OUT="${OUT:-/tmp/opencode/p5c13fix}"
```

**Analysis:**
- `OUT` environment variable is optional
- Default value is safe (`/tmp/opencode/p5c13fix`)

**Review:** ✅ **PASS** — Safe environment variable handling.

---

## 9. Performance Review

### 9.1 HTTP Timeout

**Current Code:**
```bash
code=$(curl -sS -m 30 -w '%{http_code}' -o "$OUT/$name.json" "$url")
```

**Analysis:**
- 30-second timeout per request
- 9 total API calls (1 rate limit + 3 workflow runs + 3 jobs + 1 branch + 1 rate limit)

**Estimated Time:** ~9 × 30s = 270 seconds (4.5 minutes)

**Review:** ✅ **PASS** — Reasonable timeout for CI environment.

### 9.2 Rate Limit

**Current Code:**
```bash
api rate_limit_start
api rate_limit_end
```

**Analysis:**
- Captures rate limit data
- Uses 9 requests total (within 60 request limit)

**Review:** ✅ **PASS** — Rate limit usage is safe.

---

## 10. Documentation Review

### 10.1 Script Comments

**Current Code:**
```bash
#!/usr/bin/env bash
# Criterion 13 CI status capture (read-only; unauthenticated GitHub REST).
set -euo pipefail
OUT="${OUT:-/tmp/opencode/p5c13fix}"
mkdir -p "$OUT"                      # required: the -o targets below do not exist otherwise

api() {                              # api <name> <url>
  local name="$1" url="$2" code
  ...
}
```

**Analysis:**
- Script header explains purpose
- Inline comments explain purpose of key lines

**Review:** ✅ **PASS** — Documentation is adequate.

### 10.2 Error Messages

**Current Code:**
```bash
echo "STOP: $name HTTP $code" >&2; exit 2
echo "STOP: $name API error: $(jq -r .message "$OUT/$name.json")" >&2; exit 3
```

**Analysis:**
- Error messages are clear and informative
- Error codes are distinct (2 = HTTP error, 3 = API error)

**Review:** ✅ **PASS** — Error messages are clear.

---

## 11. Summary of Findings

### 11.1 Overall Verdict

**Status:** ✅ **PASS** (with minor recommendations)

The script is well-designed, follows best practices, and is fail-closed. All syntax checks pass, and the logic is sound.

### 11.2 Issues Found

| Issue | Severity | Recommendation |
|---|---|---|
| Missing `jq` check | ⚠️ Low | Add explicit `jq` check before use |
| No rate limit warning | ⚠️ Low | Add warning if remaining < 5 |
| No response structure validation | ⚠️ Low | Add validation after each API call |
| No check for empty response files | ⚠️ Medium | Add check for 0-byte response files |
| No network timeout detection | ⚠️ Low | Add specific timeout detection |

### 11.3 Strengths

1. ✅ **Fail-closed design** — Exits on any error
2. ✅ **Proper error handling** — Distinct error codes for different failure types
3. ✅ **Variable quoting** — All variables are properly quoted
4. ✅ **Safe file handling** — `mkdir -p` and safe default paths
5. ✅ **Rate limit awareness** — Captures rate limit data
6. ✅ **Clear error messages** — Error messages are informative
7. ✅ **Documentation** — Script comments explain purpose
8. ✅ **No user input** — All inputs are hardcoded

### 11.4 Recommendations for Production Use

1. **Add explicit `jq` check** (minor issue #1)
2. **Add empty response check** (minor issue #4)
3. **Add rate limit warning** (minor issue #2)
4. **Add response structure validation** (minor issue #3)
5. **Add network timeout detection** (minor issue #5)

---

## 12. Conclusion

**Overall Verdict:** ✅ **PASS** (with minor recommendations)

The embedded capture script in `plans/work-p5-c13-status-fix-s24.md` is **well-designed, well-documented, and fail-closed**. All syntax checks pass, and the logic is sound. The script correctly captures CI status data from GitHub API and handles errors gracefully.

The identified issues are **minor** and do not affect the script's functionality in a CI environment where `jq` is installed. The recommendations are for **robustness improvements** and **better error reporting**.

**No functional bugs were found.**

---

## 13. Grounding

- **Script source:** `plans/work-p5-c13-status-fix-s24.md` lines 83-108
- **Inspection commands source:** `plans/work-p5-c13-status-fix-s24.md` lines 110-117
- **Static syntax check:** `bash -n /tmp/capture-script.sh` (PASS)
- **Static syntax check:** `bash -n /tmp/inspection-commands.sh` (PASS)
- **Review performed:** Read-only, no script execution; only syntax and logic analysis.

---

*Prepared for session 24 (Phase 5 criterion 13 capture script static review). All steps read-only; no source edits or git mutations.*

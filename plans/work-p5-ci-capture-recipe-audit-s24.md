# Phase 5 CI Capture Recipe Audit (s24)

**Review Date:** 2026-12-17
**Recipe:** `plans/phase5-ci-capture-recipe.md`
**Workflow:** `.github/workflows/parity.yml`
**Phase 5 Results:** `phase5-results/` directory

## Executive Summary

The recipe and workflow are largely aligned, but there is **one critical mismatch** in job name formatting that will cause the recipe's validation to fail even when all jobs complete successfully.

## Detailed Findings

### 1. Job Name Format Mismatch ⚠️ CRITICAL

**Recipe Expectation (L139):**
```bash
pat = re.compile(r"^(ubuntu-latest\|macos-latest) py3\.(11|12|13|14) rust=[01]$")
```
Uses pipe separator (`\|`) between components.

**Workflow Reality (L29-30):**
```yaml
name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}
```
Uses space separator (` `) between components.

**Impact:**
- Recipe expects: `ubuntu-latest|py3.11 rust=0`
- Workflow produces: `ubuntu-latest py3.11 rust=0`

The regex pattern will **not match** the actual job names, causing Step 4 validation to fail with:
```
FAIL: malformed job names: [...]
```

**Evidence from Recipe L234-246:**
The recipe's live-API validation confirms the actual job names use spaces:
> "names exactly matching the matrix, e.g. `ubuntu-latest py3.11 rust=0` … `macos-latest py3.14 rust=1`"

This indicates the recipe author was aware of the space separator but incorrectly documented it as pipe-separated.

### 2. Matrix Configuration Alignment ✅

Both files agree on the 16-cell matrix:

| Component | Recipe | Workflow | Match |
|-----------|--------|----------|-------|
| OS | `ubuntu-latest, macos-latest` | `os: [ubuntu-latest, macos-latest]` | ✅ |
| Python | `3.11, 3.12, 3.13, 3.14` | `python-version: ["3.11","3.12","3.13","3.14"]` | ✅ |
| Rust | `0, 1` | `rust: ["0","1"]` | ✅ |
| Total Jobs | 16 | 16 | ✅ |

### 3. Workflow Structure Alignment ✅

**Recipe's understanding of the workflow:**
- File: `parity.yml` (L38)
- Branch: `phase5-parity` (L39)
- Job count: 16 (L40)
- Job name format documented (L41-45)

**Workflow structure:**
- File: `parity.yml` (confirmed)
- Matrix matches recipe's expectations
- 4 steps per job (Rust-byte-parity, Parity pytest, Native-required gate, Upload artifacts)

### 4. API Endpoint Alignment ✅

All API endpoints match:

| Step | Recipe Endpoint | Workflow Context |
|------|-----------------|------------------|
| Step 1 (runs list) | `GET /repos/.../workflows/parity.yml/runs?branch=phase5-parity` | Exists and works |
| Step 3 (jobs list) | `GET /repos/.../actions/runs/<id>/jobs?per_page=100` | Exists and works |
| Step 0 (rate limit) | `GET /rate_limit` | Standard endpoint |

### 5. Validation Criteria Alignment ✅

Both files expect:
- All 16 jobs to complete
- All jobs to have `conclusion == "success"`
- Job names to match the matrix pattern
- Run to be on branch `phase5-parity`

## Mismatch Summary

| Category | Issue | Severity | Line Reference |
|----------|-------|----------|----------------|
| Job name format | Pipe separator (`\|`) vs space (` `) in regex | 🔴 Critical | Recipe L139 |
| Job name format | Documented in table L41 as pipe-separated | 🟠 High | Recipe L41-45 |
| Job name format | Live-API validation L244 shows space separator | 🟠 High | Recipe L244 |

## Recommendations

1. **Fix Recipe Regex (L139):**
   Change from:
   ```python
   pat = re.compile(r"^(ubuntu-latest\|macos-latest) py3\.(11|12|13|14) rust=[01]$")
   ```
   To:
   ```python
   pat = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$")
   ```

2. **Update Documentation (L41):**
   Change "Job-name format" to match the actual format:
   ```
   Job-name format | `ubuntu-latest py3.11|3.12|3.13|3.14 rust=0|1`
   ```

3. **No Workflow Changes Needed:** The workflow is correct as-is.

## Conclusion

The recipe is **functionally incorrect** due to the job name format mismatch. Even when all 16 jobs complete successfully, the recipe will fail at Step 4 validation because the regex pattern does not match the actual job names produced by the workflow.

**Status:** FAILED (mismatch exists)
**Action Required:** Fix the regex pattern and documentation in the recipe file.

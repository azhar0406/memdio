# Phase 2 Plan: Restore Python CI to Green

## Root Cause Analysis

### 1. Missing Dependency Declarations

**Evidence**: 
- `pyproject.toml` lines 52-53: `python-dotenv>=1.0.0` only in `benchmark` group
- `pyproject.toml` lines 37-39: `openai>=1.0.0` only in `llm` group  
- `pyproject.toml` lines 43-49: `dev` group contains pytest but NOT `python-dotenv` or `openai`
- `backlog.md` line 26: CI failure due to missing `dotenv`/`openai`

**Root Cause**: The CI workflow (`.github/workflows/ci.yml` line 24) installs `.[search,dev]` dependencies, but tests requiring `python-dotenv` and `openai` fail because these packages are in separate optional groups.

### 2. Server.list_tools API Break

**Evidence**:
- `tests/test_mcp_server.py` lines 3, 19-20: Tests import and use `list_tools()` from `memdio.mcp.server`
- `memdio/mcp/server.py` line 46: Uses `@server.list_tools()` decorator
- `backlog.md` line 26, `phase-plan.md` line 103: `Server.list_tools` API break identified

**Root Cause**: The MCP server uses `@server.list_tools()` decorator which appears to be incompatible with the current `mcp>=1.0.0` library version. The MCP library may have changed its decorator API.

### Test Impact Analysis

**Files requiring missing dependencies**:
- `benchmarks/longmemeval/run.py` line 21: `from dotenv import load_dotenv`
- Multiple benchmark files: `openai` import patterns across 8 files
- `tests/test_llm.py` line 22: `test_hosted_openai_compat_requires_key`
- `tests/test_mcp_server.py`: Various MCP server tests

## Fix Plan

### Phase 2a: Dependency Resolution

**Step 1: Add missing dev dependencies**
```python
# Inspect command (planning only):
# pyproject.toml line 43-49 (before edit):
dev = [
    "pytest>=7.0.0",
    "pytest-asyncio>=0.21.0",
    "pytest-cov>=4.0.0",
    "ruff>=0.6.0",
    "mypy>=1.0.0",
]

# pyproject.toml line 43-51 (after edit):
dev = [
    "pytest>=7.0.0",
    "pytest-asyncio>=0.21.0",
    "pytest-cov>=4.0.0",
    "ruff>=0.6.0",
    "mypy>=1.0.0",
    "python-dotenv>=1.0.0",    # Required by benchmarks/longmemeval/run.py:21
    "openai>=1.0.0",            # Required by multiple test files and LLM functionality
]
```

**Step 2: Verify dependency impact**
```python
# Inspection commands:
grep -r "from dotenv import" --include="*.py" .
grep -r "from openai import" --include="*.py" .
grep -r "import.*openai" --include="*.py" .
```

### Phase 2b: MCP Server API Fix

**Step 1: Investigate MCP API changes**
```python
# Inspect command (planning only):
# Check current MCP library API documentation and version compatibility
# Examine the @server.list_tools() decorator usage

# File: memdio/mcp/server.py lines 46-47:
@server.list_tools()
async def list_tools() -> list[Tool]:
    logger.debug("list_tools called")
```

**Step 2: Fix decorator API**
```python
# Hypothesis: @server.list_tools() → @server.list_tools (no parentheses)
# or changes in the Tool type definition

# Fix approaches to investigate:
# Approach A: Remove parentheses 
@server.list_tools
async def list_tools() -> list[Tool]:

# Approach B: Update Tool import and schema
from mcp.types import Tool  # Verify this is correct

# Approach C: Update to newer MCP server API pattern
@server.list_tools
async def list_tools() -> list[Tool]:
    return [Tool(name="store_memory", ...)]  # Verify schema
```

**Step 3: Validate MCP server tests**
```python
# After fix, ensure these tests pass:
# tests/test_mcp_server.py:
# - test_list_tools() (lines 19-26)
# - test_store_and_retrieve() (lines 30-36)
# - All MCP function tests must still work
```

### Phase 2c: CI Matrix Testing

**Step 1: Create comprehensive test runner**
```python
# Test commands to verify fix:
python -m pytest tests/test_mcp_server.py::test_list_tools -v
python -m pytest tests/ -k "test_hosted_openai_compat" -v
python -c "from dotenv import load_dotenv; print('dotenv OK')"
python -c "from openai import OpenAI; print('openai OK')"
```

**Step 2: Run CI simulation**
```python
# Simulate CI environment:
export PYTHONPATH="."
python -m pytest tests/ -v
```

### Phase 2d: Guard Against Regression

**Step 1: Add dependency validation test**
```python
# New test file: tests/test_ci_guard.py
def test_required_dev_dependencies():
    """Ensure CI has all required dependencies for tests."""
    import importlib
    
    required = ['dotenv', 'openai']  # Add others as needed
    for mod in required:
        try:
            importlib.import_module(mod)
        except ImportError:
            pytest.fail(f"Missing required dependency: {mod}")
```

**Step 2: Update CI workflow if needed**
```python
# .github/workflows/ci.yml - verify current installation:
# Line 24: pip install ".[search,dev]"  # Should now include python-dotenv and openai
```

## Verification Strategy

### Test Matrix Coverage

| Test Category | Files | Dependencies | Expected Result |
|---------------|-------|--------------|-----------------|
| MCP Server | `tests/test_mcp_server.py` | `mcp>=1.0.0` | `test_list_tools()` passes |
| LLM Integration | `tests/test_llm.py` | `openai` | All openai-related tests pass |
| Benchmark Tools | `benchmarks/longmemeval/run.py` | `python-dotenv`, `openai` | No ImportError |
| Full Test Suite | `tests/` | All dev deps | pytest green |

### Success Criteria

- ✅ `python -m pytest tests/test_mcp_server.py` passes
- ✅ `python -m pytest tests/test_llm.py` passes  
- ✅ All dotenv/openai imports resolve without errors
- ✅ CI workflow passes on GitHub Actions
- ✅ No regression in existing functionality

## Risk Assessment

### High Risk
1. **MCP API Change**: If the `@server.list_tools()` → `@server.list_tools` fix doesn't work, may need deeper MCP library investigation
2. **Dependency Tree Conflicts**: Adding `openai` to dev may pull in conflicting versions already used elsewhere

### Medium Risk  
1. **Test Coverage**: Some tests may have additional dependencies not yet identified
2. **Environment Differences**: CI environment may differ from local testing

### Low Risk
1. **Performance Impact**: Additional dev dependencies shouldn't affect runtime performance
2. **CI Time**: Running additional tests shouldn't significantly impact CI timing

## Implementation Timeline

1. **Investigation (30 min)**: Add dev dependencies, investigate MCP API
2. **Fix Applied (45 min)**: Implement dependency and decorator fixes  
3. **Testing (30 min)**: Verify all tests pass locally
4. **CI Validation (15 min)**: Submit PR, verify GitHub Actions green

**Total Estimated Time**: 2 hours for full resolution

## Files to Modify

1. **`pyproject.toml`**: Add `python-dotenv` and `openai` to `dev` dependencies
2. **`memdio/mcp/server.py`**: Fix `@server.list_tools()` decorator if needed
3. **`tests/test_ci_guard.py`** (new): Add dependency validation test

This plan provides a systematic approach to restore Python CI to green while ensuring the fixes don't create future regression issues.
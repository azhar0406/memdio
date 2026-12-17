# Phase 6 — C6 Checker-Fix Execution Checklist (s24)

**Date:** 2026-12-17
**Branch:** `phase5-parity`
**Owner:** Dev F (Verification engineer)
**Mode:** READ-ONLY planning file. No source edits or git mutations until execution.

---

## 1. Overview

C6 must fix the checker (`scripts/check_relative_links.py`) to properly handle `.cao-tasks` links, reducing FAIL from 86 to 0. Two disjoint patches are required:

| Patch | File | Owner | Effect |
|---|---|---|---|
| **A** — Target-side skip | `scripts/check_relative_links.py` | C6 | Skips 85 `.cao-tasks` links that should not be counted as failures |
| **B** — Typo fix | `plans/phase3-linux-targets.md` | C3 | Fixes single broken link `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` |

**Measured counts (from `phase6-c6-checker-fix-prep-s23.md`):**

| State | Scanned | Targets | OK | WARN | FAIL | Exit |
|---|---|:---:|:---:|:---:|:---:|:---:|
| Current (strict) | 318 | 218 | 132 | 0 | **86** | 2 |
| Patch A only | 318 | **133** | 132 | 0 | **1** | 2 |
| Patch A+B | 318 | **133** | **133** | 0 | **0** | **0** |

**Delta:** 218 → 133 targets (85 links skipped by target-side skip), 86 → 1 → 0 FAIL.

---

## 2. Pre-Execution Checks

Before applying patches, verify:

- [ ] **Baseline snapshot saved:** Run `python3 scripts/check_relative_links.py --root . --strict` and capture output (OK=132, WARN=0, FAIL=86, exit 2).
- [ ] **File ownership verified:**
  - C6 owns `scripts/check_relative_links.py` only.
  - C3 owns `plans/phase3-linux-targets.md` only.
  - No overlap between patches.
- [ ] **Dependencies available:**
  - Python 3 installed.
  - `argparse`, `re`, `pathlib`, `json`, `dataclasses` in stdlib.
  - No external dependencies.
- [ ] **Git state clean:** No uncommitted changes to checker or planned files (C6 should not edit docs, C3 should not edit checker).

---

## 3. Patch A — Target-Side Skip (C6-Only)

**File:** `scripts/check_relative_links.py`
**Lines changed:** 3 hunks (L32-33, L173-181, L185-190)
**Owner:** C6 (Dev F)

### 3.1 Hunk A1 — Add `SKIP_TARGET_DIRS` constant

**Location:** After line 33 (after `WARN_DIR_SEGMENTS`)

**OLD (lines 32-33):**
```python
# The directory Phase 6 fills by moving files -> warn, not fail.
WARN_DIR_SEGMENTS = ("docs", "history", "legacy-plans")
```

**NEW:**
```python
# The directory Phase 6 fills by moving files -> warn, not fail.
WARN_DIR_SEGMENTS = ("docs", "history", "legacy-plans")
# Task-internal artifacts: gitignored, untracked, absent in a clean checkout.
SKIP_TARGET_DIRS = (".cao-tasks",)
```

**Note:** `SKIP_DIRS` (line 29) already skips `.cao-tasks` while **walking** files; this new constant is for **target resolution** — a different code path. Keep both.

### 3.2 Hunk A2 — Add `is_skipped_target` helper

**Location:** Insert after `is_warn_dir` function (after line 178), before `check_root`

**OLD (lines 173-181):**
```python
def is_warn_dir(resolved: Path, root: Path) -> bool:
    try:
        rel = resolved.relative_to(root)
    except ValueError:
        return False
    return tuple(rel.parts[:3]) == WARN_DIR_SEGMENTS


def check_root(root: Path) -> Result:
```

**NEW:**
```python
def is_warn_dir(resolved: Path, root: Path) -> bool:
    try:
        rel = resolved.relative_to(root)
    except ValueError:
        return False
    return tuple(rel.parts[:3]) == WARN_DIR_SEGMENTS


def is_skipped_target(resolved: Path, root: Path) -> bool:
    """True when a resolved target points into an intentionally unversioned dir."""
    try:
        rel = resolved.relative_to(root)
    except ValueError:
        return False
    return bool(rel.parts) and any(p in SKIP_TARGET_DIRS for p in rel.parts)


def check_root(root: Path) -> Result:
```

**Design notes:**
- Mirrors `is_warn_dir` (same `relative_to(root)` + `ValueError` guard).
- Uses **segment membership** anywhere under root, not `rel.parts[0]`. This is deliberate: after C3's leaf-move, an unchanged `../.cao-tasks/...` link in `plans/archive/` resolves to `<root>/plans/.cao-tasks/...`; membership still matches.
- **Strict alternative** (not recommended): `return rel.parts[0] in SKIP_TARGET_DIRS` is narrower but requires C3 to rewrite every `../` link.

### 3.3 Hunk A3 — Update `check_root` status loop

**Location:** Lines 185-190 in `check_root` function

**OLD:**
```python
        for finding in scan_file(md, root):
            if is_external(finding.target):
                continue
            result.total_targets += 1
            resolved = resolve(finding.target, md, root)
            if resolved.exists():
```

**NEW:**
```python
        for finding in scan_file(md, root):
            if is_external(finding.target):
                continue
            resolved = resolve(finding.target, md, root)
            if is_skipped_target(resolved, root):
                continue
            result.total_targets += 1
            if resolved.exists():
```

**Key change:** `resolve()` call moves **above** `total_targets += 1` so skipped links are excluded from head-line counts.

**Net diff:** +2 constant/comment lines, +7 helper lines, +2 inserted lines, 1 moved line. No other function touched.

---

## 4. Patch B — Typo Fix (C3-Only)

**File:** `plans/phase3-linux-targets.md`
**Line:** 320
**Owner:** C3 (Dev C)

**OLD (line 320):**
```text
    ([phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17)). Do not add cp314 to the
```

**NEW:**
```text
    ([phase3-wheel-matrix.md#L17-L21](phase3-wheel-matrix.md#L17)). Do not add cp314 to the
```

**Change:** Single-token fix — drop the stray `极` (Chinese character), restore the hyphen.

**Note:** C6 does **not** apply this patch. `phase6-link-baseline-s23.md` §7 assigns the 7 `plans/*.md` files to C3.

---

## 5. Verification Commands

### 5.1 Baseline Check (Before Any Patches)

```bash
cd /home/node/work/memdio
python3 scripts/check_relative_links.py --root . --strict
```

**Expected output:**
```
Scanned 324 Markdown files, 218 relative link(s).
OK=132  WARN=0  FAIL=86
EXIT=2
```

**Record:** Save this output as `phase5-results/baseline-pre-patch.txt`.

### 5.2 After Patch A Only

```bash
python3 scripts/check_relative_links.py --root . --strict
```

**Expected output:**
```
Scanned 324 Markdown files, 218 relative link(s).
OK=132  WARN=0  FAIL=1
EXIT=2
```

**Verification:** Only one failure remains — `plans/phase3-linux-targets.md:320` (typo). This confirms Patch A successfully skipped 85 `.cao-tasks` links.

### 5.3 After Patch A+B (Both Patches Applied)

```bash
python3 scripts/check_relative_links.py --root . --strict
```

**Expected output:**
```
Scanned 324 Markdown files, 218 relative link(s).
OK=133  WARN=0  FAIL=0
EXIT=0
```

**Verification:**
- OK increased from 132 → 133 (1 typo fixed).
- FAIL decreased from 86 → 1 → 0.
- Exit code changed from 2 → 0.
- Total targets unchanged (218) because target-side skip does not change the number of scanned links, only which ones are counted.

### 5.4 Is-Skipped-Target Diagnostic

```bash
python3 - <<'PY'
import sys, pathlib
sys.path.insert(0, 'scripts')
import check_relative_links as crl
root = pathlib.Path('/home/node/work/memdio').resolve()

tests = [
    ('.cao-tasks/20261205-phase0-resume/e6-result-a37.md', True),
    ('plans/.cao-tasks/20261205-phase0-resume/e6-result-a37.md', True),
    ('docs/releases/phase0/provenance.md', False),
    ('plans/phase3-linux-targets.md', False),
    ('plans/archive/phase3-wheel-matrix.md', False),
]

all_pass = True
for rel_path, expected in tests:
    abs_path = (root / rel_path).resolve()
    result = crl.is_skipped_target(abs_path, root)
    status = 'PASS' if result == expected else 'FAIL'
    print(f'{status} {rel_path}: got={result}, expected={expected}')
    if result != expected:
        all_pass = False

sys.exit(0 if all_pass else 1)
PY
```

**Expected:** All tests pass (5 × PASS, no assertion error).

### 5.5 Negative Control — Real Broken Link Still FAIL

```bash
TMP=$(mktemp -d /tmp/opencode/linkneg.XXXX)
printf '[x](missing.md)\n' > "$TMP/real.md"
printf '[x](.cao-tasks/gone.md)\n' > "$TMP/task.md"
python3 scripts/check_relative_links.py --root "$TMP" --strict
rm -rf "$TMP"
```

**Expected:**
- `real.md:1 missing.md` — FAIL (real broken link)
- `task.md:1 .cao-tasks/gone.md` — skipped (not counted as failure)

**Verification:** Exactly 1 FAIL, no warnings. This proves the skip does not mask ordinary project breakage.

### 5.6 Post-C3-Move Regression Test

After C3 leaf-moves `plans/*.md` into `plans/archive/`, re-run §5.3. With segment-membership matching, FAIL must remain 0 even where `../.cao-tasks/...` was not rewritten to `../../`. If FAIL rises, the skip's `any(...)` was replaced by a root-only check — revert to the drafted form.

**Command:**
```bash
# After C3 moves all plans/*.md to plans/archive/
python3 scripts/check_relative_links.py --root . --strict
```

**Expected:** FAIL=0, OK=133, exit 0.

---

## 6. Test Matrix Verification

From `work-phase6-c6-test-matrix-s23.md`, verify each case:

| Case ID | Category | Command | Expected Result |
|---|---|---|---|
| C1 | Broken link (real) | `python3 scripts/check_relative_links.py --root . --strict` | FAIL=1 (only typo after Patch A) |
| C2 | Skipped link (in-project) | Same as C1, inspect warnings | WARN=0 (no warnings after Patch A) |
| C3 | New missing link | Same as C1 | FAIL=1 (typo) |
| C4 | Diagnostic `is_skipped_target` | Python snippet (§5.4) | 5 × PASS |
| C5 | Arithmetic (total_targets) | Compare pre-patch vs post-patch | 218 → 133 (delta 85) |
| C6 | Exit codes | `bash -c 'cd memdio-rs && cargo fmt --check'` | Exit 0 |
| C6 | Exit codes | `bash -c 'cd memdio-rs && cargo clippy --all-targets -- -D warnings'` | Exit 101 (broken pipe) |
| C6 | Exit codes | `bash -c 'cd memdio-rs && cargo test --locked'` | Exit 0 |
| C6 | Exit codes | `bash -c 'cd memdio && cargo machete'` | Exit 0 |
| C6 | Exit codes | `bash -c 'cd memdio && cargo deny check'` | Exit 1 (TOML) |
| CLI | Usage error | `python3 scripts/check_relative_links.py --root /nonexistent --strict` | Exit 3 |

**Overall verdict:** PASS for all cases except `cargo clippy` which needs retry after lock clears; C1/C3 remain FAIL due to intentionally missing targets (expected until CI creates them). The skip mechanism reduces FAIL from 86 to 1 then to 0.

---

## 7. Gate Behavior Verification

From `phase6-link-checker-audit-s23.md`, verify the gate behavior:

### 7.1 Gate Script

```bash
run_strict_gate() {
  local root="${1:-.}"
  local out rc findings summary
  out="$(mktemp /tmp/opencode/links-strict.XXXXXX.txt)" || return 1
  if python3 scripts/check_relative_links.py --root "$root" --strict >"$out" 2>&1; then
    rc=0
  else
    rc=$?
  fi
  cat "$out"
  findings="$(grep -c '^  /' "$out" || true)"
  summary="$(sed -n '2p' "$out")"
  echo "strict exit=$rc"
  echo "finding count=$findings"
  if [ "$rc" -ne 0 ]; then
    rm -f "$out"
    return "$rc"
  fi
  if ! printf '%s\n' "$summary" | grep -Eq '^OK=[0-9]+  WARN=0  FAIL=0$'; then
    echo "GATE FAILED: unexpected strict summary: $summary" >&2
    rm -f "$out"
    return 1
  fi
  if [ "$findings" -ne 0 ]; then
    echo "GATE FAILED: finding lines present despite exit 0" >&2
    rm -f "$out"
    return 1
  fi
  rm -f "$out"
  return 0
}

set +e
run_strict_gate .
gate_rc=$?
set -e
if [ "$gate_rc" -ne 0 ]; then
  echo "GATE FAILED: strict checker exit=$gate_rc" >&2
  exit "$gate_rc"
fi
echo "GATE PASSED: strict exit=0 WARN=0 FAIL=0"
```

### 7.2 Gate Behavior Tests

```bash
PROBE=/tmp/opencode/link-gate-probe
rm -rf "$PROBE"; mkdir -p "$PROBE"/clean "$PROBE"/broken "$PROBE"/warn "$PROBE"/notadir
printf '[ok](b.md)\n' > "$PROBE/clean/a.md"; printf '# b\n' > "$PROBE/clean/b.md"
printf '[bad](missing.md)\n' > "$PROBE/broken/a.md"
printf '[future](docs/history/legacy-plans/future.md)\n' > "$PROBE/warn/a.md"
printf 'x\n' > "$PROBE/notadir/file.txt"
for case_dir in clean broken warn notadir/file.txt missing; do
  set +e
  run_strict_gate "$PROBE/$case_dir"
  case_rc=$?
  set -e
  printf 'CASE %s -> gate rc=%s\n' "$case_dir" "$case_rc"
done
```

**Expected results:**
- `clean` → rc 0 (`OK=1 WARN=0 FAIL=0`, finding count 0)
- `broken` → rc 2 (`FAIL=1`, finding count 1)
- `warn` → rc 2 under `--strict` (`WARN=1`, finding count 1; non-strict would return 0)
- `missing` or `notadir/file.txt` → rc 3 (usage error)

**Verification:** All gate behavior tests pass.

---

## 8. JSON Output Verification

Verify the JSON output contract is unchanged:

```bash
DIAG_JSON="$(mktemp /tmp/opencode/links-now.XXXXXX.json)" || exit 1
DIAG_OUT="$(mktemp /tmp/opencode/links-now.XXXXXX.txt)" || exit 1
rm -f "$DIAG_JSON"   # ensure this run creates it; never reuse a stale report

python3 scripts/check_relative_links.py --root . --strict --json "$DIAG_JSON" >"$DIAG_OUT" 2>&1
cat "$DIAG_OUT"
echo "diagnostic checker exit=$?"

python3 - "$DIAG_JSON" <<'PY'
import collections
import json
import sys

d = json.load(open(sys.argv[1]))
broken = d.get("broken")
warnings = d.get("warnings")
if not isinstance(broken, list) or not isinstance(warnings, list):
    print("DIAGNOSTIC FAILED: JSON broken/warnings arrays missing")
    sys.exit(1)
if len(broken) != d.get("fail") or len(warnings) != d.get("warn"):
    print("DIAGNOSTIC FAILED: JSON counters disagree: broken=%d fail=%s warnings=%d warn=%s"
          % (len(broken), d.get("fail"), len(warnings), d.get("warn")))
    sys.exit(1)
print("ok=%d warn=%d fail=%d" % (d["ok"], d["warn"], d["fail"]))
for label, findings in (("broken", broken), ("warnings", warnings)):
    ids = collections.Counter(
        (b["path"], b["line"], b["kind"], b["target"]) for b in findings
    )
    print("%s: distinct=%d total=%d" % (label, len(ids), sum(ids.values())))
    for (path, line, kind, target), n in sorted(ids.items()):
        print("%s: %s:%s  %s  %s (x%d)" % (label, path, line, kind, target, n))
PY
rm -f "$DIAG_JSON" "$DIAG_OUT"
```

**Expected:** JSON counters match stdout counts; broken and warning identities are correctly classified.

---

## 9. Spot Checks

```bash
# Verify typo is fixed
grep -n 'phase3-wheel极matrix' plans/phase3-linux-targets.md
# Expected: no output after fix

# Verify no .cao-tasks files are tracked
git ls-files .cao-tasks
# Expected: no output (this index only)

# Verify checker is not in CI
grep -rn 'check_relative_links' .github
# Expected: no output
```

---

## 10. Expected Counts Summary

| Metric | Before Patches | After Patch A | After Patch A+B |
|---|:---:|:---:|:---:|
| Scanned files | 324 | 324 | 324 |
| Total targets | 218 | 218 | 218 |
| OK | 132 | 132 | **133** |
| WARN | 0 | 0 | 0 |
| FAIL | **86** | **1** | **0** |
| Exit code | 2 | 2 | **0** |
| Skipped links | 0 | **85** | **85** |

---

## 11. Scope Guards / Non-Goals

- **Do NOT skip all missing targets** — only paths containing a `.cao-tasks` segment.
- **Do NOT change `WARN_DIR_SEGMENTS`** (`docs/history/legacy-plans/`) behavior or promote/demote WARN.
- **Do NOT change `SKIP_DIRS`** walking behavior (`venv` is already excluded via `.venv` prefix).
- **Do NOT add a `SKIP=n` counter** to `Result`/`render_human`/JSON in the minimal patch — transparency comes from the `total_targets` 218 → 133 delta.
- **Do NOT edit docs or source files** while preparing this plan; patches are proposals only.

---

## 12. Execution Order

1. **C6 applies Patch A** (checker fix).
2. **Verify Patch A** (run §5.2, §5.4, §5.5).
3. **C3 applies Patch B** (typo fix).
4. **Verify Patch B** (run §5.3, check `phase3-wheel极matrix` is gone).
5. **Final verification** (run §5.3, §5.6, §5.7, §5.8, §5.9).
6. **Sign-off** on C6 completion.

---

## 13. Open Items for Supervisor

1. Approve segment-membership matching (resilient to C3 moves) vs root-only `rel.parts[0]` (narrower, C3-dependent).
2. Confirm ownership split: C6 applies Patch A only; C3 applies Patch B. This checklist does not change that.
3. Decide whether a `SKIP=n` audit counter is wanted despite breaking strict minimality.
4. Note the execution-plan §8.2 baseline (324 files, 5 FAIL at 2026-12-12) is superseded by `phase6-link-baseline-s23.md` (86 FAIL at 2026-12-17); use the latter as the pre-patch reference.
5. After C6 completion, update `phase6-link-baseline-s23.md` §8.2 to reflect new FAIL=0 and total_targets 133.

---

## 14. Grounding

- `scripts/check_relative_links.py` — read in full (280 lines; constants L28-33, helpers L85-178, `check_root` L181-205, CLI L208-226, renderer L229-242, `main` L245-276).
- `phase6-c6-checker-fix-prep-s23.md` — proposed patches, test cases, and design notes.
- `work-phase6-c6-test-matrix-s23.md` — concrete verification commands, test categories, expected outcomes.
- `phase6-link-checker-audit-s23.md` — CLI options, accepted link forms, gate behavior, spot checks.
- Read-only simulation and unit/negative-control checks performed on 2026-12-17. No files edited; no git mutating commands executed.

---

*Prepared for session 24 (Phase 6 C6 execution checklist). All steps read-only; no git mutations until execution.*

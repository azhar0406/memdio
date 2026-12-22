# Work report: Phase 6 C6 Test Matrix (session 24, FIX)

**Date:** 2026-12-17 UTC · **Task:** revise `plans/work-phase6-c6-test-matrix-s23.md` to satisfy all
four CHANGES_REQUESTED items in `plans/review-phase6-c6-test-matrix-s24.md`.
**Mode:** READ-ONLY. No checker edit, no source edit, no test run that writes, no git-mutating
command. This matrix is a **design/spec**; Patch A is **not applied** and its regression tests
**do not exist** in the tree as of this revision.

**Sources (exact):**
- `plans/review-phase6-c6-test-matrix-s24.md` — required changes 1–4 + "Verification performed".
- `plans/work-phase6-c6-test-matrix-s23.md` — the document being revised.
- `plans/phase6-c6-checker-fix-prep-s23.md` §0 measured counts + §1 Patch A hunks A1/A2/A3.
- `scripts/check_relative_links.py` — `SKIP_DIRS` L29, `is_warn_dir` L173–178, `check_root`
  L181–205, `is_skipped_target` **absent**, `render_human` L229–242, `main`/argparse L245–280.
- `tests/test_check_relative_links.py` — all 25 live `test_*` functions (enumerated below).
- `plans/phase6-link-baseline-s23.md`, `plans/phase6-c3-prep-s23.md` §3.2 (57 resolving `../` links).

---

## 0. Status of record (read this first)

- **Overall matrix verdict: NOT PASS.** It is a proposed verification matrix. Patch A
  (`SKIP_TARGET_DIRS` + `is_skipped_target` + reordered `check_root`) is a **draft** in
  `phase6-c6-checker-fix-prep-s23.md`; it is not present in `scripts/check_relative_links.py`. None
  of the Patch-A regression tests in §4 exists in `tests/test_check_relative_links.py`. A PASS may
  be declared only after Patch A lands, the named tests exist and pass, and a frozen-tree full scan
  is clean — none of that is true now.
- Live baseline of 2026-12-17 (`OK=264 WARN=0 FAIL=172`, 436 targets, exit 2) has already drifted
  from the historical captured snapshot below. The 218-target / `OK=132 FAIL=86` figures are a
  **frozen pre-patch snapshot** used only for the arithmetic proof, never a permanent live-repo
  expectation.

---

## 1. Exact Patch-A semantics (correction of S23 §1/C2/C4/§3.2/§3.5/outcomes)

Patch A (prep §1, hunks A1–A3) adds `SKIP_TARGET_DIRS = (".cao-tasks",)` and:

```python
def is_skipped_target(resolved: Path, root: Path) -> bool:
    rel = resolved.relative_to(root)            # ValueError -> False (outside root)
    return bool(rel.parts) and any(p in SKIP_TARGET_DIRS for p in rel.parts)
```

and in `check_root` moves `resolve()` above the increment and skips **before** counting:

```python
resolved = resolve(finding.target, md, root)
if is_skipped_target(resolved, root):
    continue                                    # omitted entirely
result.total_targets += 1
```

Consequences — these correct every wrong expectation in the S23 matrix:

1. A `.cao-tasks` target is **omitted**, not WARN. It produces **no** `Finding`, **no**
   `result.warnings` entry, does **not** increment `total_targets`, does **not** appear in JSON,
   and therefore **cannot** cause strict exit 2. The S23 negative-control comment
   "task.md link skipped (warn)" and C2's `WARN=1` / exit-2 expectation are **wrong**: C2's
   `.cao-tasks` target yields `WARN=0`, `FAIL=0` for that link.
2. `is_skipped_target` returns True **only** for a `.cao-tasks` path segment under the resolved
   root. It does **not** return true for `docs/history/legacy-plans/...` — that path keeps its
   separate WARN behavior via `is_warn_dir` (`WARN_DIR_SEGMENTS = ("docs","history","legacy-plans")`,
   checked only when the target does not exist). Both shapes must be asserted distinctly.
3. Segment membership (not `rel.parts[0]`) is deliberate: a post-C3 leaf move relocates an unchanged
   `../.cao-tasks/...` link so it resolves to `<root>/plans/.cao-tasks/...`; membership still
   matches. Both the root-level `<root>/.cao-tasks/...` and the nested `<root>/plans/.cao-tasks/...`
   shapes must be covered (§4).
4. `is_skipped_target` uses `relative_to(root)` with a `ValueError` guard → an outside-root target
   returns **False** (not skipped); an absolute resolved root must be passed.

### Frozen snapshot arithmetic (pre-patch, historical only)

| state | scanned files | `total_targets` | OK | WARN | FAIL | skipped | exit |
|---|---:|---:|---:|---:|---:|---:|---:|
| captured pre-patch (strict) | drifts (≈318) | **218** | 132 | 0 | **86** | — | 2 |
| Patch A only | **unchanged** | **133** | 132 | 0 | **1** (typo) | 85 | 2 |
| Patch A + Patch B | **unchanged** | **133** | **133** | 0 | **0** | 85 | **0** |

`86 = 85 (.cao-tasks) + 1 (typo)`; `218 − 85 = 133`. Patch A/B adds **no Markdown file**, so the
"Scanned N Markdown files" count must stay the same as the frozen tree; only the relative-link total
drops. On a clean scan everything is OK, so `render_human` prints **no** `BROKEN:` / `WARN:` sections
and there is **no** `EXIT=` line.

---

## 2. Map the matrix to real pytest tests (correction of §2 labels)

The S23 `C1…C7` rows are report labels, not test names, and referenced none of the 25 live tests in
`tests/test_check_relative_links.py`. The matrix now binds each behavior to real, existing tests and
marks the gaps that Patch-A regression tests must fill.

| Behavior | Real existing test (in `tests/test_check_relative_links.py`) | Gap after Patch A? |
|---|---|---|
| valid link → OK | `test_valid_link_is_ok` | covered |
| broken link → FAIL | `test_broken_link_is_fail`, `test_broken_image_is_fail`, `test_broken_reference_definition_fails` | covered |
| skipped **source** dirs not scanned | `test_skipped_directories_are_not_scanned` | note: source-side, **not** target-side |
| legacy-plans target → WARN | `test_legacy_plans_link_warns_not_fails`, `test_existing_legacy_plans_link_is_ok` | must re-assert unchanged after A |
| strict promotes WARN→FAIL | `test_strict_promotes_warning_to_failure` | must re-assert unchanged after A |
| clean → exit 0 | `test_exit_zero_when_clean` | covered |
| broken → exit 2 | `test_exit_two_when_broken` | covered |
| usage error → exit 3 | `test_usage_error_exit_three` | covered |
| missing root → exit 3 | `test_missing_root_dir_exit_three` | covered |
| JSON report shape | `test_json_output` | extend for skip-exclusion (§4) |
| `check_root` result object | `test_main_returns_clean_result_object` | covered |
| repo smoke run | `test_real_repo_checker_runs` | covered |
| target-side `.cao-tasks` skip / helper | **none (0 tests)** | **NEW — §4 T1–T9** |

Live-test verification (review, reproduced): `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest
-q -p no:cacheprovider tests/test_check_relative_links.py` → **25 passed**. None exercises the new
helper or target-side skip.

---

## 3. Isolated, runnable cases (tmp-path fixtures; no full-repo negative controls)

All controls use `tmp_path` fixtures. A full repo scan **after** A+B is expected clean and therefore
**cannot** double as the always-broken C1/C3 negative controls — that contradiction in S23 is
removed. The typo is repaired by **C3 (Patch B)**, not "when CI creates an artifact".

### 3.1 Frozen-tree full scan (arithmetic proof only)

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict --json /tmp/opencode/c6-ab.json
```

Run only against a **frozen tree** identical to the captured snapshot. Assert parsed JSON
`total_targets == 133`, `ok == 133`, `warn == 0`, `fail == 0`, exit 0, and that `scanned_files`
equals the frozen pre-patch value. Also assert the **exact skipped identity set** (the 85
`(path, line, target)` tuples with `.cao-tasks` resolved targets) is the difference between the
frozen pre-patch and post-patch JSON — a bare `218−133 = 85` delta is not sufficient proof.

### 3.2 `is_skipped_target` diagnostic (corrected from S23 §3.2)

The S23 snippet passed the *source* file `plans/e6-verify-completion.md` to the helper while
expecting `.cao-tasks` → True, and built an incorrect `plans/docs/releases/...` path. Pass the
**resolved target** and an **absolute resolved root**:

```python
import pathlib, sys
sys.path.insert(0, "scripts")
import check_relative_links as crl
root = pathlib.Path(".").resolve()
cases = [
    root / ".cao-tasks/20261205-phase0-resume/e6-result-a37.md",   # root-level  -> True
    root / "plans/.cao-tasks/20261205-phase0-resume/e6-result-a37.md",  # post-C3 nested -> True
    root / "docs/history/legacy-plans/future.md",                   # legacy WARN dir -> False
    root / "plans/phase3-linux-targets.md",                         # ordinary -> False
    pathlib.Path("/outside/root/.cao-tasks/x.md"),                   # outside root -> False
]
for p in cases:
    print(crl.is_skipped_target(p.resolve(), root), p)
```

Expected: `True, True, False, False, False`. The legacy-plans case being False is **correct** —
that path is WARN via `is_warn_dir`, not skipped via `is_skipped_target`.

### 3.3 Counts / human output (corrected from S23 §3.1/§3.3)

`render_human()` (L229–242) emits only two fixed header lines and conditional sections; it prints
**no literal `total_targets` field** and **no `EXIT=` line**. `grep 'total_targets'` on stdout yields
nothing (the value is in JSON only). Correct assertions:

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict --json /tmp/opencode/c6-clean.json > /tmp/opencode/c6-clean.out
# stdout header:
#   Scanned <N> Markdown files, 133 relative link(s).
#   OK=133  WARN=0  FAIL=0
# and NO "BROKEN:" / "WARN:" sections, NO "EXIT=" token.
jq '{total_targets, ok, warn, fail, broken:(.broken|length), warnings:(.warnings|length)}' /tmp/opencode/c6-clean.json
# expect total_targets=133, ok=133, warn=0, fail=0, broken=0, warnings=0
```

Do **not** assert a scanned-file count of 325 (S23) or 324; assert it equals the frozen pre-patch
value and note it drifts with the live tree.

### 3.4 CLI contract (corrected from S23 §3.5/C7)

Nonexistent root → exit **3**, diagnostic emitted by `parser.error` at L253:
`check_relative_links.py: error: root is not a directory: <path>`. It is **not** the argparse
`argument --root` message. Bare `--json` (no value) → exit 3 with `argument --json: expected one
argument`; `--json` always needs a durable path (cf. C5 checklist §6).

```bash
.venv/bin/python scripts/check_relative_links.py --root /nonexistent --strict ; echo "exit=$?"
# exit=3 ; stderr contains "root is not a directory: /nonexistent"
.venv/bin/python scripts/check_relative_links.py --root . --strict --json ; echo "exit=$?"
# exit=3 ; usage error "argument --json: expected one argument"
```

### 3.5 Negative control — ordinary missing link still FAILs (tmp path)

```bash
TMP=$(mktemp -d /tmp/opencode/c6negXXXX)
printf '[x](missing.md)\n' > "$TMP/real.md"
printf '[t](.cao-tasks/gone.md)\n' > "$TMP/task.md"
.venv/bin/python scripts/check_relative_links.py --root "$TMP" --strict --json "$TMP/r.json"
# Expected: exactly 1 FAIL (real.md -> missing.md).
# task.md's .cao-tasks target is OMITTED: not in broken, not in warnings,
# not counted in total_targets; WARN=0. exit=2 because of the one real FAIL.
rm -rf "$TMP"
```

Assert via JSON: `fail == 1`, `warn == 0`, `total_targets == 1`, `broken[0].target == "missing.md"`,
`.cao-tasks` absent from `broken` and `warnings`. **Remove S23's "(warn)" comment.**

---

## 4. New Patch-A pytest regression tests (named; none exists today)

Add these to `tests/test_check_relative_links.py` using the existing `write(tmp_path, rel, text)`
helper. Each must be runnable and isolated. Assertions are stated exactly.

| ID | test name (proposed) | fixture | expected assertions |
|---|---|---|---|
| T1 | `test_target_skip_root_level_existing` | `a.md` links `.cao-tasks/prev/e6.md`; create that target | `total_targets==0`, `ok==0`, `fail==0`, `findings==[]` (omitted even though target exists – skip is target-side, before existence) |
| T2 | `test_target_skip_root_level_missing` | `a.md` links `.cao-tasks/prev/absent.md`; target absent | `total_targets==0`, `fail==0`, `broken==[]`, not in warnings, `main([...]) == 0` |
| T3 | `test_target_skip_nested_plans_shape` | `plans/a.md` links `../.cao-tasks/prev/x.md` resolving to `<root>/.cao-tasks/...` | skipped: `total_targets==0`, `fail==0` (root-level segment) |
| T4 | `test_target_skip_nested_post_c3_shape` | `plans/archive/r.md` links `./.cao-tasks/prev/x.md` resolving to `<root>/plans/.cao-tasks/...` | skipped via segment membership: `total_targets==0`, `fail==0` (proves move-survival) |
| T5 | `test_target_skip_excluded_from_json` | one skipped + one ordinary broken link, `--json` | JSON `total_targets==1`, `broken` has only the ordinary target, `warnings==[]`, skipped target absent from all fields |
| T6 | `test_outside_root_target_not_skipped` | helper call with `/outside/.cao-tasks/x.md` and tmp root | `is_skipped_target(...) is False` (ValueError guard) |
| T7 | `test_legacy_plans_still_warns_after_skip_patch` | `a.md` links `docs/history/legacy-plans/future.md` | unchanged: `total_targets==1`, `warn==1`, `fail==0`; `is_skipped_target(resolved, root) is False` |
| T8 | `test_strict_still_promotes_legacy_warn` | same as T7 via `main` | `main([...])==0`, `main([...,"--strict"])==2` (legacy WARN unaffected by skip) |
| T9 | `test_ordinary_missing_link_still_fails_with_skip_patch` | `a.md` links `missing.md` | `total_targets==1`, `fail==1`, `broken[0].target=="missing.md"`, `main([...])==2` |

Additionally, extend `test_json_output` to assert the `total_targets` key and that skipped targets
never appear; keep `test_skipped_directories_are_not_scanned` (source-side) as a distinct case from
T1–T4 (target-side) — do not conflate the two skip mechanisms. After Patch A lands, the full suite
must still be **26+ passed** (25 existing + ≥9 new, allowing for parametrization).

Status today: **T1–T9 do not exist** → this part of the matrix is unmet.

---

## 5. Expected-outcomes table (corrected; isolated controls)

| Case (real test / new ID) | fixture | expected exit | expected counts / result | status now |
|---|---|---:|---|---|
| valid link (`test_valid_link_is_ok`) | tmp | 0 | OK=1 | live PASS |
| broken link (`test_broken_link_is_fail`) | tmp | 2 | FAIL=1 | live PASS |
| broken via `main` (`test_exit_two_when_broken`) | tmp | 2 | FAIL=1 | live PASS |
| clean via `main` (`test_exit_zero_when_clean`) | tmp | 0 | clean | live PASS |
| skipped source dir (`test_skipped_directories_are_not_scanned`) | tmp | 0/2 | scanned=1, only good.md | live PASS (source-side) |
| legacy WARN (`test_legacy_plans_link_warns_not_fails`) | tmp | 0 | WARN=1, FAIL=0 | live PASS |
| legacy strict (`test_strict_promotes_warning_to_failure`) | tmp | 0 / 2 | warn→fail under strict | live PASS |
| usage error (`test_usage_error_exit_three`) | tmp | 3 | argparse usage | live PASS |
| missing root (`test_missing_root_dir_exit_three`) | tmp | 3 | "root is not a directory" | live PASS |
| JSON (`test_json_output`) | tmp | 2 | fails/ok/broken keys | live PASS |
| ordinary missing + skip control (§3.5 / T9) | tmp | 2 | FAIL=1, WARN=0, skipped omitted | NEW — not run |
| `.cao-tasks` skip root/nested (T1–T4, T6) | tmp | 0 | omitted, total_targets=0 | NEW — no test |
| skip excluded from JSON (T5) | tmp | 2 | total_targets=1, skip absent | NEW — no test |
| frozen-tree A+B full scan (§3.1) | frozen tree | 0 | targets=133, OK=133, FAIL=0 | NEW — Patch A unapplied |
| nonexistent root diagnostic (§3.4) | n/a | 3 | "root is not a directory: …" | CLI verified |

**Removed from this matrix (unrelated / fabricated):** all `cargo fmt`, `cargo clippy`,
`cargo test`, `cargo machete`, `cargo deny` cases and their predicted exits (S23 C6 / §3.4 / §4
rows), including the erroneous `cargo check_relative_links.py` command. They belong to the Rust
toolchain, not the relative-link checker, and their exit predictions were unverified.

---

## 6. Acceptance for this matrix to reach PASS

1. Patch A applied to `scripts/check_relative_links.py` (prep §1 hunks A1–A3), reviewed.
2. Tests T1–T9 added and the full suite green (≥26 passed, existing 25 still green).
3. On a **frozen** tree, JSON shows `total_targets=133`, `ok=133`, `warn=0`, `fail=0`, exit 0,
   scanned-file count unchanged, and the 85 skipped `(path,line,target)` identities are exactly the
   difference from the frozen pre-patch JSON.
4. Patch B (typo fix) applied by **C3**, independently verified.
5. Live tree counts are recorded as drift, never substituted for the frozen snapshot.

Until all five hold, C6 remains BLOCKED and this matrix is a specification, not a passed gate.

---

## 7. Owner / overlap note (retained, corrected)

- Patch A (`SKIP_TARGET_DIRS`, `is_skipped_target`, `check_root`) is **C6-owned** and touches only
  `scripts/check_relative_links.py`; T1–T9 live in `tests/test_check_relative_links.py` (test suite).
- Patch B (the `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` typo) is **C3-owned** in
  `plans/phase3-linux-targets.md`; it is a separate change, not a checker edit.
- No file-set overlap between the patches; C6 does not edit C3's file and vice versa.

---

*Prepared for session 24 (fix of the session 23 C6 test matrix). Read-only: no checker edit, no test
file edit, no git-mutating command in this task.*

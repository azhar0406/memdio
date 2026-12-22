# Work report: Phase 6 C6 Test Matrix (session 24, FIX2)

**Date:** 2026-12-17 UTC · **Task:** revise `plans/work-phase6-c6-test-matrix-fix-s24.md` to satisfy
both required changes in `plans/review-phase6-c6-test-matrix-fix-s24.md` (verdict **CHANGES_REQUESTED**).
**Mode:** READ-ONLY. No checker edit, no source edit, no test run that writes, no git-mutating
command. Patch A is **not applied**; its regression tests **do not exist** in the tree.

**Supersedes:** `plans/work-phase6-c6-test-matrix-fix-s24.md` (which superseded
`plans/work-phase6-c6-test-matrix-s23.md`). All corrections from the s24 review of the s23 matrix
(skipped-target semantics, human/JSON output assertions, real test-name mapping, T1–T9, isolated
tmp-path controls, removal of unrelated cargo cases, nonexistent-root diagnostic) are **kept**;
this revision changes only what the FIX review requires.

**Review-change map**

| Required change (review-phase6-c6-test-matrix-fix-s24.md) | Fixed in |
|---|---|
| 1. Compare skipped identities against the **Patch-A-only** state, not the clean A+B state; frozen pre-patch / A-only / A+B captures; exact 85 `.cao-tasks` identities omitted in A-only while the typo stays broken; verify Patch B alone repairs the typo; never equate the aggregate pre/post delta (86) with the 85-tuple skip set | §1.1, §3.1, §6 item 3 |
| 2. Fix the post-C3 nested fixture target: `./.cao-tasks/...` from `plans/archive/r.md` resolves to `<root>/plans/archive/.cao-tasks/...`, not `<root>/plans/.cao-tasks/...`; use the documented unchanged `../.cao-tasks/prev/x.md`, assert its actual resolved path `<root>/plans/.cao-tasks/...`, then assert it is skipped; keep the fixture within the planned root | §1 consequence 3, §4 T4 |

**Sources (exact):** `plans/review-phase6-c6-test-matrix-fix-s24.md`;
`plans/work-phase6-c6-test-matrix-fix-s24.md`; `plans/work-phase6-c6-test-matrix-s23.md`;
`plans/phase6-c6-checker-fix-prep-s23.md` §0/§1; `scripts/check_relative_links.py`
(SKIP_DIRS L29, is_warn_dir L173–178, check_root L181–205, is_skipped_target **absent**,
render_human L229–242, argparse/main L245–280); `tests/test_check_relative_links.py` (25 tests);
`plans/phase6-link-baseline-s23.md`; `plans/phase6-c3-prep-s23.md` §3.2.

---

## 0. Status of record (read this first)

- **Overall matrix verdict: NOT PASS.** Patch A (`SKIP_TARGET_DIRS` + `is_skipped_target` +
  reordered `check_root`) is a **draft** in `phase6-c6-checker-fix-prep-s23.md`; it is not present
  in `scripts/check_relative_links.py` (verified live: no `is_skipped_target`). None of the
  Patch-A regression tests T1–T9 exists in `tests/test_check_relative_links.py` (still 25 tests,
  none target-side). A PASS may be declared only after Patch A lands, T1–T9 exist and pass, and a
  frozen-tree full scan is clean — none of that is true now.
- Live baseline **drift** (recorded read-only 2026-12-17T08:02Z): `1963` Markdown files, 872
  relative links, `OK=528 WARN=0 FAIL=344`, exit 2. These are drift values, never a gate
  expectation; all arithmetic below uses the frozen pre-patch snapshot only.

---

## 1. Exact Patch-A semantics (kept from the fix revision)

Patch A adds `SKIP_TARGET_DIRS = (".cao-tasks",)` and:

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

1. A `.cao-tasks` target is **omitted**, not WARN: no `Finding`, no `warnings` entry, no
   `total_targets` increment, absent from JSON, cannot cause strict exit 2.
2. `is_skipped_target` returns True **only** for a `.cao-tasks` path segment under the resolved
   root; `docs/history/legacy-plans/...` keeps its separate WARN behavior via `is_warn_dir`
   (`WARN_DIR_SEGMENTS`), asserted distinctly.
3. Segment membership is deliberate: a post-C3 leaf move (a file moved from `plans/` to
   `plans/archive/`) relocates an **unchanged** `../.cao-tasks/...` link; from
   `<root>/plans/archive/`, `../` resolves to `<root>/plans/`, so the target becomes
   `<root>/plans/.cao-tasks/...` and membership still matches. (This is exactly the shape the FIX
   review corrects in T4 — see §4.)

### 1.1 Frozen-snapshot arithmetic and identity accounting (REQUIRED CHANGE 1)

Counts (frozen pre-patch snapshot, historical only): scanned ≈318 files (unchanged by A/B — they
add no Markdown), `total_targets = 218`, `OK = 132`, `WARN = 0`, `FAIL = 86`, exit 2.

| state | total_targets | OK | WARN | FAIL | skipped | exit |
|---|---:|---:|---:|---:|---:|---:|
| pre-patch (frozen) | 218 | 132 | 0 | **86** | — | 2 |
| **Patch A only** | **133** | 132 | 0 | **1** (typo) | **85** | 2 |
| **Patch A + B** | **133** | **133** | 0 | **0** | 85 | **0** |

**Identity accounting (corrected — this is the FIX review's point):**

- Pre-patch broken identities = **86** tuples: 85 `(path, line, target)` with a `.cao-tasks`
  segment in the resolved target **plus 1** typo identity
  (`plans/phase3-linux-targets.md:<line>` → `phase3-wheel极matrix.md#L17`).
- **A-only** broken identities = exactly the **1** typo tuple (all 85 `.cao-tasks` tuples are
  omitted by the skip; the typo is not a `.cao-tasks` target and remains FAIL).
- **A+B** broken identities = **∅** (Patch B repairs the typo; the clean JSON contains **no**
  skipped identities at all).
- Therefore `pre minus post(A+B)` = **86 ≠ 85**; the 85-tuple skip set is
  `pre minus A-only`, **not** `pre minus A+B`. The prior fix revision's §3.1 sentence ("the 85
  tuples are the difference between pre-patch and post-patch JSON") was wrong and is withdrawn.
- `218 − 85 = 133` (target-count arithmetic) still holds, but the count delta alone is not
  identity proof; §3.1 now asserts the tuple sets.

---

## 2. Map the matrix to real pytest tests (kept)

| Behavior | Real existing test | Gap after Patch A? |
|---|---|---|
| valid link → OK | `test_valid_link_is_ok` | covered |
| broken link → FAIL | `test_broken_link_is_fail`, `test_broken_image_is_fail`, `test_broken_reference_definition_fails` | covered |
| skipped **source** dirs not scanned | `test_skipped_directories_are_not_scanned` | source-side, **not** target-side |
| legacy-plans target → WARN | `test_legacy_plans_link_warns_not_fails`, `test_existing_legacy_plans_link_is_ok` | re-assert unchanged after A |
| strict promotes WARN→FAIL | `test_strict_promotes_warning_to_failure` | re-assert unchanged after A |
| clean → exit 0 | `test_exit_zero_when_clean` | covered |
| broken → exit 2 | `test_exit_two_when_broken` | covered |
| usage error → exit 3 | `test_usage_error_exit_three` | covered |
| missing root → exit 3 | `test_missing_root_dir_exit_three` | covered |
| JSON report shape | `test_json_output` | extend for skip-exclusion (§4) |
| `check_root` result object | `test_main_returns_clean_result_object` | covered |
| repo smoke run | `test_real_repo_checker_runs` | covered |
| target-side `.cao-tasks` skip / helper | **none (0 tests)** | **NEW — T1–T9** |

Verified 2026-12-17: 25 live tests; none exercises the new helper or target-side skip.

---

## 3. Isolated, runnable cases (tmp-path fixtures)

All controls use `tmp_path`. A full repo scan after A+B is expected clean and cannot double as the
always-broken negative controls. The typo is repaired by **C3 (Patch B)**, not by CI artifacts.

### 3.1 Three frozen captures and the exact identity assertions (REQUIRED CHANGE 1)

Freeze one tree identical to the captured snapshot (record its scanned-file count `F`, and its
source-file hashes) and take three JSON captures with the same command shape:

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict --json <out>.json
# capture 1: pre-patch  (no Patch A, no Patch B)      -> pre.json
# capture 2: A-only     (Patch A applied, typo intact) -> aonly.json
# capture 3: A+B        (Patch A + Patch B)            -> ab.json
```

Assertions (parse JSON; identities are `(path, line, target)`):

1. **Pre-patch:** `total_targets == 218`, `ok == 132`, `warn == 0`, `fail == 86`, exit 2.
2. **Pre-patch identity classification:** of the 86 broken tuples **exactly 85** have a
   `.cao-tasks` segment in the resolved target, and **exactly 1** is the typo tuple whose target
   contains `phase3-wheel极matrix.md`. Assert the union is all 86 (no third kind).
3. **A-only:** `total_targets == 133`, `ok == 132`, `warn == 0`, `fail == 1`, exit 2; its single
   broken tuple is **exactly the typo tuple** from (2); and
   `set(broken(pre)) - set(broken(aonly)) == the 85 .cao-tasks tuples` (exact set equality, both
   directions), i.e. **every** `.cao-tasks` identity is omitted and nothing else is.
4. **A+B:** `total_targets == 133`, `ok == 133`, `warn == 0`, `fail == 0`, `broken == []`,
   `warnings == []`, exit 0. Also assert `set(broken(ab)) == ∅` and that `ab` contains **no**
   skipped identities (the clean scan has none to report).
5. **Patch B alone repairs the typo:** `set(broken(aonly)) - set(broken(ab)) == {typo tuple}`.
6. `scanned_files` is identical (`== F`) in all three captures (A/B add no Markdown file).
7. **Never** assert `len(broken(pre)) - len(broken(ab)) == 85`; that delta is 86 and is not the
   skip set.

### 3.2 `is_skipped_target` diagnostic (kept)

```python
import pathlib, sys
sys.path.insert(0, "scripts")
import check_relative_links as crl
root = pathlib.Path(".").resolve()
cases = [
    root / ".cao-tasks/20261205-phase0-resume/e6-result-a37.md",          # root-level -> True
    root / "plans/.cao-tasks/20261205-phase0-resume/e6-result-a37.md",    # post-C3 nested -> True
    root / "docs/history/legacy-plans/future.md",                         # legacy WARN dir -> False
    root / "plans/phase3-linux-targets.md",                               # ordinary -> False
    pathlib.Path("/outside/root/.cao-tasks/x.md"),                        # outside root -> False
]
for p in cases:
    print(crl.is_skipped_target(p.resolve(), root), p)
```

Expected: `True, True, False, False, False`. The legacy-plans False is correct (WARN via
`is_warn_dir`, not skipped).

### 3.3 Counts / human output (kept)

`render_human()` prints no literal `total_targets` and no `EXIT=` line. For the frozen A+B tree:
stdout header `Scanned <F> Markdown files, 133 relative link(s).` then `OK=133  WARN=0  FAIL=0`,
with **no** `BROKEN:` / `WARN:` sections and no `EXIT=` token; JSON
`{total_targets:133, ok:133, warn:0, fail:0, broken:[], warnings:[]}`. Do not assert a fixed
scanned count; assert it equals the frozen pre-patch value `F`.

### 3.4 CLI contract (kept)

Nonexistent root → exit **3** from `parser.error` (L253):
`check_relative_links.py: error: root is not a directory: <path>` (not argparse's
`argument --root` message). Bare `--json` → exit 3, `argument --json: expected one argument`.

```bash
.venv/bin/python scripts/check_relative_links.py --root /nonexistent --strict ; echo "exit=$?"  # 3
.venv/bin/python scripts/check_relative_links.py --root . --strict --json ; echo "exit=$?"        # 3
```

### 3.5 Negative control (kept)

`real.md` → `missing.md` (FAIL) plus `task.md` → `.cao-tasks/gone.md` (skipped): JSON
`fail == 1`, `warn == 0`, `total_targets == 1`, `broken[0].target == "missing.md"`, `.cao-tasks`
absent from `broken` and `warnings`; exit 2 from the one real FAIL. (S23's "(warn)" comment is
removed.)

---

## 4. New Patch-A pytest regression tests (T1–T9; none exists today)

Add to `tests/test_check_relative_links.py` using the existing `write(tmp_path, rel, text)` helper.
Each is isolated and runnable.

| ID | test name (proposed) | fixture | expected assertions |
|---|---|---|---|
| T1 | `test_target_skip_root_level_existing` | `a.md` links `.cao-tasks/prev/e6.md`; target created | `total_targets==0`, `ok==0`, `fail==0`, `findings==[]` (skip is target-side, before existence) |
| T2 | `test_target_skip_root_level_missing` | `a.md` links `.cao-tasks/prev/absent.md`; target absent | `total_targets==0`, `fail==0`, `broken==[]`, not in warnings, `main([...])==0` |
| T3 | `test_target_skip_nested_plans_shape` | `plans/a.md` links `../.cao-tasks/prev/x.md` → resolves `<root>/.cao-tasks/...` | skipped: `total_targets==0`, `fail==0` |
| **T4** | `test_target_skip_nested_post_c3_shape` | `plans/archive/r.md` links **`../.cao-tasks/prev/x.md`** | **first assert** the resolved target is exactly `<root>/plans/.cao-tasks/prev/x.md` (the documented unchanged link after a leaf move from `plans/` to `plans/archive/`); **then** assert skipped: `total_targets==0`, `fail==0` |
| T5 | `test_target_skip_excluded_from_json` | one skipped + one ordinary broken link, `--json` | JSON `total_targets==1`, `broken` has only the ordinary target, `warnings==[]`, skipped target absent from all fields |
| T6 | `test_outside_root_target_not_skipped` | helper call with `/outside/.cao-tasks/x.md` and tmp root | `is_skipped_target(...) is False` (ValueError guard) |
| T7 | `test_legacy_plans_still_warns_after_skip_patch` | `a.md` links `docs/history/legacy-plans/future.md` | unchanged: `total_targets==1`, `warn==1`, `fail==0`; `is_skipped_target(resolved, root) is False` |
| T8 | `test_strict_still_promotes_legacy_warn` | same as T7 via `main` | `main([...])==0`, `main([...,"--strict"])==2` |
| T9 | `test_ordinary_missing_link_still_fails_with_skip_patch` | `a.md` links `missing.md` | `total_targets==1`, `fail==1`, `broken[0].target=="missing.md"`, `main([...])==2` |

**T4 correction (REQUIRED CHANGE 2, detailed).** With source `<root>/plans/archive/r.md`:

- `./.cao-tasks/prev/x.md` resolves to `<root>/plans/archive/.cao-tasks/prev/x.md` —
  **not** `<root>/plans/.cao-tasks/...` as the prior table claimed. `resolve()` is
  `(md.parent / target).resolve()`, and `md.parent` is `plans/archive/`.
- To exercise the documented unchanged `../.cao-tasks/...` link (the shape §1 consequence 3
  describes after a leaf move), the fixture must use `../.cao-tasks/prev/x.md`, which resolves to
  `<root>/plans/.cao-tasks/prev/x.md`. Assert that resolved path **first**, then assert omission.
- Keep every fixture path inside the planned root `tmp_path` (no `/outside` paths except T6's
  intended outside-root helper case, which never touches the filesystem).
- (For completeness: `./.cao-tasks/...` from `plans/archive/` would also be skipped by segment
  membership, but it is not the documented post-move shape and is not T4.)

Also: extend `test_json_output` to assert the `total_targets` key and that skipped targets never
appear. After Patch A lands the suite must be **26+ passed** (25 existing + ≥9 new, allowing for
parametrization). Status today: T1–T9 do not exist → this part is unmet.

---

## 5. Expected-outcomes table (kept)

| Case | expected exit | expected counts | status now |
|---|---:|---|---|
| existing 25 tests | as documented | unchanged | live PASS (25) |
| ordinary missing + skip control (§3.5 / T9) | 2 | FAIL=1, WARN=0, skipped omitted | NEW — not run |
| `.cao-tasks` skip root/nested (T1–T4, T6) | 0 | omitted, total_targets=0 | NEW — no test |
| skip excluded from JSON (T5) | 2 | total_targets=1, skip absent | NEW — no test |
| frozen pre-patch capture (§3.1) | 2 | 218/132/0/86 | NEW — needs frozen tree |
| frozen A-only capture (§3.1) | 2 | 133/132/0/1 (typo only) | NEW — Patch A unapplied |
| frozen A+B capture (§3.1) | 0 | 133/133/0/0 | NEW — Patch A unapplied |
| nonexistent root diagnostic (§3.4) | 3 | "root is not a directory: …" | CLI verified |

Removed (kept removed): all `cargo fmt/clippy/test/machete/deny` cases and the erroneous
`cargo check_relative_links.py` command.

---

## 6. Acceptance for this matrix to reach PASS

1. Patch A applied to `scripts/check_relative_links.py`, reviewed.
2. T1–T9 added; full suite green (≥26 passed, existing 25 still green).
3. On a **frozen** tree, the three captures of §3.1 hold: A-only `fail == 1` and its single broken
   identity is the typo; `broken(pre) − broken(a-only)` is exactly the 85 `.cao-tasks` tuples;
   A+B is clean with an empty broken set; `broken(a-only) − broken(A+B)` is exactly the typo tuple;
   scanned-file count equal in all three. **Do not use the 86-line pre/post delta as the skip set.**
4. Patch B (typo fix) applied by **C3**, independently verified (the typo tuple is the only
   difference between A-only and A+B).
5. Live counts recorded as drift, never substituted for the frozen snapshot.

Until all five hold, C6 remains BLOCKED and this matrix is a specification, not a passed gate.

---

## 7. Owner / overlap note (kept)

- Patch A is **C6-owned** (`scripts/check_relative_links.py`); T1–T9 live in
  `tests/test_check_relative_links.py`.
- Patch B (`plans/phase3-linux-targets.md` typo) is **C3-owned**; it is a separate change.
- No file-set overlap between the patches.

---

*Prepared for session 24 (FIX2 of the C6 test matrix). Read-only: no checker edit, no test-file
edit, no git-mutating command.*

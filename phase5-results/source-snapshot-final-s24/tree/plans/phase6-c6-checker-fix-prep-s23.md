# Phase 6 — C6 checker-fix prep (session 23)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY draft.
**Owns:** this file only. The checker was **read but not edited**; no git mutating command was run.
**Sources:** `scripts/check_relative_links.py` (all 280 lines), `plans/phase6-link-baseline-s23.md`, `plans/phase6-c3-prep-s23.md` §3, `plans/phase6-execution-plan.md` §8.

---

## 0. Proposal at a glance

Two **disjoint** patches are drafted. Neither is applied.

| patch | file | owner | effect |
|---|---|---|---|
| **A — narrow target-side skip** | `scripts/check_relative_links.py` | C6 (Verification engineer) | Excludes only links whose **resolved target** has a `.cao-tasks` path segment — 85 pre-existing FAILs disappear; all real project links still FAIL. |
| **B — the one real typo** | `plans/phase3-linux-targets.md` | C3 (Plans librarian) — drafted here for C3 to apply | Repairs the single genuine broken link `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`. |

**Measured counts (read-only simulation, 2026-12-17):**

| state | scanned | targets | OK | WARN | FAIL | skipped | exit |
|---|---:|---:|---:|---:|---:|---:|---:|
| current, strict | 318 (drifts) | 218 | 132 | 0 | **86** | — | 2 |
| Patch A applied alone | same | **133** | 132 | 0 | **1** (the typo) | 85 | 2 |
| Patch A + Patch B | same | 133 | **133** | 0 | **0** | 85 | **0** |

The arithmetic is stable: 86 = 85 `.cao-tasks` links + 1 typo. Removing the 85 from the target count gives 218 − 85 = 133; fixing the typo moves the last FAIL to OK.

---

## 1. Patch A — checker target-side skip (C6-owned, minimal: 3 hunks)

### Hunk A1 — constant (after current L33)

OLD:
```
# The directory Phase 6 fills by moving files -> warn, not fail.
WARN_DIR_SEGMENTS = ("docs", "history", "legacy-plans")
```
NEW:
```
# The directory Phase 6 fills by moving files -> warn, not fail.
WARN_DIR_SEGMENTS = ("docs", "history", "legacy-plans")
# Task-internal artifacts: gitignored, untracked, absent in a clean checkout.
SKIP_TARGET_DIRS = (".cao-tasks",)
```

`SKIP_DIRS` (L29) already skips `.cao-tasks` **while walking** files; this new constant is for **target resolution** — a different code path. Keep both.

### Hunk A2 — helper (insert after `is_warn_dir`, before `check_root`)

OLD (anchor region):
```
def is_warn_dir(resolved: Path, root: Path) -> bool:
    try:
        rel = resolved.relative_to(root)
    except ValueError:
        return False
    return tuple(rel.parts[:3]) == WARN_DIR_SEGMENTS


def check_root(root: Path) -> Result:
```
NEW:
```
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

Design notes:

- Mirrors `is_warn_dir` (L173–L178): same `relative_to(root)` + `ValueError` guard, so paths outside the root are never skipped.
- Uses **segment membership** anywhere under root, not `rel.parts[0]`. This is deliberate: after C3's leaf-move, an unchanged `../.cao-tasks/...` link in `plans/archive/` resolves to `<root>/plans/.cao-tasks/...`; membership still matches, so the skip survives the move without depending on C3 rewriting the 85 broken links (`plans/phase6-c3-prep-s23.md` §3.2 only counts the **57 resolving** `../` links, so relying on rewrites would leave a gap).
- Strict alternative (not recommended): `return rel.parts[0] in SKIP_TARGET_DIRS` is narrower but requires C3 to rewrite every `../` link, including the 85 currently broken ones.

### Hunk A3 — `check_root` status loop (current L185–L190)

OLD:
```
        for finding in scan_file(md, root):
            if is_external(finding.target):
                continue
            result.total_targets += 1
            resolved = resolve(finding.target, md, root)
            if resolved.exists():
```
NEW:
```
        for finding in scan_file(md, root):
            if is_external(finding.target):
                continue
            resolved = resolve(finding.target, md, root)
            if is_skipped_target(resolved, root):
                continue
            result.total_targets += 1
            if resolved.exists():
```

The `resolve()` call moves **above** `total_targets += 1` so skipped links are excluded from the head-line counts (otherwise `total_targets` would exceed `OK+WARN+FAIL`). No changes to `scan_file`, `resolve`, `is_external`, `is_warn_dir`, `Result`, `render_human`, `main`, CLI flags or JSON output.

**Net diff:** +2 constant/comment lines, +7 helper lines, +2 inserted lines, 1 moved line; no other function touched.

---

## 2. Patch B — the one real typo (C3-owned; drafted, not applied)

File `plans/phase3-linux-targets.md`, **line 320**. Current text (verbatim):

```
    ([phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17)). Do not add cp314 to the
```

Replacement (verbatim):

```
    ([phase3-wheel-matrix.md#L17-L21](phase3-wheel-matrix.md#L17)). Do not add cp314 to the
```

Single-token change: `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` (drop the stray `极`, restore the hyphen). C6 does **not** apply this — `plans/phase6-link-baseline-s23.md` §7 assigns the 7 `plans/*.md` files to C3; C6 owns only `scripts/check_relative_links.py`.

The two `postfix-gate-a37-short.json` links at `plans/e6-verify-completion.md:43,52` are **not** part of this patch: after Patch A they stop failing via the skip, and repointing them to `docs/releases/phase0/postfix-gate-a37-short.json` is an optional C3 improvement, not required for FAIL=0.

---

## 3. Functions / lines to change (index)

| file | symbol / region | current lines | change | owner |
|---|---|---|---|---|
| `scripts/check_relative_links.py` | module constants | 32–33 | add `SKIP_TARGET_DIRS` + comment | C6 |
| `scripts/check_relative_links.py` | `is_warn_dir` / `check_root` boundary | 173–181 | insert `is_skipped_target` | C6 |
| `scripts/check_relative_links.py` | `check_root` | 185–190 | resolve first; `continue` on skipped target | C6 |
| `plans/phase3-linux-targets.md` | body line | 320 | glyph typo fix (Patch B) | C3 |

Not changed: `SKIP_DIRS` (29), `WARN_DIR_SEGMENTS` (33), `EXTERNAL_RE` (36), `target_only` (85), `normalize` (103), `is_external` (110), `strip_code` (114), `iter_markdown` (133), `scan_file` (143), `resolve` (167), `is_warn_dir` (173), `build_parser` (216), `render_human` (229), `main` (245).

---

## 4. Tests / verification

### 4.1 Baseline and post-patch head-line checks (read-only)

```bash
python3 scripts/check_relative_links.py --root . --strict
# before:  OK=132  WARN=0  FAIL=86   -> exit 2
# Patch A only: OK=132 WARN=0 FAIL=1 -> exit 2  (only phase3-linux-targets.md:320)
# Patch A+B:    OK=133 WARN=0 FAIL=0 -> exit 0
# total_targets must drop 218 -> 133 (proves exactly 85 links were skipped)
```

### 4.2 Helper unit assertions (read-only; run after applying Patch A)

```bash
python3 - <<'PYEOF'
import importlib.util, pathlib, sys
spec = importlib.util.spec_from_file_location('crl', 'scripts/check_relative_links.py')
m = importlib.util.module_from_spec(spec); sys.modules['crl'] = m; spec.loader.exec_module(m)
root = pathlib.Path('.').resolve()
checks = [
    ('.cao-tasks/20261205-phase0-resume/e6-result-a37.md', True),
    ('plans/.cao-tasks/20261205-phase0-resume/e6-result-a37.md', True),  # post-C3-move shape
    ('docs/releases/phase0/provenance.md', False),
    ('plans/phase3-wheel-matrix.md', False),
    ('plans/archive/phase3-wheel-matrix.md', False),
]
for rel, want in checks:
    got = m.is_skipped_target((root / rel).resolve(), root)
    print('PASS' if got == want else 'FAIL', rel, got, 'expected', want)
assert m.is_skipped_target(pathlib.Path('/tmp/other/.cao-tasks/x.md'), root) is False
PYEOF
```

Expected: 5 × `PASS`, no assertion error. All checks were run against the proposed logic on 2026-12-17 and passed.

### 4.3 Negative control — a real broken link must still FAIL

Create two throwaway files in a temp dir (not in the repo) and confirm the checker's logic still fails the real link:

```bash
TMP=$(mktemp -d /tmp/opencode/linkneg.XXXX)
printf '[x](missing.md)\n' > "$TMP/real.md"
printf '[x](.cao-tasks/gone.md)\n' > "$TMP/task.md"
python3 scripts/check_relative_links.py --root "$TMP" --strict
# expect exactly 1 FAIL: real.md -> missing.md ; task.md link skipped
rm -rf "$TMP"
```

Observed with the proposed logic: `real.md:1 missing.md skipped=False exists=False`, `task.md:1 .cao-tasks/gone.md skipped=True` — the skip does not mask ordinary project breakage.

### 4.4 Post-C3-move regression

After C3 leaf-moves `plans/*.md` into `plans/archive/`, re-run §4.1. With segment-membership matching, FAIL must remain 0 even where `../.cao-tasks/...` was not rewritten to `../../`. If FAIL rises, the skip's `any(...)` was replaced by a root-only check — revert to the drafted form.

### 4.5 CLI contract (unchanged)

```bash
python3 scripts/check_relative_links.py --root . --strict --json /tmp/opencode/link-report.json
python3 scripts/check_relative_links.py --root /nonexistent ; echo $?   # expect 3 (usage error)
```

Expect JSON keys `ok/warn/fail/broken/warnings` unchanged, `fail=0` after Patch A+B, and exit 3 for a bad root (per `_ArgumentParser.error`, L211–L213).

---

## 5. Scope guards / non-goals

- Do **not** skip all missing targets — only paths containing a `.cao-tasks` segment.
- Do **not** change `WARN_DIR_SEGMENTS` (`docs/history/legacy-plans/`) behaviour or promote/demote WARN.
- Do **not** change `SKIP_DIRS` walking behaviour (`venv` is already excluded via `.venv` prefix; bare `venv/` is absent on this tree).
- Do **not** add a `SKIP=n` counter to `Result`/`render_human`/JSON in the minimal patch — transparency comes from the `total_targets` 218 → 133 delta and §4.2/§4.3 tests. A counter can be a later, separate change.
- Do **not** edit the checker, docs or any source file while preparing this plan; the patches are proposals only.

---

## 6. Open items for the supervisor

1. Approve segment-membership matching (resilient to C3 moves) vs root-only `rel.parts[0]` (narrower, C3-dependent).
2. Confirm the ownership split: C6 applies Patch A only; C3 applies Patch B. This prep changes neither.
3. Decide whether a `SKIP=n` audit counter is wanted despite breaking strict minimality.
4. Note the execution-plan §8.2 baseline (324 files, 5 FAIL at 2026-12-12) is superseded by `plans/phase6-link-baseline-s23.md` (86 FAIL at 2026-12-17); use the latter as the pre-patch reference.

---

## 7. Grounding

`scripts/check_relative_links.py` read in full (280 lines; constants L28–L33, helpers L85–L178, `check_root` L181–L205, CLI L208–L226, renderer L229–L242, `main` L245–L276). `plans/phase6-link-baseline-s23.md` (A=64 / B=21 / C=1 classification; §7 owner assignment), `plans/phase6-c3-prep-s23.md` §3 (57 resolving `../` links, C3 owns the 7 `plans/*.md` files), `plans/phase6-execution-plan.md` §8. Read-only simulation and unit/negative-control checks on 2026-12-17. No files edited; no git mutating commands executed.

---

*Prepared for session 23 (Phase 6 C6 checker-fix prep).*

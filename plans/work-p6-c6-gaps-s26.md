# P6 C6 — Patch A and checker implementation gaps (s26)

**Task:** P6-C6-GAPS-S26 — list the Patch A and checker implementation gaps relative to the
approved C6 test matrix.
**Mode:** READ-ONLY. Only this report file was written. No checker, test, snapshot, typo source,
plan, decision or Git state was modified. No benchmark; the only executions were read-only
(`pytest --collect-only`, one checker scan to stdout, `grep`/`sed`/`git status`).
**Capture:** 2026-12-17T13:24–13:32Z. **Worktree:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`);
`scripts/`, `tests/` and `plans/phase3-linux-targets.md` are clean/tracked.
**Matrix of record:** `plans/work-phase6-c6-test-matrix-fix2-s24.md` (17,305 B), approved by
`plans/review-phase6-c6-test-matrix-fix2-s24.md` — **Verdict: APPROVED** (a specification, with the
matrix itself **NOT PASS** and C6 **BLOCKED**).
**Code under test:** `scripts/check_relative_links.py`; tests:
`tests/test_check_relative_links.py` (25 collected).

---

## 0. Bottom line

The matrix is approved **as a specification only**. Against its own acceptance list (§6), **1 of 5
items is met** (the procedural "live counts recorded as drift, never substituted" item). Patch A is
absent from the checker, **0 of 9** Patch-A regression tests exist, none of the three frozen
captures exists, and the C3-owned typo (Patch B) is still live. Consequences verified live today:

- a `.cao-tasks` link **target** is still counted and marked `FAIL` — the live scan produced 355
  finding lines whose target contains `.cao-tasks`;
- `check_root` increments `total_targets` **before** resolving the target (L188 vs L189), so a
  skip inserted after resolution would still have inflated the count;
- there is no `is_skipped_target` helper and no `SKIP_TARGET_DIRS` constant anywhere in
  `scripts/` or `tests/`.

Live drift at 13:24Z: `Scanned 2609 Markdown files, 890 relative link(s).` /
`OK=531  WARN=0  FAIL=359`, exit 2. This is drift, not a gate expectation (the matrix's frozen
pre-patch snapshot is 218 targets / 132 OK / 0 WARN / 86 FAIL).

---

## 1. Patch A code gaps

Matrix §1 specifies: add `SKIP_TARGET_DIRS = (".cao-tasks",)`; add
`is_skipped_target(resolved, root)` (segment membership, `ValueError -> False`); and in `check_root`
move `resolve()` **above** the counter and `continue` **before** counting, so a skipped target is
omitted entirely (no `Finding`, no `warnings` entry, no `total_targets` increment).

| ID | Specified element (matrix §1) | Live state in `scripts/check_relative_links.py` | Gap |
|---|---|---|---|
| G-A1 | `SKIP_TARGET_DIRS = (".cao-tasks",)` | absent. The only related constant is `SKIP_DIRS` (L29), which is **source-side** directory pruning used by `iter_markdown` (L138) | constant missing; source-skip and target-skip are different layers and must not be conflated |
| G-A2 | `is_skipped_target(resolved, root) -> bool` with `relative_to` `ValueError -> False`, segment test on `rel.parts` | absent (no definition; `grep -n is_skipped_target` returns nothing in `scripts/` and `tests/`) | helper missing, including the outside-root guard T6 requires |
| G-A3 | `resolved = resolve(...)` **before** `result.total_targets += 1`, then `if is_skipped_target(...): continue` | reversed: `result.total_targets += 1` at **L188**, `resolved = resolve(...)` at **L189**; no skip branch | counting precedes resolution, so any post-resolution skip would still inflate `total_targets` and break the 218→133 arithmetic |
| G-A4 | skipped target omitted entirely (no finding, not in JSON `broken`/`warnings`, no count) | `.cao-tasks` targets are resolved, marked `fail` and appended to `result.findings` (L189–L206) | behaviour is pre-patch: 355 live finding lines with `.cao-tasks` in the target; FAIL=359 today |
| G-A5 | skip applies only to a `.cao-tasks` path segment under the root; `docs/history/legacy-plans/...` keeps WARN via `is_warn_dir` | `is_warn_dir` (L173–178) is present and unchanged (good), but no skip helper exists to be asserted "false" for legacy-plans paths | the T7/T8 distinction ("skip false, WARN true") is currently untestable |
| G-A6 | skip must not disturb external targets, existing source-dir skipping, or `resolve()` semantics | `is_external` continue at L186 and `SKIP_DIRS` at L29/L138 are unchanged | no gap today, but A3's reorder must preserve both; the matrix's T9/§3.5 controls are the guard and do not exist |

Note on the live 355 finding lines: `.cao-tasks` is already in `SKIP_DIRS`, so no file *inside*
`.cao-tasks` is scanned — but links **to** `.cao-tasks/...` from `plans/`, `phase5-results/` and the
preserved snapshot trees are resolved and counted. That is exactly the pre-patch behaviour the
matrix's 86/85 arithmetic describes at frozen scale.

---

## 2. Checker test gaps (T1–T9 and the JSON extension)

Live suite: `pytest -q tests/test_check_relative_links.py --collect-only` → **25 tests collected**,
matching the matrix's count. No test name contains `target_skip` or `is_skipped`; the single
`.cao-tasks` fixture (`tests/test_check_relative_links.py:145`) is the **source-side** test
`test_skipped_directories_are_not_scanned` and says nothing about targets.

| ID (matrix §4) | Proposed test | Live state | What it must prove once written |
|---|---|---|---|
| T1 | `test_target_skip_root_level_existing` | **absent** | skip is target-side and before existence: `total_targets==0`, `findings==[]` |
| T2 | `test_target_skip_root_level_missing` | **absent** | a missing `.cao-tasks` target does not FAIL and does not warn; `main(...)==0` |
| T3 | `test_target_skip_nested_plans_shape` | **absent** | `plans/a.md` → `../.cao-tasks/...` resolves under `<root>/.cao-tasks` and is skipped |
| T4 | `test_target_skip_nested_post_c3_shape` | **absent** | `plans/archive/r.md` → `../.cao-tasks/prev/x.md` resolves to `<root>/plans/.cao-tasks/prev/x.md` **first**, then is skipped (the fix-review correction) |
| T5 | `test_target_skip_excluded_from_json` | **absent** | one skipped + one ordinary broken: `total_targets==1`, skipped target in no JSON field |
| T6 | `test_outside_root_target_not_skipped` | **absent** | helper returns `False` for `/outside/.cao-tasks/x.md` (ValueError guard) |
| T7 | `test_legacy_plans_still_warns_after_skip_patch` | **absent** | legacy-plans target stays WARN (`warn==1`, `fail==0`), helper `False` |
| T8 | `test_strict_still_promotes_legacy_warn` | **absent** | `main([...])==0`, `main([...,"--strict"])==2` unchanged |
| T9 | `test_ordinary_missing_link_still_fails_with_skip_patch` | **absent** | ordinary `missing.md` still `fail==1`, `broken[0].target=="missing.md"`, `main==2` |
| — | extend `test_json_output` (`total_targets` key; skipped targets never appear) | not extended | JSON contract for the new omission |

Consequence: the matrix's post-landing requirement "suite **26+ passed** (25 existing + ≥9 new)"
cannot be met today; the suite is 25 and all 9 new cases are missing.

---

## 3. Evidence / capture gaps (matrix §3.1)

The matrix requires one **frozen** tree (`F` scanned files, source hashes recorded) and three JSON
captures of the same command shape, with seven identity assertions:

| Capture | Required (matrix §3.1) | Live state |
|---|---|---|
| `pre.json` — pre-patch | `total_targets==218`, `ok==132`, `warn==0`, `fail==86`, exit 2; 85 `.cao-tasks` tuples + 1 typo tuple = all 86 | **absent** (no capture artifact; no frozen tree) |
| `aonly.json` — Patch A only | `133/132/0/1`, single broken identity == typo; `broken(pre) − broken(aonly)` == exactly the 85 tuples | **absent** — impossible until Patch A lands (G-A1…G-A4) |
| `ab.json` — Patch A + B | `133/133/0/0`, `broken==[]`, `warnings==[]`, exit 0; `broken(aonly) − broken(ab)` == typo tuple | **absent** — also blocked on Patch B (§4) |

Also unmet: assertion 6 (identical `scanned_files == F` in all three captures), assertion 7 (never
use the 86 pre/post delta as the skip set — a documentation rule that is honoured in the matrix text
but has no executable check), and §3.2's five-case `is_skipped_target` diagnostic (the helper does
not exist). The only numbers that exist today are **live drift** (§0), which the matrix explicitly
forbids substituting for the frozen snapshot.

---

## 4. Patch B gap (C3-owned, still live)

Matrix §6 item 4 requires Patch B (the typo repair) applied by C3 and independently verified, since
`broken(aonly) − broken(ab)` must be exactly that tuple.

- Live: `plans/phase3-linux-targets.md:320` still reads
  `[phase3-wheel-matrix.md#L17](phase3-wheel极matrix.md#L17)` — the target contains the CJK character
  `极`, so the link is broken and no `phase3-wheel极matrix.md` exists.
- The file is tracked and unmodified (`git status --porcelain` empty), size 24,432 B.
- Ownership: Patch B is **C3-owned**; C6 must not edit `plans/phase3-linux-targets.md` (matrix §7).
  Until C3 applies it, the A+B clean state (and acceptance item 4) cannot exist.

---

## 5. Acceptance status (matrix §6, 1 of 5 met)

| # | Acceptance item | Status | Evidence |
|---|---|---|---|
| 1 | Patch A applied to `scripts/check_relative_links.py`, reviewed | **NOT MET** | G-A1…G-A4; `is_skipped_target`/`SKIP_TARGET_DIRS` absent |
| 2 | T1–T9 added; suite ≥26 passed, existing 25 still green | **NOT MET** | 25 collected; 0/9 new tests |
| 3 | Frozen-tree three-capture identity assertions hold | **NOT MET** | no frozen tree, no `pre/aonly/ab` captures |
| 4 | Patch B applied by C3, independently verified | **NOT MET** | typo live at `plans/phase3-linux-targets.md:320` |
| 5 | Live counts recorded as drift, never substituted for the frozen snapshot | **MET** | §0 labels 2,609/890/531/0/359 as drift; matrix keeps 218/132/0/86 as frozen |

Related status context (not part of the matrix): the C6 execution checklist
`plans/phase6-c6-execution-checklist-fix2-s24.md` is still `Status: BLOCKED` (D1–D7 unrecorded), and
`plans/work-p6-c6-status-s25.md` records C6 as BLOCKED. Nothing in this report changes either.

---

## 6. What this report does and does not claim

- It lists **gaps**, not a plan: no fix is proposed as approved, no code or test is written, and the
  matrix's frozen arithmetic is quoted, not recomputed (it is historical and cannot be reproduced
  without the frozen tree).
- The 355 `.cao-tasks` finding lines and `OK=531 WARN=0 FAIL=359` are a single scan at
  2026-12-17T13:24Z on a shared, concurrently edited worktree; they demonstrate that target-side
  skipping is absent, not a gate value.
- The absence claims (`SKIP_TARGET_DIRS`, `is_skipped_target`, T1–T9) were checked by `grep` over
  `scripts/` and `tests/` and by test collection, not inferred from the matrix.

---

## 7. Read-only statement

Only `plans/work-p6-c6-gaps-s26.md` was created. No other file was written or modified; no Git
mutation, no checker/test edit, no benchmark, no network. Commands used: `grep`, `sed`, `git
status/log`, `stat`, `pytest --collect-only`, and one read-only checker run to stdout.

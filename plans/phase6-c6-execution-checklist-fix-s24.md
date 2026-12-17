# Phase 6 — C6 Checker-Fix Execution Checklist (s24, revised after review)

**Date:** 2026-12-17 (live facts captured 2026-12-17T07:09:49Z)
**Branch / HEAD:** `phase5-parity` @ `64fae9b`
(`64fae9be3e4e729893fcbe87dc66d3e42e71062e`)
**Mode:** READ-ONLY planning file. This is the only file written by this task.
No source, test, snapshot, evidence or baseline document was edited; no git
mutating command was run; no benchmark was run.
**Status: BLOCKED pending authorization.** The governing execution plan makes
C6 read-only and places it after C1–C5; this checklist cannot authorize checker
edits, the typo fix, test-file edits, baseline-document changes, snapshot
handling, or a C6-before-C3 ordering. All execution steps below are blocked
until the decisions in §1.2/§9 are recorded by the authorized owner(s).

**Purpose:** revise `plans/phase6-c6-execution-checklist-s24.md` to satisfy all
four required changes in `plans/review-phase6-c6-execution-checklist-s24.md`
(verdict **CHANGES_REQUESTED**), with fresh live counts and executable,
fail-closed diagnostics.

**Review-change map:**

| Review required change | Addressed in |
|---|---|
| 1 — scope/sequencing before execution; block pending decisions; owner for typo/tests; no silent snapshot edits | §1, §4, §8, §9 |
| 2 — corrected/reproducible baseline and post-patch expectations; frozen input set; enumerated skipped identities; correct exit capture | §2, §3, Appendix A |
| 3 — replace broken matrix with real isolated pytest regressions; authorization for test edits; fix §5.5 status-loss | §5 |
| 4 — fail-closed gate/diagnostics; same-shell function; fresh mktemp; asserted statuses/findings; actual section refs; no unauthorized `phase5-results` write | §6, §7, §8 |

Removed/replaced from the previous checklist: historical 218/86/133 treated as
live full-root counts; fabricated `EXIT=...` output; unrelated Cargo
fmt/clippy/test/machete/deny predictions and `cd memdio && cargo ...` commands;
unperformed matrix "Overall verdict: PASS"; fixed `/tmp/opencode/link-gate-probe`
deletion; nonexistent §5.7–5.9 references; writing a baseline into
`phase5-results/` without authorization; and the claim that the checklist
itself authorizes C6 edits or a different sequencing.

---

## 1. Governing constraints and blocking decisions

### 1.1 What the governing plan actually says

`plans/phase6-execution-plan.md` (read live):

- **C3 — Plans librarian (L161–165):** file set is `plans/README.md` (new) +
  **leaf moves** into `plans/archive/` (preserve filenames; never rename active
  files); **No other file.** Content edits such as the typo fix are **not**
  authorized by this row.
- **C6 — Verification engineer (L179–183):** file set **"none — read-only runs
  of the §3 acceptance checks; may write a verification note only if a check
  fails."** Dependencies: **C1, C2, C3, C4, C5.** Dependency edges (L191):
  `C1→C4`, `C2→C4`, `C3→C4`, `C4→C5→C6`. C6 therefore runs **after C1–C5**
  and may not edit the checker or tests while this plan is unchanged.
- `plans/phase6-link-baseline-s23.md` §1.1/§7 (read live) separately records
  that **no target-side exclusion is approved**; any exclusion is an unapproved
  policy exception, the broad segment-anywhere rule is **withdrawn/rejected**,
  and if an exception is ever authorized it must use **exact reviewed finding
  identities**, anchored root `<repo-root>/.cao-tasks/20261205-phase0-resume/...`,
  an independent omitted-findings inventory, unchanged strict exit semantics,
  and the mandated test matrix. Candidate ownership rows there are explicitly
  conditional and "do not use as authorization."

Neither a checklist nor a prep document can override the governing plan. Any
change to ownership, scope, exception policy, test edits, or sequencing must be
authorized and recorded by the plan/supervisor owner before execution.

### 1.2 Required authorization decisions (execution blocked until recorded)

| ID | Decision needed | Why blocked | Who must authorize / record |
|---|---|---|---|
| **D1** | **Checker-patch owner/scope + exception policy** (including the segment-matching decision). C6 is read-only today. Decide between (a) source-retirement/repoint edits by an authorized source owner (no checker exception), (b) an authorized checker exception under the baseline §1.1 contract (exact identities, anchored root, omitted inventory, no broad segment rule), or (c) both/neither. Explicitly resolve segment membership vs anchored exact identities. | Execution plan L181 permits no C6 file edits; baseline §1.1 rejects segment-anywhere filter and requires exact identities. | Plan/supervisor owner; record in execution plan/`decisions.md`; owner named in writing. |
| **D2** | **Typo-fix owner/scope** for `plans/phase3-linux-targets.md:320` (`phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`). C3's current file set is leaf moves + `plans/README.md` only; C6 is read-only. | Execution plan L161–165/L179–183 do not authorize this content edit. | Plan/supervisor owner; explicit owner + scope; do not edit the preserved snapshot copy. |
| **D3** | **Permanent regression-test owner and test-file edit scope** (`tests/test_check_relative_links.py` or approved new test file). | C6 is read-only; no test edits are authorized today. | Plan/supervisor owner; assign test owner; review new tests. |
| **D4** | **Ordering/sequencing:** keep governing order C6 after C1–C5, or explicitly authorize a C6-before-C3 run. | Execution plan L183/L191 places C6 after C1–C5; the previous checklist's order contradicts it. | Plan/supervisor owner; if reordered, record amendment and recompute all baselines fresh. |
| **D5** | **Safe snapshot treatment** for the immutable Phase 5 snapshot copy that contains the historical typo and `.cao-tasks` links. Options include: (i) accept that the **actual full-root gate remains red** (`FAIL=1`, snapshot typo) after live fixes pending snapshot-owner disposition; (ii) authorize an explicit, bounded policy/exclusion with independent inventory (per D1); (iii) snapshot owner creates a successor/relocated snapshot without mutating the preserved copy. Choose one; no silent edit. | Snapshot is untracked preserved evidence; modifying it breaks its content identity; edits to live files do not fix its copied typo. | Peers/supervisor + snapshot owner; record decision and allowed commands. |
| **D6** | **Baseline-document update / evidence-output location:** whether `phase6-link-baseline-s23.md` §8.2 may be updated and by whom; whether any baseline/evidence file may be written under `phase5-results/` (requires scope + evidence conventions). Default: write only to fresh `mktemp` paths under `/tmp/opencode`. | C6 is read-only; `phase5-results/` evidence files are not a scratch area and the previous checklist's `phase5-results/baseline-pre-patch.txt` write is unauthorized. | Plan/supervisor owner; authorized docs owner. |
| **D7** | **Approve exact skipped-identity list** (Appendix A) and any approved pre/post-move identity mapping if an exception is authorized. | Baseline §1.1 requires exact identities, not path patterns; post-C3 path changes must be explicitly mapped. | Plan/supervisor owner; record in approved exception manifest. |

**If D1–D5 are not recorded, stop:** do not apply Patch A or B, do not edit
tests, do not update baseline docs, do not move files, and do not claim C6
completion.

---

## 2. Live baseline and snapshot facts (verified)

### 2.1 Exact command and exit capture

The checker **does not print `EXIT=...`**; its return status is the shell exit
code of the process. Capture it immediately before any `cat`, `echo`, or
cleanup:

```bash
set +e
python3 scripts/check_relative_links.py --root . --strict \
  --json /tmp/opencode/c6-live-baseline.json > /tmp/opencode/c6-live-baseline.txt 2>&1
rc=$?
set -e
echo "checker_exit=$rc"   # do NOT use $? after this line for the checker
```

Use fresh `mktemp` names in execution (the paths above are the capture names
from this planning task; see §6.3 for a standalone fail-closed diagnostic).
`--strict` exit semantics are: 0 clean (no fail; no warn under strict), 2 fail
or strict-warn, 3 usage error. Do not treat a `cat`/`rm` status as the checker
status.

### 2.2 Live full-root scan at capture (2026-12-17T07:09:49Z)

```text
Scanned 924 Markdown files, 436 relative link(s).
OK=264  WARN=0  FAIL=172
exit=2   (captured from the checker process)
```

- The **scanned-file count drifts** with concurrent untracked Markdown edits:
  the review captured **919** files, `plans/work-p6-link-baseline-recheck-s24.md`
  captured **892**, and this checklist captured **924**. The link counters
  (`436 targets`, `OK=264`, `WARN=0`, `FAIL=172`, exit `2`) were stable across
  those runs. Never assert a fixed scanned-file count.
- Breakdown verified from the JSON (full-root scan includes the untracked
  snapshot):
  - **Live tree excluding `phase5-results/source-snapshot-s24/`:**
    `218 targets - OK=132 - WARN=0 - FAIL=86`, exit 2. Of the 86 failures:
    **85** are links whose target enters `.cao-tasks/20261205-phase0-resume/...`
    (all missing; 7 source files), and **1** is the real glyph typo
    `plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md`.
  - **Snapshot copy `phase5-results/source-snapshot-s24/tree/`:**
    duplicates the same relative identity multiset: `218 targets - OK=132 -
    WARN=0 - FAIL=86` = 85 `.cao-tasks` links + the same typo at
    `phase5-results/source-snapshot-s24/tree/plans/phase3-linux-targets.md:320`.
    The live and snapshot broken multisets are identical after stripping the
    snapshot tree prefix (verified).
  - **Full root therefore equals live + snapshot:** 436 targets = 218×2,
    OK=264 = 132×2, FAIL=172 = 86×2 (85×2 `.cao-tasks` failures + 2 typos).
- **Historical counts are not current live counts.** `218/132/86/133` are
  live-tree-only (or earlier-session) figures; current live full-root is
  `436/264/172` at capture. File counts drift; treat all expectations as fresh
  measurements on a frozen input set or on the actual current root.

**Live failure source breakdown (at capture):**

| Source file (live, repo-relative) | `.cao-tasks` failures | typo failures | total |
|---|---:|---:|---:|
| `plans/e6-acceptance-checklist.md` | 9 | 0 | 9 |
| `plans/e6-verify-completion.md` | 29 | 0 | 29 |
| `plans/phase3-abi3-decision.md` | 3 | 0 | 3 |
| `plans/phase3-linux-targets.md` | 3 | 1 | 4 |
| `plans/phase3-remote-runbook-mac.md` | 2 | 0 | 2 |
| `plans/phase3-wheel-matrix.md` | 14 | 0 | 14 |
| `plans/release-cut-workflow.md` | 25 | 0 | 25 |
| **Total live** | **85** | **1** | **86** |

The exact 85 live `.cao-tasks` finding identities are enumerated in
**Appendix A**. Each is duplicated exactly once under
`phase5-results/source-snapshot-s24/tree/` with the same relative source
path/line/kind/target.

### 2.3 Snapshot integrity (do not mutate)

- Path: `phase5-results/source-snapshot-s24/` (untracked; snapshot ID
  `p5-stable-s24-20261217T043400Z-07a76158`; captured 2026-12-17T04:34:00Z).
- Verified read-only at capture:
  `python3 phase5-results/source-snapshot-s24/verify_snapshot.py`
  → `RESULT: PASS`; `691/691 files, 18850739 bytes`; identity digest
  `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55`;
  manifest sha256
  `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- The snapshot README states the snapshot copies are **content-addressed
  evidence**. Do not edit the snapshot typo, its `.cao-tasks` links, README,
  manifest, or native `.so`. Run `verify_snapshot.py` before and after any
  authorized execution; a snapshot FAIL blocks. The snapshot's copied typo
  remains a full-root failure unless **D5** authorizes a safe treatment.

---

## 3. Frozen input set and correct post-patch expectations

### 3.1 Frozen explicitly defined input set (for before/after comparison)

Do not compare counts across a moving shared live tree. At execution start
(after D1–D5 are authorized), freeze a live-only comparison root under a fresh
`mktemp -d` path (not in `phase5-results/`), excluding the immutable snapshot:

```bash
FROZEN="$(mktemp -d /tmp/opencode/c6-frozen.XXXXXX)" || exit 1
python3 - "$FROZEN" <<'PY'
import pathlib, shutil, sys
src = pathlib.Path('.').resolve()
dst = pathlib.Path(sys.argv[1])
skip = {'.git', '.venv', '.venv_d2test', 'node_modules', 'target', '.cao-tasks', 'dist'}
for p in src.rglob('*.md'):
    rel = p.relative_to(src)
    if any(part in skip or part.startswith('.venv') for part in rel.parts[:-1]):
        continue
    if rel.parts[:2] == ('phase5-results', 'source-snapshot-s24'):
        continue
    q = dst / rel
    q.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, q)
PY
# Pre-patch scan OF THIS SAME FROZEN ROOT; capture rc before any other command
set +e
python3 scripts/check_relative_links.py --root "$FROZEN" --strict \
  --json "$FROZEN/pre.json" > "$FROZEN/pre.txt" 2>&1
pre_rc=$?
set -e
sha256sum "$FROZEN/pre.json" "$FROZEN/pre.txt"   # freeze the exact baseline identity
echo "frozen_pre_exit=$pre_rc"
```

Record the frozen root path, `pre.json`/`pre.txt` hashes, timestamp, and the
**exact set of finding identities**; all before/after comparisons must use that
same frozen directory. Re-copy only if a new approval/decision explicitly
requires a fresh baseline, and record that as a new frozen set.

### 3.2 Expected counts (only for the drafted count-exclusion patch semantics)

The previous draft Patch A moved `resolve()` above `total_targets += 1` and
`continue`d skipped targets before incrementing, so skipped targets are
**omitted** from `total_targets`, `ok/warn/fail`, `findings`, and JSON arrays.
For the **frozen live-only input set at capture** (218 targets / 132 OK / 86
FAIL / exit 2):

| State | Scanned files | Targets | OK | WARN | FAIL | Exit | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| Frozen live-only baseline (no snapshot) | N (drifts; frozen) | 218 | 132 | 0 | 86 | 2 | 85 `.cao-tasks` + 1 typo |
| After drafted Patch A only | N (unchanged) | **133** | 132 | 0 | **1** | 2 | 85 skipped; typo remains |
| After drafted Patch A + live typo fix | N (unchanged) | **133** | **133** | 0 | **0** | **0** | never 218 after A |

Key corrections: **after A and A+B `total_targets` is 133, not 218**; the
scanned-file count must remain unchanged by a checker/one-token edit; the
checker prints `Scanned ... , ... relative link(s).`/`OK=... WARN=...
FAIL=...`, not a literal `total_targets` field or `EXIT=...`.
If an authorized exception adds an independent `exemptions[]`/`skipped[]`
inventory (baseline §1.1 contract), the output contract has extra fields and
counts must be asserted against that approved contract, not assumed from this
table.

### 3.3 Actual full-root scan (includes immutable snapshot) — never hide it

Run the actual full-root gate and report it; do not limit the gate to the
frozen live-only copy:

| State (full root, snapshot included) | Targets | OK | WARN | FAIL | Exit | Why |
|---|---:|---:|---:|---:|---:|---|
| Baseline at capture | 436 | 264 | 0 | 172 | 2 | live 86 + snapshot 86 |
| After drafted Patch A (if approved) | 266 | 264 | 0 | 2 | 2 | 170 `.cao-tasks` skipped; live typo + snapshot typo remain |
| After approved live typo fix only | 266 | 265 | 0 | **1** | **2** | snapshot copy's typo still fails |

Fixing only the live typo **does not** fix the copied typo; full-root remains
`FAIL=1`, exit 2 unless D5 approves a safe snapshot treatment (e.g. a bounded
policy or owner-produced successor snapshot). Never edit the snapshot to make
the gate green, and never claim full-root exit 0 while the copied typo is
present. Any future count after C3 moves or new files is a **fresh
measurement**, not a fixed 133/0 expectation.

### 3.4 Validate the exact skipped identities (not only the delta)

A count decrease of 85 is insufficient. Assert set equality against Appendix A
(on the frozen live-only root) and the snapshot duplicate set after stripping
`phase5-results/source-snapshot-s24/tree/`:

```python
# Compare JSON findings before/after (run after an authorized patch)
# before_broken - after_broken == exact 85 approved (.cao-tasks) identities
# and the live typo identity remains until the authorized typo fix.
# No extra/missing/retargeted/line-shifted identity may be skipped.
```

If the live tree has drifted and Appendix A's identities no longer match the
fresh baseline, stop and have the authorized owner review/re-approve the
identity list; do not silently update the appendix or skip a broader pattern.

### 3.5 Post-C3 move expectations

After C3 leaf moves (only under governing or reordered authorization), compute
fresh counts on the post-C3 tree/frozen copy; do not reuse 133/0. If the
approved policy is exact-identity + anchored-root (baseline §1.1), post-move
paths must be in the approved pre/post-move identity mapping; unchanged
`../.cao-tasks/...` links in `plans/archive/` resolve to nested
`plans/.cao-tasks/...` and must **not** be silently exempted by an unapproved
segment-anywhere filter. If the supervisor instead explicitly authorizes a
different bounded mapping/segment decision, record it in D1/D7 and update the
expected identities/tests accordingly.

---

## 4. Patch A / Patch B status (proposals only; blocked)

### 4.1 Patch A — checker change (no authorized owner yet)

- **Old drafted proposal** (from `phase6-c6-checker-fix-prep-s23.md` and the
  superseded checklist): add `SKIP_TARGET_DIRS = (".cao-tasks",)`; add
  `is_skipped_target(resolved, root)` using
  `any(p in SKIP_TARGET_DIRS for p in rel.parts)`;
  resolve before `total_targets += 1` and `continue` when skipped.
- **Status:** **NOT AUTHORIZED and conflicting with baseline §1.1.** The
  broad segment-anywhere rule is explicitly withdrawn/rejected there (it would
  exempt nested/lookalike/outside/unrelated `.cao-tasks` paths and silently
  drop findings). Do not apply those hunks unless D1 explicitly authorizes an
  exception policy; if D1 authorizes an exception, implement the baseline §1.1
  exact-identity/anchored-root/omitted-inventory contract and D7's approved
  list, not the old broad helper. If D1 chooses source-side edits instead, C6
  makes no checker edit.
- **Ownership:** C6 is read-only under the execution plan; an authorized owner
  must be named via D1. This checklist does not assign Checker edits to C6.

### 4.2 Patch B — live typo fix (no authorized owner yet)

- File/line: `plans/phase3-linux-targets.md:320` — replace the single link
  target `phase3-wheel极matrix.md#L17` with `phase3-wheel-matrix.md#L17`
  (keep surrounding text/label unchanged).
- **Owner:** **TBD by D2**; under the current governing plan **no chunk is
  authorized** to perform this typo edit: C3's file set is only leaf moves +
  `plans/README.md`, and C6 is read-only. A named owner must be added by
  authorized amendment (D2/reconciliation of execution plan L161–165 and
  L179–183 plus baseline §7 conditional rows); this checklist assigns it to no
  one. The snapshot copy at
  `phase5-results/source-snapshot-s24/tree/plans/phase3-linux-targets.md:320`
  must **not** be edited (preserved evidence; D5 governs it).

---

## 5. Regression tests — real isolated pytest specification

### 5.1 Current verified state

- Existing test module: `tests/test_check_relative_links.py` — **25 named
  tests** (verified live; no test currently covers a target-side `.cao-tasks`
  skip or `is_skipped_target`).
- Read-only verification command (run at capture; 25 passed):

```bash
set +e
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q \
  -p no:cacheprovider tests/test_check_relative_links.py
test_rc=$?
set -e
echo "pytest_exit=$test_rc"
[ "$test_rc" -eq 0 ]
```

- Do **not** repeat the withdrawn/unrelated matrix: no Cargo predictions, no
  `cd memdio && cargo ...` commands, no "overall PASS" before tests exist and
  are run. `plans/review-phase6-c6-test-matrix-s24.md` already issued
  CHANGES_REQUESTED on that matrix.

### 5.2 Proposed named tmp-path regression tests (require D3 authorization)

All tests below are **proposals for an authorized test owner**; they are not
present or passing today. Add them to `tests/test_check_relative_links.py` or
an approved new test module, using `tmp_path` only (no real-repo writes).
Each test must validate both the Python return code (`check_root`/`main`) and
the independent findings/counters (and CLI exit where used), never just print
values.

| Proposed test name | tmp_path fixture | Required assertions |
|---|---|---|
| `test_is_skipped_target_root_nested_outside_shapes` | unit call with resolved paths under `tmp_path` | root `.cao-tasks/...` true only under approved policy; outside-root path false (`relative_to` ValueError guard); normal `plans/phase3-wheel-matrix.md` false; `docs/history/legacy-plans/future.md` false; typo/non-skip target false; nested `plans/.cao-tasks/...` expectation follows D1/D7 (exact-identity/anchored policy ⇒ false unless explicitly approved mapping; segment policy ⇒ per recorded decision). |
| `test_root_cao_tasks_target_existing_is_skipped` | `plans/a.md` links `../.cao-tasks/20261205-phase0-resume/existing.md`; create `root/.cao-tasks/.../existing.md` | Under approved skip policy: `total_targets == 0`, `ok == warn == fail == 0`, `findings == []`, `is_clean`; `main([... --strict]) == 0`; JSON arrays empty and target absent from findings. (Under no-exception policy this link is ordinary `OK`: test expectation must match D1.) |
| `test_root_cao_tasks_target_missing_is_skipped` | same source but target absent | Under approved skip policy: skipped, `total_targets == 0`, `fail == 0`, clean; `main(... --strict) == 0`; JSON `broken == []`, no finding. If identity-exemption policy: target must be in approved list and reported in `exemptions[]`/`skipped[]`, not miscounted as `OK`. |
| `test_nested_cao_tasks_target_existing_is_skipped` | `plans/archive/a.md` links `../.cao-tasks/20261205-phase0-resume/existing.md` (resolves `root/plans/.cao-tasks/...`); create target | Expectation is locked by D1/D7: segment-membership policy ⇒ skipped (`total_targets==0`, clean, exit 0); baseline anchored-exact-identity policy ⇒ not exempt unless exact approved post-move identity, so present target is ordinary `OK` (`total_targets==1`, ok==1). Assert `is_skipped_target` agrees with policy. |
| `test_nested_cao_tasks_target_missing_is_skipped` | same nested source shape, target absent | Under segment policy ⇒ skipped/clean/exit 0; under anchored exact-identity policy ⇒ `fail==1`, exit 2 unless exact approved mapping includes it. Never silently pass broad skip. |
| `test_ordinary_missing_link_still_fails_alongside_skipped` | `a.md` links existing `b.md`, `.cao-tasks/.../gone.md`, and ordinary `missing.md` | Under drafted count-exclusion: `total_targets == 2` (skipped excluded), `ok == 1`, `fail == 1`, `warn == 0`, `broken` contains exactly `missing.md`; `main(... --strict) == 2` and CLI process rc == 2. No masking of real breakage. |
| `test_outside_root_cao_tasks_target_not_skipped` | root `tmp_path/repo`; sibling `tmp_path/outside/.cao-tasks/...`; source links `../outside/.cao-tasks/...` both existing and missing | Helper returns False for outside root; existing outside target is ordinary `OK`; missing outside target is ordinary `FAIL` with `total_targets >= 1`, `fail == 1`, exit 2; no exemption by target text alone. Add symlink-escape check if policy supports symlinks. |
| `test_skipped_target_excluded_json_and_stdout_counts` | tmp fixture with one OK link, one skipped `.cao-tasks` target, one ordinary broken link; invoke `main([..., "--json", ...])` or subprocess | JSON `broken`/`warnings` arrays match `fail`/`warn` lengths; `total_targets` excludes skipped (under count-exclusion) and equals `ok+warn+fail` under that contract; stdout first line `Scanned N Markdown files, M relative link(s).` and second line `OK=x  WARN=y  FAIL=z` match JSON; actual exit == 2 because of broken link (and == expected formula for strict). Capture process rc before reading anything else. |
| `test_legacy_warn_and_strict_exit_unchanged` | `a.md` links missing `docs/history/legacy-plans/future.md` | `check_root`: `total_targets == 1`, `warn == 1`, `fail == 0`, `ok == 0`, finding status `warn`; `main` non-strict == 0, `main --strict` == 2; helper returns False for warn path; no skipped/omitted classification. |
| `test_post_move_paths_and_cao_tasks_skipping` | fixture `plans/archive/a.md` links sibling `../phase3-wheel-matrix.md` (existing at `plans/phase3-wheel-matrix.md`) and `../.cao-tasks/.../gone.md` | Ordinary post-move sibling resolves `OK`; task-target expectation follows D1/D7 (skip under approved mapping/policy, otherwise fail/ordinary); assert exact `total_targets`, `ok`, `fail`, and `main` exit; prove ordinary post-move links still resolve and missing ordinary post-move links still FAIL. |
| `test_identity_scoped_exemptions_exact_list_and_new_typo_fails` (if baseline §1.1 policy chosen) | fixture with approved identity + newly introduced/line-shifted/retargeted `.cao-tasks/...` typo | Approved identity is reported in independent `exemptions[]`/`skipped[]` inventory with approval ref; new/altered/retargeted/line-shifted findings still FAIL (exit 2); omitted approved identities reported; strict semantics unchanged. |

**Test edit authorization:** D3 must name the authorized test owner; under the
current governing plan **no chunk is authorized to edit tests** (C6 is
read-only; no other chunk's file set includes `tests/`). Only the D3-named
owner may add these tests; C6 may only run them read-only. After authorized
additions, run the full suite and the named tests with safe rc capture:

```bash
set +e
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider \
  tests/test_check_relative_links.py
suite_rc=$?
set -e
[ "$suite_rc" -eq 0 ]

# Once the D3-authorized tests exist (do NOT run/claim before they exist):
set +e
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider \
  tests/test_check_relative_links.py::test_is_skipped_target_root_nested_outside_shapes \
  tests/test_check_relative_links.py::test_root_cao_tasks_target_existing_is_skipped \
  tests/test_check_relative_links.py::test_root_cao_tasks_target_missing_is_skipped \
  tests/test_check_relative_links.py::test_nested_cao_tasks_target_existing_is_skipped \
  tests/test_check_relative_links.py::test_nested_cao_tasks_target_missing_is_skipped \
  tests/test_check_relative_links.py::test_ordinary_missing_link_still_fails_alongside_skipped \
  tests/test_check_relative_links.py::test_outside_root_cao_tasks_target_not_skipped \
  tests/test_check_relative_links.py::test_skipped_target_excluded_json_and_stdout_counts \
  tests/test_check_relative_links.py::test_legacy_warn_and_strict_exit_unchanged \
  tests/test_check_relative_links.py::test_post_move_paths_and_cao_tasks_skipping
new_rc=$?
set -e
echo "new_tests_exit=$new_rc"
[ "$new_rc" -eq 0 ]
```

Record `pytest --collect-only -q` counts before/after; do not invent test
counts or claim PASS for tests that do not exist.

### 5.3 Negative-control probe command (corrected §5.5 defect)

The previous checklist lost the checker's exit status because `rm -rf "$TMP"`
ran before reading `$?` (and under `set -e` could abort before cleanup). Use a
fresh mktemp dir, capture status before cleanup, assert exact findings/exit,
and only then remove:

```bash
set +e
TMP="$(mktemp -d /tmp/opencode/linkneg.XXXXXX)" || exit 1
printf '[x](missing.md)\n' > "$TMP/real.md"
printf '[x](.cao-tasks/gone.md)\n' > "$TMP/task.md"
python3 scripts/check_relative_links.py --root "$TMP" --strict \
  --json "$TMP/out.json" > "$TMP/out.txt" 2>&1
neg_rc=$?
set -e
cat "$TMP/out.txt"
echo "negative_control_exit=$neg_rc"
python3 - "$TMP/out.json" "$neg_rc" <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); rc = int(sys.argv[2])
assert rc == 2, (rc, d)
assert d["fail"] == 1, d
assert len(d["broken"]) == 1 and d["broken"][0]["target"] == "missing.md", d
assert d["warn"] == 0 and d["warnings"] == [], d
# Under drafted count-exclusion: total_targets == 1 (real.md only); task.md
# absent from findings; under an identity-exemption contract assert inventory.
assert d["total_targets"] == 1, d
print("NEGATIVE CONTROL PASS")
PY
neg_check=$?
rm -rf "$TMP"
[ "$neg_check" -eq 0 ]
```

If the approved policy adds an exemptions inventory instead of dropping the
skipped link, replace the `total_targets == 1` assertion with the approved
inventory assertion; never accept `neg_rc` being masked by `rm`.

---

## 6. Gate and diagnostics — fail closed

All commands below are to be run by the authorized executor only; this
planning task ran only read-only inspections and did not edit files. The gate
function is **defined and used in the same shell** (do not paste the function
and test case in separate shells); use fresh `mktemp -d` paths, never a fixed
`/tmp/opencode/link-gate-probe` path, and assert each expected nonzero status
safely.

### 6.1 Strict gate function + asserted cases (one shell)

```bash
set -u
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

run_gate_case() {
  local case_dir="$1" exp_rc="$2" exp_findings="$3" exp_summary="$4" extra_pat="${5:-}"
  local out rc
  set +e
  out="$(run_strict_gate "$case_dir" 2>&1)"
  rc=$?
  set -e
  printf '%s\n' "$out"
  [ "$rc" -eq "$exp_rc" ] || { echo "FAIL $case_dir: rc=$rc expected=$exp_rc" >&2; return 1; }
  printf '%s\n' "$out" | grep -Fq "strict exit=$exp_rc" || { echo "FAIL $case_dir: missing strict exit" >&2; return 1; }
  printf '%s\n' "$out" | grep -Fq "finding count=$exp_findings" || { echo "FAIL $case_dir: finding count mismatch" >&2; return 1; }
  if [ -n "$exp_summary" ]; then
    printf '%s\n' "$out" | grep -Fq "$exp_summary" || { echo "FAIL $case_dir: summary mismatch (expected '$exp_summary')" >&2; return 1; }
  fi
  if [ -n "$extra_pat" ]; then
    printf '%s\n' "$out" | grep -Fq "$extra_pat" || { echo "FAIL $case_dir: missing '$extra_pat'" >&2; return 1; }
  fi
  echo "CASE $case_dir PASS (rc=$rc findings=$exp_findings)"
}

PROBE="$(mktemp -d /tmp/opencode/link-gate-probe.XXXXXX)" || exit 1
trap 'rm -rf "$PROBE"' EXIT
mkdir -p "$PROBE"/clean "$PROBE"/broken "$PROBE"/warn "$PROBE"/notadir
printf '[ok](b.md)\n' > "$PROBE/clean/a.md"; printf '# b\n' > "$PROBE/clean/b.md"
printf '[bad](missing.md)\n' > "$PROBE/broken/a.md"
printf '[future](docs/history/legacy-plans/future.md)\n' > "$PROBE/warn/a.md"
printf 'x\n' > "$PROBE/notadir/file.txt"

set -e
run_gate_case "$PROBE/clean"  0 0 "OK=1  WARN=0  FAIL=0"
run_gate_case "$PROBE/broken" 2 1 "OK=0  WARN=0  FAIL=1" "broken/a.md"
run_gate_case "$PROBE/warn"   2 1 "OK=0  WARN=1  FAIL=0" "docs/history/legacy-plans/future.md"
run_gate_case "$PROBE/notadir/file.txt" 3 0 "" "root is not a directory"
run_gate_case "$PROBE/missing"          3 0 "" "root is not a directory"
```

Notes: `run_gate_case` runs in the same shell after the function definition;
`grep -Fq` checks the exact expected summary/status; each expected nonzero
status is captured via `set +e` + `rc=$?` and asserted; the `trap` cleans the
fresh mktemp probe on exit; no fixed probe path is deleted.

### 6.2 JSON/stdout/exit verification (capture before `cat`)

The previous §8 block ran `cat "$DIAG_OUT"` before echoing `$?`, so it printed
`cat`'s status (0) rather than the checker status, and did not assert
JSON/stdout counts. The corrected fail-closed command:

```bash
DIAG_JSON="$(mktemp /tmp/opencode/links-now.XXXXXX.json)" || exit 1
DIAG_OUT="$(mktemp /tmp/opencode/links-now.XXXXXX.txt)" || exit 1
rm -f "$DIAG_JSON"   # ensure this run creates it; never reuse a stale report

set +e
python3 scripts/check_relative_links.py --root . --strict --json "$DIAG_JSON" \
  >"$DIAG_OUT" 2>&1
diag_rc=$?
set -e
cat "$DIAG_OUT"
echo "diagnostic checker exit=$diag_rc"

python3 - "$DIAG_JSON" "$DIAG_OUT" "$diag_rc" <<'PY'
import json, re, sys
report_path, stdout_path, rc = sys.argv[1], sys.argv[2], int(sys.argv[3])
d = json.load(open(report_path, encoding="utf-8"))
text = open(stdout_path, encoding="utf-8").read()
broken, warnings = d.get("broken"), d.get("warnings")
if not isinstance(broken, list) or not isinstance(warnings, list):
    raise SystemExit("DIAGNOSTIC FAILED: JSON broken/warnings arrays missing")
if len(broken) != d.get("fail") or len(warnings) != d.get("warn"):
    raise SystemExit("DIAGNOSTIC FAILED: JSON counters disagree with arrays")
m = re.search(r"^Scanned (\d+) Markdown files, (\d+) relative link\(s\)\.$", text, re.M)
if not m:
    raise SystemExit("DIAGNOSTIC FAILED: stdout Scanned line missing")
if (int(m.group(1)), int(m.group(2))) != (d["scanned_files"], d["total_targets"]):
    raise SystemExit("DIAGNOSTIC FAILED: stdout scanned/targets disagree with JSON")
m2 = re.search(r"^OK=(\d+)  WARN=(\d+)  FAIL=(\d+)$", text, re.M)
if not m2:
    raise SystemExit("DIAGNOSTIC FAILED: stdout summary line missing")
if tuple(map(int, m2.groups())) != (d["ok"], d["warn"], d["fail"]):
    raise SystemExit("DIAGNOSTIC FAILED: stdout OK/WARN/FAIL disagree with JSON")
expected_rc = 2 if (d["fail"] or d["warn"]) else 0  # --strict is on
if rc != expected_rc:
    raise SystemExit(f"DIAGNOSTIC FAILED: exit {rc} != expected {expected_rc}")
for label, findings in (("broken", broken), ("warnings", warnings)):
    for b in findings:
        missing = {"path", "line", "target", "kind"} - set(b)
        if missing:
            raise SystemExit(f"DIAGNOSTIC FAILED: {label} finding missing {missing}")
print("JSON/stdout/exit cross-check PASS: ok=%d warn=%d fail=%d rc=%d"
      % (d["ok"], d["warn"], d["fail"], rc))
PY
diag_check=$?
rm -f "$DIAG_JSON" "$DIAG_OUT"   # cleanup only after assertions; status already captured
[ "$diag_check" -eq 0 ]
```

On the **actual full root at capture** this is expected to report
`ok=264 warn=0 fail=172 rc=2` (fresh values may shift only as the tree changes;
re-verify). On a frozen fixture, assert the frozen expected identity/count set
from §3; never hardcode a stale count from another tree. Use an independent
exemption-inventory assertion if D1 authorizes one, and compare skipped
identities against Appendix A.

### 6.3 Spot checks (safely capture expected nonzero greps)

```bash
# Snapshot integrity must stay PASS before and after any authorized work
python3 phase5-results/source-snapshot-s24/verify_snapshot.py
# expected: RESULT: PASS, 691/691, identity 07a76158...

# Live typo grep: before authorized Patch B it prints one hit; after, no hit.
# Do NOT treat grep's no-match exit 1 as a script failure without an assertion:
if grep -n 'phase3-wheel极matrix' plans/phase3-linux-targets.md; then
  echo "typo still present (expected before D2 Patch B)"
else
  rc_grep=$?; [ "$rc_grep" -eq 1 ] || exit "$rc_grep"
  echo "no live typo match"
fi

# No .cao-tasks files tracked in the index (expected no output; grep/ls-files rc handled)
[ -z "$(git ls-files .cao-tasks)" ] && echo "no tracked .cao-tasks files" || { echo "FAIL tracked .cao-tasks" >&2; exit 1; }

# Checker is not wired into CI workflows (expected no output)
if grep -rn 'check_relative_links' .github; then
  echo "unexpected CI reference (review)" >&2
else
  rc_grep=$?; [ "$rc_grep" -eq 1 ] || exit "$rc_grep"
  echo "no CI checker reference"
fi
```

No command in this checklist writes to `phase5-results/`; if D6 later
authorizes an evidence output there, use the authorized path and evidence
header requirements — do not create `phase5-results/baseline-pre-patch.txt`
under the old checklist.

---

## 7. Scope guards / non-goals

- **No edits without D1–D5 authorization:** no checker patch, no typo fix, no
  test edits, no snapshot changes, no baseline-doc updates, no reordering.
- **No silent snapshot mutation:** never edit anything under
  `phase5-results/source-snapshot-s24/` including its typo copy; verify with
  `verify_snapshot.py` and keep its identity PASS.
- **No broad skip/no masking:** do not skip all missing targets; do not
  implement the rejected segment-anywhere rule unless explicitly authorized;
  do not downgrade to WARN; keep strict exit semantics for real breakage.
- **No false clean:** while the immutable snapshot typo remains and D5 is
  unresolved, the actual full-root gate is expected to exit 2 with FAIL=1
  after live fixes; report that truth instead of hiding the snapshot or
  claiming exit 0.
- **No stale/fabricated claims:** do not quote 218/133 as full-root current
  counts, do not print `EXIT=...` from the checker, do not claim the old Cargo
  matrix or an unperformed overall PASS.
- **No writes to `phase5-results/` or baseline docs without D6**; keep
  diagnostics in fresh `/tmp/opencode` mktemp paths.
- **Do not change** `WARN_DIR_SEGMENTS` behavior, `SKIP_DIRS` walking, or add
  an unauthorized `SKIP=n`/exemptions schema; any approved exception schema
  must follow baseline §1.1 and be separately reviewed.

---

## 8. Execution order (all steps blocked until D1–D7)

1. **Precondition gate:** confirm D1–D7 recorded by authorized owner(s) in the
   governing plan/decisions record. If any of D1–D5 is missing, **stop —
   blocked**; no patch, test edit, move, or commit.
2. **Integrity + fresh baseline (read-only):** run `verify_snapshot.py`
   (expect PASS); capture actual full-root baseline with §2.1/§6.3 safe rc
   capture; create the frozen live-only input set and pre-patch JSON per §3.1;
   compare fresh finding identities with Appendix A; if drift, report and seek
   re-approval rather than editing the appendix.
3. **Authorized checker/test work (only if D1/D3/D4 allow order):** authorized
   checker owner applies the approved Patch A design (exact-identity contract
   per D1/D7 if an exception is authorized; **not** the rejected broad segment
   rule); authorized test owner adds the §5.2 tests; run pytest with safe rc
   capture, then §5.3 negative control, §6.1 gate cases, §6.2 JSON/stdout
   checks, and §3.2/§3.3 comparisons. Assert exact identities, not only counts.
4. **C3/typo sequencing:** follow governing order C1–C5 before C6 unless D4
   explicitly reordered; authorized owner applies Patch B to the **live**
   `plans/phase3-linux-targets.md:320` only (not snapshot). Re-run fresh full
   root + fresh/frozen post-move checks; treat counts as fresh (§3.5); verify
   snapshot still PASS and untouched.
5. **Full-root gate truth:** run the actual full-root command (§2.1) and report
   its status. With snapshot typo intact and no D5 treatment, expect
   `FAIL=1`/exit 2; if D5 approved a safe treatment, execute exactly that
   authorized treatment and measure fresh; never edit snapshot silently.
6. **Reporting / baseline docs:** collect outputs in declared temp paths (or
   D6-authorized path); only an authorized docs owner may update
   `phase6-link-baseline-s23.md` §8.2 or other baseline records, using fresh
   measured values and not the stale 218/86/133 figures. C6 reports pass/fail
   honestly; no C6 completion claim while blocked or gate red.

---

## 9. Open items / supervisor decision register

1. **D1 checker ownership + policy:** assign an authorized owner/scope and
   choose the exception policy. Resolve **segment-matching decision**: baseline
   §1.1 withdraws/rejects segment-anywhere; if an exception is authorized,
   require exact reviewed identities (Appendix A/D7), anchored real root
   `<repo-root>/.cao-tasks/20261205-phase0-resume/...`, independent omitted
   inventory, and new/altered/typo links still FAIL. Otherwise choose
   source-side edits by an approved source owner and keep checker unmodified.
2. **D2 typo owner:** assign who may edit `plans/phase3-linux-targets.md:320`
   (C3 only if execution-plan scope is amended, or another named owner); C6
   cannot.
3. **D3 test edits:** assign owner for permanent regression tests (current 25
   tests exist; proposed §5.2 tests need authorization and review).
4. **D4 sequencing:** keep C6 after C1–C5 or authorize a reordered run
   (recompute baselines fresh either way).
5. **D5 snapshot treatment:** approve a safe immutable-snapshot treatment;
   status quo means the full-root gate remains red on the snapshot typo.
   Never alter preserved snapshot bytes.
6. **D6 baseline docs/output:** authorize any update to
   `phase6-link-baseline-s23.md` §8.2 or write under `phase5-results/`; until
   then write only to `/tmp/opencode` mktemp.
7. **D7 exact identity list/mapping:** approve Appendix A (85 live identities)
   and any pre/post-C3 source-path mapping; reject broad path patterns.

---

## 10. Grounding (live-read facts)

- `plans/review-phase6-c6-execution-checklist-s24.md` (all 4 required changes).
- `plans/review-phase6-c6-test-matrix-s24.md` (CHANGES_REQUESTED; 25 live
  tests passed there; matrix errors removed here).
- `plans/phase6-execution-plan.md` L155–191 (C3 file set L161–165; C6
  read-only L179–183; dependency edges L191).
- `plans/phase6-link-baseline-s23.md` §1.1/§7 (unapproved exclusion contract;
  rejected segment-anywhere rule; exact identities/anchored root; conditional
  ownership).
- `scripts/check_relative_links.py` (280 lines; resolved-before-count loop
  L185–198; `render_human` L229–242; CLI exit semantics L245–276).
- `tests/test_check_relative_links.py` (231 lines; 25 named tests; verified
  25 passed on 2026-12-17).
- Live full-root scan at **2026-12-17T07:09:49Z** (branch `phase5-parity` @
  `64fae9b`): `Scanned 924 Markdown files, 436 relative link(s).` /
  `OK=264 WARN=0 FAIL=172` / exit 2; JSON snapshot at
  `/tmp/opencode/c6-baseline-live.json` (sha256 `5f1e055b...`, temp only);
  live-only 86 FAIL (85 `.cao-tasks` + 1 typo) and snapshot copy 86 identical
  relative identities.
- `phase5-results/source-snapshot-s24/verify_snapshot.py` → PASS, 691/691 files,
  identity `07a76158...`; snapshot README confirms immutable evidence copies.
- Read-only planning only: no source edits, no git mutations, no benchmarks.

---

## Appendix A — Enumerated skipped identities (85 live `.cao-tasks` findings at capture)

Captured 2026-12-17T07:09:49Z from the live tree (excluding the snapshot).
Each row is `(source repo-relative path, line, kind, target)`; the same 85
relative identities appear once each under
`phase5-results/source-snapshot-s24/tree/` with that prefix added. Only these
exact identities may be considered for an authorized exception (D1/D5/D7);
any new, altered, retargeted, line-shifted or lookalike identity must still
FAIL. The one non-skipped live failure is the typos:
`plans/phase3-linux-targets.md:320 link phase3-wheel极matrix.md` (and its
snapshot copy at `phase5-results/source-snapshot-s24/tree/plans/phase3-linux-targets.md:320`).

| # | Source (repo-relative) | Line | Kind | Target |
|---:|---|---:|---|---|
| 1 | `plans/e6-acceptance-checklist.md` | 3 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 2 | `plans/e6-acceptance-checklist.md` | 8 | link | `../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md` |
| 3 | `plans/e6-acceptance-checklist.md` | 8 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 4 | `plans/e6-acceptance-checklist.md` | 9 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 5 | `plans/e6-acceptance-checklist.md` | 10 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 6 | `plans/e6-acceptance-checklist.md` | 15 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 7 | `plans/e6-acceptance-checklist.md` | 40 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 8 | `plans/e6-acceptance-checklist.md` | 51 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 9 | `plans/e6-acceptance-checklist.md` | 55 | link | `../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md` |
| 10 | `plans/e6-verify-completion.md` | 3 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` |
| 11 | `plans/e6-verify-completion.md` | 14 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` |
| 12 | `plans/e6-verify-completion.md` | 14 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` |
| 13 | `plans/e6-verify-completion.md` | 23 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` |
| 14 | `plans/e6-verify-completion.md` | 23 | link | `../.cao-tasks/20261205-phase0-resume/e6-step3-mac-gate-result.md` |
| 15 | `plans/e6-verify-completion.md` | 37 | link | `../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md` |
| 16 | `plans/e6-verify-completion.md` | 37 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` |
| 17 | `plans/e6-verify-completion.md` | 37 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` |
| 18 | `plans/e6-verify-completion.md` | 37 | link | `../.cao-tasks/20261205-phase0-resume/e6-step2-mac-transfer-result.md` |
| 19 | `plans/e6-verify-completion.md` | 41 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 20 | `plans/e6-verify-completion.md` | 42 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` |
| 21 | `plans/e6-verify-completion.md` | 43 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` |
| 22 | `plans/e6-verify-completion.md` | 43 | link | `../.cao-tasks/20261205-phase0-resume/postfix-gate-a37-short.json` |
| 23 | `plans/e6-verify-completion.md` | 44 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 24 | `plans/e6-verify-completion.md` | 48 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` |
| 25 | `plans/e6-verify-completion.md` | 50 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` |
| 26 | `plans/e6-verify-completion.md` | 51 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` |
| 27 | `plans/e6-verify-completion.md` | 52 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` |
| 28 | `plans/e6-verify-completion.md` | 52 | link | `../.cao-tasks/20261205-phase0-resume/postfix-gate-a37-short.json` |
| 29 | `plans/e6-verify-completion.md` | 53 | link | `../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md` |
| 30 | `plans/e6-verify-completion.md` | 57 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` |
| 31 | `plans/e6-verify-completion.md` | 57 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` |
| 32 | `plans/e6-verify-completion.md` | 59 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 33 | `plans/e6-verify-completion.md` | 59 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` |
| 34 | `plans/e6-verify-completion.md` | 60 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` |
| 35 | `plans/e6-verify-completion.md` | 60 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` |
| 36 | `plans/e6-verify-completion.md` | 61 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` |
| 37 | `plans/e6-verify-completion.md` | 65 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` |
| 38 | `plans/e6-verify-completion.md` | 65 | link | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` |
| 39 | `plans/phase3-abi3-decision.md` | 3 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 40 | `plans/phase3-abi3-decision.md` | 73 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 41 | `plans/phase3-abi3-decision.md` | 127 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 42 | `plans/phase3-linux-targets.md` | 374 | link | `../.cao-tasks/20261205-phase0-resume/e4-execution-result.md` |
| 43 | `plans/phase3-linux-targets.md` | 375 | link | `../.cao-tasks/20261205-phase0-resume/e4-a37-leg-result.md` |
| 44 | `plans/phase3-linux-targets.md` | 376 | link | `../.cao-tasks/20261205-phase0-resume/postfix-linux-wheel-artifact/` |
| 45 | `plans/phase3-remote-runbook-mac.md` | 27 | link | `../.cao-tasks/20261205-phase0-resume/e4-wheel-rebuild-runbook.md` |
| 46 | `plans/phase3-remote-runbook-mac.md` | 29 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 47 | `plans/phase3-wheel-matrix.md` | 15 | link | `../.cao-tasks/20261205-phase0-resume/e4-execution-result.md` |
| 48 | `plans/phase3-wheel-matrix.md` | 15 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 49 | `plans/phase3-wheel-matrix.md` | 19 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 50 | `plans/phase3-wheel-matrix.md` | 25 | link | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` |
| 51 | `plans/phase3-wheel-matrix.md` | 25 | link | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` |
| 52 | `plans/phase3-wheel-matrix.md` | 32 | link | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` |
| 53 | `plans/phase3-wheel-matrix.md` | 34 | link | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` |
| 54 | `plans/phase3-wheel-matrix.md` | 38 | link | `../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md` |
| 55 | `plans/phase3-wheel-matrix.md` | 38 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 56 | `plans/phase3-wheel-matrix.md` | 46 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 57 | `plans/phase3-wheel-matrix.md` | 50 | link | `../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md` |
| 58 | `plans/phase3-wheel-matrix.md` | 57 | link | `../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md` |
| 59 | `plans/phase3-wheel-matrix.md` | 57 | link | `../.cao-tasks/20261205-phase0-resume/e4-execution-result.md` |
| 60 | `plans/phase3-wheel-matrix.md` | 61 | link | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` |
| 61 | `plans/release-cut-workflow.md` | 14 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 62 | `plans/release-cut-workflow.md` | 14 | link | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` |
| 63 | `plans/release-cut-workflow.md` | 18 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 64 | `plans/release-cut-workflow.md` | 19 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 65 | `plans/release-cut-workflow.md` | 19 | link | `../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md` |
| 66 | `plans/release-cut-workflow.md` | 19 | link | `../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md` |
| 67 | `plans/release-cut-workflow.md` | 20 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 68 | `plans/release-cut-workflow.md` | 20 | link | `../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md` |
| 69 | `plans/release-cut-workflow.md` | 20 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 70 | `plans/release-cut-workflow.md` | 21 | link | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` |
| 71 | `plans/release-cut-workflow.md` | 25 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 72 | `plans/release-cut-workflow.md` | 25 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 73 | `plans/release-cut-workflow.md` | 26 | link | `../.cao-tasks/20261205-phase0-resume/final-release-state-audit.md` |
| 74 | `plans/release-cut-workflow.md` | 51 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 75 | `plans/release-cut-workflow.md` | 51 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 76 | `plans/release-cut-workflow.md` | 55 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 77 | `plans/release-cut-workflow.md` | 55 | link | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` |
| 78 | `plans/release-cut-workflow.md` | 57 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 79 | `plans/release-cut-workflow.md` | 61 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 80 | `plans/release-cut-workflow.md` | 61 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 81 | `plans/release-cut-workflow.md` | 62 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 82 | `plans/release-cut-workflow.md` | 63 | link | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` |
| 83 | `plans/release-cut-workflow.md` | 67 | link | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` |
| 84 | `plans/release-cut-workflow.md` | 67 | link | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` |
| 85 | `plans/release-cut-workflow.md` | 67 | link | `../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md` |


*Prepared for session 24 (Phase 6 C6 execution checklist, revised after review).
Read-only; no edits until authorized. All live counts re-verified at
2026-12-17T07:09:49Z; scanned-file count is volatile and must be re-measured.*

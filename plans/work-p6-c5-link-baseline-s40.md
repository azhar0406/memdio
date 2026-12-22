# Work — P6 C5 link baseline (s40, read-only precondition 4)

**Date:** 2026-12-20 · **Session:** s40 · **Mode:** read-only (no commits, no edits to checker/scripts/source/plans)
**Outputs written:** `plans/c5-link-baseline-s40.json` (companion) and this file.
**Revision:** 2026-12-20 post-capture reconciliation added after independent review
`plans/review-p6-c5-link-baseline-s40.md` (CHANGES_REQUESTED). Original capture records remain
preserved as historical evidence.

## 1. Purpose

Phase 6 C5 precondition 4 (`plans/work-phase6-c5-contingency-audit-fix2-s24.md` §6 item 4;
`plans/work-p6-c5-final-s26.md` §7 item 4) requires a **fresh full checker JSON + identity
baseline** including snapshot-tree findings and warnings, plus a selected authorized remediation
route, before C5 acceptance. This document preserves the fresh capture as historical evidence and,
in the dated post-capture reconciliation (§7.1), records the governing route selection and separate
ownership status. Route selection is not execution authorization: this document authorizes no
source edit, retirement/removal, exclusion, or downgrade. At capture the absolute strict gate was
**RED** (exit 2, FAIL=392); C5 acceptance requires a fresh absolute strict gate **FAIL=0 WARN=0
(exit 0, green)** after C6 repairs.

## 2. Environment at capture

| Field | Value |
|---|---|
| cwd | `/home/node/work/memdio` |
| branch | `phase6-archive` |
| HEAD | `6942817a9326aef21821532e5dcf4c9c1c8c9f4c` |
| working-tree status (captured 2026-12-20T09:37:32Z) | 27 entries: 21 `??`, 6 ` M` |

Shared worktree; includes other streams' modifications/untracked files. The 6 modified tracked
files are `decisions.md`, `status.md`, and four `phase5-results/` files — none are this stream's
outputs. The untracked entries are scratch files from other streams.

## 3. Checker tooling

### 3.1 Primary checker — `scripts/check_relative_links.py`

- **SHA-256:** `889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6`
- **Flags:** `--root`, `--json <path>`, `--strict`
- **archive-warn mode:** NOT supported by this script. Its default classifies links resolving under
  `docs/history/legacy-plans/` as `WARN`. No `--archive-warn` flag exists.

### 3.2 Secondary gate — `scripts/c3_link_gate.py`

- **SHA-256:** `8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a`
- **Modes:** `--mode strict` (no FAIL/WARN), `--mode archive-warn` (live FAIL=0; broken links in
  archive-candidate files per `plans/c3-archive-manifest.json` downgraded to allowed WARNs).
- Imports the sanctioned parser from `check_relative_links.py`.

## 4. Commands run (exact)

All run from cwd `/home/node/work/memdio`. Full stdout/stderr captured in the JSON under `captures`.

| # | Command | Started UTC | Ended UTC | Exit | Scanned | Links | OK | WARN | FAIL |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `python3 scripts/check_relative_links.py --root .` | 09:37:12Z | 09:37:14Z | 2 | 7689 | 987 | 595 | 0 | 392 |
| 2 | `python3 scripts/check_relative_links.py --root . --json <tmp>` | 09:37:12Z | 09:37:14Z | 2 | 7689 | 987 | 595 | 0 | 392 |
| 3 | `python3 scripts/check_relative_links.py --root . --strict` | 09:37:12Z | 09:37:14Z | 2 | 7689 | 987 | 595 | 0 | 392 |
| 4 | `python3 scripts/c3_link_gate.py --root . --mode strict --json <tmp>` | 09:38:41Z | 09:38:43Z | 2 | 7690 | 987 | 595 | 0 | 392 |
| 5 | `python3 scripts/c3_link_gate.py --root . --mode archive-warn --manifest plans/c3-archive-manifest.json --json <tmp>` | 09:38:41Z | 09:38:43Z | 2 | 7690 | 987 | 595 | 6 | 386 |

**Count reconciliation:** 595 + 0 + 392 = 987 = total_targets. ✓
**Strict gate state:** RED (exit 2, FAIL=392). Not claimed green.
**Drift note:** check_relative_links scanned 7689 files; c3_link_gate scanned 7690 (+1 concurrent
drift). Counts OK/WARN/FAIL identical across both. Scanned count may differ at execution time.
Post-capture rerun on 2026-12-20 (after the original 392-finding capture) shows repository drift to
FAIL=395 (+3 validator-stream fixture findings, 0 removed); see §7.1 and §10. The original
392-finding capture remains this baseline's historical record and is not overwritten.

## 5. Classification by parent group

| Parent group | FAIL findings | Distinct files |
|---|---:|---:|
| root `plans/` | 102 | 9 |
| `phase5-results/source-snapshot-s24/tree` | 86 | 7 |
| `phase5-results/source-snapshot-final-s24/tree` (mirror) | 86 | 7 |
| `phase5-results/source-snapshot-final-s24/tree/.../source-snapshot-s24/tree` (nested) | 86 | 7 |
| `.pytest-tmp/scratch` | 32 | 32 |
| **Total** | **392** | **62** |

### 5.1 root `plans/` per-file breakdown (102 findings, 9 files)

| Source file | Findings | Target category |
|---|---:|---|
| `plans/e6-verify-completion.md` | 29 | `../.cao-tasks/20261205-phase0-resume/` (missing) |
| `plans/release-cut-workflow.md` | 25 | `../.cao-tasks/20261205-phase0-resume/` (missing) |
| `plans/work-p5-master-evidence-index-s24.md` | 15 | `../.cao-tasks/20261205-phase0-resume/` (missing) |
| `plans/phase3-wheel-matrix.md` | 14 | `../.cao-tasks/20261205-phase0-resume/` (missing) |
| `plans/e6-acceptance-checklist.md` | 9 | `../.cao-tasks/20261205-phase0-resume/` (missing) |
| `plans/phase3-linux-targets.md` | 4 | 3 `.cao-tasks/` + 1 typo `phase3-wheel极matrix.md` |
| `plans/phase3-abi3-decision.md` | 3 | `../.cao-tasks/20261205-phase0-resume/` (missing) |
| `plans/phase3-remote-runbook-mac.md` | 2 | `../.cao-tasks/20261205-phase0-resume/` (missing) |
| `plans/archive/work-p6-merge-map-check-j-s26.md` | 1 | typo `phase3-wheel极matrix.md` |

### 5.2 `.pytest-tmp/scratch` (32 findings)

4 test roots (`full`, `full2`, `full3`, `full4`), each with 8 identical fixture findings
(targets: `nope.md`, `missing.md`, `also-broken.md`, `docs/history/legacy-plans/future.md`,
`images/missing.png`). These are checker self-test scratch directories, not project documentation.

### 5.3 All findings by target category

| Target category | Count |
|---|---:|
| `../.cao-tasks/20261205-phase0-resume/` (missing target) | 355 |
| typo: `phase3-wheel极matrix.md` | 5 |
| `nope.md` (pytest scratch) | 8 |
| `missing.md` (pytest scratch) | 8 |
| `docs/history/legacy-plans/future.md` (pytest scratch) | 8 |
| `also-broken.md` (pytest scratch) | 4 |
| `images/missing.png` (pytest scratch) | 4 |

## 6. Duplicate/snapshot identity analysis

**Canonical identity** = (tree-relative markdown path, line, kind, target), stripping snapshot
copy prefixes and pytest-run root prefix.

| Metric | Value |
|---|---:|
| Total findings | 392 |
| Distinct canonical identities | 110 |
| Identities with multiplicity > 1 | 94 |
| Multiplicity distribution | 94×4, 16×1 |

### 6.1 Snapshot copy identity

The 7 classic live-plan files (86 findings) are copied identically in all three snapshot trees:

| Snapshot tree | Findings | Files | Identical to live | Snapshot-only |
|---|---:|---:|---:|---:|
| `source-snapshot-s24/tree` | 86 | 7 | 86 | 0 |
| `source-snapshot-final-s24/tree/plans` | 86 | 7 | 86 | 0 |
| `source-snapshot-final-s24/tree/.../source-snapshot-s24/tree/plans` (nested) | 86 | 7 | 86 | 0 |

All 86 snapshot findings match live-plan findings exactly (same file, line, kind, target).
The three snapshot trees are byte-identical copies of each other for these 7 files.

### 6.2 Live-only findings (not in any snapshot)

16 findings exist only in the live tree, not in any snapshot:

- 15 in `plans/work-p5-master-evidence-index-s24.md` (lines 769–2074, all `../.cao-tasks/` targets)
- 1 in `plans/archive/work-p6-merge-map-check-j-s26.md` (line 46, typo `phase3-wheel极matrix.md`)

### 6.3 pytest fixture duplication

8 fixture findings repeat across 4 `.pytest-tmp/` test roots (`full`, `full2`, `full3`, `full4`),
producing 32 findings from 8 distinct identities (multiplicity 4 each).

## 7. Warnings

- **Primary checker WARN count:** 0 (both default and `--strict` runs).
- **Primary checker warnings list:** empty.
- **archive-warn run:** 6 findings downgraded from FAIL to allowed WARN (all in archive-candidate
  files per the manifest): 3 in `plans/phase3-abi3-decision.md`, 2 in
  `plans/phase3-remote-runbook-mac.md`, 1 in `plans/archive/work-p6-merge-map-check-j-s26.md`.
  The archive-warn run still reports **live_fail=386**, so the gate exits 2 (RED).

**No exclusion is authorized by this document.** The archive-warn output is recorded for
completeness only; it does not authorize any broad `.cao-tasks` exclusion, does not downgrade
live FAILs, and exit-2 JSON is not a clean gate.

## 7.1 Post-capture reconciliation (2026-12-20)

The original capture records above remain historical evidence of the 2026-12-20T09:37Z capture
(392 findings, 27 status entries, strict gate RED). Dated post-capture reconciliation against
closed decisions (mirrored in JSON `post_capture_reconciliation`):

- **Selected route (decisions.md v1797758855 closed A):** source-side retirement/repairs under
  approved ownership; checker policy unchanged; absolute strict gate must pass. No broad
  exclusions, no checker `SKIP_DIRS`/exception inventory, and no FAIL→WARN downgrade.
- **Separate C6 ownership/order (decisions.md v1797759190 closed A):** C5 drafts its audit trail
  first; the separate C6 verification/remediation stream completes repairs before C5 acceptance;
  absolute strict gate FAIL=0 WARN=0 (exit 0, green) gates C5 acceptance.
- **Route selection vs execution authorization:** route A is selected; this baseline document
  grants **no execution authorization** — no source edit, retirement/removal, exclusion, checker
  change, or downgrade is authorized here. Actual retirement/removal remains subject to approved
  ownership. No exclusion or FAIL→WARN downgrade is authorized.
- **Drift distinction:** the original capture is 392 findings; a post-capture rerun on 2026-12-20
  measured FAIL=395 (see §10), the extra three belonging to the separate validator stream. The
  baseline findings and drift are kept distinct.

## 8. Candidate source-side remediation inventory (route A; all owning source paths)

**Status:** candidate source-side inventory for selected route A only. Actual retirement/repair/
removal requires approved ownership and is **not authorized** by this document or its review.
All actions are source-side; checker policy unchanged; no `SKIP_DIRS`, exclusion, or archive
acceptance alternative is proposed. Owning remediation stream for every path: **C6
verification/remediation stream** (separate from C5; decisions.md v1797759190 closed A). The JSON
`remediation_inventory.by_source_path` carries the exact 62-path mapping with
`remediation_group`, `candidate_action_class`, `candidate_source_action`, and
`owning_remediation_stream` per row.

### 8.1 Root `plans/` group (102 findings, 9 owning paths; stream: C6)

| # | Source path | Findings | Target category | Candidate action class |
|---|---|---:|---|---|
| 1 | `plans/e6-verify-completion.md` | 29 | `.cao-tasks/20261205-phase0-resume/` missing | retire/repair `.cao-tasks` links |
| 2 | `plans/release-cut-workflow.md` | 25 | `.cao-tasks/20261205-phase0-resume/` missing | retire/repair `.cao-tasks` links |
| 3 | `plans/work-p5-master-evidence-index-s24.md` | 15 | `.cao-tasks/20261205-phase0-resume/` missing | retire/repair `.cao-tasks` links |
| 4 | `plans/phase3-wheel-matrix.md` | 14 | `.cao-tasks/20261205-phase0-resume/` missing | retire/repair `.cao-tasks` links |
| 5 | `plans/e6-acceptance-checklist.md` | 9 | `.cao-tasks/20261205-phase0-resume/` missing | retire/repair `.cao-tasks` links |
| 6 | `plans/phase3-linux-targets.md` | 4 | 3 `.cao-tasks/` + 1 typo | retire `.cao-tasks` + fix typo |
| 7 | `plans/phase3-abi3-decision.md` | 3 | `.cao-tasks/20261205-phase0-resume/` missing | retire/repair `.cao-tasks` links |
| 8 | `plans/phase3-remote-runbook-mac.md` | 2 | `.cao-tasks/20261205-phase0-resume/` missing | retire/repair `.cao-tasks` links |
| 9 | `plans/archive/work-p6-merge-map-check-j-s26.md` | 1 | typo `phase3-wheel极matrix.md` | fix typo → `phase3-wheel-matrix.md` |

**Live `plans/` target-category summary:** 100 findings target `../.cao-tasks/20261205-phase0-resume/`
(missing); 2 are the `phase3-wheel极matrix.md` typo.

### 8.2 Three snapshot trees (258 findings; 3 trees × 86)

Candidate source-side action for every owned path in each tree: **retire the snapshot tree copy**
(source-side removal under approved ownership), clearing all 86 findings in that tree without any
checker change. Each tree owns the same 7 copied plan paths (85 `.cao-tasks` targets + 1 typo per
tree): `plans/e6-verify-completion.md`, `plans/release-cut-workflow.md`,
`plans/phase3-wheel-matrix.md`, `plans/e6-acceptance-checklist.md`, `plans/phase3-linux-targets.md`,
`plans/phase3-abi3-decision.md`, `plans/phase3-remote-runbook-mac.md`. Owning stream: C6. Exact
per-path rows are in JSON `by_source_path`.

| # | Snapshot tree root | Paths | Findings | Candidate source-side action | Stream |
|---|---|---:|---:|---|---|
| 1 | `phase5-results/source-snapshot-s24/tree` | 7 | 86 | retire snapshot tree copy (source-side removal) | C6 |
| 2 | `phase5-results/source-snapshot-final-s24/tree` | 7 | 86 | retire snapshot tree copy (source-side removal) | C6 |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree` | 7 | 86 | retire snapshot tree copy (source-side removal) | C6 |

### 8.3 `.pytest-tmp/scratch` group (32 findings; 4 scratch roots × 8)

Candidate source-side action for every owned path in each scratch root: **retire the scratch test
root** (source-side removal under approved ownership), clearing its 8 findings; no `SKIP_DIRS` or
other checker exclusion is proposed. Each root owns the same 8 fixture paths:
`test_broken_image_is_fail0/a.md`, `test_broken_link_is_fail0/a.md`,
`test_broken_reference_definiti0/a.md`, `test_exit_two_when_broken0/a.md`,
`test_json_output0/a.md`, `test_legacy_plans_link_warns_n0/a.md`,
`test_skipped_directories_are_n0/good.md`, `test_strict_promotes_warning_t0/a.md` (under each root).
Owning stream: C6. Exact per-path rows are in JSON `by_source_path`.

| # | Scratch root | Paths | Findings | Candidate source-side action | Stream |
|---|---|---:|---:|---|---|
| 1 | `.pytest-tmp/full` | 8 | 8 | retire scratch test root (source-side removal) | C6 |
| 2 | `.pytest-tmp/full2` | 8 | 8 | retire scratch test root (source-side removal) | C6 |
| 3 | `.pytest-tmp/full3` | 8 | 8 | retire scratch test root (source-side removal) | C6 |
| 4 | `.pytest-tmp/full4` | 8 | 8 | retire scratch test root (source-side removal) | C6 |

## 9. Gate state

| Item | Value |
|---|---|
| C5 precondition 4 | at capture: baseline captured, strict gate RED; post-capture 2026-12-20: route A selected (v1797758855 closed A), separate C6 ownership (v1797759190 closed A), C5 acceptance held for green gate |
| Route selected | A — source-side retirement/repairs under approved ownership; checker policy unchanged |
| C6 ownership/order | separate C6 verification/remediation stream; C5 drafts first; C6 repairs complete before C5 acceptance |
| Execution authorized by this document | none (no source edit/retirement/removal/exclusion/downgrade) |
| Absolute strict at capture | FAIL=392, WARN=0, exit 2 (original historical baseline) |
| Post-capture rerun 2026-12-20 | FAIL=395, WARN=0, exit 2 (+3 validator-stream fixtures; original 392 baseline unchanged) |
| C5 acceptance gate | fresh absolute strict FAIL=0 WARN=0 exit 0 (green) after C6 repairs |
| Exclusions authorized | none |
| Broad `.cao-tasks` exclusion | not authorized |
| FAIL→WARN downgrade | not authorized |
| Exit-2 JSON treated as clean | not authorized |

## 10. Acceptance checks

```text
$ python3 -m json.tool plans/c5-link-baseline-s40.json > /dev/null
JSON OK (exit 0)

$ git diff --check
(no output) rc=0

$ git status --short -- plans/c5-link-baseline-s40.json plans/work-p6-c5-link-baseline-s40.md
?? plans/c5-link-baseline-s40.json
?? plans/work-p6-c5-link-baseline-s40.md

$ python3 scripts/check_relative_links.py --root .   # post-capture rerun 2026-12-20
Scanned 7727 Markdown files, 991 relative link(s).  # 7728 on an immediate later rerun (concurrent drift)
OK=596  WARN=0  FAIL=395   exit 2

$ python3 scripts/check_relative_links.py --root . --strict
OK=596  WARN=0  FAIL=395   exit 2

$ python3 scripts/c3_link_gate.py --root . --mode strict --json <tmp>
OK=596  WARN=0  FAIL=395   exit 2

$ python3 scripts/c3_link_gate.py --root . --mode archive-warn --manifest plans/c3-archive-manifest.json --json <tmp>
OK=596  WARN=6  FAIL=389   exit 2
live_fail=389 live_warn=0 archive_downgraded_warn=6 archive_native_warn=0
```

Original-capture counts reconcile in the JSON captures (595+0+392=987, total 392 findings).
The post-capture rerun drift is +3 validator-stream fixture findings (395, 0 removed); the
original 392-finding capture remains the baseline and is kept distinguishable from current drift.
No files outside the two declared outputs were changed by this stream.
Memory-tool note: `memdio search` failed with "database is locked"; `memdio encode` completed
after a delay. Work continued without blocking on memory search.

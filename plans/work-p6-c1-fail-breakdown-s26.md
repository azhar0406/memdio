# P6-C1-FAIL-BREAKDOWN-S26 — the 101 live and 258 snapshot strict link failures verified

**Task:** verify the 101 live and 258 snapshot strict link failure counts, read-only.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, fixture or evidence file
was edited; no Git-mutating command; no benchmark/build/test. The checker was imported and run in
memory (and also as a plain `--strict` CLI run that wrote nothing).
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`) · root `/home/node/work/memdio`.

**Verdict: both counts confirmed exactly.** A fresh run gives `FAIL=359` = **101 live** (8 tracked
files, all under `plans/`) + **258 snapshot** (3 committed snapshot trees × 86), with **0 failures
outside those two groups**. The fresh 359-row failure set is identical to the retained s26 capture;
all three snapshot trees hold the identical 86 `(file, line, target)` tuples; and 258 reconciles both
as `86 + 86 + 86` and as the audit's `86 older + 172 final` grouping. The gate is unchanged: strict
exits 2.

---

## 1. Claim under test and basis

| Source | What it establishes |
|---|---|
| `plans/phase6-c1-execution-plan-draft-s24.md:325` | “Failures at capture: **101 live `plans/`** + **86** in each of three snapshot layers … = **359**”; names the three roots |
| `plans/phase6-c1-execution-plan-draft-s24.md:344,348,427` | 258 snapshot failures expected unchanged; report “359 (101 live + 258 snapshots)”; global gate blocked at the same split |
| `plans/review-phase6-c1-execution-plan-draft-s24.md:7` | Independent review confirms 101 live + 258 snapshot, with 86 in each of the three exact roots (`source-snapshot-s24/tree`, `source-snapshot-final-s24/tree`, nested `…/final-s24/tree/phase5-results/source-snapshot-s24/tree`) |
| `plans/review-p6-c1-checker-path-audit-s24.md:11` | Same split in a second grouping: “101 live, 86 in the older snapshot and 172 in the final snapshot” (172 = 86 direct + 86 nested) |
| `plans/review-p6-c2-disposition-final-table-s24.md:18` | “the 101 live + 258 archive split holds” |
| `plans/review-p6-c4-linkgate-analysis-s24.md:11` | “359 broken = 101 live + 258 snapshot; of the 101 live, **100** target `.cao-tasks/…`” (+1 typo) |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md:89–92` | “the 101 live failures sit in **8 tracked files, all under `plans/`**” with the per-file counts |
| `scripts/check_relative_links.py:14–16,29,33,181` | Exit codes (`0` clean, `2` broken), `SKIP_DIRS` (includes `.cao-tasks`), `WARN_DIR_SEGMENTS` (`docs/history/legacy-plans`), and `check_root` |

## 2. Method

| Step | Detail |
|---|---|
| Fresh scan | `check_root(Path('.').resolve())` imported from `scripts/check_relative_links.py` (in memory, no output file) |
| CLI cross-check | `python3 scripts/check_relative_links.py --root . --strict` → exit **2**, `Scanned 2712 Markdown files, 890 relative link(s).` / `OK=531  WARN=0  FAIL=359` |
| Retained captures | 8 stored full outputs parsed row-by-row (`path:line kind target -> resolved`) |
| Classification | bucket by source root (live `plans/` vs the 3 snapshot trees vs anything else); count per file; count causes |
| Identity | `cmp`-style byte comparison of the 7 shared files (live + 3 trees) |
| Tracking | `git ls-files --error-unmatch` for every failing file |
| Set equality | fresh `(path, line, target)` tuples vs the retained s26 tuples |

## 3. The counts

### 3.1 Live failures — 101, in 8 tracked files

| File | Failures | Cause |
|---|---:|---|
| `plans/e6-verify-completion.md` | 29 | 29 `.cao-tasks` |
| `plans/release-cut-workflow.md` | 25 | 25 `.cao-tasks` |
| `plans/work-p5-master-evidence-index-s24.md` | 15 | 15 `.cao-tasks` (live-only file) |
| `plans/phase3-wheel-matrix.md` | 14 | 14 `.cao-tasks` |
| `plans/e6-acceptance-checklist.md` | 9 | 9 `.cao-tasks` |
| `plans/phase3-linux-targets.md` | 4 | 3 `.cao-tasks` + **1 typo** (`:320`) |
| `plans/phase3-abi3-decision.md` | 3 | 3 `.cao-tasks` |
| `plans/phase3-remote-runbook-mac.md` | 2 | 2 `.cao-tasks` |
| **Total** | **101** | **100 `.cao-tasks` + 1 typo** |

All 8 files are tracked (`git ls-files --error-unmatch` → 0). No live failure exists outside `plans/`
(`README.md`, `docs/`, `tests/`, `memdio-rs/` contribute 0).

### 3.2 Snapshot failures — 258 = 3 × 86

| Snapshot root | Total | Per-file breakdown |
|---|---:|---|
| `phase5-results/source-snapshot-s24/tree/plans/` | **86** | 29 / 25 / 14 / 9 / 4 / 3 / 2 (same 7 files) |
| `phase5-results/source-snapshot-final-s24/tree/plans/` | **86** | identical |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/` (nested) | **86** | identical |
| **Total** | **258** | 85 `.cao-tasks` + 1 typo per tree |

The three trees hold the **byte-identical** 7 files (`cmp` → equal for all 21 copies; 21/21 tracked).
`work-p5-master-evidence-index-s24.md` is live-only: absent from all three trees, so live is
`86 + 15 = 101` while each tree is 86.

### 3.3 Arithmetic

`101 + 258 = 359`; `86 × 3 = 258`; `86 + 15 = 101`; `4 × (29+25+14+9+4+3+2) = 344`; `344 + 15 = 359`.

## 4. Independent corroboration

### 4.1 Fresh run vs retained captures

| Capture | Size (B) | Header `Scanned` | Rows | Live | s24 tree | final tree | nested tree | Other |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh in-memory (this task) | — | 2,709 | 359 | 101 | 86 | 86 | 86 | 0 |
| fresh CLI `--strict` (this task) | — | 2,712 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/home/node/tmp/opencode/link-strict-s26.txt` | 106,250 | 2,658 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/home/node/tmp/opencode/links_fix.txt` | 106,238 | 2,685 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/home/node/tmp/opencode/q5-link-check.txt` | 106,238 | 2,599 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/home/node/tmp/opencode/c4link_gaps.out` | 106,238 | 2,610 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/home/node/tmp/opencode/c6_links.txt` | 106,238 | 2,609 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/home/node/tmp/opencode/link-strict-live-s25b.txt` | 106,238 | 2,394 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/home/node/tmp/opencode/link-strict-live-s25.txt` | 106,238 | 2,389 | 359 | 101 | 86 | 86 | 86 | 0 |
| `/tmp/opencode/c2q2_linkcheck.out` | 106,238 | 2,451 | 359 | 101 | 86 | 86 | 86 | 0 |

Every capture reports the same `OK=531  WARN=0  FAIL=359` and decomposes it the same way. The
scanned-Markdown count drifts with concurrent plan writing (2,389 → 2,712, and a final confirmation
minutes later read 2,718) while targets (`890`) and all failure counts stay fixed.

### 4.2 Set equality and duplication

- Fresh failure set vs retained s26 capture: **359 vs 359**, `only_fresh = 0`, `only_saved = 0`.
- Each tree's 86 `(file, line, target)` tuples are **identical across the three trees**.
- Live's 86 non-master tuples are **identical** to each tree's 86; the extra 15 are the live-only
  master-evidence-index findings. So all 258 snapshot findings are exact copies of 86 live findings.
- Distinct targets: **22** overall (21 `.cao-tasks` paths + the 1 typo) — the same 22 appear in every
  layer, i.e. the snapshot trees introduce no new broken target.
- Exactly 4 copies of each of the 7 files exist outside `.git` (live + 3 trees); no fifth copy, and no
  other `source-snapshot` tree contains any of them.

### 4.3 Gate semantics

`check_root` skips `.cao-tasks` (`.gitignore:174`; `SKIP_DIRS` at `check_relative_links.py:29`), so the
21 absent targets fail; `docs/history/legacy-plans` is the only warn-producing prefix and `WARN=0`.
Fresh strict exit code is **2** — the gate is red exactly as recorded.

## 5. Reconciling the alternative groupings

| Partition | Arithmetic | Verdict |
|---|---|---|
| live vs snapshot (this task) | 101 + 258 = 359 | ✓ |
| older vs final snapshot | 86 + 172 (= 86 direct + 86 nested) = 258 | ✓ |
| containment per tree | 86 + 86 + 86 = 258 | ✓ |
| cause (C4 fix2) | 258 snapshot occurrences + 100 live `.cao-tasks` + 1 live typo = 359 | ✓ |
| cause by layer (this run) | live 100+1; each tree 85+1 | ✓ |
| distinct vs occurrence | 22 distinct targets; 359 occurrences (344 in 4 copies of 7 files + 15 master-only) | ✓ |

## 6. Caveats

1. **Occurrences, not distinct defects.** 101 live and 258 snapshot are occurrence counts; the distinct
   live tuple set is 86 + 15 master-only, and there are 22 distinct broken targets.
2. **Scanned-file drift.** The walked corpus moves as agents write Markdown (2,389–2,718 observed); the
   totals 890/531/0/359 and the 101/258 split were stable in all 11 captures. Re-capture at execution.
3. **“Live” here means working-tree files outside the snapshot trees.** All 8 are tracked and under
   `plans/`; there are no untracked-file failures and no live failures outside `plans/`.
4. **Shared worktree.** `git status --porcelain` shows 328 entries from concurrent agents; nothing was
   staged, committed or modified by this task.
5. **Descriptive only.** No link was fixed, skipped, moved or rewritten; the strict gate remains red
   (`FAIL=359`, exit 2).

## 7. Result

| Group | Count | Composition |
|---|---:|---|
| Live (`plans/`, 8 tracked files) | **101** | 100 `.cao-tasks` + 1 typo |
| Snapshot (`source-snapshot-s24` tree) | **86** | 85 + 1 typo |
| Snapshot (`source-snapshot-final-s24` tree) | **86** | 85 + 1 typo |
| Snapshot (nested s24-in-final tree) | **86** | 85 + 1 typo |
| **Snapshot total** | **258** | 3 × 86 = 86 + 172 |
| **Grand total** | **359** | `FAIL=359`, `OK=531`, `WARN=0`, exit 2 |

**101 and 258 are confirmed exactly** and independently (fresh in-memory scan, fresh CLI run, 8 retained
captures, identical failure-set comparison, byte-identical tree copies and Git tracking checks).
Read-only respected: only this report was written; no source, plan, decision, fixture or evidence file
changed; no Git mutation; no benchmark.

---

*Read-only verification. All values are capture-time facts at HEAD `e1b9066` on the shared worktree.*
# P6-C1-LINK-FAIL-LIST-S26 — the 359 strict link failures classified by directory

**Task:** classify the 359 strict link failures by directory (read-only).
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file was
edited; no Git-mutating command; no benchmark. The fresh checker run was done **in memory** by
importing `scripts/check_relative_links.py` (`check_root`), so not even a scratch file was created.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), root `/home/node/work/memdio`.

**Verdict: 359 reproduced exactly; classification complete.**
The 359 failures come from only **4 source directories**: `plans/` (101, from 8 files) and three
committed snapshot trees (86 each = 258). By cause they are **355 occurrences of 21 distinct links
into the absent `.cao-tasks/20261205-phase0-resume/` directory** plus **4 occurrences of 1 genuine
typo** (`phase3-wheel极matrix.md` in `plans/phase3-linux-targets.md:320` and its three snapshot
copies). `README.md`, `docs/`, `tests/` and `memdio-rs/` contribute **zero** failures.

---

## 1. Method and reproduction

| Step | Detail |
|---|---|
| Checker | `scripts/check_relative_links.py` (9,593 B), `--root . --strict` form of the gate |
| Retained capture | `/tmp/opencode/c2q2_linkcheck.out` — 106,238 B, 362 lines: `Scanned 2451 Markdown files, 890 relative link(s).` / `OK=531  WARN=0  FAIL=359` / `BROKEN:` + 359 rows |
| Fresh re-run (in memory) | `check_root(Path('.'))` at capture: `scanned=2672`, `total_targets=890`, `OK=531`, `WARN=0`, **`FAIL=359`** |
| Set equality | The fresh failure set `(source path, line, target)` is **identical** to the retained 359: `only saved = 0`, `only fresh = 0` |

The scanned-file count grew from 2,451 to 2,672 (concurrent plan writers) while every total
(`890` targets / `531` OK / `0` WARN / `359` FAIL) stayed the same — no new relative link was added.

All 359 findings are of kind `link` (no `image` or `definition` failures).

---

## 2. Classification by source directory

Source paths are repository-relative. “Files” = distinct Markdown files containing failures.

| # | Source directory | Failures | Share | Files |
|---|---|---:|---:|---:|
| 1 | `plans/` (live working set) | **101** | 28.1 % | 8 |
| 2 | `phase5-results/source-snapshot-s24/tree/plans/` | **86** | 24.0 % | 7 |
| 3 | `phase5-results/source-snapshot-final-s24/tree/plans/` | **86** | 24.0 % | 7 |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/` (doubly nested copy) | **86** | 24.0 % | 7 |
| | **Total** | **359** | 100 % | 8 live + 21 snapshot copies |

No other directory appears: `README.md`, `docs/`, `tests/`, `memdio-rs/`, `plans/archive/` and the
repo root contribute 0 failures.

---

## 3. Classification by source file

### 3.1 Live (`plans/`) — 101 failures in 8 files, all tracked

| File | Failures | Main cause |
|---|---:|---|
| `plans/e6-verify-completion.md` | 29 | absent `.cao-tasks` targets |
| `plans/release-cut-workflow.md` | 25 | absent `.cao-tasks` targets |
| `plans/work-p5-master-evidence-index-s24.md` | 15 | absent `.cao-tasks` targets |
| `plans/phase3-wheel-matrix.md` | 14 | absent `.cao-tasks` targets |
| `plans/e6-acceptance-checklist.md` | 9 | absent `.cao-tasks` targets |
| `plans/phase3-linux-targets.md` | 4 | 3 absent `.cao-tasks` + **1 typo** (`:320`) |
| `plans/phase3-abi3-decision.md` | 3 | absent `.cao-tasks` targets |
| `plans/phase3-remote-runbook-mac.md` | 2 | absent `.cao-tasks` targets |

### 3.2 Snapshot trees — 86 failures per tree, 7 files each

Each of the three trees contains exactly the same seven files with the same counts:
`e6-verify-completion.md` 29, `release-cut-workflow.md` 25, `phase3-wheel-matrix.md` 14,
`e6-acceptance-checklist.md` 9, `phase3-linux-targets.md` 4 (3 + the typo), `phase3-abi3-decision.md`
3, `phase3-remote-runbook-mac.md` 2 = **86**. `work-p5-master-evidence-index-s24.md` is **live-only**
(absent from all three snapshot trees), which is why live is 101 and each snapshot is 86.

Verified: for all seven files the live copy and every snapshot copy are **byte-identical**
(`cmp` → same), and all four copies are tracked. So the 258 snapshot failures are exact duplicates
of live link text, not independent defects.

---

## 4. Classification by target directory / cause

| Cause | Occurrences | Distinct targets | Target directory | Status |
|---|---:|---:|---|---|
| Links into the absent session-artifact directory | **355** | **21** | `.cao-tasks/20261205-phase0-resume/` | directory **absent** |
| One misspelled sibling filename | **4** | **1** | `plans/phase3-wheel极matrix.md` | target **absent**; real file `plans/phase3-wheel-matrix.md` exists |

### 4.1 Absent `.cao-tasks/20261205-phase0-resume/` — 355 occurrences, 21 targets

- The referenced directory does not exist (`ls .cao-tasks/20261205-phase0-resume` → “No such file or
  directory”). `.cao-tasks/` itself exists but currently holds only `verification/`
  (`dev-mcp-probe*.md`, `permission-probe.txt`).
- The path is gitignored (`.gitignore:174` `.cao-tasks/`), so these targets are not part of the
  repository’s tracked content.
- Top targets (occurrences, all trees combined):

| Target (relative to `plans/` and each snapshot `plans/`) | Occurrences |
|---|---:|
| `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | 77 |
| `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | 40 |
| `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | 32 |
| `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | 28 |
| `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | 28 |
| `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | 24 |
| `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` | 16 |
| `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` | 16 |
| … 13 further targets (12–4 occurrences each) | 94 |
| **Total** | **355** |

### 4.2 The one genuine typo — 4 occurrences of 1 target

`plans/phase3-linux-targets.md:320` links to `phase3-wheel极matrix.md` (CJK character `极` inserted
in the name), which does not exist; the intended file `plans/phase3-wheel-matrix.md` does exist
(11,426 B). The same line is duplicated in the three snapshot copies of the file, giving 4
occurrences in total (1 live + 3 snapshot).

---

## 5. Consistency checks

| Check | Result |
|---|---|
| Retained 359 vs fresh run | identical `(path, line, target)` set — 359/359 |
| C1 plan baseline (`phase6-c1-execution-plan-draft-s24.md:346,348,427`: “101 live + 258 snapshots”) | matches exactly (101 + 86×3) |
| Prior C4 baseline (`phase6-c4-execution-checklist-rewrite-fix2-s24.md:81–95`) | matches exactly: 258 snapshot + 100 absent-`.cao-tasks` + 1 real broken = 359, with the same per-file counts |
| Snapshot copies of the 7 files | byte-identical to live (`cmp`), all tracked |
| Failures outside the 4 directories | none |

## 6. Caveats

1. **Occurrences vs distinct links.** 359 is the occurrence count: 258 of them are copies inside
   committed snapshot trees. The distinct-defect count is **22 targets** (21 absent `.cao-tasks`
   paths + 1 typo).
2. **Live drift.** The checker walks every `*.md` under the root, so the scanned-file count moves
   with concurrent writing (2,451 → 2,672 between the retained capture and this run). The totals were
   unchanged at capture, but the number must be re-captured at execution time, not carried forward.
3. **Gate status is unchanged.** This classification is descriptive only; the strict gate remains
   red (`FAIL=359`, exit 2) and no fix, skip, move or link rewrite was performed.
4. **Minor wording drift in the C4 baseline.** `phase6-c4-execution-checklist-rewrite-fix2-s24.md:86`
   says `.cao-tasks/` “is gitignored (`.gitignore:174`) and absent”. Live, `.cao-tasks/` **exists**
   (containing only `verification/`); the referenced `20261205-phase0-resume/` subdirectory is what is
   absent. The 355 failure count and the classification are unaffected.

## 7. Result

| Group | Failures | % |
|---|---:|---:|
| `plans/` live | 101 | 28.1 |
| `phase5-results/source-snapshot-s24/tree/plans/` | 86 | 24.0 |
| `phase5-results/source-snapshot-final-s24/tree/plans/` | 86 | 24.0 |
| nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/` | 86 | 24.0 |
| **Total** | **359** | **100** |

By cause: **355** absent-`.cao-tasks` occurrences (21 distinct targets) + **4** occurrences of the
single `phase3-wheel极matrix.md` typo. Classification complete; no files changed.

---

*Read-only classification. Only this report was written; the checker was executed in memory and the
retained capture was read, not modified. No Git-mutating command, no benchmark. All counts are
capture-time facts on the shared worktree.*
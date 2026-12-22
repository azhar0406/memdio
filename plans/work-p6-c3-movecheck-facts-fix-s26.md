# P6-C3-MOVECHECK-FACTS-S26 (revised) — 9 Historical Leads & 12 LIVE_SET Sizes (live verify)

**Task:** Verify the 9 historical leads and the 12 LIVE_SET file sizes from
`plans/work-p6-c3-move-set-s26.md` live.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report was written. Inventory was computed in-memory (Python `os.path.getsize`
+ `hashlib`); the plan's own script was not run. Originally produced as
`plans/work-p6-c3-movecheck-facts-s26.md`, then revised per review
`plans/review-work-p6-c3-movecheck-facts-s26.md` (CHANGES_REQUESTED, 2 changes).
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**All 9 historical leads and all 12 LIVE_SET files exist, are tracked, and match their declared
sizes byte-for-byte.** 21/21 sizes match; 21/21 unmodified relative to HEAD `e1b9066`. No missing
path, no size drift. (Existence confers no move authority — fix3 reclassification — as noted in the
source plan.)

## 1. The 9 historical leads (declared vs live size, on disk, tracked)

All paths resolve under `plans/`.

| # | File | Declared | Live | Tracked | Match |
|---:|---|---:|---:|:---:|:---:|
| 1 | `plans/e6-acceptance-checklist.md` | 9,758 | 9,758 | yes | ✓ |
| 2 | `plans/e6-verify-completion.md` | 15,172 | 15,172 | yes | ✓ |
| 3 | `plans/phase3-abi3-decision.md` | 22,008 | 22,008 | yes | ✓ |
| 4 | `plans/phase3-linux-targets.md` | 24,432 | 24,432 | yes | ✓ |
| 5 | `plans/phase3-wheel-matrix.md` | 11,426 | 11,426 | yes | ✓ |
| 6 | `plans/phase4-orchestration-spec.md` | 32,121 | 32,121 | yes | ✓ |
| 7 | `plans/phase4-runbook-mac.md` | 25,892 | 25,892 | yes | ✓ |
| 8 | `plans/release-cut-workflow.md` | 12,448 | 12,448 | yes | ✓ |
| 9 | `plans/review-phase3-ci-matrix-analysis-20261212.md` | 3,619 | 3,619 | yes | ✓ |

**9/9 match.** (Short sha256 prefixes: `aeafc29a`, `98d9bd18`, `c2556350`, `e9ca134b`, `feb8f81f`,
`ee31bc31`, `d1e716cc`, `297ae3d6`, `667559a9`.)

## 2. The 12 LIVE_SET files (declared vs live size, on disk, tracked)

| # | File | Declared | Live | Tracked | Match |
|---:|---|---:|---:|:---:|:---:|
| 1 | `plans/phase-plan.md` | 13,200 | 13,200 | yes | ✓ |
| 2 | `plans/phase-plan-r5.md` | 54,803 | 54,803 | yes | ✓ |
| 3 | `plans/phase6-execution-plan.md` | 22,875 | 22,875 | yes | ✓ |
| 4 | `plans/phase6-docs-consolidation-plan.md` | 22,873 | 22,873 | yes | ✓ |
| 5 | `plans/phase6-ops-docs.md` | 32,963 | 32,963 | yes | ✓ |
| 6 | `plans/phase6-dryrun-path-audit.md` | 10,067 | 10,067 | yes | ✓ |
| 7 | `plans/phase6-readiness-s23.md` | 25,712 | 25,712 | yes | ✓ |
| 8 | `plans/phase6-c2-rulings-brief.md` | 11,316 | 11,316 | yes | ✓ |
| 9 | `plans/phase6-c3-prep-s23.md` | 22,601 | 22,601 | yes | ✓ |
| 10 | `plans/stale-claims-inventory.md` | 19,496 | 19,496 | yes | ✓ |
| 11 | `plans/stale-claims-recheck.md` | 19,995 | 19,995 | yes | ✓ |
| 12 | `plans/readme-link-check-20261212.md` | 4,200 | 4,200 | yes | ✓ |

**12/12 match.** (Short sha256 prefixes: `624901483`, `5c61b795851d`, `6ee16d972a12`, `d52802d0f0bb`,
`21a122e47453`, `87cf234e47a0`, `fce8f25cf7a2`, `43bbb12ec15c`, `a7dba37963e0`, `4b7691538829`,
`d8cb406308b0`, `5104b68f3ef8`.)

## 3. Tracked-state accuracy

`git ls-files <path>` (plain, authoritative — see methodology note) confirms all 21 files are tracked.
`git status --porcelain -- <all 21 paths>` is empty, so all 21 are **unmodified** relative to HEAD
`e1b9066`. No path is missing, and there is no archive-basename collision affecting these names.

## 4. Methodology note

- On the live Git **2.39.5**, `git ls-files -h` lists `--error-unmatch` but no `-q` option. Both
  `git ls-files -q <path>` and `git ls-files --error-unmatch -q <path>` return a usage error with
  **rc=129** even for known-tracked files. Omitting `-q` returns **rc=0**:
  `git ls-files --error-unmatch -- <path>` exits 0 for all 21 tracked files. The rc=129 is therefore
  explained by an **unsupported option** (`-q`), not an environment-specific tracking failure. Plain
  `git ls-files <path>` (exit 0 + path echoed) is authoritative; `--error-unmatch -- <path>` is a valid
  alternative confirming tracked state without the spurious `-q` error.
- Sizes were read live with `os.path.getsize`; sha256 prefixes are short-sha evidence only.

## 5. Read-only confirmation

`git status --porcelain --untracked-files=no` (tracked-only) shows only the pre-existing ` M status.md`
(shared-worktree baseline, untouched by this task). Unqualified `git status --porcelain` is broader
(it includes this task's own report and hundreds of other untracked files — 998 lines — so it is not
the basis for a tracked-only status claim). Scoped to this task, the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run; no benchmark
was executed.

## 6. Conclusion

The move-set plan's two sets verify live: **9/9 historical leads** and **12/12 LIVE_SET** files exist
on disk, are tracked, and match their declared sizes exactly (21/21 match, 0 missing, 0 drift). All
21 are unmodified at HEAD `e1b9066`. The declared sizes are confirmed accurate. The two review-required
corrections are applied: the `-q` diagnosis now attributes rc=129 to an unsupported option (with
`--error-unmatch -- <path>` as the supported form), and the whole-worktree status claim is now scoped
to the tracked-only command `git status --porcelain --untracked-files=no` (quote: ` M status.md`
only), with the unqualified status explicitly disclaimed. No inventory result changes.

---

**Report file:** `plans/work-p6-c3-movecheck-facts-fix-s26.md`

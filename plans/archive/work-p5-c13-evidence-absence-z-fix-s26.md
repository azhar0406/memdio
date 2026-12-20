# P5-C13-EVIDENCE-ABSENCE-Z-FIX-S26 — c13* in phase5-results: empty find / git ls-files results

**Task:** Check `find` / `git ls-files` for `c13*` in `phase5-results` and record the (empty)
results with exit codes.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision or evidence file was
edited; no Git mutation; no network; no benchmark. The checks are static filesystem / index reads.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Handoff / summary reference:** this report (`plans/work-p5-c13-evidence-absence-z-fix-s26.md`)
is the assigned report for P5-C13-EVIDENCE-ABSENCE-Z-S26. It supersedes the earlier unreviewed
draft `plans/work-p5-c13-evidence-absence-z-s26.md`, whose handoff summary referenced an unrelated
C16 draft-lines report; the review of that draft (`plans/review-work-p5-c13-evidence-absence-z-s26.md`)
required this correction.

## 1. The checks (live, with exit codes)

| Check | Command | Exit code | Output |
|---|---|---:|---|
| **find** (top-level) | `find phase5-results -maxdepth 1 -name 'c13*' -print` | **0** | **0 lines** (empty) |
| **find** (any depth) | `find phase5-results -iname 'c13*' -print` | **0** | **0 lines** (empty) |
| **git ls-files** | `git ls-files -- 'phase5-results/c13*'` | **0** | **0 lines** (empty) |
| **ls** (confirm) | `ls -d phase5-results/c13*` | **2** | `ls: cannot access 'phase5-results/c13*': No such file or directory` |

- **`find`** exits **0** with **no output** for both the top-level (`-maxdepth 1`) and any-depth
  searches — there is **no** file or directory named `c13*` anywhere under `phase5-results/`.
- **`git ls-files`** exits **0** with **no output** — there is **no** git-tracked file matching
  `phase5-results/c13*`.
- **`ls`** exits **2** (no match / no such file) — corroborating the empty result at the shell level.

## 2. Observed top-level prefix presence (prefix-level observation, not per-criterion proof)

From a live `ls phase5-results/` at capture time, the top-level evidence-artifact prefixes present
are: `c1`, `c2`, `c3`, `c4`, `c5`, `c6`, `c7`, `c8`, `c9`, `c10`, `c11`, `c12`, `c14`, `c15`, `c16` —
and no `c13*`. The review noted that the original draft asserted "every other criterion has one or
more local evidence files" as a completeness claim; this report states only the observed prefix-level
listing above. It does not certify per-criterion completeness, and it does not assert that absence of
`c13*` is "expected."

## 3. Sourced status: CI-only and blocked (observed/sourced, not "expected")

- **Criterion 13 is CI-produced** per `plans/phase5-exit-criteria.md:17`: "CI parity matrix is green
  for every claimed target. Proof: `.github/workflows/parity.yml` ... `gh run list ...` ... **CI
  runners; no benchmark host.**" (`phase5-results/INDEX.md:54`: "**CI-ONLY:** c13 (needs `gh` on a
  machine that can run parity.yml).")
- **Criterion 13 is NOT APPROVED and is BLOCKED (CI-only)** per `plans/work-p5-c13-approval-status-s26.md`
  (bottom line, top table): no C13 evidence files exist on disk (`phase5-results/c13-parity-ci-run.json`,
  `phase5-results/ci/<run-id>/matrix-jobs.json` and the whole `phase5-results/ci/` directory are
  absent); no green Parity run has ever existed (31 runs, 0 success; newest still `queued`); no
  review approves criterion 13; latest C13 review is CHANGES_REQUESTED.
- No CI run metadata is readable in this sandbox (no network / `gh`), so the CI-side evidence is not
  locally capturable here. Local work that exists for C13 is under `plans/`, not under
  `phase5-results/`.

These are the sourced status facts. What the original draft asserted — that the absence of `c13*`
files is "**expected**," or that the absence is safe because C13 "does not produce" a local capture
— is **not** proven by the live checks or by the sourced status records, and is removed.

## 4. Conclusion

`find` (exit **0**) and `git ls-files` (exit **0**) both return **0 matching entries** for `c13*`
under `phase5-results/` (corroborated by `ls`, exit **2**). **Observed facts:** no `c13*` file is
present in the worktree or the git index; no `phase5-results/ci/` directory exists. **Sourced status:**
criterion 13 is the CI-only criterion (`phase5-exit-criteria.md:17`; `INDEX.md:54`) and is NOT APPROVED
and BLOCKED as CI-only (`work-p5-c13-approval-status-s26.md`). **Removed:** the unsupported
assertion that this absence is "expected." The sourcing records describe CI-only/blocked status,
not a proof that the local absence is expected or that every other criterion necessarily has local
evidence.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*

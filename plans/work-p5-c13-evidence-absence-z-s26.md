# P5-C13-EVIDENCE-ABSENCE-Z-S26 — c13* in phase5-results: empty find / git ls-files results

**Task:** Check `find` / `git ls-files` for `c13*` in `phase5-results` and record the (empty)
results with exit codes.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision or evidence file was
edited; no Git mutation; no network; no benchmark. The checks are static filesystem / index reads.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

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

## 2. The c* gap (context)

The top-level `phase5-results/` evidence artifacts present (by criterion prefix) are:

`c1`, `c2`, `c3`, `c4`, `c5`, `c6`, `c7`, `c8`, `c9`, `c10`, `c11`, `c12`, `c14`, `c15`, `c16`.

**`c13` is the missing criterion.** Every other criterion (1–12, 14, 15, 16) has one or more local
evidence files; **criterion 13 has none** in `phase5-results/`.

## 3. Why the absence is expected

- Criterion 13 is the **CI matrix** criterion (the `.github/workflows/parity.yml` 16-cell CI run —
  2 OS × 4 Python × 2 Rust). Its proof is a **GitHub Actions CI run**, not a locally-captured
  command output, so it does **not** produce a local `phase5-results/c13*.txt` evidence file.
- Consistent with this session's C13 notes: no CI run metadata is readable in this sandbox (no
  network / `gh`), and the CI evidence is therefore **BLOCKED / not locally capturable**. The local
  work that *does* exist for C13 is under `plans/` (e.g. `work-p5-c13-workflow-jobs-p-s26.md`, the
  workflow/job audit), not under `phase5-results/`.

## 4. Conclusion

`find` (exit **0**) and `git ls-files` (exit **0**) both return **0 matching entries** for `c13*`
under `phase5-results/` (confirmed by `ls`, exit **2**). **Criterion 13 has no local evidence file** —
expected, because C13 is a CI-matrix criterion whose proof is a GitHub Actions run (not a local
capture), and no CI metadata is available in this offline sandbox. **0 c13* files present; the
absence is documented and consistent with the BLOCKED C13 status.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*
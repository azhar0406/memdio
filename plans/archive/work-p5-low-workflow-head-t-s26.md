# P5-LOW-WORKFLOW-HEAD-T-S26 — .github/workflows/parity.yml first 6 lines (live verify)

**Task:** Print the first 6 lines of `.github/workflows/parity.yml` verbatim.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report was written.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

`.github/workflows/parity.yml` exists at the branch tip and is tracked. The first 6 lines,
verbatim (byte-verified with `od -c` — no leading/trailing whitespace, each line terminated by a
single LF):

```
name: Parity

on:
  push:
  pull_request:
  workflow_dispatch:
```

Line 1: `name: Parity`
Line 2: (empty)
Line 3: `on:`
Line 4: `  push:`
Line 5: `  pull_request:`
Line 6: `  workflow_dispatch:`

## Live metadata

- Path: `.github/workflows/parity.yml` (repo root)
- Size: 8,744 B
- Lines: 217
- Permissions: 644
- mtime: 2026-12-17 07:15:10 (UTC)
- Tracked: yes (`git ls-files .github/workflows/parity.yml` → `.github/workflows/parity.yml`)
- Unmodified relative to HEAD `e1b9066` (the file shows no `M` in `git status --porcelain`; the
  only tracked working-tree change in the repo is the pre-existing ` M status.md`).
- sha256: `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb`
- Last touched: `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`

Note on the scope: this is a verbatim-lines existence/metadata record only — it confers no
certification that the workflow is correct, that it is consistent with the ci.yml or other matrix
artifacts, or that it will pass.

---

**Report file:** `plans/work-p5-low-workflow-head-t-s26.md`

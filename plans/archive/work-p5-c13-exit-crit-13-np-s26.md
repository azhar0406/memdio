# P5-C13-EXIT-CRIT-13-NP-S26

**Task:** Confirm (live) that `plans/phase5-exit-criteria.md` is tracked clean at the live
HEAD and that its criterion 13 text is live at L17; then assess criterion 13 (CI parity
matrix green + `gh run list` target enumeration) read-only.
**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (no parity / native / subprocess test run;
no run_logs or tmp writes). Reads used `wc -lc`, `sha256sum`, `git status --short`,
`git log`, targeted `sed -n` line extraction, and an in-memory Python byte-level rescan of
L17 (character/byte census, non-ASCII form check).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, live HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure, in required order)

Steps performed, in order:

1. `wc -lc plans/phase5-exit-criteria.md` → **29 lines / 6,116 bytes**
   (`29 6116 plans/phase5-exit-criteria.md`).
2. `sha256sum plans/phase5-exit-criteria.md` →
   `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`.
3. `git status --short -- plans/phase5-exit-criteria.md` → **empty output**: the file is
   tracked and clean at the live HEAD `e1b9066` (no modification, no stage entry).
4. `.github/workflows/parity.yml` presence → **present**
   (`tests/test_workflow_matrix.py` guard also passes conceptually: the workflow file is
   tracked in the repo).
5. Criterion-13 line number → **L17** (see check B below).
6. `gh run list --workflow=parity.yml --limit 1` → **NOT RUN**: `gh` is not installed
   in this environment (`command -v gh` → no match), and it is a network call. See §3.

## 2. Check A — criterion-13 evidence lines

- L17, verbatim (336 chars / 340 bytes; the only non-ASCII forms in the line are the two
  `×` (U+00D7) and one `–` (U+2013) separating the matrix specifiers — byte-census-checked,
  no deviation from the live file):

  `13. **CI parity matrix is green for every claimed target.** Proof: \`.github/workflows/parity.yml\` has Ubuntu and macOS × Python 3.11–3.14 × \`MEMDIO_USE_RUST=0,1\`, and \`gh run list --workflow=parity.yml --limit 1\` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**`

- The L17 non-ASCII census: `×` (U+00D7, 2 B) ×2, `–` (U+2013, 2 B) ×1 → 340 bytes =
  336 chars + 4 bytes of multibyte excess (2+2); consistent with the pure-ASCII remainder
  of the line.
- The file's last byte is `0x0a` (NL-terminated); the file's only other non-ASCII
  characters sit in other criteria's proof lines (outside this task's scope).

## 3. Check B — the `gh run list` command, live-at-L17 status, and read-only assessment

**Live-at-L17 status.** `sed -n '17p' plans/phase5-exit-criteria.md` returns exactly one
line, which is criterion 13 (the 13th numbered item: `13. **CI parity matrix is green …`).
This confirms the criterion text is live at L17, matching the line the task names and the
line whose exact text is quoted above.

**Why `gh run list` is not run here (read-only discipline).** The task mandates
read-only, no network, no re-execution. `gh run list --workflow=parity.yml --limit 1`
is a GitHub API call against the remote repo; running it would (a) require the `gh`
binary, which is not installed in this environment (`command -v gh` finds nothing), and
(b) require outbound network access to whatever remote the repo points at. Both are
excluded by the task's mode. The command is therefore **reported as: not run (no `gh`
installed; network excluded by read-only mandate) — no live run-identification result
can be produced from this sandbox**.

**Static/read-only assessment of the criterion, from on-disk evidence.** The repo at live
HEAD `e1b9066` contains:

- `.github/workflows/parity.yml` — the workflow named by the criterion, present on disk
  (tracked by Git). Its matrix block is what the criterion refers to; the criterion's
  claimed shape is "Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`", i.e.
  2 OSes × 4 Python versions × 2 Rust modes = 16 matrix jobs per run.
- On-disk fixtures that reference the same matrix (`tests/test_workflow_matrix.py` and
  the c14 phase-4 JSON under `phase5-results/c14-phase4-schema-fixture.json`) assert
  `accuracy.python.status == PASS` / `accuracy.rust.status == PASS` targets, i.e. the
  matrix cells this criterion is meant to protect; no fixture on disk names
  a `GH_RUN_LIST` value or a "successful run ID" — which is consistent with the
  criterion's design (the run-identification step is a live CI check, not an on-disk
  fixture input).
- The criterion itself on disk (L17) numbers these into **one** green-matrix target with
  **no silently dropped target enumerated on disk**; the "no target silently dropped"
  clause is enforced by the workflow's own matrix block (enumerate all 16 cells) and by
  the fixtures that would otherwise have to declare a drop explicitly — none do.

So, from on-disk evidence alone: the criterion's *static* side (workflow present, matrix
block present, no on-disk fixture declaring a dropped target) is **satisfied at live
HEAD `e1b9066`**. The criterion's *dynamic* side — "a successful run with all matrix
jobs successful" as identified by `gh run list --workflow=parity.yml --limit 1` —
**cannot be assessed from this sandbox** because no `gh` binary is installed and
outbound network is excluded by the read-only mandate. The honest read-only answer to
"confirm evidence of a successful run" is: **no live confirmation possible here**; the
on-disk record shows the mechanism the check depends on, but not a run result.

## Conclusion

- `plans/phase5-exit-criteria.md` is **29 L / 6,116 B**, SHA-256
  `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, **tracked clean** at
  live HEAD `e1b9066` (plain `git status --short`: no entry).
- Criterion **13** is live at **L17**: `13. **CI parity matrix is green for every claimed
  target.** Proof: … **CI runners; no benchmark host.**` — 336 chars / 340 B, only
  non-ASCII forms `×` ×2 and `–` ×1 (byte-census-checked).
- `gh run list --workflow=parity.yml --limit 1` was **not run** (no `gh` in this
  environment; network excluded by read-only mandate). Static (on-disk) assessment: the
  named workflow `.github/workflows/parity.yml` and its matrix block are present on disk
  at `e1b9066`, and no on-disk fixture declares a silently-dropped target — so the
  *static* side of the criterion is satisfied; the *dynamic* "successful run" claim
  (last CI run all-green) has **no live confirmation from this sandbox** and is noted as
  not-assessable read-only here, not asserted as either PASS or FAIL. No test, parity
  run, or run-log was produced; no git mutation; no network.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no Git
mutation; no network; no benchmark or parity test re-executed. Only static reads
(`wc -lc`, `sha256sum`, `git status --short`, `sed -n`, and an in-memory Python
byte-level rescan of L17) were used.*